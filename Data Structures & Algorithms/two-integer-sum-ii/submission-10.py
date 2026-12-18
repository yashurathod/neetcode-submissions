# class Solution:
#     def twoSum(self, numbers: List[int], target: int) -> List[int]:
#         for i in range(len(numbers)-1):
#             for j in range(len(numbers)-1,-1,-1):
#                 if numbers[i] + numbers [j] > target:
#                     j-=1
                   
#                 else:
#                     if numbers[i] + numbers [j] == target:
                      
#                         return [i+1,j+1]
#                     if i < len(numbers)-1:
#                         i+=1
                    
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1

        while l < r:
            curSum = numbers[l] + numbers[r]

            if curSum > target:
                r -= 1
            elif curSum < target:
                l += 1
            else:
                return [l + 1, r + 1]
        return []
