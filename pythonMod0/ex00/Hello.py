# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    Hello.py                                           :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: dinis <dinis@student.42.fr>                +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/11/13 15:03:02 by dinis             #+#    #+#              #
#    Updated: 2026/11/13 15:10:46 by dinis            ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

ft_list = ["Hello"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}

ft_list.append("World!")
ft_tuple = ft_tuple[:1] + ("Portugal!",)
ft_set.remove("tutu!")
ft_set.add("Porto")
ft_dict["Hello"] = "42Porto!"

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
