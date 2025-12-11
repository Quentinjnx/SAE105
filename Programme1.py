def lire_evenement_ics(fichier):
    with open(fichier, "r", encoding="utf-8") as f:
        lignes = f.readlines()

    uid = ""
    summary = ""
    location = ""
    description = ""
    dtstart = ""
    dtend = ""

    for ligne in lignes:
        ligne = ligne.strip()

        if ligne.startswith("UID:"):
            uid = ligne.split(":")[1]

        elif ligne.startswith("SUMMARY:"):
            summary = ligne.split(":")[1]

        elif ligne.startswith("LOCATION:"):
            location = ligne.split(":")[1]

        elif ligne.startswith("DESCRIPTION:"):
            description = ligne.split(":")[1]

        elif ligne.startswith("DTSTART:"):
            dtstart = ligne.split(":")[1]

        elif ligne.startswith("DTEND:"):
            dtend = ligne.split(":")[1]

    def convertir_datetime(dt):
        annee = dt[0:4]
        mois  = dt[4:6]
        jour  = dt[6:8]
        heure = dt[9:11]
        minute = dt[11:13]
        return f"{jour}-{mois}-{annee}", f"{heure}:{minute}"

    date, heure = convertir_datetime(dtstart)

    h1, m1 = int(dtstart[9:11]), int(dtstart[11:13])
    h2, m2 = int(dtend[9:11]), int(dtend[11:13])

    duree_h = h2 - h1
    duree_m = m2 - m1
    if duree_m < 0:
        duree_m += 60
        duree_h -= 1

    duree = f"{duree_h:02d}:{duree_m:02d}"

    parties = description.split("\\n")
    groupes = parties[-1] if len(parties) >= 1 else "vide"
    profs = parties[-2] if len(parties) >= 2 else "vide"

    modalite = ""
    if "CM" in summary:
        modalite = "CM"
    elif "TD" in summary:
        modalite = "TD"
    elif "TP" in summary:
        modalite = "TP"
    else:
        modalite = "vide"

    csv = f"{uid};{date};{heure};{duree};{modalite};{summary};{location};{profs};{groupes}"
    return csv


fichier = "ADE_RT1_Septembre2025_Decembre2025.ics"
print(lire_evenement_ics(fichier))
