import streamlit as st

st.set_page_config(page_title="Drug Interaction Alert System")

INTERACTIONS = {
    frozenset(["warfarin", "aspirin"]): ("High", "Increased bleeding risk."),
    frozenset(["warfarin", "ibuprofen"]): ("High", "Increased bleeding risk."),
    frozenset(["metformin", "alcohol"]): ("Moderate", "May increase risk of lactic acidosis."),
    frozenset(["lisinopril", "spironolactone"]): ("Moderate", "May increase potassium levels."),
    frozenset(["atorvastatin", "clarithromycin"]): ("High", "May increase statin toxicity."),
}

st.title("Clinical Drug Interaction Alert System (Prototype)")

drug1 = st.text_input("Drug 1")
drug2 = st.text_input("Drug 2")

if st.button("Check Interaction"):
    pair = frozenset([drug1.strip().lower(), drug2.strip().lower()])

    if pair in INTERACTIONS:
        severity, message = INTERACTIONS[pair]
        st.error(f"Severity: {severity}")
        st.write(message)
    else:
        st.success("No interaction found in prototype database.")
        st.write("Note: This is an educational portfolio project and not for clinical use.")
