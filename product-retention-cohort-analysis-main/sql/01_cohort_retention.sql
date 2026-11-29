-- Cohort retention by signup week (Week 0, Week 1, Week 2...)
-- Assumes:
--   users(user_id, signup_date)
--   events(user_id, event_date, event_type)

WITH base AS (
  SELECT
    u.user_id,
    date(u.signup_date) AS signup_date,
    date(e.event_date)  AS event_date
  FROM users u
  JOIN events e
    ON e.user_id = u.user_id
  WHERE date(e.event_date) >= date(u.signup_date)
),
cohort AS (
  SELECT
    date(signup_date, '-' || ((strftime('%w', signup_date) + 6) % 7) || ' days') AS signup_week,
    CAST( (julianday(event_date) - julianday(signup_date)) / 7 AS INTEGER ) AS week_number,
    user_id
  FROM base
),
cohort_sizes AS (
  SELECT
    signup_week,
    COUNT(DISTINCT user_id) AS cohort_users
  FROM cohort
  GROUP BY signup_week
),
active_users AS (
  SELECT
    signup_week,
    week_number,
    COUNT(DISTINCT user_id) AS active_users
  FROM cohort
  GROUP BY signup_week, week_number
)
SELECT
  a.signup_week,
  a.week_number,
  s.cohort_users,
  a.active_users,
  ROUND(1.0 * a.active_users / s.cohort_users, 4) AS retention_rate
FROM active_users a
JOIN cohort_sizes s USING (signup_week)
WHERE a.week_number BETWEEN 0 AND 12
ORDER BY a.signup_week, a.week_number;
