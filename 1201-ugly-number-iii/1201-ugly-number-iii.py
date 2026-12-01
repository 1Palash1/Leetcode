class Solution:
    @staticmethod
    def gcd(a, b):
        while b:
            a, b = b, a % b
        return a

    @staticmethod
    def lcm(a, b):
        return (a * b) // Solution.gcd(a, b)

    def nthUglyNumber(self, n, a, b, c):
        ab, ac, bc, abc = Solution.lcm(a, b), Solution.lcm(a, c), Solution.lcm(b, c), Solution.lcm(Solution.lcm(a, b), c)

        def count(x):
            return x//a + x//b + x//c - x//ab - x//bc - x//ac + x//abc

        x = n * abc // count(abc)
        x = max(x//a*a, x//b*b, x//c*c)
        have = count(x)

        while have < n:
            x = min(x-x%a+a, x-x%b+b, x-x%c+c)
            have += 1

        while have > n:
            x -= 1
            x = max(x//a*a, x//b*b, x//c*c)
            have -= 1

        return x