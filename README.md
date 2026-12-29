Last updated: 2026-12-06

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

**49 عنصراً عربياً** (الدوال: 49، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فمبيج_داج_توبو_رتّب` | `ffmpeg.dag.topo_sort` | دالة |
| `فمبيج_داج_جلب_اوتجوينج_يدجيس` | `ffmpeg.dag.get_outgoing_edges` | دالة |
| `فمبيج_داج_جلب_ينكومينج_يدجيس` | `ffmpeg.dag.get_incoming_edges` | دالة |
| `فمبيج_داج_داج_نود` | `ffmpeg.dag.DagNode` | دالة |
| `فمبيج_داج_داج_يدج` | `ffmpeg.dag.DagEdge` | دالة |
| `فمبيج_داج_كوارج_ريبر_نود` | `ffmpeg.dag.KwargReprNode` | دالة |
| `فمبيج_داج_كوارج_ريبر_نود_لونج_ريبر` | `ffmpeg.dag.KwargReprNode.long_repr` | دالة |
| `فمبيج_نوديس_اوتبوت_تدفق` | `ffmpeg.nodes.OutputStream` | دالة |
| `فمبيج_نوديس_اوتبوت_تدفق_جلب_ارجس` | `ffmpeg.nodes.OutputStream.get_args` | دالة |
| `فمبيج_نوديس_اوتبوت_تدفق_جلوبال_ارجس` | `ffmpeg.nodes.OutputStream.global_args` | دالة |
| `فمبيج_نوديس_اوتبوت_تدفق_شغّل` | `ffmpeg.nodes.OutputStream.run` | دالة |
| `فمبيج_نوديس_اوتبوت_تدفق_شغّل_اسينك` | `ffmpeg.nodes.OutputStream.run_async` | دالة |
| `فمبيج_نوديس_اوتبوت_تدفق_كومبيل` | `ffmpeg.nodes.OutputStream.compile` | دالة |
| `فمبيج_نوديس_اوتبوت_تدفق_ميرج_اوتبوتس` | `ffmpeg.nodes.OutputStream.merge_outputs` | دالة |
| `فمبيج_نوديس_اوتبوت_تدفق_وفيروريت_اوتبوت` | `ffmpeg.nodes.OutputStream.overwrite_output` | دالة |
| `فمبيج_نوديس_اوتبوت_نود` | `ffmpeg.nodes.OutputNode` | دالة |
| `فمبيج_نوديس_اوتبوت_وبيراتور` | `ffmpeg.nodes.output_operator` | دالة |
| `فمبيج_نوديس_تدفق` | `ffmpeg.nodes.Stream` | دالة |
| `فمبيج_نوديس_تدفق_عرض` | `ffmpeg.nodes.Stream.view` | دالة |
| `فمبيج_نوديس_تدفق_وبيراتور` | `ffmpeg.nodes.stream_operator` | دالة |
| `فمبيج_نوديس_جلب_تدفق_سبيك_نوديس` | `ffmpeg.nodes.get_stream_spec_nodes` | دالة |
| `فمبيج_نوديس_جلب_تدفق_طبّق` | `ffmpeg.nodes.get_stream_map` | دالة |
| `فمبيج_نوديس_جلب_تدفق_طبّق_نوديس` | `ffmpeg.nodes.get_stream_map_nodes` | دالة |
| `فمبيج_نوديس_جلوبال_نود` | `ffmpeg.nodes.GlobalNode` | دالة |
| `فمبيج_نوديس_صفّي_نود` | `ffmpeg.nodes.FilterNode` | دالة |
| `فمبيج_نوديس_صفّي_وبيراتور` | `ffmpeg.nodes.filter_operator` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق` | `ffmpeg.nodes.FilterableStream` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_اسبليت` | `ffmpeg.nodes.FilterableStream.asplit` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_اوتبوت` | `ffmpeg.nodes.FilterableStream.output` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_تريم` | `ffmpeg.nodes.FilterableStream.trim` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_دراوبوكس` | `ffmpeg.nodes.FilterableStream.drawbox` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_دراوتيكست` | `ffmpeg.nodes.FilterableStream.drawtext` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_زومبان` | `ffmpeg.nodes.FilterableStream.zoompan` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_سيتبتس` | `ffmpeg.nodes.FilterableStream.setpts` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_صفّي` | `ffmpeg.nodes.FilterableStream.filter` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_صفّي_2` | `ffmpeg.nodes.FilterableStream.filter_` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_صفّي_مولتي_اوتبوت` | `ffmpeg.nodes.FilterableStream.filter_multi_output` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_فليب` | `ffmpeg.nodes.FilterableStream.vflip` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_قسّم` | `ffmpeg.nodes.FilterableStream.split` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_كروب` | `ffmpeg.nodes.FilterableStream.crop` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_كولورتشانيلميكسير` | `ffmpeg.nodes.FilterableStream.colorchannelmixer` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_كونكات` | `ffmpeg.nodes.FilterableStream.concat` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_هفليب` | `ffmpeg.nodes.FilterableStream.hflip` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_هوي` | `ffmpeg.nodes.FilterableStream.hue` | دالة |
| `فمبيج_نوديس_فيلتيرابل_تدفق_وفيرلي` | `ffmpeg.nodes.FilterableStream.overlay` | دالة |
| `فمبيج_نوديس_ميرج_اوتبوتس_نود` | `ffmpeg.nodes.MergeOutputsNode` | دالة |
| `فمبيج_نوديس_نود` | `ffmpeg.nodes.Node` | دالة |
| `فمبيج_نوديس_نود_تدفق` | `ffmpeg.nodes.Node.stream` | دالة |
| `فمبيج_نوديس_ينبوت_نود` | `ffmpeg.nodes.InputNode` | دالة |
