#LARGEST OF 3 nos
from flask import Flask
app = Flask(__name__)
@app.route("/max")
def max3():
    a, b, c = 10, 25, 15
    return f"Largest = {max(a,b,c)}"
if __name__ == "__main__":
    app.run(debug=True)





#Temperature C to F
from flask import Flask
app = Flask(__name__)
@app.route("/temp")
def temp():
     c=30
     return f"Farheneit={(c*9/5)+32}"
if __name__ == "__main__":
    app.run(debug=True)



#Temperature F to C
from flask import Flask
app = Flask(__name__)
app.route("/temp")
def temp():
     c=30
     return f"Celcius={(f-32)*5/9}"
if __name__ == "__main__":
    app.run(debug=True)


#Employee addition
from flask import Flask
app=Flask(__name__)
employees=[]
@app.route("/add")
def add():
     employees.append("John")
     return"Employee Added"
@app.route("/show")
def show():
     return str(employees)
if __name__="__main__":
     app.run(debug=True)

    

#Square and Cube
from flask import Flask
app = Flask(__name__)
@app.route("/power")
def power():
     n=4
     return f"Square={n*N},Cube={n*n*n}"
if __name__ == "__main__":
    app.run(debug=True)


#Table of a number
from flask import Flask
app = Flask(__name__)
@app.route("/table")
def table():
     n=5
     return str([n*i for i in range(1,11)])
if __name__ == "__main__":
    app.run(debug=True)


#Prime No
from flask import Flask
app = Flask(__name__)
@app.route("/prime")
def prime():
     n=7
     return "Prime" if n>1 and all(n%i for i in range(2,n)) else "Not Prime"
if __name__ == "__main__":
    app.run(debug=True)


#Odd/Even
from flask import Flask
app = Flask(__name__)
@app.route("/oddeve")
def oddeve():
     n=10
     return "Even" if n%2==0 else "Odd"
if __name__ == "__main__":
    app.run(debug=True)



#Factorial
from flask import Flask
app = Flask(__name__)
@app.route("/fact")
def fact():
     n=5
     f=1
     for i in range(1+n+1):f*=i
     return str(f)
if __name__ == "__main__":
    app.run(debug=True)




#ADDition
from flask import Flask
app = Flask(__name__)
@app.route("/add")
def add():
     a,b=6,10
     return f"Sum={a+b}"
if __name__ == "__main__":
    app.run(debug=True)
    






#Consuming a python ws
using System;
using System.Net.Http;
using System.Threading.Tasks;

namespace prac9
{
    class Program
    {
        static async Task Main()
        {
            using var client = new HttpClient();

            // 1. Call ADD employee service
            var response1 = await client.GetAsync("http://127.0.0.1:5000/add");
            var content1 = await response1.Content.ReadAsStringAsync();

            Console.WriteLine("Add Employee Response:");
            Console.WriteLine(content1);

            // 2. Call SHOW employee service
            var response2 = await client.GetAsync("http://127.0.0.1:5000/show");
            var content2 = await response2.Content.ReadAsStringAsync();

            Console.WriteLine("\nEmployee List:");
            Console.WriteLine(content2);
        }
    }
}