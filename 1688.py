class Solution(object):
    def numberOfMatches(self, n):
        """
        :type n: int
        :rtype: int
        """
        teams = n
        matchs = 2
        match_sum = 0
        while matchs >= 1:
            if teams % 2 == 0:
                matchs = teams/2
                teams = matchs
            else:
                matchs = (teams - 1) / 2

                teams = matchs + 1
            match_sum += matchs
        return match_sum
