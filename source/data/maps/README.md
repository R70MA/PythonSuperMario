# مجلد data/maps

ملفات JSON للخرائط. أهم المفاتيح (راجع constants.py):
- image_name: اسم صورة الخلفية من resources/graphics.
- maps: قائمة مقاطع الخريطة [{start_x,end_x,player_x,player_y}].
- ground/step/pipe/slider: مجالات تصادم وثوابت الحركة.
- brick/box: تعريف الطوب والصناديق وأنواعها.
- coin: عملات ثابتة.
- enemy: مجموعات أعداء بحسب الموقع.
- checkpoint: أحداث انتقالية (علم/قلعة/أعداء/أنبوب...).
- flagpole: مكوّنات سارية العلم.
