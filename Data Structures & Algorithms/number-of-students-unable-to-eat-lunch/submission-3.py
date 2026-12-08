from collections import deque

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        q = deque(students)
        sandwiches_left = len(sandwiches)

        for sandwich in sandwiches:
            students_checked = 0
            while students_checked < len(q) and q[0] != sandwich:
                q.append(q.popleft())
                students_checked += 1
            if q[0] == sandwich:
                q.popleft()
                sandwiches_left -= 1
            else:
                return sandwiches_left          
        
        return sandwiches_left