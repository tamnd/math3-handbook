---
title: "Tóm tắt"
source: content/T4-elliptic-curves/11-congruent-numbers/summary.md
source_hash: "77a83bc2"
translator: agent
reviewed_by: ""
---

- Một số nguyên $n$ là số đồng dư khi nó là diện tích của một tam giác vuông có các cạnh hữu tỉ. Chỉ cần xét các $n$ không có ước chính phương. Các số 5, 6 và 7 là số đồng dư, còn 1, 2 và 3 thì không (@prop:cnum-five-six-seven, @prop:cnum-one-two-three).
- Các tam giác có diện tích $n$, tính cả dấu, tương ứng với các điểm của $E_n : y^2 = x^3 - n^2x$ với $y \neq 0$, qua các ánh xạ tường minh theo cả hai chiều (@def:cnum-curve, @thm:cnum-triangles-points).
- Vậy $n$ là số đồng dư đúng khi $E_n(\mathbb{Q})$ có hạng dương (@thm:cnum-congruent-rank).
- Phần xoắn của $E_n(\mathbb{Q})$ luôn là bốn điểm $O$, $(0, 0)$, $(\pm n, 0)$, nhờ rút gọn theo môđun các số nguyên tố $p \equiv 3 \pmod 4$. Vậy một tam giác cho vô số tam giác, và kích thước của chúng tăng nhanh, như với các bội của $(-3, 9)$ trên $E_6$; ngay cả tam giác đầu tiên cũng có thể lớn, như với $n = 157$ (@thm:cnum-torsion, @prop:cnum-infinitely-many).
- Đường cong $E_n$ là xoắn bậc hai của $E_1$ theo $n$, và $\#E_n(\mathbb{F}_p) = p + 1 - (n/p)\,a_p(E_1)$ (@def:cnum-twist, @prop:cnum-twist-count).
- Với $n$ không có ước chính phương, số gốc của $E_n$ bằng $-1$ đúng khi $n \equiv 5, 6, 7 \pmod 8$. Nếu Ш hữu hạn, hạng là lẻ đúng trong các lớp này (@thm:cnum-parity, chỉ phát biểu).
- Định lý Tunnell: một số đồng dư $n$ không có ước chính phương thỏa mãn $A(n) = 2B(n)$ nếu $n$ lẻ và $C(n/2) = 2D(n/2)$ nếu $n$ chẵn. Chiều ngược lại đúng nếu thừa nhận giả thuyết Birch và Swinnerton-Dyer. Các số đếm này quyết định mọi $n \leq 50$ không có ước chính phương (@thm:cnum-tunnell, chỉ phát biểu, @prop:cnum-tunnell-table).
- Các số nguyên tố $p \equiv 5, 7 \pmod 8$ và các số $2p$ với $p \equiv 3 \pmod 4$ là số đồng dư. Tian tìm ra vô số số đồng dư có số ước nguyên tố tùy ý trong mỗi lớp 5, 6, 7 (@prop:cnum-heegner, @prop:cnum-tian, cả hai chỉ phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E_n$ | đường cong số đồng dư $y^2 = x^3 - n^2 x$ | @sec:cnum-curve |
| $\mathcal{T}_n$ | các bộ ba hữu tỉ $(a, b, c)$ với $a^2 + b^2 = c^2$ và $ab = 2n$ | @sec:cnum-curve |
| $T_1, T_2, T_3$ | các điểm cấp 2 $(0, 0)$, $(n, 0)$, $(-n, 0)$ trên $E_n$ | @sec:cnum-curve |
| $E^{(d)}$ | xoắn bậc hai của $E$ theo $d$ | @sec:cnum-twists |
| $a_p(E)$ | vết $p + 1 - \#E(\mathbb{F}_p)$ | @sec:cnum-twists |
| $w(E)$ | số gốc của $E$, dấu của phương trình hàm của nó | @sec:cnum-twists |
| $s$ | hạng 2-Selmer của $E_n$, với $2^{s + 2}$ phần tử trong nhóm 2-Selmer | @sec:cnum-twists |
| $A(m)$ | số điểm nguyên của $x^2 + 2y^2 + 8z^2 = m$ | @sec:cnum-tunnell |
| $B(m)$ | số điểm nguyên của $x^2 + 2y^2 + 32z^2 = m$ | @sec:cnum-tunnell |
| $C(m)$ | số điểm nguyên của $x^2 + 4y^2 + 8z^2 = m$ | @sec:cnum-tunnell |
| $D(m)$ | số điểm nguyên của $x^2 + 4y^2 + 32z^2 = m$ | @sec:cnum-tunnell |
