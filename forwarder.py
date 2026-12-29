
import asyncio
import re
import unicodedata

from telethon import TelegramClient, events
from telethon.sessions import StringSession

api_id = 39506148
api_hash = "fa14b2a2eed31508a77efd24054ccb8f"
session_string = "1ApWapzMBu0rRF0f3C6zX5IV346VzhMBLXwhqeQob-wYPDRcM4THr8xsJxkg6pMY9hG7OUHCeR-feFxFvxMlnqjmMfbZsJpNr5G0AsgD-d56JPFS8hocZwrebQMHNfoC5y-Mkmj_qqBZMsMdDdsCIgZXdt9841X4xqzv1_JSq8AhHILm_UWlH0ilyZZJOs_UWqfYHM2R3r1AYSyF8Q32MDOzmlkymOOqmBcCsIimc7d2klcHYC70HKj5Bj9ZD9YyfMYGQ48biu6ID7laXCjGWW7D4c7qB4t4cbnTjGC7K5kGKfz_0OkixVj-Nai-sTbb80drLxXXh9K-Tn19QNnxXwFjqs8TK8S0=A"

client = TelegramClient(
    StringSession(session_string),
    api_id,
    api_hash
)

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

    # HTTP / HTTPS KONTROLÜ
    if not re.search(r"https?://", mesaj, re.IGNORECASE):
        print("ATLANDI: HTTP bağlantısı bulunamadı.")
        return

    print("HTTP BAĞLANTISI BULUNDU!")

    # MARKALARI ALGILA
    mesaj_kontrol = normalize(mesaj)
    bulunan_linkler = []

    for marka, link in MARKALAR.items():
        if normalize(marka) in mesaj_kontrol:
            bulunan_linkler.append(f"🎰 {marka} — {link}")
            print("MARKA BULUNDU:", marka)

    # MARKA VARSA LİNKLERİ EKLE
    if bulunan_linkler:
        yeni_mesaj = (
            mesaj
            + "\n\n"
            + "\n".join(bulunan_linkler)
        )
    else:
        yeni_mesaj = mesaj
        print("MARKA YOK: Orijinal mesaj korunacak.")

    # 3 GRUP ADINI MESAJIN SONUNA EKLE
    yeni_mesaj += SABIT_LINKLER

    # HEDEF GRUBA GÖNDER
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
        raise RuntimeError("TELEGRAM_SESSION geçersiz!")

    print("\nAKTARIM SİSTEMİ AKTİF!")
    print("Kaynak: KODVEGAS")
    print("Hedef: İYİ BABA KOD")
    print("HTTP filtresi: AKTİF")
    print("Marka algılama: AKTİF")
    print("3 Telegram kullanıcı adı: AKTİF")

    await client.run_until_disconnected()


asyncio.run(main())
