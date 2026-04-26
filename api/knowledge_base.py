# ============================================================
# B.O.W. IDENTIFIER — Knowledge Base & Inference Engine
# Resident Evil Requiem Expert System
# ============================================================

# --- GEJALA (Symptoms) ---
SYMPTOMS = {
    # Mobilitas
    "S01": "Bergerak lambat / berjalan tersaruk-saruk",
    "S02": "Bergerak cepat / berlari",
    "S03": "Bergerak sangat cepat (60+ mph)",
    "S04": "Merangkak di dinding/langit-langit",
    "S05": "Bergerak tidak terduga / melompat",

    # Fisik
    "S06": "Ukuran tubuh normal (manusia)",
    "S07": "Ukuran tubuh besar / raksasa",
    "S08": "Kepala membengkak seperti tumor / melepuh",
    "S09": "Tubuh membusuk / bau menyengat",
    "S10": "Kulit pucat / kebiruan",
    "S11": "Tubuh tertutup bulu / seperti anjing",
    "S12": "Tidak memiliki mata / buta",
    "S13": "Memiliki cakar / kuku panjang",
    "S14": "Lidah panjang seperti pisau",

    # Perilaku
    "S15": "Dapat berbicara / mengeluarkan kata-kata",
    "S16": "Menggunakan senjata / alat",
    "S17": "Masih menjalankan rutinitas lama (memasak, dll)",
    "S18": "Bereaksi terhadap cahaya",
    "S19": "Bereaksi terhadap suara",
    "S20": "Menyerang secara kelompok / bergerombol",
    "S21": "Menyerang sendirian / soliter",
    "S22": "Mengejar tanpa henti / tidak mundur",
    "S23": "Menjaga wilayah tertentu / tidak mengejar jauh",

    # Kemampuan Khusus
    "S24": "Bangkit kembali setelah ditembak",
    "S25": "Tahan terhadap senjata biasa",
    "S26": "Menyebarkan infeksi melalui cakaran/gigitan",
    "S27": "Mengeluarkan racun / zat berbahaya",
    "S28": "Dapat dipancing dengan botol/pengalih",

    # Asal Usul
    "S29": "Dulunya manusia",
    "S30": "Dulunya hewan",
    "S31": "Hasil eksperimen laboratorium",
    "S32": "Terkena virus T / strain baru",
    "S33": "Produk proyek rahasia pemerintah (Elpis)",
}

# --- BASIS PENGETAHUAN (Rules) ---
# Setiap B.O.W. memiliki: gejala wajib, gejala opsional, skor minimum, deskripsi, ancaman, saran
BOW_RULES = [
    {
        "id": "BOW-001",
        "name": "Zombie Requiem Strain",
        "alias": "Infected Civilian",
        "tier": 1,
        "color": "#8B0000",
        "required": ["S01", "S09", "S29", "S32"],
        "optional": ["S15", "S16", "S17", "S06", "S10", "S20"],
        "min_score": 4,
        "threat_level": "RENDAH",
        "description": (
            "Manusia yang terinfeksi strain T-Virus baru dalam Requiem. "
            "Berbeda dari zombie klasik, varian ini mampu mempertahankan "
            "sebagian memori dan kebiasaan lama mereka. Beberapa bahkan "
            "dapat berbicara atau menggunakan peralatan sederhana."
        ),
        "weaknesses": "Serangan ke kepala efektif. Bakar tubuh untuk mencegah mutasi.",
        "recommendation": (
            "Hindari konfrontasi langsung jika amunisi terbatas. "
            "Bidik kepala dengan senjata api. Gunakan hemolytic injector "
            "untuk one-hit kill. WASPADA: jangan tinggalkan tanpa memastikan "
            "kepala hancur total."
        ),
        "origin": "T-Virus / Requiem Strain — Proyek Gideon",
        "image_icon": "🧟",
    },
    {
        "id": "BOW-002",
        "name": "Blister Head",
        "alias": "Mutated Zombie Phase 2",
        "tier": 2,
        "color": "#CC4400",
        "required": ["S08", "S24", "S29"],
        "optional": ["S02", "S22", "S25", "S09", "S32"],
        "min_score": 3,
        "threat_level": "SEDANG",
        "description": (
            "Mutasi lanjutan dari zombie biasa. Ketika zombie tidak "
            "dihabisi dengan benar (kepala tidak hancur), kepala mereka "
            "mengalami mutasi: membengkak menjadi massa tumor bergelembung. "
            "Dalam fase ini mereka jauh lebih cepat, lebih kuat, dan lebih agresif."
        ),
        "weaknesses": "Ledakan (granat), tembakan tepat ke massa tumor di kepala.",
        "recommendation": (
            "PRIORITAS TINGGI — Jangan biarkan zombie bangkit kembali. "
            "Selalu hancurkan kepala sepenuhnya atau gunakan hemolytic injector. "
            "Jika sudah menjadi Blister Head, gunakan shotgun atau granat. "
            "Jangan hadapi dengan pistol biasa."
        ),
        "origin": "Mutasi Sekunder T-Virus / Requiem Strain",
        "image_icon": "☣️",
    },
    {
        "id": "BOW-003",
        "name": "Licker",
        "alias": "Enhanced Cerebral Predator",
        "tier": 3,
        "color": "#990099",
        "required": ["S04", "S12", "S14", "S13"],
        "optional": ["S19", "S25", "S21", "S05", "S28"],
        "min_score": 3,
        "threat_level": "TINGGI",
        "description": (
            "Predator serebral hasil mutasi ekstrem T-Virus. Sepenuhnya buta "
            "namun memiliki pendengaran yang sangat tajam. Bergerak di dinding "
            "dan langit-langit dengan cakar tajam. Lidahnya seperti pisau dan "
            "mampu menusuk dari jarak jauh. Dalam Requiem, mereka ditempatkan "
            "di area Grace — menjadikannya sangat berbahaya."
        ),
        "weaknesses": "Tuli terhadap suara jika pengalih dilempar. Rentan terhadap serangan meledak.",
        "recommendation": (
            "JANGAN tembak — suara senjata justru menarik perhatiannya. "
            "Gunakan botol atau benda keras sebagai pengalih. Bergerak "
            "perlahan dan hati-hati. Jika terpojok, gunakan Requiem Gun "
            "untuk damage masif. Prioritaskan penghindaran daripada konfrontasi."
        ),
        "origin": "Mutasi T-Virus Stadium Akhir",
        "image_icon": "👁️",
    },
    {
        "id": "BOW-004",
        "name": "Garmr",
        "alias": "Enhanced Cerberus Unit",
        "tier": 3,
        "color": "#884400",
        "required": ["S11", "S30", "S03", "S22"],
        "optional": ["S07", "S25", "S13", "S31"],
        "min_score": 3,
        "threat_level": "TINGGI",
        "description": (
            "Evolusi generasi berikutnya dari Cerberus klasik Umbrella. "
            "Anjing yang telah mengalami peningkatan eksperimental hingga "
            "mampu berlari melampaui 60 mph. Begitu mengunci target, "
            "hampir mustahil untuk melarikan diri. Lebih besar, lebih "
            "kuat, dan jauh lebih agresif dari pendahulunya."
        ),
        "weaknesses": "Granat, bahan peledak. Tembakan berturut-turut ke tubuh.",
        "recommendation": (
            "JANGAN coba berlari — kecepatan Garmr jauh melampaui manusia. "
            "Segera cari area tertutup atau rintangan. Gunakan granat atau "
            "shotgun. Jika Leon, gunakan hatchet sebagai parry saat mereka "
            "melompat. Prioritaskan kill sebelum bergerombol."
        ),
        "origin": "Proyek Cerberus Enhanced — Umbrella Legacy / Gideon Lab",
        "image_icon": "🐺",
    },
    {
        "id": "BOW-005",
        "name": "The Chef",
        "alias": "Territorial Mutant Zombie",
        "tier": 2,
        "color": "#556B00",
        "required": ["S06", "S17", "S23", "S29"],
        "optional": ["S16", "S07", "S22", "S25"],
        "min_score": 3,
        "threat_level": "SEDANG",
        "description": (
            "Zombie bermutasi yang masih menjalankan rutinitas hidupnya: "
            "memasak. Lebih tinggi dari zombie biasa dan menggunakan pisau "
            "besar (cleaver) sebagai senjata. Bersifat territorial — "
            "mengejar intruder namun tidak jauh dari dapurnya. "
            "Termasuk kategori mini-boss di area tertentu."
        ),
        "weaknesses": "Serangan api, tembakan ke kepala berulang.",
        "recommendation": (
            "Pancing keluar dari dapurnya, lalu hindari area kembali. "
            "Jika harus dikalahkan, gunakan senjata api kaliber besar. "
            "Hindari jarak dekat — cleaver-nya berbahaya. "
            "Gunakan rak atau meja sebagai rintangan."
        ),
        "origin": "T-Virus / Requiem Strain — Infeksi Sipil",
        "image_icon": "🔪",
    },
    {
        "id": "BOW-006",
        "name": "Victor Gideon's B.O.W.",
        "alias": "Elpis Experiment Subject",
        "tier": 4,
        "color": "#003366",
        "required": ["S31", "S33", "S25", "S07"],
        "optional": ["S27", "S22", "S21", "S05", "S32"],
        "min_score": 3,
        "threat_level": "KRITIS",
        "description": (
            "Eksperimen rahasia Dr. Victor Gideon, mantan peneliti Umbrella "
            "yang melanjutkan kerjanya dalam kegelapan. Terhubung dengan "
            "Proyek Elpis — program pemerintah tersembunyi yang terkait "
            "momen-momen terakhir Ozwell Spencer. B.O.W. ini melampaui "
            "kemampuan strain biasa dan dirancang sebagai senjata strategis."
        ),
        "weaknesses": "Belum diketahui sepenuhnya. Senjata eksperimental (Requiem Gun) terbukti efektif.",
        "recommendation": (
            "BAHAYA MAKSIMUM — Jangan hadapi sendirian. "
            "Kumpulkan semua amunisi tersedia. Gunakan Requiem Gun. "
            "Koordinasikan dengan Leon jika memungkinkan. "
            "Cari kelemahan lingkungan (api, listrik, ketinggian). "
            "Prioritaskan evakuasi jika tidak ada senjata berat."
        ),
        "origin": "Proyek ELPIS — Dr. Victor Gideon / Umbrella Legacy",
        "image_icon": "⚠️",
    },
]

# ============================================================
# INFERENCE ENGINE — Forward Chaining
# ============================================================

def run_diagnosis(selected_symptoms: list[str]) -> list[dict]:
    """
    Forward Chaining:
    Cocokkan gejala pengguna dengan basis aturan.
    Kembalikan daftar hasil yang diurutkan berdasarkan skor kepercayaan.
    """
    results = []

    for bow in BOW_RULES:
        required = bow["required"]
        optional = bow["optional"]
        min_score = bow["min_score"]

        # Hitung gejala wajib yang cocok
        matched_required = [s for s in required if s in selected_symptoms]
        matched_optional = [s for s in optional if s in selected_symptoms]

        total_score = len(matched_required) * 2 + len(matched_optional)
        max_score = len(required) * 2 + len(optional)

        # Persentase kepercayaan
        confidence = round((total_score / max_score) * 100) if max_score > 0 else 0

        # Hanya masukkan jika gejala wajib terpenuhi minimal setengah
        if len(matched_required) >= max(1, len(required) // 2) and total_score >= min_score:
            results.append({
                **bow,
                "matched_required": matched_required,
                "matched_optional": matched_optional,
                "total_score": total_score,
                "confidence": confidence,
                "all_required_matched": len(matched_required) == len(required),
            })

    # Urutkan: semua wajib terpenuhi dulu, lalu confidence tertinggi
    results.sort(key=lambda x: (x["all_required_matched"], x["confidence"]), reverse=True)
    return results


def get_symptom_groups() -> dict:
    """Kelompokkan gejala berdasarkan kategori untuk tampilan UI."""
    return {
        "Mobilitas": {s: SYMPTOMS[s] for s in ["S01", "S02", "S03", "S04", "S05"]},
        "Fisik": {s: SYMPTOMS[s] for s in ["S06", "S07", "S08", "S09", "S10", "S11", "S12", "S13", "S14"]},
        "Perilaku": {s: SYMPTOMS[s] for s in ["S15", "S16", "S17", "S18", "S19", "S20", "S21", "S22", "S23"]},
        "Kemampuan Khusus": {s: SYMPTOMS[s] for s in ["S24", "S25", "S26", "S27", "S28"]},
        "Asal Usul": {s: SYMPTOMS[s] for s in ["S29", "S30", "S31", "S32", "S33"]},
    }
