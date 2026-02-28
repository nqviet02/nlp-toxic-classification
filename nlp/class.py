import re

# =========================
# 1. KEYWORD LIST
# =========================

profanity_keywords = [
    "đéo","deo","dell",
    "cặc","cak","cac",
    "lồn","lon","l","clm",
    "vl","vcl","vkl",
    "đm","dm","đmm",'dcm',
    "địt","dit",'djt','đcu','çmn','çmrn','çm','đcmn','đcmr','đcn',
    "mẹ mày","má mày",
    "con mẹ","óc chó",
    "cc","cl"
]

threat_keywords = [
    "giết","giết mày",
    "đập chết","chém chết",
    "xử mày","cho mày chết",
    "bắn","đâm",
    "liệu hồn",
    "coi chừng",
    "biết tay tao",
    "tìm tới nhà",
    "bay màu"
]

hate_keywords = [
    "bọn mọi",
    "bọn súc vật",
    "lũ chó",
    "lũ rác",
    "rác xã hội",
    "bọn này nên chết",
    "đám này nên biến mất",
    "đồ súc sinh",
    "bọn vô học",
    'parky', 'parkyy', 'parkyyy',
    'namky', 'namkyy', 'namkyyy',
    '36', 'hoa thánh quế', 'rau má', 'thanh hóa', 'thôn hóa lành'
]

abusive_keywords = [
    "ngu","óc chó","não tàn",'nguu','nguu','đần','ngo'
    "vô học","mất dạy",
    "đồ rác","phế vật",
    "không có não",
    "con chó","thằng chó",
    "con điên","thằng điên",
    "ăn hại",
    "đần","đần độn"
]

# =========================
# 2. CLEAN TEXT
# =========================

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text

# =========================
# 3. LABEL FUNCTION
# =========================

def label_comment(comment):
    comment = clean_text(comment)

    labels = {
        "Hate": 0,
        "Threat": 0,
        "Abusive": 0,
        "Profanity": 0
    }

    if any(word in comment for word in profanity_keywords):
        labels["Profanity"] = 1

    if any(word in comment for word in threat_keywords):
        labels["Threat"] = 1

    if any(word in comment for word in hate_keywords):
        labels["Hate"] = 1

    if any(word in comment for word in abusive_keywords):
        labels["Abusive"] = 1

    return labels

# =========================
# 4. TEST
# =========================

test_comments = [
    "Mày ngu vl",
    "Tao giết mày bây giờ",
    "Bọn này là rác xã hội",
    "Đéo hiểu nổi thằng này"
]

for c in test_comments:
    print(c)
    print(label_comment(c))
    print("------")