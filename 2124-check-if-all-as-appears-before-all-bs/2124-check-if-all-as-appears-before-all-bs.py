class Solution(object):
    def checkString(self, s):
        """
        :type s: str
        :rtype: bool
        """

        ind1=-1
        ind2=len(s)+1
        n=len(s)
        for i in range(n):
            if s[i]=='a':
                ind1=i

            if s[n-i-1]=='b':
                ind2=n-i-1

        return ind1<ind2