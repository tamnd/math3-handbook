---
title: "Tóm tắt"
source: content/P5-information-theory/03-entropy-inequalities/summary.md
source_hash: "ff5035a2"
translator: agent
reviewed_by: ""
---

- Hàm $S \mapsto H(X_S)$ bằng 0 tại tập rỗng, không giảm, và dưới môđun (@thm:shea-submodular).
- Bất đẳng thức Han là $(n - 1) H(X_1, \ldots, X_n) \le \sum_i H(X_{\setminus i})$ (@thm:shea-han). Entropy trung bình tính trên mỗi biến của $k$ biến không tăng theo $k$, còn khi đã biết mọi biến khác thì trung bình này không giảm theo $k$ (@thm:shea-han-averages).
- Bất đẳng thức Shearer nói rằng nếu mỗi chỉ số nằm trong ít nhất $t$ tập trong các tập $S_j$, thì $t H(X) \le \sum_j H(X_{S_j})$ (@thm:shea-shearer). Bất đẳng thức này có một dạng với các trọng số (@cor:shea-weighted).
- Một phần tử ngẫu nhiên có phân phối đều biến bất đẳng thức này thành một phép đếm: $|A|^t \le \prod_j |A_{S_j}|$ (@cor:shea-projections).
- Một đồ thị có $m$ cạnh có nhiều nhất $\frac{\sqrt2}3 m^{3/2}$ tam giác (@prop:shea-triangles), và có nhiều nhất $(2m)^{\rho(F)}$ đồng cấu từ $F$ đến đồ thị đó (@thm:shea-friedgut-kahn).
- Một đồ thị hai phía có $N$ đỉnh, mỗi đỉnh có bậc $d$, có nhiều nhất $(2^{d+1} - 1)^{N/(2d)}$ tập độc lập (@thm:shea-kahn).
- Một đồ thị hai phía có các bậc của các hàng là $r_i$ có nhiều nhất $\prod_i (r_i!)^{1/r_i}$ cặp ghép hoàn hảo (@thm:shea-bregman). Chứng minh làm lộ dần các hàng theo một thứ tự ngẫu nhiên.
- Với các biến độc lập $X, Y, Z$ trong một nhóm Abel, ta có $H(X - Z) + H(Y) \le H(X - Y) + H(Y - Z)$ (@thm:shea-ruzsa). Đây là bất đẳng thức tam giác của khoảng cách Ruzsa theo entropy (@prop:shea-ruzsa-distance).
- Với bốn biến, có những bất đẳng thức không suy ra được từ tính dưới môđun (@thm:shea-zhang-yeung, @prop:shea-not-entropic).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $X_S$ | danh sách các biến $X_i$ với $i \in S$ | @sec:shea-submodular |
| $X_{\setminus i}$ | danh sách mọi biến trừ $X_i$ | @sec:shea-han |
| $h_k$, $g_k$ | entropy trung bình tính trên mỗi biến của $k$ biến, khi không có và khi có các biến khác làm điều kiện | @sec:shea-han |
| $A_S$ | hình chiếu của một tập các vectơ $A$ lên các tọa độ trong $S$ | @sec:shea-shearer |
| $\hom(F, G)$ | số ánh xạ từ các đỉnh của $F$ đến các đỉnh của $G$ đưa các cạnh vào các cạnh | @sec:shea-triangles |
| $\rho(F)$ | tổng trọng số nhỏ nhất của một phủ cạnh phân số của $F$ | @sec:shea-triangles |
| $i(G)$ | số tập độc lập của $G$ | @sec:shea-kahn |
| $N(v)$ | tập các đỉnh kề của $v$ | @sec:shea-kahn |
| $q_v$ | xác suất để không đỉnh kề nào của $v$ nằm trong tập ngẫu nhiên | @sec:shea-kahn |
| $N_i(\sigma, \tau)$ | số cột tự do của hàng $i$ tại lượt của hàng này | @sec:shea-bregman |
| $d(X, Y)$ | khoảng cách Ruzsa theo entropy | @sec:shea-sums |
