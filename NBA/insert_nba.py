import sqlite3

conn = sqlite3.connect("nba.db")
cursor = conn.cursor()
insert_query = """
INSERT INTO nba (team_name, city, conference, championships_won)
VALUES ('Atlanta Hawks', 'Atlanta', 'East', 1),
('Boston Celtics', 'Boston', 'East', 17),
('Brooklyn Nets', 'Brooklyn', 'East', 0),
('Charlotte Hornets', 'Charlotte', 'East', 0),
('Chicago Bulls', 'Chicago', 'East', 6),
('Cleveland Cavaliers', 'Cleveland', 'East', 1),
('Detroit Pistons', 'Detroit', 'East', 3),
('Indiana Pacers', 'Indianapolis', 'East', 0),
('Miami Heat', 'Miami', 'East', 3),
('Milwaukee Bucks', 'Milwaukee', 'East', 2),
('New York Knicks', 'New York', 'East', 2),
('Orlando Magic', 'Orlando', 'East', 0),
('Philadelphia 76ers', 'Philadelphia', 'East', 3),
('Toronto Raptors', 'Toronto', 'East', 1),
('Washington Wizards', 'Washington', 'East', 1),

('Dallas Mavericks', 'Dallas', 'West', 1),
('Denver Nuggets', 'Denver', 'West', 1),
('Golden State Warriors', 'San Francisco', 'West', 7),
('Houston Rockets', 'Houston', 'West', 2),
('Los Angeles Clippers', 'Los Angeles', 'West', 0),
('Los Angeles Lakers', 'Los Angeles', 'West', 17),
('Memphis Grizzlies', 'Memphis', 'West', 0),
('Minnesota Timberwolves', 'Minneapolis', 'West', 0),
('New Orleans Pelicans', 'New Orleans', 'West', 0),
('Oklahoma City Thunder', 'Oklahoma City', 'West', 1),
('Phoenix Suns', 'Phoenix', 'West', 0),
('Portland Trail Blazers', 'Portland', 'West', 1),
('Sacramento Kings', 'Sacramento', 'West', 1),
('San Antonio Spurs', 'San Antonio', 'West', 5),
('Utah Jazz', 'Salt Lake City', 'West', 0);
"""

cursor.execute(insert_query)
conn.commit()
conn.close()