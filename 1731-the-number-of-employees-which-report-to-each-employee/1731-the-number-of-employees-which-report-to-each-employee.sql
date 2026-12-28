SELECT m.employee_id,m.name,count(n.employee_id) as reports_count,round(avg(n.age)) as average_age
FROM Employees m 
inner join Employees n 
on m.employee_id=n.reports_to
GROUP BY m.employee_id,m.name
order by m.employee_id