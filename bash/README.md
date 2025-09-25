This is a shell script to get the Scheme Name and Asset Value fields only and saves them in a tsv file

As I am a beginner in bash scripting, I took the help of ChatGPT to write this code.

I tried to understand most of the code, where we download the file. Split it by new line, initialize the arrays, loop through the lines and get the required fields using awk and then save them in a tsv file.

I did research on why to use ```.tsv``` file, it is because it is easier to read and import in excel or google sheets.

It also has smaller size and does not have any hierarchy.

The CONS is that it is not human readable as compared to JSON.

Most of the modern applications support JSON so it is better to use JSON in that case.