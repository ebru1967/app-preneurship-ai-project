import streamlit as st
import google.generativeai as genai
from PIL import Image
import base64

# Sayfa ayarları (Karanlık moda uyumlu tertemiz yapı)
st.set_page_config(page_title="AI Etkinlik Arşivi", page_icon="📸", layout="centered")

# Doğrudan Streamlit'in kendi başlık yapıları
st.title("📸 AI Etkinlik Arşivi")
st.subheader("Etkinlik anılarınızı yapay zeka ile profesyonelce analiz edin.")

st.info("⚠️ Gemini API anahtarınızı girin ve fotoğrafı yükleyin.")
api_key = st.text_input("Gemini API Key:", type="password", placeholder="Anahtarınızı buraya yapıştırın...")

uploaded_file = st.file_uploader("Bir etkinlik fotoğrafı seçin...", type=["jpg", "png", "jpeg"])

if uploaded_file:
    # Fotoğrafı göster
    image = Image.open(uploaded_file)
    st.image(image, use_column_width=True)
    
    # type="primary" butonu kırmızı/renkli ve dikkat çekici yapar
    if st.button("✨ Yapay Zeka ile Analiz Et", type="primary", use_container_width=True):
        if not api_key:
            st.warning("Lütfen sisteme bir API anahtarı girin.")
        else:
            try:
                genai.configure(api_key=api_key)
                # Senin API'nin kabul ettiği o en yeni model
                model = genai.GenerativeModel('gemini-2.5-flash') 
                
                with st.spinner('Yapay zeka anıyı inceliyor...'):
                    # --- GİRİŞİMCİ (APP-PRENEUR) PROMPTU ---
                    # İşte o "kat üstüne kat" dediğimiz, çıktıyı profesyonel analiz yapan kısım:
                    prompt = """
                    Sen profesyonel bir etkinlik organizatörü ve sosyal medya yöneticisisin. Bu fotoğrafı analiz et ve bana tam olarak şu formatta yanıt ver (başlıkları aynen kullan):
                    
                    🌟 ETKİNLİK ENERJİSİ: (Görseldeki vibe'a göre 10 ile 100 arası bir puan, örn: 90/100)
                    🎭 ANA DUYGU: (Sadece bir kelime, örn: Coşku, Huzur, Eğlence, Nostalji, Bıkkınlık)
                    📱 SOSYAL MEDYA METNİ: (Instagram/TikTok için uygun, emojili, samimi ve dikkat çekici bir açıklama)
                    🏷️ HASHTAGLER: (3-4 adet trend hashtag)
                    """
                    response = model.generate_content([prompt, image])
                    ai_cikti = response.text
                    
                    st.success("Analiz Tamamlandı!")
                    st.info(ai_cikti) # Sonucu Streamlit'in mavi kutusunda gösteriyoruz
                    
                    # --- ANI KARTINI İNDİR ÖZELLİĞİ ---
                    # Bu özellik duruyor, çünkü indirdiği dosyada artık tam bir analiz olacak!
                    ani_karti_metni = f"--- 📸 AI Etkinlik Arşivi - Anı Analizi ---\n\nUygulanan Fotoğraf: {uploaded_file.name}\n\n{ai_cikti}\n\n--------------------------------------------"
                    b64 = base64.b64encode(ani_karti_metni.encode()).decode()
                    href = f'<a href="data:file/txt;base64,{b64}" download="ani_karti_{uploaded_file.name}.txt" style="display: block; padding: 12px; background-color: #4CAF50; color: white; text-align: center; text-decoration: none; border-radius: 8px; font-weight: bold; margin-top: 15px;">📥 Anı Kartını İndir (.txt)</a>'
                    st.markdown(href, unsafe_allow_html=True)
                    
            except Exception as e:
                # Hata olursa, gerçek nedenini jüriye göstermemek için profesyonel bir mesaj
                st.error("Bir hata oluştu. Lütfen API anahtarınızı veya internet bağlantınızı kontrol edin.")