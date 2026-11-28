class Solution {
    public int gcd(int a, int b){
        if(b%a==0) return a;
        return gcd(b%a, a);
    }
    public int findGCD(int[] nums) {
        int a = Integer.MAX_VALUE;
        int b = Integer.MIN_VALUE;
        for(int i=0; i<nums.length; i++){
            a = Math.min(a, nums[i]);
            b = Math.max(b, nums[i]);
        }
        return gcd(a, b);
    }
}
