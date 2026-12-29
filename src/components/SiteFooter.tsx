import Link from 'next/link';
import { Logo, PT_EN_PAIR } from './SiteHeader';
import { FeedbackInline } from './feedback';

const TOOLS_MENU: Array<[string, string]> = [
  ['/png-to-dxf/', 'PNG to DXF'],
  ['/jpg-to-dxf/', 'JPG to DXF'],
  ['/svg-to-dxf-converter/', 'SVG to DXF'],
  ['/screenshot-to-svg/', 'Screenshot to SVG'],
  ['/jfif-to-jpg/', 'JFIF to JPG'],
  ['/jfif-to-png/', 'JFIF to PNG'],
  ['/webp-to-svg/', 'WebP to SVG'],
  // E2 work order (2026-12-11, B1): EN footer Tools group +2 — after WebP to SVG
  ['/jpg-to-svg/', 'JPG to SVG'],
  ['/image-to-svg/', 'Image to SVG'],
  // design-handoff v1.7 (06 laser batch): EN footer Tools group +2,
  // position verbatim — after WebP to SVG, before Samples gallery.
  // design-handoff v1.9 (07 batch2 format pairs): EN footer Tools group +8,
  // position verbatim — after Photo to DXF, before Samples gallery
  // (truth footer order: WebP to PNG, WebP to JPG, SVG to PNG, JPEG to JPG,
  // SVG to JPG, GIF to JPG, BMP to JPG, JPEG to DXF).
  ['/webp-to-png/', 'WebP to PNG'],
  ['/webp-to-jpg/', 'WebP to JPG'],
  ['/svg-to-png/', 'SVG to PNG'],
  ['/jpeg-to-jpg/', 'JPEG to JPG'],
  ['/svg-to-jpg/', 'SVG to JPG'],
  ['/gif-to-jpg/', 'GIF to JPG'],
  ['/bmp-to-jpg/', 'BMP to JPG'],
];

/**
 * Footer social icon SLOTS — REMOVED from render (08 SEO P2-⑦ / QA #26):
 * placeholder href="#" data-pending links are dead weight until real account
 * URLs exist (open-items #12). Re-add with real URLs when accounts are live.
 */

export default function SiteFooter({ lang = 'en', route = '/' }: { lang?: 'en' | 'pt'; route?: string }) {
  if (lang === 'pt') {
    const enPair = PT_EN_PAIR[route] ?? '/jfif-to-jpg/';
    return (
      <footer className="site-footer">
        <div className="wrap">
          <div className="footer-trust" style={{ borderTop: 0 }}>
            <span>🔒 Seus arquivos nunca saem do seu dispositivo · Sem cadastro</span>
            <span className="links">
              <Link href="/privacy/">Política de Privacidade</Link>
              <span>·</span>
              <Link href={enPair}>English version</Link>
              <span>·</span>
              {/* P0-3b: PT 页脚 hub 回链（05-copy-freeze-v1.19 §E，短名 = Todos os conversores） */}
              <Link href="/pt/">Todos os conversores</Link>
              <span>·</span>
              <span>Suporte: support [at] cleanpaths.io</span>
            </span>
          </div>
        </div>
      </footer>
    );
  }

  return (
    <footer className="site-footer">
      <div className="wrap">
        <div className="footer-feedback" id="footer-feedback">
          <div className="grid-2" style={{ alignItems: 'start' }}>
            <div>
              <span className="spec">Feedback — no account needed</span>
              <p style={{ margin: '10px 0 14px', color: 'var(--ink-2)', fontSize: 15, maxWidth: '38em' }}>
                Something off with a conversion? Tell the person building CleanPaths — it goes straight to the workshop
                bench, not a ticket queue.
              </p>
              <p style={{ margin: '0 0 4px' }}>
                <a className="btn btn--sm" href="#feedback-modal">
                  Open the feedback dialog →
                </a>
              </p>
            </div>
            <FeedbackInline context="footer" />
          </div>
        </div>
        <div className="footer-grid footer-grid--5">
          <div>
            <Logo />
            <p style={{ marginTop: 12, color: 'var(--ink-2)', fontSize: 14, maxWidth: '26em' }}>
              Cut-ready DXF &amp; SVG from the images clients actually send — processed entirely in your browser.
            </p>
            <p style={{ marginTop: 10 }}>
              <Link href="/samples/">See before / after samples →</Link>
            </p>
          </div>
          <div>
            <h4>Converters</h4>
            <ul>
              {TOOLS_MENU.map(([r, n]) => (
                <li key={r}>
                  <Link href={r}>{n}</Link>
                </li>
              ))}
              <li>
                <Link href="/samples/">Samples gallery</Link>
              </li>
            </ul>
          </div>
          <div>
            <h4>For makers</h4>
            <ul>
              <li>
                <Link href="/for/cricut-sellers/">For Cricut sellers</Link>
              </li>
              <li>
                <Link href="/for/embroidery/">For embroidery</Link>
              </li>
              <li>
                <Link href="/pricing/">Pricing</Link>
              </li>
            </ul>
          </div>
          <div>
            <h4>Compare</h4>
            <ul>
              <li>
                <Link href="/vector-magic-alternative/">vs Vector Magic</Link>
              </li>
              <li>
                <Link href="/cloudconvert-alternative/">vs CloudConvert</Link>
              </li>
              <li>
                <Link href="/vectorizer-ai-alternative/">vs Vectorizer.ai</Link>
              </li>
              <li>
                <Link href="/convertio-alternative/">vs Convertio</Link>
              </li>
            </ul>
          </div>
          <div>
            <h4>Legal</h4>
            <ul>
              <li>
                <Link href="/privacy/">Privacy Policy</Link>
              </li>
              <li>
                <Link href="/terms/">Terms of Service</Link>
              </li>
              <li>
                <Link href="/refund/">Refund Policy</Link>
              </li>
              <li>
                <Link href="/cookies/">Cookie Policy</Link>
              </li>
            </ul>
          </div>
        </div>
        <div className="footer-trust">
          <span>Files never leave your device · No account</span>
          <span className="links">
            <Link href="/privacy/">Privacy</Link>
            <span>·</span>
            <Link href="/terms/">Terms</Link>
            <span>·</span>
            <Link href="/refund/">Refund</Link>
            <span>·</span>
            <Link href="/cookies/">Cookies</Link>
            <span>·</span>
            <Link href="/pricing/">Pricing</Link>
            <span>·</span>
            <Link href="/samples/">Samples</Link>
            <span>·</span>
            <a href="#feedback-modal">Feedback</a>
            <span>·</span>
            <span>Support: support [at] cleanpaths.io</span>
          </span>
        </div>
        <div className="footer-badge" style={{ marginTop: 14 }}>
          <a href="https://tooltrove.net/cleanpaths?utm_source=badge&utm_medium=referral" target="_blank" rel="noopener">
            <img src="https://tooltrove.net/badge/cleanpaths.svg?t=717877a33477b9223ff797bb830324a67adae0fe&style=pill&theme=light" alt="cleanpaths is verified on ToolTrove" width={184} height={34} loading="lazy" />
          </a>
        </div>
      </div>
    </footer>
  );
}
