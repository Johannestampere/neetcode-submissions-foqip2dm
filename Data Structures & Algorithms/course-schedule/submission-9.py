class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # create a graph
        # prereq -> [courses]

        # create an array len numcourses
        # arr[i] = number of indegrees (prereqs) for course i

        graph = defaultdict(list)
        indegrees = [0] * numCourses

        for (course, prer) in prerequisites:
            graph[prer].append(course)
            indegrees[course] += 1
        
        queue = deque()
        for i in range(len(indegrees)):
            if indegrees[i] == 0:
                queue.append(i)
        
        while queue:
            curCourse = queue.popleft()
            for cou in graph[curCourse]:
                indegrees[cou] -= 1
                if indegrees[cou] == 0:
                    queue.append(cou)

        for course in range(len(indegrees)):
            if indegrees[course] != 0:
                return False
        
        return True