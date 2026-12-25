---
title: "Tóm tắt"
source: content/G7-algebraic-varieties/07-bezout-theorem/summary.md
source_hash: "4da18f02"
translator: agent
reviewed_by: ""
---


- Số giao $i_p(F, G)$ là số chiều của vành địa phương của mặt phẳng tại $p$ modulo $F$ và $G$ (@def:bzt-number). Nó hữu hạn khi và chỉ khi không thành phần chung nào đi qua $p$ (@prop:bzt-finite).
- Bảy quy tắc xác định nó, và chúng là một thuật toán (@thm:bzt-rules, @alg:bzt-number).
- Tại một điểm trơn của $F$ nó là cấp của $G$ (@prop:bzt-order). Nói chung $i_p(F, G) \ge m_p(F)\,m_p(G)$, và đẳng thức xảy ra khi và chỉ khi không có tiếp tuyến chung (@prop:bzt-multiplicities).
- Hai đường cong bậc $d$ và $e$ không có thành phần chung có $\sum_p i_p(F, G) = de$ (@thm:bzt-bezout). Kết thức gom các số giao trên các đường thẳng đi qua một điểm (@prop:bzt-resultant).
- Các đường cong trơn là bất khả quy (@cor:bzt-smooth-irreducible). Một đường cong bất khả quy bậc $d$ có $\sum_p \frac{1}{2}m_p(m_p - 1) \le \frac{1}{2}(d - 1)(d - 2)$ (@prop:bzt-singular-bound).
- Trong đặc số $0$ một đường cong trơn bậc $d \ge 2$ có $3d(d - 2)$ điểm uốn, đếm cả bội (@cor:bzt-flexes).
- Một dạng $H$ là $AF + BG$ khi và chỉ khi nó nằm trong iđêan của $F$ và $G$ tại mỗi điểm chung (@thm:bzt-noether). Với các điểm trơn của $F$ đây là một bất đẳng thức giữa các số (@cor:bzt-noether-smooth).
- Nếu hai đường bậc ba gặp nhau tại chín điểm khác nhau thì mỗi đường bậc ba đi qua tám điểm trong số đó cũng đi qua điểm thứ chín (@thm:bzt-cayley-bacharach).
- Đa thức Hilbert $P_X$ có bậc $\dim X$ và hệ số cao nhất $\deg X/(\dim X)!$ (@prop:bzt-hilbert-dimension, @def:bzt-degree).
- Một dạng bậc $e$ không bằng $0$ trên một $X$ bất khả quy cắt nó theo các thành phần mà các bậc của chúng, kể cả bội, có tổng bằng $e \cdot \deg X$ (@thm:bzt-hypersurface). Một thiết diện tuyến tính tổng quát có số chiều $0$ có $\deg X$ điểm (@prop:bzt-linear-section).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(F, G)_p$ | iđêan của $F$ và $G$ trong vành địa phương $\mathcal{O}_p$ của mặt phẳng | @sec:bzt-number |
| $i_p(F, G)$, $i_p(f, g)$ | số giao tại $p$ | @sec:bzt-number |
| $S_m$, $A_m$ | các phần bậc $m$ của $S$ và của $S/(F, G)$ | @sec:bzt-theorem |
| $\operatorname{Res}_y(F, G)$ | kết thức theo $y$ | @sec:bzt-theorem |
| $P_X$ | đa thức Hilbert của $X$ | @sec:bzt-degree |
| $\deg X$ | bậc của $X$ | @sec:bzt-degree |
| $M(-a)$ | môđun phân bậc $M$ với các bậc bị dời đi $a$ | @sec:bzt-degree |
| $i_Z(X, F)$ | bội của thành phần $Z$ của $X \cap V(F)$ | @sec:bzt-degree |
