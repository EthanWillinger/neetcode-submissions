class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        j = 0
        output = []
        postfixProduct = [1]
        prefixProduct = [1]
        tempProduct = 1
        #postfix product loop
        for i in range(len(nums) - 1, 0, -1):
            tempProduct = tempProduct * nums[i]
            postfixProduct.append(tempProduct)


        tempProduct = 1

        for i in range(len(nums)):
            tempProduct = tempProduct * nums[i]
            prefixProduct.append(tempProduct)


        #combine to create final product
        i, j = 0, len(nums) - 1
        for i in range(len(nums)):
            output.append(postfixProduct[j] * prefixProduct[i])
            j = j - 1
        return output

        