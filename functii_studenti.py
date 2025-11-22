def suma_cifrelor(n: int):


    if not isinstance(n, int):
        return "Eroare: Parametrul n trebuie să fie un număr întreg."

    abs_n = abs(n)
    suma = 0
    temp_n = abs_n

    if temp_n == 0:
        return 0

    while temp_n > 0:
        suma += temp_n % 10
        temp_n //= 10

    return suma


def cmmdc(a: int, b: int):


    if not isinstance(a, int) or not isinstance(b, int):
        return "Eroare: Parametrii a și b trebuie să fie numere întregi."

    if a == 0 and b == 0:
        return "Eroare: CMMDC(0, 0) nu este definit."

    a, b = abs(a), abs(b)

    while b:
        a, b = b, a % b

    return a


def cmmmc(a: int, b: int):

    if not isinstance(a, int) or not isinstance(b, int):
        return "Eroare: Parametrii a și b trebuie să fie numere întregi."

    if a == 0 or b == 0:
        return "Eroare: CMMMC-ul nu este definit dacă unul dintre numere este 0."

    a, b = abs(a), abs(b)


    temp_a, temp_b = a, b
    while temp_b:
        temp_a, temp_b = temp_b, temp_a % temp_b
    cmmdc_val = temp_a


    cmmmc_val = (a * b) // cmmdc_val

    return cmmmc_val


def numar_divizori(n: int):

    if not isinstance(n, int):
        return "Eroare: Parametrul n trebuie să fie un număr întreg."

    if n <= 0:
        return "Eroare: Numărul trebuie să fie strict pozitiv (n > 0)."

    count = 0
    i = 1
    while i * i <= n:
        if n % i == 0:
            if i * i == n:
                count += 1
            else:
                count += 2
        i += 1

    return count


def lista_prime_pana_la(n: int):

    if not isinstance(n, int):
        return "Eroare: Parametrul n trebuie să fie un număr întreg."

    if n < 2:
        return f"Nu există numere prime până la {n}."

    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    p = 2
    while p * p <= n:
        if is_prime[p]:
            for i in range(p * p, n + 1, p):
                is_prime[i] = False
        p += 1

    prime_numbers = [i for i, is_p in enumerate(is_prime) if is_p]

    if not prime_numbers:
        return f"Nu există numere prime până la {n}."

    return prime_numbers


def filtreaza_pare(lista: list[int]):

    if not isinstance(lista, list) or not all(isinstance(x, int) for x in lista):
        return "Eroare: Lista trebuie să conțină doar numere întregi."

    numere_pare = [x for x in lista if x % 2 == 0]

    if not numere_pare:
        return "Lista nu conține numere pare."

    return numere_pare


def produs_scalar(v1: list[float], v2: list[float]):

    if not isinstance(v1, list) or not isinstance(v2, list):
        return "Eroare: Ambii parametri trebuie să fie liste."
    if len(v1) != len(v2):
        return f"Eroare: Lungimile celor doi vectori sunt diferite ({len(v1)} != {len(v2)})."

    produs = 0.0
    for i in range(len(v1)):
        try:
            produs += float(v1[i]) * float(v2[i])
        except ValueError:
            return "Eroare: Listele trebuie să conțină doar numere."

    return produs


def medie_ponderata(valori: list[float], ponderi: list[float]):

    if not isinstance(valori, list) or not isinstance(ponderi, list):
        return "Eroare: Ambii parametri trebuie să fie liste."

    n = len(valori)
    if n == 0 or len(ponderi) == 0:
        return "Eroare: Listele nu pot fi goale."

    if len(ponderi) != n:
        return f"Eroare: Lungimile listelor diferă ({n} != {len(ponderi)})."

    suma_produselor = 0.0
    suma_ponderilor = 0.0

    try:
        for v, p in zip(valori, ponderi):
            v_float, p_float = float(v), float(p)
            suma_produselor += v_float * p_float
            suma_ponderilor += p_float
    except ValueError:
        return "Eroare: Listele trebuie să conțină doar numere."

    if suma_ponderilor == 0:
        return "Eroare: Suma ponderilor este 0, nu se poate calcula media ponderată."

    media = suma_produselor / suma_ponderilor
    return media


def rotire_dreapta(lista: list[int], k: int):

    if not isinstance(lista, list) or not all(isinstance(x, int) for x in lista):
        return "Eroare: Lista trebuie să conțină doar numere întregi."
    if not isinstance(k, int):
        return "Eroare: k trebuie să fie un număr întreg."

    n = len(lista)
    if n == 0:
        return "Lista este goală."

    k = k % n

    if k == 0:
        return lista[:]


    return lista[n - k:] + lista[:n - k]


def interclaseaza(l1: list[int], l2: list[int]):

    if not isinstance(l1, list) or not isinstance(l2, list):
        return "Eroare: Ambii parametri trebuie să fie liste."
    if not all(isinstance(x, int) for x in l1) or not all(isinstance(x, int) for x in l2):
        return "Eroare: Listele trebuie să conțină doar numere întregi."


    if not all(l1[i] <= l1[i + 1] for i in range(len(l1) - 1)):
        return "Eroare: Prima listă nu este sortată crescător."
    if not all(l2[i] <= l2[i + 1] for i in range(len(l2) - 1)):
        return "Eroare: A doua listă nu este sortată crescător."

    interclasata = []
    i, j = 0, 0
    n1, n2 = len(l1), len(l2)

    while i < n1 and j < n2:
        if l1[i] <= l2[j]:
            interclasata.append(l1[i])
            i += 1
        else:
            interclasata.append(l2[j])
            j += 1

    interclasata.extend(l1[i:])
    interclasata.extend(l2[j:])

    return interclasata


def elimina_duplicate(lista: list[int]):

    if not isinstance(lista, list) or not all(isinstance(x, int) for x in lista):
        return "Eroare: Lista trebuie să conțină doar numere întregi."

    vazute = set()
    rezultat = []

    for element in lista:
        if element not in vazute:
            rezultat.append(element)
            vazute.add(element)

    return rezultat


def frecventa_litere(text: str):

    if not isinstance(text, str):
        return "Eroare: Parametrul text trebuie să fie un șir de caractere."

    frecventa = {}
    total_caractere = 0

    for char in text:
        if char != ' ':
            frecventa[char] = frecventa.get(char, 0) + 1
            total_caractere += 1

    if total_caractere == 0:
        return "Nu există caractere non-spațiu în text."

    return frecventa


def cel_mai_frecvent_cuvant(text: str):

    if not isinstance(text, str):
        return "Eroare: Parametrul text trebuie să fie un șir de caractere."


    cuvinte = [cuvant.lower() for cuvant in text.split() if cuvant]

    if not cuvinte:
        return "Nu există cuvinte în text."

    frecventa = {}
    for cuvant in cuvinte:
        frecventa[cuvant] = frecventa.get(cuvant, 0) + 1

    cuvant_max = max(frecventa, key=frecventa.get)
    frecventa_max = frecventa[cuvant_max]

    return (cuvant_max, frecventa_max)


def este_isograma(text: str):

    if not isinstance(text, str):
        return "Eroare: Parametrul text trebuie să fie un șir de caractere."

    litere_procesate = [char.lower() for char in text if 'a' <= char.lower() <= 'z']


    return len(litere_procesate) == len(set(litere_procesate))


def numere_distincte(lista: list[int]):

    if not isinstance(lista, list) or not all(isinstance(x, int) for x in lista):
        return "Eroare: Lista trebuie să conțină doar numere întregi."

    if not lista:
        return "Lista este goală."


    return len(lista) == len(set(lista))


def timp_in_format(secunde: int):

    if not isinstance(secunde, int):
        return "Eroare: numărul de secunde trebuie să fie un număr întreg."

    if secunde < 0:
        return "Eroare: numărul de secunde trebuie să fie nenegativ."


    ore = secunde // 3600
    secunde %= 3600
    minute = secunde // 60
    secunde %= 60


    return f"{ore:02d}:{minute:02d}:{secunde:02d}"


def parola_valida(parola: str):

    if not isinstance(parola, str):
        return "Eroare: Parametrul parola trebuie să fie un șir de caractere."

    valida = True


    if len(parola) < 8:
        valida = False


    are_litera = any(char.isalpha() for char in parola)
    if not are_litera:
        valida = False


    are_cifra = any(char.isdigit() for char in parola)
    if not are_cifra:
        valida = False


    return valida


def in_binar(n: int):

    if not isinstance(n, int):
        return "Eroare: Parametrul n trebuie să fie un număr întreg."

    if n < 0:
        return "Eroare: Numărul trebuie să fie nenegativ (n >= 0)."

    if n == 0:
        return "0"

    binar = ""
    temp_n = n
    while temp_n > 0:
        binar = str(temp_n % 2) + binar
        temp_n //= 2

    return binar


def numar_unic(lista: list[int]):


    if not isinstance(lista, list) or not all(isinstance(x, int) for x in lista):
        return "Eroare: Lista trebuie să conțină doar numere întregi."

    if not lista:
        return "Eroare: Lista nu poate fi goală."


    numar_unic_val = 0
    for num in lista:
        numar_unic_val ^= num


    frecventa = {}
    for num in lista:
        frecventa[num] = frecventa.get(num, 0) + 1

    situatie_respectata = True
    for num, count in frecventa.items():
        if num == numar_unic_val:
            if count != 1:
                situatie_respectata = False
                break
        elif count != 2:
            situatie_respectata = False
            break

    if situatie_respectata:
        return numar_unic_val
    else:
        return "Eroare: Structura listei (un singur număr unic, restul de două ori) nu este respectată."


def sunt_anagrame(a: str, b: str):


    if not isinstance(a, str) or not isinstance(b, str):
        return "Eroare: Ambii parametri trebuie să fie șiruri de caractere."

    def normalizeaza(text: str) -> list:
        return sorted([char.lower() for char in text if char.isalpha()])

    normalized_a = normalizeaza(a)
    normalized_b = normalizeaza(b)

    return normalized_a == normalized_b




if __name__ == '__main__':
    print("--- Testare Funcții Modificate (Returnează Valori sau Eroare Text) ---")


    print(f"1. Suma cifrelor lui 123: {suma_cifrelor(123)}")
    print(f"1. Suma cifrelor lui -99: {suma_cifrelor(-99)}")
    print(f"1. Eșec (Tip greșit): {suma_cifrelor('abc')}")
    print("---")


    print(f"2. CMMDC(12, 18): {cmmdc(12, 18)}")  # 6
    print(f"2. CMMDC(7, 5): {cmmdc(7, 5)}")  # 1
    print(f"2. Eșec (0, 0): {cmmdc(0, 0)}")
    print("---")


    print(f"3. CMMMC(4, 6): {cmmmc(4, 6)}")  # 12
    print(f"3. CMMMC(7, 14): {cmmmc(7, 14)}")  # 14
    print(f"3. Eșec (cu 0): {cmmmc(10, 0)}")
    print("---")


    print(f"4. Divizori pentru 6: {numar_divizori(6)}")  # 4 (1, 2, 3, 6)
    print(f"4. Divizori pentru 16: {numar_divizori(16)}")  # 5 (1, 2, 4, 8, 16)
    print(f"4. Eșec (negativ): {numar_divizori(-4)}")
    print("---")


    print(f"5. Prime până la 10: {lista_prime_pana_la(10)}")  # [2, 3, 5, 7]
    print(f"5. Prime până la 1: {lista_prime_pana_la(1)}")
    print("---")


    print(f"6. Pare din [1, 2, 8, 3, 10, 5]: {filtreaza_pare([1, 2, 8, 3, 10, 5])}")  # [2, 8, 10]
    print(f"6. Pare din [1, 3, 5]: {filtreaza_pare([1, 3, 5])}")
    print("---")


    print(f"7. Produs scalar ([1, 2], [3, 5.5]): {produs_scalar([1, 2], [3, 5.5])}")  # 14.0
    print(f"7. Eșec (lungimi): {produs_scalar([1, 2, 3], [4, 5])}")
    print("---")


    print(f"8. Medie ponderată ([10, 7], [0.5, 0.5]): {medie_ponderata([10, 7], [0.5, 0.5])}")  # 8.5
    print(f"8. Eșec (suma ponderilor 0): {medie_ponderata([10, 5], [1, -1])}")
    print("---")


    print(f"9. Rotire [1, 2, 3, 4, 5] cu 2: {rotire_dreapta([1, 2, 3, 4, 5], 2)}")  # [4, 5, 1, 2, 3]
    print(f"9. Rotire listă goală: {rotire_dreapta([], 1)}")
    print("---")


    print(f"10. Interclasare [1, 2, 5] și [2, 7]: {interclaseaza([1, 2, 5], [2, 7])}")  # [1, 2, 2, 5, 7]
    print(f"10. Eșec (sortare): {interclaseaza([5, 1], [2, 7])}")
    print("---")


    print(f"11. Fără duplicate [1, 4, 2, 7, 4, 1]: {elimina_duplicate([1, 4, 2, 7, 4, 1])}")  # [1, 4, 2, 7]
    print("---")


    print(f"12. Frecvența 'Ana are mere': {frecventa_litere('Ana are mere')}")
    print(f"12. Frecvența ' ': {frecventa_litere(' ')}")
    print("---")


    print(f"13. Frecvent 'ana are ana mere ana': {cel_mai_frecvent_cuvant('ana are ana mere ana')}")  # ('ana', 3)
    print(f"13. Frecvent (gol): {cel_mai_frecvent_cuvant('')}")
    print("---")


    print(f"14. 'Salutare' isogramă?: {este_isograma('Salutare')}")  # False ('a', 'a')
    print(f"14. 'sub Denta' isogramă?: {este_isograma('sub Denta')}")  # True
    print("---")


    print(f"15. Distincte [1, 2, 3, 1]?: {numere_distincte([1, 2, 3, 1])}")  # False
    print(f"15. Distincte [1, 2, 3, 4]?: {numere_distincte([1, 2, 3, 4])}")  # True
    print(f"15. Listă goală: {numere_distincte([])}")
    print("---")


    print(f"16. 3661 secunde: {timp_in_format(3661)}")  # 01:01:01
    print(f"16. 75 secunde: {timp_in_format(75)}")  # 00:01:15
    print(f"16. Eșec (negativ): {timp_in_format(-10)}")
    print("---")


    print(f"17. 'parola12' validă?: {parola_valida('parola12')}")  # True
    print(f"17. 'parola' validă?: {parola_valida('parola')}")  # False (Lungime și cifră)
    print("---")


    print(f"18. 5 în binar: {in_binar(5)}")  # 101
    print(f"18. 0 în binar: {in_binar(0)}")  # 0
    print(f"18. Eșec (negativ): {in_binar(-2)}")
    print("---")


    print(f"19. Număr unic [1, 4, 2, 1, 4]: {numar_unic([1, 4, 2, 1, 4])}")  # 2
    print(f"19. Eșec (structura): {numar_unic([1, 2, 3])}")
    print("---")


    print(f"20. 'listen' și 'silent' anagrame?: {sunt_anagrame('listen', 'silent')}")  # True
    print(f"20. 'hello' și 'world' anagrame?: {sunt_anagrame('hello', 'world')}")  # False
    print("---")