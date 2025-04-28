struct CharacterZag {
    x: i32,
    y: i32,
    chr: String,
}

impl Solution {
    pub fn convert(s: String, num_rows: i32) -> String {
        if (num_rows == 1) {
            return s;
        }
        let mut char_zag: Vec<CharacterZag> = Vec::new();
        let mut cur_x: i32 = 0;
        let mut cur_y: i32 = 0;
        let mut rev: bool = false;

        for c in s.chars() {
            char_zag.push(CharacterZag {
                x: cur_x,
                y: cur_y,
                chr: String::from(c),
            });
            if (rev) {
                cur_x+=1;
                cur_y-=1;
                if (cur_y <= 0) {
                    rev = false;
                }
            } else {
                cur_y+=1;
                if (cur_y >= num_rows-1) {
                    rev = true
                }
            }
        }
        char_zag.sort_by(|a, b| {
            match a.y.cmp(&b.y) {
                std::cmp::Ordering::Equal => a.x.cmp(&b.x),
                other => other,
            }
        });
        char_zag.iter().map(|c| c.chr.as_str() ).collect::<String>()
    }
}
