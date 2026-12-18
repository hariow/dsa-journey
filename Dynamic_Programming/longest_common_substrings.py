##  Longest Common Substring | DP on Strings (Tabulation + Space Opt) 

## T.C. O(N*M)  S.C. O(Me)

class Solution:
    def longCommSubstr(self, s1, s2):
        n=len(s1)
        m=len(s2)
        maxi=0
        
        prev =[0 for _ in range(m+1)]

        
        for ind1 in range(1,n+1):
            curr=[0 for _ in range(m+1)]
            for ind2 in range(1,m+1):
                if s1[ind1-1]==s2[ind2-1]:
                    curr[ind2]=1+prev[ind2-1]
                    maxi=max(maxi,curr[ind2])
                else:
                    curr[ind2]=0
            
            prev=curr
        return maxi
        
        