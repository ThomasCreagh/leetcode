class Solution {
    public int removeDuplicates(int[] nums) {
        int current_num = nums[0];
        int streak = 0;
        int ridx = 1;
        for (int widx = 1; widx < nums.length; widx++) {
            if (nums[widx] == current_num) {
                if (streak < 1) {
                    streak++;
                    nums[ridx] = nums[widx];
                    ridx++;
                } 
            } else {
                current_num = nums[widx];
                streak = 0;
                nums[ridx] = nums[widx];
                ridx++;
            }
        }
        return ridx;
    }
}
