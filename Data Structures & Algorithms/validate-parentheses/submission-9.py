class Solution:
    def isValid(self, s: str) -> bool:

        myset = set()
        myset.add('(')
        myset.add('{')
        myset.add('[')

        mymap = {
            ']':'[',
            '}':'{',
            ')':'('
        }

        mystack = []

        for i in s:

            if i in myset:

                mystack.append(i)
            
            elif i in mymap and mystack:

                ele = mystack.pop()

                if mymap[i] == ele:

                    continue
                
                else:
                    return False
            
            else:

                return False
        
        if mystack:
            return False
        return True