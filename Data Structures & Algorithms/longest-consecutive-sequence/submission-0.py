class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set=set(nums)
        x=0
        long=0
        print(num_set)
        for i in num_set:
            if i-1 in num_set:
                continue
            else:
                y=i
                x = 0
                while (y in num_set):
                    x+=1
                    y+=1
                long=max(long,x)
        return long
                    

                
           

            