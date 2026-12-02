# sticker-size-check

Tiny stdlib-only Python script that checks PNG sticker files against the size rules of Telegram, LINE and WhatsApp packs before you upload them.

```
python3 sticker_size_check.py telegram my_pack/
python3 sticker_size_check.py line stickers/01.png
```

Exit code is 1 if any file fails. Platform rules change, so confirm against the official docs before submitting.

Made while building free cute sticker packs at [Cute Sticker Pals](https://cutestickerpals.com/).
