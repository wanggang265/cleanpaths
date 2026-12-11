import type { Metadata } from 'next';
import { description, mainHtml, title } from '@/content/pages/jpg-to-svg';
import ToolPage from '@/components/ToolPage';
import { openGraphFor } from '@/lib/schema';

export const metadata: Metadata = {
  title,
  description,
  alternates: {
    canonical: '/jpg-to-svg/',
  },
  openGraph: openGraphFor({ title, description, url: '/jpg-to-svg/' }),
};

// E2 work order 2026-12-11 (B1): no PT twin this batch — hreflang deferred
// until the PT pair route is approved (see Route Contract docs/route-contract-e2-2026-12-11.md).
const ERROR_MESSAGE = `<b>That file can't be converted here.</b> This page accepts .JPG and .JPEG. Nothing was uploaded, so nothing was stored.`;

export default function JpgToSvgPage() {
  return (
    <ToolPage
      route="/jpg-to-svg/"
      name="JPG to SVG Converter — Cut-Ready Output"
      description={description}
      mainHtml={mainHtml}
      kind="webp-svg"
      accept={['.jpg', '.jpeg']}
      errorMessage={ERROR_MESSAGE}
    />
  );
}
