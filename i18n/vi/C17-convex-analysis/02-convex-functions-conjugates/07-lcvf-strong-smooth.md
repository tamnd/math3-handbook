---
title: "Tính lồi mạnh và hàm liên hợp trơn"
source: content/C17-convex-analysis/02-convex-functions-conjugates/07-lcvf-strong-smooth.md
source_hash: "364f747f"
translator: agent
reviewed_by: ""
---

Hàm $f(x) = \lvert x \rvert + \frac12 x^2$ có một điểm gãy tại $0$, và hàm liên hợp của nó là $f^*(y) = \frac12 ((\lvert y \rvert - 1)_+)^2$. Điểm gãy của $f$ trở thành một đoạn phẳng của $f^*$, và độ cong của $f$ trở thành một đạo hàm của $f^*$ với hằng số Lipschitz $1$. Sự hoán đổi này có luôn đúng không?

Ở đây $H$ là một không gian Hilbert thực, được đồng nhất với $H^*$ qua ánh xạ Riesz. Vậy $f^*$ là một hàm trên $H$, và các gradient là các vectơ của $H$. Cho $\mu > 0$. Một hàm $f \in \Gamma_0(H)$ là $\mu$-lồi mạnh nếu $f - \frac{\mu}{2} \lVert \cdot \rVert^2$ lồi. Đây là [[strongly-convex-function|hàm lồi mạnh]] của C4.

## Định lý

Với $x, z \in H$ và $\lambda \in [0, 1]$,
$$ \lVert (1 - \lambda) x + \lambda z \rVert^2 = (1 - \lambda) \lVert x \rVert^2 + \lambda \lVert z \rVert^2 - \lambda (1 - \lambda) \lVert x - z \rVert^2 . $$ {#eq:lcvf-hilbert-identity}
Vậy nếu $f$ là $\mu$-lồi mạnh, thì $f((1 - \lambda) x + \lambda z) \le (1 - \lambda) f(x) + \lambda f(z) - \frac{\mu}{2} \lambda (1 - \lambda) \lVert x - z \rVert^2$.

::: theorem thm:lcvf-strong-smooth (Tính lồi mạnh và tính trơn) {lean="none: phát biểu được để lại cho một lượt làm sau"}
Cho $f \in \Gamma_0(H)$ và $\mu > 0$. Khi đó $f$ là $\mu$-lồi mạnh khi và chỉ khi $f^*$ nhận giá trị thực và khả vi Fréchet trên $H$ và $\nabla f^*$ có hằng số Lipschitz $\frac{1}{\mu}$. Trong trường hợp này, với mọi $y, y' \in H$,
$$ \langle \nabla f^*(y') - \nabla f^*(y), y' - y \rangle \ge \mu \lVert \nabla f^*(y') - \nabla f^*(y) \rVert^2 . $$ {#eq:lcvf-cocoercive}
:::

::: proof
Kế hoạch: với chiều thuận, điểm cực tiểu của $f - \langle \cdot, y \rangle$ là gradient của $f^*$ tại $y$. Với chiều ngược lại, $f^*$ là infimum của các hàm bậc hai, và ta lấy liên hợp.

Cho $f$ là $\mu$-lồi mạnh, và cố định $y$. Đặt $h_y(x) = f(x) - \langle x, y \rangle$. Hàm lồi $g = f - \frac{\mu}{2} \lVert \cdot \rVert^2$ nửa liên tục dưới, nên nó có một cận dưới afin $\langle \cdot, a \rangle - c$. Khi đó $h_y(x) \ge \frac{\mu}{2} \lVert x \rVert^2 - (\lVert a \rVert + \lVert y \rVert) \lVert x \rVert - c$, nên các tập mức dưới của $h_y \in \Gamma_0(H)$ bị chặn. Không gian $H$ phản xạ, và @cor:lcvf-minimizer cho một điểm cực tiểu $x = x(y)$. Với $z \in H$ và $0 < \lambda < 1$, tính lồi mạnh và $h_y((1 - \lambda) x + \lambda z) \ge h_y(x)$ cho $\lambda (h_y(z) - h_y(x)) \ge \frac{\mu}{2} \lambda (1 - \lambda) \lVert z - x \rVert^2$. Chia cho $\lambda$ và cho $\lambda \to 0$:
$$ h_y(z) \ge h_y(x(y)) + \frac{\mu}{2} \lVert z - x(y) \rVert^2 \qquad \text{với mọi } z \in H . $$ {#eq:lcvf-growth}
Vậy điểm cực tiểu là duy nhất, và $f^*(y) = -h_y(x(y))$ hữu hạn.

Bây giờ cho $y' \in H$, và viết $x = x(y)$ và $x' = x(y')$. Theo định nghĩa của $f^*$, $f^*(y') \ge \langle x, y' \rangle - f(x) = f^*(y) + \langle x, y' - y \rangle$. Mặt khác, @eq:lcvf-growth với $z = x'$ nói rằng $f(x') - \langle x', y \rangle \ge f(x) - \langle x, y \rangle + \frac{\mu}{2} \lVert x' - x \rVert^2$. Vậy
$$ f^*(y') = \langle x', y' \rangle - f(x') \le f^*(y) + \langle x, y' - y \rangle + \langle x' - x, y' - y \rangle - \frac{\mu}{2} \lVert x' - x \rVert^2 . $$
Vì $\langle x' - x, y' - y \rangle - \frac{\mu}{2} \lVert x' - x \rVert^2 \le \frac{1}{2\mu} \lVert y' - y \rVert^2$, ta được
$$ 0 \le f^*(y') - f^*(y) - \langle x(y), y' - y \rangle \le \frac{1}{2\mu} \lVert y' - y \rVert^2 . $$
Vậy $f^*$ [[frechet-derivative|khả vi Fréchet]] tại $y$ với $\nabla f^*(y) = x(y)$. Tiếp theo, cộng @eq:lcvf-growth cho $h_y$ tại $z = x'$ với @eq:lcvf-growth cho $h_{y'}$ tại $z = x$. Các giá trị của $f$ triệt tiêu, và phần còn lại là $\langle x' - x, y' - y \rangle \ge \mu \lVert x' - x \rVert^2$. Đây là @eq:lcvf-cocoercive, và cùng với bất đẳng thức Cauchy-Schwarz nó cho $\lVert x' - x \rVert \le \frac{1}{\mu} \lVert y' - y \rVert$.

Ngược lại, cho $f^*$ nhận giá trị thực và khả vi, với $\nabla f^*$ là Lipschitz với hằng số $L = \frac{1}{\mu}$. Cố định $y$ và $w$, và cho $\varphi(t) = f^*(y + t (w - y))$. Khi đó $\varphi'(t) = \langle \nabla f^*(y + t (w - y)), w - y \rangle$ liên tục, và $\lvert \varphi'(t) - \varphi'(0) \rvert \le L t \lVert w - y \rVert^2$. Lấy tích phân trên $[0, 1]$, ta được [[descent-lemma|bổ đề giảm]]
$$ f^*(w) \le q_y(w) = f^*(y) + \langle \nabla f^*(y), w - y \rangle + \frac{L}{2} \lVert w - y \rVert^2 , $$
với dấu bằng tại $w = y$. Vậy $f^* = \inf_y q_y$. Liên hợp của một infimum là supremum của các hàm liên hợp, vì hai supremum đổi chỗ được cho nhau. Với $v = w - y$ và $p = \nabla f^*(y)$, ta tìm được
$$ q_y^*(x) = \langle x, y \rangle - f^*(y) + \sup_v \big( \langle x - p, v \rangle - \frac{L}{2} \lVert v \rVert^2 \big) = \langle x, y \rangle - f^*(y) + \frac{\mu}{2} \lVert x - p \rVert^2 . $$
Khi đó $q_y^*(x) - \frac{\mu}{2} \lVert x \rVert^2 = \langle x, y - \mu p \rangle - f^*(y) + \frac{\mu}{2} \lVert p \rVert^2$, là afin theo $x$. Theo @thm:lcvf-fenchel-moreau, $f = f^{**} = \sup_y q_y^*$. Vậy $f - \frac{\mu}{2} \lVert \cdot \rVert^2$ là supremum của các hàm afin, và nó lồi.
:::

::: example ex:lcvf-strong-smooth (Một điểm gãy và một đoạn thẳng)
Cho $f(x) = \lvert x \rvert + \frac12 x^2$ trên $\mathbb{R}$. Theo @thm:lcvf-inf-conv-conjugate, $(\iota_{[-1, 1]} \mathbin{\square} \frac12 y^2)^* = \lvert x \rvert + \frac12 x^2 = f$. Hàm $\iota_{[-1, 1]} \mathbin{\square} \frac12 y^2$ là $\frac12 d_{[-1, 1]}(y)^2 = \frac12 ((\lvert y \rvert - 1)_+)^2$. Nó liên tục và lồi, nên @thm:lcvf-fenchel-moreau cho $f^* = \frac12 ((\lvert y \rvert - 1)_+)^2$. Đạo hàm của nó là $\operatorname{sign}(y) (\lvert y \rvert - 1)_+$, với hằng số Lipschitz $1$, như định lý nói với $\mu = 1$ (@fig:lcvf-strong-smooth).

Với một toán tử tự liên hợp bị chặn $A$ có $\langle A x, x \rangle \ge \alpha \lVert x \rVert^2$, hàm $\frac12 \langle A x, x \rangle$ là $\alpha$-lồi mạnh. Hàm liên hợp $\frac12 \langle A^{-1} y, y \rangle$ của nó, lấy từ bảng, có gradient $A^{-1} y$, và $\lVert A^{-1} \rVert \le \frac{1}{\alpha}$.
:::

::: figure fig:lcvf-strong-smooth {fig=c17-lcvf-strong-smooth width=0.95}
(a) Hàm $f(x) = \lvert x \rvert + \frac12 x^2$, là $1$-lồi mạnh và có một điểm gãy tại $0$. (b) Hàm liên hợp $f^*(y) = \frac12 ((\lvert y \rvert - 1)_+)^2$ của nó, bằng $0$ trên $[-1, 1]$ và có đạo hàm với hằng số Lipschitz $1$. Đoạn thẳng của $f^*$ là tập $[-1, 1]$ gồm các độ dốc tại điểm gãy của $f$.
:::

Tính lồi ngặt là chưa đủ. Hàm $\frac14 x^4$ lồi ngặt và không lồi mạnh. Hàm liên hợp $\frac34 \lvert y \rvert^{4/3}$ của nó có đạo hàm $\operatorname{sign}(y) \lvert y \rvert^{1/3}$, không có hằng số Lipschitz nào gần $0$.

## Định lý Baillon-Haddad

::: theorem thm:lcvf-baillon-haddad (Định lý Baillon-Haddad) {lean="none: phát biểu được để lại cho một lượt làm sau"}
Cho $f \colon H \to \mathbb{R}$ lồi và khả vi Fréchet, và cho $\nabla f$ có hằng số Lipschitz $L > 0$. Khi đó với mọi $x, y \in H$,
$$ \langle \nabla f(x) - \nabla f(y), x - y \rangle \ge \frac{1}{L} \lVert \nabla f(x) - \nabla f(y) \rVert^2 . $$
:::

::: proof
Vì $f$ liên tục, $f \in \Gamma_0(H)$, nên $\varphi = f^* \in \Gamma_0(H)$ và $\varphi^* = f$ theo @thm:lcvf-fenchel-moreau. Chiều ngược lại của @thm:lcvf-strong-smooth, áp dụng cho $\varphi$ với $\mu = \frac1L$, cho thấy $\varphi$ là $\frac1L$-lồi mạnh. Chiều thuận, áp dụng cho $\varphi$, cho @eq:lcvf-cocoercive với $\nabla \varphi^* = \nabla f$ và $\mu = \frac1L$. Đây là điều cần chứng minh.
:::

Khi không có tính lồi, bất đẳng thức không còn đúng. Hàm $f(x) = -\frac12 x^2$ trên $\mathbb{R}$ có $\nabla f(x) = -x$, với $L = 1$. Nhưng $\langle \nabla f(x) - \nabla f(y), x - y \rangle = -(x - y)^2$, nhỏ hơn $(x - y)^2$ khi $x \ne y$. Bất đẳng thức nói rằng $\nabla f$ là đồng bức, một tính chất mạnh hơn cận Lipschitz.

::: check chk:lcvf-strong-smooth
(a) Cho $f(x) = \frac12 x^2$ với $x \ge 0$ và $f(x) = +\infty$ với $x < 0$. Tìm $f^*$, và kiểm tra rằng đạo hàm của nó có hằng số Lipschitz $1$. (b) Với $f(x) = \frac12 (x_1^2 + 3 x_2^2)$ trên $\mathbb{R}^2$, tìm $L$ nhỏ nhất, và kiểm tra trực tiếp bất đẳng thức của @thm:lcvf-baillon-haddad.
:::
