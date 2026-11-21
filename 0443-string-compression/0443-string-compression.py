class Solution(object):
    def compress(self, chars):
        i=0
        n=len(chars)
        write=0
        while i<n:
            ch=chars[i]
            count=0
            while i<n and chars[i]==ch:
                count+=1
                i+=1
            chars[write]=ch
            write=write+1
            if count>1:
                for digit in str(count):
                    chars[write]=digit
                    write=write+1
        return write

        """
        :type chars: List[str]
        :rtype: int
        """
        