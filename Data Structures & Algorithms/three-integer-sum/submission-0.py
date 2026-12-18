class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        snums=sorted(nums)
        result={}
        # print(snums)
        trip=[]
        for i in range(len(snums)-1):
            l=i+1
            r=len(snums)-1
            while l<r:
                if snums[l]+snums[r] > -(snums[i]):
                    r-=1
                elif snums[l]+snums[r] < -(snums[i]):
                    l+=1
                elif snums[l]+snums[r] == -(snums[i]):
                    if (snums[i],snums[l],snums[r]) not in result:
                        result[(snums[i],snums[l],snums[r])] = 1
                    l+=1
                    r-=1
        
        return list(list(result.keys()))
                    

                