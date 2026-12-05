"""مولّد تلقائياً — مكتبة python_ffmpeg لـ APL.

مكتبة ffmpeg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ffmpeg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_FFMPEG_FUNCS = {
    "فمبيج_إحصاءات_إحصاءات": "ffmpeg.statistics.Statistics",
    "فمبيج_إحصاءات_إحصاءات_فروم_سطر": "ffmpeg.statistics.Statistics.from_line",
    "فمبيج_اسينسيو_فمبيج_F_فمبيج": "ffmpeg.asyncio.ffmpeg.FFmpeg",
    "فمبيج_اسينسيو_فمبيج_F_فمبيج_اوتبوت": "ffmpeg.asyncio.ffmpeg.FFmpeg.output",
    "فمبيج_اسينسيو_فمبيج_F_فمبيج_تيرمينات": "ffmpeg.asyncio.ffmpeg.FFmpeg.terminate",
    "فمبيج_اسينسيو_فمبيج_F_فمبيج_خيار": "ffmpeg.asyncio.ffmpeg.FFmpeg.option",
    "فمبيج_اسينسيو_فمبيج_F_فمبيج_يكسيكوت": "ffmpeg.asyncio.ffmpeg.FFmpeg.execute",
    "فمبيج_اسينسيو_فمبيج_F_فمبيج_ينبوت": "ffmpeg.asyncio.ffmpeg.FFmpeg.input",
    "فمبيج_اسينسيو_وتيلس_إنشاء_سوبروسيس": "ffmpeg.asyncio.utils.create_subprocess",
    "فمبيج_اسينسيو_وتيلس_اقرأ_تدفق": "ffmpeg.asyncio.utils.read_stream",
    "فمبيج_اسينسيو_وتيلس_ريدلينيس": "ffmpeg.asyncio.utils.readlines",
    "فمبيج_اسينسيو_وتيلس_ينسور_تدفق_ريدير": "ffmpeg.asyncio.utils.ensure_stream_reader",
    "فمبيج_بروتوكول_F_فمبيج_بروتوكول": "ffmpeg.protocol.FFmpegProtocol",
    "فمبيج_بروتوكول_F_فمبيج_بروتوكول_اوتبوت": "ffmpeg.protocol.FFmpegProtocol.output",
    "فمبيج_بروتوكول_F_فمبيج_بروتوكول_تيرمينات": "ffmpeg.protocol.FFmpegProtocol.terminate",
    "فمبيج_بروتوكول_F_فمبيج_بروتوكول_خيار": "ffmpeg.protocol.FFmpegProtocol.option",
    "فمبيج_بروتوكول_F_فمبيج_بروتوكول_عند": "ffmpeg.protocol.FFmpegProtocol.on",
    "فمبيج_بروتوكول_F_فمبيج_بروتوكول_يكسيكوت": "ffmpeg.protocol.FFmpegProtocol.execute",
    "فمبيج_بروتوكول_F_فمبيج_بروتوكول_يميت": "ffmpeg.protocol.FFmpegProtocol.emit",
    "فمبيج_بروتوكول_F_فمبيج_بروتوكول_ينبوت": "ffmpeg.protocol.FFmpegProtocol.input",
    "فمبيج_بروجريس_بروجريس": "ffmpeg.progress.Progress",
    "فمبيج_بروجريس_تراكير": "ffmpeg.progress.Tracker",
    "فمبيج_خيارات_خيار": "ffmpeg.options.Option",
    "فمبيج_خيارات_خيار_بويلد": "ffmpeg.options.Option.build",
    "فمبيج_خيارات_خيارات": "ffmpeg.options.Options",
    "فمبيج_خيارات_خيارات_اوتبوت": "ffmpeg.options.Options.output",
    "فمبيج_خيارات_خيارات_بويلد": "ffmpeg.options.Options.build",
    "فمبيج_خيارات_خيارات_خيار": "ffmpeg.options.Options.option",
    "فمبيج_خيارات_خيارات_ينبوت": "ffmpeg.options.Options.input",
    "فمبيج_فمبيج_F_فمبيج": "ffmpeg.ffmpeg.FFmpeg",
    "فمبيج_فمبيج_F_فمبيج_اوتبوت": "ffmpeg.ffmpeg.FFmpeg.output",
    "فمبيج_فمبيج_F_فمبيج_تيرمينات": "ffmpeg.ffmpeg.FFmpeg.terminate",
    "فمبيج_فمبيج_F_فمبيج_خيار": "ffmpeg.ffmpeg.FFmpeg.option",
    "فمبيج_فمبيج_F_فمبيج_يكسيكوت": "ffmpeg.ffmpeg.FFmpeg.execute",
    "فمبيج_فمبيج_F_فمبيج_ينبوت": "ffmpeg.ffmpeg.FFmpeg.input",
    "فمبيج_ملف_اوتبوت_ملف": "ffmpeg.file.OutputFile",
    "فمبيج_ملف_اوتبوت_ملف_بويلد": "ffmpeg.file.OutputFile.build",
    "فمبيج_ملف_ملف": "ffmpeg.file.File",
    "فمبيج_ملف_ملف_بويلد": "ffmpeg.file.File.build",
    "فمبيج_ملف_ينبوت_ملف": "ffmpeg.file.InputFile",
    "فمبيج_ملف_ينبوت_ملف_بويلد": "ffmpeg.file.InputFile.build",
    "فمبيج_وتيلس_إنشاء_سوبروسيس": "ffmpeg.utils.create_subprocess",
    "فمبيج_وتيلس_اقرأ_تدفق": "ffmpeg.utils.read_stream",
    "فمبيج_وتيلس_بارس_حجم": "ffmpeg.utils.parse_size",
    "فمبيج_وتيلس_بارس_وقت": "ffmpeg.utils.parse_time",
    "فمبيج_وتيلس_ريدلينيس": "ffmpeg.utils.readlines",
    "فمبيج_وتيلس_هل_نوافذ": "ffmpeg.utils.is_windows",
    "فمبيج_وتيلس_ينسور_يو": "ffmpeg.utils.ensure_io",
    "فمبيج_يرورس_F_فمبيج_الريدي_يكسيكوتيد": "ffmpeg.errors.FFmpegAlreadyExecuted",
    "فمبيج_يرورس_F_فمبيج_خطأ": "ffmpeg.errors.FFmpegError",
    "فمبيج_يرورس_F_فمبيج_خطأ_إنشاء": "ffmpeg.errors.FFmpegError.create",
    "فمبيج_يرورس_F_فمبيج_ملف_نوت_فاوند": "ffmpeg.errors.FFmpegFileNotFound",
    "فمبيج_يرورس_F_فمبيج_ونسوبورتيد_كوديك": "ffmpeg.errors.FFmpegUnsupportedCodec",
    "فمبيج_يرورس_F_فمبيج_ينفاليد_كوماند": "ffmpeg.errors.FFmpegInvalidCommand",
}

PYTHON_FFMPEG_CONSTS = {
    "فمبيج_ملف_TYPE_تشيكينج": "ffmpeg.file.TYPE_CHECKING",
}

IMPORT_MODULES = ['ffmpeg', 'ffmpeg.asyncio.ffmpeg', 'ffmpeg.asyncio.utils', 'ffmpeg.errors', 'ffmpeg.ffmpeg', 'ffmpeg.file', 'ffmpeg.options', 'ffmpeg.progress', 'ffmpeg.protocol', 'ffmpeg.statistics', 'ffmpeg.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ffmpeg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_FFMPEG_HELP = [
    "# python_ffmpeg - مكتبة ffmpeg للغة APL",
]

_PYTHON_FFMPEG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_ffmpeg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_FFMPEG_CONSTS:
        return PYTHON_FFMPEG_CONSTS[word]
    if word in PYTHON_FFMPEG_FUNCS:
        return PYTHON_FFMPEG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_FFMPEG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_FFMPEG_TOKEN.sub(_python_ffmpeg_replace, text)
