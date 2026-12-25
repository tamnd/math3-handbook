---
title: Tóm tắt
source: content/G6-riemann-surfaces/02-branched-coverings/summary.md
source_hash: "1ca2673b"
translator: agent
reviewed_by: ""
---

- Gần mỗi điểm, một ánh xạ chỉnh hình khác hằng có dạng $z \mapsto z^{e_p}$. Các bội phía trên mỗi điểm của một đích compact có tổng bằng bậc, và bậc nhân lên khi hợp ánh xạ. Một hàm hữu tỉ ở dạng tối giản có bậc $\max(\deg p, \deg q)$, và một hàm có đúng một cực điểm đơn biến mặt thành $\mathbb{P}^1$ (@def:brc-multiplicity, @thm:brc-degree, @prop:brc-rational-degree, @cor:brc-simple-pole).
- Một phủ rẽ nhánh là một ánh xạ phủ bên ngoài tập hữu hạn các điểm rẽ nhánh của nó. Đơn đạo của nó hoán vị một thớ, và kiểu chu trình quanh một điểm rẽ nhánh liệt kê các bội phía trên điểm đó. Các đơn đạo địa phương quanh mọi điểm rẽ nhánh của $\mathbb{P}^1$ có tích bằng $1$ và sinh ra một nhóm bắc cầu (@prop:brc-covering-off-branch, @def:brc-monodromy, @prop:brc-monodromy-product, @alg:brc-monodromy).
- Công thức Riemann-Hurwitz $2g - 2 = n (2h - 2) + \sum_p (e_p - 1)$ suy ra từ một phép tam giác phân được nâng lên. Nó cho $y^2 = h(x)$ với $\deg h = N$ giống $\lceil N/2 \rceil - 1$ (@thm:brc-riemann-hurwitz, @prop:brc-hyperelliptic-genus, @alg:brc-genus).
- Một phương trình bất khả quy $F(x, y) = 0$ xác định một mặt Riemann compact trên đó $x$ và $y$ là phân hình. Mặt này có được nhờ thác triển phía trên các điểm tốt và nhờ các bản đồ $t$ với $t^k = x - s$ tại các lỗ thủng. Một đường cong phẳng trơn bậc $d$ là liên thông, có giống $(d - 1)(d - 2)/2$ (@thm:brc-algebraic-function, @eq:brc-puiseux, @prop:brc-plane-curve-genus).
- Mỗi tác động bắc cầu của $\pi_1(\mathbb{P}^1 \setminus B)$ trên $n$ điểm là đơn đạo của một phủ rẽ nhánh bậc $n$ duy nhất (@thm:brc-existence).
- Một nhóm hữu hạn $G$ các tự đẳng cấu có các nhóm con ổn định cyclic, $X / G$ là một mặt Riemann, và $2g - 2 = |G| (2h - 2 + \sum_i (1 - 1/m_i))$. Với $g \ge 2$, điều này cho $|G| \le 84 (g - 1)$, và cận được đạt bởi đường bậc bốn Klein với $168$ tự đẳng cấu (@lem:brc-stabilizer-cyclic, @thm:brc-quotient, @thm:brc-hurwitz-bound, @prop:brc-klein-automorphisms).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e_p$ | bội của một ánh xạ chỉnh hình tại $p$ | @sec:brc-degree |
| $\deg(f)$ | bậc của một ánh xạ chỉnh hình khác hằng giữa các mặt compact | @sec:brc-degree |
| $\rho$ | biểu diễn đơn đạo của một phủ rẽ nhánh | @sec:brc-coverings |
| $\sigma_i$ | đơn đạo địa phương quanh điểm rẽ nhánh $b_i$ | @sec:brc-coverings |
| $X/G$ | không gian quỹ đạo của một nhóm $G$ tác động trên $X$ | @sec:brc-quotients |
| $G_x$ | nhóm con ổn định của một điểm $x$, gồm các phần tử $g$ với $g \cdot x = x$ | @sec:brc-quotients |
| $m_i$ | cấp của các nhóm con ổn định phía trên điểm rẽ nhánh $y_i$ của $X \to X / G$ | @sec:brc-quotients |
