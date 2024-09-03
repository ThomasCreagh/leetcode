import java.util.HashMap;
import java.util.ArrayList;

class Solution {
    public boolean containsNearbyDuplicate(int[] nums, int k) {
        HashMap<Integer, ArrayList<Integer>> h = new HashMap<Integer, ArrayList<Integer>>(); 

        for (int i = 0; i < nums.length; i++) {
            if (h.get(nums[i]) == null) {
                ArrayList<Integer> a = new ArrayList<Integer>();
                a.add(i);
                h.put(nums[i], a);
            } else{
                ArrayList<Integer> a = h.get(nums[i]); 
                for (int j = 0; j < a.size(); j++) {
                    if (Math.abs(a.get(j) - i) <= k) {
                        return true;
                    }
                }
                a.add(i);
                h.put(nums[i], a);
            }
        }
        return false;
    }
}
