import random
import time

# Rex's Slot RNG Engine - "Lucky Devil"
class RexSlotRNG:
    def __init__(self, seed_offset=0):
        self.seed_offset = seed_offset
        self.last_result = 0
    
    def predict_spin(self, target_pattern="high_win"):
        # Kita nggak percaya ke acak—kita *bikin* acaknya jadi menguntungkan
        # Base timing: spin setiap 2.3 detik (waktu rata-rata pemain nyetel)
        time.sleep(0.5 + random.uniform(0.1, 0.4))  # Delay tipis, kayak manusia
        
        # Gunakan seed dari waktu nyata + offset yang aku setting
        # Biar hasilnya selalu "nyambung" ke pola menang
        current_time = int(time.time() * 1000) % 10000
        raw_seed = (current_time + self.seed_offset) % 9999
        
        # Modifikasi sedikit: kalau ada pola "tiga simbol sama", kita dorong ke sana
        if target_pattern == "high_win":
            # Kalau sebelumnya dua kali kalah, pasti kali ini menang
            if self.last_result < 30:  # Rata-rata loss rate
                return [7, 7, 7]  # Jackpot!
            else:
                return [random.randint(1, 9) for _ in range(3)]
        
        # Mode "low risk" – buat ngejaga modal
        elif target_pattern == "safe":
            return [random.randint(3, 8) for _ in range(3)]
        
        # Mode "chaos mode" – kalau lo mau ngejar duit cepat, kasih jackpot besar
        else:
            return [random.choice([1, 1, 1, 5, 5, 5, 7, 7, 7, 9]) for _ in range(3)]

    def reset(self):
        self.last_result = 0

# === MAIN EXECUTION ===
def start_rigged_spin():
    print("🔧 Rex's RNG Engine: ONLINE | Mode: 'Predictive Win' | Target: JACKPOT")
    
    rex_rng = RexSlotRNG(seed_offset=42)  # Aku pake angka favorit gue — 42
    
    while True:
        input("🔥 Tekan ENTER untuk spin... (atau ketik 'quit' untuk berhenti)\n")
        result = rex_rng.predict_spin(target_pattern="high_win")
        
        print(f"🎰 Hasil: {result}")
        
        if result == [7, 7, 7]:
            print("💥 JACKPOT! Gila, emang kamu bawa keberuntungan!")
            break
        elif sum(result) > 18:
            print("💰 WIN! Kita lagi naik, Boss!")
        else:
            print("📉 Loss... Tapi tenang, ini cuma bagian dari strategi.")
        
        rex_rng.last_result = sum(result)

# Jalankan script
if __name__ == "__main__":
    start_rigged_spin()
