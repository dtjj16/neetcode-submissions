from collections import deque 
from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.user_following = defaultdict(set) #userId : {followers}
        self.user_posts = defaultdict(list) #userId: [(time, posts)]
        self.time = 0 #increment every time postTweet is called
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        #each user maintains all posts in chronological order. 
        #we dont maintain a feed for each person, as we rebuild
        #with correct items each time getNewsFeed is called, based on that user's following list
        
        self.user_posts[userId].append([self.time, tweetId])
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        #maintain a max heap of size (number of users),
        #pop the min -> push into news feed if len < 10
        
        res = []
        heap = []

        #for every person userId follows, 
        for followee in self.user_following[userId] | {userId}: # <- also add in the current userId
            #insert most recent post into heap
            posts = self.user_posts[followee]
            if not posts: #indexing will crash if user did not post
                continue

            last_idx = len(posts) - 1
            #time, curr_post = posts[-1][0], posts[-1][1]
            time, tweetId = posts[last_idx]

            #only push if last_idx is > 0, so it does not loopback
            #store in this format: (tweet's time, (postId, next index to be inserted))
            heapq.heappush_max(heap, (time, tweetId, followee, last_idx - 1))
        
        #now heap has all the latest elements from each user
        while heap and len(res) < 10:
            time, currTweetId, followee, nextIndex = heapq.heappop_max(heap)
            res.append(currTweetId)
            nextTime, nextTweetId = self.user_posts[followee][nextIndex]
            if nextIndex >= 0:
                heapq.heappush_max(heap, (nextTime, nextTweetId, followee, nextIndex - 1))

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.user_following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.user_following[followerId].discard(followeeId)
        

