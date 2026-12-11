
import streamlit as st
import sqlite3
import os
import pandas as pd

st.set_page_config(
    page_title="Sports League Management",
    page_icon="🏆",
    layout="wide"
)

DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "sports_league.db"
)

# DATABASE CONNECTION
def get_connection():
    return sqlite3.connect(DB_PATH)

# CREATE DATABASE TABLES
def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS players (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        role TEXT,
        sport TEXT,
        team TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS teams (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        team_name TEXT NOT NULL,
        sport TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS matches (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        match_name TEXT,
        sport TEXT,
        team_a TEXT,
        team_b TEXT,
        match_date TEXT,
        venue TEXT
    )
    """)

    conn.commit()
    conn.close()

create_tables()

# PROFESSIONAL DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#101827,#203b50);
}
[data-testid="stSidebar"] * {
    color: white;
}
.main-title {
    color: #087f70;
    font-size: 30px;
    font-weight: 800;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e1e8ef;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
menu = {
    "🏠 Dashboard": "Dashboard",
    "👤 Player Registration": "Player Registration",
    "🛡️ Team Management": "Team Management",
    "🏏 Match Management": "Match Management",
    "📊 Live Cricket Scorecard": "Live Cricket Scorecard",
    "🏏 Cricket Batting Analytics": "Cricket Batting Analytics",
    "🎯 Cricket Bowling Analytics": "Cricket Bowling Analytics",
    "🧤 Cricket Fielding Analytics": "Cricket Fielding Analytics",
    "⚽ Football Match Performance": "Football Match Performance",
    "📈 Football Analytics": "Football Analytics",
    "🏆 League Standings": "League Standings",
    "⭐ Player Rankings": "Player Rankings",
    "🥇 Tournament Management": "Tournament Management",
    "📄 Reports (PDF/Excel)": "Reports (PDF/Excel)",
    "🗄️ Database Management": "Database Management"
}

with st.sidebar:
    st.markdown(
        "<h1 style='text-align:center;color:#00d4aa'>🏆 SPORTS HUB</h1>",
        unsafe_allow_html=True
    )
    st.caption("PROFESSIONAL SPORTS MANAGEMENT")
    st.divider()

    selected = st.radio(
        "MAIN NAVIGATION",
        list(menu.keys())
    )

    page = menu[selected]

    st.divider()
    st.caption("Sports League Management v1.0")
    st.caption("Developed by Raza Ullah")

# DASHBOARD
st.markdown(
    '<div class="main-title">🏆 Sports League Management</div>',
    unsafe_allow_html=True
)

if page == "Dashboard":
    st.title("🏆 Sports League Dashboard")
    st.caption("Cricket & Football Management System")

    conn = get_connection()

    players = pd.read_sql_query("SELECT * FROM players", conn)
    teams = pd.read_sql_query("SELECT * FROM teams", conn)
    matches = pd.read_sql_query("SELECT * FROM matches", conn)

    conn.close()

    c1, c2, c3 = st.columns(3)
    c1.metric("👥 Total Players", len(players))
    c2.metric("🛡️ Total Teams", len(teams))
    c3.metric("🏟️ Total Matches", len(matches))

    st.divider()

    cricket = len(matches[matches["sport"] == "Cricket"])
    football = len(matches[matches["sport"] == "Football"])

    c4, c5 = st.columns(2)
    c4.metric("🏏 Cricket Matches", cricket)
    c5.metric("⚽ Football Matches", football)

    st.subheader("📊 Match Statistics")

    sport_data = pd.DataFrame({
        "Sport": ["Cricket", "Football"],
        "Matches": [cricket, football]
    })

    st.bar_chart(sport_data, x="Sport", y="Matches")

    st.subheader("🕒 Recent Matches")
    if not matches.empty:
        st.dataframe(
            matches.tail(5),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No matches available yet.")

    st.success("Welcome to Sports League Management System!")

# PLAYER REGISTRATION
elif page == "Player Registration":
    st.header("👤 Player Registration")

    with st.form("player_form"):
        name = st.text_input("Player Name")
        age = st.number_input("Age", 1, 100, 18)
        sport = st.selectbox("Sport", ["Cricket", "Football"])
        role = st.text_input("Player Role")
        team = st.text_input("Team Name")

        submit = st.form_submit_button("Register Player")

        if submit:
            if name.strip():
                conn = get_connection()
                conn.execute(
                    "INSERT INTO players(name,age,role,sport,team) VALUES(?,?,?,?,?)",
                    (name, age, role, sport, team)
                )
                conn.commit()
                conn.close()
                st.success("Player Registered Successfully!")
            else:
                st.error("Please enter player name.")

# TEAM MANAGEMENT
elif page == "Team Management":
    st.header("🛡️ Team Management")

    with st.form("team_form"):
        team_name = st.text_input("Team Name")
        sport = st.selectbox("Sport", ["Cricket", "Football"])
        submit = st.form_submit_button("Add Team")

        if submit:
            if team_name.strip():
                conn = get_connection()
                conn.execute(
                    "INSERT INTO teams(team_name,sport) VALUES(?,?)",
                    (team_name, sport)
                )
                conn.commit()
                conn.close()
                st.success("Team Added Successfully!")
            else:
                st.error("Enter team name.")

# MATCH MANAGEMENT
elif page == "Match Management":
    st.header("🏏 Match Management")

    with st.form("match_form"):
        match_name = st.text_input("Match Name")
        sport = st.selectbox("Sport", ["Cricket", "Football"])
        team_a = st.text_input("Team A")
        team_b = st.text_input("Team B")
        match_date = st.date_input("Match Date")
        venue = st.text_input("Venue")

        submit = st.form_submit_button("Save Match")

        if submit:
            if match_name.strip() and team_a.strip() and team_b.strip():
                conn = get_connection()
                conn.execute(
                    """INSERT INTO matches
                    (match_name,sport,team_a,team_b,match_date,venue)
                    VALUES(?,?,?,?,?,?)""",
                    (match_name,sport,team_a,team_b,str(match_date),venue)
                )
                conn.commit()
                conn.close()
                st.success("Match Saved Successfully!")
            else:
                st.error("Complete required match information.")

# LIVE CRICKET SCORECARD
elif page == "Live Cricket Scorecard":

    st.header("Live Cricket Scorecard")
    st.caption("Cricket Match Scoring Center")

    conn = get_connection()

    matches = conn.execute(
        "SELECT id, match_name, team_a, team_b FROM matches WHERE sport='Cricket'"
    ).fetchall()

    if matches:

        match_options = {
            f"{m[1]} | {m[2]} vs {m[3]}": m[0]
            for m in matches
        }

        with st.form("live_score_form"):

            selected_match = st.selectbox(
                "Select Match",
                list(match_options.keys())
            )

            match_id = match_options[selected_match]

            match_data = next(m for m in matches if m[0] == match_id)

            team_a = match_data[2]
            team_b = match_data[3]

            innings = st.selectbox(
                "Innings",
                [1, 2]
            )

            batting_team = st.selectbox(
                "Batting Team",
                [team_a, team_b]
            )

            bowling_team = team_b if batting_team == team_a else team_a

            st.write("Bowling Team:", bowling_team)

            col1, col2 = st.columns(2)

            with col1:
                total_runs = st.number_input(
                    "Total Runs",
                    min_value=0,
                    step=1
                )

                total_wickets = st.number_input(
                    "Total Wickets",
                    min_value=0,
                    max_value=10,
                    step=1
                )

            with col2:
                total_overs = st.number_input(
                    "Overs",
                    min_value=0.0,
                    step=0.1
                )

                extras = st.number_input(
                    "Extras",
                    min_value=0,
                    step=1
                )

            save_score = st.form_submit_button(
                "Save Score"
            )

            if save_score:

                conn.execute(
                    """INSERT INTO cricket_innings
                    (match_id, innings, batting_team, bowling_team,
                     total_runs, total_wickets, total_overs, extras)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                    (
                        match_id,
                        innings,
                        batting_team,
                        bowling_team,
                        total_runs,
                        total_wickets,
                        total_overs,
                        extras
                    )
                )

                conn.commit()
                st.success("Cricket Score Saved Successfully!")

        st.divider()
        st.subheader("Saved Match Scores")

        scores = conn.execute(
            """SELECT innings, batting_team, total_runs,
                      total_wickets, total_overs, extras
               FROM cricket_innings
               ORDER BY id DESC"""
        ).fetchall()

        if scores:
            for score in scores:
                st.write(
                    f"Innings {score[0]} | {score[1]} | "
                    f"{score[2]}/{score[3]} | "
                    f"Overs: {score[4]} | Extras: {score[5]}"
                )
        else:
            st.info("No scores saved yet.")

    else:
        st.warning("Please add a Cricket match first.")

    conn.close()


# CRICKET BATTING ANALYTICS
elif page == "Cricket Batting Analytics":

    st.header("Cricket Batting Analytics")
    st.caption("Player Batting Performance Center")

    conn = get_connection()

    matches = conn.execute(
        "SELECT id, match_name FROM matches WHERE sport='Cricket'"
    ).fetchall()

    if matches:

        match_options = {
            f"{m[1]} (ID: {m[0]})": m[0]
            for m in matches
        }

        with st.form("batting_form"):

            selected_match = st.selectbox(
                "Select Match",
                list(match_options.keys())
            )

            match_id = match_options[selected_match]

            player_name = st.text_input("Player Name")

            col1, col2 = st.columns(2)

            with col1:
                runs = st.number_input(
                    "Runs",
                    min_value=0,
                    step=1
                )

                balls = st.number_input(
                    "Balls Faced",
                    min_value=0,
                    step=1
                )

            with col2:
                fours = st.number_input(
                    "Fours",
                    min_value=0,
                    step=1
                )

                sixes = st.number_input(
                    "Sixes",
                    min_value=0,
                    step=1
                )

            is_out = st.selectbox(
                "Dismissal Status",
                ["Not Out", "Out"]
            )

            submit = st.form_submit_button(
                "Save Batting Record"
            )

            if submit:

                if player_name.strip():

                    conn.execute(
                        """INSERT INTO cricket_batting
                        (match_id, innings, player_name, runs,
                         balls, fours, sixes, is_out)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                        (
                            match_id,
                            1,
                            player_name.strip(),
                            runs,
                            balls,
                            fours,
                            sixes,
                            1 if is_out == "Out" else 0
                        )
                    )

                    conn.commit()
                    st.success("Batting Record Saved Successfully!")

                else:
                    st.error("Enter Player Name.")

    else:
        st.warning("Add a Cricket Match First.")

    st.divider()
    st.subheader("Batting Statistics")

    records = conn.execute(
        """SELECT player_name, SUM(runs), SUM(balls),
                  SUM(fours), SUM(sixes)
           FROM cricket_batting
           GROUP BY player_name
           ORDER BY SUM(runs) DESC"""
    ).fetchall()

    if records:

        batting_data = []

        for r in records:
            strike_rate = (
                (r[1] / r[2]) * 100 if r[2] > 0 else 0
            )

            batting_data.append({
                "Player": r[0],
                "Runs": r[1],
                "Balls": r[2],
                "Fours": r[3],
                "Sixes": r[4],
                "Strike Rate": round(strike_rate, 2)
            })

        st.dataframe(
            batting_data,
            use_container_width=True
        )

    else:
        st.info("No batting records available.")

    conn.close()


# CRICKET BOWLING ANALYTICS
elif page == "Cricket Bowling Analytics":

    st.header("Cricket Bowling Analytics")
    st.caption("Player Bowling Performance Center")

    conn = get_connection()

    matches = conn.execute(
        "SELECT id, match_name FROM matches WHERE sport='Cricket'"
    ).fetchall()

    if matches:

        match_options = {
            f"{m[1]} (ID: {m[0]})": m[0]
            for m in matches
        }

        with st.form("bowling_form"):

            selected_match = st.selectbox(
                "Select Match",
                list(match_options.keys())
            )

            match_id = match_options[selected_match]
            player_name = st.text_input("Bowler Name")

            col1, col2 = st.columns(2)

            with col1:
                overs = st.number_input(
                    "Overs",
                    min_value=0.0,
                    step=0.1
                )

                maidens = st.number_input(
                    "Maidens",
                    min_value=0,
                    step=1
                )

                runs_conceded = st.number_input(
                    "Runs Conceded",
                    min_value=0,
                    step=1
                )

            with col2:
                wickets = st.number_input(
                    "Wickets",
                    min_value=0,
                    step=1
                )

                wides = st.number_input(
                    "Wides",
                    min_value=0,
                    step=1
                )

                no_balls = st.number_input(
                    "No Balls",
                    min_value=0,
                    step=1
                )

            submit = st.form_submit_button(
                "Save Bowling Record"
            )

            if submit:

                if player_name.strip():

                    conn.execute(
                        """INSERT INTO cricket_bowling
                        (match_id, innings, player_name, overs,
                         maidens, runs_conceded, wickets, wides, no_balls)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                        (
                            match_id,
                            1,
                            player_name.strip(),
                            overs,
                            maidens,
                            runs_conceded,
                            wickets,
                            wides,
                            no_balls
                        )
                    )

                    conn.commit()
                    st.success("Bowling Record Saved Successfully!")

                else:
                    st.error("Enter Bowler Name.")

    else:
        st.warning("Add a Cricket Match First.")

    st.divider()
    st.subheader("Bowling Statistics")

    records = conn.execute(
        """SELECT player_name, SUM(overs), SUM(maidens),
                  SUM(runs_conceded), SUM(wickets),
                  SUM(wides), SUM(no_balls)
           FROM cricket_bowling
           GROUP BY player_name
           ORDER BY SUM(wickets) DESC"""
    ).fetchall()

    if records:

        bowling_data = []

        for r in records:
            economy = (
                r[3] / r[1] if r[1] > 0 else 0
            )

            bowling_data.append({
                "Player": r[0],
                "Overs": r[1],
                "Maidens": r[2],
                "Runs": r[3],
                "Wickets": r[4],
                "Wides": r[5],
                "No Balls": r[6],
                "Economy": round(economy, 2)
            })

        st.dataframe(
            bowling_data,
            use_container_width=True
        )

    else:
        st.info("No bowling records available.")

    conn.close()


# CRICKET BOWLING ANALYTICS
elif page == "Cricket Bowling Analytics":

    st.header("Cricket Bowling Analytics")
    st.caption("Player Bowling Performance Center")

    conn = get_connection()

    matches = conn.execute(
        "SELECT id, match_name FROM matches WHERE sport='Cricket'"
    ).fetchall()

    if matches:

        match_options = {
            f"{m[1]} (ID: {m[0]})": m[0]
            for m in matches
        }

        with st.form("bowling_form"):

            selected_match = st.selectbox(
                "Select Match",
                list(match_options.keys())
            )

            match_id = match_options[selected_match]
            player_name = st.text_input("Bowler Name")

            col1, col2 = st.columns(2)

            with col1:
                overs = st.number_input(
                    "Overs",
                    min_value=0.0,
                    step=0.1
                )

                maidens = st.number_input(
                    "Maidens",
                    min_value=0,
                    step=1
                )

                runs_conceded = st.number_input(
                    "Runs Conceded",
                    min_value=0,
                    step=1
                )

            with col2:
                wickets = st.number_input(
                    "Wickets",
                    min_value=0,
                    step=1
                )

                wides = st.number_input(
                    "Wides",
                    min_value=0,
                    step=1
                )

                no_balls = st.number_input(
                    "No Balls",
                    min_value=0,
                    step=1
                )

            submit = st.form_submit_button(
                "Save Bowling Record"
            )

            if submit:

                if player_name.strip():

                    conn.execute(
                        """INSERT INTO cricket_bowling
                        (match_id, innings, player_name, overs,
                         maidens, runs_conceded, wickets, wides, no_balls)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                        (
                            match_id,
                            1,
                            player_name.strip(),
                            overs,
                            maidens,
                            runs_conceded,
                            wickets,
                            wides,
                            no_balls
                        )
                    )

                    conn.commit()
                    st.success("Bowling Record Saved Successfully!")

                else:
                    st.error("Enter Bowler Name.")

    else:
        st.warning("Add a Cricket Match First.")

    st.divider()
    st.subheader("Bowling Statistics")

    records = conn.execute(
        """SELECT player_name, SUM(overs), SUM(maidens),
                  SUM(runs_conceded), SUM(wickets),
                  SUM(wides), SUM(no_balls)
           FROM cricket_bowling
           GROUP BY player_name
           ORDER BY SUM(wickets) DESC"""
    ).fetchall()

    if records:

        bowling_data = []

        for r in records:
            economy = (
                r[3] / r[1] if r[1] > 0 else 0
            )

            bowling_data.append({
                "Player": r[0],
                "Overs": r[1],
                "Maidens": r[2],
                "Runs": r[3],
                "Wickets": r[4],
                "Wides": r[5],
                "No Balls": r[6],
                "Economy": round(economy, 2)
            })

        st.dataframe(
            bowling_data,
            use_container_width=True
        )

    else:
        st.info("No bowling records available.")

    conn.close()



elif page == "Cricket Fielding Analytics":

    st.title("Cricket Fielding Analytics")
    st.caption("Track Player Fielding Performance")

    conn = get_connection()

    matches = pd.read_sql_query(
        "SELECT id, match_name FROM matches WHERE sport = ?",
        conn,
        params=("Cricket",)
    )

    conn.close()

    if not matches.empty:

        match_options = {
            row["match_name"]: row["id"]
            for _, row in matches.iterrows()
        }

        selected_match = st.selectbox(
            "Select Match",
            list(match_options.keys())
        )

        match_id = match_options[selected_match]

        innings = st.selectbox("Select Innings", [1, 2])
        player_name = st.text_input("Player Name")

        col1, col2 = st.columns(2)

        with col1:
            catches = st.number_input("Catches", min_value=0, step=1)
            run_outs = st.number_input("Run Outs", min_value=0, step=1)

        with col2:
            stumpings = st.number_input("Stumpings", min_value=0, step=1)
            direct_hits = st.number_input("Direct Hits", min_value=0, step=1)

        if st.button("Save Fielding Record"):

            if player_name.strip():

                conn = get_connection()

                conn.execute("""
                    INSERT INTO cricket_fielding
                    (match_id, innings, player_name, catches,
                     run_outs, stumpings, direct_hits)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    match_id, innings, player_name.strip(),
                    catches, run_outs, stumpings, direct_hits
                ))

                conn.commit()
                conn.close()

                st.success("Fielding Record Saved Successfully!")

            else:
                st.warning("Please enter Player Name.")

        st.subheader("Fielding Performance Records")

        conn = get_connection()

        fielding = pd.read_sql_query("""
            SELECT player_name,
                   SUM(catches) AS catches,
                   SUM(run_outs) AS run_outs,
                   SUM(stumpings) AS stumpings,
                   SUM(direct_hits) AS direct_hits
            FROM cricket_fielding
            WHERE match_id = ?
            GROUP BY player_name
            ORDER BY catches DESC
        """, conn, params=(match_id,))

        conn.close()

        st.dataframe(fielding, use_container_width=True)

    else:
        st.info("No Cricket matches available. Add a Cricket match first.")



elif page == "Cricket Fielding Analytics":

    st.title("Cricket Fielding Analytics")
    st.caption("Track Player Fielding Performance")

    conn = get_connection()

    matches = pd.read_sql_query(
        "SELECT id, match_name FROM matches WHERE sport = ?",
        conn,
        params=("Cricket",)
    )

    conn.close()

    if not matches.empty:

        match_options = {
            row["match_name"]: row["id"]
            for _, row in matches.iterrows()
        }

        selected_match = st.selectbox(
            "Select Match",
            list(match_options.keys())
        )

        match_id = match_options[selected_match]

        innings = st.selectbox("Select Innings", [1, 2])
        player_name = st.text_input("Player Name")

        col1, col2 = st.columns(2)

        with col1:
            catches = st.number_input("Catches", min_value=0, step=1)
            run_outs = st.number_input("Run Outs", min_value=0, step=1)

        with col2:
            stumpings = st.number_input("Stumpings", min_value=0, step=1)
            direct_hits = st.number_input("Direct Hits", min_value=0, step=1)

        if st.button("Save Fielding Record"):

            if player_name.strip():

                conn = get_connection()

                conn.execute("""
                    INSERT INTO cricket_fielding
                    (match_id, innings, player_name, catches,
                     run_outs, stumpings, direct_hits)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    match_id, innings, player_name.strip(),
                    catches, run_outs, stumpings, direct_hits
                ))

                conn.commit()
                conn.close()

                st.success("Fielding Record Saved Successfully!")

            else:
                st.warning("Please enter Player Name.")

        st.subheader("Fielding Performance Records")

        conn = get_connection()

        fielding = pd.read_sql_query("""
            SELECT player_name,
                   SUM(catches) AS catches,
                   SUM(run_outs) AS run_outs,
                   SUM(stumpings) AS stumpings,
                   SUM(direct_hits) AS direct_hits
            FROM cricket_fielding
            WHERE match_id = ?
            GROUP BY player_name
            ORDER BY catches DESC
        """, conn, params=(match_id,))

        conn.close()

        st.dataframe(fielding, use_container_width=True)

    else:
        st.info("No Cricket matches available. Add a Cricket match first.")



elif page == "Cricket Fielding Analytics":

    st.title("Cricket Fielding Analytics")
    st.caption("Track Player Fielding Performance")

    conn = get_connection()

    matches = pd.read_sql_query(
        "SELECT id, match_name FROM matches WHERE sport = ?",
        conn,
        params=("Cricket",)
    )

    conn.close()

    if not matches.empty:

        match_options = {
            row["match_name"]: row["id"]
            for _, row in matches.iterrows()
        }

        selected_match = st.selectbox(
            "Select Match",
            list(match_options.keys())
        )

        match_id = match_options[selected_match]

        innings = st.selectbox("Select Innings", [1, 2])
        player_name = st.text_input("Player Name")

        col1, col2 = st.columns(2)

        with col1:
            catches = st.number_input("Catches", min_value=0, step=1)
            run_outs = st.number_input("Run Outs", min_value=0, step=1)

        with col2:
            stumpings = st.number_input("Stumpings", min_value=0, step=1)
            direct_hits = st.number_input("Direct Hits", min_value=0, step=1)

        if st.button("Save Fielding Record"):

            if player_name.strip():

                conn = get_connection()

                conn.execute("""
                    INSERT INTO cricket_fielding
                    (match_id, innings, player_name, catches,
                     run_outs, stumpings, direct_hits)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    match_id, innings, player_name.strip(),
                    catches, run_outs, stumpings, direct_hits
                ))

                conn.commit()
                conn.close()

                st.success("Fielding Record Saved Successfully!")

            else:
                st.warning("Please enter Player Name.")

        st.subheader("Fielding Performance Records")

        conn = get_connection()

        fielding = pd.read_sql_query("""
            SELECT player_name,
                   SUM(catches) AS catches,
                   SUM(run_outs) AS run_outs,
                   SUM(stumpings) AS stumpings,
                   SUM(direct_hits) AS direct_hits
            FROM cricket_fielding
            WHERE match_id = ?
            GROUP BY player_name
            ORDER BY catches DESC
        """, conn, params=(match_id,))

        conn.close()

        st.dataframe(fielding, use_container_width=True)

    else:
        st.info("No Cricket matches available. Add a Cricket match first.")



elif page == "Football Match Performance":

    st.title("Football Match Performance")
    st.caption("Record and Manage Football Player Statistics")

    conn = get_connection()

    matches = pd.read_sql_query(
        "SELECT id, match_name FROM matches WHERE sport = ?",
        conn,
        params=("Football",)
    )

    conn.close()

    if not matches.empty:

        match_options = {
            row["match_name"]: row["id"]
            for _, row in matches.iterrows()
        }

        selected_match = st.selectbox(
            "Select Football Match",
            list(match_options.keys())
        )

        match_id = match_options[selected_match]

        player_name = st.text_input("Player Name")

        position = st.selectbox(
            "Position",
            ["Goalkeeper", "Defender", "Midfielder", "Forward"]
        )

        col1, col2 = st.columns(2)

        with col1:
            minutes = st.number_input("Minutes Played", min_value=0, step=1)
            goals = st.number_input("Goals", min_value=0, step=1)
            assists = st.number_input("Assists", min_value=0, step=1)
            shots = st.number_input("Shots", min_value=0, step=1)
            shots_on_target = st.number_input(
                "Shots on Target", min_value=0, step=1
            )
            passes = st.number_input(
                "Passes Completed", min_value=0, step=1
            )

        with col2:
            pass_accuracy = st.number_input(
                "Pass Accuracy (%)", min_value=0.0,
                max_value=100.0, step=0.5
            )
            tackles = st.number_input("Tackles", min_value=0, step=1)
            interceptions = st.number_input(
                "Interceptions", min_value=0, step=1
            )
            saves = st.number_input("Saves", min_value=0, step=1)
            clean_sheets = st.number_input(
                "Clean Sheets", min_value=0, step=1
            )
            yellow_cards = st.number_input(
                "Yellow Cards", min_value=0, step=1
            )
            red_cards = st.number_input(
                "Red Cards", min_value=0, step=1
            )

        if st.button("Save Football Performance"):

            if player_name.strip():

                conn = get_connection()

                conn.execute("""
                    INSERT INTO football_performance (
                        match_id, player_name, position,
                        minutes_played, goals, assists, shots,
                        shots_on_target, passes_completed,
                        pass_accuracy, tackles, interceptions,
                        saves, clean_sheets, yellow_cards, red_cards
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    match_id, player_name.strip(), position,
                    minutes, goals, assists, shots,
                    shots_on_target, passes, pass_accuracy,
                    tackles, interceptions, saves,
                    clean_sheets, yellow_cards, red_cards
                ))

                conn.commit()
                conn.close()

                st.success("Football Performance Saved Successfully!")

            else:
                st.warning("Please enter Player Name.")

        st.subheader("Football Match Records")

        conn = get_connection()

        performance = pd.read_sql_query("""
            SELECT player_name, position, minutes_played,
                   goals, assists, shots, shots_on_target,
                   passes_completed, pass_accuracy,
                   tackles, interceptions, saves,
                   clean_sheets, yellow_cards, red_cards
            FROM football_performance
            WHERE match_id = ?
            ORDER BY goals DESC
        """, conn, params=(match_id,))

        conn.close()

        st.dataframe(performance, use_container_width=True)

    else:
        st.info("No Football matches available. Add a Football match first.")



elif page == "Football Match Performance":

    st.title("Football Match Performance")
    st.caption("Record and Manage Football Player Statistics")

    conn = get_connection()

    matches = pd.read_sql_query(
        "SELECT id, match_name FROM matches WHERE sport = ?",
        conn,
        params=("Football",)
    )

    conn.close()

    if not matches.empty:

        match_options = {
            row["match_name"]: row["id"]
            for _, row in matches.iterrows()
        }

        selected_match = st.selectbox(
            "Select Football Match",
            list(match_options.keys())
        )

        match_id = match_options[selected_match]

        player_name = st.text_input("Player Name")

        position = st.selectbox(
            "Position",
            ["Goalkeeper", "Defender", "Midfielder", "Forward"]
        )

        col1, col2 = st.columns(2)

        with col1:
            minutes = st.number_input("Minutes Played", min_value=0, step=1)
            goals = st.number_input("Goals", min_value=0, step=1)
            assists = st.number_input("Assists", min_value=0, step=1)
            shots = st.number_input("Shots", min_value=0, step=1)
            shots_on_target = st.number_input(
                "Shots on Target", min_value=0, step=1
            )
            passes = st.number_input(
                "Passes Completed", min_value=0, step=1
            )

        with col2:
            pass_accuracy = st.number_input(
                "Pass Accuracy (%)", min_value=0.0,
                max_value=100.0, step=0.5
            )
            tackles = st.number_input("Tackles", min_value=0, step=1)
            interceptions = st.number_input(
                "Interceptions", min_value=0, step=1
            )
            saves = st.number_input("Saves", min_value=0, step=1)
            clean_sheets = st.number_input(
                "Clean Sheets", min_value=0, step=1
            )
            yellow_cards = st.number_input(
                "Yellow Cards", min_value=0, step=1
            )
            red_cards = st.number_input(
                "Red Cards", min_value=0, step=1
            )

        if st.button("Save Football Performance"):

            if player_name.strip():

                conn = get_connection()

                conn.execute("""
                    INSERT INTO football_performance (
                        match_id, player_name, position,
                        minutes_played, goals, assists, shots,
                        shots_on_target, passes_completed,
                        pass_accuracy, tackles, interceptions,
                        saves, clean_sheets, yellow_cards, red_cards
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    match_id, player_name.strip(), position,
                    minutes, goals, assists, shots,
                    shots_on_target, passes, pass_accuracy,
                    tackles, interceptions, saves,
                    clean_sheets, yellow_cards, red_cards
                ))

                conn.commit()
                conn.close()

                st.success("Football Performance Saved Successfully!")

            else:
                st.warning("Please enter Player Name.")

        st.subheader("Football Match Records")

        conn = get_connection()

        performance = pd.read_sql_query("""
            SELECT player_name, position, minutes_played,
                   goals, assists, shots, shots_on_target,
                   passes_completed, pass_accuracy,
                   tackles, interceptions, saves,
                   clean_sheets, yellow_cards, red_cards
            FROM football_performance
            WHERE match_id = ?
            ORDER BY goals DESC
        """, conn, params=(match_id,))

        conn.close()

        st.dataframe(performance, use_container_width=True)

    else:
        st.info("No Football matches available. Add a Football match first.")



elif page == "Football Analytics":

    st.title("⚽ Football Team Analytics")
    st.caption("Team Performance Statistics")

    conn = get_connection()
    matches = conn.execute(
        "SELECT id, match_name, team_a, team_b FROM matches WHERE sport = ?",
        ("Football",)
    ).fetchall()
    conn.close()

    if matches:
        match_options = {
            f"{m[1]} | {m[2]} vs {m[3]}": m[0]
            for m in matches
        }

        selected_match = st.selectbox(
            "Select Football Match",
            list(match_options.keys())
        )

        match_id = match_options[selected_match]
        selected_row = next(m for m in matches if m[0] == match_id)
        teams = [selected_row[2], selected_row[3]]

        with st.form("football_team_analytics_form"):
            st.subheader("Team Match Statistics")

            team_name = st.selectbox("Select Team", teams)

            col1, col2 = st.columns(2)

            with col1:
                goals_scored = st.number_input("Goals Scored", min_value=0, step=1)
                goals_conceded = st.number_input("Goals Conceded", min_value=0, step=1)
                possession = st.number_input("Possession (%)", min_value=0.0, max_value=100.0)
                total_shots = st.number_input("Total Shots", min_value=0, step=1)
                shots_on_target = st.number_input("Shots on Target", min_value=0, step=1)

            with col2:
                corners = st.number_input("Corners", min_value=0, step=1)
                fouls = st.number_input("Fouls", min_value=0, step=1)
                yellow_cards = st.number_input("Yellow Cards", min_value=0, step=1)
                red_cards = st.number_input("Red Cards", min_value=0, step=1)

            submitted = st.form_submit_button("Save Team Statistics")

            if submitted:
                conn = get_connection()
                conn.execute("""
                    INSERT INTO football_team_stats (
                        match_id, team_name, goals_scored,
                        goals_conceded, possession, total_shots,
                        shots_on_target, corners, fouls,
                        yellow_cards, red_cards
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    match_id, team_name, goals_scored,
                    goals_conceded, possession, total_shots,
                    shots_on_target, corners, fouls,
                    yellow_cards, red_cards
                ))
                conn.commit()
                conn.close()

                st.success("Football Team Statistics Saved Successfully!")

        st.subheader("Saved Team Statistics")

        conn = get_connection()
        stats = pd.read_sql_query(
            "SELECT * FROM football_team_stats WHERE match_id = ?",
            conn,
            params=(match_id,)
        )
        conn.close()

        st.dataframe(stats, use_container_width=True)

    else:
        st.info("Please add a Football match in Match Management first.")



elif page == "Football Analytics":

    st.title("⚽ Football Team Analytics")
    st.caption("Team Performance Statistics")

    conn = get_connection()
    matches = conn.execute(
        "SELECT id, match_name, team_a, team_b FROM matches WHERE sport = ?",
        ("Football",)
    ).fetchall()
    conn.close()

    if matches:
        match_options = {
            f"{m[1]} | {m[2]} vs {m[3]}": m[0]
            for m in matches
        }

        selected_match = st.selectbox(
            "Select Football Match",
            list(match_options.keys())
        )

        match_id = match_options[selected_match]
        selected_row = next(m for m in matches if m[0] == match_id)
        teams = [selected_row[2], selected_row[3]]

        with st.form("football_team_analytics_form"):
            st.subheader("Team Match Statistics")

            team_name = st.selectbox("Select Team", teams)

            col1, col2 = st.columns(2)

            with col1:
                goals_scored = st.number_input("Goals Scored", min_value=0, step=1)
                goals_conceded = st.number_input("Goals Conceded", min_value=0, step=1)
                possession = st.number_input("Possession (%)", min_value=0.0, max_value=100.0)
                total_shots = st.number_input("Total Shots", min_value=0, step=1)
                shots_on_target = st.number_input("Shots on Target", min_value=0, step=1)

            with col2:
                corners = st.number_input("Corners", min_value=0, step=1)
                fouls = st.number_input("Fouls", min_value=0, step=1)
                yellow_cards = st.number_input("Yellow Cards", min_value=0, step=1)
                red_cards = st.number_input("Red Cards", min_value=0, step=1)

            submitted = st.form_submit_button("Save Team Statistics")

            if submitted:
                conn = get_connection()
                conn.execute("""
                    INSERT INTO football_team_stats (
                        match_id, team_name, goals_scored,
                        goals_conceded, possession, total_shots,
                        shots_on_target, corners, fouls,
                        yellow_cards, red_cards
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    match_id, team_name, goals_scored,
                    goals_conceded, possession, total_shots,
                    shots_on_target, corners, fouls,
                    yellow_cards, red_cards
                ))
                conn.commit()
                conn.close()

                st.success("Football Team Statistics Saved Successfully!")

        st.subheader("Saved Team Statistics")

        conn = get_connection()
        stats = pd.read_sql_query(
            "SELECT * FROM football_team_stats WHERE match_id = ?",
            conn,
            params=(match_id,)
        )
        conn.close()

        st.dataframe(stats, use_container_width=True)

    else:
        st.info("Please add a Football match in Match Management first.")



elif page == "League Standings":
    st.title("🏆 League Standings")
    st.write("Manage Cricket and Football League Points Tables.")

    sport = st.selectbox(
        "Select Sport",
        ["Cricket", "Football"]
    )

    conn = get_connection()

    standings = pd.read_sql_query(
        """
        SELECT team_name, matches_played, wins, losses,
               draws, points, goals_for, goals_against,
               goal_difference, net_run_rate
        FROM league_standings
        WHERE sport = ?
        ORDER BY points DESC, goal_difference DESC
        """,
        conn,
        params=(sport,)
    )

    conn.close()

    if standings.empty:
        st.info("No league standings available yet.")
    else:
        st.dataframe(
            standings,
            use_container_width=True,
            hide_index=True
        )

    st.subheader("➕ Add Team Standing")

    with st.form("add_league_standing"):
        team_name = st.text_input("Team Name")
        matches_played = st.number_input("Matches Played", min_value=0, step=1)
        wins = st.number_input("Wins", min_value=0, step=1)
        losses = st.number_input("Losses", min_value=0, step=1)
        draws = st.number_input("Draws", min_value=0, step=1)
        points = st.number_input("Points", min_value=0, step=1)

        goals_for = 0
        goals_against = 0
        net_run_rate = 0.0

        if sport == "Football":
            goals_for = st.number_input("Goals For", min_value=0, step=1)
            goals_against = st.number_input("Goals Against", min_value=0, step=1)
        else:
            net_run_rate = st.number_input("Net Run Rate", value=0.0, step=0.01)

        submitted = st.form_submit_button("Save Standing")

        if submitted:
            if not team_name.strip():
                st.error("Please enter a team name.")
            else:
                goal_difference = goals_for - goals_against

                conn = get_connection()
                conn.execute(
                    """
                    INSERT INTO league_standings
                    (sport, team_name, matches_played, wins, losses,
                     draws, points, goals_for, goals_against,
                     goal_difference, net_run_rate)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        sport, team_name.strip(), matches_played,
                        wins, losses, draws, points, goals_for,
                        goals_against, goal_difference, net_run_rate
                    )
                )
                conn.commit()
                conn.close()

                st.success("League Standing Saved Successfully!")
                st.rerun()


elif page == "League Standings":
    st.title("🏆 League Standings")
    st.write("Manage Cricket and Football League Points Tables.")

    sport = st.selectbox(
        "Select Sport",
        ["Cricket", "Football"]
    )

    conn = get_connection()

    standings = pd.read_sql_query(
        """
        SELECT team_name, matches_played, wins, losses,
               draws, points, goals_for, goals_against,
               goal_difference, net_run_rate
        FROM league_standings
        WHERE sport = ?
        ORDER BY points DESC, goal_difference DESC
        """,
        conn,
        params=(sport,)
    )

    conn.close()

    if standings.empty:
        st.info("No league standings available yet.")
    else:
        st.dataframe(
            standings,
            use_container_width=True,
            hide_index=True
        )

    st.subheader("➕ Add Team Standing")

    with st.form("add_league_standing"):
        team_name = st.text_input("Team Name")
        matches_played = st.number_input("Matches Played", min_value=0, step=1)
        wins = st.number_input("Wins", min_value=0, step=1)
        losses = st.number_input("Losses", min_value=0, step=1)
        draws = st.number_input("Draws", min_value=0, step=1)
        points = st.number_input("Points", min_value=0, step=1)

        goals_for = 0
        goals_against = 0
        net_run_rate = 0.0

        if sport == "Football":
            goals_for = st.number_input("Goals For", min_value=0, step=1)
            goals_against = st.number_input("Goals Against", min_value=0, step=1)
        else:
            net_run_rate = st.number_input("Net Run Rate", value=0.0, step=0.01)

        submitted = st.form_submit_button("Save Standing")

        if submitted:
            if not team_name.strip():
                st.error("Please enter a team name.")
            else:
                goal_difference = goals_for - goals_against

                conn = get_connection()
                conn.execute(
                    """
                    INSERT INTO league_standings
                    (sport, team_name, matches_played, wins, losses,
                     draws, points, goals_for, goals_against,
                     goal_difference, net_run_rate)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        sport, team_name.strip(), matches_played,
                        wins, losses, draws, points, goals_for,
                        goals_against, goal_difference, net_run_rate
                    )
                )
                conn.commit()
                conn.close()

                st.success("League Standing Saved Successfully!")
                st.rerun()


elif page == "League Standings":
    st.title("🏆 League Standings")
    st.write("Manage Cricket and Football League Points Tables.")

    sport = st.selectbox(
        "Select Sport",
        ["Cricket", "Football"]
    )

    conn = get_connection()

    standings = pd.read_sql_query(
        """
        SELECT team_name, matches_played, wins, losses,
               draws, points, goals_for, goals_against,
               goal_difference, net_run_rate
        FROM league_standings
        WHERE sport = ?
        ORDER BY points DESC, goal_difference DESC
        """,
        conn,
        params=(sport,)
    )

    conn.close()

    if standings.empty:
        st.info("No league standings available yet.")
    else:
        st.dataframe(
            standings,
            use_container_width=True,
            hide_index=True
        )

    st.subheader("➕ Add Team Standing")

    with st.form("add_league_standing"):
        team_name = st.text_input("Team Name")
        matches_played = st.number_input("Matches Played", min_value=0, step=1)
        wins = st.number_input("Wins", min_value=0, step=1)
        losses = st.number_input("Losses", min_value=0, step=1)
        draws = st.number_input("Draws", min_value=0, step=1)
        points = st.number_input("Points", min_value=0, step=1)

        goals_for = 0
        goals_against = 0
        net_run_rate = 0.0

        if sport == "Football":
            goals_for = st.number_input("Goals For", min_value=0, step=1)
            goals_against = st.number_input("Goals Against", min_value=0, step=1)
        else:
            net_run_rate = st.number_input("Net Run Rate", value=0.0, step=0.01)

        submitted = st.form_submit_button("Save Standing")

        if submitted:
            if not team_name.strip():
                st.error("Please enter a team name.")
            else:
                goal_difference = goals_for - goals_against

                conn = get_connection()
                conn.execute(
                    """
                    INSERT INTO league_standings
                    (sport, team_name, matches_played, wins, losses,
                     draws, points, goals_for, goals_against,
                     goal_difference, net_run_rate)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        sport, team_name.strip(), matches_played,

                        goals_against, goal_difference, net_run_rate
                    )
                )
                conn.commit()
                conn.close()

                st.success("League Standing Saved Successfully!")
                st.rerun()


elif page == "League Standings":
    st.title("🏆 League Standings")
    st.write("Manage Cricket and Football League Points Tables.")

    sport = st.selectbox(
        "Select Sport",
        ["Cricket", "Football"]
    )

    conn = get_connection()

    standings = pd.read_sql_query(
        """
        SELECT team_name, matches_played, wins, losses,
               draws, points, goals_for, goals_against,
               goal_difference, net_run_rate
        FROM league_standings
        WHERE sport = ?
        ORDER BY points DESC, goal_difference DESC
        """,
        conn,
        params=(sport,)
    )

    conn.close()

    if standings.empty:
        st.info("No league standings available yet.")
    else:
        st.dataframe(
            standings,
            use_container_width=True,
            hide_index=True
        )

    st.subheader("➕ Add Team Standing")

    with st.form("add_league_standing"):
        team_name = st.text_input("Team Name")
        matches_played = st.number_input("Matches Played", min_value=0, step=1)
        wins = st.number_input("Wins", min_value=0, step=1)
        losses = st.number_input("Losses", min_value=0, step=1)
        draws = st.number_input("Draws", min_value=0, step=1)
        points = st.number_input("Points", min_value=0, step=1)

        goals_for = 0
        goals_against = 0
        net_run_rate = 0.0

        if sport == "Football":
            goals_for = st.number_input("Goals For", min_value=0, step=1)
            goals_against = st.number_input("Goals Against", min_value=0, step=1)
        else:
            net_run_rate = st.number_input("Net Run Rate", value=0.0, step=0.01)

        submitted = st.form_submit_button("Save Standing")

        if submitted:
            if not team_name.strip():
                st.error("Please enter a team name.")
            else:
                goal_difference = goals_for - goals_against

                conn = get_connection()
                conn.execute(
                    """
                    INSERT INTO league_standings
                    (sport, team_name, matches_played, wins, losses,
                     draws, points, goals_for, goals_against,
                     goal_difference, net_run_rate)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        sport, team_name.strip(), matches_played,
                        wins, losses, draws, points, goals_for,
                        goals_against, goal_difference, net_run_rate
                    )
                )
                conn.commit()
                conn.close()

                st.success("League Standing Saved Successfully!")
                st.rerun()


elif page == "Player Rankings":
    st.title("🏅 Player Rankings")
    st.write("Cricket and Football Player Performance Rankings.")

    sport = st.selectbox(
        "Select Sport",
        ["Cricket", "Football"]
    )

    conn = get_connection()

    rankings = pd.read_sql_query(
        """
        SELECT player_name, team_name, matches_played,
               runs, wickets, goals, assists, rating
        FROM player_rankings
        WHERE sport = ?
        ORDER BY rating DESC
        """,
        conn,
        params=(sport,)
    )

    conn.close()

    if rankings.empty:
        st.info("No player rankings available yet.")
    else:
        st.dataframe(
            rankings,
            use_container_width=True,
            hide_index=True
        )

    st.subheader("➕ Add Player Ranking")

    with st.form("add_player_ranking"):
        player_name = st.text_input("Player Name")
        team_name = st.text_input("Team Name")
        matches_played = st.number_input(
            "Matches Played", min_value=0, step=1
        )

        runs = 0
        wickets = 0
        goals = 0
        assists = 0

        if sport == "Cricket":
            runs = st.number_input("Total Runs", min_value=0, step=1)
            wickets = st.number_input("Total Wickets", min_value=0, step=1)
        else:
            goals = st.number_input("Total Goals", min_value=0, step=1)
            assists = st.number_input("Total Assists", min_value=0, step=1)

        rating = st.number_input(
            "Player Rating (0-10)",
            min_value=0.0,
            max_value=10.0,
            value=0.0,
            step=0.1
        )

        submitted = st.form_submit_button("Save Player Ranking")

        if submitted:
            if not player_name.strip():
                st.error("Please enter player name.")
            else:
                conn = get_connection()

                conn.execute(
                    """
                    INSERT INTO player_rankings
                    (sport, player_name, team_name, matches_played,
                     runs, wickets, goals, assists, rating)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        sport, player_name.strip(), team_name.strip(),
                        matches_played, runs, wickets, goals,
                        assists, rating
                    )
                )

                conn.commit()
                conn.close()

                st.success("Player Ranking Saved Successfully!")
                st.rerun()


elif page == "Player Rankings":
    st.title("🏅 Player Rankings")
    st.write("Cricket and Football Player Performance Rankings.")

    sport = st.selectbox(
        "Select Sport",
        ["Cricket", "Football"]
    )

    conn = get_connection()

    rankings = pd.read_sql_query(
        """
        SELECT player_name, team_name, matches_played,
               runs, wickets, goals, assists, rating
        FROM player_rankings
        WHERE sport = ?
        ORDER BY rating DESC
        """,
        conn,
        params=(sport,)
    )

    conn.close()

    if rankings.empty:
        st.info("No player rankings available yet.")
    else:
        st.dataframe(
            rankings,
            use_container_width=True,
            hide_index=True
        )

    st.subheader("➕ Add Player Ranking")

    with st.form("add_player_ranking"):
        player_name = st.text_input("Player Name")
        team_name = st.text_input("Team Name")
        matches_played = st.number_input(
            "Matches Played", min_value=0, step=1
        )

        runs = 0
        wickets = 0
        goals = 0
        assists = 0

        if sport == "Cricket":
            runs = st.number_input("Total Runs", min_value=0, step=1)
            wickets = st.number_input("Total Wickets", min_value=0, step=1)
        else:
            goals = st.number_input("Total Goals", min_value=0, step=1)
            assists = st.number_input("Total Assists", min_value=0, step=1)

        rating = st.number_input(
            "Player Rating (0-10)",
            min_value=0.0,
            max_value=10.0,
            value=0.0,
            step=0.1
        )

        submitted = st.form_submit_button("Save Player Ranking")

        if submitted:
            if not player_name.strip():
                st.error("Please enter player name.")
            else:
                conn = get_connection()

                conn.execute(
                    """
                    INSERT INTO player_rankings
                    (sport, player_name, team_name, matches_played,
                     runs, wickets, goals, assists, rating)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        sport, player_name.strip(), team_name.strip(),
                        matches_played, runs, wickets, goals,
                        assists, rating
                    )
                )

                conn.commit()
                conn.close()

                st.success("Player Ranking Saved Successfully!")
                st.rerun()


elif page == "Player Rankings":
    st.title("🏅 Player Rankings")
    st.write("Cricket and Football Player Performance Rankings.")

    sport = st.selectbox(
        "Select Sport",
        ["Cricket", "Football"]
    )

    conn = get_connection()

    rankings = pd.read_sql_query(
        """
        SELECT player_name, team_name, matches_played,
               runs, wickets, goals, assists, rating
        FROM player_rankings
        WHERE sport = ?
        ORDER BY rating DESC
        """,
        conn,
        params=(sport,)
    )

    conn.close()

    if rankings.empty:
        st.info("No player rankings available yet.")
    else:
        st.dataframe(
            rankings,
            use_container_width=True,
            hide_index=True
        )

    st.subheader("➕ Add Player Ranking")

    with st.form("add_player_ranking"):
        player_name = st.text_input("Player Name")
        team_name = st.text_input("Team Name")
        matches_played = st.number_input(
            "Matches Played", min_value=0, step=1
        )

        runs = 0
        wickets = 0
        goals = 0
        assists = 0

        if sport == "Cricket":
            runs = st.number_input("Total Runs", min_value=0, step=1)
            wickets = st.number_input("Total Wickets", min_value=0, step=1)
        else:
            goals = st.number_input("Total Goals", min_value=0, step=1)
            assists = st.number_input("Total Assists", min_value=0, step=1)

        rating = st.number_input(
            "Player Rating (0-10)",
            min_value=0.0,
            max_value=10.0,
            value=0.0,
            step=0.1
        )

        submitted = st.form_submit_button("Save Player Ranking")

        if submitted:
            if not player_name.strip():
                st.error("Please enter player name.")
            else:
                conn = get_connection()

                conn.execute(
                    """
                    INSERT INTO player_rankings
                    (sport, player_name, team_name, matches_played,
                     runs, wickets, goals, assists, rating)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        sport, player_name.strip(), team_name.strip(),
                        matches_played, runs, wickets, goals,
                        assists, rating
                    )
                )

                conn.commit()
                conn.close()

                st.success("Player Ranking Saved Successfully!")
                st.rerun()


elif page == "PDF & Excel Reports":
    st.title("📊 PDF & Excel Reports")
    st.write("Export Cricket and Football records.")

    sport = st.selectbox(
        "Select Sport",
        ["Cricket", "Football"]
    )

    conn = get_connection()

    if sport == "Cricket":
        tables = [
            "matches",
            "cricket_innings",
            "cricket_batting",
            "cricket_bowling",
            "cricket_fielding"
        ]
    else:
        tables = [
            "matches",
            "football_performance",
            "football_team_stats"
        ]

    report_data = {}

    for table in tables:
        try:
            if table == "matches":
                df = pd.read_sql_query(
                    "SELECT * FROM matches WHERE sport = ?",
                    conn,
                    params=(sport,)
                )
            else:
                df = pd.read_sql_query(
                    f"SELECT * FROM {table}",
                    conn
                )

            report_data[table] = df

        except Exception as e:
            st.warning(f"Could not load {table}: {e}")

    conn.close()

    st.subheader("📋 Available Reports")

    for table, df in report_data.items():
        st.write(f"**{table}** — {len(df)} records")
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    if report_data:
        import io

        excel_buffer = io.BytesIO()

        with pd.ExcelWriter(
            excel_buffer,
            engine="openpyxl"
        ) as writer:
            for table, df in report_data.items():
                df.to_excel(
                    writer,
                    sheet_name=table[:31],
                    index=False
                )

        st.download_button(
            "📥 Download Excel Report",
            data=excel_buffer.getvalue(),
            file_name=f"{sport}_Sports_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        st.info("Excel report is ready for download.")
    else:
        st.info("No report data available.")



elif page == "Database Management":
    import tempfile
    from datetime import datetime

    st.title("🗄️ Database Management")
    st.write("Manage database backup and database information.")

    # Cloud-safe temporary backup folder
    BACKUP_DIR = os.path.join(
        tempfile.gettempdir(),
        "SportsLeagueBackups"
    )
    os.makedirs(BACKUP_DIR, exist_ok=True)

    if os.path.exists(DB_PATH):
        st.success("Database Connected Successfully!")

        db_size = os.path.getsize(DB_PATH) / 1024

        col1, col2 = st.columns(2)
        col1.metric("Database Size", f"{db_size:.2f} KB")

        conn = get_connection()
        table_list = pd.read_sql_query(
            "SELECT name FROM sqlite_master WHERE type='table'",
            conn
        )
        conn.close()

        col2.metric("Total Tables", len(table_list))

        st.subheader("📋 Database Tables")
        st.dataframe(
            table_list,
            width="stretch",
            hide_index=True
        )

        st.divider()
        st.subheader("💾 Create Database Backup")

        if st.button("Create Backup"):
            backup_name = (
                "sports_league_backup_"
                + datetime.now().strftime("%Y%m%d_%H%M%S")
                + ".db"
            )

            backup_path = os.path.join(
                BACKUP_DIR,
                backup_name
            )

            try:
                source = sqlite3.connect(DB_PATH)
                backup = sqlite3.connect(backup_path)

                source.backup(backup)

                backup.close()
                source.close()

                conn = get_connection()
                conn.execute(
                    """
                    INSERT INTO database_backups
                    (backup_name, backup_path, status)
                    VALUES (?, ?, ?)
                    """,
                    (backup_name, backup_path, "Completed")
                )
                conn.commit()
                conn.close()

                st.success("Database Backup Created Successfully!")
                st.rerun()

            except Exception as e:
                st.error(f"Backup failed: {e}")

        st.divider()
        st.subheader("📂 Backup History")

        conn = get_connection()
        backups = pd.read_sql_query(
            """
            SELECT id, backup_name, backup_path, created_at, status
            FROM database_backups
            ORDER BY id DESC
            """,
            conn
        )
        conn.close()

        if backups.empty:
            st.info("No backups available.")
        else:
            st.dataframe(
                backups.drop(columns=["backup_path"]),
                width="stretch",
                hide_index=True
            )

            latest = backups.iloc[0]
            latest_path = latest["backup_path"]

            if os.path.isfile(latest_path):
                with open(latest_path, "rb") as f:
                    st.download_button(
                        "📥 Download Latest Backup",
                        data=f.read(),
                        file_name=latest["backup_name"],
                        mime="application/octet-stream"
                    )
            else:
                st.info("Create a new backup to download it.")

    else:
        st.error("Database file not found!")

# OTHER MODULES
else:
    st.header(page)
    st.info("This module will be developed in the next steps.")
    st.write("Your Sports League System is ready for module development.")
