from typing import Any

from typing import Any

def all_thing_is_obj(object: Any) -> int:
    obj_type = type(object) #retrives the type of object
    
    if obj_type is list:  #various comparissons to find out what the type of the object is
        print("List :", obj_type)
    elif obj_type is tuple:
        print("Tuple :", obj_type)
    elif obj_type is set:
        print("Set :", obj_type)
    elif obj_type is dict:
        print("Dict :", obj_type)
    elif obj_type is str: #strings require different format
        print(f"{object} is in the kitchen :", obj_type) #this uses f-string to dinamically print whatever was passed
    else:
        print("Type not found")
	#no matter what we find we  return 42
    return 42

"""
if __name__ == "__main__":
    ft_list = ["Hello", "tata!"]
    ft_tuple = ("Hello", "toto!")
    ft_set = {"Hello", "tutu!"}
    ft_dict = {"Hello" : "titi!"}
    
    all_thing_is_obj(ft_list)
    all_thing_is_obj(ft_tuple)
    all_thing_is_obj(ft_set)
    all_thing_is_obj(ft_dict)
    all_thing_is_obj("Brian")
    all_thing_is_obj("Toto")
    print(all_thing_is_obj(10))
"""