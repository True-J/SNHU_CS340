# SNHU_CS340
### How do you write programs that are maintainable, readable, and adaptable? Especially consider your work on the CRUD Python module from Project One, which you used to connect the dashboard widgets to the database in Project Two. 

It can feel tempting to use all of the features of a programming language to make code shorter, but that
only makes code harder to maintain. Like with code golf, the lines may be short, but they are almost never readable.

Keeping things clear makes them maintainable. Modern Compilers are so good that often, clean code that is longer
is actually faster than shorter code. You can almost never "out code" the compiler's prediction engine. So you are
often losing nothing by having longer, more maintainable, well commented code.

For me, I try to follow 2 principles.
K.I.S.S. - Keep It Simple Stupid!
and
Everything should do exactly 1 thing and 1 thing only. As soon as a function does 2 things, it is too complex.

Personally, I use SonarLint, which has massively included my code and it's complexity.

### What were the advantages of working in this way? 

Code becomes easier to maintain in the future. I have said on many occasions that the worst coder I have ever worked with is me from 1 year ago.
However, after starting to use SonarLint and other similar technologies, my code has actually started to become much cleaner and easier to jump back in to work with.

### How else could you use this CRUD Python module in the future?

Because CRUD is a standard framework, it becomes much easier to implement into other projects.
The goal should be to remove specific data, and replace it with general code.
In this class, my early work used a hard coded username, password, host, port, and database. But by making those variables the code becomes usable in other projects.

### How do you approach a problem as a computer scientist? 

I always start by breaking the problem down into broad steps and then get smaller and smaller until I can work out how to solve the problem at hand.

## Consider how you approached the database or dashboard requirements that Grazioso Salvare requested. 

### How did your approach to this project differ from previous assignments in other courses? 

Early on, in classes like Intro to Scripting, I built code that wasn't as maintainable. 
My code didn't really utilize any real structures and couldn't be applied outside of the game I was coding.
I feel that now, I am trying to think about how my code could be used in situations outside of the project at hand.
This way, it keeps code easy to understand, since we are not locked in to the specifics of the project.
Then later, we add code in that contains the specifics. In this case, I wrote the CRUD program for a general MongoDB connection, but the jupyter notebook contained the sepcifics since it also contained the analaysis code.

### What techniques or strategies would you use in the future to create databases to meet other client requests?

I think I would write a program that makes he HTML document for me, so that I can use much easier to read commands for python, rather than use the HTML library.
This would let me say something as simple as document.Table(...) and have it immediately build a table in a library I built myself.
Right now, the jupyter notebook contains the code for the website, which I don't think follows the "Everything does 1 thing" principle.

###
What do computer scientists do, and why does it matter? How would your work on this type of project help a company, like Grazioso Salvare, to do their work better?
