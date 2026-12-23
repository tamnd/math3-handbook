---
title: "Các toán tử bậc thang"
source: content/N12-spectral-theory/10-schrodinger-operators/02-schr-ladder.md
source_hash: "ee873d80"
translator: agent
reviewed_by: ""
---

**Dao động tử điều hòa lượng tử** là $H = -\frac{d^2}{dx^2} + x^2$, trước hết xét trên $\mathcal{S}(\mathbb{R})$. Trên $\mathcal{S}(\mathbb{R})$ đặt
$$ a = \frac{1}{\sqrt 2} \Big( x + \frac{d}{dx} \Big) , \qquad a^* = \frac{1}{\sqrt 2} \Big( x - \frac{d}{dx} \Big) . $$ {#eq:schr-ladder}
Cả hai biến $\mathcal{S}(\mathbb{R})$ vào chính nó, và tích phân từng phần cho $\langle a f, g \rangle = \langle f, a^* g \rangle$ với $f, g \in \mathcal{S}(\mathbb{R})$. Toán tử $a$ là **toán tử hủy hạt** và $a^*$ là **toán tử sinh hạt**; gọi chung là các toán tử bậc thang. N8 đã dùng cặp $C, D$ của @eq:uncp-ladder, đó cũng là cặp này sau một phép đổi tỉ lệ.

::: proposition prop:schr-ladder (Các toán tử bậc thang)
Trên $\mathcal{S}(\mathbb{R})$, với $[a, a^*] = a a^* - a^* a$:

1. $[a, a^*] = 1$;
2. $H = 2 a^* a + 1 = 2 a a^* - 1$;
3. $H a^* = a^* (H + 2)$ và $H a = a (H - 2)$.
:::

::: proof
Với $f \in \mathcal{S}(\mathbb{R})$,
$$ 2 a a^* f = (x + \tfrac{d}{dx})(x f - f') = x^2 f - x f' + f + x f' - f'' = -f'' + x^2 f + f , $$
$$ 2 a^* a f = (x - \tfrac{d}{dx})(x f + f') = x^2 f + x f' - f - x f' - f'' = -f'' + x^2 f - f . $$
Hiệu của hai dòng cho phần 1, và mỗi dòng cho một dạng của phần 2. Với phần 3, các phần 1 và 2 cho $H a^* = 2 a^* (a a^*) + a^* = 2 a^* (a^* a + 1) + a^* = a^* (H + 2)$, và $H a = (2 a a^* - 1) a = a (2 a^* a - 1) = a (H - 2)$.
:::

Phần 3 là cái thang: nếu $H f = \lambda f$ thì $H a^* f = (\lambda + 2) a^* f$ và $H a f = (\lambda - 2) a f$. Việc đi xuống phải dừng lại, vì $\langle f, H f \rangle = \lVert f' \rVert^2 + \lVert x f \rVert^2 > 0$ với $f \ne 0$. Nó dừng ở một hàm có $a \varphi_0 = 0$, tức là $\varphi_0' = -x \varphi_0$, nên $\varphi_0(x) = \pi^{-1/4} e^{-x^2/2}$, được chuẩn hóa nhờ $\int e^{-x^2} \, dx = \sqrt\pi$. Để đi lên, đặt
$$ \varphi_n = \frac{1}{\sqrt{n!}} (a^*)^n \varphi_0 , \qquad n \ge 0 . $$ {#eq:schr-phi}
Khi đó $a^* \varphi_n = \sqrt{n+1} \, \varphi_{n+1}$ theo định nghĩa, và $a \varphi_n = \sqrt n \, \varphi_{n-1}$ bằng quy nạp: theo phần 1,
$$ a \varphi_{n+1} = \frac{(a^* a + 1) \varphi_n}{\sqrt{n+1}} = \frac{\sqrt n \, a^* \varphi_{n-1} + \varphi_n}{\sqrt{n+1}} = \sqrt{n+1} \, \varphi_n . $$
Vậy $H \varphi_n = (2 a^* a + 1) \varphi_n = (2n + 1) \varphi_n$, và $\lVert \varphi_{n+1} \rVert^2 = \langle \varphi_n, a a^* \varphi_n \rangle / (n + 1) = \lVert \varphi_n \rVert^2$. Các vectơ riêng của toán tử đối xứng $H$ ứng với các trị riêng khác nhau thì trực giao, nên các $\varphi_n$ là trực chuẩn. Theo @eq:plch-hermite-step, $(x - \frac{d}{dx})(H_n(x) e^{-x^2/2}) = H_{n+1}(x) e^{-x^2/2}$ với các đa thức Hermite $H_n$ của N8, nên
$$ \varphi_n(x) = \big( 2^n n! \sqrt\pi \big)^{-1/2} H_n(x) \, e^{-x^2/2} . $$ {#eq:schr-hermite}
Các hàm Hermite này không phải là các hàm $h_n$ của @def:plch-hermite, vốn gắn với $e^{-\pi x^2}$. @fig:schr-ladder vẽ chúng trên các mức của chúng.

::: figure fig:schr-ladder {fig=n12-schr-ladder width=0.95}
Thế $x^2$, các mức $2n + 1$ với $n = 0, \ldots, 4$, và trên mỗi mức là hàm Hermite $\varphi_n$, vẽ đúng tỉ lệ ở phía trên mức đó. Các mũi tên ở bên phải là $a^*$, nâng một mức lên $2$ đơn vị, và $a$, hạ nó xuống; $a$ đưa $\varphi_0$ về $0$.
:::

::: example ex:schr-first-hermite (Ba hàm Hermite đầu tiên)
Từ $\varphi_0 = \pi^{-1/4} e^{-x^2/2}$ và $\varphi_0' = -x \varphi_0$, ta có $\varphi_1 = a^* \varphi_0 = \frac{1}{\sqrt 2} (x \varphi_0 + x \varphi_0) = \sqrt 2 \, x \varphi_0$. Tiếp theo, $(x - \frac{d}{dx})(x \varphi_0) = x^2 \varphi_0 - \varphi_0 + x^2 \varphi_0 = (2x^2 - 1) \varphi_0$, nên
$$ \varphi_1(x) = \frac{\sqrt 2 \, x}{\pi^{1/4}} e^{-x^2/2} , \qquad \varphi_2(x) = \frac{a^* \varphi_1}{\sqrt 2} = \frac{2x^2 - 1}{\sqrt 2 \, \pi^{1/4}} e^{-x^2/2} . $$
Chúng khớp với @eq:schr-hermite khi $H_1 = 2x$ và $H_2 = 4x^2 - 2$.
:::

N8 cho thấy không có gì khác trong phổ. Đặt $(V f)(y) = (2\pi)^{-1/4} f(y / \sqrt{2\pi})$. Phép thế $y = \sqrt{2\pi} \, x$ cho thấy $V$ là unita trên $L^2(\mathbb{R})$ và biến $\mathcal{S}(\mathbb{R})$ lên chính nó. Với $A = -\frac{d^2}{dx^2} + 4\pi^2 x^2$, toán tử của @prop:uncp-oscillator và @prop:spub-oscillator, quy tắc đạo hàm của hàm hợp cho $V A V^{-1} = 2\pi H$ trên $\mathcal{S}(\mathbb{R})$. Theo @def:plch-hermite, $V e_n$ là một bội dương của $H_n(y) e^{-y^2/2}$ và là một vectơ đơn vị, nên $V e_n = \varphi_n$.

::: corollary cor:schr-oscillator-spectrum (Phổ của dao động tử)
Bao đóng $\bar H$ của $H$ trên $\mathcal{S}(\mathbb{R})$ là tự liên hợp. Các $\varphi_n$ lập thành một cơ sở trực chuẩn của $L^2(\mathbb{R})$, $\bar H \varphi_n = (2n + 1) \varphi_n$, và
$$ \sigma(\bar H) = \{ 2n + 1 : n \ge 0 \} , $$
trong đó mỗi trị riêng là đơn. Với một hàm Borel $f$, $f(\bar H) u = \sum_{n \ge 0} f(2n + 1) \langle \varphi_n, u \rangle \varphi_n$ trên $D(f(\bar H)) = \{ u : \sum_n |f(2n + 1)|^2 |\langle \varphi_n, u \rangle|^2 < \infty \}$.
:::

::: proof
Ánh xạ $V$ biến đồ thị của $A$ trên $\mathcal{S}(\mathbb{R})$ lên đồ thị của $2\pi H$, nên nó biến các bao đóng lên nhau, và $\bar H = (2\pi)^{-1} V \bar A V^{-1}$. Theo @prop:spub-oscillator, $\bar A$ tự liên hợp với các vectơ riêng $e_n$, các trị riêng $2\pi(2n + 1)$, cùng với phổ và phép tính hàm tương ứng; $V$ chuyển những điều này sang $\bar H$, với $V e_n = \varphi_n$. Các $\varphi_n$ lập thành một cơ sở vì các $e_n$ lập thành một cơ sở (@thm:plch-hermite-basis). Một vectơ riêng ứng với $2n + 1$ trực giao với mọi $\varphi_m$ có $m \ne n$, nên nó là một bội của $\varphi_n$.
:::

Trong cơ học lượng tử, $2n + 1$ là năng lượng của trạng thái thứ $n$, và $a^*$ thêm vào một lượng tử năng lượng bằng $2$.

::: check chk:schr-ladder
1. Chứng minh rằng $x \varphi_n = \frac{1}{\sqrt 2} \big( \sqrt n \, \varphi_{n-1} + \sqrt{n+1} \, \varphi_{n+1} \big)$.
2. Vì sao không có $f \ne 0$ nào trong $L^2(\mathbb{R})$ thỏa mãn $a^* f = 0$?
:::
