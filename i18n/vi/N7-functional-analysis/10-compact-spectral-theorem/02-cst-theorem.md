---
title: "Định lý phổ"
source: content/N7-functional-analysis/10-compact-spectral-theorem/02-cst-theorem.md
source_hash: "158eb145"
translator: agent
reviewed_by: ""
---

Trong mục này $H \ne \{0\}$, và $T \in B(H)$ là compact và tự liên hợp, nên $\langle x, T y \rangle = \langle T x, y \rangle$ với mọi $x, y \in H$. Khi đó $\langle x, T x \rangle$ là số thực với mỗi $x$. Chứng minh gồm bốn bước.

## Bước 1: một trị riêng có môđun lớn nhất

Với một ma trận đối xứng, giá trị lớn nhất và giá trị nhỏ nhất của $\langle x, A x \rangle$ trên mặt cầu đơn vị là các trị riêng, và chúng đạt được tại các vectơ riêng. @fig:cst-quadratic-form minh họa điều này cho
$$ A = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix} , \qquad \langle x, A x \rangle = 1 + 2 \sin 2\theta \quad \text{với } x = (\cos\theta, \sin\theta) . $$
Giá trị lớn nhất $3$ đạt được tại $\theta = \pi/4$, trên vectơ riêng $(1, 1)/\sqrt2$, và giá trị nhỏ nhất $-1$ đạt được tại $\theta = 3\pi/4$, trên vectơ riêng $(-1, 1)/\sqrt2$. Vậy $\lVert A \rVert = 3$, môđun lớn nhất của một trị riêng.

::: figure fig:cst-quadratic-form {fig=n7-cst-quadratic-form width=0.95}
Ma trận đối xứng $A$ với các hàng $(1, 2)$ và $(2, 1)$. Bên trái: đường tròn đơn vị và ảnh của nó qua $A$, một elip có các trục nằm dọc theo các vectơ riêng (các mũi tên). Bên phải: $\langle x, A x \rangle$ với $x = (\cos\theta, \sin\theta)$, $0 \le \theta \le \pi$, cùng các giá trị cực trị của nó (các chấm).
:::

Trên một không gian vô hạn chiều, cận trên đúng của $|\langle x, T x \rangle|$ có thể không đạt được. Thay vào đó, tính compact của $T$ cho ta vectơ riêng.

::: proposition prop:cst-norm-eigenvalue (Một trị riêng có môđun lớn nhất)
Cho $T \in B(H)$ là compact và tự liên hợp. Khi đó $\lVert T \rVert$ hoặc $-\lVert T \rVert$ là một trị riêng của $T$.
:::

::: proof
Nếu $T = 0$, thì mỗi $x \ne 0$ là một vectơ riêng ứng với $0 = \lVert T \rVert$. Cho $T \ne 0$. Theo @prop:sptr-numerical-norm, có các vectơ đơn vị $x_n$ với $|\langle x_n, T x_n \rangle| \to \lVert T \rVert$. Chứng minh của mệnh đề đó chỉ dùng đẳng thức hình bình hành và $\langle x, T y \rangle = \langle T x, y \rangle$, nên nó cũng đúng với vô hướng thực. Các số $\langle x_n, T x_n \rangle$ là số thực, nên một dãy con dần tới $\mu = \lVert T \rVert$ hoặc tới $\mu = -\lVert T \rVert$. Ta giữ dãy con này. Khi đó
$$ \lVert T x_n - \mu x_n \rVert^2 = \lVert T x_n \rVert^2 - 2 \mu \langle x_n, T x_n \rangle + \mu^2 \le 2 \mu^2 - 2 \mu \langle x_n, T x_n \rangle \to 0 . $$
Vì $T$ compact và $(x_n)$ bị chặn, một dãy con nữa có $T x_{n_k} \to y$. Khi đó cũng có $\mu x_{n_k} \to y$, nên $\lVert y \rVert = |\mu| > 0$. Theo tính liên tục, $T y = \lim T(\mu x_{n_k}) = \mu y$. Vậy $\mu$ là một trị riêng với vectơ riêng $y$.
:::

::: lean prop:cst-norm-eigenvalue
:::

Với $K$, mệnh đề này cho trị riêng $\lVert K \rVert = 1/\pi^2$ của @exr:bop-k-norm. Với vô hướng phức, còn có một con đường thứ hai. Theo @thm:sptr-self-adjoint, các đầu mút của $W(T)$ nằm trong $\sigma(T)$, và theo @prop:sptr-numerical-norm, đầu mút có môđun lớn hơn là $\lVert T \rVert$ hoặc $-\lVert T \rVert$. Với $T \ne 0$, phần 1 của @thm:fred-spectrum cho thấy nó là một trị riêng.

## Bước 2: các phần bù bất biến

::: proposition prop:cst-invariant (Các phần bù trực giao bất biến)
Cho $T \in B(H)$ là tự liên hợp, và cho $E \subseteq H$ là một không gian con với $T(E) \subseteq E$. Khi đó $T(E^\perp) \subseteq E^\perp$. Nếu thêm nữa $T$ compact, thì thu hẹp của $T$ lên không gian con đóng $E^\perp$ là một toán tử tự liên hợp compact trên không gian Hilbert $E^\perp$.
:::

::: proof
Cho $y \in E^\perp$ và $x \in E$. Khi đó $T x \in E$, nên $\langle x, T y \rangle = \langle T x, y \rangle = 0$. Do đó $T y \in E^\perp$. Thu hẹp $S$ của $T$ lên $E^\perp$ thỏa mãn $\langle x, S y \rangle = \langle S x, y \rangle$ với $x, y \in E^\perp$, nên nó tự liên hợp. Hình cầu đơn vị của $E^\perp$ nằm trong hình cầu đơn vị của $H$, nên ảnh của nó qua $S$ là compact tương đối trong $H$. Vì $E^\perp$ đóng, bao đóng của ảnh này nằm trong $E^\perp$, và nó compact ở đó.
:::

::: lean prop:cst-invariant
:::

## Bước 3: một dãy các vectơ riêng

Cho $\mu_1$ là trị riêng của @prop:cst-norm-eigenvalue, với $|\mu_1| = \lVert T \rVert$, và cho $e_1$ là một vectơ riêng đơn vị ứng với nó. Nếu $\mu_1 = 0$, thì $T = 0$, và ta dừng lại. Nếu không, đặt $H_1 = \{ e_1 \}^\perp$. Bao tuyến tính của $e_1$ là bất biến, nên theo @prop:cst-invariant, thu hẹp $T_1$ của $T$ lên $H_1$ là compact và tự liên hợp. Áp dụng @prop:cst-norm-eigenvalue cho $T_1$. Ta được một vectơ đơn vị $e_2 \in H_1$ với $T e_2 = \mu_2 e_2$ và $|\mu_2| = \lVert T_1 \rVert \le |\mu_1|$.

Tiếp tục theo cùng cách đó. Sau $n$ bước, ta có các vectơ riêng trực chuẩn $e_1, \dots, e_n$, với
$$ T e_k = \mu_k e_k , \qquad |\mu_k| = \lVert T_{k-1} \rVert , \qquad |\mu_1| \ge |\mu_2| \ge \cdots \ge |\mu_n| > 0 , $$
trong đó $T_k$ là thu hẹp của $T$ lên $H_k = \{ e_1, \dots, e_k \}^\perp$ và $T_0 = T$. Quá trình dừng lại khi $T_n = 0$ hoặc khi $H_n = \{0\}$. Nếu không, nó cho một dãy trực chuẩn vô hạn. Khi đó $\mu_n \to 0$. Thật vậy, với $n \ne m$,
$$ \lVert T e_n - T e_m \rVert^2 = \lVert \mu_n e_n - \mu_m e_m \rVert^2 = \mu_n^2 + \mu_m^2 . $$
Dãy $(T e_n)$ có một dãy con hội tụ, vì $T$ compact. Dọc theo dãy con đó, vế trái dần tới $0$, nên $\mu_n^2 \to 0$ dọc theo dãy con. Vì $|\mu_n|$ giảm, ta có $\mu_n \to 0$.

## Bước 4: khai triển

::: theorem thm:cst-spectral (Định lý phổ cho toán tử tự liên hợp compact)
Cho $H$ là một không gian Hilbert trên $\mathbb{R}$ hoặc $\mathbb{C}$, và cho $T \in B(H)$ là compact và tự liên hợp. Tồn tại một dãy trực chuẩn $(e_n)$ trong $H$, hữu hạn hoặc vô hạn, và các số thực $\mu_n \ne 0$ với $T e_n = \mu_n e_n$ và $|\mu_1| \ge |\mu_2| \ge \cdots$, sao cho:

1. nếu dãy là vô hạn, thì $\mu_n \to 0$;
2. với mỗi $x \in H$,
$$ T x = \sum_{n} \mu_n \langle e_n, x \rangle \, e_n ; $$ {#eq:cst-expansion}
3. $H$ là tổng trực giao của $\ker T$ và bao tuyến tính đóng của các $e_n$;
4. mỗi trị riêng $\mu \ne 0$ của $T$ bằng một $\mu_n$ nào đó, và không gian riêng của nó được sinh bởi hữu hạn các $e_n$ với $\mu_n = \mu$.
:::

::: proof
Lấy $e_n$ và $\mu_n$ từ Bước 3. Phần 1 đã được chứng minh ở đó. Với phần 2, cho $x \in H$ và đặt
$$ y_N = x - \sum_{n \le N} \langle e_n, x \rangle \, e_n . $$
Khi đó $y_N \in H_N$, và $\lVert y_N \rVert \le \lVert x \rVert$ theo bất đẳng thức Bessel. Vì $T e_n = \mu_n e_n$,
$$ \Big\lVert T x - \sum_{n \le N} \mu_n \langle e_n, x \rangle \, e_n \Big\rVert = \lVert T y_N \rVert \le \lVert T_N \rVert \, \lVert y_N \rVert \le \lVert T_N \rVert \, \lVert x \rVert . $$
Nếu dãy dừng tại $N$, thì $T_N = 0$ hoặc $H_N = \{0\}$, và vế phải bằng $0$. Nếu không, $\lVert T_N \rVert = |\mu_{N+1}| \to 0$. Điều này chứng minh @eq:cst-expansion.

Với phần 3, đặt $P x = \sum_n \langle e_n, x \rangle e_n$, phép chiếu trực giao lên bao tuyến tính đóng $E$ của các $e_n$ (@thm:hilb-parseval áp dụng trong $E$). Theo @eq:cst-expansion và tính liên tục của $T$, $T(x - P x) = T x - \sum_n \mu_n \langle e_n, x \rangle e_n = 0$. Vậy $x = P x + (x - P x)$ với $x - P x \in \ker T$. Ngược lại, mỗi $z \in \ker T$ đều trực giao với $E$, vì $\langle e_n, z \rangle = \langle T e_n, z \rangle / \mu_n = \langle e_n, T z \rangle / \mu_n = 0$.

Với phần 4, cho $T x = \mu x$ với $\mu \ne 0$. Khi đó $x = T x / \mu$ nằm trong $E$ theo @eq:cst-expansion, và tích trong của @eq:cst-expansion với $e_m$ cho $(\mu_m - \mu) \langle e_m, x \rangle = 0$. Vậy $x$ là một tổ hợp của hữu hạn các $e_m$ với $\mu_m = \mu$.
:::

::: lean thm:cst-spectral
:::

Kết quả này được gọi là **định lý phổ cho toán tử tự liên hợp compact**. Nó đúng mà không cần giả thiết $H$ khả li. Dãy $(\mu_n)$ liệt kê mỗi trị riêng khác không đúng bằng số lần là số chiều của không gian riêng của nó, một số hữu hạn. Đây lại là các phần 1 và 2 của @thm:fred-spectrum, giờ có thêm một chứng minh cho cả vô hướng thực. @fig:cst-steps minh họa bốn bước trong $\mathbb{R}^3$.

::: figure fig:cst-steps {fig=n7-cst-steps width=0.5}
Bốn bước cho một ma trận đối xứng cỡ $3 \times 3$. Vectơ riêng $e_1$, mặt phẳng bất biến $H_1 = \{e_1\}^\perp$ (tô bóng) chứa $e_2$, và đường thẳng $H_2 = \{e_1, e_2\}^\perp$ của $e_3$ (nét đứt).
:::

::: corollary cor:cst-eigenbasis (Một hệ đầy đủ các vectơ riêng)
Cho $H$ khả li, và cho $T \in B(H)$ là compact và tự liên hợp. Khi đó $H$ có một hệ trực chuẩn đầy đủ đếm được gồm các vectơ riêng của $T$. Nếu $\ker T = \{0\}$, các $e_n$ của @thm:cst-spectral tạo thành một hệ như vậy.
:::

::: proof
Không gian con đóng $\ker T$ khả li, nên nó có một hệ trực chuẩn đầy đủ đếm được theo @thm:hilb-separable. Các vectơ của hệ này là các vectơ riêng ứng với $0$. Cùng với các $e_n$, chúng tạo thành một hệ trực chuẩn, và hệ này đầy đủ theo phần 3 của @thm:cst-spectral.
:::

::: lean cor:cst-eigenbasis
:::

## Lại là các hàm sin

Với $K$, các vectơ riêng là các bội của $e_n = \sqrt2 \sin(n \pi x)$, và $\ker K = \{0\}$. Thật vậy, cho $K f = 0$, và cho $u$ thuộc lớp $C^2$ với $u(0) = u(1) = 0$. Khi đó $u = K(-u'')$, nên $\langle u, f \rangle = \langle -u'', K f \rangle = 0$, và các hàm $u$ như vậy là trù mật. Vậy các $e_n$ tạo thành một hệ trực chuẩn đầy đủ của $L^2[0, 1]$ theo @cor:cst-eigenbasis và phần 4 của @thm:cst-spectral. Trong cơ sở này, $K$ là ma trận đường chéo với các phần tử $1/(n^2 \pi^2)$, như Chương 3 đã hứa, và @eq:cst-string-expansion đúng với mỗi $f \in L^2[0, 1]$.

@thm:cst-spectral thực hiện các lời hứa của A2, Chương 9 và Mục 14.6, và của N3, Chương 10.

::: check chk:cst-theorem
1. Cho $T$ là toán tử đường chéo $T x = (x_1, x_2/2, x_3/3, \ldots)$ trên $\ell^2$. Tìm các $\mu_n$ và $e_n$ của @thm:cst-spectral.
2. Cho $T$ compact và tự liên hợp với $\lVert T \rVert = 1$, và giả sử $1$ không phải là một trị riêng. @prop:cst-norm-eigenvalue cho ta điều gì?
3. Cho $u$ là một vectơ đơn vị và $T x = \langle u, x \rangle u - \langle v, x \rangle v$ với một vectơ đơn vị $v \perp u$. Tìm $\ker T$ và khai triển @eq:cst-expansion.
:::
