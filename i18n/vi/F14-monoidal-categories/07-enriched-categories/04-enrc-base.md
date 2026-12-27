---
title: Đổi cơ sở
source: content/F14-monoidal-categories/07-enriched-categories/04-enrc-base.md
source_hash: "c9ec9132"
translator: agent
reviewed_by: ""
---

Nếu bạn quên các chuyến đi mất bao lâu, thị trấn vẫn cho bạn biết bạn có thể đi đến đâu. Vậy một không gian trên $[0, \infty]$ trở thành một phạm trù trên các giá trị chân lý. Những ánh xạ nào giữa hai cơ sở biến các phạm trù làm giàu thành các phạm trù làm giàu?

Cho $F \colon \mathcal{V} \to \mathcal{W}$ là một hàm tử. Ta có thể áp dụng $F$ vào mỗi vật hom của một $\mathcal{V}$-phạm trù $\mathcal{A}$. Khi đó $F(M)$ bắt đầu ở $F(\mathcal{A}(b, c) \otimes \mathcal{A}(a, b))$, nhưng để hợp thành trong $\mathcal{W}$, ta phải bắt đầu ở $F(\mathcal{A}(b, c)) \otimes F(\mathcal{A}(a, b))$. Một hàm tử monoidal lỏng (@def:mcc-monoidal-functor) có mũi tên còn thiếu $\varphi$, và mũi tên này đi đúng chiều (@fig:enrc-base).

::: definition def:enrc-change (Phép đổi phạm trù làm giàu)
Cho $(F, \varphi, \varphi_0) \colon \mathcal{V} \to \mathcal{W}$ là một hàm tử monoidal lỏng và $\mathcal{A}$ là một $\mathcal{V}$-phạm trù. **Phép đổi phạm trù làm giàu** của $\mathcal{A}$ dọc theo $F$ là $\mathcal{W}$-phạm trù $F_* \mathcal{A}$ có các vật của $\mathcal{A}$, các vật hom $F(\mathcal{A}(a, b))$, phép hợp thành $F(M) \circ \varphi$ và các đơn vị $F(j_a) \circ \varphi_0$.
:::

::: figure fig:enrc-base {fig=f14-enrc-base width=0.95}
Đổi cơ sở. Hàm tử $F$ đưa phép hợp thành của $\mathcal{A}$ ở hàng trên thành mũi tên dưới bên phải. Hợp thành của hàng dưới là phép hợp thành mới. Bên phải là điều tương tự cho căn bậc hai trên $[0, \infty]$, với các khoảng cách $9$, $16$ và $25$.
:::

::: theorem thm:enrc-change (Đổi cơ sở)
Cho $(F, \varphi, \varphi_0) \colon \mathcal{V} \to \mathcal{W}$ là một hàm tử monoidal lỏng giữa các phạm trù monoidal. Khi đó $F_* \mathcal{A}$ là một $\mathcal{W}$-phạm trù với mỗi $\mathcal{V}$-phạm trù $\mathcal{A}$. Một $\mathcal{V}$-hàm tử $H$ cho $\mathcal{W}$-hàm tử $F_* H$ với các cấu xạ $F(H_{a, b})$, và một phép biến đổi $\mathcal{V}$-tự nhiên $\theta$ cho phép biến đổi $\mathcal{W}$-tự nhiên với các thành phần $F(\theta_a) \circ \varphi_0$. Mọi hợp thành và mọi phép đồng nhất của @prop:enrc-two-category đều được bảo toàn, nên khi $\mathcal{V}$ và $\mathcal{W}$ nhỏ địa phương, $F_*$ là một 2-hàm tử từ các $\mathcal{V}$-phạm trù nhỏ đến các $\mathcal{W}$-phạm trù nhỏ.
:::

::: proof
Với $f \colon X \to \mathcal{A}(b, c)$ và $g \colon Y \to \mathcal{A}(a, b)$ trong $\mathcal{V}$, dấu chấm của $F_* \mathcal{A}$ là
$$ F(f) \cdot F(g) = F(M) \circ \varphi \circ (F(f) \otimes F(g)) = F(f \cdot g) \circ \varphi_{X, Y} , $$ {#eq:enrc-change-dot}
theo tính tự nhiên của $\varphi$. Lấy $f$, $g$, $h$ là các cấu xạ đồng nhất của ba vật hom $A_3$, $A_2$, $A_1$. Khi đó
$$ \begin{aligned} (F(f) \cdot F(g)) \cdot F(h) &= F((f \cdot g) \cdot h) \circ \varphi_{A_3 \otimes A_2, A_1} \circ (\varphi_{A_3, A_2} \otimes 1) , \\ F(f) \cdot (F(g) \cdot F(h)) &= F(f \cdot (g \cdot h)) \circ \varphi_{A_3, A_2 \otimes A_1} \circ (1 \otimes \varphi_{A_2, A_1}) . \end{aligned} $$
Theo @eq:enrc-dot-laws và luật kết hợp @eq:mnct-lax-assoc của $\varphi$, hai biểu thức này bằng nhau. Với đơn vị, @eq:enrc-change-dot và đẳng thức thứ nhất của @eq:mnct-lax-unit cho $(F(j_b) \circ \varphi_0) \cdot F(g) = F(j_b \cdot g) \circ \varphi_{I, Y} \circ (\varphi_0 \otimes 1) = F(g)$. Phía bên kia cũng vậy, với đẳng thức thứ hai. Vậy $F_* \mathcal{A}$ là một $\mathcal{W}$-phạm trù.

Với $H$, ta có $F(H(f)) \cdot F(H(g)) = F(H(f \cdot g)) \circ \varphi$ theo @eq:enrc-change-dot, nên $F_* H$ bảo toàn phép hợp thành, và $F(H(j_a)) \circ \varphi_0$ là đơn vị mới. Với $\theta \colon H \Rightarrow K$, đặt $\bar\theta_a = F(\theta_a) \circ \varphi_0$. Cũng như với các đơn vị, @eq:mnct-lax-unit cho $\bar\theta_b \cdot F(H_{a, b}) = F(\theta_b \cdot H_{a, b})$ và $F(K_{a, b}) \cdot \bar\theta_a = F(K_{a, b} \cdot \theta_a)$. Theo @eq:enrc-natural của $\theta$, chúng bằng nhau. Cũng phép tính đó với $\kappa_a$ thay cho $K_{a, b}$ cho $\bar\kappa_a \cdot \bar\theta_a = F(\kappa_a \cdot \theta_a) \circ \varphi_0$, nên các hợp thành dọc được bảo toàn. Một hợp thành ngang là một dấu chấm của hai họ như thế, nên nó cũng được bảo toàn.
:::

Không có phép bện nào xuất hiện trong chứng minh, và $\varphi$ không nhất thiết khả nghịch. Với các hàm tử monoidal lỏng $F$ và $G$, ta có $(G \circ F)_* = G_* \circ F_*$, theo các công thức của @prop:mnct-compose.

::: example ex:enrc-changes (Hai phép đổi của một khoảng cách)
1. *Khả năng đi đến.* Đặt $R(u) = 1$ khi $u < \infty$ và $R(\infty) = 0$. Từ $u \ge v$ suy ra $R(u) \le R(v)$, và $u + v$ hữu hạn khi và chỉ khi $u$ và $v$ hữu hạn. Vậy $R$ là một hàm tử monoidal mạnh đến các giá trị chân lý. Trong $R_* X$, ta có $x \le y$ nếu có thể đi được từ $x$ đến $y$.
2. *Căn bậc hai.* Hàm $u \mapsto \sqrt{u}$ đơn điệu với $\sqrt{0} = 0$, và $\varphi_{u, v}$ là bất đẳng thức $\sqrt{u} + \sqrt{v} \ge \sqrt{u + v}$. Bất đẳng thức này đúng vì bình phương của vế trái là $u + v + 2 \sqrt{u v}$. Vậy nếu $d$ là một mêtric Lawvere thì $\sqrt{d}$ cũng thế. Hàm bình phương $u \mapsto u^2$ không lỏng: với $u = v = 1$, ta sẽ cần $2 \ge 4$.
:::

## Phạm trù nền

::: definition def:enrc-underlying (Phạm trù nền)
Cho $\mathcal{V}$ là một phạm trù nhỏ địa phương. *Phạm trù nền* $\mathcal{A}_0$ của một $\mathcal{V}$-phạm trù $\mathcal{A}$ là phép đổi phạm trù làm giàu của nó dọc theo hàm tử monoidal lỏng $\operatorname{Hom}(I, -) \colon \mathcal{V} \to \mathsf{Set}$ của @prop:mnct-points. Vậy $\mathcal{A}_0(a, b)$ là tập các cấu xạ $I \to \mathcal{A}(a, b)$, với phép hợp thành $f \cdot g$ và các cấu xạ đồng nhất $j_a$.
:::

Theo @thm:enrc-change, một $\mathcal{V}$-hàm tử $F$ có một hàm tử nền $F_0$. Một phép biến đổi $\mathcal{V}$-tự nhiên là một phép biến đổi tự nhiên $F_0 \Rightarrow G_0$, nói chung với nhiều điều kiện hơn, vì @eq:enrc-natural nói về toàn bộ $\mathcal{A}(a, b)$ chứ không chỉ về các điểm của nó. Trong @exr:enrc-graded, các điểm chỉ là các phần tử bậc $1$.

Với $\mathcal{V} = \mathsf{Vect}_K$, một ánh xạ tuyến tính $K \to \mathcal{A}(a, b)$ là một vectơ. Vậy $\mathcal{A}_0$ có mọi vectơ làm cấu xạ, nhưng không có các tổng và các bội vô hướng của chúng. Ta mất bao nhiêu?

::: proposition prop:enrc-underlying (Phạm trù nền quên cấu trúc)
Cho $s$ là một tự đẳng cấu của trường $K$, và cho $\mathcal{A}$ là một phạm trù $K$-tuyến tính. Gọi $\mathcal{A}^s$ là phạm trù có cùng các vật, các cấu xạ, các tổng và phép hợp thành, với phép nhân vô hướng mới $c \bullet f = s(c) f$. Khi đó $\mathcal{A}^s$ là một phạm trù $K$-tuyến tính có cùng phạm trù nền với $\mathcal{A}$. Tồn tại $K$ và $s$ và một phạm trù $\mathcal{A}$ có một vật sao cho $\mathcal{A}$ và $\mathcal{A}^s$ không đẳng cấu với tư cách là các phạm trù $K$-tuyến tính.
:::

::: proof
Vì $s$ là một đồng cấu vành, $\bullet$ biến mỗi tập hom thành một không gian vectơ. Phép hợp thành vẫn song tuyến tính, vì $(c \bullet f) \circ g = s(c) (f \circ g) = c \bullet (f \circ g)$, và tương tự cho $g$.

Để có ví dụ, lấy $K = \mathbb{Q}(\sqrt 2)$ với $s(\sqrt 2) = - \sqrt 2$, đại số $A = K[x] / (x^2 - \sqrt 2)$ và $\mathcal{A} = \mathsf{B}A$. Trong $A^s$ ta có $x^2 = \sqrt 2 = (- \sqrt 2) \bullet 1$. Một đẳng cấu $\mathcal{A} \to \mathcal{A}^s$ là một đẳng cấu đại số $A \to A^s$. Nó sẽ đưa $x$ đến một phần tử $y$ thỏa $y^2 = \sqrt 2 \bullet 1 = - \sqrt 2$, tính trong $A$. Viết $y = p + q x$ với $p, q \in K$. Khi đó $y^2 = p^2 + \sqrt 2 \, q^2 + 2 p q x$, nên $p q = 0$. Nếu $p = 0$, thì $q^2 = -1$. Nếu $q = 0$, thì $p^2 = - \sqrt 2$. Cả hai đều không thể xảy ra, vì $K$ nằm trong $\mathbb{R}$.
:::

::: check chk:enrc-base
1. $u \mapsto \min(u, 1)$ có phải là một hàm tử monoidal lỏng từ $[0, \infty]$ đến chính nó không? Từ $d$, nó tạo ra khoảng cách nào?
2. Hàm tử quên $\mathsf{Vect}_K \to \mathsf{Ab}$ là monoidal lỏng. $\varphi_{V, W}$ là gì, và nó có khả nghịch không?
:::
