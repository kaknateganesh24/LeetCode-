SELECT author_id as id
FROM Views
where author_id=viewer_id
group by id 
order by id asc
