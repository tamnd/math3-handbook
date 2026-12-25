---
title: "Tóm tắt"
source: content/G7-algebraic-varieties/10-grassmannians/summary.md
source_hash: "834fec38"
translator: agent
reviewed_by: ""
---

- Các không gian con $r$ chiều của $k^n$ là các điểm của một đa tạp xạ ảnh, đa tạp đại số Grassmann. Mỗi không gian con ứng với các tọa độ Plücker của nó, tức là các định thức con $r \times r$ của một ma trận có các hàng là một cơ sở (@thm:grsm-embedding).
- Các bản đồ $p_I \ne 0$ là các không gian afin $\mathbb{A}^{r(n - r)}$. Vậy $\mathrm{Gr}(r, n)$ trơn, bất khả quy và hữu tỉ, có số chiều $r(n - r)$ (@prop:grsm-charts).
- Các đường thẳng của $\mathbb{P}^3$ lập thành mặt bậc hai Klein $Q = 0$ trong $\mathbb{P}^5$. Hai đường thẳng cắt nhau hoặc bằng nhau khi và chỉ khi $B(p, p') = 0$. Các mặt phẳng trong mặt bậc hai này là các tập $\Pi_a$ và $\Pi_h$, và các đường thẳng của nó là các chùm (@prop:grsm-klein).
- Một đa tạp liên thuộc gồm các cặp ở một vị trí cho trước. Các thớ của một phép chiếu cho số chiều của nó và cho thấy nó bất khả quy, còn phép chiếu kia trả lời câu hỏi (@prop:grsm-incidence).
- Mọi mặt bậc $3$ trong $\mathbb{P}^3$ chứa một đường thẳng, và một mặt tổng quát chỉ chứa hữu hạn đường thẳng. Một mặt tổng quát bậc $d \ge 4$ không chứa đường thẳng nào (@thm:grsm-lines-surfaces).
- Dạng bậc thang rút gọn chia các không gian con thành $\binom{n}{r}$ ô Schubert, và mỗi ô là một không gian afin. Trên $\mathbb{F}_q$ điều này cho số các không gian con (@thm:grsm-cells).
- Nếu $\Delta \ne 0$ thì có đúng hai đường thẳng cắt bốn đường thẳng cho trước trong $\mathbb{P}^3$. Trong các tọa độ thích hợp các đường cắt chung ứng với các đường thẳng riêng của một ma trận $2 \times 2$ (@thm:grsm-four-lines).
- Phép tính Schubert viết “và” thành tích và “hoặc” thành tổng. Với các đường thẳng trong $\mathbb{P}^3$ nó cho $\sigma_1^4 = 2\sigma_{22}$ (@prop:grsm-rules). Trong đặc số $0$ các con số là đúng với các cờ tổng quát trong mọi đa tạp Grassmann (@thm:grsm-schubert, chỉ phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T_a$ | đường thẳng gồm các điểm $[sa : ta]$, một đường cắt chung của $L_1$, $L_2$ và $L_3$ | @sec:grsm-opening |
| $\mathrm{Gr}(r, n)$ | đa tạp Grassmann, đa tạp các không gian con $r$ chiều của $k^n$ | @sec:grsm-variety |
| $p_I$, $p_{ij}$ | các tọa độ Plücker của một không gian con, của một đường thẳng | @sec:grsm-variety |
| $G_I$ | bản đồ $p_I \ne 0$ | @sec:grsm-variety |
| $Q$ | dạng toàn phương của mặt bậc hai Klein | @sec:grsm-klein |
| $B$ | dạng song tuyến tính đối xứng của $Q$ | @sec:grsm-klein |
| $\Pi_a$, $\Pi_h$ | các đường thẳng đi qua điểm $a$, các đường thẳng trong mặt phẳng $h$ | @sec:grsm-klein |
| $\mathrm{Fl}(r_1, \dots, r_m; n)$ | đa tạp các xích không gian con có các số chiều này | @sec:grsm-incidence |
| $\mathcal{L}(X)$ | đa tạp các đường thẳng trên mặt $X$ | @sec:grsm-lines |
| $C_I$ | ô Schubert của các không gian con với các phần tử trụ $I$ | @sec:grsm-schubert |
| $d(I)$ | số chiều của ô $C_I$ | @sec:grsm-schubert |
| $X_I$ | đa tạp Schubert, bao đóng của $C_I$ | @sec:grsm-schubert |
| $\Delta$ | định thức quyết định xem bốn đường thẳng có đúng hai đường cắt chung hay không | @sec:grsm-four-lines |
| $\sigma_1$, $\sigma_2$, $\sigma_{11}$, $\sigma_{21}$, $\sigma_{22}$ | các điều kiện trên một đường thẳng trong phép tính Schubert | @sec:grsm-four-lines |
