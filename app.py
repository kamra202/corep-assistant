import streamlit as st
from llm_logic import mock_llm_response
from validator import validate
from utils import build_corep_table, generate_audit_log

st.title("LLM-assisted COREP Reporting Assistant (Prototype)")

user_question = st.text_input("Enter your reporting question")
scenario = st.text_area("Describe the reporting scenario")

if st.button("Generate COREP Output"):

    # STEP 1: LLM output
    data = mock_llm_response()

    # STEP 2: Show JSON
    st.subheader("Structured Output")
    st.json(data)

    # STEP 3: COREP Table
    st.subheader("COREP Template Extract")
    st.table(build_corep_table(data))

    # STEP 4: Validation
    st.subheader("Validation Results")
    errors = validate(data)
    if errors:
        for e in errors:
            st.error(e)
    else:
        st.success("All validation checks passed")

    # STEP 5: Audit Log
    st.subheader("Audit Log")
    for log in generate_audit_log():
        st.write("•", log)
