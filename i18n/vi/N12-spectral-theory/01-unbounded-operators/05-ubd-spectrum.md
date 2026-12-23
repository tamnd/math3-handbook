---
title: "Phổ và giải thức"
source: content/N12-spectral-theory/01-unbounded-operators/05-ubd-spectrum.md
source_hash: "8048596b"
translator: agent
reviewed_by: ""
---

Với một toán tử bị chặn, phổ là một tập compact không rỗng (@thm:sptr-closed-bounded, @thm:sptr-nonempty). Với một toán tử không bị chặn, định nghĩa vẫn như vậy, nhưng cả hai tính chất đều không còn đúng. Đạo hàm trên $[0, 1]$ có phổ rỗng với một điều kiện biên và có phổ $\mathbb{C}$ khi không có điều kiện nào.

## Định nghĩa

::: definition def:ubd-spectrum (Phổ của toán tử đóng)
Cho $A$ là một toán tử trong $\mathcal{H}$. Một số $z \in \mathbb{C}$ thuộc tập giải $\rho(A)$ nếu $z - A$ là một song ánh từ $D(A)$ lên $\mathcal{H}$ có nghịch đảo bị chặn
$$ R(z) = (z - A)^{-1} \colon \mathcal{H} \to D(A) \subset \mathcal{H} . $$ {#eq:ubd-resolvent}
Phần bù $\sigma(A) = \mathbb{C} \setminus \rho(A)$ là phổ của $A$. Khi $A$ đóng, nghịch đảo bị chặn ngay khi nó tồn tại, theo @prop:ubd-closed-inverse áp dụng cho toán tử đóng $z - A$. Vậy **phổ của toán tử đóng** $A$ là tập các $z$ mà $z - A$ không là một song ánh từ $D(A)$ lên $\mathcal{H}$.
:::

Ở đây $z - A$ là toán tử $x \mapsto z x - A x$ trên $D(A)$. Các trị riêng là các $z$ mà $z - A$ không là đơn ánh, và các phần điểm, liên tục và dư của $\sigma(A)$ được định nghĩa như trong @def:sptr-parts.

::: proposition prop:ubd-not-closed (Các toán tử không đóng)
Nếu $\rho(A)$ không rỗng, thì $A$ đóng. Vậy một toán tử không đóng có $\sigma(A) = \mathbb{C}$.
:::

::: proof
Cho $z \in \rho(A)$. Toán tử bị chặn $R(z)$ trên $\mathcal{H}$ là đóng, nên đồ thị của nghịch đảo $z - A$ của nó, tức đồ thị của $R(z)$ với các tọa độ đổi chỗ, cũng đóng. Nếu $x_n \in D(A)$, $x_n \to x$ và $A x_n \to y$, thì $(z - A) x_n \to z x - y$, nên $x \in D(A)$ và $z x - A x = z x - y$, tức là $A x = y$.
:::

Theo @ex:ubd-cc-not-closed, đạo hàm $A_c$ trên $C_c^\infty(0, 1)$ có $\sigma(A_c) = \mathbb{C}$ vì nó không đóng. Vì vậy một toán tử đóng hóa được được nghiên cứu qua bao đóng của nó.

## Giải thức

::: theorem thm:ubd-resolvent-analytic (Giải thức là giải tích)
Cho $A$ đóng và $w \in \rho(A)$.

1. Nếu $|z - w| < 1 / \lVert R(w) \rVert$, thì $z \in \rho(A)$ và
$$ R(z) = \sum_{k=0}^{\infty} (w - z)^k R(w)^{k+1} . $$ {#eq:ubd-resolvent-series}
Vậy $\rho(A)$ mở, $\sigma(A)$ đóng, và $\lVert R(w) \rVert \ge 1 / \operatorname{dist}(w, \sigma(A))$.
2. Với $z, w \in \rho(A)$, ta có đồng nhất thức giải thức:
$$ R(z) - R(w) = (w - z) R(z) R(w) , $$ {#eq:ubd-resolvent-identity}
và $R(z) R(w) = R(w) R(z)$.
3. Ánh xạ $z \mapsto R(z)$ là giải tích trên $\rho(A)$, với đạo hàm $R'(z) = -R(z)^2$.
:::

::: proof
1. Trên $D(A)$,
$$ z - A = (z - w) + (w - A) = \big( I - (w - z) R(w) \big) (w - A) . $$
Toán tử $T = (w - z) R(w)$ bị chặn với $\lVert T \rVert < 1$, nên $I - T$ là một song ánh của $\mathcal{H}$ với nghịch đảo $\sum_k T^k$ (@thm:sptr-closed-bounded với $z = 1$). Và $w - A$ là một song ánh từ $D(A)$ lên $\mathcal{H}$. Vậy $z - A$ là một song ánh từ $D(A)$ lên $\mathcal{H}$, với nghịch đảo bị chặn $R(w) (I - T)^{-1} = \sum_k (w - z)^k R(w)^{k+1}$. Đĩa mở tâm $w$ bán kính $1 / \lVert R(w) \rVert$ nằm trong $\rho(A)$, điều này cho tập mở và cận của khoảng cách.

2. Như trong @prop:sptr-resolvent-identity: $R(w)$ biến $\mathcal{H}$ vào $D(A)$, và $R(z) (z - A) x = x$ với $x \in D(A)$. Vậy
$$ R(z) - R(w) = R(z) \big( (w - A) - (z - A) \big) R(w) = (w - z) R(z) R(w) . $$
Đổi chỗ $z$ và $w$ cho $R(w) - R(z) = (z - w) R(w) R(z)$, và cộng hai đồng nhất thức cho $R(z) R(w) = R(w) R(z)$ khi $z \ne w$.

3. Theo @eq:ubd-resolvent-series, $R$ là một chuỗi lũy thừa của $z - w$ với các hệ số là các toán tử bị chặn, hội tụ theo chuẩn ở gần mỗi $w$. Hệ số của $(z - w)^1$ trong chuỗi là $-R(w)^2$.
:::

Chứng minh không cần cận nào của $A$, vì $w - A$ được lấy nghịch đảo trọn vẹn. Điều không còn đúng là cận $\lVert R(z) \rVert \le 1/(|z| - \lVert A \rVert)$ của N7, cận đã làm cho phổ bị chặn và không rỗng.

## Ba đạo hàm

::: proposition prop:ubd-spectrum-examples (Phổ rỗng, phổ rời rạc và phổ đầy)
Với các toán tử của @eq:ubd-four-domains trên $L^2(0, 1)$:

1. $\sigma(A_0) = \varnothing$, và với mọi $z \in \mathbb{C}$
$$ R(z) f(x) = - \int_0^x e^{z (x - s)} f(s) \, ds . $$ {#eq:ubd-volterra-resolvent}
2. $\sigma(A_{max}) = \mathbb{C}$, và mọi $z$ là một trị riêng, với vectơ riêng $e^{z x}$.
3. $\sigma(A_{per}) = 2 \pi i \mathbb{Z}$, và mỗi $2 \pi i k$ là một trị riêng, với vectơ riêng $e^{2 \pi i k x}$.
4. $\sigma(A_c) = \mathbb{C}$.
:::

::: proof
1. Cho $f \in L^2(0, 1)$ và cho $u = R(z) f$ xác định bởi @eq:ubd-volterra-resolvent. Khi đó $u(x) = -e^{z x} \int_0^x e^{-z s} f(s) \, ds$ liên tục tuyệt đối với $u(0) = 0$, và theo @thm:ldiff-ftc
$$ u'(x) = -f(x) + z u(x) $$
hầu khắp nơi. Vậy $u' \in L^2$, $u \in D(A_0)$ và $(z - A_0) u = f$. Nếu $(z - A_0) u = 0$ với $u \in D(A_0)$, thì $(e^{-z x} u)' = 0$, nên $e^{-z x} u$ là hằng và bằng $u(0) = 0$. Do đó $z - A_0$ là một song ánh, và $z \in \rho(A_0)$ vì $A_0$ đóng (@ex:ubd-derivative-closed).

2. Hàm $e^{z x}$ nằm trong $H^1(0, 1)$ với $(e^{z x})' = z e^{z x}$, nên $(z - A_{max}) e^{z x} = 0$.

3. Hàm $e^{z x}$ thỏa $u(0) = u(1)$ đúng khi $e^z = 1$, tức là $z \in 2 \pi i \mathbb{Z}$. Mọi nghiệm của $u' = z u$ là một bội của $e^{z x}$, nên đây là các trị riêng. Cho $e^z \ne 1$ và $f \in L^2(0, 1)$. Cho $R_0$ là giải thức của phần 1. Các nghiệm của $(z - A_{max}) u = f$ sai khác nhau các phần tử của hạt nhân của $z - A_{max}$, nên chúng là các hàm $u = R_0 f + c e^{z x}$ với $c \in \mathbb{C}$. Một $u$ như vậy nằm trong $D(A_{per})$ đúng khi $u(0) = c$ bằng $u(1) = (R_0 f)(1) + c e^z$, tức là khi
$$ c (1 - e^z) = (R_0 f)(1) , $$
phương trình này có đúng một nghiệm $c$. Vậy $z - A_{per}$ là một song ánh, và $z \in \rho(A_{per})$ vì $A_{per}$ đóng.

4. $A_c$ không đóng (@ex:ubd-cc-not-closed), nên đây là @prop:ubd-not-closed.
:::

Bốn toán tử chỉ khác nhau ở miền xác định. Điều kiện $u(0) = 0$ loại bỏ mọi trị riêng của $A_{max}$, và $u(0) = u(1)$ đưa trở lại một tập rời rạc. @exr:ubd-boundary-spectrum dời tập này bằng điều kiện $u(0) = \alpha u(1)$.

## Giải thức lớn đến đâu

Phổ của $A_0$ là rỗng, nhưng giải thức của nó không nhỏ. Cho $z = a + i b$ và cho $U$ là phép nhân với $e^{i b x}$, phép này unita trên $L^2(0, 1)$. Từ @eq:ubd-volterra-resolvent, $R(z) = U R(a) U^{-1}$, nên $\lVert R(z) \rVert$ chỉ phụ thuộc $a = \operatorname{Re} z$. Tại $a = 0$, $-R(0)$ là toán tử Volterra $f \mapsto \int_0^x f$ (@def:bop-volterra), có chuẩn $2/\pi$ (@ex:bop-volterra-norm). Với $a < 0$, nhân tích phân suy giảm và chuẩn dần tới $0$ như $1/|a|$. Với $a > 0$, nhân tích phân $e^{a (x - s)}$ đạt $e^{a}$ tại góc $x = 1$, $s = 0$, và
$$ \lVert R(z) \rVert \sim \frac{e^{a}}{2 a} \qquad (a = \operatorname{Re} z \to \infty) , $$ {#eq:ubd-resolvent-growth}
như @exr:ubd-resolvent-norm cho thấy (@fig:ubd-resolvent). Vậy $\lVert R(z) \rVert$ rất lớn, dù phổ là rỗng. Với một toán tử chuẩn tắc bị chặn, và với các toán tử tự liên hợp của Chương 4, $\lVert R(z) \rVert = 1 / \operatorname{dist}(z, \sigma(A))$.

::: figure fig:ubd-resolvent {fig=n12-ubd-resolvent width=0.85}
Chuẩn của giải thức $R(z)$ của $A_0$ theo $a = \operatorname{Re} z$, trên thang lôgarit. Các đường cong đứt nét là $e^{a}/(2a)$ và $1/|a|$, và chấm là chuẩn $2/\pi$ của toán tử Volterra.
:::

::: check chk:ubd-spectrum
1. Vì sao $\sigma(A) = \mathbb{C}$ với mọi toán tử $A$ không đóng hóa được?
2. Cho $A$ đóng với $\rho(A) \ne \varnothing$. Chứng minh rằng $R(z)$ là đơn ánh, với ảnh $D(A)$.
3. $\sigma(A_0 + 5)$ là gì, với $A_0 + 5$ là toán tử $u \mapsto u' + 5 u$ trên $D(A_0)$?
:::
