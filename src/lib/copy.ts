/**
 * Frozen copy — 06c additions, verbatim from design-source/build/components.py
 * (FB_COPY / SHARE_COPY / SHOWCASE_COPY) and states_common.py.
 * 05 §12 frozen. DO NOT EDIT — changes must go through zhongshu/05c + audit.py.
 */

export const FB_COPY = {
  en: {
    fab: 'Feedback',
    fab_aria: 'Open feedback',
    title: 'Feedback',
    sub: 'Bugs, ideas, praise, anything — it lands on my workbench, not in a ticket queue.',
    types: ['Idea', 'Bug', 'Praise', 'Other'],
    placeholder: "What worked, what didn't…",
    contact: "Email or handle (optional — only if you'd like a reply)",
    trust:
      "No contact info needed — please don't include personal info you don't want to share. We auto-attach this page and your language, never your files. <b>We never see your files.</b>",
    submit: 'Send feedback',
    success: 'Thanks — this goes straight to the person building CleanPaths.',
    close_aria: 'Close feedback dialog',
    error: "That didn't send — try again, or email feedback@cleanpaths.io directly.",
    retry: 'Try again',
    // 05 v1.4 §B (frozen): FAB modal empty-submit inline hint (FAB modal only,
    // not FeedbackInline — emoji rating alone is valid feedback there).
    msg_required: 'Add a quick message first — even one word helps.',
  },
  pt: {
    fab: 'Feedback',
    fab_aria: 'Abrir feedback',
    title: 'Feedback',
    sub: 'Bugs, ideias, elogios — cai direto na minha bancada, não numa fila de tickets.',
    types: ['Ideia', 'Bug', 'Elogio', 'Outro'],
    placeholder: 'O que funcionou, o que não funcionou…',
    contact: 'E-mail ou usuário (opcional — só se quiser resposta)',
    trust:
      'Não é preciso deixar contato — não inclua dados pessoais que você não quer compartilhar. Anexamos esta página e seu idioma automaticamente, nunca seus arquivos. <b>Nós nunca vemos seus arquivos.</b>',
    submit: 'Enviar feedback',
    success: 'Obrigado — vai direto para a pessoa que está construindo o CleanPaths.',
    close_aria: 'Fechar feedback',
    error: 'Não foi possível enviar — tente de novo, ou escreva para feedback@cleanpaths.io.',
    retry: 'Tentar de novo',
    msg_required: 'Escreva uma mensagem primeiro — mesmo uma palavra já ajuda.',
  },
} as const;

export const SHARE_COPY = {
  en: {
    title: 'Share your result',
    copy: 'Copy link',
    copied: 'Link copied',
    x: 'Post to X',
    dl_img: 'Download share image',
    x_prefill: 'Just turned a messy image into clean vector layers — in my browser, no upload. cleanpaths.io',
    optin: 'Feature my result on the examples wall',
    optin_micro:
      'Off by default. If you check it, we confirm by email before anything goes up — leave a contact in the feedback form.',
  },
  pt: {
    title: 'Compartilhe seu resultado',
    copy: 'Copiar link',
    copied: 'Link copiado',
    x: 'Postar no X',
    dl_img: 'Baixar imagem para compartilhar',
    x_prefill: 'Converti minha imagem em camadas vetoriais limpas — direto no navegador, sem upload. cleanpaths.io',
    optin: 'Mostrar meu resultado no mural de exemplos',
    optin_micro:
      'Desativado por padrão. Se marcar, confirmamos por e-mail antes de publicar — deixe um contato no formulário de feedback.',
  },
} as const;

export const SHOWCASE_COPY = {
  featured_label: 'Featured examples',
  featured_more: 'See all before / after →',
  community_title: 'Community',
  community_note:
    'Real maker results land here — featured only with explicit opt-in. Nothing yet: the wall opens when the first makers say yes.',
  community_spec: 'Reserved — opens on first opt-ins',
} as const;

/** Inline feedback form (Amend A001) — frozen 05 §0.7 / §11.4, verbatim from components.py */
export const INLINE_FEEDBACK = {
  heading: 'How did this one turn out?',
  ratings: [
    { emoji: '😄', label: 'Cut-ready — it worked' },
    { emoji: '😐', label: 'Close, but not quite' },
    { emoji: '😞', label: 'Not usable' },
  ],
  textareaPlaceholder:
    "What went wrong (or right)? Optional — please don't include personal info you don't want to share. Leave your email only if you'd like a reply.",
  submit: { en: 'Send feedback', pt: 'Enviar feedback' },
  success: {
    en: 'Thanks — this goes straight to the person building CleanPaths.',
    pt: 'Obrigado — vai direto para a pessoa que está construindo o CleanPaths.',
  },
  // Empty-submit hint for FeedbackInline (same pattern as FB_COPY msg_required,
  // adapted: emoji rating alone is valid — message empty AND no rating only).
  msg_required: {
    en: 'Add a short note or pick a rating first',
    pt: 'Escreva uma nota rápida ou escolha uma avaliação primeiro',
  },
} as const;

/** Daily-cap state — frozen 05 §11.2 (EN paywalled variant / PT neutral variant) */
export const CAP_COPY = {
  en: {
    badge: '10/10',
    aria: '10 of 10 free conversions used today',
    main: "That's your 10 for today — the free counter resets tomorrow.",
    conv: 'On a deadline? Pro is built for client work — commercial license, AI HD rescue, and no daily cap. $59, one time. No subscriptions. 30-day money-back guarantee.',
    mono: 'FREE COUNTER RESETS DAILY · PRO: NO DAILY CAP',
    cta_pro: 'Get CleanPaths Pro — $59, one time',
    cta_pricing: 'See pricing →',
  },
  pt: {
    badge: '10/10',
    aria: '10 of 10 free conversions used today',
    main: 'Você usou as 10 conversões grátis de hoje — o contador reinicia amanhã.',
    cta: 'Ver opções →',
    mono: 'CONTADOR GRATUITO REINICIA TODO DIA',
  },
} as const;

/** Checkout success toast — 05 v1.5 冻结 2026-10-11（§A，逐字，一字不许改） */
export const CHECKOUT_COPY = {
  en: {
    ok_main: 'Payment successful — your license key is on its way to your inbox.',
    ok_sub: "Can't find it? Check your spam folder, or email support@cleanpaths.io.",
  },
  pt: {
    ok_main: 'Pagamento concluído — sua chave de licença está a caminho do seu e-mail.',
    ok_sub: 'Não achou? Confira a caixa de spam, ou escreva para support@cleanpaths.io.',
  },
} as const;

/** License activation panel — 05 v1.5 冻结 2026-10-11（§B，逐字，一字不许改）。{PACKS} 为数据插值非文案。 */
export const LICENSE_COPY = {
  en: {
    entry: 'Have a license key?',
    label: 'License key',
    placeholder: 'Paste the key from your purchase email',
    submit: 'Activate',
    checking: 'Checking your key…',
    ok_main: 'License activated ✓',
    ok_pro: 'Pro is unlocked on this device — no daily cap.',
    ok_pack: '{PACKS} unlocked on this device.',
    err_invalid:
      "That key didn't work — check for typos and that it matches your purchase email. Still stuck? Email support@cleanpaths.io.",
    err_network:
      'No connection — activation needs to be online once. Check your connection and try again. Already activated on this device? Your Pro still works offline.',
  },
  pt: {
    entry: 'Tem uma chave de licença?',
    label: 'Chave de licença',
    placeholder: 'Cole a chave do e-mail de compra',
    submit: 'Ativar',
    checking: 'Verificando sua chave…',
    ok_main: 'Licença ativada ✓',
    ok_pro: 'Pro desbloqueado neste dispositivo — sem limite diário.',
    ok_pack: 'Desbloqueado neste dispositivo: {PACKS}',
    err_invalid:
      'Não foi possível ativar essa chave — confira a digitação e compare com o e-mail de compra. Se não resolver, escreva para support@cleanpaths.io.',
    err_network:
      'Sem conexão — a ativação precisa de internet só na primeira vez. Confira sua conexão e tente de novo. Já ativou neste dispositivo? O Pro continua funcionando offline.',
  },
} as const;

/** Tool state UI — frozen 05 §11.3, verbatim from states_common.py */
export const STATE_COPY = {
  en: {
    dz_drop: 'Drop your file here',
    dz_or: 'RELEASE TO START',
    proc_main: 'Converting — on your device, nothing uploaded',
    err_main_pre: "That file can't be converted here.",
    err_main_post: 'Nothing was uploaded, so nothing was stored.',
    err_btn: 'Choose another file',
    // 05 v1.6 (2026-10-14, user-approved batch): processing-state cancel affordance
    // (was: no escape hatch mid-run, users had to refresh) + result-state reset
    // reuses frozen err_btn above (zero new result copy).
    cancel: 'Cancel conversion',
    // 05 v1.4 §A (frozen 2026-10-09): processing-failure variant — file passed
    // the format gate but the pipeline threw. Never co-render with err_main_pre.
    err_fail_pre: "Your file is the right type, but we couldn't convert it.",
    err_fail_hint:
      'Try a simpler file — or, for an SVG, re-save it as a plain SVG in an editor first and drop it back in.',
    input_cap: 'INPUT',
    output_cap: 'OUTPUT PREVIEW',
    closed: 'closed',
    more_layers: 'more layers, all closed paths',
    precision: 'Precision',
    pro_active: '✓ PRO ACTIVE',
    pro_no_cap: 'no daily cap',
    pro_offline: 'works offline after activation',
    ai_hd: 'AI HD rescue',
    ai_hd_desc:
      "An optional AI upscaler that runs on your device's GPU (no upload) for heavily degraded images. Free tier includes 3 tries; Pro includes it with no per-use limit.",
    // ---- 05 v1.12 (2026-10-30): param-panel strings, /png-to-dxf/ result state ----
    // Frozen verbatim per 05-copy-freeze-v1.12-param-panel-addendum.md §A.
    // Lifecycle-bound to the #82 panel controls — removing/renaming a control
    // requires unfreezing these strings first (v1.12 header declaration).
    // EN-only: pt group intentionally unchanged (EN-only batch).
    panel_spec: 'Cut settings',
    width_label: 'Width (mm)',
    output_size_tpl: 'Output size: {w} × {h} mm',
    threshold_label: 'Color threshold',
    threshold_hint: 'Lower = fewer colors, cleaner paths',
    width_hint: 'Default size assumes 96 DPI — set the width you actually cut at.',
    smooth_label: 'Node smoothing',
    smooth_hint: 'Higher = fewer nodes, smaller file',
    mode_cut: 'Cut',
    mode_engrave: 'Engrave',
    mode_hint: 'Engrave = filled color layers — not photo engraving',
    // Wave 1 (2026-11-30, CNC/laser user feedback): Outline mode — panel
    // control added per the #82 Engrave precedent (panel is not a
    // design-frozen surface; deploy.sh gate is the arbiter). Additive only —
    // no v1.12 frozen string removed or reworded.
    mode_outline: 'Outline',
    mode_hint_outline: 'Single outline path — drops fills & color layers (for cutting)',
    // P0-2 item 5 (2026-11-24 修改完善计划, 王刚 GO): selected-state chip button.
    // States: Choose a file (hydrated) → Convert (chip) → Download (result).
    // Outside the 05 §11 freeze — sanctioned by the same GO; scope recorded
    // in design-source/P0-2-copy-addendum-2026-11-24.md.
    sel_btn: 'Convert',
  },
  pt: {
    dz_drop: 'Arraste seu arquivo .jfif aqui — ou clique para escolher',
    dz_or: 'SOLTE PARA COMEÇAR',
    proc_main: 'Convertendo — no seu navegador, nada foi enviado',
    err_main_pre: 'Este arquivo não pode ser convertido aqui.',
    err_main_post: 'Nada foi enviado, então nada foi armazenado.',
    err_btn: 'Escolher outro arquivo',
    // 05 v1.6 (2026-10-14): cancel affordance (see EN note)
    cancel: 'Cancelar conversão',
    // 05 v1.4 §A (frozen 2026-10-09): processing-failure variant
    err_fail_pre: 'Seu arquivo é do tipo certo, mas não conseguimos convertê-lo.',
    err_fail_hint:
      'Tente um arquivo mais simples — ou, se for um SVG, salve-o novamente como SVG simples em um editor e arraste de volta.',
    input_cap: 'INPUT',
    output_cap: 'OUTPUT PREVIEW',
    closed: 'closed',
    more_layers: 'more layers, all closed paths',
    precision: 'Precision',
    pro_active: '✓ PRO ACTIVE',
    pro_no_cap: 'no daily cap',
    pro_offline: 'works offline after activation',
    // P0-2 item 5: PT chip button — static PT CTA 'Testar grátis' opens the
    // picker; the chip's explicit convert label stays PT.
    sel_btn: 'Converter',
    // Wave 1 (2026-11-30): PT labels for the Outline mode control (the param
    // panel itself is EN-only today; keys registered here for parity).
    mode_outline: 'Contorno',
    mode_hint_outline: 'Caminho de contorno único — remove preenchimentos e camadas de cor (para corte)',
  },
} as const;

export const STEPS = {
  trace: ['✓ Reading file (local)', '▸ Tracing paths — auto-tuned parameters', '○ Preparing download'],
  svg: ['✓ Reading file (local)', '▸ Converting curves to polylines', '○ Preparing download'],
  jfif: ['✓ Reading file (local)', '▸ Repackaging as JPG', '○ Preparing download'],
  jfif_pt: ['✓ Lendo o arquivo (local)', '▸ Reempacotando como JPG', '○ Preparando o download'],
  // 05 v1.9 F1/F3 (jfif-to-png): decode→PNG encode, NOT a repackage — "Converting" is the honest verb
  jfif_png: ['✓ Reading file (local)', '▸ Converting to PNG', '○ Preparing download'],
  jfif_png_pt: ['✓ Lendo o arquivo (local)', '▸ Convertendo para PNG', '○ Preparando o download'],
  // 05 v1.9 F4 (pt-webp-para-svg): first PT trace-pipeline steps
  webp_pt: ['✓ Lendo o arquivo (local)', '▸ Vetorizando — parâmetros ajustados à imagem', '○ Preparando o download'],
  // 07 batch2 (05 v1.15 §I-P8 ruling B): family-split steps, verbatim from each
  // page's states.html STATE 3. No ✓/▸/○ prefixes — the batch2 state board
  // renders plain rows (conversion is near-instant, like the jfif families).
  // EN — bitmap-transcode (webp→png, webp→jpg, bmp→jpg)
  webp_png: ['Drop your .webp file.', 'It converts in your browser — instantly.', 'Download the .png.'],
  webp_jpg: ['Drop your .webp file.', 'It converts in your browser — instantly.', 'Download the .jpg.'],
  bmp_jpg: ['Drop your .bmp file.', 'It converts in your browser — instantly.', 'Download the .jpg.'],
  // EN — svg-rasterize (svg→png, svg→jpg)
  svg_png: ['Drop your .svg file.', 'It renders in your browser — instantly.', 'Download the .png.'],
  svg_jpg: ['Drop your .svg file.', 'It renders in your browser — instantly.', 'Download the .jpg.'],
  // EN — repack (jpeg→jpg, byte passthrough)
  jpeg_jpg: ['Drop your .jpeg file.', 'It repackages in your browser — instantly.', 'Download the .jpg.'],
  // EN — first-frame (gif→jpg)
  gif_jpg: ['Drop your .gif file.', 'Its first frame converts in your browser — instantly.', 'Download the .jpg.'],
  // PT — same families (states.html STATE 3, verbatim)
  webp_png_pt: ['Arraste seu arquivo .webp.', 'A conversão acontece no seu navegador — na hora.', 'Baixe o .png.'],
  webp_jpg_pt: ['Arraste seu arquivo .webp.', 'A conversão acontece no seu navegador — na hora.', 'Baixe o .jpg.'],
  bmp_jpg_pt: ['Arraste seu arquivo .bmp.', 'A conversão acontece no seu navegador — na hora.', 'Baixe o .jpg.'],
  svg_png_pt: ['Arraste seu arquivo .svg.', 'A renderização acontece no seu navegador — na hora.', 'Baixe o .png.'],
  svg_jpg_pt: ['Arraste seu arquivo .svg.', 'A renderização acontece no seu navegador — na hora.', 'Baixe o .jpg.'],
  jpeg_jpg_pt: ['Arraste seu arquivo .jpeg.', 'Ele é reempacotado no seu navegador — na hora.', 'Baixe o .jpg.'],
  gif_jpg_pt: ['Arraste seu arquivo .gif.', 'O primeiro quadro converte no seu navegador — na hora.', 'Baixe o .jpg.'],
} as const;

/** Download button labels — frozen (states_common.py *_DL_BTNS) */
export const DL_COPY = {
  dxf_r2000: 'Download DXF (R2000)',
  dxf_r12: 'Download DXF (R12)',
  svg: 'Download SVG',
  svg_pt: 'Baixar SVG', // pt-webp-para-svg (states.html frozen, §11.3 PT 同族)
  jpg: 'Download JPG',
  jpg_pt: 'Baixar JPG',
  png: 'Download PNG', // 05 v1.9 F2
  png_pt: 'Baixar PNG', // 05 v1.9 F3
} as const;
