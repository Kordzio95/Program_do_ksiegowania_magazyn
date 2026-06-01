saldo = 0.0
# Zmienna przechowująca aktualny stan konta firmy.
# Typ float pozwala przechowywać liczby z częścią dziesiętną, np. 100.50.

magazyn = {}
# Pusty słownik na dane o produktach.
# Kluczem będzie nazwa produktu, a wartością kolejny słownik z ceną i ilością.
# Przykład jednego wpisu:
# "rower": {"cena": 100.0, "ilosc": 2}

historia = []
# Lista przechowująca wykonane operacje.
# Każda zakończona akcja, np. zakup albo sprzedaż, będzie tu dopisana jako tekst.


def pokaz_menu_glowne():
    # Funkcja odpowiedzialna tylko za wyświetlenie głównego menu programu.
    # Sama nic nie liczy i nic nie zmienia — tylko pokazuje opcje.

    print("\n=== MENU GŁÓWNE ===")
    # Wyświetla nagłówek menu głównego.
    # \n dodaje pustą linię przed tekstem, żeby terminal był czytelniejszy.

    print("1 - Konto")
    # Opcja przejścia do menu związanego z kontem firmy.

    print("2 - Magazyn")
    # Opcja przejścia do menu związanego z produktami.

    print("3 - Historia")
    # Opcja przejścia do menu historii operacji.

    print("0 - Koniec")
    # Opcja zakończenia działania programu.


def pokaz_menu_konto():
    # Funkcja wyświetla podmenu dotyczące operacji na koncie.

    print("\n--- MENU KONTO ---")
    # Nagłówek sekcji konto.

    print("1 - Dodaj / odejmij saldo")
    # Opcja zmieniająca stan konta.

    print("2 - Pokaż stan konta")
    # Opcja tylko do podglądu salda.

    print("0 - Wróć")
    # Opcja powrotu do menu głównego.


def pokaz_menu_magazyn():
    # Funkcja wyświetla podmenu dotyczące magazynu.

    print("\n--- MENU MAGAZYN ---")
    # Nagłówek sekcji magazyn.

    print("1 - Zakup produktu")
    # Opcja dodania produktu do magazynu i odjęcia pieniędzy z konta.

    print("2 - Sprzedaż produktu")
    # Opcja sprzedaży produktu, czyli zmniejszenia magazynu i zwiększenia salda.

    print("3 - Lista wszystkich produktów")
    # Opcja pokazania pełnej zawartości magazynu.

    print("4 - Pokaż jeden produkt")
    # Opcja sprawdzenia konkretnego produktu po nazwie.

    print("0 - Wróć")
    # Opcja powrotu do menu głównego.


def pokaz_menu_historia():
    # Funkcja wyświetla podmenu związane z historią zapisanych operacji.

    print("\n--- MENU HISTORIA ---")
    # Nagłówek sekcji historia.

    print("1 - Przegląd operacji")
    # Opcja wyświetlenia zapisanych działań programu.

    print("0 - Wróć")
    # Opcja powrotu do menu głównego.


def operacja_saldo():
    # Funkcja obsługuje zmianę salda.
    # Użytkownik podaje liczbę dodatnią albo ujemną, a program aktualizuje konto.

    global saldo
    # Słowo global oznacza, że chcemy zmieniać zmienną saldo zdefiniowaną poza funkcją.
    # Bez tego Python potraktowałby saldo wewnątrz funkcji jako nową, lokalną zmienną. [web:103][web:107]

    kwota_txt = input("Podaj kwotę do dodania lub odjęcia: ").strip()
    # Pobiera tekst od użytkownika.
    # input() zawsze zwraca tekst, dlatego na razie to jeszcze nie jest liczba.
    # strip() usuwa przypadkowe spacje z początku i końca.

    try:
        # try pozwala przechwycić błąd, jeśli użytkownik wpisze coś niepoprawnego.
        # To przydatne przy zamianie tekstu na liczbę. [web:104][web:108]

        kwota = float(kwota_txt)
        # Zamienia wpisany tekst na liczbę typu float.
        # Przykład:
        # "100" -> 100.0
        # "-50" -> -50.0

        saldo += kwota
        # Dodaje podaną kwotę do salda.
        # To skrócony zapis:
        # saldo = saldo + kwota
        # Jeśli kwota jest ujemna, saldo się zmniejszy.

        historia.append(f"saldo: {kwota}")
        # Dodaje opis wykonanej operacji na koniec listy historia.
        # append() służy do dopisywania nowego elementu do listy.

        print(f"Saldo zostało zaktualizowane. Aktualny stan konta: {saldo:.2f}")
        # Wyświetla nowy stan konta.
        # :.2f oznacza format liczby z dwoma miejscami po przecinku.

    except ValueError:
        # Ten blok wykona się, jeśli float() nie potrafi zamienić wpisu na liczbę.
        # Przykład błędnego wpisu: "abc" albo "sto". [web:104][web:106]

        print("Błąd: podaj poprawną liczbę.")
        # Komunikat informujący użytkownika o złych danych.


def pokaz_konto():
    # Funkcja tylko wyświetla aktualne saldo.
    # Nie zmienia żadnych danych.

    print(f"Stan konta: {saldo:.2f}")
    # Pokazuje saldo zapisane w zmiennej saldo.


def operacja_zakup():
    # Funkcja obsługuje zakup produktu.
    # Zakup oznacza:
    # 1. odjęcie pieniędzy z konta,
    # 2. dodanie produktu do magazynu albo zwiększenie jego ilości,
    # 3. zapisanie akcji do historii.

    global saldo
    # Potrzebujemy zmienić saldo globalne, bo zakup zabiera środki z konta.

    nazwa = input("Podaj nazwę produktu: ").strip()
    # Pobiera nazwę produktu, np. "rower".

    try:
        # Zabezpieczenie na błędne dane liczbowe.

        cena = float(input("Podaj cenę zakupu: ").strip())
        # Pobiera cenę jednej sztuki i zamienia ją na float.

        ilosc = int(input("Podaj liczbę sztuk: ").strip())
        # Pobiera ilość sztuk i zamienia ją na int.
        # int jest dobry do liczenia sztuk, bo liczba sztuk powinna być całkowita.

        if cena < 0 or ilosc <= 0:
            # Sprawdza, czy dane mają sens.
            # Cena nie powinna być ujemna.
            # Ilość powinna być większa od zera.

            print("Błąd: cena nie może być ujemna, a ilość musi być większa od zera.")
            # Komunikat o błędzie.

            return
            # return kończy działanie tej funkcji od razu.
            # Program wraca wtedy do menu zamiast wykonywać dalszy kod.

        koszt = cena * ilosc
        # Oblicza całkowity koszt zakupu.
        # Jeśli cena to 10, a ilość 3, to koszt będzie 30.

        if saldo - koszt < 0:
            # Sprawdza, czy po odjęciu kosztu saldo nie spadnie poniżej zera.
            # To realizuje wymaganie z zadania.

            print("Błąd: brak środków na koncie. Operacja nie została wykonana.")
            # Komunikat, jeśli nie ma wystarczających środków.

            return
            # Kończy funkcję bez wykonania zakupu.

        saldo -= koszt
        # Odejmujemy koszt zakupu od salda.
        # To skrót od:
        # saldo = saldo - koszt

        if nazwa in magazyn:
            # Sprawdza, czy taki produkt już istnieje w magazynie.
            # in dla słownika sprawdza klucze.

            magazyn[nazwa]["ilosc"] += ilosc
            # Jeśli produkt istnieje, zwiększamy jego ilość.

            magazyn[nazwa]["cena"] = cena
            # Aktualizujemy cenę produktu w magazynie.
            # Tu przyjmujemy, że ostatnia cena zakupu jest aktualną ceną produktu.

        else:
            # Ten blok wykona się, jeśli produktu nie było wcześniej w magazynie.

            magazyn[nazwa] = {"cena": cena, "ilosc": ilosc}
            # Tworzymy nowy wpis w słowniku magazyn.
            # Klucz to nazwa produktu.
            # Wartość to słownik z ceną i ilością.

        historia.append(f"zakup: {nazwa}, cena {cena}, ilość {ilosc}")
        # Zapisujemy zakończoną operację do historii.

        print("Zakup został wykonany.")
        # Potwierdzenie poprawnego wykonania zakupu.

    except ValueError:
        # Ten blok wykona się, jeśli cena albo ilość nie da się zamienić na liczbę.

        print("Błąd: podaj poprawne dane liczbowe.")
        # Komunikat błędu dla użytkownika.


def operacja_sprzedaz():
    # Funkcja obsługuje sprzedaż produktu.
    # Sprzedaż oznacza:
    # 1. sprawdzenie, czy produkt istnieje,
    # 2. sprawdzenie, czy jest wystarczająca ilość,
    # 3. zmniejszenie stanu magazynu,
    # 4. zwiększenie salda,
    # 5. zapis do historii.

    global saldo
    # Saldo będzie zwiększane po sprzedaży, więc potrzebujemy dostępu do zmiennej globalnej.

    nazwa = input("Podaj nazwę produktu: ").strip()
    # Pobiera nazwę produktu do sprzedaży.

    try:
        # Zabezpieczenie na błędne dane wejściowe.

        cena = float(input("Podaj cenę sprzedaży: ").strip())
        # Cena sprzedaży jednej sztuki.

        ilosc = int(input("Podaj liczbę sztuk: ").strip())
        # Liczba sztuk do sprzedaży.

        if cena < 0 or ilosc <= 0:
            # Sprawdzenie poprawności danych.

            print("Błąd: cena nie może być ujemna, a ilość musi być większa od zera.")
            # Komunikat o błędnych danych.

            return
            # Kończy działanie funkcji.

        if nazwa not in magazyn:
            # Sprawdza, czy produkt istnieje w magazynie.

            print("Błąd: produktu nie ma w magazynie.")
            # Jeśli nie istnieje, nie da się go sprzedać.

            return
            # Koniec funkcji.

        if magazyn[nazwa]["ilosc"] < ilosc:
            # Sprawdza, czy magazyn ma wystarczającą ilość produktu.

            print("Błąd: za mało sztuk produktu w magazynie.")
            # Komunikat o braku odpowiedniej ilości.

            return
            # Kończy funkcję.

        magazyn[nazwa]["ilosc"] -= ilosc
        # Zmniejsza liczbę sztuk danego produktu w magazynie.

        saldo += cena * ilosc
        # Dodaje do salda pieniądze ze sprzedaży.

        historia.append(f"sprzedaż: {nazwa}, cena {cena}, ilość {ilosc}")
        # Zapisuje sprzedaż do historii.

        print("Sprzedaż została wykonana.")
        # Informacja o powodzeniu operacji.

        if magazyn[nazwa]["ilosc"] == 0:
            # Jeśli po sprzedaży ilość produktu spadła do zera...

            del magazyn[nazwa]
            # ...usuwamy produkt całkowicie z magazynu.
            # del usuwa wskazany element ze słownika.

    except ValueError:
        # Jeśli użytkownik poda niepoprawną cenę albo ilość.

        print("Błąd: podaj poprawne dane liczbowe.")
        # Komunikat błędu.


def pokaz_liste_magazynu():
    # Funkcja wyświetla cały magazyn.

    if not magazyn:
        # Jeśli słownik magazyn jest pusty, Python traktuje go jako False.

        print("Magazyn jest pusty.")
        # Informacja, że nie ma żadnych produktów.

    else:
        # Jeśli magazyn nie jest pusty, wypisujemy wszystkie produkty.

        print("Stan magazynu:")
        # Nagłówek listy produktów.

        for nazwa, dane in magazyn.items():
            # items() zwraca pary: klucz i wartość.
            # Czyli tutaj:
            # nazwa -> np. "rower"
            # dane -> np. {"cena": 100.0, "ilosc": 2}

            print(f"{nazwa} - cena: {dane['cena']:.2f}, ilość: {dane['ilosc']}")
            # Wyświetlamy nazwę produktu oraz jego dane.


def pokaz_jeden_produkt():
    # Funkcja wyświetla dane tylko jednego wskazanego produktu.

    nazwa = input("Podaj nazwę produktu: ").strip()
    # Pobiera nazwę produktu od użytkownika.

    if nazwa in magazyn:
        # Sprawdza, czy produkt istnieje jako klucz w słowniku.

        print(f"{nazwa} - cena: {magazyn[nazwa]['cena']:.2f}, ilość: {magazyn[nazwa]['ilosc']}")
        # Jeśli tak, pokazuje cenę i ilość tego produktu.

    else:
        # Jeśli nie znaleziono produktu.

        print("Błąd: produktu nie ma w magazynie.")
        # Komunikat informujący o braku produktu.


def pokaz_przeglad():
    # Funkcja wyświetla historię operacji od wybranego indeksu do wybranego indeksu.

    if not historia:
        # Jeśli lista historia jest pusta, nie ma co wyświetlać.

        print("Brak zapisanych operacji.")
        # Komunikat o pustej historii.

        return
        # Kończy funkcję.

    print(f"Liczba zapisanych operacji: {len(historia)}")
    # len(historia) zwraca liczbę zapisanych elementów listy.

    od_txt = input("Podaj indeks 'od' (Enter = od początku): ").strip()
    # Pobiera indeks początkowy jako tekst.
    # Jeśli użytkownik nic nie wpisze, zostanie użyty początek listy.

    do_txt = input("Podaj indeks 'do' (Enter = do końca): ").strip()
    # Pobiera indeks końcowy jako tekst.
    # Jeśli użytkownik nic nie wpisze, zostanie użyty koniec listy.

    try:
        # Zabezpieczenie na zły format indeksów.

        od = int(od_txt) if od_txt != "" else 0
        # Jeśli użytkownik podał liczbę, zamieniamy ją na int.
        # Jeśli pole jest puste, ustawiamy 0.

        do = int(do_txt) if do_txt != "" else len(historia) - 1
        # Jeśli użytkownik podał liczbę, zamieniamy ją na int.
        # Jeśli pole jest puste, ustawiamy ostatni indeks listy.

        if od < 0 or do < 0 or od >= len(historia) or do >= len(historia) or od > do:
            # Sprawdzenie poprawności zakresu:
            # - indeksy nie mogą być ujemne,
            # - nie mogą wyjść poza listę,
            # - początek nie może być większy od końca.

            print("Błąd: podano zakres spoza dostępnych indeksów.")
            # Komunikat o błędnym zakresie.

            print(f"Liczba zapisanych komend: {len(historia)}")
            # Podpowiedź, ile wpisów rzeczywiście jest dostępnych.

            return
            # Kończy funkcję bez wypisywania historii.

        print("Przegląd operacji:")
        # Nagłówek listy operacji.

        for indeks in range(od, do + 1):
            # range(od, do + 1) tworzy zakres od wartości początkowej do końcowej włącznie.
            # Dodajemy +1, bo range standardowo kończy o jeden wcześniej.

            print(f"{indeks}: {historia[indeks]}")
            # Wypisuje numer indeksu i odpowiadającą mu operację z listy.

    except ValueError:
        # Jeśli użytkownik wpisze coś, czego nie da się zamienić na liczbę całkowitą.

        print("Błąd: indeksy muszą być liczbami całkowitymi lub puste.")
        # Komunikat błędu.


while True:
    # Główna pętla programu.
    # Program będzie działał bez końca, dopóki użytkownik nie wybierze opcji zakończenia.

    pokaz_menu_glowne()
    # Wyświetlamy główne menu przy każdej nowej iteracji.

    wybor_glowny = input("Wybierz opcję: ").strip()
    # Pobieramy wybór użytkownika z menu głównego.

    if wybor_glowny == "1":
        # Jeśli użytkownik wybrał sekcję Konto.

        while True:
            # Uruchamiamy osobną pętlę dla podmenu Konto.
            # Dzięki temu można wykonać kilka operacji w tej sekcji bez wracania za każdym razem do głównego menu.

            pokaz_menu_konto()
            # Wyświetla podmenu Konto.

            wybor_konto = input("Wybierz opcję: ").strip()
            # Pobiera wybór użytkownika z podmenu Konto.

            if wybor_konto == "1":
                # Opcja zmiany salda.

                operacja_saldo()
                # Wywołanie funkcji odpowiedzialnej za zmianę salda.

            elif wybor_konto == "2":
                # Opcja podglądu salda.

                pokaz_konto()
                # Wywołanie funkcji pokazującej saldo.

            elif wybor_konto == "0":
                # Opcja powrotu do menu głównego.

                break
                # break przerywa tylko tę wewnętrzną pętlę i wracamy do menu głównego.

            else:
                # Jeśli wpisano nieprawidłową opcję.

                print("Błąd: nieznana opcja.")
                # Komunikat o błędnym wyborze.

    elif wybor_glowny == "2":
        # Jeśli użytkownik wybrał sekcję Magazyn.

        while True:
            # Osobna pętla dla podmenu Magazyn.

            pokaz_menu_magazyn()
            # Wyświetla podmenu Magazyn.

            wybor_magazyn = input("Wybierz opcję: ").strip()
            # Pobiera wybór użytkownika.

            if wybor_magazyn == "1":
                # Opcja zakupu produktu.

                operacja_zakup()
                # Wywołuje funkcję obsługującą zakup.

            elif wybor_magazyn == "2":
                # Opcja sprzedaży produktu.

                operacja_sprzedaz()
                # Wywołuje funkcję obsługującą sprzedaż.

            elif wybor_magazyn == "3":
                # Opcja pokazania całego magazynu.

                pokaz_liste_magazynu()
                # Wyświetla wszystkie produkty.

            elif wybor_magazyn == "4":
                # Opcja sprawdzenia jednego produktu.

                pokaz_jeden_produkt()
                # Wyświetla dane wybranego produktu.

            elif wybor_magazyn == "0":
                # Opcja powrotu do menu głównego.

                break
                # Kończy pętlę menu Magazyn.

            else:
                # Jeśli wpisano złą opcję.

                print("Błąd: nieznana opcja.")
                # Komunikat błędu.

    elif wybor_glowny == "3":
        # Jeśli użytkownik wybrał sekcję Historia.

        while True:
            # Osobna pętla dla podmenu Historia.

            pokaz_menu_historia()
            # Wyświetla podmenu Historia.

            wybor_historia = input("Wybierz opcję: ").strip()
            # Pobiera wybór użytkownika.

            if wybor_historia == "1":
                # Opcja pokazania historii operacji.

                pokaz_przeglad()
                # Wywołuje funkcję wyświetlającą przegląd.

            elif wybor_historia == "0":
                # Opcja powrotu do menu głównego.

                break
                # Kończy pętlę menu Historia.

            else:
                # Jeśli wpisano nieznaną opcję.

                print("Błąd: nieznana opcja.")
                # Komunikat błędu.

    elif wybor_glowny == "0":
        # Jeśli użytkownik wybrał zakończenie programu.

        print("Koniec programu.")
        # Wyświetla komunikat końcowy.

        break
        # break kończy główną pętlę while True, czyli zamyka program.

    else:
        # Jeśli użytkownik wpisał coś innego niż dostępne opcje menu.

        print("Błąd: nieznana opcja.")
        # Komunikat o błędnym wyborze.