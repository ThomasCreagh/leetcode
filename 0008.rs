use regex::Regex;

impl Solution {
    pub fn my_atoi(s: String) -> i32 {
        let re = Regex::new(r"^\s*(([+-]?)\d+)").unwrap();
        if let Some(caps) = re.captures(&s) {
            let str_num = caps.get(1).unwrap().as_str();
            let sign = caps.get(2).map_or("+", |m| m.as_str());
            if (sign.chars().next() == Some('-')) {
                str_num.parse::<i32>().unwrap_or(-2_i32.pow(31))
            } else {
                str_num.parse::<i32>().unwrap_or(2_i32.pow(31)-1)
            }
        } else { 0 }
    }
}
