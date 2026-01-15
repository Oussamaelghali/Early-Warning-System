from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


DATA_PATH = Path("dataset") / "exercice_data.csv"


def load_raw_data():
    return pd.read_csv(DATA_PATH, sep=";")


def compute_support_need_score(raw):
    w = {
        "sex": 1,
        "age": 3,
        "address": 1,
        "famsize": 1,
        "Pstatus": 1.5,
        "Medu": 4,
        "Fedu": 4,
        "Mjob": 3.5,
        "Fjob": 3.5,
        "reason": 2,
        "guardian": 2.5,
        "traveltime": 3,
        "studytime": 3,
        "failures": 4,
        "schoolsup": 3,
        "famsup": 2,
        "paid": 2,
        "activities": 1.5,
        "nursery": 2.5,
        "higher": 4,
        "internet": 3.5,
        "romantic": 2.5,
        "famrel": 3,
        "freetime": 2,
        "goout": 3,
        "Dalc": 3,
        "Walc": 2,
        "health": 2,
        "absences": 5,
    }
    den = sum(w.values())

    bin_yesno = {"no": 0, "yes": 1}

    raw_sex = raw["sex"].map({"F": 0, "M": 1})
    raw_addr = raw["address"].map({"U": 1, "R": 0})
    raw_famsize = raw["famsize"].map({"LE3": 0, "GT3": 1})
    raw_pstatus = raw["Pstatus"].map({"A": 0, "T": 1})

    r = {}
    r["sex"] = 1 - raw_sex
    r["address"] = 1 - raw_addr
    r["famsize"] = raw_famsize
    r["Pstatus"] = raw_pstatus

    for c in ["schoolsup", "famsup", "paid", "romantic"]:
        r[c] = raw[c].map(bin_yesno)

    for c in ["activities", "nursery", "higher", "internet"]:
        r[c] = 1 - raw[c].map(bin_yesno)

    r["age"] = (raw["age"] - 15) / (22 - 15)
    r["traveltime"] = (raw["traveltime"] - 1) / 3
    r["studytime"] = 1 - (raw["studytime"] - 1) / 3
    r["failures"] = raw["failures"] / 4

    r["famrel"] = 1 - (raw["famrel"] - 1) / 4
    r["freetime"] = (raw["freetime"] - 1) / 4
    r["goout"] = (raw["goout"] - 1) / 4
    r["Dalc"] = (raw["Dalc"] - 1) / 4
    r["Walc"] = (raw["Walc"] - 1) / 4
    r["health"] = 1 - (raw["health"] - 1) / 4

    r["Medu"] = 1 - raw["Medu"] / 4
    r["Fedu"] = 1 - raw["Fedu"] / 4
    r["absences"] = raw["absences"] / 93

    def cat_risk(df, col, target="FinalGrade"):
        mu = df.groupby(col)[target].mean()
        r_map = (mu.max() - mu) / (mu.max() - mu.min() + 1e-9)
        return df[col].map(r_map)

    for c in ["Mjob", "Fjob", "reason", "guardian"]:
        r[c] = cat_risk(raw, c)

    score = 100 * sum(w[k] * r[k] for k in w) / den
    score = score.round(2)

    df_scored = raw.copy()
    df_scored["support_need_score"] = score
    return df_scored


def render_add_form(raw):
    yes_no = ["no", "yes"]
    student_id_default = int(raw["StudentID"].max()) + 1
    guardian_options = sorted(raw["guardian"].dropna().unique())
    mjob_options = sorted(raw["Mjob"].dropna().unique())
    fjob_options = sorted(raw["Fjob"].dropna().unique())
    reason_options = sorted(raw["reason"].dropna().unique())

    with st.form("add_record"):
        st.subheader("Add record")
        col1, col2, col3 = st.columns(3)

        with col1:
            student_id = st.number_input(
                "StudentID", min_value=0, value=student_id_default, step=1
            )
            first_name = st.text_input("FirstName")
            family_name = st.text_input("FamilyName")
            sex = st.selectbox("sex", ["F", "M"])
            age = st.number_input("age", min_value=15, max_value=22, value=17, step=1)
            address = st.selectbox("address", ["R", "U"])
            famsize = st.selectbox("famsize", ["GT3", "LE3"])
            pstatus = st.selectbox("Pstatus", ["A", "T"])
            guardian = st.selectbox("guardian", guardian_options)

        with col2:
            medu = st.number_input("Medu", min_value=0, max_value=4, value=2, step=1)
            fedu = st.number_input("Fedu", min_value=0, max_value=4, value=2, step=1)
            mjob = st.selectbox("Mjob", mjob_options)
            fjob = st.selectbox("Fjob", fjob_options)
            reason = st.selectbox("reason", reason_options)
            traveltime = st.number_input(
                "traveltime", min_value=1, max_value=4, value=1, step=1
            )
            studytime = st.number_input(
                "studytime", min_value=1, max_value=4, value=2, step=1
            )
            failures = st.number_input("failures", min_value=0, max_value=4, value=0, step=1)
            schoolsup = st.selectbox("schoolsup", yes_no)
            famsup = st.selectbox("famsup", yes_no)
            paid = st.selectbox("paid", yes_no)

        with col3:
            activities = st.selectbox("activities", yes_no)
            nursery = st.selectbox("nursery", yes_no)
            higher = st.selectbox("higher", yes_no)
            internet = st.selectbox("internet", yes_no)
            romantic = st.selectbox("romantic", yes_no)
            famrel = st.number_input("famrel", min_value=1, max_value=5, value=3, step=1)
            freetime = st.number_input(
                "freetime", min_value=1, max_value=5, value=3, step=1
            )
            goout = st.number_input("goout", min_value=1, max_value=5, value=3, step=1)
            dalc = st.number_input("Dalc", min_value=1, max_value=5, value=1, step=1)
            walc = st.number_input("Walc", min_value=1, max_value=5, value=1, step=1)
            health = st.number_input("health", min_value=1, max_value=5, value=3, step=1)
            absences = st.number_input(
                "absences", min_value=0, max_value=93, value=0, step=1
            )
            final_grade = st.number_input(
                "FinalGrade", min_value=0, max_value=20, value=10, step=1
            )

        submitted = st.form_submit_button("Add record")

    if not submitted:
        return None

    if not first_name.strip() or not family_name.strip():
        st.error("FirstName and FamilyName are required.")
        return None

    return {
        "StudentID": int(student_id),
        "FirstName": first_name.strip(),
        "FamilyName": family_name.strip(),
        "sex": sex,
        "age": int(age),
        "address": address,
        "famsize": famsize,
        "Pstatus": pstatus,
        "Medu": int(medu),
        "Fedu": int(fedu),
        "Mjob": mjob,
        "Fjob": fjob,
        "reason": reason,
        "guardian": guardian,
        "traveltime": int(traveltime),
        "studytime": int(studytime),
        "failures": int(failures),
        "schoolsup": schoolsup,
        "famsup": famsup,
        "paid": paid,
        "activities": activities,
        "nursery": nursery,
        "higher": higher,
        "internet": internet,
        "romantic": romantic,
        "famrel": int(famrel),
        "freetime": int(freetime),
        "goout": int(goout),
        "Dalc": int(dalc),
        "Walc": int(walc),
        "health": int(health),
        "absences": int(absences),
        "FinalGrade": int(final_grade),
    }


def append_record(raw, new_record):
    new_row = pd.DataFrame([new_record], columns=raw.columns)
    updated = pd.concat([raw, new_row], ignore_index=True)
    updated.to_csv(DATA_PATH, sep=";", index=False)
    return updated


st.set_page_config(page_title="Support Need Score", layout="wide")
st.title("Support Need Score")

raw = load_raw_data()
new_record = render_add_form(raw)
if new_record:
    raw = append_record(raw, new_record)
    st.success("Record added.")

df_scored = compute_support_need_score(raw)
df_scored["FullName"] = df_scored["FirstName"].astype(str) + " " + df_scored[
    "FamilyName"
].astype(str)
df_scored["support_need_score_0_6"] = (df_scored["support_need_score"] / 10).round(2)

fig = px.scatter(
    df_scored,
    x="FinalGrade",
    y="support_need_score_0_6",
    hover_name="FullName",
    hover_data={"FirstName": True, "FamilyName": True, "FullName": False},
    labels={
        "FinalGrade": "FinalGrade",
        "support_need_score_0_6": "support_need_score (0-6)",
    },
    title="Support Need Score vs FinalGrade",
)
fig.update_xaxes(range=[21, 0])
fig.update_yaxes(range=[0, 6])
fig.update_layout(height=520)

left_col, center_col, right_col = st.columns([1, 2, 1])
with center_col:
    st.plotly_chart(fig, use_container_width=True)
