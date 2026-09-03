def predict_size(height, weight, chest=0):
    if height < 160:
        return "S (Small)"
    elif height < 175:
        if weight < 65:
            return "M (Medium)"
        else:
            return "L (Large)"
    else:
        if weight < 75:
            return "XL (Extra Large)"
        else:
            return "XXL (Double Extra Large)"

def predict_fabric(activity, climate, lang='ar'):
    if lang == 'en':
        if climate == "hot":
            return "Cool & Breathable Mesh"
        elif climate == "cold":
            return "Fleece / Thermal"
        else:
            return "Moisture-wicking Polyester" if activity in ["running", "gym"] else "Cotton-Elastane blend"
    else:
        if climate == "hot":
            return "قطن مبرد أو قماش شبكي (Breathable Mesh)"
        elif climate == "cold":
            return "فليس أو صوف حراري (Fleece / Thermal)"
        else:
            return "بوليستر ماص للعرق (Moisture-wicking Polyester)" if activity in ["running", "gym"] else "مزيج قطن وإيلاستين (Cotton-Elastane blend)"

def predict_design(activity, lang='ar', garment='any'):
    if garment == 'any':
        if activity == "running":
            design = "ملابس جري خفيفة ومناسبة للحركة"
        elif activity == "yoga":
            design = "ملابس يوغا مرنة ومريحة"
        elif activity == "football":
            design = "ملابس كرة قدم واسعة ومريحة"
        else:
            design = "ملابس رياضية عامة"
    else:
        garment_map = {
            'shoes': {
                'running': 'حذاء جري خفيف مع توسيد',
                'yoga': 'حذاء يوغا مرن ومسطح',
                'football': 'حذاء كرة قدم مع مرابط',
                'gym': 'حذاء جيم متعدد الاستخدامات'
            },
            'tshirt': {
                'running': 'قميص جري ماص للعرق',
                'yoga': 'قميص يوغا قطني واسع',
                'football': 'قميص كرة قدم خفيف',
                'gym': 'قميص جيم بقصة رياضية'
            },
            'jacket': {
                'running': 'جاكيت جري خفيف ضد الريح',
                'yoga': 'جاكيت يوغا مريح',
                'football': 'جاكيت كرة قدم دافئ',
                'gym': 'جاكيت جيم خفيف'
            },
            'pants': {
                'running': 'سروال جري طويل بمرونة',
                'yoga': 'بنطلون يوغا عالي الخصر',
                'football': 'سروال كرة قدم واسع',
                'gym': 'سروال جيم مرن'
            }
        }
        design = garment_map.get(garment, {}).get(activity, 'ملابس رياضية')

    if lang == 'en':
        design_en = {
            'ملابس جري خفيفة': 'Light running wear',
            'ملابس يوغا مرنة': 'Flexible yoga wear',
            'ملابس كرة قدم واسعة': 'Loose football wear',
            'ملابس رياضية عامة': 'General sportswear',
            'حذاء جري خفيف مع توسيد': 'Light cushioned running shoes',
            'حذاء يوغا مرن ومسطح': 'Flexible flat yoga shoes',
            'حذاء كرة قدم مع مرابط': 'Football boots with studs',
            'حذاء جيم متعدد الاستخدامات': 'Versatile gym shoes',
            'قميص جري ماص للعرق': 'Moisture-wicking running shirt',
            'قميص يوغا قطني واسع': 'Loose cotton yoga shirt',
            'قميص كرة قدم خفيف': 'Light football shirt',
            'قميص جيم بقصة رياضية': 'Athletic fit gym shirt',
            'جاكيت جري خفيف ضد الريح': 'Light windproof running jacket',
            'جاكيت يوغا مريح': 'Comfortable yoga jacket',
            'جاكيت كرة قدم دافئ': 'Warm football jacket',
            'جاكيت جيم خفيف': 'Light gym jacket',
            'سروال جري طويل بمرونة': 'Flexible long running pants',
            'بنطلون يوغا عالي الخصر': 'High-waist yoga pants',
            'سروال كرة قدم واسع': 'Loose football pants',
            'سروال جيم مرن': 'Flexible gym pants',
        }
        return design_en.get(design, design)
    return design

def get_advice(activity, climate, lang='ar'):
    if lang == 'en':
        if climate == "hot" and activity == "running":
            return "Choose light colors to reflect sun, and wear a cap"
        elif climate == "cold":
            return "Layer up: cotton base + thermal outer layer"
        else:
            return "Ensure clothes don't restrict your movement during exercise"
    else:
        if climate == "hot" and activity == "running":
            return "اختاري ألوان فاتحة تعكس الشمس، واحرصي على ارتداء قبعة"
        elif climate == "cold":
            return "ارتدي طبقات: الطبقة الأولى قطن، والثانية قماش حراري"
        else:
            return "تأكدي من أن الملابس لا تقيد حركتك أثناء التمرين"