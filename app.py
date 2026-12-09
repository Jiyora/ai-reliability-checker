import streamlit as st
import re

st.set_page_config(
    page_title="بررسی اعتبار پاسخ هوش مصنوعی",
    page_icon="🔎",
    layout="centered"
)

knowledge_base = {
    "کره‌ی زمین": {
        "fact": "زمین به دور خورشید می‌چرخد.",
        "source": "ناسا - بخش کاوش منظومه شمسی"
    },
    "ماه": {
        "fact": "ماه قمر طبیعی زمین است و ستاره نیست.",
        "source": "ناسا - اطلاعات ماه"
    },
    "آب": {
        "fact": "آب از هیدروژن و اکسیژن تشکیل شده و فرمول شیمیایی آن H2O است.",
        "source": "سازمان زمین‌شناسی آمریکا - دانش آب"
    }
}

def split_into_claims(text):
    claims = re.split(r'(?<=[.!؟])\s+', text.strip())
    return [claim for claim in claims if claim]

def verify_claim(claim):
    normalized_claim = claim.replace("ي", "ی").replace("ك", "ک").strip()

    if "ماه" in normalized_claim:
        information = knowledge_base["ماه"]

        if "قمر طبیعی" in normalized_claim:
            status = "پشتیبانی‌شده"
        elif "ستاره" in normalized_claim and "نیست" not in normalized_claim:
            status = "متناقض"
        else:
            status = "نیازمند بررسی"

    elif "زمین" in normalized_claim:
        earth_key = next(key for key in knowledge_base if "زمین" in key)
        information = knowledge_base[earth_key]

        if "به دور خورشید" in normalized_claim:
            status = "پشتیبانی‌شده"
        else:
            status = "نیازمند بررسی"

    elif "آب" in normalized_claim:
        information = knowledge_base["آب"]

        if "هیدروژن" in normalized_claim and "اکسیژن" in normalized_claim:
            status = "پشتیبانی‌شده"
        else:
            status = "نیازمند بررسی"

    else:
        information = None
        status = "نیازمند بررسی"

    return status, information


st.title("🔎 بررسی اعتبار پاسخ هوش مصنوعی")
st.write("متن پاسخ هوش مصنوعی را وارد کنید تا ادعاهای آن بررسی شوند.")

answer = st.text_area(
    "متن پاسخ:",
    placeholder="متن پاسخ هوش مصنوعی را اینجا وارد کنید..."
)


if st.button("بررسی اعتبار پاسخ"):
    if answer.strip():
        claims = split_into_claims(answer)

        for i, claim in enumerate(claims, start=1):
            status, information = verify_claim(claim)

            st.subheader(f"ادعای شماره {i}")
            st.write(claim)

            st.write(f"**نتیجه: {status}**")

            if information and status != "نیازمند بررسی":
                st.write(f"اطلاعات مرجع: {information['fact']}")
                st.caption(f"منبع: {information['source']}")

            st.divider()
    else:
        st.warning("لطفاً ابتدا یک متن وارد کنید.")

