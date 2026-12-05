# مكتبة python_ffmpeg للغة APL

مكتبة ffmpeg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ffmpeg`.

## التثبيت

```
عمار مكتبة تحميل python_ffmpeg
```

أو من داخل مشروعك:

```apl
استورد ffmpeg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ffmpeg`، فلازم تكون متسطبة:

```
pip install python-ffmpeg
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 54، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فمبيج_إحصاءات_إحصاءات` | `ffmpeg.statistics.Statistics` | دالة |
| `فمبيج_إحصاءات_إحصاءات_فروم_سطر` | `ffmpeg.statistics.Statistics.from_line` | دالة |
| `فمبيج_اسينسيو_فمبيج_F_فمبيج` | `ffmpeg.asyncio.ffmpeg.FFmpeg` | دالة |
| `فمبيج_اسينسيو_فمبيج_F_فمبيج_اوتبوت` | `ffmpeg.asyncio.ffmpeg.FFmpeg.output` | دالة |
| `فمبيج_اسينسيو_فمبيج_F_فمبيج_تيرمينات` | `ffmpeg.asyncio.ffmpeg.FFmpeg.terminate` | دالة |
| `فمبيج_اسينسيو_فمبيج_F_فمبيج_خيار` | `ffmpeg.asyncio.ffmpeg.FFmpeg.option` | دالة |
| `فمبيج_اسينسيو_فمبيج_F_فمبيج_يكسيكوت` | `ffmpeg.asyncio.ffmpeg.FFmpeg.execute` | دالة |
| `فمبيج_اسينسيو_فمبيج_F_فمبيج_ينبوت` | `ffmpeg.asyncio.ffmpeg.FFmpeg.input` | دالة |
| `فمبيج_اسينسيو_وتيلس_إنشاء_سوبروسيس` | `ffmpeg.asyncio.utils.create_subprocess` | دالة |
| `فمبيج_اسينسيو_وتيلس_اقرأ_تدفق` | `ffmpeg.asyncio.utils.read_stream` | دالة |
| `فمبيج_اسينسيو_وتيلس_ريدلينيس` | `ffmpeg.asyncio.utils.readlines` | دالة |
| `فمبيج_اسينسيو_وتيلس_ينسور_تدفق_ريدير` | `ffmpeg.asyncio.utils.ensure_stream_reader` | دالة |
| `فمبيج_بروتوكول_F_فمبيج_بروتوكول` | `ffmpeg.protocol.FFmpegProtocol` | دالة |
| `فمبيج_بروتوكول_F_فمبيج_بروتوكول_اوتبوت` | `ffmpeg.protocol.FFmpegProtocol.output` | دالة |
| `فمبيج_بروتوكول_F_فمبيج_بروتوكول_تيرمينات` | `ffmpeg.protocol.FFmpegProtocol.terminate` | دالة |
| `فمبيج_بروتوكول_F_فمبيج_بروتوكول_خيار` | `ffmpeg.protocol.FFmpegProtocol.option` | دالة |
| `فمبيج_بروتوكول_F_فمبيج_بروتوكول_عند` | `ffmpeg.protocol.FFmpegProtocol.on` | دالة |
| `فمبيج_بروتوكول_F_فمبيج_بروتوكول_يكسيكوت` | `ffmpeg.protocol.FFmpegProtocol.execute` | دالة |
| `فمبيج_بروتوكول_F_فمبيج_بروتوكول_يميت` | `ffmpeg.protocol.FFmpegProtocol.emit` | دالة |
| `فمبيج_بروتوكول_F_فمبيج_بروتوكول_ينبوت` | `ffmpeg.protocol.FFmpegProtocol.input` | دالة |
| `فمبيج_بروجريس_بروجريس` | `ffmpeg.progress.Progress` | دالة |
| `فمبيج_بروجريس_تراكير` | `ffmpeg.progress.Tracker` | دالة |
| `فمبيج_خيارات_خيار` | `ffmpeg.options.Option` | دالة |
| `فمبيج_خيارات_خيار_بويلد` | `ffmpeg.options.Option.build` | دالة |
| `فمبيج_خيارات_خيارات` | `ffmpeg.options.Options` | دالة |
| `فمبيج_خيارات_خيارات_اوتبوت` | `ffmpeg.options.Options.output` | دالة |
| `فمبيج_خيارات_خيارات_بويلد` | `ffmpeg.options.Options.build` | دالة |
| `فمبيج_خيارات_خيارات_خيار` | `ffmpeg.options.Options.option` | دالة |
| `فمبيج_خيارات_خيارات_ينبوت` | `ffmpeg.options.Options.input` | دالة |
| `فمبيج_فمبيج_F_فمبيج` | `ffmpeg.ffmpeg.FFmpeg` | دالة |
| `فمبيج_فمبيج_F_فمبيج_اوتبوت` | `ffmpeg.ffmpeg.FFmpeg.output` | دالة |
| `فمبيج_فمبيج_F_فمبيج_تيرمينات` | `ffmpeg.ffmpeg.FFmpeg.terminate` | دالة |
| `فمبيج_فمبيج_F_فمبيج_خيار` | `ffmpeg.ffmpeg.FFmpeg.option` | دالة |
| `فمبيج_فمبيج_F_فمبيج_يكسيكوت` | `ffmpeg.ffmpeg.FFmpeg.execute` | دالة |
| `فمبيج_فمبيج_F_فمبيج_ينبوت` | `ffmpeg.ffmpeg.FFmpeg.input` | دالة |
| `فمبيج_ملف_اوتبوت_ملف` | `ffmpeg.file.OutputFile` | دالة |
| `فمبيج_ملف_اوتبوت_ملف_بويلد` | `ffmpeg.file.OutputFile.build` | دالة |
| `فمبيج_ملف_ملف` | `ffmpeg.file.File` | دالة |
| `فمبيج_ملف_ملف_بويلد` | `ffmpeg.file.File.build` | دالة |
| `فمبيج_ملف_ينبوت_ملف` | `ffmpeg.file.InputFile` | دالة |
| `فمبيج_ملف_ينبوت_ملف_بويلد` | `ffmpeg.file.InputFile.build` | دالة |
| `فمبيج_وتيلس_إنشاء_سوبروسيس` | `ffmpeg.utils.create_subprocess` | دالة |
| `فمبيج_وتيلس_اقرأ_تدفق` | `ffmpeg.utils.read_stream` | دالة |
| `فمبيج_وتيلس_بارس_حجم` | `ffmpeg.utils.parse_size` | دالة |
| `فمبيج_وتيلس_بارس_وقت` | `ffmpeg.utils.parse_time` | دالة |
| `فمبيج_وتيلس_ريدلينيس` | `ffmpeg.utils.readlines` | دالة |
| `فمبيج_وتيلس_هل_نوافذ` | `ffmpeg.utils.is_windows` | دالة |
| `فمبيج_وتيلس_ينسور_يو` | `ffmpeg.utils.ensure_io` | دالة |
| `فمبيج_يرورس_F_فمبيج_الريدي_يكسيكوتيد` | `ffmpeg.errors.FFmpegAlreadyExecuted` | دالة |
| `فمبيج_يرورس_F_فمبيج_خطأ` | `ffmpeg.errors.FFmpegError` | دالة |
| `فمبيج_يرورس_F_فمبيج_خطأ_إنشاء` | `ffmpeg.errors.FFmpegError.create` | دالة |
| `فمبيج_يرورس_F_فمبيج_ملف_نوت_فاوند` | `ffmpeg.errors.FFmpegFileNotFound` | دالة |
| `فمبيج_يرورس_F_فمبيج_ونسوبورتيد_كوديك` | `ffmpeg.errors.FFmpegUnsupportedCodec` | دالة |
| `فمبيج_يرورس_F_فمبيج_ينفاليد_كوماند` | `ffmpeg.errors.FFmpegInvalidCommand` | دالة |
| `فمبيج_ملف_TYPE_تشيكينج` | `ffmpeg.file.TYPE_CHECKING` | ثابت |
