def generate_code(instruction):
    instruction = instruction.lower()
    if "print" in instruction or "hello" in instruction:
        return {
            "Py": "print('hello,world')",
            "JS": "console.log('hello,world');",
            "J": (
                "public class a{\n"
                "    p s v m(String[] args){\n"  
                "        S.o.pln(\"hello,world!\");\n"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "int main(){\n"
                "    std::cout << 'hello,world!' << std::end;\n"
                "    return 0;\n"
                "}"),
            "Ruby": "puts 'hello,world!'"}
    elif "add" in instruction or "sum" in instruction:
        return {
            "Py": "a = 5\n"
                  "b = 3\n"
            "print('sum:', a + b)\n",
            "JS": "let a = 5;\n"
            "          b = 3;\n"
            "          console.log('sum:', a + b);",
            "J": (
                "public class a{\n"
                "    p s v m(String[] args){\n"
                "        int a = 5;\n"
                "        int b = 3;\n"
                "        S.o.pln(\"Sum: \" + (a + b));\n"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "int main(){\n"
                "    int a=5;\n"
                "    int b=3;\n"
                "    std::cout << sum: <<(a + b)<<std::endl;\n"
                "    return 0;\n"
                "}"),
            "Ruby": 
            "a = 5\n"
            "b = 3\n"
            "puts 'sum: '+(a + b).to_s"}
    elif "factorial" in instruction:
        return {
            "Py": "def f(n):\n"
            "      return 1 if n == 0\n"
            "      else n * f(n-1)\n"
            "       print(f(5))",
            "JS": "function f(n){\n"
            "      return n === 0 ? 1 : n * f(n - 1);}\n"
            "      console.log(f(5));",
            "J": (
                "public class F{\n"
                "    public static int f(int n){\n"
                "        if (n == 0) return 1;\n"
                "        else return n * f(n - 1);\n"
                "    }"
                "    p s v m(String[] args){\n"
                "        S.o.pln(f(5));"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "int f(int n){\n"
                "    return n == 0 ? 1:n*f(n - 1);\n"
                "}int main(){\n"
                "    std::cout <<f(5)<< std::endl;\n"
                "    return 0;\n"
                "}"),
            "Ruby": "def f(n)\n"
            "       n==0 ? 1:n*f(n - 1)\n"
            "       end\n"
            "       puts f(5)"}
    elif "subtract" in instruction or "difference" in instruction:
        return {
            "Py": "a = 10;\n"
            "      b = 4;\n"
            "      print('sub:', a - b)",
            "JS": "let a = 10;\n"
            "          b = 4;\n"
            "          console.log('sub:', a - b);",
            "J": (
                "public class s{\n"
                "    p s v m(String[] args){\n"
                "        int a = 10\n"
                        "int b = 4;\n"
                "        S.o.pln(\"Sub: \" + (a - b));"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "int main(){\n"
                "    int a = 10;\n"
                "        b = 4;\n"
                "    std::cout << \"sub: \" << (a - b) << std::endl;"
                "    return 0;\n"
                "}"),
            "Ruby": "a = 10\n"
            "        b = 4\n"
            "       puts 'Sub: ' + (a - b).to_s"}
    elif "swap" in instruction and "number" in instruction:
        return {
            "Py":(
                "m=int(input('give 1st number:'))\n"
                "n=int(input('give 2nd number:'))\n"
                "m,n = n,m;\n"
                "print('after swap: m=',m,n=',n)"),
            "JS":(
                "var a=parseInt(prompt('give 1st number:'));\n"
                "var b=parseInt(prompt('give 2nd number:'));\n"
                "[a,b]=[b,a];\n"
                "console.log(`after swap:a = ${a},b = ${b}`);"),
            "J": (
                "import java.util.*;\n"
                "public class a{\n"
                "    p s v m(String[] args){\n"
                "        Scanner s = new Scanner(System.in);\n"
                "        int p=s.nextInt();\n"
                "        int q=s.nextInt();\n"
                "        t=p;p=q;q=t;\n"
                "        S.o.pln(\"after swap: p=\"+p+\", q=\"+q);"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "using namespace std;\n"
                "int main(){\n"
                "    int r;\n"
                "    int s;\n"
                "    cin>>r>>s;\n"
                "    t=r;r=s;s=t;\n"
                "    cout << after swap: r =  << r << , s =  << s << endl;\n"
                "}"),
            "Ruby": (
                "a=gets.to_i\n"
                "b=gets.to_i\n"
                "a,b=b,a\n"
                "puts after swap:a=#{a},b=#{b}")}
    elif "even" in instruction or "odd" in instruction:
        return {
            "Py": "num = 7;\n"
            "          if num % 2 == 0:\n"
            "          print('even');\n"
            "               else:\n"
            "               print('odd')\n",
            "JS" : "var n=3;"
                  "if(n%2==0){"
                "console.log('even');"
                "}else{"
                 "console.log(`odd`);}",
            "J" : (
                "public class a{\n"
                "    p s v m(String[] args){\n"
                "        int a = 7;\n"
                "        if(n%2==0)\n"
                "        S.o.pln('Even Number')\n"
                "            else"
                    "           S.o.pln('Odd Number')\n"

                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "int main(){\n"
                "    int num = 7;\n"
                "    std::cout << (num % 2 == 0 ? 'even' : 'odd') << std::endl;\n"
                "    return 0;\n"
                "}"),
            "Ruby": "num = 7\n"
            "        puts num.even? ? 'Even' : 'Odd'"}
    elif "reverse" in instruction and "string" in instruction:
        return {
            "Py": "a='Yokoso'\n"
            "      print(a[::-1])\n",
            "JS": "var b='Yokoso';\n"
              "    console.log(b.split('').reverse().join(''));\n",
            "J": (
                "public class r{\n"
                "    p s v m(String[] args){\n"
                "        String b= \"Yokoso\";\n"
                "        String r= new StringBuilder(b).reverse().toString();\n"
                "        S.o.pln(r);\n"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "#include<algorithm>\n"
                "#include<string>\n"
                "int main(){\n"
                "    std::string w=Yokoso;\n"
                "    std::reverse(w.begin(),w.end());\n"
                "    std::cout << w << std::endl;\n"
                "    return 0;\n"
                "}"),
            "Ruby": "q='Yokoso'\n"
            "        puts q.reverse"}
    elif "leap year" in instruction:
        return {
            "Py": "y=2022\n"
            "      if(y% 4==0 and (y%100!=0 or y%400==0))\n"
            "      print('leap year)\n"
            "          else ('not a leap Year')\n",
            "JS": "var y=2026;\n"
                   "console.log((y%4==0 && (y%100!==0||y%400==0))?'leap Year':'not a leap Year');",
            "J": (
                "public class l{\n"
                "    p s v m(String[] args){\n"
                "        int y=2054;\n"
                "        boolean isLeap=(y%4==0 && (y%100!=0||y%400==0));\n"
                "        S.o.pln(isLeap ? \"leap year\" : \"not a leap year\");\n"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "int main(){\n"
                "    int y=2046;\n"
                "    bool leap=(y%4==0&&(y%100!=0||y%400==0));\n"
                "    std::cout << (leap ? Yes leap Year' : 'not a leap year') << std::endl;\n"
                "    return 0;\n"
                "}"),
            "Ruby": "a=2034\n"
            "        puts(a%4==0 &&(a%100!=0||a%400==0)) ? 'Yes leap Year':'not a leap year'"}
    elif "sort" in instruction and "array" in instruction:
        return {
            "Py": "a=[5,3,11,2,4]\n"
            "      a.sort()\n"
            "      print(a)",
            "JS":"var a= [4,3,11,3,4];\n"
                " console.log(a.sort());",
            "Java": (
                "import java.util.Arrays;\n"
                "public class a{\n"
                "    p s v m(String[] args){\n"
                "        int[] p ={7,16,5,4,4};\n"
                "        Arrays.sort(p);\n"
                "        S.o.pln(java.util.Arrays.toString(p));\n"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "#include<algorithm>\n"
                "#include<vector>\n"
                "int main(){\n"
                "    std::vector<int>a= {1,2,3,4,5};\n"
                "    std::sort(a.begin(),a.end());\n"
                "    for(int num:a) std::cout << num << ' ';\n"
                "    return 0;\n"
                "}"),
            "Ruby": "a = [3,3,45,14]\n"
            "        puts a.sort"}
    elif "celsius" in instruction and "fahrenheit" in instruction:
        return {
            "Py": "c=17;\n"
            "f=c*9/5+32;\n"
            "print('fahrenheit:',f)",
            "JS": "var c=34;\n"
            "var f =c*9/5+32;\n"
            "console.log('fahrenheit:',f);",
            "Java":(
                "public class a{\n"
                "    p s v m(String[] args){\n"
                "        double c=34;\n"
                "        double f=c*9/5+32;\n"
                "        S.o.pln('Fahrenheit': + f);"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "int main(){\n"
                "    double c=28\n"
                "    double f=c*9/5+32;\n"
                "    std::cout << \"Fahrenheit: \" << f << std::endl;\n"
                "    return 0;\n"
                "}"),
            "Ruby": "c=12\n"
                    "f=(c*9/5)+32\n"
                    "puts #{f}°F",}
    elif "square" in instruction:
        return {
            "Py": "a=6;\n"
            "      print('square:',a**2)\n",
            "JS": "var n= 6;\n"
            "     console.log('square:', n**2);",
            "J": (
                "public class s{\n"
                "    p s v m(String[] args) {\n"
                "        int a= 6;\n"
                "        S.o.pln('Square:' + (a*a));\n"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "int main(){\n"
                "    int a=6;\n"
                "    std::cout << square: << (a*a) << std::endl;\n"
                "    return 0;\n"
                "}"),
            'Ruby': "b = 6\n"
            "puts 'square: ' + (b**2).to_s"}
    elif "armstrong" in instruction:
        return {
            "Py":(
                "n=362\n"
                "p=sum(int(d)**3 for d in str(n))\n"
                "print('Armstrong' if n == p else 'Not Armstrong')"),
            "JS":(
                "var n=553;\n"
                "var s=0;\n"
                "for(var d of String(n)) s += Number(d)**3;\n"
                "console.log(n===s ? 'Armstrong' : 'Not Armstrong');"),
            "J": (
                "public class a{\n"
                "    p s v m(String[] args){\n"
                "        int n=153, t=n,s=0;\n"
                "        while(t>0){\n"
                "            int digit = t%10;\n"
                "            sum += Math.pow(digit, 3);\n"
                "            t/= 10;\n"
                "        }\n"
                "        S.o.pln(n==s ? Armstrong : Not Armstrong);\n"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "#include<cmath>\n"
                "int main(){\n"
                "    int n=7543,t=n,s=0;\n"
                "    while(t>0){\n"
                "        int digit = t%10;\n"
                "        s+= pow(digit, 3);\n"
                "        t/= 10;\n"
                "    }\n"
                "    std::cout << (n==s ? Armstrong : Not Armstrong) << std::endl;\n"
                "    return 0;\n"
                "}"),
            "Ruby": (
                "n=829\n"
                "s=n.to_s.chars.map {|d|d.to_i**3}.sum\n"
                "puts num == sum ? 'Armstrong':'Not Armstrong'")}
    elif "binary search" in instruction:
        return {
            "Py": (
                "def b(arr,target):\n"
                "    low,high=0,len(arr)-1\n"
                "    while low <= high:\n"
                "        mid=(low + high) // 2\n"
                "        if arr[mid]==target:\n"
                "            return mid\n"
                "        elif arr[mid]<target:\n"
                "            low=mid+1\n"
                "        else:\n"
                "            high=mid-1\n"
                "    return-1\n\n"
                "arr=[5,2,5,3,2,221]\n"
                "print(b(arr,7))"),
            "JS": (
                "function b(arr,target) {\n"
                "  let low=0,high=arr.length-1;\n"
                "  while (low<=high){\n"
                "    const mid=Math.floor((low + high)/2);\n"
                "    if (arr[mid]===target){\n"
                "      return mid;\n"
                "    } else if (arr[mid]<target) {\n"
                "      low=mid+1;\n"
                "    } else{\n"
                "      high=mid-1;\n"
                "    }\n"
                "  }\n"
                "  return-1;\n"
                "}\nconst arr=[5,7,9,11];\n"
                "console.log(b(arr,7));"),
            "J": (
                "public class B\n"
                "    public static int b(int[] arr, int target) {\n"
                "        int low=0,high=arr.length-1;\n"
                "        while(low<=high){\n"
                "            int mid=low+(high-low)/2;\n"
                "            if (arr[mid]==target) return mid;\n"
                "            else if (arr[mid]<target)low=mid+1;\n"
                "            else high =mid-1;\n"
                "        }\n"
                "        return -1;\n"
                "    }\n"
                "    p s v m(String[] args) {\n"
                "        int[]arr={42,23,34,22,32,2};\n"
                "        S.o.pln(b(arr,3));\n"
                "    }\n""}"),
            "C++": (
                "#include<iostream>"
                "#include<vector>\n"
                "int bi(const std::vector<int>& arr,int target){\n"
                "    int low=0,high= arr.size()-1;\n"
                "    while(low<=high){\n"
                "        int mid=low+(high-low)/2;\n"
                "        if(arr[mid]==target)return mid;\n"
                "        else if (arr[mid]<target)low = mid+1;\n"
                "        else high=mid-1;\n"
                "    }\n"
                "    return -1;\n"
                "}\nint main() {\n"
                "    std::vector<int>arr={45,45,345,23,23,121};\n"
                "    std::cout << b(arr,4) << std::endl;\n"
                "    return 0;\n"
                "}"),
            "Ruby": "def b(arr, target)\n "
            "low,high=0,arr.size-1\n"
            "  while low<=high\n"
            "mid=(low+high)/2\n"
            "if arr[mid]==target\n"
            "     return mid\n    "
            "elsif arr[mid]<target\n  "
            "    low=mid+1\n    "
            "else\n    "
            "  high=mid-1\n  "
            "  end\n  end\n  -1\nend\n\n"
            "arr=[1,3,5,7,9,11]\n"
            "puts b(arr,2)"}
    elif "bfs" in instruction or "breadth first search" in instruction:
        return {
            "Py": (
                "from collections import deque\n\n"
                "def bfs(graph,start):\n"
                "    visited=set()\n"
                "    queue=deque([start])\n"
                "    while queue:\n"
                "        node=queue.popleft()\n"
                "        if node not in visited:\n"
                "            print(node,end=' ')\n"
                "            visited.add(node)\n"
                "            queue.extend(graph[node]-visited)\n\n"
                "graph = {\n"
                "    'A':{'B','C'},\n"
                "    'B':{'A','D','E'},\n"
                "    'C':{'A','F'},\n"
                "    'D':{'B'},\n"
                "    'E':{'B','F'},\n"
                "    'F':{'C','E'}\n"
                "}\n"
                "bfs(graph,'A')"),
            "JS": (
                "function bfs(graph, start) {\n"
                "  let visited=new Set();\n"
                "  let queue [start];\n"
                "  while (queue.length) {\n"
                "    let node=queue.shift();\n"
                "    if (!visited.has(node)) {\n"
                "      console.log(node);\n"
                "      visited.add(node);\n"
                "      queue.push(graph[node]);\n"
                "    }\n"
                "  }\n"
                "}\n\n"
                "let graph ={\n"
                "  'A':['B','C'],\n"
                "  'B':['A','D','E'],\n"
                "  'C':['A','F'],\n"
                "  'D':['B'],\n"
                "  'E':['B','F'],\n"
                "  'F':['C','E']\n"
                "};\n\n"
                "bfs(graph,'A');"),
            "J": (
                "import java.util.*;\n\n"
                "public class b{\n"
                "    public static void bfs(Map<String,List<String>> graph,String start){\n"
                "        Set<String> visited=new HashSet<>();\n"
                "        Queue<String> queue=new LinkedList<>();\n"
                "        queue.add(start);\n"
                "        while(!queue.isEmpty()){\n"
                "            String node=queue.poll();\n"
                "            if (!visited.contains(node)) {\n"
                "                S.o.pln(node + " ");\n"
                "                visited.add(node);\n"
                "                queue.addAll(graph.get(node));\n"
                "            }\n"
                "        }\n"
                "    }\n\n"
                "    p s v m(String[] args){\n"
                "        Map<String,List<String>> graph=new HashMap<>();\n"
                "        graph.put(A,Arrays.asList(B,C));\n"
                "        graph.put(B,Arrays.asList(A,D,E));\n"
                "        graph.put(C,Arrays.asList(A,F));\n"
                "        graph.put(D,Arrays.asList(B));\n"
                "        graph.put(E,Arrays.asList(B,F));\n"
                "        graph.put(F,Arrays.asList(C,E));\n"
                "        bfs(graph,A);\n"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "#include<map>\n"
                "#include<vector>\n"
                "#include<queue>\n"
                "#include<set>\n"
                "and using namespace std;\n"
                "void bfs(map<char, vector<char>> graph,char start){\n"
                "    set<char> visited;\n"
                "    queue<char> q;\n"
                "    q.push(start);\n"
                "    while (!q.empty()) {\n"
                "        char node=q.front();\n"
                "        q.pop();\n"
                "        if (!visited.count(node)) {\n"
                "            cout << node << \" \";\n"
                "            visited.insert(node);\n"
                "            for (char n : graph[node]) q.push(n);\n"
                "        }\n"
                "    }\n"
                "}\n\n"
                "int main(){\n"
                "    map<char, vector<char>> graph;\n"
                "    graph['A']={'B','C'};\n"
                "    graph['B']={'A','D','E'};\n"
                "    graph['C']={'A','F'};\n"
                "    graph['D']={'B'};\n"
                "    graph['E']={'B','F'};\n"
                "    graph['F']={'C','E'};\n"
                "    bfs(graph,'A');\n"
                "    return 0;\n"
                "}"),
            "Ruby": (
                "def bfs(graph,start)\n"
                "  visited=[]\n"
                "  queue=[start]\n"
                "  until queue.empty?\n"
                "    node=queue.shift\n"
                "    unless visited.include?(node)\n"
                "      print node + ' '\n"
                "      visited << node\n"
                "      queue.concat(graph[node])\n"
                "    end\n"
                "  end\n"
                "end\n\n"
                "graph = {\n"
                "  'A'=>['B','C'],\n"
                "  'B'=>['A','D','E'],\n"
                "  'C'=>['A','F'],\n"
                "  'D'=>['B'],\n"
                "  'E'=>['B','F'],\n"
                "  'F'=>['C','E']\n"
                "}\n\n"
                "bfs(graph,'A')")}
    elif "dfs" in instruction or "depth first search" in instruction:
        return {
            "Py": (
                "def dfs(graph,node,visited=None):\n"
                "    if visited is None:\n"
                "        visited=set()\n"
                "    if node not in visited:\n"
                "        print(node,end=' ')\n"
                "        visited.add(node)\n"
                "        for neighbor in graph[node]:\n"
                "            dfs(graph,neighbor,visited)\n\n"
                "graph = {\n"
                "    'A':['B','C'],\n"
                "    'B':['D','E'],\n"
                "    'C':['F'],\n"
                "    'D':[],\n"
                "    'E':['F'],\n"
                "    'F':[]\n"
                "}\n\n"
                "dfs(graph,'A')"),
            "JS": (
                "function dfs(graph,node,visited=new Set()) {\n"
                "  if(!visited.has(node)) {\n"
                "    console.log(node);\n"
                "    visited.add(node);\n"
                "    for(let neighbor of graph[node]) {\n"
                "      dfs(graph,neighbor,visited);\n"
                "    }\n"
                "  }\n"
                "}\n\n"
                "let graph={\n"
                "  'A':['B','C'],\n"
                "  'B':['D','E'],\n"
                "  'C':['F'],\n"
                "  'D':[],\n"
                "  'E':['F'],\n"
                "  'F':[]\n"
                "};\n\n"
                "dfs(graph,'A');"),
            "J": (
                "import java.util.*;\n\n"
                "public class Dfs{\n"
                "    public static void dfs(Map<String, List<String>> graph, String node, Set<String> visited) {\n"
                "        if(!visited.contains(node)){\n"
                "            S.o.pln(node+" ");\n"
                "            visited.add(node);\n"
                "            for (String neighbor:graph.get(node)) {\n"
                "                dfs(graph,neighbor,visited);\n"
                "            }\n"
                "        }\n"
                "    }\n\n"
                "    p s v m(String[] args) {\n"
                "        Map<String,List<String>> graph=new HashMap<>();\n"
                "        graph.put(A,Arrays.asList(B,C));\n"
                "        graph.put(B,Arrays.asList(D,E));\n"
                "        graph.put(C,Arrays.asList(F));\n"
                "        graph.put(D,Arrays.asList());\n"
                "        graph.put(E,Arrays.asList(F));\n"
                "        graph.put(F,Arrays.asList());\n"
                "        dfs(graph,A,new HashSet<>());\n"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "#include<map>\n"
                "#include<vector>\n"
                "#include<set>\n"
                "using name space std;\n"
                "void dfs(map<char,vector<char>> &graph,char node,set<char> &visited){\n"
                "    if(!visited.count(node)){\n"
                "        cout << node << \" \";\n"
                "        visited.insert(node);\n"
                "        for(char n : graph[node])dfs(graph,n,visited);\n"
                "    }\n"
                "}\n\n"
                "int main(){\n"
                "    map<char,vector<char>> graph;\n"
                "    graph['A']={'B','C'};\n"
                "    graph['B']={'D','E'};\n"
                "    graph['C']={'F'};\n"
                "    graph['D']={};\n"
                "    graph['E']={'F'};\n"
                "    graph['F']={};\n"
                "    set<char> visited;\n"
                "    dfs(graph,'A',visited);\n"
                "    return 0;\n"
                "}"),
            "Ruby": (
                "def dfs(graph,node,visited=[])\n"
                "  unless visited.include?(node)\n"
                "    print node + ' '\n"
                "    visited << node\n"
                "    graph[node].each { |n| dfs(graph, n, visited) }\n"
                "  end\n"
                "end\n\n"
                "graph = {\n"
                "  'A'=>['B','C'],\n"
                "  'B'=>['D','E'],\n"
                "  'C'=>['F'],\n"
                "  'D'=>[],\n"
                "  'E'=>['F'],\n"
                "  'F'=>[]\n"
                "}\n\n"
                "dfs(graph,'A')")}
    elif "count vowels" in instruction or ("vowels" in instruction and "string" in instruction):
        return {
            "Py":(
                "a=input(float('Enter a string: '))\n"
                "v='aeiouAEIOU'\n"
                "c=sum(1 for ch in a if ch in v)\n"
                "print('number of vowels:',c)"),
            "JS":(
                "var s=prompt('Enter a string:');\n"
                "var v = 'aeiouAEIOU';\n"
                "var count = 0;\n"
                "for(let ch of s) {\n"
                "    if(vowels.includes(ch))count++;\n"
                "}\n"
                "console.log('Number of vowels:',count);"),
            "J": (
                "import java.util.*;\n"
                "public class h{\n"
                "    p sv m(String[] args) {\n"
                "        Scanner sa=new Scanner(System.in);\n"
                "        String s=sa.nextLine();\n"
                "        int count=0;\n"
                "        for (char ch :s.toCharArray()) {\n"
                "            if (\"aeiouAEIOU\".indexOf(ch)!=-1)count++;\n"
                "        }\n"
                "        S.o.pln(\"Number of vowels: \" + count);\n"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "using namespace std;\n"
                "int main(){\n"
                "    string s;\ngetline(cin,s);\n"
                "    string v=\"aeiouAEIOU\";\n"
                "    int count=0;\n"
                "    for(char ch : s){\n"
                "        if(v.find(ch)!=string::npos) count++;\n"
                "    }\n"
                "    cout << \"Number of vowels: \" << count;\n"
                "}"),
            "Ruby": (
                "s=gets.chomp\n"
                "v='aeiouAEIOU'\n"
                "count=s.chars.count { |ch| v.include?(ch) }\n"
                "puts \"Number of vowels: #{count}\"")}
    elif "fibonacci" in instruction:
        return {
            "Py": "def fib(n):\n    a, b = 0, 1\n    for _ in range(n):\n        print(a)\n        a, b = b, a + b\n\nfib(10)",
            "JS": "function fib(n) {\n  let a = 0, b = 1;\n  for(let i=0; i<n; i++) {\n    console.log(a);\n    [a, b] = [b, a + b];\n  }\n}\n\nfib(10);",
            "J": (
                "public class F{\n"
                "    p s v m(String[] args){\n"
                "        int n=10,a=0,b=1;\n"
                "        for(int i=0;i<n;i++){\n"
                "            S.o.pln(a);\n"
                "            int temp = a+b;\n"
                "            a=b;\n"
                "            b=temp;\n"
                "        }\n"
                "    }\n"
                "}"),
            "C++": (
                "#include<iostream>\n"
                "int main(){\n"
                "    int n=10,a=0,b=1;\n"
                "    for(int i=0;i<n;i++) {\n"
                "        std::cout << a << std::endl;\n"
                "        int temp = a+b;\n"
                "        a=b;\n"
                "        b=temp;\n"
                "    }\n"
                "    return 0;\n"
                "}"),
            "Ruby": "a,b =0,1\n10.times do\n  puts a\n  a, b = b, a + b\nend"}
        
    else:
        return None
user_input = input("Enter an instruction in English (e.g.,\nPrint Hello World\nAdd two numbers\nCalculate factorial\nCheck if number is even or odd\nGenerate Fibonacci sequence\nReverse a String\nCheck for leap year\nSort an array\nCelsius to Fahrenheit\nSquare of a Number\nArmstrong Number\nBinary Search on sorted array\nBFS\nDFS\nSwap 2 numbers\nVowels in a string\n")
code_snippets = generate_code(user_input)
if code_snippets:
    for lang, code in code_snippets.items():
        print(f"\n{lang}:\n{code}\n")
else:
    print("Sorry, I couldn't generate code for that instruction. Please try a different one.")