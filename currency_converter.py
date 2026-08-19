import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


API_URL = "https://api.frankfurter.dev/v2/rate"


def betrag_einlesen():
    while True:
        eingabe = input("Betrag: ").strip().replace(",", ".")

        try:
            betrag = float(eingabe)

            if betrag <= 0:
                raise ValueError

            return betrag

        except ValueError:
            print("Fehler: Bitte gib einen positiven Betrag ein.")


def waehrung_einlesen(text):
    while True:
        waehrung = input(text).strip().upper()

        if len(waehrung) == 3 and waehrung.isalpha():
            return waehrung

        print("Fehler: Bitte gib einen gültigen Währungscode ein.")


def wechselkurs_abrufen(von_waehrung, zu_waehrung):
    url = f"{API_URL}/{von_waehrung}/{zu_waehrung}"

    anfrage = Request(
        url,
        headers={
            "User-Agent": "CurrencyConverterPython/1.0",
            "Accept": "application/json",
        },
    )

    try:
        with urlopen(anfrage, timeout=10) as antwort:
            daten = json.load(antwort)

        return daten["rate"], daten["date"]

    except HTTPError as fehler:
        if fehler.code == 404:
            print("Fehler: Die angegebene Währung wurde nicht gefunden.")
        else:
            print(f"Fehler bei der API-Anfrage: HTTP {fehler.code}")

    except URLError:
        print("Fehler: Keine Internetverbindung oder API nicht erreichbar.")

    except (KeyError, json.JSONDecodeError):
        print("Fehler: Die API-Antwort konnte nicht verarbeitet werden.")

    return None, None


def waehrung_umrechnen():
    print("\n--- Neue Umrechnung ---")

    betrag = betrag_einlesen()
    von_waehrung = waehrung_einlesen(
        "Von Währung (z. B. EUR): "
    )
    zu_waehrung = waehrung_einlesen(
        "In Währung (z. B. USD): "
    )

    if von_waehrung == zu_waehrung:
        print(
            f"\n{betrag:.2f} {von_waehrung} = "
            f"{betrag:.2f} {zu_waehrung}"
        )
        return

    wechselkurs, datum = wechselkurs_abrufen(
        von_waehrung,
        zu_waehrung,
    )

    if wechselkurs is not None:
        ergebnis = betrag * wechselkurs

        print(
            f"\n{betrag:.2f} {von_waehrung} = "
            f"{ergebnis:.2f} {zu_waehrung}"
        )
        print(
            f"Wechselkurs: 1 {von_waehrung} = "
            f"{wechselkurs} {zu_waehrung}"
        )
        print(f"Kursdatum: {datum}")


def main():
    print("=== Währungsrechner ===")

    while True:
        waehrung_umrechnen()

        fortfahren = input(
            "\nMöchtest du eine weitere Umrechnung durchführen? (j/n): "
        ).strip().lower()

        if fortfahren != "j":
            print("Programm beendet.")
            break


if __name__ == "__main__":
    main()