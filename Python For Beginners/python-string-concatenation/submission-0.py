def concatenate(s1: str, s2: str) -> str:
    concat = s1 + s2
    return "Too long!" if len(concat) > 10 else concat




# do not modify below this line
print(concatenate("He", "llo"))
print(concatenate("Hello ", "world!"))
print(concatenate("Length", "of10"))
