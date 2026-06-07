with latest_reviews as (
    select
        r.review_id,
        r.order_id,
        r.product_id,
        r.customer_id,
        r.rating as review_score,
        r.review_title,
        r.review_text,
        r.review_date,
        r.is_verified as review_is_verified,
        r.helpful_votes,
        row_number() over (
            partition by r.order_id
            order by r.review_date desc nulls last, r.review_id desc
        ) as review_rank
    from ecommerce.reviews as r
),

customer_spend_rank as (
    select
        o.customer_id,
        sum(o.total_amount) as customer_lifetime_order_value,
        dense_rank() over (
            order by sum(o.total_amount) desc
        ) as customer_spend_rank
    from ecommerce.orders as o
    group by o.customer_id
),

seller_revenue as (
    select
        o.seller_id,
        sum(o.total_amount) as seller_total_revenue,
        count(*) as seller_order_count
    from ecommerce.orders as o
    group by o.seller_id
),

seller_review_scores as (
    select
        o.seller_id,
        avg(r.rating) as seller_avg_review_score
    from ecommerce.orders as o
    left join ecommerce.reviews as r
        on r.order_id = o.order_id
    group by o.seller_id
),

category_return_rates as (
    select
        p.category,
        avg(case when o.is_returned then 1.0 else 0.0 end) as category_return_rate
    from ecommerce.orders as o
    inner join ecommerce.products as p
        on p.product_id = o.product_id
    group by p.category
)

select
    o.order_id,
    o.order_date,
    o.delivery_date,
    o.status as order_status,
    o.quantity,
    o.unit_price,
    o.discount_pct,
    o.total_amount,
    o.shipping_cost,
    o.payment_method,
    o.is_returned,

    c.customer_id,
    c.first_name as customer_first_name,
    c.last_name as customer_last_name,
    c.email as customer_email,
    c.phone as customer_phone,
    c.country as customer_country,
    c.city as customer_city,
    c.joined_date as customer_joined_date,
    c.total_orders as customer_profile_total_orders,
    c.total_spent as customer_profile_total_spent,
    c.segment as customer_segment,
    c.is_active as customer_is_active,
    csr.customer_lifetime_order_value,
    csr.customer_spend_rank,

    p.product_id,
    p.product_name,
    p.category as product_category,
    p.price as product_price,
    p.cost as product_cost,
    p.stock_qty as product_stock_qty,
    p.rating as product_rating,
    p.review_count as product_review_count,
    p.is_active as product_is_active,
    p.listed_date as product_listed_date,
    crr.category_return_rate,

    s.seller_id,
    s.store_name as seller_store_name,
    s.owner_name as seller_owner_name,
    s.email as seller_email,
    s.country as seller_country,
    s.category as seller_category,
    s.rating as seller_rating,
    s.total_sales as seller_profile_total_sales,
    s.joined_date as seller_joined_date,
    s.is_verified as seller_is_verified,
    s.commission_rate as seller_commission_rate,
    sr.seller_total_revenue,
    sr.seller_order_count,
    srs.seller_avg_review_score,

    lr.review_id,
    lr.review_score,
    lr.review_title,
    lr.review_text,
    lr.review_date,
    lr.review_is_verified,
    lr.helpful_votes
from ecommerce.orders as o
inner join ecommerce.customers as c
    on c.customer_id = o.customer_id
inner join ecommerce.products as p
    on p.product_id = o.product_id
inner join ecommerce.sellers as s
    on s.seller_id = o.seller_id
left join latest_reviews as lr
    on lr.order_id = o.order_id
    and lr.review_rank = 1
left join customer_spend_rank as csr
    on csr.customer_id = o.customer_id
left join seller_revenue as sr
    on sr.seller_id = o.seller_id
left join seller_review_scores as srs
    on srs.seller_id = o.seller_id
left join category_return_rates as crr
    on crr.category = p.category
order by o.order_id;
