class Twitter:

    def __init__(self):
        # map from user -> set of people they're following
        self.following = {}

        # map from user -> heap of posts
        self.posts = {}
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.posts:
            self.posts[userId] = []
        heapq.heappush(self.posts[userId], (-self.time, tweetId))        
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        lst = []
        if userId in self.posts:
            lst.extend(heapq.nsmallest(10, self.posts[userId]))

        if userId in self.following:
            for user in self.following[userId]:
                if user in self.posts:
                    lst.extend(heapq.nsmallest(10, self.posts[user]))

        lst.sort()
        arr = []
        for i in range(min(len(lst), 10)):
            arr.append(lst[i][1])

        return arr
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = set()

        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
        
