---
title: Tóm tắt
source: content/T4-elliptic-curves/02-group-law/summary.md
source_hash: "bca3ecee"
translator: agent
reviewed_by: ""
---

- Các điểm của một đường bậc ba không kỳ dị ở dạng Weierstrass, với $O$ ở vô cực, tạo thành một nhóm abel $E(K)$, và $P + Q$ là điểm đối xứng của $P * Q$ (@def:glaw-group, @thm:glaw-group-law). Trên $y^2 = x^3 + 1$, nhóm này là $\mathbb{Z}/6\mathbb{Z}$ (@prop:glaw-e1-z6).
- Hệ số góc $\lambda$ cho $x_3 = \lambda^2 - x_1 - x_2$ và $y_3 = \lambda(x_1 - x_3) - y_1$ trên dạng rút gọn (@eq:glaw-short-add, @prop:glaw-formulas, @alg:glaw-add).
- Tính kết hợp dựa trên định lý Cayley-Bacharach: một đường bậc ba qua tám trong chín điểm mà hai đường bậc ba cắt nhau thì đi qua điểm thứ chín (@thm:glaw-cayley-bacharach).
- Một phương trình Weierstrass có các đại lượng $b_i$, $c_4$, $c_6$ và một biệt thức với $1728\Delta = c_4^3 - c_6^2$, và nó không kỳ dị đúng khi $\Delta \neq 0$ (@def:glaw-discriminant, @thm:glaw-nonsingular-delta, @alg:glaw-invariants).
- Các phép đổi biến chấp nhận được nhân $c_4$ với $u^{-4}$ và $\Delta$ với $u^{-12}$, nên $j = c_4^3/\Delta$ được giữ nguyên (@prop:glaw-delta-scale). Trên một trường đóng đại số, $j$ phân loại các đường cong (@thm:glaw-j-classifies), nhưng trên $\mathbb{Q}$ các dạng xoắn có thể khác nhau (@ex:glaw-twists-j-zero).
- Một đường bậc ba có một điểm uốn hữu tỉ có một dạng Weierstrass (@thm:glaw-cubic-to-weierstrass), và $u^3 + v^3 = k$ trở thành $y^2 = x^3 - 432k^2$ (@prop:glaw-fermat-cubic).
- Nhóm $E(\mathbb{R})$ là một hoặc hai đường tròn (@prop:glaw-real-components), và $E(\mathbb{C})$ là một xuyến. Trên $\mathbb{F}_5$, đường cong $y^2 = x^3 + x + 1$ có một nhóm cyclic gồm 9 điểm (@prop:glaw-f5-cyclic).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E(K)$ | nhóm các điểm của một đường cong eliptic trên một trường $K$, cùng với điểm ở vô cực | @sec:glaw-group |
| $a_1$ | các hệ số $a_1, a_2, a_3, a_4, a_6$ của một phương trình Weierstrass | @sec:glaw-formulas |
| $b_2$ | các đại lượng $b_2, b_4, b_6, b_8$ của một phương trình Weierstrass | @sec:glaw-weierstrass |
| $c_4$ | các đại lượng $c_4, c_6$ của một phương trình Weierstrass | @sec:glaw-weierstrass |
| $\Delta$ | biệt thức của một phương trình Weierstrass, một đa thức theo $a_1, \dots, a_6$ | @sec:glaw-weierstrass |
| $j$ | bất biến j $c_4^3/\Delta$ của một phương trình Weierstrass | @sec:glaw-j-invariant |
