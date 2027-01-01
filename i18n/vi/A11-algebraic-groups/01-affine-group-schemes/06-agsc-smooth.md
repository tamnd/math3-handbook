---
title: "Lược đồ nhóm trơn"
source: content/A11-algebraic-groups/01-affine-group-schemes/06-agsc-smooth.md
source_hash: "b6a84721"
translator: agent
reviewed_by: ""
---

Trong đặc số $p$, $\dim \operatorname{Lie}(\mu_p) = 1$, trong khi $\mathcal{O}(\mu_p)$ có chiều Krull $0$. Phần chênh lệch này đo mức mà $\mathcal{O}(G)$ không rút gọn, và trong đặc số $0$ không có chênh lệch nào.

## Tính trơn

::: definition def:agsc-smooth (Lược đồ nhóm trơn) {lean="none: Mathlib has no smooth group schemes"}
Một lược đồ nhóm đại số $G$ trên $k$ là một **lược đồ nhóm trơn**, hay gọi tắt là trơn, nếu đại số $\mathcal{O}(G) \otimes \overline{k}$ là rút gọn.
:::

Các nhóm $\mathbb{G}_a$, $\mathbb{G}_m$ và $\mathrm{GL}_n$ là trơn, vì các đại số của chúng trên $\overline{k}$ là các miền nguyên. Dưới đây $\dim A$ là chiều Krull, và $\dim \operatorname{Lie}(G) = \dim I/I^2$ theo phần 1 của @thm:agsc-lie-algebra. Với $g \in G(k)$, đặt $\mathfrak{m}_g = \ker g$, một iđêan tối đại của $A$. Vậy $\mathfrak{m}_e = I$.

::: proposition prop:agsc-smooth (Tính trơn và đại số Lie) {lean="none: Mathlib has no Lie algebra of a group scheme"}
Cho $G$ là một lược đồ nhóm đại số với $A = \mathcal{O}(G)$. Khi đó $\dim \operatorname{Lie}(G) \geq \dim A$, và dấu bằng xảy ra khi và chỉ khi $G$ trơn. Nếu $k$ đóng đại số, thì mọi vành địa phương $A_{\mathfrak{m}}$ tại các iđêan tối đại đều đẳng cấu với $A_{\mathfrak{m}_e}$, và $\dim A = \dim A_{\mathfrak{m}_e}$.
:::

*Kế hoạch chứng minh.* Ta chuyển sang $\overline{k}$, ở đó các phép tịnh tiến phải làm mọi vành địa phương giống nhau. Bất đẳng thức là $\dim \leq \operatorname{edim}$ tại $e$. Nếu $A$ rút gọn, thì theo G7 có một vành địa phương chính quy, nên mọi vành địa phương đều chính quy; nếu dấu bằng xảy ra, thì mọi vành địa phương là các miền nguyên chính quy, nên $A$ rút gọn.

::: proof
*Bước 1: trường.* Cho $\overline{A} = A \otimes \overline{k}$ với iđêan $\overline{I} = I \otimes \overline{k}$ gồm các hàm triệt tiêu tại $e$. Khi đó $\overline{I}^2 = I^2 \otimes \overline{k}$, nên $\overline{I}/\overline{I}^2 = (I/I^2) \otimes \overline{k}$ có cùng số chiều. Theo @prop:nlst-finite-field-normalization, có các phần tử độc lập đại số $y_1, \dots, y_d \in A$ sao cho $A$ hữu hạn trên $P = k[y_1, \dots, y_d]$. Khi đó $\overline{A}$ hữu hạn trên $P \otimes \overline{k} = \overline{k}[y_1, \dots, y_d]$, và ánh xạ này là đơn ánh. Theo @cor:intx-dimension và @cor:nlst-polynomial-dimension, cả $A$ và $\overline{A}$ đều có số chiều $d$. Tính trơn được định nghĩa qua $\overline{A}$. Vậy ta có thể giả sử rằng $k$ đóng đại số.

*Bước 2: các phép tịnh tiến.* Cho $k$ đóng đại số. Theo phần 1 của @prop:nlst-residue-fields, mỗi iđêan tối đại $\mathfrak{n}$ có $A/\mathfrak{n} = k$. Vậy $\mathfrak{n}$ là hạt nhân của một đồng cấu $A \to k$, tức là $\mathfrak{n} = \mathfrak{m}_g$ với một $g \in G(k)$ nào đó. Phép tịnh tiến phải $\rho_g = (\mathrm{id} \otimes g) \circ \Delta$ là một đồng cấu đại số, và $\rho_g\rho_h = \rho_{gh}$, $\rho_e = \mathrm{id}$. Vậy $\rho_g$ là một tự đẳng cấu của $A$. Luật đối đơn vị cho $e \circ \rho_g = (e \otimes g) \circ \Delta = g$, nên $\rho_g^{-1}(\mathfrak{m}_e) = \mathfrak{m}_g$. Vậy $\rho_g$ cảm sinh một đẳng cấu $A_{\mathfrak{m}_g} \cong A_{\mathfrak{m}_e}$. Mỗi iđêan nguyên tố nằm trong một iđêan tối đại, nên $\dim A$ là số lớn nhất trong các số $\dim A_{\mathfrak{m}}$. Các số này đều bằng nhau, nên $\dim A = \dim A_{\mathfrak{m}_e}$.

*Bước 3: bất đẳng thức.* Vành $A/I^2$ có một iđêan tối đại duy nhất $I/I^2$, nên vành này bằng địa phương hóa của nó tại $I$. Vậy $I/I^2 \cong IA_I/(IA_I)^2$, và $\dim I/I^2 = \operatorname{edim} A_{\mathfrak{m}_e}$. Theo phần 2 của @prop:rlr-dim-edim, số này không nhỏ hơn $\dim A_{\mathfrak{m}_e} = \dim A$.

*Bước 4: trơn kéo theo dấu bằng.* Cho $A$ rút gọn, và viết $A = k[x_1, \dots, x_N]/J$. Khi đó $J$ là một iđêan căn, nên theo @prop:nlst-varieties, iđêan đó là iđêan của đa tạp afin $X = V(J)$, và $A = k[X]$. Theo @thm:tspc-smooth-dense, đa tạp $X$ có một điểm trơn $x$. G7 chỉ ra sau @def:tspc-smooth rằng khi đó $\mathcal{O}_{X,x}$ là một vành địa phương chính quy. Theo @prop:mrat-local-ring ta có $\mathcal{O}_{X,x} = A_{\mathfrak{m}_x}$, ở đó $\mathfrak{m}_x$ là một iđêan tối đại. Theo Bước 2, vành $A_{\mathfrak{m}_e}$ chính quy, nên $\operatorname{edim} A_{\mathfrak{m}_e} = \dim A_{\mathfrak{m}_e}$, và đây là dấu bằng.

*Bước 5: dấu bằng kéo theo trơn.* Nếu $\dim I/I^2 = \dim A$, thì $A_{\mathfrak{m}_e}$ chính quy theo Bước 2 và Bước 3. Theo @thm:rlr-domain, vành này là một miền nguyên, và theo Bước 2, mọi $A_{\mathfrak{m}}$ cũng vậy. Cho $f \in A$ lũy linh. Ảnh của phần tử đó trong mỗi $A_{\mathfrak{m}}$ là lũy linh, nên ảnh đó bằng $0$. Khi đó linh hóa tử của $f$ không nằm trong iđêan tối đại nào, nên linh hóa tử đó là $A$, và $f = 0$. Vậy $A$ rút gọn.
:::

::: example ex:agsc-not-smooth (Các nhóm không trơn)
Trong đặc số $p$, các nhóm $\mu_p$ và $\alpha_p$ có $\dim \operatorname{Lie} = 1$ theo @ex:agsc-lie-examples và có chiều Krull $0$, nên chúng không trơn: phần tử $x - 1$ của $\mathcal{O}(\mu_p)$ và phần tử $x$ của $\mathcal{O}(\alpha_p)$ là các phần tử lũy linh khác không. Nếu $n \neq 0$ trong $k$, thì $\operatorname{Lie}(\mu_n) = 0 = \dim \mathcal{O}(\mu_n)$, và $\mu_n$ trơn.
:::

@fig:agsc-smooth chỉ ra hai trường hợp.

::: figure fig:agsc-smooth {fig=a11-agsc-smooth width=0.85}
Bên trái: nhóm rút gọn $\mathbb{G}_m$ gần $e = 1$, một đường cong với đường tiếp tuyến $\operatorname{Lie}(\mathbb{G}_m)$; ở đây $\dim \operatorname{Lie} = \dim = 1$. Bên phải: điểm béo $\mu_p$, với một điểm duy nhất và một đường tiếp tuyến; ở đây $\dim \operatorname{Lie} = 1 > 0 = \dim$.
:::

## Định lý Cartier

::: theorem thm:agsc-cartier (Định lý Cartier) {lean="none: Mathlib has no theorem of Cartier"}
Nếu $\operatorname{char} k = 0$, thì mọi lược đồ nhóm đại số trên $k$ đều trơn.
:::

Đây là **định lý Cartier**. Chứng minh của ta làm việc với vành phân bậc tại $e$ và các phép suy dẫn bất biến của Mục 1.5. Milne phác thảo một chứng minh với cùng vành phân bậc này [@milne2015a, Aside 3.44] và đưa ra một chứng minh khác [@milne2015a, Theorem 3.38].

*Kế hoạch chứng minh.* Với một cơ sở $x_1, \dots, x_n$ của $I/I^2$, các phép suy dẫn bất biến và công thức Euler chỉ ra rằng không có đa thức thuần nhất bậc $d$ nào theo các $x_i$ nằm trong $I^{d+1}$. Vậy vành địa phương tại $e$ có số chiều $n$.

::: proof
Theo Bước 1 của chứng minh của @prop:agsc-smooth, ta có thể thay $k$ bởi $\overline{k}$, trường này cũng có đặc số $0$. Đặt $n = \dim I/I^2$, số này hữu hạn vì $A$ là Noether. Chọn $x_1, \dots, x_n \in I$ sao cho các lớp của chúng tạo thành một cơ sở của $I/I^2$. Theo phần 1 của @thm:agsc-lie-algebra, có các phép suy dẫn $D_i$ vào $k_e$ với $D_i(x_j) = \delta_{ij}$, và các phép suy dẫn bất biến trái $X_i = X_{D_i}$ với $e \circ X_i = D_i$. Vậy
$$ X_i(x_j) = \delta_{ij} + r_{ij} \quad \text{với } r_{ij} \in I . $$
Theo quy tắc Leibniz, $X_i(I^m) \subseteq I^{m-1}$.

*Khẳng định.* Cho $P \in k[T_1, \dots, T_n]$ thuần nhất bậc $d$ với $P(x_1, \dots, x_n) \in I^{d+1}$. Khi đó $P = 0$.

Ta quy nạp theo $d$. Với $d = 0$, $P$ là một hằng số $c$, và $c \in I$ cho $c = c(e) = 0$. Cho $d \geq 1$, và viết $P(x)$ để chỉ $P(x_1, \dots, x_n)$. Quy tắc dây chuyền cho phép suy dẫn $X_i$ cho
$$ X_i(P(x)) = \sum_j \frac{\partial P}{\partial T_j}(x)\,(\delta_{ij} + r_{ij}) = \frac{\partial P}{\partial T_i}(x) + \sum_j \frac{\partial P}{\partial T_j}(x)\,r_{ij} . $$
Vế trái nằm trong $X_i(I^{d+1}) \subseteq I^d$, và mỗi $\frac{\partial P}{\partial T_j}(x)$ nằm trong $I^{d-1}$. Vậy $\frac{\partial P}{\partial T_i}(x) \in I^d$, và vì $\frac{\partial P}{\partial T_i}$ thuần nhất bậc $d - 1$, giả thiết quy nạp cho $\frac{\partial P}{\partial T_i} = 0$ với mọi $i$. Khi đó công thức Euler cho
$$ d \cdot P = \sum_i T_i \frac{\partial P}{\partial T_i} = 0 . $$
*Ở đây ta dùng $\operatorname{char} k = 0$:* số nguyên $d \geq 1$ khả nghịch trong $k$, nên $P = 0$.

*Số chiều.* Vì $I = \sum_i kx_i + I^2$, quy nạp theo $d$ cho $I^d = V_d + I^{d+1}$, ở đó $V_d$ là không gian sinh bởi các đơn thức bậc $d$ theo các $x_i$. Theo khẳng định, các đơn thức này độc lập tuyến tính modulo $I^{d+1}$. Vậy $\dim_k I^d/I^{d+1} = \binom{d + n - 1}{n - 1}$, và
$$ \dim_k A/I^m = \sum_{d < m} \binom{d + n - 1}{n - 1} = \binom{m + n - 1}{n} . $$
Như trong Bước 3 của @prop:agsc-smooth, $A/I^m$ là vành địa phương và bằng $A_{\mathfrak{m}_e}/\mathfrak{m}^m$ với $\mathfrak{m} = IA_I$. Trường thặng dư của vành này là $k$, nên độ dài của nó là $\dim_k A/I^m$. Vậy đa thức Hilbert-Samuel của $A_{\mathfrak{m}_e}$ là $\binom{m + n - 1}{n}$, có bậc $n$. Theo @thm:hsam-dimension ta có $\dim A_{\mathfrak{m}_e} = n$. Theo Bước 2 của @prop:agsc-smooth, $\dim A = n = \dim \operatorname{Lie}(G)$, và $G$ trơn theo @prop:agsc-smooth.
:::

Chứng minh này thất bại với $\mu_p$ tại chỗ được đánh dấu. Cho $A = k[x]/(x^p - 1)$ với $\operatorname{char} k = p$, và $y = x - 1$. Khi đó $A = k[y]/(y^p)$, $I = (y)$ và $n = 1$. Đa thức $P = T^p$ có $P(y) = 0 \in I^{p+1}$, và đạo hàm $pT^{p-1}$ của nó bằng $0$. Công thức Euler cho $p \cdot P = 0$, nhưng $p = 0$ trong $k$, nên ta không thể kết luận $P = 0$. Vành phân bậc của $A$ tại $I$ là $k[T]/(T^p)$, không phải $k[T]$.

::: check chk:agsc-smooth
1. Dùng @prop:agsc-smooth để chứng minh rằng $\mathrm{SL}_2$ trơn, khi biết rằng đại số của nó có chiều Krull $3$.
2. $\mu_6$ có trơn trên $\mathbb{F}_5$ không? Trên $\mathbb{F}_3$ thì sao?
3. Chứng minh của @thm:agsc-cartier thất bại ở đâu với $\alpha_p$?
:::
