
# Methode de chiffrement : César / Templiers / Transposition / Vigenère / OTP


import math
from collections import Counter

# ────────────────────────────────────────────────────────────────
#  UTILITAIRES
# ────────────────────────────────────────────────────────────────

def nettoyer_cle(cle: str) -> str:
    return "".join(c.upper() for c in cle if c.isalpha())

def lettres_seulement(texte: str) -> str:
    return "".join(c for c in texte.upper() if c.isalpha())

def saisir_texte_multiligne(invite: str = "") -> str:
    if invite:
        print(f"  {invite}")
    print("  (Terminez avec une ligne contenant uniquement 'FIN')")
    lignes = []
    while True:
        ligne = input()
        if ligne.strip().upper() == "FIN":
            break
        lignes.append(ligne)
    return "\n".join(lignes)

def sep(c="─", n=64):
    print(c * n)

def titre_section(texte: str):
    print(f"\n{'═'*64}")
    print(f"  {texte}")
    print(f"{'═'*64}")


# ════════════════════════════════════════════════════════════════
#  1. CHIFFREMENT DE CÉSAR  (ROT-n)
# ════════════════════════════════════════════════════════════════

def cesar_chiffrer(texte: str, n: int) -> str:
    res = []
    for c in texte:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            res.append(chr((ord(c) - base + n) % 26 + base))
        else:
            res.append(c)
    return "".join(res)

def cesar_dechiffrer(texte: str, n: int) -> str:
    return cesar_chiffrer(texte, -n)

def menu_cesar():
    titre_section("METHODE DE CESAR  (ROT-n)")
    print("""
  Principe du cours :
  ┌─────────────────────────────────────────────────────────────┐
  │ Jules César décale les lettres de 3 positions → ROT3.       │
  │ De façon analogue : ROT4, ROT5, … ROT13.                   │
  │ Exemple ROT13 : "ABCDEF" → "NOPQRS"                         │
  └─────────────────────────────────────────────────────────────┘""")

    n_str = input("\n  Décalage (ex: 3 pour ROT3, 13 pour ROT13) : ").strip()
    try:
        n = int(n_str) % 26
    except ValueError:
        print("  Valeur invalide.\n"); return

    print("\n  a) Chiffrer   b) Déchiffrer")
    sens = input("  Choix : ").strip().lower()
    if sens not in ("a", "b"):
        print("  Choix invalide.\n"); return

    texte = saisir_texte_multiligne("Texte :")
    if not texte.strip():
        print("  Texte vide.\n"); return

    if sens == "a":
        res = cesar_chiffrer(texte, n)
        label = "CHIFFRE"
    else:
        res = cesar_dechiffrer(texte, n)
        label = "DECHIFFRE"

    print(f"\n  ── Résultat {label} (ROT{n}) ──")
    print(f"  {res}\n")

    voir = input("  Voir le tableau lettre par lettre ? (o/n) : ").strip().lower()
    if voir == "o":
        print(f"\n  {'Orig':<8} {'Valeur P':<12} {'Operation':<22} {'Résultat'}")
        sep()
        for c in texte:
            if c.isalpha():
                base = ord('A') if c.isupper() else ord('a')
                p = ord(c) - base
                r = (p + n) % 26 if sens == "a" else (p - n) % 26
                signe = "+" if sens == "a" else "-"
                op = f"({p} {signe} {n}) mod 26 = {r}"
                print(f"  {c:<8} {p:<12} {op:<22} {chr(r + base)}")
        print()


# ════════════════════════════════════════════════════════════════
#  2. CHIFFREMENT DES TEMPLIERS  (substitution monoalphabétique)
# ════════════════════════════════════════════════════════════════

TEMPLIERS_TABLE = {
    'A': '[>]', 'B': '[<]', 'C': '[^]', 'D': '[v]',
    'E': '<|>', 'F': '>|<', 'G': '/|/', 'H': '\\|\\',
    'I': '<>',  'J': '><',  'K': '/\\', 'L': '\\/',
    'M': '|>|', 'N': '|<|', 'O': '(o)', 'P': '(p)',
    'Q': '(q)', 'R': '(r)', 'S': '{s}', 'T': '{t}',
    'U': '{u}', 'V': '{v}', 'W': '{w}', 'X': '{x}',
    'Y': '[y]', 'Z': '[z]'
}

def menu_templiers():
    titre_section("CHIFFRES DES TEMPLIERS  (substitution monoalphabétique)")
    print("""
  Principe du cours :
  ┌─────────────────────────────────────────────────────────────┐
  │ L'ordre des Templiers remplace chaque lettre par un symbole.│
  │ Déf. "mono-alphabétique" : remplacer chaque lettre du       │
  │ message clair par une autre lettre ou un symbole.           │
  └─────────────────────────────────────────────────────────────┘
  Table (simplifiée) :""")
    for i, (k, v) in enumerate(TEMPLIERS_TABLE.items()):
        print(f"  {k}→{v}", end="   ")
        if (i + 1) % 6 == 0:
            print()
    print("\n")
    texte = saisir_texte_multiligne("Texte à chiffrer :")
    if not texte.strip():
        print("  Texte vide.\n"); return
    res = " ".join(TEMPLIERS_TABLE.get(c.upper(), c) for c in texte if c.isalpha() or c == ' ')
    print(f"\n  ── Texte chiffré ──\n  {res}\n")


# ════════════════════════════════════════════════════════════════
#  3. TRANSPOSITION
# ════════════════════════════════════════════════════════════════

def transposition_chiffrer(texte: str, nb_colonnes: int) -> str:
    t = lettres_seulement(texte)
    reste = len(t) % nb_colonnes
    if reste:
        t += 'X' * (nb_colonnes - reste)
    nb_lignes = len(t) // nb_colonnes
    return "".join(t[lig * nb_colonnes + col]
                   for col in range(nb_colonnes)
                   for lig in range(nb_lignes))

def transposition_dechiffrer(texte: str, nb_colonnes: int) -> str:
    t = lettres_seulement(texte)
    nb_lignes = math.ceil(len(t) / nb_colonnes)
    cols = []
    idx = 0
    for col in range(nb_colonnes):
        cols.append(t[idx:idx + nb_lignes])
        idx += nb_lignes
    return "".join(cols[col][lig]
                   for lig in range(nb_lignes)
                   for col in range(nb_colonnes)
                   if lig < len(cols[col]))

def afficher_tableau_transposition(texte: str, nb_colonnes: int):
    t = lettres_seulement(texte)
    reste = len(t) % nb_colonnes
    if reste:
        t += 'X' * (nb_colonnes - reste)
    nb_lignes = len(t) // nb_colonnes
    largeur = nb_colonnes * 4 + 4
    print(f"\n  Tableau ({nb_lignes} lignes × {nb_colonnes} colonnes) :")
    print("  " + "".join(f" C{c+1} " for c in range(nb_colonnes)))
    sep("─", largeur)
    for i in range(nb_lignes):
        row = t[i * nb_colonnes:(i + 1) * nb_colonnes]
        print("  " + "".join(f"  {c} " for c in row))
    sep("─", largeur)
    print("\n  Lecture colonne par colonne :")
    for col in range(nb_colonnes):
        colonne = "".join(t[lig * nb_colonnes + col] for lig in range(nb_lignes))
        print(f"  Colonne {col+1} : {colonne}")
    print()

def menu_transposition():
    titre_section("METHODE DE TRANSPOSITION")
    print("""
  Principe du cours :
  ┌─────────────────────────────────────────────────────────────┐
  │ Transposition = changer l'ordre des lettres du message.     │
  │ On écrit le message ligne par ligne dans un tableau,        │
  │ puis on lit colonne par colonne pour chiffrer.              │
  │ Rq: possible de combiner transposition + substitution.      │
  └─────────────────────────────────────────────────────────────┘""")

    print("\n  a) Chiffrer   b) Déchiffrer")
    sens = input("  Choix : ").strip().lower()
    if sens not in ("a", "b"):
        print("  Choix invalide.\n"); return

    texte = saisir_texte_multiligne("Texte :")
    if not texte.strip():
        print("  Texte vide.\n"); return

    nb_str = input("\n  Nombre de colonnes : ").strip()
    try:
        nb = int(nb_str)
        assert nb >= 2
    except (ValueError, AssertionError):
        print("  Valeur invalide (min 2).\n"); return

    if sens == "a":
        voir = input("  Afficher le tableau de construction ? (o/n) : ").strip().lower()
        if voir == "o":
            afficher_tableau_transposition(texte, nb)
        res = transposition_chiffrer(texte, nb)
        print(f"\n  ── Message CHIFFRE ──\n  {res}\n")
    else:
        res = transposition_dechiffrer(texte, nb)
        print(f"\n  ── Message DECHIFFRE ──\n  {res}\n")


# ════════════════════════════════════════════════════════════════
#  4. CHIFFREMENT DE VIGENÈRE
# ════════════════════════════════════════════════════════════════

def vigenere_chiffrer(texte: str, cle: str) -> str:
    res = []
    cle = nettoyer_cle(cle)
    idx = 0
    for c in texte:
        if c.isalpha():
            k = ord(cle[idx % len(cle)]) - ord('A')
            base = ord('A') if c.isupper() else ord('a')
            res.append(chr((ord(c) - base + k) % 26 + base))
            idx += 1
        else:
            res.append(c)
    return "".join(res)

def vigenere_dechiffrer(texte: str, cle: str) -> str:
    res = []
    cle = nettoyer_cle(cle)
    idx = 0
    for c in texte:
        if c.isalpha():
            k = ord(cle[idx % len(cle)]) - ord('A')
            base = ord('A') if c.isupper() else ord('a')
            res.append(chr((ord(c) - base - k) % 26 + base))
            idx += 1
        else:
            res.append(c)
    return "".join(res)

def afficher_table_vigenere():
    titre_section("TABLE DE VIGENERE (26x26)  — cours page 3")
    print("      " + "   ".join(chr(65 + i) for i in range(26)))
    sep("─", 82)
    for row in range(26):
        ligne = chr(65 + row) + " │  "
        ligne += "   ".join(chr((row + col) % 26 + 65) for col in range(26))
        print(f"  {ligne}")
    print()

def afficher_etapes_cle(texte: str, cle: str, mode: str):
    """
    4 étapes pédagogiques conformes au cours :
      Étape 1 : valeurs U_k de la clé
      Étape 2 : extension périodique
      Étape 3 : formule lettre par lettre
      Étape 4 : récapitulatif aligné
    """
    cle_n = nettoyer_cle(cle)
    lettres = [c for c in texte if c.isalpha()]
    n = len(lettres)
    cle_etendue = "".join(cle_n[i % len(cle_n)] for i in range(n))

    # ── Étape 1 ──────────────────────────────────────────────
    print(f"\n{'═'*64}")
    print("  ETAPE 1 — Valeurs U_k de la cle (rang dans l'alphabet - 1)")
    sep()
    print(f"  Mot cle      : « {cle} »")
    print(f"  Cle nettoyee : « {cle_n} »  (longueur = {len(cle_n)})")
    print()
    print("  Exemple du cours avec CHAT :")
    print("  C=2 (U1), H=7 (U2), A=0 (U3), T=19 (U4), C=2 (U5), ...")
    print()
    for i, c in enumerate(cle_n):
        uk = ord(c) - ord('A')
        print(f"    U{i+1} = {uk:<3}  ({c} est la {uk+1}e lettre → décalage = {uk})")

    # ── Étape 2 ──────────────────────────────────────────────
    print(f"\n{'─'*64}")
    print("  ETAPE 2 — Extension periodique de la cle")
    print("  (On prolonge (U_n) de façon periodique sur toute la longueur du texte)")
    sep()
    BLOC = 26
    t_str = "".join(lettres)
    for start in range(0, n, BLOC):
        seg_t = t_str[start:start + BLOC]
        seg_k = cle_etendue[start:start + BLOC]
        seg_u = " ".join(str(ord(k) - ord('A')).rjust(2) for k in seg_k)
        print(f"  Texte [{start+1:>3} – {min(start+BLOC, n):>3}] :  {' '.join(seg_t)}")
        print(f"  Cle   [{start+1:>3} – {min(start+BLOC, n):>3}] :  {' '.join(seg_k)}")
        print(f"  U_k                :  {seg_u}")
        print()

    # ── Étape 3 ──────────────────────────────────────────────
    print(f"{'─'*64}")
    print("  ETAPE 3 — Application de la formule (avec la table de Vigenere)")
    if mode == "C":
        print("  Chiffrement : C_i = (P_i + U_k) mod 26")
        print("  Utilisation table : ligne = lettre claire, colonne = lettre cle")
    else:
        print("  Dechiffrement : P_i = (C_i - U_k + 26) mod 26")
        print("  Utilisation table : ligne de la cle, trouver la lettre chiffree")
    sep()
    print(f"  {'#':<5} {'Entree':<8} {'P_i':<6} {'Cle':<6} {'U_k':<6} {'Operation':<28} {'Res':<5} {'Lettre'}")
    sep("─")
    MAX = 60
    for i, c in enumerate(lettres[:MAX]):
        k = cle_etendue[i]
        uk = ord(k) - ord('A')
        pi = ord(c.upper()) - ord('A')
        if mode == "C":
            ri = (pi + uk) % 26
            op = f"({pi} + {uk}) mod 26 = {ri}"
        else:
            ri = (pi - uk + 26) % 26
            op = f"({pi} - {uk} + 26) mod 26 = {ri}"
        lr = chr(ri + (ord('A') if c.isupper() else ord('a')))
        print(f"  {i+1:<5} {c:<8} {pi:<6} {k:<6} {uk:<6} {op:<28} {ri:<5} {lr}")
    if n > MAX:
        print(f"  ... ({n - MAX} lettre(s) non affichees)")

    # ── Étape 4 ──────────────────────────────────────────────
    print(f"\n{'─'*64}")
    print("  ETAPE 4 — Recapitulatif aligne")
    sep()
    if mode == "C":
        rf = vigenere_chiffrer(texte, cle)
        print(f"  Texte clair   : {texte[:70]}{'...' if len(texte) > 70 else ''}")
        print(f"  Cle etendue   : {cle_etendue[:70]}{'...' if n > 70 else ''}")
        print(f"  Texte chiffre : {rf[:70]}{'...' if len(rf) > 70 else ''}")
    else:
        rf = vigenere_dechiffrer(texte, cle)
        print(f"  Texte chiffre : {texte[:70]}{'...' if len(texte) > 70 else ''}")
        print(f"  Cle etendue   : {cle_etendue[:70]}{'...' if n > 70 else ''}")
        print(f"  Texte clair   : {rf[:70]}{'...' if len(rf) > 70 else ''}")
    print(f"{'═'*64}\n")

def afficher_tableau_simple(texte: str, cle: str, mode: str):
    cle_n = nettoyer_cle(cle)
    print(f"\n  {'Lettre':<10} {'Cle':<8} {'Decalage':<14} {'Resultat'}")
    sep()
    idx = 0
    for c in texte:
        if c.isalpha():
            k = cle_n[idx % len(cle_n)]
            d = ord(k) - ord('A')
            base = ord('A') if c.isupper() else ord('a')
            if mode == "C":
                r = chr((ord(c) - base + d) % 26 + base)
                signe = f"+{d}"
            else:
                r = chr((ord(c) - base - d) % 26 + base)
                signe = f"-{d}"
            print(f"  {c:<10} {k:<8} {signe:<14} {r}")
            idx += 1
    print()

def menu_vigenere():
    titre_section("CHIFFREMENT DE VIGENERE  (Blaise de Vigenere, XVIe siecle)")
    print("""
  Principe du cours :
  ┌─────────────────────────────────────────────────────────────┐
  │ Blaise de Vigenere introduit un chiffrement polyalphabetique│
  │ rendant l'analyse statistique des frequences inefficace.    │
  │ L'idee : le chiffrement d'une lettre est VARIABLE suivant   │
  │ sa position dans le message clair.                          │
  │                                                             │
  │ Exemple du cours :                                          │
  │   Message clair : "Voici un exemple"                        │
  │   Mot cle       : "CHAT"                                    │
  │   C=2, H=7, A=0, T=19, C=2, H=7, A=0, ...                 │
  │   → Texte chiffre : "XVIVKUBNUXZLMINL"                     │
  └─────────────────────────────────────────────────────────────┘""")

    while True:
        print("\n  a) Chiffrer    b) Dechiffrer    c) Table Vigenere    r) Retour")
        choix = input("  Choix : ").strip().lower()
        if choix == "r":
            break
        if choix == "c":
            afficher_table_vigenere()
            continue
        if choix not in ("a", "b"):
            print("  Choix invalide."); continue

        mode = "C" if choix == "a" else "D"
        label = "chiffrer" if mode == "C" else "dechiffrer"

        texte = saisir_texte_multiligne(f"Texte a {label} :")
        if not texte.strip():
            print("  Texte vide."); continue

        # ── CHIFFREMENT : l'utilisateur donne la clé ──────────
        if mode == "C":
            cle = input("\n  Mot cle (ex: CHAT) : ").strip()
            if not nettoyer_cle(cle):
                print("  Cle invalide."); continue
            res = vigenere_chiffrer(texte, cle)
            titre_r = "TEXTE CHIFFRE"

        # ── DECHIFFREMENT : clé trouvée AUTOMATIQUEMENT ───────
        else:
            print("\n  La machine va trouver la cle automatiquement")
            print("  par la methode de Kasiski (cours chapitre 1)...")
            cle = auto_cryptanalyse(texte, verbose=True)

            # Proposer de corriger si le texte est trop court
            corriger = input(f"  Voulez-vous utiliser une autre cle ? (o/n) [defaut: {cle}] : ").strip().lower()
            if corriger == "o":
                cle_manuelle = input("  Entrer la cle correcte : ").strip()
                if nettoyer_cle(cle_manuelle):
                    cle = cle_manuelle

            res = vigenere_dechiffrer(texte, cle)
            titre_r = "TEXTE DECHIFFRE"

        print(f"\n  Cle utilisee : « {nettoyer_cle(cle)} »")
        print(f"\n  ┌── {titre_r} {'─'*(44-len(titre_r))}┐")
        for ligne in res.split("\n"):
            print(f"  │  {ligne}")
        print(f"  └{'─'*49}┘")

        v1 = input("\n  Tableau simple lettre/cle/resultat ? (o/n) : ").strip().lower()
        if v1 == "o":
            afficher_tableau_simple(texte, cle, mode)

        v2 = input("  Afficher les etapes completes de la cle ? (o/n) : ").strip().lower()
        if v2 == "o":
            afficher_etapes_cle(texte, cle, mode)

        sauver = input("  Sauvegarder dans un fichier ? (o/n) : ").strip().lower()
        if sauver == "o":
            nom = input("  Nom du fichier : ").strip() or "resultat_vigenere.txt"
            with open(nom, "w", encoding="utf-8") as f:
                f.write(f"Mode    : {'Chiffrement' if mode=='C' else 'Dechiffrement'}\n")
                f.write(f"Cle     : {nettoyer_cle(cle)}\n")
                f.write(f"Texte   : {texte}\n")
                f.write(f"{titre_r}:\n{res}\n")
            print(f"  Sauvegarde dans « {nom} »\n")


# ════════════════════════════════════════════════════════════════
#  5. CRYPTANALYSE DE VIGENÈRE  (méthode de Kasiski)
# ════════════════════════════════════════════════════════════════

def pgcd(a, b):
    while b:
        a, b = b, a % b
    return a

def pgcd_liste(lst):
    r = lst[0]
    for x in lst[1:]:
        r = pgcd(r, x)
    return r

def trouver_repetitions(texte: str, longueur_min: int = 3):
    t = lettres_seulement(texte)
    repetitions = {}
    for l in range(longueur_min, 6):
        for i in range(len(t) - l):
            seq = t[i:i + l]
            positions = [j for j in range(i + 1, len(t) - l + 1) if t[j:j + l] == seq]
            if positions and seq not in repetitions:
                repetitions[seq] = [i] + positions
    return repetitions

def construire_textes_test(texte: str, L: int):
    t = lettres_seulement(texte)
    return ["".join(t[i] for i in range(offset, len(t), L))
            for offset in range(L)]

def auto_cryptanalyse(texte: str, verbose: bool = True) -> str:
    """
    Trouve automatiquement la clé Vigenère par la méthode Kasiski.
    Retourne la clé probable. Si verbose=True, affiche toutes les étapes.
    """
    t_propre = lettres_seulement(texte)

    if verbose:
        print(f"\n{'═'*64}")
        print("  [AUTO-CRYPTANALYSE — Methode de Kasiski]")
        print(f"  Texte chiffre : {len(t_propre)} lettres")
        print(f"{'═'*64}")

    # ── Étape 1 : répétitions ────────────────────────────────────
    if verbose:
        print(f"\n  ETAPE 1 — Recherche des sequences repetees (3+ lettres)")
        sep()

    reps = trouver_repetitions(texte)
    distances_all = []
    L = 4  # valeur par défaut si pas de répétitions

    if not reps:
        if verbose:
            print("  Aucune repetition trouvee. Longueur de cle supposee : 4")
    else:
        for seq, positions in sorted(reps.items(), key=lambda x: -len(x[1]))[:10]:
            dists = [positions[i+1] - positions[i] for i in range(len(positions)-1)]
            distances_all.extend(dists)
            if verbose:
                print(f"  « {seq} »  positions {positions}  distances {dists}")

        if verbose:
            print(f"\n  Toutes les distances : {distances_all}")

        # ── Étape 2 : PGCD ──────────────────────────────────────
        if verbose:
            print(f"\n  ETAPE 2 — PGCD des distances → longueur probable de la cle")
            sep()

        L = pgcd_liste(distances_all)

        if verbose:
            d_aff = distances_all[:8]
            suite = "..." if len(distances_all) > 8 else ""
            print(f"  PGCD{d_aff}{suite} = {L}")
            print(f"  => Longueur probable du mot cle : {L}")

    # ── Étape 3 : textes test + fréquences ──────────────────────
    if verbose:
        print(f"\n  ETAPE 3 — {L} textes test (1 lettre sur {L})")
        print(f"  Texte test 1 : positions 1, {1+L}, {1+2*L}, ...")
        sep()

    textes_test = construire_textes_test(texte, L)
    cle = ""

    for i, tt in enumerate(textes_test):
        cpt = Counter(tt.upper())
        if not cpt:
            cle += "A"; continue
        lettre_freq, nb = cpt.most_common(1)[0]
        decalage = (ord(lettre_freq) - ord('E') + 26) % 26
        lk = chr(decalage + ord('A'))
        cle += lk
        if verbose:
            print(f"  Texte test {i+1} : {tt[:35]}{'...' if len(tt)>35 else ''}")
            print(f"    + frequente : {lettre_freq} ({nb}x)")
            print(f"    ({ord(lettre_freq)-65} - {ord('E')-65} + 26) mod 26 = {decalage}")
            print(f"    => Lettre {i+1} de la cle : [{lk}]\n")

    if verbose:
        print(f"{'═'*64}")
        print(f"  *** CLE TROUVEE AUTOMATIQUEMENT : « {cle} » ***")
        print(f"{'═'*64}\n")

    return cle


def menu_cryptanalyse():
    titre_section("CRYPTANALYSE DE VIGENERE  (methode de Kasiski)")
    print("""
  Principe du cours :
  ┌─────────────────────────────────────────────────────────────┐
  │ Vigenere est reste invaincu ~300 ans.                       │
  │ En 1863, Friedrich Kasiski publie sa methode d'attaque.     │
  │                                                             │
  │ Etapes :                                                    │
  │ 1. Trouver les sequences (3+ lettres) qui se repetent.      │
  │ 2. Calculer PGCD des distances → longueur probable de cle.  │
  │ 3. Former des textes test : 1 lettre sur L.                 │
  │ 4. Analyse stat : lettre la + frequente ≈ 'E' en francais.  │
  │    Decalage cle = (freq - E + 26) mod 26                    │
  └─────────────────────────────────────────────────────────────┘""")

    texte = saisir_texte_multiligne("Texte chiffre a analyser :")
    if not texte.strip():
        print("  Texte vide.\n"); return

    # Toute la logique est dans auto_cryptanalyse
    cle_trouvee = auto_cryptanalyse(texte, verbose=True)

    # Déchiffrement automatique avec la clé trouvée
    res = vigenere_dechiffrer(texte, cle_trouvee)
    print(f"\n  ┌── TEXTE DECHIFFRE (cle: {cle_trouvee}) {'─'*(36-len(cle_trouvee))}┐")
    for ligne in (res[:400] + ("..." if len(res) > 400 else "")).split("\n"):
        print(f"  │  {ligne}")
    print(f"  └{'─'*49}┘\n")

    # Correction optionnelle
    autre = input("  La cle semble incorrecte ? Essayer une autre cle ? (o/n) : ").strip().lower()
    if autre == "o":
        cle2 = input("  Cle correcte : ").strip()
        if nettoyer_cle(cle2):
            res2 = vigenere_dechiffrer(texte, cle2)
            print(f"\n  ── Dechiffre avec « {cle2} » ──")
            print(f"  {res2[:400]}{'...' if len(res2)>400 else ''}\n")


# ════════════════════════════════════════════════════════════════
#  6. ONE-TIME PAD  (Masque jetable)
# ════════════════════════════════════════════════════════════════

def otp_binaire(texte: str, masque_bin: str):
    bits_m = "".join(format(ord(c), '07b') for c in texte)
    masque_ext = (masque_bin * (len(bits_m) // len(masque_bin) + 1))[:len(bits_m)]
    bits_c = "".join(str(int(a) ^ int(b)) for a, b in zip(bits_m, masque_ext))
    return bits_m, masque_ext, bits_c

def menu_otp():
    titre_section("ONE-TIME PAD — Masque jetable  (M' = M ⊕ K)")
    print("""
  Principe du cours :
  ┌─────────────────────────────────────────────────────────────┐
  │ La cryptanalyse de Vigenere n'est possible que si le mot    │
  │ cle est court. Solution : cle AUSSI LONGUE que le message.  │
  │                                                             │
  │ Methode binaire : M' = M ⊕ K  (operation XOR)             │
  │   1 ⊕ 1 = 0    1 ⊕ 0 = 1    0 ⊕ 1 = 1    0 ⊕ 0 = 0       │
  │                                                             │
  │ Code ASCII 7 bits : A=65 (1000001), Z=90 (1011010)         │
  │                                                             │
  │ IMPORTANT : On ne peut utiliser le masque QU'UNE SEULE FOIS │
  │ => d'ou le terme "masque jetable".                          │
  └─────────────────────────────────────────────────────────────┘""")

    print("\n  a) Chiffrer en binaire (ASCII 7 bits, comme le cours)")
    print("  b) Chiffrer en Vigenere (cle aussi longue que le message)")
    choix = input("  Choix : ").strip().lower()

    if choix == "a":
        texte = input("  Texte clair (ex: ALI) : ").strip()
        if not texte:
            print("  Texte vide.\n"); return

        # Afficher codes ASCII
        print(f"\n  ── Etape 1 : codes ASCII 7 bits ──")
        bits_total = ""
        for c in texte:
            b = format(ord(c), '07b')
            print(f"  {c} → {ord(c)} → {b}")
            bits_total += b
        print(f"\n  M = {bits_total}  ({len(bits_total)} bits)")

        masque = input(f"\n  Masque K ({len(bits_total)} bits de 0 et 1) : ").strip()
        masque = "".join(c for c in masque if c in "01")
        if not masque:
            print("  Masque invalide.\n"); return

        bm, mk, bc = otp_binaire(texte, masque)
        sep_bin = "─" * (len(bm) + 6)
        print(f"\n  ── Etape 2 : XOR bit a bit ──")
        print(f"  M  = {bm}")
        print(f"  K  = {mk}")
        print(f"  {sep_bin}")
        print(f"  M' = {bc}")
        print(f"\n  M' = M ⊕ K  (pour dechiffrer : M = M' ⊕ K  car K ⊕ K = 0)")
        print(f"\n  RAPPEL : Ce masque ne doit etre utilise QU'UNE SEULE FOIS !\n")

    elif choix == "b":
        texte = saisir_texte_multiligne("Texte clair :")
        if not texte.strip():
            print("  Texte vide.\n"); return
        n = len(lettres_seulement(texte))
        print(f"\n  Le texte contient {n} lettres.")
        print(f"  Le masque doit avoir AU MOINS {n} lettres.")
        cle = input("  Masque/cle : ").strip()
        lc = len(nettoyer_cle(cle))
        if lc < n:
            print(f"  Cle trop courte ({lc} < {n}). Ideal : meme longueur que le message.")
        res = vigenere_chiffrer(texte, cle)
        print(f"\n  ── Texte chiffre ──\n  {res}\n")
    else:
        print("  Choix invalide.\n")


# ════════════════════════════════════════════════════════════════
#  MENU PRINCIPAL
# ════════════════════════════════════════════════════════════════

def main():
    banniere = """
╔══════════════════════════════════════════════════════════════╗
║     Chapitre 1 — Historique de la Cryptographie              ║
║     Implementation basee sur le cours                        ║
╠══════════════════════════════════════════════════════════════╣
║  1. Cesar (ROT-n)        2. Templiers (substitution)         ║
║  3. Transposition        4. Vigenere (polyalphabetique)       ║
║  5. Cryptanalyse Kasiski  6. One-Time Pad                    ║
║  7. Table de Vigenere 26x26                                  ║
╚══════════════════════════════════════════════════════════════╝
"""
    print(banniere)

    while True:
        print("┌──────────────────────────────────────────────────────┐")
        print("│  1. Chiffrement de Cesar          (ROT-n)            │")
        print("│  2. Chiffrement des Templiers     (substitution)     │")
        print("│  3. Transposition                 (tableau)          │")
        print("│  4. Chiffrement de Vigenere       (polyalphabetique) │")
        print("│  5. Cryptanalyse de Vigenere      (Kasiski)          │")
        print("│  6. One-Time Pad                  (masque jetable)   │")
        print("│  7. Table de Vigenere             (26x26)            │")
        print("│  8. Quitter                                          │")
        print("└──────────────────────────────────────────────────────┘")
        choix = input("  Votre choix : ").strip()

        if   choix == "1": menu_cesar()
        elif choix == "2": menu_templiers()
        elif choix == "3": menu_transposition()
        elif choix == "4": menu_vigenere()
        elif choix == "5": menu_cryptanalyse()
        elif choix == "6": menu_otp()
        elif choix == "7": afficher_table_vigenere()
        elif choix == "8":
            print("\n  Au revoir !\n")
            break
        else:
            print("  Choix invalide. Reessayez.\n")


if __name__ == "__main__":
    main()