This code fetches a given query from the OLX and shows the result in tabular format.

Why selenium?
- Cuz I tried using request but I was getting ```443``` error, I believe it was blocking me to fetch.

How I found the results?
- I went to the website searched the price of one of the items, found that a whole HTML is being sent so tried calling it on the Postman, it worked there but not on the python code.

I visit the website, it is a dynamic searching website we have to enter ```q-{query}``` to search a particular object or item.


I find the elements based on the data-aut-id and then append it in the list and then I render it.