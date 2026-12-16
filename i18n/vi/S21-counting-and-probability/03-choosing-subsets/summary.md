---
title: Tóm tắt
source: content/S21-counting-and-probability/03-choosing-subsets/summary.md
source_hash: "c61017be"
translator: agent
reviewed_by: ""
---

1. Ở đầu chương, một câu lạc bộ 10 người có thể chọn một ban 3 người theo 120 cách, và chọn ba người giữ chức vụ theo 720 cách. Mỗi ban cho $3! = 6$ danh sách người giữ chức vụ.
2. Trước khi đếm, hãy viết hai đối tượng có cùng các thành phần theo một thứ tự khác. Nếu chúng là cùng một đối tượng, thứ tự không quan trọng.
3. Một tổ hợp chập $k$ từ một tập gồm $n$ đồ vật là một tập con có $k$ phần tử. Có $\binom{n}{k} = \frac{n!}{k! \, (n - k)!}$ tổ hợp như vậy (@thm:cmb-formula). Có $\binom{52}{5} = 2\,598\,960$ bộ 5 lá bài trên tay.
4. Các tập con có $k$ phần tử ghép với các xâu gồm $k$ chữ cái Y và $n - k$ chữ cái N. Một xâu gồm $n$ chữ cái có $k$ chữ cái Y được xác định bởi các vị trí của chữ Y.
5. Chọn $k$ đồ vật cũng chính là bỏ ra $n - k$ đồ vật, nên $\binom{n}{k} = \binom{n}{n - k}$ (@thm:cmb-symmetry). Ngoài ra $\binom{n}{0} + \dots + \binom{n}{n} = 2^n$ (@cor:cmb-sum).
6. Kết hợp các cách chọn bằng quy tắc nhân và quy tắc cộng. Đếm cùng một tập theo hai cách để chứng minh một đẳng thức, như ở @prop:cmb-chair.
7. Phương pháp chia kẹo: $n$ đồ vật giống nhau được chia cho $k$ người theo $\binom{n + k - 1}{k - 1}$ cách (@thm:cmb-stars), và theo $\binom{n - 1}{k - 1}$ cách nếu mỗi người nhận ít nhất một đồ vật (@cor:cmb-stars-positive).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\binom{n}{k}$ | hệ số nhị thức “$n$ chọn $k$”, số các tập con có $k$ phần tử của một tập có $n$ phần tử | @sec:cmb-formula |
