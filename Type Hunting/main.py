from typing import Any
marks: int = 50

pert: float =89.8

num :int | float = 12

digits:list[int]=[1,2,3,4,5]

table:tuple[int, ...] ={1,2,3,4,5}

city_temp:tuple[str,float] =("city",20.6)

shipment:dict[str,str |int]={
    "id":1222,
    "code":"w-rx",
    "Weight":20.7
}


def root(number:int |float) -> float:
    return pow(num,5)

root_5 = root("s")


