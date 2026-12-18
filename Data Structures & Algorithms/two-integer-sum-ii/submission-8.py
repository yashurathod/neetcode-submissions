class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)-1):
            for j in range(len(numbers)-1,-1,-1):
                if numbers[i] + numbers [j] > target:
                    j-=1
                   
                else:
                    if numbers[i] + numbers [j] == target:
                      
                        return [i+1,j+1]
                    if i < len(numbers)-1:
                        i+=1
                    

