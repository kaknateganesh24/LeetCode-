SELECT p.product_id,ROUND(ifnull(sum(us.units*p.price)/sum(us.units),0),2) as average_price
FROM Prices p
LEFT JOIN UnitsSold us
ON p.product_id=us.product_id
and us.purchase_date between p.start_date and p.end_date
GROUP BY p.product_id;
