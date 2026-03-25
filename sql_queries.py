# SQL QUERIES FILE
# DROP TABLES
drop_table_queries = [
"DROP TABLE IF EXISTS staging_events;",
"DROP TABLE IF EXISTS staging_songs;",
"DROP TABLE IF EXISTS songplays;",
"DROP TABLE IF EXISTS users;",
"DROP TABLE IF EXISTS songs;",
"DROP TABLE IF EXISTS artists;",
"DROP TABLE IF EXISTS time;"
]

# CREATE TABLES
create_table_queries = [
"""CREATE TABLE staging_events (
    artist TEXT,
    auth TEXT,
    firstName TEXT,
    gender TEXT,
    itemInSession INT,
    lastName TEXT,
    length FLOAT,
    level TEXT,
    location TEXT,
    method TEXT,
    page TEXT,
    registration FLOAT,
    sessionId INT,
    song TEXT,
    status INT,
    ts BIGINT,
    userAgent TEXT,
    userId INT
);""",

"""CREATE TABLE staging_songs (
    num_songs INT,
    artist_id TEXT,
    artist_latitude FLOAT,
    artist_longitude FLOAT,
    artist_location TEXT,
    artist_name TEXT,
    song_id TEXT,
    title TEXT,
    duration FLOAT,
    year INT
);"""
]
