import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime, timedelta
import json

from code_analyzer import CodeAnalyzer
from carbon_api import CarbonIntensityAPI
from scheduler import DeploymentScheduler

st.set_page_config(
    page_title="GreenCompute - Carbon-Aware Intelligence",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1f77b4;
        margin-bottom: 0.5rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .score-excellent { color: #28a745; font-weight: bold; }
    .score-good { color: #17a2b8; font-weight: bold; }
    .score-average { color: #ffc107; font-weight: bold; }
    .score-poor { color: #dc3545; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

if 'carbon_api' not in st.session_state:
    st.session_state.carbon_api = CarbonIntensityAPI()
if 'scheduler' not in st.session_state:
    st.session_state.scheduler = DeploymentScheduler()
if 'analyzer' not in st.session_state:
    st.session_state.analyzer = CodeAnalyzer()
if 'analysis_history' not in st.session_state:
    st.session_state.analysis_history = []

st.sidebar.title("🌱 GreenCompute")
st.sidebar.markdown("### Carbon-Aware Software Intelligence")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Code Scanner", "Carbon Intensity Monitor", "Deployment Scheduler", "Analytics"]
)

if page == "Dashboard":
    st.markdown('<p class="main-header">🌍 GreenCompute Dashboard</p>', unsafe_allow_html=True)
    st.markdown("### Real-time carbon-aware software intelligence system")
    
    col1, col2, col3, col4 = st.columns(4)
    
    regions = st.session_state.carbon_api.get_available_regions()
    selected_region = st.sidebar.selectbox(
        "Select Region",
        options=[r['code'] for r in regions],
        format_func=lambda x: next(r['name'] for r in regions if r['code'] == x)
    )
    
    current_data = st.session_state.carbon_api.get_carbon_intensity(selected_region, "demo")
    
    with col1:
        st.metric(
            "Carbon Intensity",
            f"{current_data['carbon_intensity']:.1f} {current_data['unit']}"
        )
    
    with col2:
        total_scans = len(st.session_state.analysis_history)
        st.metric("Code Scans", total_scans)
    
    with col3:
        if st.session_state.analysis_history:
            avg_score = sum(h['carbon_score'] for h in st.session_state.analysis_history) / len(st.session_state.analysis_history)
            st.metric("Avg Carbon Score", f"{avg_score:.1f}/100")
        else:
            st.metric("Avg Carbon Score", "N/A")
    
    with col4:
        renewable_pct = current_data.get('renewable_percentage', 50)
        st.metric("Renewable Energy", f"{renewable_pct:.1f}%")
    
    st.markdown("---")
    
    col_left, col_right = st.columns([1, 1])
    
    with col_left:
        st.subheader("📊 48-Hour Carbon Intensity Forecast")
        forecast = st.session_state.carbon_api.get_forecast(selected_region, 48)
        
        df_forecast = pd.DataFrame(forecast)
        df_forecast['timestamp'] = pd.to_datetime(df_forecast['timestamp'])
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df_forecast['timestamp'],
            y=df_forecast['carbon_intensity'],
            mode='lines+markers',
            name='Carbon Intensity',
            line=dict(color='#1f77b4', width=2),
            fill='tozeroy',
            fillcolor='rgba(31, 119, 180, 0.2)'
        ))
        
        fig.add_hline(
            y=current_data['carbon_intensity'],
            line_dash="dash",
            line_color="red",
            annotation_text="Current"
        )
        
        fig.update_layout(
            xaxis_title="Time",
            yaxis_title="Carbon Intensity (gCO2eq/kWh)",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig, width='stretch')
    
    with col_right:
        st.subheader("🌍 Regional Carbon Comparison")
        
        comparison_regions = ['US-CAL-CISO', 'US-TEX-ERCO', 'DE', 'FR', 'NO']
        comparison_data = []
        
        for region in comparison_regions:
            data = st.session_state.carbon_api.get_carbon_intensity(region, "demo")
            comparison_data.append({
                'Region': data['region_name'],
                'Intensity': data['carbon_intensity']
            })
        
        df_compare = pd.DataFrame(comparison_data)
        
        fig = px.bar(
            df_compare,
            x='Region',
            y='Intensity',
            color='Intensity',
            color_continuous_scale='RdYlGn_r',
            title=""
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, width='stretch')
    
    if st.session_state.analysis_history:
        st.markdown("---")
        st.subheader("📈 Recent Code Analysis Trends")
        
        df_history = pd.DataFrame(st.session_state.analysis_history)
        df_history['timestamp'] = pd.to_datetime(df_history['timestamp'])
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df_history['timestamp'],
            y=df_history['carbon_score'],
            mode='lines+markers',
            name='Carbon Score',
            line=dict(color='#2ecc71', width=3)
        ))
        
        fig.update_layout(
            xaxis_title="Analysis Time",
            yaxis_title="Carbon Score (0-100)",
            hovermode='x unified',
            height=300
        )
        
        st.plotly_chart(fig, width='stretch')

elif page == "Code Scanner":
    st.markdown('<p class="main-header">🔍 Code Energy Efficiency Scanner</p>', unsafe_allow_html=True)
    st.markdown("### Analyze code for energy-inefficient patterns and carbon impact")
    
    tab1, tab2 = st.tabs(["Upload Code", "Paste Code"])
    
    with tab1:
        uploaded_file = st.file_uploader("Upload Python file", type=['py', 'txt'])
        
        if uploaded_file:
            code_content = uploaded_file.read().decode('utf-8')
            filename = uploaded_file.name
            
            if st.button("Analyze Code", key="analyze_upload"):
                with st.spinner("Analyzing code..."):
                    result = st.session_state.analyzer.analyze_code(code_content, filename)
                    
                    st.session_state.analysis_history.append({
                        'timestamp': datetime.now(),
                        'filename': filename,
                        'carbon_score': result['carbon_score'],
                        'issues': len(result['issues'])
                    })
                    
                    display_analysis_results(result, filename)
    
    with tab2:
        code_input = st.text_area("Paste your Python code here", height=300)
        
        if st.button("Analyze Code", key="analyze_paste"):
            if code_input.strip():
                with st.spinner("Analyzing code..."):
                    result = st.session_state.analyzer.analyze_code(code_input, "pasted_code.py")
                    
                    st.session_state.analysis_history.append({
                        'timestamp': datetime.now(),
                        'filename': 'pasted_code.py',
                        'carbon_score': result['carbon_score'],
                        'issues': len(result['issues'])
                    })
                    
                    display_analysis_results(result, "pasted_code.py")
            else:
                st.warning("Please paste some code to analyze")

elif page == "Carbon Intensity Monitor":
    st.markdown('<p class="main-header">📡 Live Carbon Intensity Monitor</p>', unsafe_allow_html=True)
    st.markdown("### Track real-time grid carbon intensity across regions")
    
    regions = st.session_state.carbon_api.get_available_regions()
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        selected_region = st.selectbox(
            "Select Region",
            options=[r['code'] for r in regions],
            format_func=lambda x: next(r['name'] for r in regions if r['code'] == x)
        )
    
    with col2:
        auto_refresh = st.checkbox("Auto-refresh (5 min)")
    
    current_data = st.session_state.carbon_api.get_carbon_intensity(selected_region, "demo")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Current Intensity",
            f"{current_data['carbon_intensity']:.1f} {current_data['unit']}"
        )
    
    with col2:
        st.metric(
            "Renewable %",
            f"{current_data.get('renewable_percentage', 0):.1f}%"
        )
    
    with col3:
        st.metric(
            "Region",
            current_data.get('region_name', selected_region)
        )
    
    with col4:
        timestamp = datetime.fromisoformat(current_data['timestamp'])
        st.metric(
            "Last Updated",
            timestamp.strftime("%H:%M")
        )
    
    st.markdown("---")
    
    st.subheader("🌐 All Regions Comparison")
    
    all_data = []
    for region in regions:
        data = st.session_state.carbon_api.get_carbon_intensity(region['code'], "demo")
        all_data.append({
            'Region': data.get('region_name', region['name']),
            'Code': region['code'],
            'Carbon Intensity': data['carbon_intensity'],
            'Renewable %': data.get('renewable_percentage', 0),
            'Status': '🟢 Low' if data['carbon_intensity'] < 200 else '🟡 Medium' if data['carbon_intensity'] < 350 else '🔴 High'
        })
    
    df = pd.DataFrame(all_data)
    df = df.sort_values('Carbon Intensity')
    
    st.dataframe(df, width='stretch', hide_index=True)
    
    st.markdown("---")
    st.subheader("⚡ Emissions Calculator")
    
    calc_col1, calc_col2, calc_col3 = st.columns(3)
    
    with calc_col1:
        compute_hours = st.number_input("Compute Hours", min_value=0.1, max_value=1000.0, value=1.0, step=0.1)
    
    with calc_col2:
        server_power = st.number_input("Server Power (kW)", min_value=0.1, max_value=10.0, value=0.3, step=0.1)
    
    with calc_col3:
        st.markdown("&nbsp;")
        calculate = st.button("Calculate Emissions")
    
    if calculate:
        emissions = st.session_state.carbon_api.calculate_emissions(
            current_data['carbon_intensity'],
            compute_hours,
            server_power
        )
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("CO₂ Emissions", f"{emissions['emissions_kg_co2']} kg")
        
        with col2:
            st.metric("Energy Used", f"{emissions['energy_kwh']} kWh")
        
        with col3:
            st.metric("Trees to Offset", f"{emissions['trees_to_offset']:.1f}")
        
        with col4:
            st.metric("Car Miles Equiv.", f"{emissions['car_miles_equivalent']:.0f}")

elif page == "Deployment Scheduler":
    st.markdown('<p class="main-header">⏰ Carbon-Aware Deployment Scheduler</p>', unsafe_allow_html=True)
    st.markdown("### Find optimal deployment times for minimum carbon footprint")
    
    regions = st.session_state.carbon_api.get_available_regions()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        selected_region = st.selectbox(
            "Region",
            options=[r['code'] for r in regions],
            format_func=lambda x: next(r['name'] for r in regions if r['code'] == x),
            key="sched_region"
        )
    
    with col2:
        workload_type = st.selectbox(
            "Workload Type",
            options=['general', 'ml_training', 'batch_processing', 'ci_cd', 'data_processing'],
            format_func=lambda x: x.replace('_', ' ').title()
        )
    
    with col3:
        duration = st.number_input("Duration (hours)", min_value=0.5, max_value=24.0, value=1.0, step=0.5)
    
    if st.button("Get Recommendations", type="primary"):
        with st.spinner("Analyzing optimal deployment windows..."):
            recommendations = st.session_state.scheduler.get_recommendations(
                selected_region, workload_type, duration
            )
            
            if recommendations['status'] == 'success':
                st.success(f"✅ {recommendations['recommendation']}")
                
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric(
                        "Current Intensity",
                        f"{recommendations['current_intensity']:.1f} gCO2eq/kWh"
                    )
                
                with col2:
                    st.metric(
                        "Optimal Intensity",
                        f"{recommendations['optimal_window']['avg_carbon_intensity']:.1f} gCO2eq/kWh"
                    )
                
                with col3:
                    st.metric(
                        "Carbon Savings",
                        f"{recommendations['potential_savings']['percentage']:.1f}%",
                        delta=f"-{recommendations['potential_savings']['emissions_saved_kg']:.3f} kg CO₂"
                    )
                
                with col4:
                    optimal_time = recommendations['optimal_window']['start_time']
                    st.metric(
                        "Best Time",
                        optimal_time.strftime("%I:%M %p"),
                        delta=optimal_time.strftime("%b %d")
                    )
                
                st.markdown("---")
                st.subheader("🎯 Top 5 Deployment Windows")
                
                windows_data = []
                for window in recommendations['top_5_windows']:
                    windows_data.append({
                        'Rank': window['rank'],
                        'Start Time': window['start_time'].strftime("%m/%d %I:%M %p"),
                        'End Time': window['end_time'].strftime("%m/%d %I:%M %p"),
                        'Avg Intensity': f"{window['avg_carbon_intensity']:.1f}",
                        'Status': '⭐ Optimal' if window['is_optimal'] else 'Good'
                    })
                
                st.dataframe(pd.DataFrame(windows_data), width='stretch', hide_index=True)
            else:
                st.error("Unable to generate recommendations. Please try again.")
    
    st.markdown("---")
    st.subheader("🌍 Multi-Region Comparison")
    
    comparison_regions = st.multiselect(
        "Select regions to compare",
        options=[r['code'] for r in regions],
        default=['US-CAL-CISO', 'US-TEX-ERCO', 'DE', 'NO'],
        format_func=lambda x: next(r['name'] for r in regions if r['code'] == x)
    )
    
    if st.button("Compare Regions") and comparison_regions:
        with st.spinner("Comparing regions..."):
            comparison = st.session_state.scheduler.compare_regions(comparison_regions, duration)
            
            if comparison:
                df_comparison = pd.DataFrame(comparison)
                df_comparison = df_comparison.sort_values('optimal_intensity')
                
                fig = go.Figure()
                
                fig.add_trace(go.Bar(
                    name='Current Intensity',
                    x=df_comparison['region_name'],
                    y=df_comparison['current_intensity'],
                    marker_color='lightcoral'
                ))
                
                fig.add_trace(go.Bar(
                    name='Optimal Intensity',
                    x=df_comparison['region_name'],
                    y=df_comparison['optimal_intensity'],
                    marker_color='lightgreen'
                ))
                
                fig.update_layout(
                    barmode='group',
                    xaxis_title="Region",
                    yaxis_title="Carbon Intensity (gCO2eq/kWh)",
                    height=400
                )
                
                st.plotly_chart(fig, width='stretch')
                
                st.dataframe(
                    df_comparison[['region_name', 'current_intensity', 'optimal_intensity', 'savings_percent']].rename(columns={
                        'region_name': 'Region',
                        'current_intensity': 'Current (gCO2eq/kWh)',
                        'optimal_intensity': 'Optimal (gCO2eq/kWh)',
                        'savings_percent': 'Savings %'
                    }),
                    width='stretch',
                    hide_index=True
                )

elif page == "Analytics":
    st.markdown('<p class="main-header">📊 Analytics & Insights</p>', unsafe_allow_html=True)
    
    if not st.session_state.analysis_history:
        st.info("No analysis data yet. Start by scanning some code in the Code Scanner section.")
    else:
        df_history = pd.DataFrame(st.session_state.analysis_history)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Scans", len(df_history))
        
        with col2:
            avg_score = df_history['carbon_score'].mean()
            st.metric("Average Score", f"{avg_score:.1f}/100")
        
        with col3:
            total_issues = df_history['issues'].sum()
            st.metric("Total Issues Found", int(total_issues))
        
        st.markdown("---")
        
        col_left, col_right = st.columns(2)
        
        with col_left:
            st.subheader("Carbon Score Trend")
            fig = px.line(
                df_history,
                x='timestamp',
                y='carbon_score',
                markers=True,
                title=""
            )
            fig.update_layout(
                xaxis_title="Time",
                yaxis_title="Carbon Score",
                height=300
            )
            st.plotly_chart(fig, width='stretch')
        
        with col_right:
            st.subheader("Issues Distribution")
            fig = px.bar(
                df_history,
                x='filename',
                y='issues',
                title=""
            )
            fig.update_layout(
                xaxis_title="File",
                yaxis_title="Number of Issues",
                height=300
            )
            st.plotly_chart(fig, width='stretch')
        
        st.markdown("---")
        st.subheader("📋 Analysis History")
        st.dataframe(
            df_history.sort_values('timestamp', ascending=False),
            width='stretch',
            hide_index=True
        )

def display_analysis_results(result, filename):
    st.markdown("---")
    st.subheader(f"📄 Analysis Results: {filename}")
    
    carbon_score = result['carbon_score']
    rating, description = st.session_state.analyzer.get_efficiency_rating(carbon_score)
    
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        st.markdown(f"### Carbon Score: {carbon_score}/100")
        st.progress(carbon_score / 100)
        
        if carbon_score >= 75:
            st.markdown(f'<p class="score-excellent">Grade: {rating} - {description}</p>', unsafe_allow_html=True)
        elif carbon_score >= 60:
            st.markdown(f'<p class="score-good">Grade: {rating} - {description}</p>', unsafe_allow_html=True)
        elif carbon_score >= 40:
            st.markdown(f'<p class="score-average">Grade: {rating} - {description}</p>', unsafe_allow_html=True)
        else:
            st.markdown(f'<p class="score-poor">Grade: {rating} - {description}</p>', unsafe_allow_html=True)
    
    with col2:
        st.metric("Total Issues", len(result['issues']))
        st.metric("Code Lines", result['metrics']['code_lines'])
    
    with col3:
        high_issues = sum(1 for i in result['issues'] if i.severity == "high")
        st.metric("High Severity", high_issues)
        st.metric("Nested Loops", result['metrics']['nested_loops'])
    
    if result['issues']:
        st.markdown("---")
        st.subheader("🚨 Issues Found")
        
        for issue in sorted(result['issues'], key=lambda x: {'high': 0, 'medium': 1, 'low': 2}[x.severity]):
            severity_color = {
                'high': '🔴',
                'medium': '🟡',
                'low': '🟢'
            }
            
            with st.expander(f"{severity_color[issue.severity]} Line {issue.line}: {issue.message}"):
                st.write(f"**Category:** {issue.category}")
                st.write(f"**Severity:** {issue.severity.upper()}")
                st.write(f"**Suggestion:** {issue.suggestion}")
    else:
        st.success("✅ No issues found! Your code is energy efficient.")
    
    st.markdown("---")
    st.subheader("📊 Code Metrics")
    
    metrics_df = pd.DataFrame([
        {"Metric": "Total Lines", "Value": result['metrics']['total_lines']},
        {"Metric": "Code Lines", "Value": result['metrics']['code_lines']},
        {"Metric": "Nested Loops", "Value": result['metrics']['nested_loops']},
        {"Metric": "Recursive Calls", "Value": result['metrics']['recursive_calls']},
        {"Metric": "String Concatenations", "Value": result['metrics']['string_concatenations']},
        {"Metric": "Complexity Score", "Value": result['metrics']['complexity_score']}
    ])
    
    st.dataframe(metrics_df, width='stretch', hide_index=True)

st.sidebar.markdown("---")
st.sidebar.markdown("**About GreenCompute**")
st.sidebar.info(
    "GreenCompute helps reduce software carbon footprint through:\n\n"
    "• Code efficiency analysis\n"
    "• Live carbon intensity tracking\n"
    "• Carbon-aware scheduling\n"
    "• Real-time recommendations"
)
