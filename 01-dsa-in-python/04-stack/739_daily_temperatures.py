class Solution(object):
    def dailyTemperatures(self, temperatures):
        answer=[0]*len(temperatures)
        stack=[]
        for i,t in enumerate(temperatures):
            while stack and t>stack[-1][0]:
                prev_t,prev_index=stack.pop()
                answer[prev_index]=i-prev_index
            stack.append([t,i])
        return answer
        
        