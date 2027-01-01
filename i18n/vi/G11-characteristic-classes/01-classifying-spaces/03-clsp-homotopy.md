---
title: "Các ánh xạ đồng luân cho các phân thớ đẳng cấu"
source: content/G11-characteristic-classes/01-classifying-spaces/03-clsp-homotopy.md
source_hash: "4ce5f297"
translator: agent
reviewed_by: ""
---

Đặt $I = [0, 1]$. Với một phân thớ $E$ trên $X \times I$, ta viết $E_t$ cho thu hẹp của nó lên $X \times \{ t \}$, một phân thớ trên $X$. Gọi $\pi \colon X \times I \to X \times I$ là ánh xạ $(x, t) \mapsto (x, 0)$. Phân thớ $\pi^* E_0$ có thớ $E_{(x, 0)}$ tại mỗi điểm $(x, t)$.

::: theorem thm:clsp-homotopy (Tính bất biến đồng luân) {lean="none: Mathlib có Bundle.Pullback và ContinuousMap.Homotopy, nhưng không có định lý này"}
Cho $X$ là một không gian Hausdorff paracompact, và cho $E$ là một phân thớ trên $X \times I$.

1. Có một đẳng cấu $E \cong \pi^* E_0$ là ánh xạ đồng nhất trên $X \times \{ 0 \}$.
2. Nói riêng, $E_0 \cong E_1$ như các phân thớ trên $X$.
3. Nếu $E$ là một phân thớ thực có định hướng, và $\pi^* E_0$ có định hướng của $E_0$ trên mỗi thớ, thì đẳng cấu của phần 1 bảo toàn định hướng.
:::

::: proof
*Bước 1.* Cho $a < c < b$, và cho $E$ là một phân thớ trên $X \times [a, b]$ tầm thường trên $X \times [a, c]$ và trên $X \times [c, b]$. Khi đó $E$ tầm thường. Thật vậy, lấy các tầm thường hóa $h_1$ và $h_2$ của hai phần. Trên $X \times \{ c \}$ ta có $h_1 h_2^{-1}(x, c, v) = (x, c, g(x) v)$ với một ánh xạ liên tục $g \colon X \to \mathrm{GL}_k(\mathbb{F})$. Thay $h_2$ bằng $h_2'$, trong đó $h_2'(e) = (x, t, g(x) v)$ nếu $h_2(e) = (x, t, v)$. Khi đó $h_1$ và $h_2'$ trùng nhau trên $X \times \{ c \}$. Cùng nhau chúng tạo thành một song ánh $E \to X \times [a, b] \times \mathbb{F}^k$. Song ánh này liên tục và có nghịch đảo liên tục, vì điều đó đúng trên hai tập đóng phủ không gian.

*Bước 2.* Mỗi $x \in X$ có một lân cận mở $U$ sao cho $E$ tầm thường trên $U \times I$. Với mỗi $t \in I$ có một tích $U_t \times J_t$ của các tập mở chứa $(x, t)$, trên đó $E$ tầm thường. Hữu hạn tập $J_t$ phủ tập compact $I$. Gọi $U$ là giao của các $U_t$ tương ứng. Một số Lebesgue của phủ này cho $0 = s_0 < s_1 < \cdots < s_m = 1$ với $E$ tầm thường trên mỗi $U \times [s_{l-1}, s_l]$. Áp dụng bước 1 $m - 1$ lần.

*Bước 3.* Có các tập mở $V_1, V_2, \dots$ phủ $X$, với $E$ tầm thường trên mỗi $V_m \times I$. Lấy phủ mở $(U_\alpha)$ của bước 2 và một phân hoạch đơn vị $(\psi_\alpha)$ phụ thuộc phủ đó (@thm:metz-partition). Với một tập hữu hạn khác rỗng $S$ các chỉ số, gọi $V_S$ là tập các điểm $x$ với $\psi_\alpha(x) > 0$ khi $\alpha \in S$ và $\psi_\alpha(x) > \psi_\beta(x)$ với mọi $\alpha \in S$ và $\beta \notin S$. Gần mỗi điểm chỉ có hữu hạn $\psi_\beta$ khác $0$, nên ở gần điểm đó $V_S$ được cho bởi hữu hạn bất đẳng thức chặt, và $V_S$ là mở. Với $\alpha \in S$ ta có $V_S \subseteq \operatorname{supp} \psi_\alpha \subseteq U_\alpha$. Nếu $S \neq S'$ cùng có $m$ phần tử, lấy $\alpha \in S \setminus S'$ và $\beta \in S' \setminus S$. Khi đó $\psi_\alpha > \psi_\beta$ trên $V_S$ và $\psi_\beta > \psi_\alpha$ trên $V_{S'}$, nên $V_S \cap V_{S'} = \emptyset$. Gọi $V_m$ là hợp của các $V_S$ có $m$ phần tử. Điểm $x$ nằm trong $V_S$ với $S = \{ \alpha : \psi_\alpha(x) > 0 \}$, nên các $V_m$ phủ $X$. Phân thớ tầm thường trên mỗi $V_S \times I$, và với $m$ cố định các tập này rời nhau và mở, nên nó tầm thường trên $V_m \times I$.

*Bước 4.* Lấy một phân hoạch đơn vị $(\varphi_m)$ phụ thuộc $(V_m)$. Đặt $\psi_0 = 0$ và $\psi_i = \varphi_1 + \cdots + \varphi_i$. Đặt
$$ f_i \colon X \times I \to X \times I , \qquad f_i(x, t) = (x, \min(t, \psi_i(x))) . $$
Khi đó $f_0 = \pi$. Các ánh xạ $f_i$ và $f_{i-1}$ trùng nhau ở ngoài $\operatorname{supp} \varphi_i \times I$, và cả hai biến $V_i \times I$ vào chính nó. Cố định một tầm thường hóa $\Psi$ của $E$ trên $V_i \times I$. Định nghĩa $u_i \colon f_i^* E \to f_{i-1}^* E$ bởi
$$ u_i(y, e) = \big( y, \ \Psi^{-1}(f_{i-1}(y), v) \big) \quad \text{nếu } \Psi(e) = (f_i(y), v) , \ y \in V_i \times I , $$
và bởi $u_i(y, e) = (y, e)$ với $y$ ở ngoài $\operatorname{supp} \varphi_i \times I$. Hai công thức trùng nhau ở nơi cả hai đều áp dụng được, và mỗi công thức liên tục trên một tập mở. Vậy $u_i$ là một đồng cấu. Nó là đẳng cấu trên mỗi thớ, nên nó là một đẳng cấu. Vì $f_i(x, 0) = (x, 0) = f_{i-1}(x, 0)$, nó là ánh xạ đồng nhất trên $X \times \{ 0 \}$. @fig:clsp-homotopy vẽ đồ thị của các $\psi_i$.

*Bước 5.* Các giá của các $\varphi_i$ hữu hạn địa phương. Vậy mỗi điểm $x$ có một lân cận $N$ chỉ giao $\operatorname{supp} \varphi_i$ với $i \leq n$, với một $n$ nào đó. Trên $N$ ta có $\psi_i = 1$ với $i \geq n$, nên $f_i = \mathrm{id}$ trên $N \times I$ với $i \geq n$, và $u_i = \mathrm{id}$ trên $N \times I$ với $i > n$. Trên $N \times I$, đặt $u = u_1 \circ u_2 \circ \cdots \circ u_n$, một ánh xạ từ $f_n^* E = E$ đến $f_0^* E = \pi^* E_0$. Một $n$ lớn hơn chỉ thêm vào các ánh xạ đồng nhất, nên các ánh xạ địa phương này trùng nhau và xác định một đẳng cấu $u \colon E \to \pi^* E_0$. Nó là ánh xạ đồng nhất trên $X \times \{ 0 \}$. Đây là phần 1. Trên $X \times \{ 1 \}$, phân thớ $\pi^* E_0$ là $E_0$, và điều này cho phần 2.

*Bước 6.* Để chứng minh phần 3, đặt $\sigma(x, t) = 1$ nếu $u$ bảo toàn định hướng của thớ tại $(x, t)$, và $\sigma(x, t) = -1$ trong trường hợp ngược lại. Trong các tầm thường hóa địa phương bảo toàn định hướng, $u$ là một ma trận phụ thuộc liên tục vào điểm, và $\sigma$ là dấu của định thức của nó. Vậy $\sigma$ hằng địa phương. Nó là hằng trên tập liên thông $\{ x \} \times I$, và nó bằng $1$ tại $t = 0$.
:::

::: figure fig:clsp-homotopy {fig=g11-clsp-homotopy width=0.97}
Hình vuông $X \times I$ khi $X$ là một khoảng, cùng với đồ thị của $\psi_1$, $\psi_2$ và $\psi_3 = 1$ cho ba hàm $\varphi_i$ của một phân hoạch đơn vị. Ánh xạ $f_i$ đưa mỗi điểm ở trên đồ thị của $\psi_i$ xuống đồ thị. Đẳng cấu $u_i$ chỉ thay đổi phân thớ trên giá của $\varphi_i$, nơi $E$ tầm thường.
:::

Các lớp đẳng cấu của các phân thớ hạng $k$ trên $X$ tạo thành một tập, mà ta gọi là $\operatorname{Vect}_k(X)$. Đó là một tập, vì mỗi phân thớ đẳng cấu với một phân thớ được @thm:vbd-cocycle dựng từ một phủ mở và các ánh xạ liên tục. Một ánh xạ $f \colon X \to Y$ cho ánh xạ $f^* \colon \operatorname{Vect}_k(Y) \to \operatorname{Vect}_k(X)$.

::: corollary cor:clsp-homotopy-equivalence (Tương đương đồng luân và không gian co rút được) {lean="none: Mathlib có ContinuousMap.HomotopyEquiv và Bundle.Pullback, nhưng không có phát biểu này"}
Cho $X$ và $Y$ là các không gian Hausdorff paracompact, và cho $E$ là một phân thớ trên một không gian $B$.

1. Nếu $f_0, f_1 \colon X \to B$ đồng luân với nhau, thì $f_0^* E \cong f_1^* E$. Nếu $E$ có định hướng, thì đẳng cấu này bảo toàn định hướng.
2. Mỗi phân thớ trên một không gian Hausdorff paracompact co rút được là tầm thường.
3. Một tương đương đồng luân $f \colon X \to Y$ cho một song ánh $f^* \colon \operatorname{Vect}_k(Y) \to \operatorname{Vect}_k(X)$.
:::

::: proof
*Phần 1.* Cho $H \colon X \times I \to B$ là một phép đồng luân từ $f_0$ đến $f_1$. Các thu hẹp của $H^* E$ lên $X \times \{ 0 \}$ và lên $X \times \{ 1 \}$ là $f_0^* E$ và $f_1^* E$. Áp dụng các phần 2 và 3 của @thm:clsp-homotopy.

*Phần 2.* Ánh xạ đồng nhất của $X$ đồng luân với một ánh xạ hằng $c$, có giá trị $x_0$. Vậy $E = \mathrm{id}^* E \cong c^* E$. Phân thớ $c^* E$ là $X \times E_{x_0}$, và một cơ sở của $E_{x_0}$ tầm thường hóa nó.

*Phần 3.* Cho $g \colon Y \to X$ là một nghịch đảo đồng luân. Theo phần 1, $f^* g^* = (g f)^* = \mathrm{id}$ trên $\operatorname{Vect}_k(X)$ và $g^* f^* = (f g)^* = \mathrm{id}$ trên $\operatorname{Vect}_k(Y)$.
:::

Hình lập phương $I^n$ và đĩa $D^n$ co rút được, compact và Hausdorff. Vậy mỗi phân thớ trên chúng là tầm thường, một sự kiện mà các Mục 1.6 và 1.7 dùng đến. Hai tầm thường hóa của cùng một phân thớ sai khác nhau một ánh xạ vào $\mathrm{GL}_k(\mathbb{F})$, và Mục 1.6 nghiên cứu các ánh xạ như vậy trên mặt cầu $S^{n-1}$.

::: check chk:clsp-homotopy

1. Chứng minh của @thm:clsp-homotopy dùng tính paracompact và tính Hausdorff của $X$ ở đâu? Vì sao bước 4 cần một họ đếm được các tập mở, chứ không chỉ phủ $(U_\alpha)$ của bước 2?
2. Cho $E$ là dải Möbius trên $S^1$, và cho $F$ là một phân thớ trên $S^1 \times I$ với $F_0 \cong E$. Phân thớ $F_1$ là gì? Phân thớ $F$ có thể tầm thường trên $S^1 \times \{ \tfrac12 \}$ không?
3. Hãy dùng @cor:clsp-homotopy-equivalence để chứng tỏ rằng mỗi phân thớ trên $\mathbb{R}^n$ là tầm thường.
:::
