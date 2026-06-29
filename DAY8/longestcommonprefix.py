def longestcommon(str):
    prefix=str[0]
    for s in str[1:]:
        while not s.startswith(prefix):
            prefix=prefix[:-1]
            if prefix=="":
                return "" 
    return prefix  



