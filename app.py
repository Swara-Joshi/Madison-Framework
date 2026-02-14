import streamlit as st
import pandas as pd
import json
import requests
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Madison Framework - Brand Intelligence",
    page_icon="📊",
    layout="wide"
)

# n8n Webhook Configuration
N8N_WEBHOOK_URL = "http://localhost:5678/webhook-test/Madison-framework"
# For production, replace with: https://your-instance.app.n8n.cloud/webhook/Madison-framework

# Header
st.title("📊 Madison Framework")
st.subheader("Automated Competitive Brand Intelligence Pipeline")

# About section in sidebar
with st.sidebar:
    st.header("About")
    st.markdown("""
    **What it does:**  
    Analyzes competitive brand positioning, messaging, and tone across industries to identify differentiation opportunities.
    
    **Who it's for:**  
    Marketing professionals, brand strategists, and business analysts who need quick competitive intelligence.
    
    **Tech Stack:**  
    - n8n workflow automation
    - Python data processing
    - Streamlit interface
    - HuggingFace datasets
    
    **Created by:** [Your Name]  
    📧 Contact: [your.email@northeastern.edu]  
    🔗 Portfolio: [your-portfolio-link]
    
    ---
    *Assignment 5 - MSIS Program*
    """)
    
    st.header("How to Use")
    st.markdown("""
    1. Upload your competitive analysis data (CSV/JSON)
    2. Or use the sample dataset
    3. View automated insights and recommendations
    4. Export results as needed
    """)

# Main content area
tab1, tab2, tab3 = st.tabs(["📤 Upload Data", "📊 Analysis", "ℹ️ Help"])

with tab1:
    st.header("Upload Your Data")
    
    # Input options
    input_method = st.radio(
        "Choose input method:",
        ["Use Sample Dataset", "Run n8n Workflow (Live)", "Upload CSV File", "Paste JSON Data"],
        help="Select how you want to provide brand data for analysis"
    )
    
    data = None
    
    if input_method == "Run n8n Workflow (Live)":
        st.info("🔗 This will trigger your live n8n workflow to fetch and analyze brand data")
        
        col1, col2 = st.columns([3, 1])
        with col1:
            webhook_url = st.text_input(
                "n8n Webhook URL",
                value=N8N_WEBHOOK_URL,
                help="Your n8n webhook endpoint URL"
            )
        with col2:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("🚀 Run Analysis", type="primary", use_container_width=True):
                with st.spinner("⏳ Running n8n workflow... This may take 30-60 seconds"):
                    try:
                        response = requests.post(
                            webhook_url,
                            json={"trigger": "streamlit"},
                            timeout=120
                        )
                        
                        if response.status_code == 200:
                            data = response.json()
                            st.session_state['data'] = data
                            st.session_state['analysis_complete'] = True
                            st.success("✅ Analysis complete from n8n workflow!")
                            st.rerun()
                        else:
                            st.error(f"❌ Error: Status {response.status_code}")
                            st.code(response.text)
                            
                    except requests.exceptions.Timeout:
                        st.error("⏰ Request timed out. The workflow might still be running. Try using sample data or check n8n.")
                    except requests.exceptions.ConnectionError:
                        st.error("🔌 Connection error. Make sure n8n is running and the webhook URL is correct.")
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
                        st.info("💡 Tip: Use 'Sample Dataset' option if webhook is not available")
    
    elif input_method == "Use Sample Dataset":
        st.info("Using pre-loaded competitive analysis dataset (106 brands)")
        
        # Sample data based on your HTML report
        sample_data = {
            "brands_analyzed": 106,
            "success_rate": 100,
            "failed_analyses": 0,
            "tone_distribution": {
                "professional": 73,
                "casual": 18,
                "friendly": 5,
                "inspirational": 1,
                "technical": 3,
                "luxurious": 2,
                "trendy": 1,
                "informative": 2,
                "fashion-forward": 1
            },
            "recommendations": [
                {
                    "type": "Avoid Overused Messaging",
                    "detail": "\"innovative design\" used 5x - differentiate here"
                },
                {
                    "type": "Differentiation Opportunities",
                    "detail": "Unique angles: diverse marketing campaign examples, insights into industry-specific marketing strategies"
                },
                {
                    "type": "Tone Strategy",
                    "detail": "professional dominates (73 brands). Consider casual/friendly tone for differentiation."
                }
            ],
            "sample_brands": [
                {
                    "name": "HuggingFace",
                    "tone": "professional",
                    "positioning": "Providing a comprehensive marketing dataset across industries for analysis and research purposes",
                    "target_audience": "Marketing professionals, researchers, and analysts",
                    "value_props": ["Diverse marketing campaign examples", "Insights into industry-specific marketing strategies", "Data for research and analysis"]
                },
                {
                    "name": "Samsung",
                    "tone": "professional",
                    "positioning": "Positioning the Galaxy S25 Ultra and Watch Ultra as premium devices suitable for both athletes and everyday users",
                    "target_audience": "Athletes and everyday users",
                    "value_props": ["Premium features for real athletes", "Suitable for everyday users", "Proven durability and performance"]
                },
                {
                    "name": "McDonald's",
                    "tone": "friendly",
                    "positioning": "Providing nostalgic and iconic Happy Meal toys that resonate with both children and adults",
                    "target_audience": "Children and families",
                    "value_props": ["Nostalgic toys that bring joy to customers", "Iconic brand recognition", "Appealing to both children and adults"]
                }
            ]
        }
        data = sample_data
        
        if st.button("🚀 Run Analysis", type="primary"):
            st.session_state['data'] = data
            st.session_state['analysis_complete'] = True
            st.success("✅ Sample dataset loaded successfully!")
            st.rerun()
    
    elif input_method == "Upload CSV File":
        uploaded_file = st.file_uploader(
            "Upload your brand data CSV",
            type=['csv'],
            help="CSV should contain: brand_name, tone, positioning, target_audience, value_propositions"
        )
        
        if uploaded_file is not None:
            try:
                df = pd.read_csv(uploaded_file)
                st.success(f"✅ File uploaded: {uploaded_file.name}")
                st.dataframe(df.head(), use_container_width=True)
                
                if st.button("🚀 Process Data", type="primary"):
                    # Convert CSV to expected format
                    st.session_state['uploaded_df'] = df
                    st.session_state['analysis_complete'] = True
                    st.success("✅ Data processed successfully!")
                    st.rerun()
            except Exception as e:
                st.error(f"❌ Error reading file: {str(e)}")
    
    elif input_method == "Paste JSON Data":
        json_input = st.text_area(
            "Paste your JSON data here:",
            height=200,
            placeholder='{"brands": [{"name": "Brand A", "tone": "professional", ...}]}',
            help="Paste the JSON output from your n8n workflow"
        )
        
        if json_input:
            try:
                data = json.loads(json_input)
                st.success("✅ JSON validated successfully!")
                
                if st.button("🚀 Process Data", type="primary"):
                    st.session_state['data'] = data
                    st.session_state['analysis_complete'] = True
                    st.rerun()
            except json.JSONDecodeError as e:
                st.error(f"❌ Invalid JSON: {str(e)}")

with tab2:
    st.header("Competitive Intelligence Analysis")
    
    if 'analysis_complete' not in st.session_state:
        st.info("👈 Upload data in the 'Upload Data' tab to see analysis")
    else:
        data = st.session_state.get('data', {})
        
        # Handle uploaded CSV (convert to expected format)
        if 'uploaded_df' in st.session_state:
            df = st.session_state['uploaded_df']
            data = {
                "brands_analyzed": len(df),
                "success_rate": 100,
                "failed_analyses": 0,
                "tone_distribution": df['tone'].value_counts().to_dict() if 'tone' in df.columns else {},
                "recommendations": [],
                "sample_brands": [
                    {
                        "name": row.get('brand_name', row.get('name', 'Unknown')),
                        "tone": str(row.get('tone', 'N/A')),
                        "positioning": str(row.get('positioning', 'N/A')),
                        "target_audience": str(row.get('target_audience', 'N/A')),
                        "value_props": str(row.get('value_propositions', row.get('value_props', 'N/A'))).split(',') if isinstance(row.get('value_propositions', row.get('value_props')), str) else row.get('value_props', [])
                    }
                    for _, row in df.head(5).iterrows()
                ]
            }
        
        # Executive Summary
        st.subheader("📋 Executive Summary")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Brands Analyzed", data.get('brands_analyzed', 0))
        with col2:
            st.metric("Success Rate", f"{data.get('success_rate', 0)}%")
        with col3:
            st.metric("Failed Analyses", data.get('failed_analyses', 0))
        
        st.divider()
        
        # Recommendations
        st.subheader("💡 Strategic Recommendations")
        recommendations = data.get('recommendations', [])
        if recommendations:
            for rec in recommendations:
                with st.container():
                    st.markdown(f"**🎯 {rec['type']}**")
                    st.info(rec['detail'])
        else:
            st.info("No recommendations available for this dataset.")
        
        st.divider()
        
        # Tone Distribution
        st.subheader("📊 Market Tone Distribution")
        tone_data = data.get('tone_distribution', {})
        
        if tone_data:
            # Create DataFrame for visualization
            tone_df = pd.DataFrame([
                {"Tone": tone.title(), "Count": count, "Percentage": f"{round(count/sum(tone_data.values())*100)}%"}
                for tone, count in sorted(tone_data.items(), key=lambda x: x[1], reverse=True)
            ])
            
            # Display as table
            st.dataframe(tone_df, use_container_width=True, hide_index=True)
            
            # Bar chart
            st.bar_chart(tone_df.set_index('Tone')['Count'])
            
            # Insight
            dominant_tone = max(tone_data, key=tone_data.get)
            dominant_pct = round(tone_data[dominant_tone]/sum(tone_data.values())*100)
            st.success(f"**Key Insight:** '{dominant_tone.title()}' tone dominates the market at {dominant_pct}%. Consider differentiation with alternative tones.")
        else:
            st.info("No tone distribution data available.")
        
        st.divider()
        
        # Sample Brand Profiles
        st.subheader("🏢 Sample Brand Profiles")
        sample_brands = data.get('sample_brands', [])
        
        if sample_brands:
            for brand in sample_brands[:5]:
                brand_name = brand.get('name', 'Unknown')
                brand_tone = brand.get('tone', 'N/A')
                with st.expander(f"**{brand_name}** - {str(brand_tone).title()} Tone"):
                    st.markdown(f"**📍 Positioning:** {brand.get('positioning', 'N/A')}")
                    st.markdown(f"**👥 Target Audience:** {brand.get('target_audience', 'N/A')}")
                    value_props = brand.get('value_props', [])
                    if value_props:
                        st.markdown(f"**💎 Key Value Propositions:**")
                        for vp in value_props if isinstance(value_props, list) else [value_props]:
                            st.markdown(f"- {vp}")
        else:
            st.info("No brand profiles available.")
        
        st.divider()
        
        # Export options
        st.subheader("📥 Export Results")
        col1, col2 = st.columns(2)
        
        with col1:
            json_str = json.dumps(data, indent=2)
            st.download_button(
                label="💾 Download JSON",
                data=json_str,
                file_name=f"madison_analysis_{datetime.now().strftime('%Y%m%d')}.json",
                mime="application/json"
            )
        
        with col2:
            if tone_data:
                tone_df = pd.DataFrame([
                    {"Tone": tone.title(), "Count": count}
                    for tone, count in tone_data.items()
                ])
                csv = tone_df.to_csv(index=False)
                st.download_button(
                    label="💾 Download CSV",
                    data=csv,
                    file_name=f"madison_tone_distribution_{datetime.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv",
                    key="download_csv"
                )

with tab3:
    st.header("ℹ️ Help & Documentation")
    
    st.markdown("""
    ### What is the Madison Framework?
    
    The Madison Framework is an automated competitive brand intelligence pipeline that analyzes brand positioning, 
    messaging, and market tone across industries. It helps marketing professionals identify differentiation 
    opportunities and strategic positioning gaps.
    
    ### How does it work?
    
    1. **Data Collection**: The n8n workflow collects brand data from multiple sources (HuggingFace datasets, 
       news articles, brand websites)
    2. **Processing**: Data is normalized and categorized by tone, positioning, and value propositions
    3. **Analysis**: Automated insights identify market patterns, overused messaging, and differentiation opportunities
    4. **Output**: Clean HTML reports and this interactive dashboard
    
    ### Input Data Format
    
    **CSV Format:**
    ```
    brand_name,tone,positioning,target_audience,value_propositions
    "BrandA","professional","Leading provider...","Marketers","Innovation,Quality,Service"
    ```
    
    **JSON Format:**
    ```json
    {
      "brands_analyzed": 106,
      "tone_distribution": {"professional": 73, "casual": 18},
      "sample_brands": [...]
    }
    ```
    
    ### Common Issues
    
    **Q: My CSV won't upload**  
    A: Ensure columns are named correctly and data is properly quoted
    
    **Q: Analysis seems incomplete**  
    A: Check that your data includes tone, positioning, and target audience fields
    
    **Q: Can I analyze my own brands?**  
    A: Yes! Format your data according to the examples above
    
    ### Technical Details
    
    - Built with Streamlit for interactive dashboards
    - Processes data from n8n workflow automation
    - Supports CSV, JSON input formats
    - Deployed on Streamlit Cloud for public access
    
    ### Contact & Support
    
    For questions or issues, contact [your.email@northeastern.edu]
    """)

# Footer
st.divider()
st.caption(f"Madison Framework v1.0 | Generated {datetime.now().strftime('%B %d, %Y')} | MSIS Assignment 5")
