class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        print(t.count("e"))
        o = str(filter(lambda x: x in s, t))
        j = 0
        last = ""
        if len(s) > len(o):
            return False
        for i in o:
            print(i, s[j], last)
            if i == s[j]:
                print("0")
                j += 1
            elif i == last:
                print("1")
                continue
            elif i != last and i in s:
                print("2")
                j = 0
                last = ""
                print(j, last)
            else:
                print("3")
                print("what the funkm")
                return False
            last = i
        if j != len(s):
            return False
        return True and not (o == "" and o!= s) 
