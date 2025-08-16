-- Количество уникальных клиентов за день
CREATE VIEW unique_client_for_day AS
select order_date, customer_id, COUNT(DISTINCT customer_id) 
from orders
GROUP BY orders.order_date, orders.customer_id;

-- Общую сумма всех заказов за день
CREATE VIEW summa_orders_for_day AS
SELECT
    order_date,
    SUM(total_amount) AS total_sales
FROM
    orders
GROUP BY
    order_date
ORDER BY
    order_date;


UPDATE orders
SET total_amount = 100.00
WHERE id = 9;

-- Средний чек на одного клиента за день
CREATE VIEW avg_check_for_client AS
SELECT
    order_date,
    customer_id,
    AVG(total_amount) AS check_avg
FROM
    orders
GROUP BY
    order_date,
    customer_id
ORDER BY
    order_date,
    customer_id;

-- отчет Топ-3 продукта по продажам за последний месяц, который содержит
CREATE VIEW top_product_for_month AS
SELECT
    p.product_id,
    SUM(s.total_amount) AS total_quantity
FROM
    orders s
JOIN
    order_items p ON s.id = p.order_id
WHERE
    s.order_date >= date_trunc('month', current_date - interval '1 month')
    AND s.order_date < date_trunc('month', current_date)
GROUP BY
    p.product_id
ORDER BY
    total_quantity DESC
LIMIT 3;

-- отчет по среднему количество заказов на клиента за последние 3 месяца
CREATE VIEW avg_orders_last_three_month AS
SELECT
    customer_orders.customer_id, AVG(order_count) AS average_orders_customer
FROM (
    SELECT
        customer_id,
        COUNT(id) AS order_count
    FROM
        orders
    WHERE
        order_date >= CURRENT_DATE - INTERVAL '3 months'
    GROUP BY
        customer_id
) AS customer_orders
GROUP BY customer_orders.customer_id;
