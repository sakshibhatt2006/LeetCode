class Solution(object):
    def checkInclusion(self, s1, s2):
        n=len(s2)
        k=len(s1)
        if k>n:
            return False
        list1=[0]*26
        list2=[0]*26
        for ch in s1:
            list1[ord(ch)-ord('a')]+=1 
        for i in range(k):
            list2[ord(s2[i])-ord('a')]+=1
        if list1==list2:
            return True  
        for i in range(k,n):
            list2[ord(s2[i])-ord('a')]+=1
            list2[ord(s2[i-k])-ord('a')]-=1
            if list1==list2:
                return True
        return False