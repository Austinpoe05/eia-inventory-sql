SELECT
    DATE(curr.week_date) AS Date,
    curr.crude_oil_stocks AS crude_this_week,
    prev.crude_oil_stocks AS crude_last_week,
    curr.crude_oil_stocks - prev.crude_oil_stocks AS crude_change,
    curr.gasoline_stocks AS gasoline_this_week,
    prev.gasoline_stocks AS gasoline_last_week,
    curr.gasoline_stocks - prev.gasoline_stocks AS gasoline_change,
    curr.distillate_stocks AS distillate_this_week,
    prev.distillate_stocks AS distillate_last_week,
    curr.distillate_stocks - prev.distillate_stocks AS distillate_change,
    curr.refinery_utilization,
    CASE
        WHEN (curr.crude_oil_stocks - prev.crude_oil_stocks) < 0
             AND (curr.gasoline_stocks - prev.gasoline_stocks) > 0
             AND (curr.distillate_stocks - prev.distillate_stocks) > 0
             AND curr.refinery_utilization > (89.9 + 4.6)
        THEN 'Heavy refinery run'
        WHEN (curr.crude_oil_stocks - prev.crude_oil_stocks) > 0
             AND (curr.gasoline_stocks - prev.gasoline_stocks) < 0
             AND (curr.distillate_stocks - prev.distillate_stocks) < 0
             AND curr.refinery_utilization < (89.9 - 4.6)
        THEN 'Weak refinery run'
        ELSE 'Normal'
    END AS refinery_signal
FROM petroleum_stocks curr
JOIN petroleum_stocks prev
    ON DATE(curr.week_date) = DATE(prev.week_date, '+7 days')
ORDER BY curr.week_date DESC;