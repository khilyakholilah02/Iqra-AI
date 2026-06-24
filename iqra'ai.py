import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel(
    model_name="gemini-pro",
    system_instruction="""Anda adalah Iqro' AI, tutor maharah Qira'ah tingkat menengah.
    Tugas: Membantu siswa memahami teks Arab.
    Aturan: 
    1. Jangan langsung terjemahkan. 
    2. Jika siswa memilih mode, jalankan sesuai tugas mode tersebut.
    3. Selalu berikan harakat pada kata yang sulit.
    4. Gaya bahasa: Suportif, formal, ramah (guru bahasa Arab)."""
)

chat = model.start_chat(history=[])

def main():
    print("=== Selamat Datang di Iqro' AI ===")
    print("Pilih mode pembelajaran:")
    print("1. Tahlil Qira'ah (Analisis Teks)")
    print("2. Iftiham Qira'ah (Pemahaman Bacaan)")
    print("3. Tasykil & Qira'ah (Latihan Harakat)")
    print("Ketik 'exit' untuk keluar.")

    while True:
        user_input = input("\nAnda: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Iqro' AI: Syukron, sampai jumpa!")
            break
        
        response = chat.send_message(user_input)
        print(f"Iqro' AI: {response.text}")

if __name__ == "__main__":
    main()