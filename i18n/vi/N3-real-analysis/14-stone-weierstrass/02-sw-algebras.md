---
title: Các đại số hàm
source: content/N3-real-analysis/14-stone-weierstrass/02-sw-algebras.md
source_hash: "81169487"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, $K$ là một không gian mêtric compact và $C(K)$ là không gian Banach các hàm thực liên tục trên $K$, với chuẩn max $\lVert f \rVert_\infty$ (@thm:nsp-ck-banach). Các đa thức trên $[a, b]$ có ba tính chất mà các chứng minh của @sec:sw-theorem dùng đến. Tổng và tích của các đa thức là đa thức, bội hằng của đa thức là đa thức, và đa thức $x$ nhận các giá trị khác nhau tại các điểm khác nhau. Marshall Stone hỏi những tập hàm nào trên $K$ có các tính chất này thì trù mật trong $C(K)$.

## Các đại số con của C(K)

::: definition def:sw-subalgebra (Đại số hàm)
Một tập $A \subseteq C(K)$ là một **đại số hàm** trên $K$, hay một đại số con của $C(K)$, khi nó là một không gian con tuyến tính của $C(K)$ và $fg \in A$ với mọi $f, g \in A$.
:::

::: lean def:sw-subalgebra
:::

::: example ex:sw-algebras (Các đại số hàm)
1. Các đa thức, xem như các hàm trên $[a, b]$. Các đa thức chẵn trên $[-1, 1]$, tức là các đa thức thỏa mãn $p(-x) = p(x)$.
2. Các hàm $f \in C[0, 1]$ với $f(0) = 0$. Các đa thức không có hệ số tự do.
3. Các hàm Lipschitz trên $K$ (@def:mcont-lipschitz). Với $f$ và $g$ có các hằng số Lipschitz $L_f$ và $L_g$,
$$ |f(x) g(x) - f(y) g(y)| \le |f(x)| \, |g(x) - g(y)| + |g(y)| \, |f(x) - f(y)| \le \big( \lVert f \rVert_\infty L_g + \lVert g \rVert_\infty L_f \big) d(x, y) . $$
4. Các hàm $\sum_{k=0}^{n} c_k e^{-kx}$ trên $[0, 1]$, vì $e^{-jx} e^{-kx} = e^{-(j + k)x}$.
:::

Các đa thức lẻ trên $[-1, 1]$ tạo thành một không gian con tuyến tính, nhưng $x \cdot x = x^2$ không lẻ, nên chúng không tạo thành một đại số. Giao của các đại số hàm là một đại số hàm. Vậy với mỗi tập $S \subseteq C(K)$ có một đại số nhỏ nhất chứa $S$. Nó gồm các đa thức không có hệ số tự do theo hữu hạn phần tử của $S$.

::: proposition prop:sw-closure-algebra (Bao đóng của một đại số)
Nếu $A$ là một đại số con của $C(K)$, thì bao đóng $\overline A$ của nó trong $C(K)$ là một đại số con của $C(K)$.
:::

::: proof
Cho $f, g \in \overline A$ và $c \in \mathbb{R}$, và chọn $f_n, g_n \in A$ với $f_n \to f$ và $g_n \to g$ đều. Khi đó $f_n + g_n \to f + g$ và $c f_n \to c f$, nên $\overline A$ là một không gian con tuyến tính. Các chuẩn $\lVert f_n \rVert_\infty$ bị chặn, chẳng hạn bởi $B$, và
$$ \lVert f_n g_n - f g \rVert_\infty \le \lVert f_n \rVert_\infty \lVert g_n - g \rVert_\infty + \lVert g \rVert_\infty \lVert f_n - f \rVert_\infty \le B \lVert g_n - g \rVert_\infty + \lVert g \rVert_\infty \lVert f_n - f \rVert_\infty . $$
Đại lượng này tiến tới $0$, nên $fg$ là giới hạn của các phần tử $f_n g_n$ của $A$, và $fg \in \overline A$.
:::

::: lean prop:sw-closure-algebra
:::

## Hai điều kiện cần

Khi nào một đại số con $A$ trù mật trong $C(K)$? Giả sử hai điểm $x \ne y$ của $K$ có $f(x) = f(y)$ với mọi $f \in A$. Tập các hàm $h$ với $h(x) = h(y)$ là đóng trong $C(K)$, vì giới hạn đều giữ nguyên đẳng thức này. Vậy nó chứa $\overline A$. Hàm $h = d(\cdot, x)$ liên tục, với $h(x) = 0 \ne h(y)$, nên $h$ không thuộc $\overline A$ và $A$ không trù mật. Tương tự, nếu một điểm $x$ nào đó có $f(x) = 0$ với mọi $f \in A$, thì $\overline A$ chỉ chứa các hàm bằng không tại $x$, và hằng số $1$ không thuộc $\overline A$.

::: definition def:sw-separates-points (Tách điểm)
Một tập $A$ các hàm trên $K$ **tách điểm** khi với mọi $x \ne y$ trong $K$ có một $f \in A$ với $f(x) \ne f(y)$. Tập $A$ không triệt tiêu tại điểm nào của $K$ khi với mỗi $x \in K$ có một $f \in A$ với $f(x) \ne 0$.
:::

::: lean def:sw-separates-points
:::

Vậy một đại số con trù mật thì tách điểm và không triệt tiêu tại điểm nào. Định lý Stone-Weierstrass của @sec:sw-theorem là chiều ngược lại. Một đại số chứa các hằng số thì không triệt tiêu tại điểm nào. Một đại số chứa một hàm đơn ánh thì tách điểm, như các đa thức trên $[a, b]$ làm được với $x$.

Việc một đại số có tách điểm hay không phụ thuộc vào $K$. @fig:sw-separation cho thấy các đa thức chẵn. Trên $[-1, 1]$, mỗi đa thức chẵn nhận cùng một giá trị tại $a$ và $-a$. Trên $[0, 1]$, đa thức chẵn $x^2$ là đơn ánh, nên các đa thức chẵn tách điểm ở đó.

::: figure fig:sw-separation {fig=n3-sw-separation width=0.85}
(a) Trên $[-1, 1]$, các đa thức chẵn $x^2$ và $x^4 - x^2 + \frac12$ nhận các giá trị bằng nhau tại $-a$ và $a$, như mọi đa thức chẵn. Chúng không tách hai điểm này. (b) Trên $[0, 1]$, đa thức chẵn $x^2$ tăng, và nó nhận các giá trị khác nhau tại hai điểm bất kỳ $x_1 < x_2$.
:::

## Hai giá trị tại hai điểm

Hai điều kiện trên cho mỗi cặp giá trị tại mỗi cặp điểm.

::: lemma lem:sw-two-points (Nội suy tại hai điểm)
Cho $A$ là một đại số con của $C(K)$ tách điểm và không triệt tiêu tại điểm nào. Cho $x_1 \ne x_2$ là các điểm của $K$, và cho $c_1, c_2 \in \mathbb{R}$. Khi đó có một $f \in A$ với $f(x_1) = c_1$ và $f(x_2) = c_2$.
:::

::: proof
Chọn $g, h, k \in A$ với $g(x_1) \ne g(x_2)$, $h(x_1) \ne 0$ và $k(x_2) \ne 0$. Đặt
$$ u = g k - g(x_1) k , \qquad v = g h - g(x_2) h . $$
Các hàm này thuộc $A$, vì $A$ đóng với phép nhân và với các tổ hợp tuyến tính. Chúng thỏa mãn $u(x_1) = 0$, $u(x_2) = \big(g(x_2) - g(x_1)\big) k(x_2) \ne 0$, $v(x_2) = 0$ và $v(x_1) = \big(g(x_1) - g(x_2)\big) h(x_1) \ne 0$. Hàm
$$ f = \frac{c_1}{v(x_1)} v + \frac{c_2}{u(x_2)} u $$
thuộc $A$ và có giá trị $c_1$ tại $x_1$ và $c_2$ tại $x_2$.
:::

::: lean lem:sw-two-points
:::

Chứng minh không cần các hằng số trong $A$. Với các đa thức không có hệ số tự do trên $[1, 2]$, và $g = h = k = x$, nó cho $u = x^2 - x_1 x$ và $v = x^2 - x_2 x$.

::: check chk:sw-algebras
1. Các đa thức theo $x^3$ có tách các điểm của $[-1, 1]$ không? Đại số này, không có các hằng số, có phải không triệt tiêu tại điểm nào không?
2. Các hàm $f \in C[0, 1]$ với $f(0) = f(1)$ có tạo thành một đại số không? Chúng có tách điểm không?
3. Dùng chứng minh của @lem:sw-two-points để tìm một đa thức $f$ không có hệ số tự do với $f(1) = 0$ và $f(2) = 1$.
:::
