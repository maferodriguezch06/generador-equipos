import io
import random
import secrets
import time
import unicodedata
from collections import Counter

import numpy as np
import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Organizador de equipos creativos",
    layout="wide",
    initial_sidebar_state="collapsed",
)


st.markdown(
    """
    <style>
    :root {
        --ink: #251B2B;
        --muted: #74697A;
        --paper: #FFFDFE;
        --paper-soft: #F8F2FC;
        --card: rgba(255, 255, 255, .92);
        --line: #E9DFF0;
        --purple: #7C3AED;
        --purple-dark: #5B21B6;
        --purple-soft: #EEE5FF;
        --pink: #DB4F93;
        --pink-soft: #FCE8F3;
        --success: #3D7A5A;
        --success-soft: #EAF6EF;
    }

    * {
        box-sizing: border-box;
    }

    html, body, [class*="css"] {
        font-family: Inter, ui-sans-serif, system-ui, -apple-system,
                     BlinkMacSystemFont, "Segoe UI", sans-serif;
        color: var(--ink);
        font-size: 19px;
    }

    body {
        overflow-x: hidden;
    }

    .stApp {
        background:
            radial-gradient(circle at 8% 5%, rgba(219,79,147,.12), transparent 27rem),
            radial-gradient(circle at 92% 4%, rgba(124,58,237,.13), transparent 30rem),
            linear-gradient(180deg, #FFFDFE 0%, #F8F2FC 100%);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stToolbar"] {
        right: 1rem;
    }

    .block-container {
        max-width: 1220px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    /* CABECERA */
    .topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        margin-bottom: 3.2rem;
        animation: fadeDown .55s ease both;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: .8rem;
        font-size: 1.05rem;
        font-weight: 850;
        letter-spacing: -.025em;
    }

    .brand-mark {
        width: 42px;
        height: 42px;
        display: grid;
        place-items: center;
        border-radius: 13px;
        color: white;
        font-size: .9rem;
        font-weight: 900;
        background: linear-gradient(135deg, var(--purple-dark), var(--pink));
        box-shadow: 0 10px 24px rgba(91,33,182,.22);
    }

    .top-badge {
        padding: .55rem .85rem;
        border-radius: 999px;
        color: var(--muted);
        background: rgba(255,255,255,.76);
        border: 1px solid var(--line);
        font-size: .9rem;
        font-weight: 650;
        backdrop-filter: blur(12px);
    }

    /* HERO */
    .hero {
        max-width: 820px;
        margin: 0 auto 2rem;
        text-align: center;
        animation: fadeUp .7s ease both;
    }

    .eyebrow {
        display: inline-flex;
        align-items: center;
        gap: .45rem;
        margin-bottom: 1rem;
        color: var(--pink);
        font-size: .84rem;
        font-weight: 850;
        letter-spacing: .15em;
        text-transform: uppercase;
    }

    .hero h1 {
        margin: 0 0 1.2rem;
        font-family: Georgia, "Times New Roman", serif;
        font-size: clamp(3.4rem, 6.2vw, 5.9rem);
        line-height: .98;
        font-weight: 500;
        letter-spacing: -.055em;
        color: var(--ink);
    }

    .hero p {
        max-width: 760px;
        margin: 0 auto;
        color: var(--muted);
        font-size: 1.28rem;
        line-height: 1.65;
    }

    .hero-meta {
        display: flex;
        justify-content: center;
        flex-wrap: wrap;
        gap: .65rem;
        margin: 1.7rem auto 0;
    }

    .meta-pill {
        padding: .58rem .82rem;
        border-radius: 999px;
        color: var(--muted);
        background: rgba(255,255,255,.72);
        border: 1px solid var(--line);
        font-size: .92rem;
        font-weight: 650;
    }

    /* CARGADOR */
    .upload-wrap {
        max-width: 860px;
        margin: 2.3rem auto 1.7rem;
        padding: 1rem;
        border-radius: 30px;
        background: rgba(255,255,255,.58);
        border: 1px solid rgba(233,223,240,.92);
        box-shadow: 0 28px 80px rgba(73,42,91,.11);
        backdrop-filter: blur(18px);
        animation: fadeUp .75s .08s ease both;
    }

    [data-testid="stFileUploader"] {
        width: 100%;
    }

    [data-testid="stFileUploaderDropzone"] {
        position: relative;
        min-height: 250px;
        padding: 4.5rem 2rem 2rem !important;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 22px;
        border: 2px dashed #CDB7DA;
        background:
            linear-gradient(180deg, rgba(255,255,255,.98), rgba(251,247,253,.98));
        transition:
            transform .22s ease,
            border-color .22s ease,
            box-shadow .22s ease,
            background .22s ease;
    }

    [data-testid="stFileUploaderDropzone"]::before {
        content: "📄  Arrastra aquí tu archivo Excel";
        position: absolute;
        top: 1.8rem;
        left: 1rem;
        right: 1rem;
        text-align: center;
        color: var(--purple-dark);
        font-size: 1.28rem;
        font-weight: 850;
        letter-spacing: -.015em;
        pointer-events: none;
    }

    [data-testid="stFileUploaderDropzone"]::after {
        content: "También puedes seleccionarlo desde tu computador";
        position: absolute;
        top: 3.65rem;
        left: 1rem;
        right: 1rem;
        text-align: center;
        color: var(--muted);
        font-size: .96rem;
        pointer-events: none;
    }

    [data-testid="stFileUploaderDropzone"]:hover {
        transform: translateY(-3px);
        border-color: var(--purple);
        background: linear-gradient(180deg, #FFFFFF, #F9F2FD);
        box-shadow: 0 22px 52px rgba(91,33,182,.13);
    }

    [data-testid="stFileUploaderDropzoneInstructions"] {
        padding-top: 1rem;
    }

    [data-testid="stFileUploaderDropzoneInstructions"] > div > span {
        font-size: 1.05rem !important;
        font-weight: 750 !important;
        color: var(--ink) !important;
    }

    [data-testid="stFileUploaderDropzoneInstructions"] > div > small {
        font-size: .94rem !important;
        color: var(--muted) !important;
    }

    [data-testid="stFileUploaderDropzone"] button {
        min-height: 3rem;
        padding: .7rem 1.15rem;
        color: white !important;
        background: linear-gradient(135deg, var(--purple), var(--purple-dark)) !important;
        border: none !important;
        border-radius: 12px !important;
        font-size: 1rem !important;
        font-weight: 800 !important;
        box-shadow: 0 10px 24px rgba(91,33,182,.2);
        transition: transform .18s ease, box-shadow .18s ease;
    }

    [data-testid="stFileUploaderDropzone"] button:hover {
        transform: translateY(-2px);
        box-shadow: 0 14px 30px rgba(91,33,182,.28);
    }

    .file-note {
        max-width: 860px;
        margin: 0 auto 1.5rem;
        text-align: center;
        color: var(--muted);
        font-size: .98rem;
    }

    /* BOTONES */
    .action-row {
        max-width: 860px;
        margin: 1.2rem auto 2rem;
    }

    .stButton > button,
    .stDownloadButton > button {
        min-height: 3.25rem;
        border-radius: 13px;
        font-size: 1.02rem;
        font-weight: 800;
        border: 1px solid var(--line);
        transition:
            transform .18s ease,
            box-shadow .18s ease,
            border-color .18s ease,
            background .18s ease;
    }

    .stButton > button[kind="primary"] {
        color: white;
        border: none;
        background: linear-gradient(135deg, var(--purple), var(--purple-dark));
        box-shadow: 0 12px 28px rgba(91,33,182,.22);
    }

    .stButton > button[kind="primary"]::before {
        content: "✦";
        margin-right: .45rem;
    }

    .stButton > button[kind="primary"]:hover {
        transform: translateY(-3px);
        background: linear-gradient(135deg, #8B4EF2, #5B21B6);
        box-shadow: 0 17px 34px rgba(91,33,182,.28);
    }

    .stDownloadButton > button {
        color: var(--purple-dark);
        background: white;
        border-color: #DCCEE7;
    }

    .stDownloadButton > button:hover {
        transform: translateY(-2px);
        border-color: var(--purple);
        background: #FBF8FE;
        box-shadow: 0 10px 24px rgba(91,33,182,.1);
    }

    /* PROGRESO */
    [data-testid="stProgress"] {
        max-width: 860px;
        margin: 1.4rem auto;
    }

    [data-testid="stProgress"] > div > div {
        min-height: 14px;
        border-radius: 999px;
        background: #EDE4F2;
        overflow: hidden;
    }

    [data-testid="stProgress"] > div > div > div {
        border-radius: 999px;
        background: linear-gradient(90deg, var(--purple), var(--pink));
        box-shadow: 0 0 18px rgba(219,79,147,.25);
        transition: width .35s ease;
    }

    [data-testid="stProgress"] p {
        margin-top: .7rem;
        color: var(--muted);
        font-size: 1rem;
        font-weight: 650;
        text-align: center;
    }

    /* ÉXITO */
    .success-card {
        max-width: 860px;
        margin: 1.5rem auto 2rem;
        padding: 1.15rem 1.3rem;
        display: flex;
        align-items: center;
        gap: 1rem;
        border-radius: 18px;
        border: 1px solid #CDE7D7;
        background: linear-gradient(135deg, #F4FBF7, var(--success-soft));
        box-shadow: 0 14px 36px rgba(61,122,90,.09);
        animation: popIn .55s cubic-bezier(.2,.8,.2,1) both;
    }

    .success-icon {
        width: 48px;
        height: 48px;
        flex: 0 0 48px;
        display: grid;
        place-items: center;
        border-radius: 14px;
        background: white;
        color: var(--success);
        font-size: 1.35rem;
        box-shadow: 0 8px 20px rgba(61,122,90,.12);
    }

    .success-title {
        color: #2E6247;
        font-size: 1.18rem;
        font-weight: 850;
        margin-bottom: .15rem;
    }

    .success-copy {
        color: #638071;
        font-size: .96rem;
    }

    /* SECCIONES */
    .section-label {
        margin: 3rem 0 .55rem;
        color: var(--pink);
        font-size: .82rem;
        font-weight: 850;
        letter-spacing: .14em;
        text-transform: uppercase;
    }

    .section-title {
        margin: 0 0 .6rem;
        font-family: Georgia, "Times New Roman", serif;
        color: var(--ink);
        font-size: 2.5rem;
        font-weight: 500;
        letter-spacing: -.035em;
    }

    .section-copy {
        margin-bottom: 1.4rem;
        color: var(--muted);
        font-size: 1.05rem;
    }

    /* MÉTRICAS */
    div[data-testid="stMetric"] {
        padding: 1.05rem 1.15rem;
        border-radius: 17px;
        border: 1px solid var(--line);
        background: var(--card);
        box-shadow: 0 10px 30px rgba(73,42,91,.06);
        animation: fadeUp .5s ease both;
    }

    [data-testid="stMetricValue"] {
        color: var(--purple-dark);
        font-size: 2.35rem;
        font-weight: 800;
    }

    [data-testid="stMetricLabel"] {
        color: var(--muted);
        font-size: 1rem;
        font-weight: 700;
    }

    /* TARJETAS DE GRUPOS */
    .groups-grid {
        display: grid;
        grid-template-columns: repeat(6, minmax(0, 1fr));
        gap: 1.1rem;
        margin-top: 1.3rem;
    }

    .team-card {
        grid-column: span 2;
        min-height: 340px;
        padding: 1.2rem;
        border-radius: 20px;
        border: 1px solid var(--line);
        background: rgba(255,255,255,.94);
        box-shadow: 0 14px 42px rgba(73,42,91,.07);
        transition: transform .22s ease, box-shadow .22s ease, border-color .22s ease;
        animation: fadeUp .58s ease both;
    }

    .team-card:nth-child(4) {
        grid-column: 2 / span 2;
    }

    .team-card:nth-child(5) {
        grid-column: 4 / span 2;
    }

    .team-card:hover {
        transform: translateY(-6px);
        border-color: #D9C7E4;
        box-shadow: 0 23px 58px rgba(73,42,91,.12);
    }

    .team-head {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: .8rem;
        margin-bottom: 1rem;
    }

    .team-title {
        font-family: Georgia, "Times New Roman", serif;
        font-size: 1.65rem;
        font-weight: 500;
        letter-spacing: -.025em;
    }

    .team-count {
        padding: .35rem .58rem;
        border-radius: 999px;
        color: var(--purple-dark);
        background: var(--purple-soft);
        font-size: .82rem;
        font-weight: 800;
    }

    .person {
        display: flex;
        align-items: center;
        gap: .75rem;
        margin: .58rem 0;
        padding: .72rem .78rem;
        border-radius: 14px;
        border: 1px solid #EEE5F2;
        background: #FCF9FD;
        transition: transform .18s ease, background .18s ease, border-color .18s ease;
    }

    .person:hover {
        transform: translateX(5px);
        border-color: #DAC7E4;
        background: #F8F1FC;
    }

    .person-icon {
        width: 38px;
        height: 38px;
        flex: 0 0 38px;
        display: grid;
        place-items: center;
        border-radius: 11px;
        background: white;
        color: var(--purple-dark);
        font-size: 1rem;
        box-shadow: 0 7px 18px rgba(73,42,91,.08);
    }

    .person-name {
        margin-bottom: .12rem;
        color: var(--ink);
        font-size: 1.04rem;
        font-weight: 800;
        line-height: 1.25;
    }

    .person-type {
        color: var(--muted);
        font-size: .91rem;
        line-height: 1.3;
    }

    /* PESTAÑAS Y TABLAS */
    .stTabs [data-baseweb="tab-list"] {
        gap: .45rem;
    }

    .stTabs [data-baseweb="tab"] {
        padding: .65rem .9rem;
        border-radius: 10px 10px 0 0;
        font-size: 1rem;
        font-weight: 750;
    }

    [data-testid="stDataFrame"] {
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid var(--line);
        font-size: 1rem;
    }

    /* PIE */
    .footer-note {
        margin-top: 3.5rem;
        padding-top: 1.3rem;
        display: flex;
        justify-content: space-between;
        gap: 1rem;
        border-top: 1px solid var(--line);
        color: var(--muted);
        font-size: .9rem;
    }

    /* ANIMACIONES */
    @keyframes fadeUp {
        from {
            opacity: 0;
            transform: translateY(18px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes fadeDown {
        from {
            opacity: 0;
            transform: translateY(-12px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes popIn {
        0% {
            opacity: 0;
            transform: scale(.96) translateY(8px);
        }
        100% {
            opacity: 1;
            transform: scale(1) translateY(0);
        }
    }

    @media (max-width: 900px) {
        .groups-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr));
        }

        .team-card,
        .team-card:nth-child(4),
        .team-card:nth-child(5) {
            grid-column: auto;
        }
    }

    @media (max-width: 680px) {
        html, body, [class*="css"] {
            font-size: 17px;
        }

        .block-container {
            padding-top: 1.2rem;
        }

        .topbar {
            margin-bottom: 2rem;
        }

        .top-badge {
            display: none;
        }

        .hero h1 {
            font-size: 3.1rem;
        }

        .hero p {
            font-size: 1.08rem;
        }

        .groups-grid {
            grid-template-columns: 1fr;
        }

        .footer-note {
            flex-direction: column;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


NUM_GROUPS = 5
GROUP_SIZE = 4

TYPE_NAMES = {
    "A": "Clarificador",
    "B": "Ideador",
    "C": "Desarrollador",
    "D": "Implementador",
}
TYPE_EMOJIS = {"A": "🔎", "B": "💡", "C": "🧩", "D": "🚀"}


def normalize_text(value):
    text = "" if pd.isna(value) else str(value)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return " ".join(text.lower().strip().split())


def yes_value(value):
    return normalize_text(value) in {"si", "sí", "yes", "1", "true", "verdadero", "x"}


def detect_header_row(raw_df):
    for idx in range(min(12, len(raw_df))):
        row = [normalize_text(v) for v in raw_df.iloc[idx].tolist()]
        if "nombre" in row and any("correo" in x for x in row):
            return idx
    raise ValueError(
        "No encontré una fila de encabezados con las columnas 'Nombre' y 'Correo electrónico'."
    )


def load_and_classify(uploaded_file):
    raw = pd.read_excel(uploaded_file, header=None)
    header_row = detect_header_row(raw)

    data = pd.read_excel(uploaded_file, header=header_row)
    data = data.dropna(how="all")
    data.columns = [str(c).strip() for c in data.columns]

    normalized_cols = {normalize_text(c): c for c in data.columns}
    name_col = next((original for norm, original in normalized_cols.items() if norm == "nombre"), None)
    email_col = next(
        (original for norm, original in normalized_cols.items() if "correo electronico" in norm),
        None,
    )

    if not name_col:
        raise ValueError("No encontré la columna Nombre.")

    # Leer tabla pregunta-tipo directamente desde AN y AO (índices 39 y 40).
    mapping_raw = pd.read_excel(uploaded_file, header=None, usecols="AN:AO")
    mapping_raw = mapping_raw.dropna(how="all")
    mapping = {}
    for _, row in mapping_raw.iterrows():
        question = normalize_text(row.iloc[0])
        creative_type = str(row.iloc[1]).strip().upper() if not pd.isna(row.iloc[1]) else ""
        if creative_type in TYPE_NAMES and question not in {"", "pregunta"}:
            mapping[question] = creative_type

    if not mapping:
        raise ValueError("No pude leer la tabla de clasificación ubicada en AN y AO.")

    question_columns = {}
    for col in data.columns:
        norm_col = normalize_text(col)
        if norm_col in mapping:
            question_columns[col] = mapping[norm_col]

    if len(question_columns) < 4:
        raise ValueError(
            "Las preguntas del cuestionario no coinciden con la tabla de clasificación AN–AO."
        )

    people = []
    for _, row in data.iterrows():
        name = str(row.get(name_col, "")).strip()
        if not name or name.lower() == "nan":
            continue

        scores = {t: 0 for t in TYPE_NAMES}
        totals = {t: 0 for t in TYPE_NAMES}
        for col, creative_type in question_columns.items():
            totals[creative_type] += 1
            if yes_value(row.get(col)):
                scores[creative_type] += 1

        # Porcentaje evita sesgos si en otro archivo un tipo tiene más preguntas.
        percentages = {
            t: (scores[t] / totals[t] if totals[t] else 0.0)
            for t in TYPE_NAMES
        }
        max_score = max(percentages.values())
        dominant = [t for t, value in percentages.items() if abs(value - max_score) < 1e-12]
        dominant_label = "/".join(dominant)

        people.append(
            {
                "Nombre": name,
                "Correo": str(row.get(email_col, "")).strip() if email_col else "",
                "Tipo": dominant_label,
                "Tipos_dominantes": dominant,
                **{f"Puntaje_{t}": scores[t] for t in TYPE_NAMES},
                **{f"Porcentaje_{t}": percentages[t] for t in TYPE_NAMES},
            }
        )

    if not people:
        raise ValueError("El archivo no contiene participantes válidos.")

    return pd.DataFrame(people), len(question_columns)


def build_numeric_profiles(people):
    dominant_mask = np.zeros((len(people), 4), dtype=np.int8)
    for i, types in enumerate(people["Tipos_dominantes"]):
        for creative_type in types:
            dominant_mask[i, ord(creative_type) - ord("A")] = 1

    profiles = people[
        [f"Porcentaje_{t}" for t in TYPE_NAMES]
    ].to_numpy(dtype=np.float32)
    return dominant_mask, profiles


def score_group(indexes, dominant_mask, profiles):
    indexes = np.asarray(indexes, dtype=int)

    counts = dominant_mask[indexes].sum(axis=0)
    repeated = int(np.square(np.maximum(counts - 1, 0)).sum())

    vectors = profiles[indexes]
    similarity = 0.0
    for i in range(len(vectors)):
        for j in range(i + 1, len(vectors)):
            distance = float(np.linalg.norm(vectors[i] - vectors[j]))
            similarity += max(0.0, 1.0 - distance)

    return repeated * 1000.0 + similarity, repeated, similarity


def score_assignment(groups, dominant_mask, profiles):
    total = 0.0
    repeated = 0
    similarity = 0.0
    for indexes in groups:
        group_score, group_repeated, group_similarity = score_group(
            indexes, dominant_mask, profiles
        )
        total += group_score
        repeated += group_repeated
        similarity += group_similarity
    return total, repeated, similarity


def initial_assignment(n, num_groups, seed):
    rng = random.Random(seed)
    indexes = list(range(n))
    rng.shuffle(indexes)
    return [indexes[i::num_groups] for i in range(num_groups)]


def optimize_groups(people, num_groups, group_size, seed=42, restarts=80):
    n = len(people)
    if n != num_groups * group_size:
        raise ValueError(
            f"Se necesitan exactamente {num_groups * group_size} personas para "
            f"{num_groups} grupos de {group_size}. El archivo tiene {n}."
        )

    start = time.perf_counter()
    dominant_mask, profiles = build_numeric_profiles(people)
    global_best = None
    global_score = float("inf")
    global_parts = None
    rng = random.Random(seed)

    for restart in range(restarts):
        groups = initial_assignment(n, num_groups, seed + restart * 997)
        group_scores = [
            score_group(group, dominant_mask, profiles) for group in groups
        ]
        current_score = sum(item[0] for item in group_scores)

        temperature = 5.0
        no_improvement = 0

        for _ in range(650):
            g1, g2 = rng.sample(range(num_groups), 2)
            p1 = rng.randrange(group_size)
            p2 = rng.randrange(group_size)

            old_pair_score = group_scores[g1][0] + group_scores[g2][0]
            groups[g1][p1], groups[g2][p2] = groups[g2][p2], groups[g1][p1]

            new_g1 = score_group(groups[g1], dominant_mask, profiles)
            new_g2 = score_group(groups[g2], dominant_mask, profiles)
            new_score = current_score - old_pair_score + new_g1[0] + new_g2[0]

            accept = new_score < current_score
            if not accept and temperature > 0.001:
                probability = np.exp(-(new_score - current_score) / temperature)
                accept = rng.random() < probability

            if accept:
                current_score = new_score
                group_scores[g1] = new_g1
                group_scores[g2] = new_g2
            else:
                groups[g1][p1], groups[g2][p2] = groups[g2][p2], groups[g1][p1]

            if current_score < global_score:
                global_score = current_score
                global_best = [g.copy() for g in groups]
                global_parts = score_assignment(
                    global_best, dominant_mask, profiles
                )
                no_improvement = 0
            else:
                no_improvement += 1

            temperature *= 0.991
            if no_improvement > 180:
                break

        # Cero es el mínimo absoluto para las repeticiones.
        if global_parts and global_parts[1] == 0:
            break

    elapsed = time.perf_counter() - start
    return global_best, global_parts, elapsed


def solution_signature(groups):
    """
    Creates a canonical signature of the composition.
    Group order and member order do not affect the signature.
    """
    normalized_groups = [
        tuple(sorted(int(index) for index in group))
        for group in groups
    ]
    return tuple(sorted(normalized_groups))


def generate_distinct_solution(people, previous_signature=None, max_attempts=10):
    """
    Generates an optimized solution and tries not to repeat the previous
    composition. A secure random seed is used on every attempt.
    """
    selected = None

    for _ in range(max_attempts):
        seed = secrets.randbelow(1_000_000_000)
        groups, score_parts, elapsed = optimize_groups(
            people,
            NUM_GROUPS,
            GROUP_SIZE,
            seed=seed,
        )

        signature = solution_signature(groups)
        selected = (groups, score_parts, elapsed, seed, signature)

        if previous_signature is None or signature != previous_signature:
            return selected

    return selected

def results_dataframe(groups, people):
    rows = []
    for group_number, indexes in enumerate(groups, start=1):
        for position, idx in enumerate(indexes, start=1):
            person = people.iloc[idx]
            rows.append(
                {
                    "Grupo": f"Grupo {group_number}",
                    "Integrante": position,
                    "Nombre": person["Nombre"],
                    "Correo": person["Correo"],
                    "Tipo creativo": person["Tipo"],
                    "A - Clarificador": person["Puntaje_A"],
                    "B - Ideador": person["Puntaje_B"],
                    "C - Desarrollador": person["Puntaje_C"],
                    "D - Implementador": person["Puntaje_D"],
                }
            )
    return pd.DataFrame(rows)


def export_excel(result_df, summary):
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        result_df.to_excel(writer, sheet_name="Grupos", index=False)
        summary.to_excel(writer, sheet_name="Resumen", index=False)

        wb = writer.book
        for ws in wb.worksheets:
            ws.freeze_panes = "A2"
            ws.auto_filter.ref = ws.dimensions
            for cell in ws[1]:
                cell.font = cell.font.copy(bold=True, color="FFFFFF")
                cell.fill = cell.fill.copy(fill_type="solid", fgColor="76538F")
            for column in ws.columns:
                max_len = max(len(str(cell.value or "")) for cell in column)
                ws.column_dimensions[column[0].column_letter].width = min(max_len + 3, 36)
    output.seek(0)
    return output


st.markdown(
    """
    <div class="topbar">
      <div class="brand">
        <div class="brand-mark">5×4</div>
        <span>Organizador de equipos creativos</span>
      </div>
      <div class="top-badge">Distribución automática</div>
    </div>

    <section class="hero">
      <div class="eyebrow">✦ Formación de equipos</div>
      <h1>Forma equipos equilibrados.</h1>
      <p>
        Carga las respuestas del cuestionario y genera cinco equipos de cuatro
        personas procurando reunir perfiles creativos diversos.
      </p>

      <div class="hero-meta">
        <span class="meta-pill">20 participantes</span>
        <span class="meta-pill">5 equipos</span>
        <span class="meta-pill">4 personas por grupo</span>
      </div>
    </section>

    <div class="upload-wrap">
    """,
    unsafe_allow_html=True,
)

uploaded = st.file_uploader(
    "Archivo Excel",
    type=["xlsx", "xls"],
    label_visibility="collapsed",
)

st.markdown("</div>", unsafe_allow_html=True)

if "result_data" not in st.session_state:
    st.session_state.result_data = None

if "show_success" not in st.session_state:
    st.session_state.show_success = False

if not uploaded:
    st.session_state.result_data = None
    st.session_state.show_success = False

    st.markdown(
        """
        <div class="file-note">
          El archivo debe contener exactamente 20 participantes y conservar la
          clasificación de preguntas en las columnas AN y AO.
        </div>
        """,
        unsafe_allow_html=True,
    )

else:
    st.markdown('<div class="action-row">', unsafe_allow_html=True)
    left, center, right = st.columns([1.2, 1, 1.2])

    with center:
        generate = st.button(
            "Generar equipos",
            use_container_width=True,
            type="primary",
        )

    st.markdown("</div>", unsafe_allow_html=True)

    if generate:
        progress = st.progress(0, text="Preparando el archivo...")

        try:
            progress.progress(15, text="Leyendo nombres y respuestas...")
            time.sleep(0.16)

            people, matched_questions = load_and_classify(uploaded)

            progress.progress(38, text="Calculando los perfiles creativos...")
            time.sleep(0.18)

            if len(people) != NUM_GROUPS * GROUP_SIZE:
                raise ValueError(
                    f"El archivo debe contener exactamente "
                    f"{NUM_GROUPS * GROUP_SIZE} participantes. "
                    f"Se encontraron {len(people)}."
                )

            progress.progress(67, text="Comparando distintas combinaciones...")
            previous_signature = None
            if st.session_state.result_data:
                previous_signature = st.session_state.result_data.get("signature")

            groups, score_parts, elapsed, seed, signature = generate_distinct_solution(
                people,
                previous_signature=previous_signature,
            )

            progress.progress(90, text="Organizando la presentación de los equipos...")
            time.sleep(0.14)

            result_df = results_dataframe(groups, people)

            summary = pd.DataFrame(
                [
                    {"Indicador": "Participantes", "Valor": len(people)},
                    {"Indicador": "Grupos", "Valor": NUM_GROUPS},
                    {"Indicador": "Personas por grupo", "Valor": GROUP_SIZE},
                    {"Indicador": "Preguntas reconocidas", "Valor": matched_questions},
                    {"Indicador": "Tiempo de respuesta (s)", "Valor": round(elapsed, 4)},
                ]
            )

            excel_file = export_excel(result_df, summary)

            st.session_state.result_data = {
                "people": people,
                "groups": groups,
                "result_df": result_df,
                "excel_file": excel_file.getvalue(),
                "elapsed": elapsed,
                "matched_questions": matched_questions,
                "signature": signature,
                "seed": seed,
            }
            st.session_state.show_success = True

            progress.progress(100, text="Equipos listos")
            time.sleep(0.28)
            progress.empty()

        except Exception as error:
            progress.empty()
            st.error(f"No fue posible generar los equipos: {error}")
            with st.expander("Ver detalle técnico"):
                st.exception(error)

    if st.session_state.result_data:
        data = st.session_state.result_data
        people = data["people"]
        groups = data["groups"]
        result_df = data["result_df"]

        if st.session_state.show_success:
            st.markdown(
                f"""
                <div class="success-card">
                  <div class="success-icon">✓</div>
                  <div>
                    <div class="success-title">Equipos generados correctamente</div>
                    <div class="success-copy">
                      Se analizaron {len(people)} participantes y se crearon
                      {NUM_GROUPS} equipos en {data["elapsed"]:.3f} segundos.
                    </div>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.session_state.show_success = False

        st.markdown(
            """
            <div class="section-label">Resultado</div>
            <div class="section-title">Composición de los equipos</div>
            <div class="section-copy">
              Cada grupo reúne cuatro participantes y muestra su tipo creativo dominante.
            </div>
            """,
            unsafe_allow_html=True,
        )

        metric_1, metric_2, metric_3 = st.columns(3)
        metric_1.metric("Participantes", len(people))
        metric_2.metric("Equipos creados", NUM_GROUPS)
        metric_3.metric("Tiempo de cálculo", f'{data["elapsed"]:.3f} s')

        cards_html = '<div class="groups-grid">'

        for group_number, indexes in enumerate(groups, start=1):
            group = people.iloc[indexes]
            members_html = ""

            for _, person in group.iterrows():
                dominant_types = person["Tipos_dominantes"]
                type_names = " / ".join(TYPE_NAMES[t] for t in dominant_types)
                icon = TYPE_EMOJIS.get(dominant_types[0], "✦")

                members_html += (
                    f'<div class="person">'
                    f'<div class="person-icon">{icon}</div>'
                    f'<div>'
                    f'<div class="person-name">{person["Nombre"]}</div>'
                    f'<div class="person-type">{person["Tipo"]} · {type_names}</div>'
                    f'</div>'
                    f'</div>'
                )

            cards_html += (
                f'<div class="team-card">'
                f'<div class="team-head">'
                f'<div class="team-title">Grupo {group_number}</div>'
                f'<div class="team-count">4 integrantes</div>'
                f'</div>'
                f'{members_html}'
                f'</div>'
            )

        cards_html += "</div>"
        st.markdown(cards_html, unsafe_allow_html=True)

        st.markdown(
            """
            <div class="section-label">Detalle</div>
            <div class="section-title">Participantes y perfiles</div>
            <div class="section-copy">
              Consulta el listado completo y la distribución general de los perfiles.
            </div>
            """,
            unsafe_allow_html=True,
        )

        tab_groups, tab_profiles = st.tabs(
            ["Listado completo", "Distribución de perfiles"]
        )

        with tab_groups:
            st.dataframe(
                result_df,
                use_container_width=True,
                hide_index=True,
            )

        with tab_profiles:
            dominant_counts = Counter()

            for types in people["Tipos_dominantes"]:
                for creative_type in types:
                    dominant_counts[creative_type] += 1

            chart_data = pd.DataFrame(
                {
                    "Tipo": [
                        f"{creative_type} — {TYPE_NAMES[creative_type]}"
                        for creative_type in TYPE_NAMES
                    ],
                    "Personas": [
                        dominant_counts[creative_type]
                        for creative_type in TYPE_NAMES
                    ],
                }
            ).set_index("Tipo")

            st.bar_chart(chart_data)

            profile_columns = [
                "Nombre",
                "Tipo",
                "Puntaje_A",
                "Puntaje_B",
                "Puntaje_C",
                "Puntaje_D",
            ]

            st.dataframe(
                people[profile_columns],
                use_container_width=True,
                hide_index=True,
            )

        st.markdown(
            """
            <div class="section-label">Exportar</div>
            <div class="section-title">Descarga los resultados</div>
            <div class="section-copy">
              Guarda la distribución actual en Excel o CSV, o genera una nueva combinación.
            </div>
            """,
            unsafe_allow_html=True,
        )

        download_excel, download_csv, regenerate = st.columns(3)

        with download_excel:
            st.download_button(
                "📄 Descargar Excel",
                data=data["excel_file"],
                file_name="grupos_creativos.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True,
            )

        with download_csv:
            st.download_button(
                "📑 Descargar CSV",
                data=result_df.to_csv(index=False).encode("utf-8-sig"),
                file_name="grupos_creativos.csv",
                mime="text/csv",
                use_container_width=True,
            )

        with regenerate:
            regenerate_clicked = st.button(
                "↻ Nueva combinación",
                use_container_width=True,
            )

        if regenerate_clicked:
            progress = st.progress(0, text="Preparando una nueva combinación...")

            try:
                progress.progress(28, text="Reorganizando los participantes...")
                time.sleep(0.14)

                groups, score_parts, elapsed, seed, signature = generate_distinct_solution(
                    people,
                    previous_signature=data["signature"],
                )

                progress.progress(74, text="Actualizando los grupos...")
                result_df = results_dataframe(groups, people)

                summary = pd.DataFrame(
                    [
                        {"Indicador": "Participantes", "Valor": len(people)},
                        {"Indicador": "Grupos", "Valor": NUM_GROUPS},
                        {"Indicador": "Personas por grupo", "Valor": GROUP_SIZE},
                        {
                            "Indicador": "Preguntas reconocidas",
                            "Valor": data["matched_questions"],
                        },
                        {
                            "Indicador": "Tiempo de respuesta (s)",
                            "Valor": round(elapsed, 4),
                        },
                    ]
                )

                excel_file = export_excel(result_df, summary)

                st.session_state.result_data = {
                    **data,
                    "groups": groups,
                    "result_df": result_df,
                    "excel_file": excel_file.getvalue(),
                    "elapsed": elapsed,
                    "signature": signature,
                    "seed": seed,
                }
                st.session_state.show_success = True

                progress.progress(100, text="Nueva combinación lista")
                time.sleep(0.22)
                progress.empty()
                st.rerun()

            except Exception as error:
                progress.empty()
                st.error(f"No fue posible crear otra combinación: {error}")

st.markdown(
    """
    <div class="footer-note">
      <span>Organizador de equipos creativos</span>
      <span>Versión 2.0</span>
    </div>
    """,
    unsafe_allow_html=True,
)
