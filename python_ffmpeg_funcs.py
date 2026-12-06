"""مولّد تلقائياً — مكتبة python_ffmpeg لـ APL.

مكتبة python_ffmpeg — مكتبة ffmpeg للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ffmpeg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_FFMPEG_FUNCS = {
    "فمبيج_داج_توبو_رتّب": "ffmpeg.dag.topo_sort",
    "فمبيج_داج_جلب_اوتجوينج_يدجيس": "ffmpeg.dag.get_outgoing_edges",
    "فمبيج_داج_جلب_ينكومينج_يدجيس": "ffmpeg.dag.get_incoming_edges",
    "فمبيج_داج_داج_نود": "ffmpeg.dag.DagNode",
    "فمبيج_داج_داج_يدج": "ffmpeg.dag.DagEdge",
    "فمبيج_داج_كوارج_ريبر_نود": "ffmpeg.dag.KwargReprNode",
    "فمبيج_داج_كوارج_ريبر_نود_لونج_ريبر": "ffmpeg.dag.KwargReprNode.long_repr",
    "فمبيج_نوديس_اوتبوت_تدفق": "ffmpeg.nodes.OutputStream",
    "فمبيج_نوديس_اوتبوت_تدفق_جلب_ارجس": "ffmpeg.nodes.OutputStream.get_args",
    "فمبيج_نوديس_اوتبوت_تدفق_جلوبال_ارجس": "ffmpeg.nodes.OutputStream.global_args",
    "فمبيج_نوديس_اوتبوت_تدفق_شغّل": "ffmpeg.nodes.OutputStream.run",
    "فمبيج_نوديس_اوتبوت_تدفق_شغّل_اسينك": "ffmpeg.nodes.OutputStream.run_async",
    "فمبيج_نوديس_اوتبوت_تدفق_كومبيل": "ffmpeg.nodes.OutputStream.compile",
    "فمبيج_نوديس_اوتبوت_تدفق_ميرج_اوتبوتس": "ffmpeg.nodes.OutputStream.merge_outputs",
    "فمبيج_نوديس_اوتبوت_تدفق_وفيروريت_اوتبوت": "ffmpeg.nodes.OutputStream.overwrite_output",
    "فمبيج_نوديس_اوتبوت_نود": "ffmpeg.nodes.OutputNode",
    "فمبيج_نوديس_اوتبوت_وبيراتور": "ffmpeg.nodes.output_operator",
    "فمبيج_نوديس_تدفق": "ffmpeg.nodes.Stream",
    "فمبيج_نوديس_تدفق_عرض": "ffmpeg.nodes.Stream.view",
    "فمبيج_نوديس_تدفق_وبيراتور": "ffmpeg.nodes.stream_operator",
    "فمبيج_نوديس_جلب_تدفق_سبيك_نوديس": "ffmpeg.nodes.get_stream_spec_nodes",
    "فمبيج_نوديس_جلب_تدفق_طبّق": "ffmpeg.nodes.get_stream_map",
    "فمبيج_نوديس_جلب_تدفق_طبّق_نوديس": "ffmpeg.nodes.get_stream_map_nodes",
    "فمبيج_نوديس_جلوبال_نود": "ffmpeg.nodes.GlobalNode",
    "فمبيج_نوديس_صفّي_نود": "ffmpeg.nodes.FilterNode",
    "فمبيج_نوديس_صفّي_وبيراتور": "ffmpeg.nodes.filter_operator",
    "فمبيج_نوديس_فيلتيرابل_تدفق": "ffmpeg.nodes.FilterableStream",
    "فمبيج_نوديس_فيلتيرابل_تدفق_اسبليت": "ffmpeg.nodes.FilterableStream.asplit",
    "فمبيج_نوديس_فيلتيرابل_تدفق_اوتبوت": "ffmpeg.nodes.FilterableStream.output",
    "فمبيج_نوديس_فيلتيرابل_تدفق_تريم": "ffmpeg.nodes.FilterableStream.trim",
    "فمبيج_نوديس_فيلتيرابل_تدفق_دراوبوكس": "ffmpeg.nodes.FilterableStream.drawbox",
    "فمبيج_نوديس_فيلتيرابل_تدفق_دراوتيكست": "ffmpeg.nodes.FilterableStream.drawtext",
    "فمبيج_نوديس_فيلتيرابل_تدفق_زومبان": "ffmpeg.nodes.FilterableStream.zoompan",
    "فمبيج_نوديس_فيلتيرابل_تدفق_سيتبتس": "ffmpeg.nodes.FilterableStream.setpts",
    "فمبيج_نوديس_فيلتيرابل_تدفق_صفّي": "ffmpeg.nodes.FilterableStream.filter",
    "فمبيج_نوديس_فيلتيرابل_تدفق_صفّي_2": "ffmpeg.nodes.FilterableStream.filter_",
    "فمبيج_نوديس_فيلتيرابل_تدفق_صفّي_مولتي_اوتبوت": "ffmpeg.nodes.FilterableStream.filter_multi_output",
    "فمبيج_نوديس_فيلتيرابل_تدفق_فليب": "ffmpeg.nodes.FilterableStream.vflip",
    "فمبيج_نوديس_فيلتيرابل_تدفق_قسّم": "ffmpeg.nodes.FilterableStream.split",
    "فمبيج_نوديس_فيلتيرابل_تدفق_كروب": "ffmpeg.nodes.FilterableStream.crop",
    "فمبيج_نوديس_فيلتيرابل_تدفق_كولورتشانيلميكسير": "ffmpeg.nodes.FilterableStream.colorchannelmixer",
    "فمبيج_نوديس_فيلتيرابل_تدفق_كونكات": "ffmpeg.nodes.FilterableStream.concat",
    "فمبيج_نوديس_فيلتيرابل_تدفق_هفليب": "ffmpeg.nodes.FilterableStream.hflip",
    "فمبيج_نوديس_فيلتيرابل_تدفق_هوي": "ffmpeg.nodes.FilterableStream.hue",
    "فمبيج_نوديس_فيلتيرابل_تدفق_وفيرلي": "ffmpeg.nodes.FilterableStream.overlay",
    "فمبيج_نوديس_ميرج_اوتبوتس_نود": "ffmpeg.nodes.MergeOutputsNode",
    "فمبيج_نوديس_نود": "ffmpeg.nodes.Node",
    "فمبيج_نوديس_نود_تدفق": "ffmpeg.nodes.Node.stream",
    "فمبيج_نوديس_ينبوت_نود": "ffmpeg.nodes.InputNode",
}

PYTHON_FFMPEG_CONSTS = {
}

IMPORT_MODULES = ['ffmpeg', 'ffmpeg.dag', 'ffmpeg.nodes']
IMPORT_CHECK = r"(?<![\w.])(?:ffmpeg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_FFMPEG_HELP = [
    "# python_ffmpeg - مكتبة python_ffmpeg — مكتبة ffmpeg للغة APL للغة APL",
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
