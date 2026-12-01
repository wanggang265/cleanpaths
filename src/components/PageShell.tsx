/**
 * PageShell — shared chrome for all 15 routes.
 * Renders frozen mainHtml verbatim (dangerouslySetInnerHTML, design truth)
 * plus header / footer / feedback FAB+modal. JSON-LD injected per page.
 *
 * SEO batch 2026-12-01: every page also carries a global Organization/WebSite
 * JSON-LD block (SSR, no client JS). Inner pages may opt into a flat
 * BreadcrumbList (Home › current page) via `breadcrumbName`.
 */
import SiteHeader from './SiteHeader';
import SiteFooter from './SiteFooter';
import { FeedbackFab, FeedbackModal } from './feedback';
import CtaBeacon from './CtaBeacon';
import { breadcrumbList, globalSiteSchema, jsonLd } from '@/lib/schema';

const GLOBAL_SCHEMA_JSON = jsonLd(...globalSiteSchema());

export default function PageShell({
  route,
  lang = 'en',
  mainHtml,
  schemaJson,
  breadcrumbName,
}: {
  route: string;
  lang?: 'en' | 'pt';
  mainHtml: string;
  schemaJson?: string;
  breadcrumbName?: string;
}) {
  const crumbJson = breadcrumbName ? jsonLd(breadcrumbList({ route, name: breadcrumbName })) : null;
  return (
    <>
      <SiteHeader activeRoute={route} lang={lang} />
      {/* eslint-disable-next-line react/no-danger */}
      <main dangerouslySetInnerHTML={{ __html: mainHtml }} />
      <SiteFooter lang={lang} route={route} />
      <FeedbackFab lang={lang} />
      <FeedbackModal lang={lang} />
      <CtaBeacon />
      {schemaJson ? <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: schemaJson }} /> : null}
      {crumbJson ? <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: crumbJson }} /> : null}
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: GLOBAL_SCHEMA_JSON }} />
    </>
  );
}
