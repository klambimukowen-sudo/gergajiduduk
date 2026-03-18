import streamlit as st
from deep_translator import GoogleTranslator
import io
from PIL import Image

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="HM Content Studio - Special Effects", page_icon="💥", layout="wide")

# --- DATABASE WARNA & EFEK ---
brand_colors = {
    "DeWALT": {"Utama": "Kuning & Hitam", "HEX": "#FFD700"},
    "Bosch": {"Utama": "Biru & Hijau Tua", "HEX": "#005691"},
    "Makita": {"Utama": "Biru Toska", "HEX": "#008B8B"},
    "Milwaukee": {"Utama": "Merah & Putih", "HEX": "#FF0000"},
    "Stanley": {"Utama": "Kuning & Hitam", "HEX": "#000000"},
    "Custom": {"Utama": "Warna Bebas", "HEX": "#CCCCCC"}
}

# Pilihan Efek Percikan
effect_options = {
    "Debu Putih (Minimalist Dust)": "fine white powder and minimal dust particles",
    "Percikan Api (Metal Sparks)": "bright orange glowing metal sparks and heat",
    "Serpihan Kayu (Wood Chips)": "flying wooden splinters and sawdust",
    "Cairan/Lumer (Melting/Liquid)": "dripping melted liquid and viscous splashes",
    "Serpihan Kristal (Crystal Shards)": "sharp transparent glass-like flying shards"
}

# --- HEADER ---
st.title("🎬 HM Content Studio: Special Effects Edition")
st.sidebar.header("HM MUSIC Dashboard")

uploaded_logo = st.sidebar.file_uploader("Upload Logo HM MUSIC", type=["png", "jpg"])
if uploaded_logo:
    st.sidebar.image(Image.open(uploaded_logo), use_container_width=True)

# --- FUNGSI TRANSLATE ---
def translate_text(text):
    try:
        if text: return GoogleTranslator(source='id', target='en').translate(text)
        return ""
    except: return ""

# --- INPUT SECTION ---
st.markdown("### 🛠️ Pengaturan Konten & Efek Percikan")
with st.container():
    col1, col2, col3 = st.columns(3)
    
    with col1:
        objek_id = st.text_input("Barang (Indonesia):", placeholder="Contoh: Balok Besi Putih")
        objek_en = translate_text(objek_id)
        st.caption(f"🇬🇧 English: **{objek_en}**")
        
    with col2:
        merek_pilihan = st.selectbox("Merek Alat:", list(brand_colors.keys()))
        warna_custom = st.color_picker("Warna Alat:", brand_colors[merek_pilihan]["HEX"])
        
    with col3:
        efek_pilihan = st.selectbox("Pilih Efek Percikan saat Terbelah:", list(effect_options.keys()))
        background = st.text_input("Background:", value="Industrial Workshop")

# --- PROMPT GENERATOR WITH EFFECTS ---
def generate_dynamic_cut_prompt(merek, objek_en, background, warna_hex, efek_desc):
    return (
        f"A cinematic macro photography shot, side-profile view. "
        f"A miniature {merek} miter saw with a {warna_hex} finish is in action. "
        f"The blade is shown moving from a standby raised position, slicing down through a {objek_en}. "
        f"The {objek_en} is split into two halves with a clean cross-section. "
        f"At the moment of impact, there is a dynamic explosion of {efek_desc} flying towards the camera. "
        f"Set against a {background}. Sharp focus, 8k, photorealistic, cinematic lighting, high-speed freeze frame."
    )

# --- TOMBOL GENERATE ---
st.divider()
if st.button("🚀 GENERATE KONTEN DENGAN EFEK"):
    if objek_id and background:
        # Get effect description
        selected_efek = effect_options[efek_pilihan]
        
        # 1. Generate Prompt
        visual_prompt = generate_dynamic_cut_prompt(merek_pilihan, objek_en, background, warna_custom, selected_efek)

        # 2. Judul & Deskripsi
        judul = f"EFEK {efek_pilihan.upper()}! {merek_pilihan} vs {objek_id.upper()} | Amazing Side View"
        deskripsi = (
            f"🇮🇩 [BAHASA INDONESIA]\n"
            f"Lihat efek {efek_pilihan} yang luar biasa saat gergaji {merek_pilihan} membelah {objek_id}! "
            f"Sangat memuaskan melihatnya dari samping.\n\n"
            f"🇺🇸 [ENGLISH]\n"
            f"Check out this amazing {efek_pilihan} effect as the {merek_pilihan} saw slices {objek_en}! "
            f"Super satisfying side-profile view."
        )

        # --- DISPLAY ---
        st.success(f"Berhasil! Efek yang dipilih: {efek_pilihan}")
        
        tab1, tab2 = st.tabs(["🖼️ Prompt Visual (AI)", "📱 Metadata YouTube"])
        
        with tab1:
            st.code(visual_prompt, language="text")
            st.info(f"Prompt ini sudah mencakup efek: {selected_efek}")
            
        with tab2:
            st.info(f"**Judul:** {judul}")
            st.text_area("Deskripsi:", value=deskripsi, height=150)
            st.code(f"#{merek_pilihan} #Satisfying #{efek_pilihan.split()[0]} #SideView")

        # --- DOWNLOAD ---
        st.download_button("💾 Download .txt", f"{judul}\n\n{deskripsi}\n\nPROMPT:\n{visual_prompt}", file_name="konten_HM.txt")
    else:
        st.error("Isi data dulu ya!")

st.divider()
st.caption("HM Content Studio - Powering HM MUSIC Channel")