import pandas as pd
import re
from transformers import MarianMTModel, MarianTokenizer

# ---------- 1. Завантаження датасету ----------
# df_origin = pd.read_csv('train_real.csv')
#
# df = df_origin[["body", "label"]]
#
# df = df.head(20)
#
# # ---------- 2. Функції захисту URL та email ----------
# URL_PATTERN = r"(https?://\S+)"
# EMAIL_PATTERN = r"[\w\.-]+@[\w\.-]+\.\w+"
#
# def protect_tokens(text):
#     urls = re.findall(URL_PATTERN, text)
#     emails = re.findall(EMAIL_PATTERN, text)
#
#     for i, url in enumerate(urls):
#         text = text.replace(url, f"<URL_{i}>")
#     for i, email in enumerate(emails):
#         text = text.replace(email, f"<EMAIL_{i}>")
#
#     return text, urls, emails
#
# def restore_tokens(text, urls, emails):
#     for i, url in enumerate(urls):
#         text = text.replace(f"<URL_{i}>", url)
#     for i, email in enumerate(emails):
#         text = text.replace(f"<EMAIL_{i}>", email)
#     return text
#
# # ---------- 3. Завантаження моделей ----------
# def load_translator(model_name):
#     tokenizer = MarianTokenizer.from_pretrained(model_name)
#     model = MarianMTModel.from_pretrained(model_name)
#     return tokenizer, model
#
# tokenizer_uk, model_uk = load_translator("Helsinki-NLP/opus-mt-en-uk")
# tokenizer_ru, model_ru = load_translator("Helsinki-NLP/opus-mt-en-ru")
#
# # ---------- 4. Функція перекладу ----------
# def translate(text, tokenizer, model):
#     text, urls, emails = protect_tokens(text)
#
#     inputs = tokenizer(text, return_tensors="pt", truncation=True)
#     translated = model.generate(**inputs)
#     result = tokenizer.decode(translated[0], skip_special_tokens=True)
#
#     return restore_tokens(result, urls, emails)
#
# # ---------- 5. Створення багатомовного датасету ----------
# rows = []
#
# for idx, row in df.iterrows():
#     text_en = row["body"]
#     label = row["label"]
#
#     text_uk = translate(text_en, tokenizer_uk, model_uk)
#     text_ru = translate(text_en, tokenizer_ru, model_ru)
#
#     rows.append({"id": idx, "lang": "en", "body": text_en, "label": label})
#     rows.append({"id": idx, "lang": "uk", "body": text_uk, "label": label})
#     rows.append({"id": idx, "lang": "ru", "body": text_ru, "label": label})
#
# df_multilang = pd.DataFrame(rows)
#
# # ---------- 6. Збереження ----------
#df_multilang.to_csv("phishing_emails_multilang.csv", index=False)

df = pd.read_csv("phishing_emails_multilang.csv")
#print("Готово! Створено багатомовний датасет.")
print(df.head(20).to_string())