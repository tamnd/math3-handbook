---
title: "Một đường cong bậc 4"
source: content/G14-cohomology-of-schemes/04-finiteness-and-vanishing/01-sfin-opening.md
source_hash: "46295eb4"
translator: agent
reviewed_by: ""
---

## Một đơn thức còn thiếu

Cho $k$ là một trường, và gọi $C \subset \mathbb{P}^3_k$ là ảnh của
$$ \mathbb{P}^1_k \to \mathbb{P}^3_k , \qquad (s : t) \mapsto (s^4 : s^3t : st^3 : t^4) . $$ {#eq:sfin-quartic}
Theo @exr:cpsp-rational-quartic, ánh xạ này là một phép nhúng đóng, và $\mathcal{O}_C(1)$ là bó $\mathcal{O}(4)$ của $\mathbb{P}^1$. Vậy $H^0(C, \mathcal{O}_C(1))$ là không gian các dạng bậc $4$ theo $s$ và $t$. Không gian này có số chiều $5$. Các dạng tuyến tính trên $\mathbb{P}^3$ chỉ cho ta bốn đơn thức trong @eq:sfin-quartic. Lát cắt $s^2t^2$ không phải là thu hẹp của một dạng tuyến tính nào (@fig:sfin-quartic).

::: figure fig:sfin-quartic {fig=g14-sfin-quartic width=0.95}
Các số mũ $e$ của các đơn thức $s^{4m-e}t^e$ trong $H^0(C, \mathcal{O}_C(m))$. Mỗi chấm đặc là thu hẹp của một đơn thức bậc $m$ trên $\mathbb{P}^3$. Với $m = 1$, thiếu số mũ $2$. Với $m = 2$ và $m = 3$, không thiếu số mũ nào.
:::

Đối đồng điều đo khoảng hở này. Gọi $\mathcal{I}$ là bó iđêan của $C$, cho $m \in \mathbb{Z}$, và gọi $S_m$ là không gian các dạng bậc $m$ trên $\mathbb{P}^3$. Nhóm $H^1(\mathbb{P}^3, \mathcal{O}(m))$ bằng $0$, theo @thm:cpsp-cohomology. Vậy từ dãy $0 \to \mathcal{I}(m) \to \mathcal{O}(m) \to \mathcal{O}_C(m) \to 0$ ta được dãy khớp
$$ 0 \to H^0(\mathcal{I}(m)) \to S_m \to H^0(\mathcal{O}_C(m)) \to H^1(\mathcal{I}(m)) \to 0 . $$ {#eq:sfin-gap}
Do đó $H^1(\mathbb{P}^3, \mathcal{I}(m))$ là không gian các lát cắt của $\mathcal{O}_C(m)$ modulo các thu hẹp của các dạng. Ta đã tìm được $h^1(\mathcal{I}(1)) = 1$.

## Khoảng hở khép lại

Những số mũ nào xuất hiện khi $m$ lớn hơn? Một đơn thức bậc $m$ theo $x_0, x_1, x_2, x_3$ có thu hẹp là $s^{4m-e}t^e$, trong đó $e$ là một tổng của $m$ số lấy từ $\{0, 1, 3, 4\}$. Với hai số, ta được mọi tổng từ $0$ đến $8$:
$$ 0, \quad 1, \quad 2 = 1 + 1, \quad 3, \quad 4, \quad 5 = 1 + 4, \quad 6 = 3 + 3, \quad 7 = 3 + 4, \quad 8 = 4 + 4 . $$
Nếu với $m$ số ta được mọi tổng từ $0$ đến $4m$, và $m \geq 2$, thì khi thêm một số nữa là $0$ hoặc $4$, ta được mọi tổng từ $0$ đến $4m + 4$. Vậy $h^1(\mathcal{I}(m)) = 0$ với mọi $m \geq 2$. Với $m \leq 0$, số này cũng bằng $0$, vì $H^0(\mathcal{O}_C(m))$ bằng $0$ hoặc chỉ gồm các hằng số. Tính tổng cộng, chỉ thiếu một lớp, ở một bậc.

Đây là một quy luật hay chỉ là may mắn? Ta lấy $d \geq 3$ và xét đường cong $C_d$ là ảnh của
$$ (s : t) \mapsto (s^d : s^{d-1}t : st^{d-1} : t^d) . $$
Với mỗi $m \geq 0$, hãy lấy $j$ số trong $m$ số từ $\{d - 1, d\}$ và $m - j$ số còn lại từ $\{0, 1\}$. Các tổng của chúng là mọi số nguyên từ $j(d - 1)$ đến $jd + m - j$. Đây là một khối $B_j$. Giữa $B_j$ và $B_{j+1}$ có
$$ (j + 1)(d - 1) - (jd + m - j) - 1 = d - 2 - m $$
số nguyên, nếu số này dương. Có $m$ khoảng như vậy giữa các khối. Ánh xạ trên là một phép nhúng đóng với $\mathcal{O}_{C_d}(1) = \mathcal{O}(d)$, vì các vành giống như trong trường hợp $d = 4$. Vậy bó iđêan $\mathcal{I}_d$ có
$$ h^1(\mathcal{I}_d(m)) = m(d - 2 - m) \quad \text{với } 0 \leq m \leq d - 2 , \qquad h^1(\mathcal{I}_d(m)) = 0 \quad \text{trong các trường hợp khác.} $$ {#eq:sfin-gaps}

| $d$ | $m = 0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- | --- |
| $3$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $4$ | $0$ | $1$ | $0$ | $0$ | $0$ | $0$ |
| $5$ | $0$ | $2$ | $2$ | $0$ | $0$ | $0$ |
| $6$ | $0$ | $3$ | $4$ | $3$ | $0$ | $0$ |
| $7$ | $0$ | $4$ | $6$ | $6$ | $4$ | $0$ |

Chương trình `examples/G14/regularity` tìm được cùng các số này từ hạng của các ánh xạ $S_m \to H^0(\mathcal{O}_{C_d}(m))$ trong @eq:sfin-gap.

## Hai câu hỏi

Trong mỗi hàng, các khoảng hở dừng lại, nhưng không có cận nào dùng được cho mọi hàng. *Vì sao các khoảng hở như vậy phải dừng lại, và dừng lại ở đâu?*

Mục 4.2 trả lời câu hỏi thứ nhất, cho mỗi bó mạch lạc $\mathcal{F}$ trên một lược đồ xạ ảnh: các nhóm $H^i(\mathcal{F}(m))$ là hữu hạn sinh, và các nhóm có $i > 0$ bằng $0$ với mọi $m$ đủ lớn. Mục 4.7 trả lời câu hỏi thứ hai. Mục này gắn cho $\mathcal{F}$ một số, và số đó cho biết từ đâu trở đi các nhóm này triệt tiêu. Đối với $\mathcal{I}_d$, số đó là $d - 1$.

::: check chk:sfin-opening

1. Với $C_5$ và $m = 1, 2, 3$, những số mũ nào còn thiếu?
2. Trên $C$, tích của $s^2t^2$ với mỗi tọa độ trong bốn tọa độ là thu hẹp của một dạng bậc $2$ trên $\mathbb{P}^3$. Tìm các dạng này. Điều đó nói gì về lớp của $s^2t^2$ trong $H^1(\mathcal{I}(1))$?
3. Đường bậc ba xoắn là $C_3$. Dùng các khối, chỉ ra rằng mỗi lát cắt của $\mathcal{O}_{C_3}(m)$ là thu hẹp của một dạng.
:::
