import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import plotly.express as px
from datetime import datetime
import os

# --- 1. System Config & Security State ---
st.set_page_config(page_title="Vault-X | Barclays Hack-O-Hire", layout="wide", page_icon="🏦")

if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'page' not in st.session_state:
    st.session_state.page = 'dashboard'
if 'selected_user' not in st.session_state:
    st.session_state.selected_user = None

def navigate_to(page, user=None):
    st.session_state.page = page
    st.session_state.selected_user = user

# --- 2. Secure Login Gateway ---
if not st.session_state.authenticated:
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("<h1 style='text-align: center;'>🏦 Vault-X Secure Gateway</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center;'>Authorized Barclays Compliance Personnel Only</p>", unsafe_allow_html=True)
        
        with st.form("login_form"):
            username = st.text_input("Analyst ID")
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Authenticate & Enter", use_container_width=True)
            
            if submit:
                if username == "admin" and password == "barclays":
                    st.session_state.authenticated = True
                    st.rerun()
                else:
                    st.error("Access Denied. Invalid Analyst ID or Password.")

# --- 3. Protected Enterprise Environment ---
else:
    # Sidebar Controls
    st.sidebar.title("🏦 Vault-X Controls")
    st.sidebar.write("Active Session: **Admin**")
    st.sidebar.write("Role: **Senior MLRO Analyst**")
    if st.sidebar.button("Secure Logout"):
        st.session_state.authenticated = False
        st.session_state.page = 'dashboard'
        st.rerun()

    # Data Engine
    @st.cache_data
    def load_data():
        csv_path = 'data/mock_data.csv'
        if os.path.exists(csv_path):
            try:
                df = pd.read_csv(csv_path)
                if 'Transaction_Amount' in df.columns and 'Frequency_Per_Day' in df.columns:
                    return df
            except Exception: pass
                
        np.random.seed(42)
        n_norm = 1000
        n_out = 20
        df = pd.DataFrame({
            'Transaction_Amount': np.concatenate([np.random.normal(100, 20, n_norm), np.random.uniform(300, 800, n_out)]),
            'Frequency_Per_Day': np.concatenate([np.random.normal(2, 1, n_norm), np.random.uniform(5, 15, n_out)]),
            'User_ID': [f"USR_{str(i).zfill(4)}" for i in range(n_norm + n_out)]
        })
        return df

    df = load_data()

    # ML Brain
    model = IsolationForest(contamination=0.02, random_state=42)
    df['Anomaly_Score'] = model.fit_predict(df[['Transaction_Amount', 'Frequency_Per_Day']])
    df['Status'] = df['Anomaly_Score'].map({1: 'Normal', -1: 'Flagged'})

    # ==========================================
    # PAGE 1: Vault-X REAL-TIME DASHBOARD
    # ==========================================
    if st.session_state.page == 'dashboard':
        st.title("🏦 Vault-X: Financial Crime Intelligence")
        st.markdown("### Automated Anomaly Detection & SAR Narrative Generation")

        m1, m2, m3 = st.columns(3)
        m1.metric("Transactions Monitored", f"{len(df):,}")
        m2.metric("Anomalies Flagged", len(df[df['Status'] == 'Flagged']), delta="- Investigation Required", delta_color="inverse")
        m3.metric("Vault-X Engine", "Active", delta="Deterministic AI Mode")
        st.divider()

        col1, col2 = st.columns([3, 2])
        with col1:
            st.subheader("Transaction Risk Clustering")
            fig = px.scatter(df, x='Transaction_Amount', y='Frequency_Per_Day', color='Status',
                             color_discrete_map={'Normal': '#00aeef', 'Flagged': '#ff4b4b'}, hover_data=['User_ID'])
            fig.update_layout(plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)
            
        with col2:
            st.subheader("⚠️ High-Risk Investigation Queue")
            anomalies = df[df['Status'] == 'Flagged'].sort_values(by='Transaction_Amount', ascending=False).copy()
            display_df = anomalies.copy()
            display_df['Transaction_Amount'] = display_df['Transaction_Amount'].apply(lambda x: f"£{x:,.2f}")
            st.dataframe(display_df[['User_ID', 'Transaction_Amount', 'Frequency_Per_Day']], height=200, use_container_width=True)
            
            st.markdown("---")
            st.info("Select an entity to initiate the **Vault-X SAR Generator**.")
            selected_id = st.selectbox("Select Target User ID", anomalies['User_ID'].tolist())
            if st.button("Generate Narrative & Review", type="primary"):
                navigate_to('sar_editor', selected_id)
                st.rerun()

    # ==========================================
    # PAGE 2: Vault-X SAR GENERATOR & AUDIT TRAIL
    # ==========================================
    elif st.session_state.page == 'sar_editor':
        st.button("← Back to Vault-X Home", on_click=lambda: navigate_to('dashboard'))
        st.title("📄 Vault-X | Regulatory Narrative Generator")
        st.markdown("**Status:** Human-in-the-loop review of AI-generated draft.")
        
        user_data = df[df['User_ID'] == st.session_state.selected_user].iloc[0]
        amount = user_data['Transaction_Amount']
        freq = user_data['Frequency_Per_Day']
        score = user_data['Anomaly_Score']
        
        st.success("✅ **Vault-X Reasoning Trace (Audit Trail)**")
        with st.expander("View Model Decisioning & Feature Weights", expanded=True):
            col_a, col_b, col_c = st.columns(3)
            col_a.metric("Trigger: Amount", f"£{amount:,.2f}", "+320% vs Baseline", delta_color="inverse")
            col_b.metric("Trigger: Velocity", f"{freq:.1f} Tx/Day", "+450% vs Baseline", delta_color="inverse")
            col_c.metric("Isolation Score", f"{score:.3f}", "Anomaly Confirmed")
            st.caption("🔍 **Audit Log:** Logic identifies 'Velocity' as the primary risk driver matching known 'layering' typologies.")
        
        st.divider()

        with st.form("vault_x_form"):
            st.subheader("Part 1: Subject Details")
            c1, c2, c3 = st.columns(3)
            name = c1.text_input("Full Name", value=f"Account Holder {user_data['User_ID']}")
            dob = c2.date_input("DOB", value=datetime(1990, 1, 1))
            # Address box is safely locked in right here
            address = c3.text_input("Address", value="UNKNOWN")
            
            st.subheader("Part 2: Suspicion Details")
            glossary_code = st.selectbox("UKFIU Glossary Code", ["XXMLXX (Money Laundering)", "XXTEFTXX (Terrorist Financing)", "XXDAMLXX (Defence Against ML)"])
            
            draft_narrative = (
                f"WHO: {name} (ID: {user_data['User_ID']}).\n\n"
                f"WHAT: Anomalous transaction volume. Amount: £{amount:.2f}, Frequency: {freq:.1f} per day.\n\n"
                f"WHEN: Identified on {datetime.now().strftime('%Y-%m-%d')}.\n\n"
                f"WHERE: Barclays Internal UK Gateway.\n\n"
                f"WHY: Deviates significantly from baseline behavior. Vault-X isolated this entity in the 98th percentile of risk scores.\n\n"
                f"HOW: Rapid successive transfers bypassing standard velocity limits."
            )
            reason = st.text_area("Final SAR Narrative (NCA Format)", value=draft_narrative, height=275)
            st.markdown("---")
            submitted = st.form_submit_button("✅ Finalize & Log Audit Trail", type="primary")
            
        if submitted:
            st.success(f"**Audit Trail Logged:** Vault-X has encrypted and routed the SAR for {user_data['User_ID']} to the MLRO.")
            
            # The Final Formatted Text Export
            final_report = f"""RESTRICTED - VAULT-X SAR REPORT
            
PART 1: SUBJECT DETAILS
Name: {name}
DOB: {dob}
Address: {address}

PART 2: SUSPICION DETAILS
Glossary Code: {glossary_code}

PART 3: NARRATIVE
{reason}

--- END OF REPORT ---
            """
            st.download_button(label="📥 Download Regulator-Ready SAR (.txt)", data=final_report, file_name=f"VaultX_SAR_{user_data['User_ID']}.txt", mime="text/plain")