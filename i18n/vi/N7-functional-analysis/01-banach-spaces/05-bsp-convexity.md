---
title: Hình dạng của hình cầu đơn vị
source: content/N7-functional-analysis/01-banach-spaces/05-bsp-convexity.md
source_hash: "c189bdd3"
translator: agent
reviewed_by: ""
---

Lấy $x = (1, 0)$ và $y = (0, 1)$ trong mặt phẳng. Với chuẩn $\lVert \cdot \rVert_1$, cả hai đều là vectơ đơn vị, và trung điểm $m = (\frac12, \frac12)$ của chúng cũng vậy. Với chuẩn $\lVert \cdot \rVert_2$, trung điểm có chuẩn $\frac12 \sqrt2 \approx 0.707$, nằm hẳn bên trong hình cầu. @fig:bsp-convexity cho thấy hai trường hợp này. Một mảnh phẳng của mặt cầu đơn vị cho phép một trung điểm vẫn nằm trên mặt cầu, và mục này cho thấy mảnh phẳng đó cũng làm hỏng các điểm gần nhất.

::: figure fig:bsp-convexity {fig=n7-bsp-convexity width=0.7}
Các mặt cầu đơn vị của $\lVert \cdot \rVert_1$ và $\lVert \cdot \rVert_2$ trong mặt phẳng, với $x = (1, 0)$, $y = (0, 1)$ và trung điểm $m = \frac12 (x + y)$ của chúng. Trong $\ell^1$, đoạn thẳng từ $x$ đến $y$ nằm trên mặt cầu. Trong $\ell^2$, trung điểm nằm bên trong hình cầu.
:::

::: definition def:bsp-uniformly-convex (Không gian lồi ngặt và lồi đều)
Cho $X$ là một không gian định chuẩn.

1. $X$ là một **không gian lồi ngặt** nếu $\lVert x \rVert = \lVert y \rVert = 1$ và $x \ne y$ kéo theo $\lVert \frac12 (x + y) \rVert < 1$.
2. $X$ là **lồi đều** nếu với mỗi $\varepsilon \in (0, 2]$ có một $\delta > 0$ sao cho $\lVert x \rVert \le 1$, $\lVert y \rVert \le 1$ và $\lVert x - y \rVert \ge \varepsilon$ kéo theo $\lVert \frac12 (x + y) \rVert \le 1 - \delta$.
:::

::: lean def:bsp-uniformly-convex
:::

Một không gian lồi đều thì lồi ngặt: với các vectơ đơn vị $x \ne y$, lấy $\varepsilon = \lVert x - y \rVert$.

::: proposition prop:bsp-not-strictly-convex (Mặt cầu đơn vị phẳng)
Các không gian $\ell^1$, $\ell^\infty$, $c_0$, $C[0, 1]$ và $L^1[0, 1]$ không lồi ngặt.
:::

::: proof
Trong mỗi không gian, ta đưa ra các vectơ đơn vị $x \ne y$ với $\lVert \frac12 (x + y) \rVert = 1$. Trong $\ell^1$, lấy $e_1$ và $e_2$. Trong $\ell^\infty$ và $c_0$, lấy $e_1 + e_2$ và $e_1 - e_2$, với trung điểm $e_1$. Trong $C[0, 1]$, lấy hàm hằng $1$ và hàm $t \mapsto t$, với trung điểm $t \mapsto \frac12 (1 + t)$, có giá trị lớn nhất bằng $1$ tại $t = 1$. Trong $L^1[0, 1]$, lấy $2 \cdot \mathbf{1}_{[0, 1/2]}$ và $2 \cdot \mathbf{1}_{[1/2, 1]}$, với trung điểm $1$.
:::

::: lean prop:bsp-not-strictly-convex
:::

::: example ex:bsp-l2-uniformly-convex (Không gian Hilbert)
Chuẩn của $L^2(\mu)$ thỏa mãn đẳng thức hình bình hành $\lVert x + y \rVert^2 + \lVert x - y \rVert^2 = 2 \lVert x \rVert^2 + 2 \lVert y \rVert^2$. Với $\lVert x \rVert, \lVert y \rVert \le 1$ và $\lVert x - y \rVert \ge \varepsilon$, luật này cho
$$ \Big\lVert \frac{x + y}{2} \Big\rVert^2 \le 1 - \frac{\varepsilon^2}{4} , \qquad \delta = 1 - \sqrt{1 - \varepsilon^2/4} . $$
Vậy $L^2(\mu)$, và cùng với nó $\ell^2$, là lồi đều. Điều tương tự đúng trong mỗi không gian có tích trong (Chương 2).
:::

## Các bất đẳng thức Clarkson

Với $p \ne 2$, đẳng thức hình bình hành không còn đúng, nhưng Clarkson đã tìm ra các bất đẳng thức đóng vai trò của nó.

::: proposition prop:bsp-clarkson (Clarkson)
Với $1 < p < \infty$ và mỗi độ đo $\mu$, không gian $L^p(\mu)$ là lồi đều. Nói riêng, $\ell^p$ là lồi đều.
:::

::: proof
Cho $\lVert f \rVert_p, \lVert g \rVert_p \le 1$ và $\lVert f - g \rVert_p \ge \varepsilon$. Với $p \ge 2$, phần 2 của @exr:lsp-clarkson cho
$$ \Big\lVert \frac{f + g}{2} \Big\rVert_p^p + \Big\lVert \frac{f - g}{2} \Big\rVert_p^p \le \frac12 \big( \lVert f \rVert_p^p + \lVert g \rVert_p^p \big) \le 1 . $$
Vậy $\lVert \frac12 (f + g) \rVert_p^p \le 1 - (\varepsilon/2)^p$, và $\delta = 1 - (1 - (\varepsilon/2)^p)^{1/p}$ thỏa mãn. Với $1 < p < 2$, ta phát biểu bất đẳng thức Clarkson thứ hai mà không chứng minh [@clarkson1936]. Với $q = p/(p - 1)$, bất đẳng thức đó là
$$ \Big\lVert \frac{f + g}{2} \Big\rVert_p^q + \Big\lVert \frac{f - g}{2} \Big\rVert_p^q \le \Big( \frac12 \lVert f \rVert_p^p + \frac12 \lVert g \rVert_p^p \Big)^{q - 1} , $$
và các bước tương tự cho $\delta = 1 - (1 - (\varepsilon/2)^q)^{1/q}$.
:::

::: lean prop:bsp-clarkson
:::

::: example ex:bsp-delta-numbers (Số $\delta$ với $\varepsilon = 1$)
Lấy $\varepsilon = 1$. Trong $L^2(\mu)$, @ex:bsp-l2-uniformly-convex cho $\delta = 1 - \sqrt3/2 \approx 0.134$. Trong $L^4(\mu)$ chứng minh trên cho $\delta = 1 - (15/16)^{1/4} \approx 0.0160$, nhỏ hơn nhưng vẫn dương. Các vectơ đơn vị $e_1$ và $e_2$ của $\ell^4$ có $\lVert e_1 - e_2 \rVert_4 = 2^{1/4} \ge 1$ và $\lVert \frac12 (e_1 + e_2) \rVert_4 = 2^{-3/4} \approx 0.595$, thấp hơn nhiều so với $1 - \delta$. Trong $\ell^1$ không có $\delta > 0$ nào dùng được. Các vectơ đơn vị $x = e_1$ và $y = \frac12 (e_1 + e_2)$ có $\lVert x - y \rVert_1 = 1$, và trung điểm $(\frac34, \frac14, 0, \ldots)$ của chúng có chuẩn $1$.
:::

## Điểm gần nhất

::: theorem thm:bsp-nearest-point (Điểm gần nhất)
Cho $X$ là một không gian Banach lồi đều, cho $C$ là một tập con lồi đóng khác rỗng, và cho $x \in X$. Có đúng một $c \in C$ với $\lVert x - c \rVert = \inf_{z \in C} \lVert x - z \rVert$.
:::

::: proof
Thay $C$ bởi $C - x$; khi đó $x = 0$. Đặt $d = \inf_{z \in C} \lVert z \rVert$. Nếu $d = 0$, thì $0$ là giới hạn của các điểm của $C$, nên $0 \in C$, và $0$ là điểm duy nhất có chuẩn $0$. Cho $d > 0$, và lấy $c_n \in C$ với $\lVert c_n \rVert \to d$.

1. Dãy $(c_n)$ là một dãy Cauchy. Cho $0 < \varepsilon \le 2$, và cho $\delta$ là số ứng với $\varepsilon/(d + 1)$ trong @def:bsp-uniformly-convex. Lấy $N$ với $\lVert c_n \rVert < \min(d + 1, d/(1 - \delta))$ khi $n \ge N$. Cho $m, n \ge N$ và $r = \max(\lVert c_m \rVert, \lVert c_n \rVert)$. Giả sử $\lVert c_m - c_n \rVert \ge \varepsilon$. Khi đó $c_m/r$ và $c_n/r$ nằm trong hình cầu đơn vị và cách nhau ít nhất $\varepsilon/r \ge \varepsilon/(d + 1)$. Vậy $\lVert \frac12 (c_m + c_n) \rVert \le r (1 - \delta) < d$. Nhưng $\frac12 (c_m + c_n) \in C$, vì $C$ lồi, và chuẩn của nó ít nhất là $d$. Vậy $\lVert c_m - c_n \rVert < \varepsilon$.
2. $X$ đầy đủ và $C$ đóng, nên $c_n \to c \in C$, và $\lVert c \rVert = d$.
3. Nếu $c' \in C$ cũng có $\lVert c' \rVert = d$ và $c' \ne c$, thì tính lồi ngặt áp dụng cho $c/d$ và $c'/d$ cho $\lVert \frac12 (c + c') \rVert < d$, với $\frac12 (c + c') \in C$. Điều này không thể xảy ra, nên $c$ là duy nhất.
:::

::: lean thm:bsp-nearest-point
:::

Với một không gian Hilbert $X$, đây là phần 1 của @thm:lsp-projection. Khi thiếu tính lồi đều, định lý không còn đúng. Trong mặt phẳng với $\lVert \cdot \rVert_1$, mỗi điểm $(t, t)$ với $0 \le t \le 1$ cách $(1, 0)$ một khoảng $1$, và vì thế là một điểm gần nó nhất trên đường thẳng đi qua $(1, 1)$ (@exr:bsp-l1-nearest). Trong $c_0$ ngay cả sự tồn tại cũng không còn đúng.

::: example ex:bsp-no-nearest (Không có điểm gần nhất trong $c_0$)
Trong $c_0$ cho $\varphi(x) = \sum_{k \ge 1} 2^{-k} x_k$ và $C = \{ x \in c_0 : \varphi(x) = 1 \}$. Vì $|\varphi(x)| \le \lVert x \rVert_\infty$, $\varphi$ bị chặn, và $C$ đóng và lồi. Mỗi $x \in C$ có $\lVert x \rVert_\infty > 1$. Thật vậy, $1 = \varphi(x) \le \sum_k 2^{-k} |x_k| \le \lVert x \rVert_\infty$, và đẳng thức ở bước thứ hai cần $|x_k| = \lVert x \rVert_\infty$ với mỗi $k$. Điều này không xảy ra, vì $x \ne 0$ và $x_k \to 0$. Nhưng điểm $x^{(n)}$ có $n$ số hạng đầu bằng $t_n = 1/(1 - 2^{-n})$ và các số hạng còn lại bằng $0$ thuộc $C$, và $\lVert x^{(n)} \rVert_\infty = t_n \to 1$. Vậy khoảng cách từ $0$ đến $C$ là $1$, và không điểm nào của $C$ đạt được nó.
:::

::: check chk:bsp-convexity
1. Với $x = (1, 0)$ và $y = (0, 1)$ trong mặt phẳng, tìm $\lVert \frac34 x + \frac14 y \rVert_4$, và so sánh nó với $\lVert \frac34 x + \frac14 y \rVert_1$.
2. Tìm $\delta$ với $\varepsilon = \frac12$ trong $\ell^2$ và trong $\ell^4$.
3. Bước nào của chứng minh của @thm:bsp-nearest-point dùng việc $C$ lồi?
:::
