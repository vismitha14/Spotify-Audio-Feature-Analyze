-- Top 10 popular songs
SELECT track_name, artist_name, popularity
FROM spotify_data
ORDER BY popularity DESC
LIMIT 10;

-- Average energy by artist
SELECT artist_name, AVG(energy) AS avg_energy
FROM spotify_data
GROUP BY artist_name
ORDER BY avg_energy DESC;
