/**
 * schema.ts — JSON-LD builders (open-items #6, 埋点规则 #1).
 *
 * Rules enforced here:
 * - Product/SoftwareApplication always carry `image` as ABSOLUTE URL.
 * - Digital delivery, nothing shipped: offers now DO carry
 *   hasMerchantReturnPolicy / shippingDetails (boss ruling 2026-12-03, OD-11 —
 *   overturns the 2026-11 audit ruling that omitted them). Return categories
 *   must mirror /refund/ verbatim: one-time purchases = 30-day full refund
 *   (MerchantReturnFiniteReturnWindow, merchantReturnDays 30); Monthly Pass and
 *   the $0 free tier = MerchantReturnNotPermitted; shipping = 0 USD digital.
 * - No review / aggregateRating anywhere — no real data (03 / open-items).
 * - FAQPage is generated from the page's own frozen FAQ markup.
 */

export const SITE_URL = 'https://cleanpaths.io';
export const SITE_NAME = 'CleanPaths';
export const DEFAULT_IMAGE = `${SITE_URL}/assets/samples/logo-acme_after.png`;

export function jsonLd(...nodes: Array<Record<string, unknown> | null>): string {
  return JSON.stringify(nodes.filter(Boolean));
}

/**
 * OpenGraph block for page metadata (08 P1-2). Next.js replaces the layout's
 * openGraph wholesale when a page defines its own, so every page must carry
 * the FULL set — this helper keeps it uniform. og:url resolves against
 * metadataBase (https://cleanpaths.io); content comes from frozen title/desc.
 */
export function openGraphFor(opts: { title: string; description: string; url: string; locale?: string }) {
  return {
    title: opts.title,
    description: opts.description,
    url: opts.url,
    siteName: SITE_NAME,
    type: 'website' as const,
    locale: opts.locale ?? 'en_US',
    images: [DEFAULT_IMAGE],
  };
}

/* ---------------- Global site schema (SEO batch 2026-12-01) ---------------- */

/**
 * Organization + WebSite — shared by every page (EN + PT), SSR-injected once
 * in PageShell so each raw HTML carries them without client JS.
 */
export function globalSiteSchema(): Array<Record<string, unknown>> {
  return [
    {
      '@context': 'https://schema.org',
      '@type': 'Organization',
      name: SITE_NAME,
      url: SITE_URL,
      logo: `${SITE_URL}/assets/logo.svg`,
    },
    {
      '@context': 'https://schema.org',
      '@type': 'WebSite',
      name: SITE_NAME,
      url: SITE_URL,
    },
  ];
}

/**
 * BreadcrumbList for inner pages: Home › Current page (flat, no deeper levels).
 * Home node uses the language-neutral site name (SITE_NAME) — no new copy.
 */
export function breadcrumbList(opts: { route: string; name: string }): Record<string, unknown> {
  return {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: SITE_NAME, item: `${SITE_URL}/` },
      { '@type': 'ListItem', position: 2, name: opts.name, item: `${SITE_URL}${opts.route}` },
    ],
  };
}

/* ---------------- Digital-delivery offer mixins (OD-11, 2026-12-03) -------- */

/** shippingDetails: digital delivery — nothing is shipped, 0 USD. */
function digitalShipping(): Record<string, unknown> {
  return {
    '@type': 'OfferShippingDetails',
    shippingRate: { '@type': 'MonetaryAmount', value: '0', currency: 'USD' },
    // GSC merchant warnings 2026-12-14: complete recommended fields (digital = worldwide, instant)
    shippingDestination: { '@type': 'DefinedRegion', addressCountry: 'WW' },
    deliveryTime: {
      '@type': 'ShippingDeliveryTime',
      handlingTime: { '@type': 'QuantitativeValue', minValue: 0, maxValue: 0, unitCode: 'DAY' },
      transitTime: { '@type': 'QuantitativeValue', minValue: 0, maxValue: 0, unitCode: 'DAY' },
    },
  };
}

/** hasMerchantReturnPolicy: category must mirror /refund/ terms verbatim. */
function returnPolicy(returnWindowDays: number | null): Record<string, unknown> {
  return {
    '@type': 'MerchantReturnPolicy',
    applicableCountry: 'US',
    returnPolicyCategory:
      returnWindowDays === null
        ? 'https://schema.org/MerchantReturnNotPermitted'
        : 'https://schema.org/MerchantReturnFiniteReturnWindow',
    ...(returnWindowDays === null
      ? {}
      : {
          merchantReturnDays: returnWindowDays,
          // GSC merchant warnings 2026-12-14: full refund via Creem = FreeReturn;
          // refund requested by email to support@ — ReturnByMail is the closest enum.
          returnMethod: 'https://schema.org/ReturnByMail',
          returnFees: 'https://schema.org/FreeReturn',
        }),
  };
}

/* ---------------- SoftwareApplication (tool pages) ---------------- */

export function softwareApplication(opts: {
  name: string;
  url: string; // absolute
  description: string;
}): Record<string, unknown> {
  return {
    '@context': 'https://schema.org',
    // open-items #6 contract literal: SoftwareApplication (08 P2-⑧ confirmed)
    '@type': 'SoftwareApplication',
    name: opts.name,
    url: opts.url,
    description: opts.description,
    applicationCategory: 'DesignApplication',
    operatingSystem: 'Any (web browser)',
    browserRequirements: 'Requires JavaScript',
    image: [DEFAULT_IMAGE],
    inLanguage: opts.url.includes('/pt/') ? 'pt-BR' : 'en',
    offers: {
      '@type': 'Offer',
      price: '0',
      priceCurrency: 'USD',
      description: 'Free tier: 10 conversions per day, full quality, no watermark.',
      // $0 free tier: nothing to return (OD-11; mirrors /refund/ scope)
      hasMerchantReturnPolicy: returnPolicy(null),
      shippingDetails: digitalShipping(),
    },
  };
}

/* ---------------- FAQPage (parsed from frozen markup) ---------------- */

const FAQ_RE = /<details><summary>([\s\S]*?)<\/summary><div class='a'>([\s\S]*?)<\/div><\/details>/g;
const strip = (s: string) =>
  s
    .replace(/<[^>]+>/g, '')
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/\s+/g, ' ')
    .trim();

export function faqPageFromHtml(mainHtml: string): Record<string, unknown> | null {
  const entities: Array<Record<string, unknown>> = [];
  for (const m of mainHtml.matchAll(FAQ_RE)) {
    const q = strip(m[1]);
    const a = strip(m[2]);
    if (q && a) {
      entities.push({
        '@type': 'Question',
        name: q,
        acceptedAnswer: { '@type': 'Answer', text: a },
      });
    }
  }
  if (entities.length === 0) return null;
  return { '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: entities };
}

/* ---------------- WebPage (persona/legal generic) ---------------- */

export function webPage(opts: { name: string; url: string; description: string }): Record<string, unknown> {
  return {
    '@context': 'https://schema.org',
    '@type': 'WebPage',
    name: opts.name,
    url: opts.url,
    description: opts.description,
    isPartOf: { '@type': 'WebSite', name: SITE_NAME, url: SITE_URL },
  };
}

/* ---------------- Product + Offers (pricing, open-items #6) ---------------- */

function offer(name: string, price: string, summary: string, returnWindowDays: number | null): Record<string, unknown> {
  return {
    '@type': 'Offer',
    name,
    price,
    priceCurrency: 'USD',
    availability: 'https://schema.org/InStock',
    url: `${SITE_URL}/pricing/`,
    itemCondition: 'https://schema.org/NewCondition',
    description: summary,
    // OD-11: per-offer return policy mirrors /refund/ verbatim; digital 0-USD shipping
    hasMerchantReturnPolicy: returnPolicy(returnWindowDays),
    shippingDetails: digitalShipping(),
  };
}

export function pricingProduct(): Record<string, unknown> {
  return {
    '@context': 'https://schema.org',
    '@type': 'Product',
    name: 'CleanPaths Pro',
    description:
      'One-time license for CleanPaths: no daily cap, offline after activation, AI HD rescue without per-use limits. Digital delivery by license key — nothing is shipped.',
    image: [DEFAULT_IMAGE],
    brand: { '@type': 'Brand', name: SITE_NAME },
    offers: [
      // one-time purchases: /refund/ 30-day no-questions-asked full refund
      offer('CleanPaths Pro — one-time license', '59', 'No daily cap, works offline after activation, AI HD rescue included. One-time payment.', 30),
      offer('Batch Pack add-on', '29', 'One-time add-on for high-volume conversion sessions.', 30),
      offer('Precision Pack add-on', '29', 'One-time add-on for maximum-detail tracing presets.', 30),
      // Monthly Pass: current billing month is non-refundable (/refund/)
      offer('Monthly Pass', '10', 'Monthly access, credits toward the one-time purchase.', null),
    ],
  };
}

/* ---------------- ImageGallery (/samples wall, GEO asset) ---------------- */

export function samplesGallery(mainHtml: string): Record<string, unknown>[] {
  const items: Array<Record<string, unknown>> = [];
  const seen = new Set<string>();
  const IMG_RE = /<img src="(\/assets\/samples\/[^"]+)"(?:\s+width="\d+")?(?:\s+height="\d+")?\s+alt="([^"]*)"/g;
  let i = 0;
  for (const m of mainHtml.matchAll(IMG_RE)) {
    const path = m[1];
    if (seen.has(path)) continue;
    seen.add(path);
    i += 1;
    items.push({
      '@type': 'ListItem',
      position: i,
      item: {
        '@type': 'ImageObject',
        contentUrl: `${SITE_URL}${path}`,
        name: strip(m[2]),
        representativeOfPage: false,
      },
    });
  }
  const gallery = {
    '@context': 'https://schema.org',
    '@type': 'ImageGallery',
    name: 'See the Difference: Before / After',
    url: `${SITE_URL}/samples/`,
  };
  const list = {
    '@context': 'https://schema.org',
    '@type': 'ItemList',
    itemListElement: items,
  };
  return [gallery, list];
}
