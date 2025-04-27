impl Solution {
    pub fn count_subarrays(nums: Vec<i32>) -> i32 {
        nums.windows(3).map(|window| {
            if ((window[0]+window[2]) * 2 == window[1]) { 1 } else { 0 }
        }).sum::<i32>()
    }
}
