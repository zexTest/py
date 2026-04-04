using System;
using System.Collections.Generic;
using Microsoft.AspNetCore.Mvc;

namespace ccpractical.Controllers
{[Route("api/[controller]")]
  public class HelloController : Controller
    { // 1. Largest of 3 numbers
        [HttpGet("max")]
        public string Max()
        {int a = 10, b = 25, c = 15;
         return $"Largest = {Math.Max(a, Math.Max(b, c))}";}

        // 2. Celsius → Fahrenheit
        [HttpGet("c_to_f")]
        public string CtoF()
        {int c = 30;
         return $"Fahrenheit = {(c * 9 / 5.0) + 32}"; }
               

        // 3. Fahrenheit → Celsius
        [HttpGet("f_to_c")]
        public string FtoC()
        {int f = 86;
         return $"Celsius = {(f - 32) * 5 / 9.0}";}
        
            

        // 4. Add Employee
        [Route("api/[controller]")]
    [ApiController]
        static List<string> employees = new List<string>();

        // Example: /api/employee/add?name=John
        [HttpGet("add")]
        public string Add(string name)
        {
            employees.Add(name);
            return "Employee Added: " + name;
        }

        // Example: /api/employee/show
        [HttpGet("show")]
        public string Show()
        {
            return string.Join(", ", employees);
        }
  


        // 6. Square & Cube
        [HttpGet("power")]
        public string Power()
        {int n = 4;
            return $"Square = {n*n}, Cube = {n*n*n}";}
        
        // 7. Multiplication Table
        [HttpGet("table")]
        public string Table()
        {int n = 5;
            string result = "";
            for(int i=1;i<=10;i++)
                result += $"{n} x {i} = {n*i}, ";
            return result;}  
        
        // 8. Prime
        [HttpGet("prime")]
        public string Prime()
        {  int n = 7;
            for(int i=2;i<n;i++)
                if(n%i==0) return "Not Prime";
            return "Prime";}        
        
        // 9. Odd / Even
        [HttpGet("oddeven")]
        public string OddEven()
        { int n = 10;
            return n%2==0 ? "Even" : "Odd";}
                   
        // 10. Factorial
        [HttpGet("fact")]
        public string Fact()
        {int n = 5, f = 1;
            for(int i=1;i<=n;i++) f*=i;
            return $"Factorial = {f}";}
                  
        // 11. Addition
        [HttpGet("add2")]
        public string Add2()
        {int a = 4, b = 6;
            return $"Sum = {a+b}";}
        
      }}
      #java
#cube :
import javax.jws.WebService;
import javax.jws.WebMethod;

@WebService
public class MathService {

    @WebMethod
    public int square(int n) {
        return n * n;
    }

    @WebMethod
    public int cube(int n) {
        return n * n * n;
    }
}

<dependency>
    <groupId>jakarta.xml.ws</groupId>
    <artifactId>jakarta.xml.ws-api</artifactId>
    <version>2.3.3</version>
</dependency>

<dependency>
    <groupId>com.sun.xml.ws</groupId>
    <artifactId>jaxws-rt</artifactId>
    <version>2.3.3</version>
</dependency>

 import jakarta.jws.WebService;
import jakarta.jws.WebMethod;


#CONSUMING A .NET WS
import requests
url = "https://localhost:5001/api/hello/c_to_f/30"
response = requests.get(url, verify=False)
print(response.text)
