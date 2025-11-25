import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="IPL Dashboard", layout="wide")

# Load dataset
df = pd.read_csv(r"C:\Users\USER\Desktop\IPL Match Insights\matches.csv")

# Create tabs
tab1, tab2 = st.tabs(["📄 Data Overview", "📊 Analysis"])


# =======================================================
# TAB 1 — DATA OVERVIEW
# =======================================================
with tab1:

    st.title("📄 Data Overview")

    st.subheader("Dataset Preview")
    st.dataframe(df)

    # ---------------- KPIs ----------------
    st.subheader("Key Performance Indicators")

    total_matches = df.shape[0]
    total_teams = len(set(df['team1'].unique()).union(df['team2'].unique()))
    total_winners = df['winner'].count()
    toss_winners = df['toss_winner'].count()
    win_by_runs_count = df[df['win_by_runs'] > 0].shape[0]
    win_by_wickets_count = df[df['win_by_wickets'] > 0].shape[0]

    col1, col2, col3, col4, col5, col6 = st.columns(6)

    col1.metric("Total Matches", total_matches)
    col2.metric("Total Teams", total_teams)
    col3.metric("Total Wins Recorded", total_winners)
    col4.metric("Toss Wins", toss_winners)
    col5.metric("Wins by Runs", win_by_runs_count)
    col6.metric("Wins by Wickets", win_by_wickets_count)



# =======================================================
# TAB 2 — ANALYSIS
# =======================================================
with tab2:

    st.title("📊 IPL Match Analysis")

    # ---------------- Top 5 Player of the Match ----------------
    st.subheader("Top 5 Player of the Match")
    top_players = df["player_of_match"].value_counts().head(5)

    fig1, ax1 = plt.subplots()
    top_players.plot(kind="bar", ax=ax1)
    plt.xticks(rotation=45)
    st.pyplot(fig1)

    # ---------------- Distribution (Histogram) ----------------
    st.subheader("Distribution of Win by Runs")
    fig2, ax2 = plt.subplots()
    df["win_by_runs"].plot(kind="hist", bins=20, ax=ax2)
    st.pyplot(fig2)

    # ---------------- Line Chart for Win by Runs (NEW) ----------------
    st.subheader("Win By Runs (Line Chart)")

    win_runs_sorted = df['win_by_runs'].sort_values().reset_index(drop=True)

    fig_line, ax_line = plt.subplots()
    ax_line.plot(win_runs_sorted)
    ax_line.set_title("Win By Runs - Line Chart")
    ax_line.set_xlabel("Match Index")
    ax_line.set_ylabel("Runs")
    st.pyplot(fig_line)

    # ---------------- Top 3 batting first ----------------
    st.subheader("Top 3 Teams Winning After Batting First")
    batting_first = df[df["win_by_runs"] > 0]
    top3_first = batting_first["winner"].value_counts().head(3)

    fig3, ax3 = plt.subplots()
    top3_first.plot(kind="bar", ax=ax3)
    plt.xticks(rotation=45)
    st.pyplot(fig3)

    # ---------------- Distribution win by wickets ----------------
    st.subheader("Distribution of Win by Wickets")
    fig4, ax4 = plt.subplots()
    df["win_by_wickets"].plot(kind="hist", bins=20, ax=ax4)
    st.pyplot(fig4)

    # ---------------- Top 3 batting second ----------------
    st.subheader("Top 3 Teams Winning After Batting Second")
    batting_second = df[df["win_by_wickets"] > 0]
    top3_second = batting_second["winner"].value_counts().head(3)

    fig5, ax5 = plt.subplots()
    top3_second.plot(kind="bar", color="green", ax=ax5)
    plt.xticks(rotation=45)
    st.pyplot(fig5)

    # ---------------- Pie chart ----------------
    st.subheader("Win Ratio After Batting Second (Pie Chart)")
    fig6, ax6 = plt.subplots()
    batting_second["winner"].value_counts().plot(
        kind="pie", autopct="%1.1f%%", ax=ax6
    )
    ax6.set_ylabel("")
    st.pyplot(fig6)
