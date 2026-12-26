class Solution:
    def exactlyK(self, arr: list[int], k: int) -> int:
                def atMost(k):

                    left = 0
                    count = 0
                    freq = {}

                    for right in range(len(arr)):

                        freq[arr[right]] = freq.get(arr[right], 0) + 1

                        while len(freq) > k:

                            freq[arr[left]] -= 1

                            if freq[arr[left]] == 0:
                                del freq[arr[left]]

                            left += 1

                        count += right - left + 1

                    return count

                return atMost(k) - atMost(k - 1)
        # Code here
