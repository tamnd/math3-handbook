---
title: "Các hàm liên tục có giá compact"
source: content/N6-measure/12-riesz-representation/02-rmk-cc.md
source_hash: "bf1a26a4"
translator: agent
reviewed_by: ""
---

[[function-support|Giá]] $\operatorname{supp} f$ của một hàm $f : X \to \mathbb{R}$ là bao đóng của tập $\{f \ne 0\}$. Chẳng hạn, hàm lều $\max(0, 1 - |x|)$ trên $\mathbb{R}$ có giá $[-1, 1]$.

::: definition def:rmk-cc (Các hàm liên tục có giá compact)
$C_c(X)$ là tập các hàm liên tục $f : X \to \mathbb{R}$ có giá compact. Các phần tử của nó là các **hàm liên tục có giá compact**.
:::

Vì $\operatorname{supp}(f + g) \subseteq \operatorname{supp} f \cup \operatorname{supp} g$, và các tập con đóng của các tập compact là compact, $C_c(X)$ là một không gian vectơ. Nó cũng chứa $\max(f, g)$ và $\min(f, g)$ với $f, g \in C_c(X)$, và $f g$ với mọi $g$ liên tục. Vậy hàm lều thuộc $C_c(\mathbb{R})$, còn $e^{-x^2}$ thì không. Nếu $X$ compact, $C_c(X)$ là không gian của mọi hàm liên tục trên $X$.

Với một tập compact $K$, một tập mở $U$ và một hàm $f$, ta viết $K \prec f$ khi $f \in C_c(X)$, $0 \le f \le 1$ và $f = 1$ trên $K$. Ta viết $f \prec U$ khi $f \in C_c(X)$, $0 \le f \le 1$ và $\operatorname{supp} f \subseteq U$. Trong một không gian mêtric, với $K \subseteq V$ và $V \ne X$ mở, hàm
$$ f(x) = \frac{d(x, X \setminus V)}{d(x, X \setminus V) + d(x, K)} $$
bằng $1$ trên $K$ và bằng $0$ ở ngoài $V$. Nếu bao đóng của $V$ compact và nằm trong $U$, thì $K \prec f \prec U$, như trong @fig:rmk-urysohn.

::: figure fig:rmk-urysohn {fig=n6-rmk-urysohn width=0.95}
Tập compact $K = [0, 1] \cup [2, 2.5]$ (nét đậm), tập mở $U = (-0.5, 1.4) \cup (1.7, 3.2)$ (tô bóng), và hàm $f$ của công thức trên với $V = (-0.3, 1.25) \cup (1.85, 2.9)$. Giá $[-0.3, 1.25] \cup [1.85, 2.9]$ của nó compact và nằm trong $U$, nên $K \prec f \prec U$.
:::

Trong một không gian Hausdorff compact địa phương có thể không có mêtric, và ta dùng compact hóa một điểm $X^*$ để thay thế.

::: theorem thm:rmk-urysohn-lch (Bổ đề Urysohn cho các không gian compact địa phương)
Cho $K \subseteq U \subseteq X$ với $K$ compact và $U$ mở.

1. Có một tập mở $V$ với bao đóng $\overline{V}$ compact và $K \subseteq V \subseteq \overline{V} \subseteq U$.
2. Có một hàm $f$ với $K \prec f \prec U$.
:::

::: proof
1. Mỗi $x \in K$ nằm trong một tập mở $W_x$ chứa trong một tập compact $C_x$. Hữu hạn tập $W_x$ phủ $K$. Cho $W$ là hợp của chúng và $C$ là hợp của các $C_x$ tương ứng, một tập compact với $K \subseteq W \subseteq C$. Theo @thm:tcpt-one-point, $X^*$ là một không gian Hausdorff compact, nên nó chuẩn tắc theo @thm:sax-compact-normal. Trong $X^*$ tập $K$ đóng theo @thm:tcpt-compact-closed, và $X^* \setminus (W \cap U)$ đóng, vì $W \cap U$ mở trong $X$ và do đó mở trong $X^*$. Các tập đóng này rời nhau, nên có các tập mở rời nhau $V \supseteq K$ và $H \supseteq X^* \setminus (W \cap U)$. Bao đóng của $V$ trong $X^*$ nằm trong tập đóng $X^* \setminus H$, tập này nằm trong $W \cap U \subseteq C$. Vậy bao đóng này đóng trong tập compact $C$, do đó compact, và nó nằm trong $U$.
2. Các tập $K$ và $X^* \setminus V$ rời nhau và đóng trong $X^*$. Theo @thm:ury-urysohn có một hàm liên tục $F : X^* \to [0, 1]$ với $F = 1$ trên $K$ và $F = 0$ ở ngoài $V$. Cho $f$ là thu hẹp của $F$ lên $X$. Khi đó $\{f \ne 0\} \subseteq V$, nên $\operatorname{supp} f \subseteq \overline{V} \subseteq U$, và $\operatorname{supp} f$ compact.
:::

Cùng công cụ đó cắt một hàm thành các mảnh có giá nhỏ.

::: proposition prop:rmk-partition-unity (Phân hoạch đơn vị trên các tập compact)
Cho $K$ compact, và cho $U_1, \dots, U_n$ là các tập mở phủ $K$. Khi đó có các hàm $h_i \prec U_i$ với $h_1 + \dots + h_n = 1$ trên $K$.
:::

::: proof
Mỗi $x \in K$ nằm trong một $U_i$ nào đó. Phần 1 của @thm:rmk-urysohn-lch, với $\{x\} \subseteq U_i$, cho một tập mở $W_x \ni x$ có bao đóng compact và nằm trong $U_i$. Hữu hạn tập $W_x$ phủ $K$. Cho $F_i$ là hợp của các bao đóng của những tập trong số đó đã được chọn cho $U_i$. Nó là một tập con compact của $U_i$, và $K \subseteq F_1 \cup \dots \cup F_n$. Theo @thm:rmk-urysohn-lch có các $g_i$ với $F_i \prec g_i \prec U_i$. Đặt
$$ h_1 = g_1, \quad h_2 = (1 - g_1) g_2, \quad \dots, \quad h_n = (1 - g_1) \cdots (1 - g_{n-1}) g_n . $$
Khi đó $0 \le h_i \le g_i$, nên $h_i \prec U_i$. Quy nạp theo $n$ cho $h_1 + \dots + h_n = 1 - (1 - g_1) \cdots (1 - g_n)$. Mỗi điểm của $K$ nằm trong một $F_i$ nào đó, nơi $g_i = 1$, nên tổng bằng $1$ trên $K$.
:::

@fig:rmk-partition cho thấy các hàm $h_i$ với một phủ của $[0, 3]$. Định lý trong G1 (@thm:ury-partition) cho một phân hoạch đơn vị trên toàn một không gian chuẩn tắc. Ở đây chỉ $K$ được phủ, và các hàm có giá compact.

::: figure fig:rmk-partition {fig=n6-rmk-partition width=0.95}
Chứng minh của @prop:rmk-partition-unity với $K = [0, 3]$ và $U_1 = (-0.5, 1.3)$, $U_2 = (0.7, 2.3)$, $U_3 = (1.7, 3.5)$ (các thanh). Ở đây $g_i$ bằng $1$ trên $F_i = [i - 1, i]$, bằng $0$ ở ngoài $(i - 1.25, i + 0.25)$ và tuyến tính ở giữa. Các hàm $h_1, h_2, h_3$ có giá trong $U_1, U_2, U_3$, và tổng của chúng (nét đứt) bằng $1$ trên $K$.
:::

::: check chk:rmk-cc
1. Hàm $f(x) = 1/(1 + x^2)$ có thuộc $C_c(\mathbb{R})$ không?
2. Hãy viết công thức của một hàm $f$ trên $\mathbb{R}$ với $[0, 1] \prec f \prec (-1, 2)$.
3. Cho $K \prec f$ và $f \prec U$. Chứng tỏ rằng $\operatorname{supp} f$ nằm giữa $K$ và $U$.
:::
