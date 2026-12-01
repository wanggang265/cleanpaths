import type { Metadata } from 'next';
import { description, mainHtml, title } from '@/content/pages/home';
import ToolPage from '@/components/ToolPage';
import { openGraphFor } from '@/lib/schema';

export const metadata: Metadata = {
  title,
  description,
  alternates: {
    canonical: '/',
    // P0-3b E-3: EN home reverse hreflang — pt-BR -> /pt/ hub (addendum 05 v1.19)
    // SEO batch 2026-12-01: full 3-tag set (en self + pt-BR + x-default).
    languages: { en: '/', 'pt-BR': '/pt/', 'x-default': '/' },
  },
  openGraph: openGraphFor({ title, description, url: '/' }),
};

const ERROR_MESSAGE = `<b>That file can't be converted.</b> This tool accepts PNG, JPG and SVG. If your image is a HEIC or WEBP, export it as JPG or PNG first and drop it back in — nothing was uploaded, so nothing was stored.`;

export default function HomePage() {
  return (
    <ToolPage
      route="/"
      name="CleanPaths"
      description={description}
      mainHtml={mainHtml}
      kind="trace-multi"
      accept={['.png', '.jpg', '.jpeg', '.svg']}
      errorMessage={ERROR_MESSAGE}
    />
  );
}
