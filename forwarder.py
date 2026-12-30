import asyncio
import re
import unicodedata
import os

from telethon import TelegramClient, events
from telethon.sessions import StringSession

# TELEGRAM BİLGİLERİ
api_id = 39506148
api_hash = os.environ["fa14b2a2eed31508a77efd24054ccb8f"]
session_string = os.environ["1ApWapzMBux5LCLHoiOqNoEfqMSozRlS2SM3qVdXiCX1OKjqis7_7yVlrTvh0RgFMvkoGWFKEb2l5qhgh-zSopRCXrBixPEgfG85WwPWRPuSiUB7FVl-vZgZlyuBtNn25zz4OsxTc-mMa_KSQZnMMKjqyxZrOREI82FuRKcJpEFD8TGizj-8KhQvTA8-ZmQTY5TOGGgg2luQiisvsT24QF6_RqvaLpU3oLzl2-tK8A0dQsWs5ZA4LyqtA81PvGdP0Brc1DgBWsWhrJCku-LNWFtlaayXhWNe9gzSVnYtB4GjdNoPLPfu8EIOSRgzn6K80V6bqQr-Of8aAlN3A-a0BnKVcTqrxwNk"]

# TELEGRAM BAĞLANTISI
client = TelegramClient(
    StringSession(session_string),
    api_id,
    api_hash
)

# GRUP ID'LERİ
SOURCE_ID = -1002102592088
TARGET_ID = -1003913773727

# HER MESAJIN ALTINA EKLENECEK GRUPLAR
SABIT_LINKLER = (
    "\n\n"
    "🔴 @iyibabakod\n"
    "💬 @iyibabasohbet\n"
    "📢 @iyibabaduyuru"
)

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
        print("ATLANDI: Boş veya metinsiz mesaj.")
        return

    print("\nYENİ MESAJ:")
    print(mesaj)

    if not re.search(r"https?://", mesaj, re.IGNORECASE):
        print("ATLANDI: HTTP bağlantısı bulunamadı.")
        return

    print("HTTP BAĞLANTISI BULUNDU!")

    mesaj_kontrol = normalize(mesaj)
    bulunan_linkler = []

    for marka, link in MARKALAR.items():
        if normalize(marka) in mesaj_kontrol:
            bulunan_linkler.append(f"🎰 {marka} — {link}")
            print("MARKA BULUNDU:", marka)

    if bulunan_linkler:
        yeni_mesaj = mesaj + "\n\n" + "\n".join(bulunan_linkler)
    else:
        yeni_mesaj = mesaj
        print("MARKA YOK: Orijinal mesaj korunacak.")

    yeni_mesaj += SABIT_LINKLER

    try:
        await client.send_message(
            entity=TARGET_ID,
            message=yeni_mesaj,
            link_preview=False,
            parse_mode=None
        )
        print("BAŞARILI: MESAJ VE 3 GRUP ADI GÖNDERİLDİ!")
    except Exception as hata:
        print("GÖNDERİM HATASI:", repr(hata))

async def main():
    await client.connect()

    if not await client.is_user_authorized():
        raise RuntimeError("TELEGRAM_SESSION geçersiz veya eksik!")

    print("\nAKTARIM SİSTEMİ AKTİF!")
    print("Kaynak: KODVEGAS")
    print("Hedef: İYİ BABA KOD")
    print("HTTP filtresi: AKTİF")
    print("Marka algılama: AKTİF")
    print("3 Telegram kullanıcı adı: AKTİF")

    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())
