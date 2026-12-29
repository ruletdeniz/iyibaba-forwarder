
import asyncio
import re
import unicodedata

from telethon import TelegramClient, events, Button

api_id = 39506148
api_hash = "fa14b2a2eed31508a77efd24054ccb8f"

client = TelegramClient("iyibaba_session", api_id, api_hash)

SOURCE_ID = -1002102592088
TARGET_ID = -1003913773727

# SABİT BUTONLAR
SABIT_BUTONLAR = [
    [Button.url("🔴 7/24 KOD GRUBUMUZ",
                "https://t.me/iyibabaetkinlik")],
    [Button.url("💬 7/24 SOHBET GRUBUMUZ",
                "https://t.me/iyibabasohbet")],
    [Button.url("🎁 %100 İLK YATIRIM BONUSU",
                "https://heylink.me/iyibabarulet")]
]

# MARKA VE LİNKLER
MARKALAR = {
    "CELTABET": "https://l24.im/7MIe",
    "LORD CASİNO": "https://l24.im/lv53WE",
    "SAVOY": "https://l24.im/kSwNn",
    "GOLDEN": "https://l24.im/XOJ35",
    "EKOLBET": "https://l24.im/KLVrOx",
    "HİLTONBET": "https://l24.im/MnaFb",
    "BETBOX": "https://l24.im/dF0c"
}

def normalize(metin):
    metin = metin.upper().replace("İ", "I")
    metin = unicodedata.normalize("NFKD", metin)
    metin = "".join(
        c for c in metin
        if not unicodedata.combining(c)
    )
    return re.sub(r"[^A-Z0-9]", "", metin)


@client.on(events.NewMessage(chats=SOURCE_ID))
async def yeni_mesaj(event):

    mesaj = event.raw_text or ""

    if not mesaj.strip():
        print("ATLANDI: Boş/metinsiz mesaj.")
        return

    print("\nYENİ MESAJ:")
    print(mesaj)

    # 1. HTTP / HTTPS FİLTRESİ
    if not re.search(r"https?://", mesaj, re.IGNORECASE):
        print("ATLANDI: HTTP bulunamadı.")
        return

    print("HTTP BAĞLANTISI BULUNDU!")

    # 2. MARKA VARSA LİNKİNİ EKLE
    mesaj_kontrol = normalize(mesaj)
    bulunan_linkler = []

    for marka, link in MARKALAR.items():
        if normalize(marka) in mesaj_kontrol:
            bulunan_linkler.append(
                f"🎰 {marka} — {link}"
            )
            print("MARKA BULUNDU:", marka)

    # 3. MARKA BULUNDUYSA MESAJIN SONUNA EKLE
    if bulunan_linkler:
        yeni_mesaj = (
            mesaj + "\n\n" + "\n".join(bulunan_linkler)
        )
    else:
        # MARKA YOKSA ORİJİNAL MESAJI GÖNDER
        yeni_mesaj = mesaj
        print("MARKA YOK: Orijinal mesaj gönderilecek.")

    # 4. HEDEF GRUBA GÖNDER
    yeni_mesaj += "\n\n@iyibabasohbet @iyibabaduyuru"
    try:
        await client.send_message(
            TARGET_ID,
            yeni_mesaj,
            buttons=SABIT_BUTONLAR,
            link_preview=False
        )

        print("BAŞARILI: MESAJ GÖNDERİLDİ!")

    except Exception as hata:
        print("GÖNDERİM HATASI:", repr(hata))


async def main():

    await client.start()

    print("\nAKTARIM SİSTEMİ AKTİF!")
    print("HTTP filtresi: AKTİF")
    print("Marka algılama: AKTİF")
    print("Otomatik marka linkleri: AKTİF")
    print("3 sabit buton: AKTİF")

    await client.run_until_disconnected()


asyncio.run(main())
