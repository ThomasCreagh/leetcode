impl Solution {
    pub fn my_sqrt(x: i32) -> i32 {
        let mut n: i32 = x;
        let mut c: i32 = 0;
        let mut d: i32 = 1 << 30;

        while (d > n) {
            d >>= 2;
        }

        while (d != 0) {
            if (n >= c + d) {
                n -= c + d;
                c = (c >> 1) + d;
            }
            else {
                c >>= 1;
            }
            d >>= 2;   
        }
        c
    }
}
