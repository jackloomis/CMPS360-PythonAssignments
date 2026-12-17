import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Football Analytics", layout="wide")
st.title("Football Performance Dashboard")
st.caption("Fictional player dataset")

df = pd.read_csv(Path(__file__).with_name("players.csv"))
df["YardsPerGame"] = df["PassYards"] / df["Games"]

teams = sorted(df["Team"].unique())
selected = st.sidebar.multiselect("Teams", teams, default=teams)

filtered = df[df["Team"].isin(selected)]
if filtered.empty:
    st.warning("Must select at least one team")
    st.stop()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Players", len(filtered))
c2.metric("Passing yards", f'{filtered["PassYards"].sum():,}')
c3.metric("Touchdowns", int(filtered["TD"].sum()))
rate = filtered["PassYards"].sum() / filtered["Games"].sum()
c4.metric("Yards per player-game", f"{rate:.1f}")

st.subheader("Passing yards by player")
st.bar_chart(filtered.set_index("Player")["PassYards"])

st.subheader("Touchdowns and interceptions")
st.bar_chart(filtered.set_index("Player")[["TD", "INT"]])

st.subheader("Passing yards per game")
st.line_chart(filtered.set_index("Player")["YardsPerGame"])

st.subheader("Player leaderboard")
st.dataframe(
    filtered.sort_values("PassYards", ascending=False),
    hide_index=True
)

st.download_button(
    "Download filtered data",
    filtered.to_csv(index=False),
    "filtered_players.csv",
    "text/csv"
)