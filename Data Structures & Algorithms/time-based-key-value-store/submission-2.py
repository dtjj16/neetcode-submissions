class TimeMap:

    def __init__(self):
        self.timemap = {} #value will be a list

        
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.timemap:
            self.timemap[key].append((value, timestamp))
        else:
            self.timemap[key] = [(value, timestamp)]

    def get(self, key: str, timestamp: int) -> str:
        res = ""

        if key not in self.timemap:
            return res
        
        vals = self.timemap[key]
        l, r = 0, len(vals) - 1
        while l <= r:
            m = (l + r + 1) // 2
            value, t = vals[m]
            if t <= timestamp:
                res = value #candidate timestamp
                l = m + 1
            else: 
                #t larger than timestamp, search left
                r = m - 1
        return res

            
                



#stack doesnt work because, if timestamp get isnt max, we pop everything till that timestamp, and push everything back in 
#use a standard list, appending to back makes it sorted temporally, binary search on the list in get
