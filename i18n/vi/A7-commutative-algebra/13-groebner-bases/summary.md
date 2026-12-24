---
title: "Tóm tắt"
source: content/A7-commutative-algebra/13-groebner-bases/summary.md
source_hash: "418b7251"
translator: agent
reviewed_by: ""
---

- Một thứ tự đơn thức là một thứ tự toàn phần trên các đơn thức tương thích với phép nhân, trong đó $1$ là nhỏ nhất. Nó là một thứ tự tốt (@prop:grob-well-ordered). Lex, grlex và grevlex là các ví dụ chính, trong đó grlex và grevlex trùng nhau với hai biến nhưng không trùng nhau với ba biến.
- Phép chia cho các $f_1, \dots, f_s$ khác không cho $f = \sum_i q_i f_i + r$, trong đó không hạng tử nào của $r$ chia hết cho bất kỳ $\mathrm{LM}(f_i)$ nào và $\mathrm{LM}(q_i f_i) \le \mathrm{LM}(f)$ (@thm:grob-division). Nói chung, $r$ phụ thuộc vào thứ tự của danh sách.
- Một cơ sở Gröbner của $I$ là một tập hữu hạn các phần tử khác không của $I$ mà các đơn thức cao nhất của chúng sinh ra $\operatorname{in}(I)$. Mọi iđêan có một cơ sở như vậy, và cơ sở này sinh ra $I$ (@prop:grob-exists).
- Modulo một cơ sở Gröbner, phần dư là duy nhất (@prop:grob-unique-remainder), và $f \in I$ đúng khi phần dư ấy bằng $0$ (@cor:grob-membership).
- Các phần tử sinh khác không tạo thành một cơ sở Gröbner đúng khi mọi S-đa thức của chúng có phần dư $0$ (@thm:grob-criterion). Thuật toán Buchberger thêm vào các phần dư khác $0$, và nó dừng (@thm:grob-algorithm).
- Mỗi iđêan có đúng một cơ sở Gröbner rút gọn với mỗi thứ tự (@thm:grob-reduced). Nhờ đó, ta quyết định được hai iđêan có bằng nhau hay không.
- Với một cơ sở Gröbner theo lex, các phần tử không có $x_1, \dots, x_l$ tạo thành một cơ sở Gröbner của iđêan khử $I_l$ (@thm:grob-elimination). Với các điểm $(t^2, t^3)$, điều này cho $y^3 - z^2$.
- Các đơn thức chuẩn cho một cơ sở của $P/I$. Nếu $I$ thuần nhất, thì $I$ và $\operatorname{in}(I)$ có cùng hàm Hilbert, với mọi thứ tự (@prop:grob-macaulay). Với đường bậc ba xoắn, hàm này là $3d + 1$.
- Đa thức $f$ nằm trong $\operatorname{rad}(I)$ đúng khi $I$ và $1 - tf$ có cơ sở rút gọn $\{1\}$ (@prop:grob-radical-membership). Khử $t$ khỏi $tI$ và $(1 - t)J$ cho $I \cap J$ (@prop:grob-intersection).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{LT}(f)$ | hạng tử cao nhất của một đa thức khác không $f$, kèm hệ số của nó | @sec:grob-orders |
| $\mathrm{LM}(f)$ | đơn thức cao nhất của một đa thức khác không $f$, có hệ số 1 | @sec:grob-orders |
| $\mathrm{LC}(f)$ | hệ số cao nhất của một đa thức khác không $f$ | @sec:grob-orders |
| $\operatorname{in}(I)$ | iđêan khởi đầu của một iđêan $I$, sinh bởi các đơn thức cao nhất của các phần tử khác không của nó | @sec:grob-orders |
| $S(f, g)$ | S-đa thức của hai đa thức khác không $f$ và $g$ | @sec:grob-buchberger |
| $I_l$ | iđêan khử thứ $l$ của $I$, gồm các phần tử của nó không có $x_1, \dots, x_l$ | @sec:grob-elimination |
