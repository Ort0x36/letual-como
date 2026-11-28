# Site Letual Parrucchieri (prévia)

- Gerar: `python3 assets-src/build.py` (dentro de `site/`). Imagem do link: `python3 assets-src/make_og.py`.
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html` (vazio na prévia; o do salão seria `"39031261576"`).
- Horários: objeto `ORARI` (minutos desde a meia-noite, horário de Roma, 0 = domingo). Teste com `?t=10:00&d=2&data=2026-12-01`.
- Listino: os itens `.voce-l` no HTML (`data-s` nome, `data-p` preço base, `data-da` "a partir de"). A reserva e a estimativa leem dali.
- Promo Black Friday: some sozinha depois de 29/11/2026 (bloco `#promo`).
- Fotos: carrosséis do Instagram @letualparrucchieri (HD), ver `../docs/fonte-foto/`. Linha Letual: miniatura do reel de 21/11/2026.
- Logo: `assets-src/logo_paths.py`, traçado com potrace do PDF oficial do listino (`../docs/logo-trace.py`).
