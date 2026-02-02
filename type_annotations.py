text : str = "hello world"
number : int = 9 #True or False will also work evaluates to 0 or 1
float_value : float   = 2.0 #2 will also work 
connected : bool = True 


union_type : int | str = 1

uniontyp2 : int | str | float | None  = None



lists : list[int] = [1,2,3,4,5]
lists_2 : list[int | str] = [1,2,3,"hello"]
nested_lists  : list[list[int]] = [[1,2,3],[4,5,6]]



tuples_1 : tuple[int | str,int] = ("hello",2)
tuples_2 : tuple[int,int,float] = (1,2,3.0)
tuples_no_redundancy : tuple[int | str , ...] = (1,2,"five",4,5)



example_set : set[int] = {1,2,3,4}
example_set2 : set[int | str | None] = {1,2,3,4 ,"hello" ,None}


dict_1 : dict[str  ,  int]  = {"one":1 , "two":2 , "three":3}

dict_2 : dict[str | int , int] = {"one":1 , 2:2 , 3:3 , "four":4}



class Person:
    def __init__(self , first_name : str , last_name : str) -> None:
        print(first_name , last_name)
        
        
per1 : Person = Person("ashraf" , "ali")

    
def sum( a:int, b:int) -> int:
    return a+b

print(sum(4,6))

