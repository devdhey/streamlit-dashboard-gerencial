import streamlit as st

def apply_theme():
    """
    Applies custom CSS to make the dashboard look premium, with good contrasts
    and aligned elements. Designed for a public organ executive dashboard.
    """
    custom_css = """
    <style>
        /* Base styles and fonts */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        /* Adjust top padding */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        /* Metric cards styling */
        div[data-testid="stMetric"] {
            background-color: var(--secondary-background-color);
            border-radius: 10px;
            padding: 15px 20px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
            border: 1px solid #e2e8f0;
            transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
        }
        
        div[data-testid="stMetric"]:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
            border-color: #cbd5e1;
        }

        /* Chart container styling for perfect alignment and dynamic hover */
        [data-testid="stPlotlyChart"] {
            background-color: var(--secondary-background-color);
            border-radius: 10px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
            border: 1px solid #e2e8f0;
            padding: 10px;
            box-sizing: border-box;
            overflow: hidden;
            transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1), box-shadow 0.3s ease, border-color 0.3s ease;
        }
        
        [data-testid="stPlotlyChart"]:hover {
            transform: translateY(-4px);
            box-shadow: 0 15px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
            border-color: #cbd5e1;
            z-index: 10;
        }
        /* Headers and Typography */
        h1, h2, h3 {
            font-weight: 600 !important;
            letter-spacing: -0.025em;
        }
        
        h1 {
            color: var(--text-color);
            padding-bottom: 1rem;
            border-bottom: 2px solid var(--secondary-background-color);
            margin-bottom: 2rem !important;
        }
        
        /* Customize sidebar border */
        [data-testid="stSidebar"] {
            border-right: 1px solid #e2e8f0;
        }

        /* Plotly Hover Tooltips - Sombra suave e refinada */
        .hoverlayer {
            filter: drop-shadow(0px 8px 16px rgba(0, 0, 0, 0.12));
        }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)
