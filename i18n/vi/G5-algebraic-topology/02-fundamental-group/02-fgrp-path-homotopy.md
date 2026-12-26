---
title: "Đồng luân đường"
source: content/G5-algebraic-topology/02-fundamental-group/02-fgrp-path-homotopy.md
source_hash: "59778118"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa các phép biến dạng của đường đi giữ hai đầu cố định. Nó dựng một phép nhân các đường đi và một phép đảo ngược, và chứng minh các luật của một nhóm cho chúng sai khác phép biến dạng. Mỗi luật đến từ một sự thay đổi tốc độ dọc theo đường đi.

## Đồng luân với hai đầu cố định

::: definition def:fgrp-path-homotopy (Đồng luân đường)
Cho $f$ và $g$ là các đường đi trong $X$ từ $x_0$ tới $x_1$. Một **đồng luân đường** từ $f$ tới $g$ là một ánh xạ $H \colon I \times I \to X$ với
$$ H(s, 0) = f(s) , \quad H(s, 1) = g(s) , \quad H(0, t) = x_0 , \quad H(1, t) = x_1 $$
với mọi $s, t \in I$. Khi có một đồng luân như vậy, $f$ và $g$ đồng luân đường với nhau, và ta viết $f \simeq_p g$.
:::

::: lean def:fgrp-path-homotopy
:::

Một đồng luân đường là một đồng luân tương đối với $\{ 0, 1 \}$ theo nghĩa của @def:htpy-rel. Vậy $\simeq_p$ là một quan hệ tương đương trên các đường đi từ $x_0$ tới $x_1$, theo nhận xét sau định nghĩa đó. Lớp của $f$ là lớp đường $[f]$ của nó. @fig:fgrp-path-homotopy vẽ $H$ như một hình vuông: cạnh dưới là $f$, cạnh trên là $g$, và $H$ gửi cạnh trái tới $x_0$ và cạnh phải tới $x_1$. Mỗi đường nằm ngang $t = \text{const}$ là một đường đi từ $x_0$ tới $x_1$.

::: figure fig:fgrp-path-homotopy {fig=g5-fgrp-path-homotopy width=0.9}
Một đồng luân đường. (a) Hình vuông $I \times I$ với bốn cạnh của nó: $f$ ở dưới, $g$ ở trên, và các đường đi hằng tại $x_0$ và $x_1$ ở bên trái và bên phải. (b) Ảnh trong mặt phẳng bỏ đi một đĩa: các đường đi $H(\cdot, t)$ quét từ $f$ tới $g$ với cả hai đầu cố định. Chúng không đi ngang qua lỗ.
:::

Các đường đi vào một tập lồi cho ví dụ đầu tiên. Cho $C \subseteq \mathbb{R}^n$ lồi, và cho $f$ và $g$ là các đường đi trong $C$ từ $x_0$ tới $x_1$. Chúng trùng nhau tại $0$ và $1$, nên theo @prop:htpy-convex đồng luân đường thẳng $H(s, t) = (1 - t) f(s) + t g(s)$ là một đồng luân đường. Hai đường đi bất kỳ trong $C$ có cùng hai đầu thì đồng luân đường với nhau.

## Phép nhân và phép đảo ngược

Cho $f$ là một đường đi từ $x_0$ tới $x_1$ và $g$ là một đường đi từ $x_1$ tới $x_2$. Tích của chúng là đường đi từ $x_0$ tới $x_2$
$$ (f \cdot g)(s) = \begin{cases} f(2s) & 0 \le s \le \tfrac12 , \\ g(2s - 1) & \tfrac12 \le s \le 1 . \end{cases} $$ {#eq:fgrp-product}
Nó chạy $f$ rồi chạy $g$, mỗi đường với tốc độ gấp đôi. Tại $s = \tfrac12$ cả hai công thức đều cho $x_1$, nên $f \cdot g$ liên tục theo bổ đề dán (@thm:tmap-pasting). Đường đảo ngược của $f$ là đường đi $\bar{f}(s) = f(1 - s)$ từ $x_1$ tới $x_0$.

::: lemma lem:fgrp-product-classes (Nhân các lớp)
Nếu $f \simeq_p f'$ và $g \simeq_p g'$, và $f(1) = g(0)$, thì $f \cdot g \simeq_p f' \cdot g'$ và $\bar{f} \simeq_p \bar{f'}$.
:::

::: proof
Cho $F$ là một đồng luân đường từ $f$ tới $f'$ và $G$ là một đồng luân đường từ $g$ tới $g'$. Đặt $H(s, t) = F(2s, t)$ với $s \le \tfrac12$ và $H(s, t) = G(2s - 1, t)$ với $s \ge \tfrac12$. Tại $s = \tfrac12$ cả hai đều cho $f(1) = g(0)$, vì $F$ và $G$ giữ cố định hai đầu. Vậy $H$ liên tục theo bổ đề dán, và nó là một đồng luân đường từ $f \cdot g$ tới $f' \cdot g'$. Ánh xạ $(s, t) \mapsto F(1 - s, t)$ là một đồng luân đường từ $\bar{f}$ tới $\bar{f'}$.
:::

::: lean lem:fgrp-product-classes
:::

Vậy tích $[f] [g] = [f \cdot g]$ và nghịch đảo $[f]^{-1} = [\bar{f}]$ của các lớp đường được định nghĩa tốt.

## Các luật nhờ phép tham số hóa lại

Một đường đi $f$ chạy với một tốc độ khác là $f \circ \varphi$, trong đó $\varphi \colon I \to I$ là một ánh xạ với $\varphi(0) = 0$ và $\varphi(1) = 1$. Điều này không làm thay đổi lớp.

::: lemma lem:fgrp-reparametrize (Thay đổi tốc độ)
Cho $f$ là một đường đi và cho $\varphi \colon I \to I$ là một ánh xạ với $\varphi(0) = 0$ và $\varphi(1) = 1$. Khi đó $f \circ \varphi \simeq_p f$.
:::

::: proof
Khoảng $I$ lồi, và $\varphi$ trùng với $\mathrm{id}_I$ tại $0$ và $1$. Theo @prop:htpy-convex, ánh xạ $(s, t) \mapsto (1 - t) \varphi(s) + t s$ là một đồng luân từ $\varphi$ tới $\mathrm{id}_I$ tương đối với $\{ 0, 1 \}$. Hợp với $f$, nó là một đồng luân đường từ $f \circ \varphi$ tới $f$.
:::

::: lean lem:fgrp-reparametrize
:::

::: proposition prop:fgrp-path-laws (Các luật cho đường đi)
Cho $f$ là một đường đi từ $x$ tới $y$, $g$ là một đường đi từ $y$ tới $z$, và $h$ là một đường đi từ $z$ tới $u$. Khi đó

1. $(f \cdot g) \cdot h \simeq_p f \cdot (g \cdot h)$;
2. $c_x \cdot f \simeq_p f \simeq_p f \cdot c_y$;
3. $f \cdot \bar{f} \simeq_p c_x$ và $\bar{f} \cdot f \simeq_p c_y$.
:::

::: proof
1. Cho $\varphi$ là ánh xạ tuyến tính trên $[0, \tfrac14]$, $[\tfrac14, \tfrac12]$ và $[\tfrac12, 1]$, với $\varphi(0) = 0$, $\varphi(\tfrac14) = \tfrac12$, $\varphi(\tfrac12) = \tfrac34$ và $\varphi(1) = 1$. Trên $[0, \tfrac14]$ cả $(f \cdot g) \cdot h$ lẫn $(f \cdot (g \cdot h)) \circ \varphi$ đều là $f(4s)$. Trên $[\tfrac14, \tfrac12]$ cả hai đều là $g(4s - 1)$, và trên $[\tfrac12, 1]$ cả hai đều là $h(2s - 1)$. Vậy $(f \cdot g) \cdot h = (f \cdot (g \cdot h)) \circ \varphi$, và ta áp dụng @lem:fgrp-reparametrize.
2. Cho $\varphi(s) = \max(0, 2s - 1)$. Khi đó $c_x \cdot f = f \circ \varphi$. Cho $\psi(s) = \min(2s, 1)$. Khi đó $f \cdot c_y = f \circ \psi$.
3. Đặt
$$ H(s, t) = \begin{cases} f(2s(1 - t)) & 0 \le s \le \tfrac12 , \\ f((2 - 2s)(1 - t)) & \tfrac12 \le s \le 1 . \end{cases} $$
Tại $s = \tfrac12$ cả hai đều cho $f(1 - t)$, nên $H$ liên tục. Ta có $H(s, 0) = (f \cdot \bar{f})(s)$, $H(s, 1) = x$, và $H(0, t) = H(1, t) = x$. Vậy $H$ là một đồng luân đường từ $f \cdot \bar{f}$ tới $c_x$. Tại thời điểm $t$, đường đi đi dọc $f$ tới $f(1 - t)$ rồi quay lại. Khẳng định thứ hai là khẳng định thứ nhất áp dụng cho $\bar{f}$, vì đường đảo ngược của $\bar{f}$ là $f$.
:::

::: lean prop:fgrp-path-laws
:::

@fig:fgrp-associativity vẽ đồng luân của phần 1 trong hình vuông. Cạnh dưới được chia tại $\tfrac14$ và $\tfrac12$, còn cạnh trên được chia tại $\tfrac12$ và $\tfrac34$. Trên các đoạn thẳng nối các điểm chia, đồng luân chạy qua cùng một điểm của $f$, $g$ hoặc $h$, nên hình vuông tách thành ba mảnh, mỗi mảnh cho một đường đi.

::: figure fig:fgrp-associativity {fig=g5-fgrp-associativity width=0.75}
Đồng luân từ $(f \cdot g) \cdot h$ ở dưới tới $f \cdot (g \cdot h)$ ở trên. Các đoạn xiên nối các điểm chia $\tfrac14$ và $\tfrac12$ với $\tfrac12$ và $\tfrac34$. Mỗi đường nằm ngang lần lượt chạy qua $f$, $g$ và $h$, với các tốc độ cho bởi ba mảnh của hình vuông.
:::

Ba luật nói rằng các lớp đường hợp thành giống như các mũi tên của một phạm trù trong đó mỗi mũi tên khả nghịch, một grupoit theo nghĩa của F6. Mục 2.3 chọn ra các vòng tại một điểm, nơi phép nhân luôn được định nghĩa.

::: check chk:fgrp-path-homotopy
1. Cho $f(s) = (\cos \pi s, \sin \pi s)$ và $g(s) = (\cos \pi s, -\sin \pi s)$, hai đường đi từ $(1, 0)$ tới $(-1, 0)$. Chúng có đồng luân đường với nhau trong $\mathbb{R}^2$ không? Đồng luân đường thẳng có nằm trong $\mathbb{R}^2 \setminus \{ 0 \}$ không?
2. $(f \cdot g) \cdot h$ có bằng $f \cdot (g \cdot h)$ như một ánh xạ không? Tại thời điểm $s = \tfrac12$, $(f \cdot g) \cdot h$ ở điểm nào?
3. Hãy viết $f \cdot c_y$ dưới dạng $f \circ \psi$ và kiểm tra công thức của $\psi$ trên $[0, \tfrac12]$ và trên $[\tfrac12, 1]$.
:::
