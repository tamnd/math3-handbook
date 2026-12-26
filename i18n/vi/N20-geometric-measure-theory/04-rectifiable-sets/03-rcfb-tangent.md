---
title: "Mặt phẳng tiếp xúc xấp xỉ"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/03-rcfb-tangent.md
source_hash: "a2c295a0"
translator: agent
reviewed_by: ""
---

Tập của @ex:rcfb-dense trù mật, nên không có tiếp tuyến thông thường nào: ở gần mỗi điểm của tập này có các điểm của $E$ theo mọi hướng. Nhưng các điểm theo những hướng sai mang ít độ dài. Ta cần một mặt phẳng tiếp xúc chỉ nhìn vào độ đo và bỏ qua phần còn lại.

Nhắc lại ánh xạ $\eta_{x,r}(y) = \frac{y - x}{r}$, ánh xạ này phóng to một lân cận của $x$ với nhân tử $\frac1r$. Theo @prop:haus-scaling, một tập $E$ và một hàm $\varphi \in C_c(\mathbb{R}^n)$ thỏa mãn
$$ \int_{\eta_{x,r}(E)} \varphi \, d\mathcal{H}^m = r^{-m} \int_E \varphi \Big( \frac{y - x}{r} \Big) d\mathcal{H}^m(y) . $$ {#eq:rcfb-blow-up}

::: definition def:rcfb-tangent-plane (Mặt phẳng tiếp xúc xấp xỉ)
Cho $E \subset \mathbb{R}^n$ đo được, và cho $x \in \mathbb{R}^n$ là một điểm có $\mathcal{H}^m(E \cap B(x, R)) < \infty$ với một $R > 0$ nào đó. **Mặt phẳng tiếp xúc xấp xỉ** của $E$ tại $x$ là không gian $T \in \mathbf{G}(n, m)$ với
$$ \lim_{r \to 0} \ r^{-m} \int_E \varphi \Big( \frac{y - x}{r} \Big) d\mathcal{H}^m(y) = \int_T \varphi \, d\mathcal{H}^m \qquad \text{với mọi } \varphi \in C_c(\mathbb{R}^n) , $$ {#eq:rcfb-tangent}
nếu có một $T$ như vậy. Ta viết $T = T_xE$.
:::

Vậy các độ đo $\mathcal{H}^m \llcorner \eta_{x,r}(E)$ hội tụ yếu-sao tới $\mathcal{H}^m \llcorner T$ khi $r \to 0$ (@def:hcov-weak-star). Có ba nhận xét hữu ích.

- Có không quá một $T$ như vậy, vì $T$ là giá của độ đo giới hạn.
- Mặt phẳng này không thay đổi nếu $E$ thay đổi bởi một tập có độ đo không. Điểm $x$ không nhất thiết nằm trong $E$.
- Nếu $T_xE$ tồn tại thì @prop:hcov-weak-limits cho $r^{-m} \mathcal{H}^m(E \cap \overline{B}(x, r)) \to \omega_m$. Vậy $E$ có mật độ $1$ tại $x$.

::: example ex:rcfb-corner (Một điểm góc)
Cho $E \subset \mathbb{R}^2$ gồm hai tia xuất phát từ $0$ theo hai hướng khác nhau và không đối nhau. Khi đó $\eta_{0,r}(E) = E$ với mọi $r$, nên giới hạn trong @eq:rcfb-tangent là tích phân trên $E$. Không đường thẳng nào cho cùng các tích phân đó. Vậy $E$ không có đường thẳng tiếp xúc xấp xỉ tại $0$, mặc dù mật độ ở đó là $1$. Tại một điểm riêng lẻ, chiều ngược lại của nhận xét thứ ba là sai.

Xét một đường cong có một điểm góc, tức là hai cung lớp $C^1$ kết thúc tại $x$ với các tia tiếp tuyến khác nhau. Khi đó giới hạn là tích phân trên hai tia tiếp tuyến. Điều này suy ra từ bước 1 của chứng minh tiếp theo, áp dụng cho mỗi cung. Tại mọi điểm khác của đường cong mà không phải là đầu mút, tiếp tuyến tồn tại.
:::

::: theorem thm:rcfb-tangent (Mặt phẳng tiếp xúc tồn tại hầu khắp nơi)
Cho $E \subset \mathbb{R}^n$ là một tập $m$-khả trường có $\mathcal{H}^m(E \cap K) < \infty$ với mọi tập compact $K$.

1. Tại $\mathcal{H}^m$-hầu hết mọi $x \in E$, mặt phẳng tiếp xúc xấp xỉ $T_xE$ tồn tại, và $\Theta^m(\mathcal{H}^m \llcorner E, x) = 1$.
2. Nếu $M$ là một đa tạp con lớp $C^1$ có số chiều $m$ thì $T_xE = T_xM$ với $\mathcal{H}^m$-hầu hết mọi $x \in E \cap M$.
:::

::: proof
*Bước 1: một mặt.* Cho $G$ là đồ thị của một hàm $\varphi \colon U \to T^\perp$ lớp $C^1$ trên một tập mở $U \subset T$, với $|D\varphi| \le 1$. Đặt $g(u) = u + \varphi(u)$ và $x = g(u_0)$. Theo @cor:arco-change và phép thế $u = u_0 + rv$, với $\psi \in C_c(\mathbb{R}^n)$ ta có
$$ r^{-m} \int_G \psi \Big( \frac{y - x}{r} \Big) d\mathcal{H}^m(y) = \int_{\frac{U - u_0}{r}} \psi \Big( \frac{g(u_0 + rv) - g(u_0)}{r} \Big) Jg(u_0 + rv) \, dv . $$
Nếu $\psi = 0$ ở ngoài $B(0, R)$ thì hàm dưới dấu tích phân bằng $0$ với $|v| \ge R$, vì $|g(u) - g(u')| \ge |u - u'|$. Trên $B(0, R)$ nó hội tụ đều. Vậy khi $r \to 0$ ta được
$$ r^{-m} \int_G \psi \Big( \frac{y - x}{r} \Big) d\mathcal{H}^m(y) \to \int_T \psi \big( Dg(u_0) v \big) Jg(u_0) \, dv = \int_{T_xG} \psi \, d\mathcal{H}^m . $$ {#eq:rcfb-smooth-blow-up}

*Bước 2: từ mặt tới tập.* Cho $M$ là một đa tạp con lớp $C^1$. Nó được phủ bằng một số đếm được các đồ thị $G$ của bước 1 có độ đo hữu hạn và mở tương đối trong $M$. Theo @cor:hcov-density-bounds, các tập $E \setminus G$ và $G \setminus E$ có mật độ $0$ tại hầu hết mọi điểm của $E \cap G$. Tại một điểm $x$ như vậy, với $\psi$ có giá trong $B(0, R)$, ta có
$$ r^{-m} \Big| \int_E \psi \Big( \frac{y - x}{r} \Big) d\mathcal{H}^m - \int_G \psi \Big( \frac{y - x}{r} \Big) d\mathcal{H}^m \Big| \le \sup |\psi| \; r^{-m} \mathcal{H}^m \big( (E \mathbin{\triangle} G) \cap B(x, Rr) \big) \to 0 . $$
Vậy $E$ có mặt phẳng tiếp xúc xấp xỉ $T_xG = T_xM$ tại $x$. Đây là phần 2. Phần 1 suy ra từ đó, vì hầu hết mọi điểm của $E$ nằm trong một trong số đếm được các $M_i$ của @thm:rcfb-c1.
:::

::: corollary cor:rcfb-locality (Mặt phẳng tiếp xúc có tính địa phương)
Cho $E$ và $E'$ là hai tập $m$-khả trường có độ đo hữu hạn trên các tập compact. Khi đó $T_xE = T_xE'$ với $\mathcal{H}^m$-hầu hết mọi $x \in E \cap E'$.
:::

::: proof
Hầu hết mọi điểm của $E \cap E'$ nằm trong một trong các đa tạp con $M_i$ ứng với $E$. Theo phần 2 của định lý, cả hai mặt phẳng đều bằng $T_xM_i$ tại hầu hết mọi điểm của $E \cap E' \cap M_i$.
:::

@fig:rcfb-tangent cho thấy điều mà định lý nói tại một điểm. Các phần khác của tập không biến mất khỏi hình, nhưng tỉ phần độ dài của chúng tiến tới $0$.

::: figure fig:rcfb-tangent {fig=n20-rcfb-tangent width=0.95}
Một đường cong và nhiều đoạn thẳng nhỏ, nhìn trong hình tròn $B(x, r)$ với ba bán kính $r$. Mỗi hình tròn được phóng to tới cùng một kích thước. Đường cong tiến gần tới tiếp tuyến của nó, và các đoạn thẳng chiếm một tỉ phần ngày càng nhỏ của độ dài.
:::

Định lý cần độ đo hữu hạn trên các tập compact. Thật vậy, mặt phẳng $\mathbb{R}^2$ chứa một tập $1$-khả trường có độ dài vô hạn trong mọi hình cầu, và khi đó @eq:rcfb-tangent không có nghĩa tại bất kỳ điểm nào (@exr:rcfb-infinite). Ngoài ra, một đường thẳng tiếp xúc xấp xỉ yếu hơn một tiếp tuyến. Có thể có các điểm của $E$ ở gần $x$ theo hướng pháp tuyến, tại hầu hết mọi $x \in E$ (@exr:rcfb-normal-cone).

::: check chk:rcfb-tangent
1. Cho $E$ là một đường thẳng trong mặt phẳng bỏ đi một điểm $x$ của nó. Khi đó $T_xE$ là gì?
2. Giới hạn trong @eq:rcfb-tangent tại một đầu mút của một đoạn thẳng là gì?
3. Vì sao ta không thể lấy $\varphi = 1$ trong @eq:rcfb-tangent?
:::
