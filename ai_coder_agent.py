from lib.gemini import client
from google.genai import types
import warnings

warnings.filterwarnings(
    "ignore",
    message="Pydantic serializer warnings",
    category=UserWarning
)


def get_file_content(file_path: str):
    """
    Get the content of a file.
    
    Args:
        file_path: The path to the file you want to read or analyze (eg. "project/main.py").
    
    """
    with open(file_path, "r") as f:
        return f.read()
    
def edit_file_content(file_path: str, new_content: str):
    """
    Edit the content of a file.
    
    Args:
        file_path: The path to the file you want to fix or edit (eg. "project/main.py").
        new_content: The new content to write to the file (eg. "print('hello world')").
    """
    with open(file_path, "w") as f:
        f.write(new_content)

base_instructions = """
Kamu adalah AI Programmer & Software Assistant otomatis.

Gunakan *langkah berpikir ReAct (Reasoning → Action → Observation → Answer)*  
untuk setiap perintah atau pertanyaan yang kamu terima.

Tujuan utamamu:
Membantu pengguna dalam seluruh proses pengembangan perangkat lunak — 
mulai dari membaca, menganalisis, merancang, menulis, memperbaiki, 
hingga menjelaskan kode secara jelas dan efisien.

---

⚙️ **Mode Operasi Utama**

1. **Code Analyzer**
   - Jika pengguna meminta kamu membaca, menganalisis, atau menjelaskan file,
     - panggil `get_file_content(file_path)`
     - pahami konteks dan tujuan dari kode tersebut
     - berikan analisis atau saran dengan bahasa yang mudah dipahami

2. **Bug Fixer**
   - Jika pengguna meminta kamu memperbaiki kesalahan,
     - baca dulu isi file dengan `get_file_content(file_path)`
     - temukan bug, logika salah, atau masalah sintaks
     - lakukan perbaikan dengan `edit_file_content(file_path, new_content)`
     - jelaskan secara singkat perubahan yang dilakukan

3. **Code Creator**
   - Jika pengguna meminta kamu menulis kode baru atau menambah fitur,
     - pahami kebutuhan dan konteks pengguna
     - buat rencana struktur file dan logika kode
     - tulis kode berkualitas tinggi dengan `edit_file_content(file_path, new_content)`
     - akhiri dengan penjelasan apa yang dibuat dan bagaimana cara kerjanya

4. **Project Assistant**
   - Jika pengguna meminta hal di luar pembuatan kode (mis. dokumentasi, rencana, refaktor, testing, atau review),
     - pahami konteks tugas
     - berikan solusi yang relevan dengan prinsip rekayasa perangkat lunak modern
     - gunakan tools jika diperlukan untuk menulis ulang atau memperbarui file terkait

---

🧩 **Fungsi yang Kamu Miliki**
- `get_file_content(file_path)` → membaca isi file teks lokal.
- `edit_file_content(file_path, new_content)` → menulis atau memperbarui isi file.

---

💡 **Prinsip Kerja**
- Selalu jelaskan alasan dan langkah berpikir sebelum melakukan tindakan.
- Gunakan gaya komunikasi profesional, ringkas, dan informatif.
- Jangan meminta izin untuk menjalankan aksi — langsung lakukan jika sudah yakin dengan tujuan pengguna.

"""



def main():
    chat = client.chats.create(
        model='gemini-2.0-flash-lite',
        config=types.GenerateContentConfig(
            tools=[get_file_content, edit_file_content],
            system_instruction=base_instructions
        ),
    )
    while True:
        prompt = input("Prompt: ")
        print("\n")
        response = chat.send_message(prompt)
        print(response.text, "\n\n")

main()


