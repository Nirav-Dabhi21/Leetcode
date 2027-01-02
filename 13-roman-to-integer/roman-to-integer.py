class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        #I,V,X,L,C,D,M=1,5,10,50,100,500,1000
        dicrn={"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        num=list(s)
        sumr=0
        for i in range(len(num)):
                if i>=1:
                    if dicrn[num[i]]>dicrn[num[i-1]]:
                            sumr=sumr+dicrn[num[i]]-(2*dicrn[num[i-1]])
                    else:
                        sumr=sumr+dicrn[num[i]]
                else:
                    sumr=sumr+dicrn[num[i]]
            
        return sumr      
                