import type { Metadata } from 'next';
import { description, mainHtml, title } from '@/content/pages/image-to-svg';
import ToolPage from '@/components/ToolPage';
import { openGraphFor } from '@/lib/schema';

export const metadata: Metadata = {
  title,
  description,
  alternates: {
    canonical: '/image-to-svg/',
  },
  openGraph: openGraphFor({ title, description, url: '/image-to-svg/' }),
};

// E2 work order 2026-12-11 (B1): no PT twin this batch — hreflang deferred
// until the PT pair route is approved (see Route Contract docs/route-contract-e2-2026-12-11.md).
// kind="webp-svg" reuse: SVG-only output, AI-HD upsell on, no DXF version selector.
const ERROR_MESSAGE = `<b>That file can't be converted here.</b> This page accepts .JPG, .JPEG, .PNG, .WEBP and .BMP. Nothing was uploaded, so nothing was stored.`;

export default function ImageToSvgPage() {
  return (
    <ToolPage
      route="/image-to-svg/"
      name="Image to SVG Converter — Cut-Ready Output"
      description={description}
      mainHtml={mainHtml}
      kind="webp-svg"
      accept={['.jpg', '.jpeg', '.png', '.webp', '.bmp']}
      errorMessage={ERROR_MESSAGE}
    />
  );
}
