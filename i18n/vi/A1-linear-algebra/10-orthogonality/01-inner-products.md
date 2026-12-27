---
title: Tích trong
source: content/A1-linear-algebra/10-orthogonality/01-inner-products.md
source_hash: "c51b3c09"
translator: agent
reviewed_by: ""
---

Hai hàm số $f(x) = 1$ và $g(x) = x$ trên đoạn $[0, 1]$ cách nhau bao xa? Chúng bằng nhau tại $x = 1$ và chênh nhau 1 tại $x = 0$, nên khoảng chênh lớn nhất không nói hết mọi điều. Một cách đo tốt hơn là cộng bình phương khoảng chênh trên cả đoạn, $\int_0^1 (1 - x)^2 \, dx = \tfrac13$, giống như độ dài của một vectơ trong $\mathbb{R}^n$ cộng bình phương các thành phần của nó. Khi đó tích phân $\int_0^1 f(x) g(x) \, dx$ đóng vai trò của tích vô hướng. Chương 1 chứng minh các tính chất về độ dài và góc từ bốn quy tắc của tích vô hướng, và tích phân cũng thỏa mãn đúng bốn quy tắc đó. Vì vậy mọi tính chất ấy cũng đúng cho hàm số. Mục này gọi tên các quy tắc và kiểm tra chúng trong ba không gian.

## Các quy tắc

::: definition def:inner-product (Tích trong)
Cho $V$ là một không gian vectơ thực. Một **tích trong** trên $V$ gán cho mỗi cặp vectơ $\mathbf{u}$, $\mathbf{v}$ của $V$ một số thực $\langle \mathbf{u}, \mathbf{v} \rangle$ sao cho với mọi $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ thuộc $V$ và mọi số thực $c$:

1. $\langle \mathbf{u}, \mathbf{v} \rangle = \langle \mathbf{v}, \mathbf{u} \rangle$ (tính đối xứng);
2. $\langle \mathbf{u} + \mathbf{w}, \mathbf{v} \rangle = \langle \mathbf{u}, \mathbf{v} \rangle + \langle \mathbf{w}, \mathbf{v} \rangle$ và $\langle c\mathbf{u}, \mathbf{v} \rangle = c \langle \mathbf{u}, \mathbf{v} \rangle$ (tính tuyến tính);
3. $\langle \mathbf{v}, \mathbf{v} \rangle \ge 0$, và $\langle \mathbf{v}, \mathbf{v} \rangle = 0$ chỉ khi $\mathbf{v} = \mathbf{0}$ (tính dương).
:::

::: lean def:inner-product
:::

Quy tắc 2 đòi hỏi tính tuyến tính ở vị trí thứ nhất. Tính đối xứng chuyển nó sang vị trí thứ hai: $\langle \mathbf{u}, \mathbf{v} + \mathbf{w} \rangle = \langle \mathbf{u}, \mathbf{v} \rangle + \langle \mathbf{u}, \mathbf{w} \rangle$ và $\langle \mathbf{u}, c\mathbf{v} \rangle = c \langle \mathbf{u}, \mathbf{v} \rangle$. Với $c = 0$, quy tắc 2 cho $\langle \mathbf{0}, \mathbf{v} \rangle = 0$ với mọi $\mathbf{v}$.

::: definition def:inner-product-space (Không gian tích trong)
Một **không gian tích trong** là một không gian vectơ thực $V$ cùng với một tích trong trên $V$. Độ dài của một vectơ $\mathbf{v}$ là $\lVert \mathbf{v} \rVert = \sqrt{\langle \mathbf{v}, \mathbf{v} \rangle}$, khoảng cách từ $\mathbf{u}$ đến $\mathbf{v}$ là $\lVert \mathbf{u} - \mathbf{v} \rVert$, và $\mathbf{u}$ và $\mathbf{v}$ là [[orthogonal]] khi $\langle \mathbf{u}, \mathbf{v} \rangle = 0$.
:::

::: lean def:inner-product-space
:::

Độ dài còn được gọi là [chuẩn]{.idx} của $\mathbf{v}$. Tính dương bảo đảm căn bậc hai tồn tại, và nó làm cho $\mathbf{0}$ là vectơ duy nhất có độ dài 0. Một vectơ có độ dài 1 là một [[unit-vector|vectơ đơn vị]], và với $\mathbf{v} \neq \mathbf{0}$, vectơ $\mathbf{v} / \lVert \mathbf{v} \rVert$ là một vectơ đơn vị, vì $\lVert c\mathbf{v} \rVert = \sqrt{c^2 \langle \mathbf{v}, \mathbf{v} \rangle} = |c| \, \lVert \mathbf{v} \rVert$.

## Ba không gian có tích trong

::: example ex:orth-dot-product (Tích vô hướng)
Trên $\mathbb{R}^n$, [[dot-product|tích vô hướng]] $\langle \mathbf{u}, \mathbf{v} \rangle = \mathbf{u} \cdot \mathbf{v} = u_1 v_1 + \dots + u_n v_n$ là một tích trong. Quy tắc 1 và 2 là @prop:dot-product-rules, và quy tắc 3 đúng vì $\mathbf{v} \cdot \mathbf{v} = v_1^2 + \dots + v_n^2$ là một tổng các bình phương, chỉ bằng 0 khi mọi $v_i$ bằng 0. Dưới dạng ma trận, $\mathbf{u} \cdot \mathbf{v} = \mathbf{u}^{\mathsf T}\mathbf{v}$. Khi chương này làm việc trong $\mathbb{R}^n$ mà không nêu tích trong nào khác, ta dùng tích trong này.
:::

::: example ex:orth-weighted (Một tích có trọng số)
Cho $w_1, \dots, w_n$ là các số dương. Khi đó
$$ \langle \mathbf{u}, \mathbf{v} \rangle_w = w_1 u_1 v_1 + w_2 u_2 v_2 + \dots + w_n u_n v_n $$ {#eq:orth-weighted}
là một tích trong trên $\mathbb{R}^n$. Quy tắc 1 và 2 đúng vì cùng các lý do như với tích vô hướng. Với quy tắc 3, $\langle \mathbf{v}, \mathbf{v} \rangle_w = \sum w_i v_i^2$ là một tổng các số hạng không âm, và nó chỉ bằng 0 khi mọi $v_i$ bằng 0, vì mọi $w_i > 0$. Một tích có trọng số dùng để đo dữ liệu mà các thành phần được tính với trọng số khác nhau: trong Chương 11, một phép đo mà ta tin cậy hơn được nhận trọng số lớn hơn.
:::

::: example ex:orth-functions (Hàm số trên một đoạn)
Cho $V$ là không gian các hàm số liên tục trên $[0, 1]$. Tổng và bội của các hàm liên tục là hàm liên tục, nên $V$ là một không gian con của không gian $\mathcal{F}([0, 1])$ trong @prop:function-space. Đặt
$$ \langle f, g \rangle = \int_0^1 f(x) g(x) \, dx . $$ {#eq:orth-integral}
Quy tắc 1 và 2 suy ra từ các quy tắc của tích phân. Với quy tắc 3, $\langle f, f \rangle = \int_0^1 f(x)^2 \, dx \ge 0$. Nếu $f$ không phải là hàm không thì $f(x_0) \neq 0$ tại một điểm $x_0$ nào đó. Vì $f$ liên tục, $f(x)^2 > \tfrac12 f(x_0)^2$ trên một đoạn quanh $x_0$ có độ dài $\delta > 0$ nào đó, nên tích phân ít nhất bằng $\tfrac12 \delta f(x_0)^2 > 0$.
:::

Trong không gian các hàm số, tích trong là một diện tích: diện tích dưới đồ thị của $f g$, với các phần nằm dưới trục được tính là âm. Lấy $f(x) = 1$ và $g(x) = x$. Khi đó
$$ \langle f, g \rangle = \int_0^1 x \, dx = \tfrac12, \qquad \lVert f \rVert^2 = \int_0^1 1 \, dx = 1, \qquad \lVert g \rVert^2 = \int_0^1 x^2 \, dx = \tfrac13 . $$
Hình (a) của @fig:function-angle cho thấy diện tích $\tfrac12$. Nếu thay $x$ bằng $g(x) = x - \tfrac12$ thì diện tích phía trên trục triệt tiêu diện tích phía dưới, như hình (b) cho thấy, và $\langle 1, x - \tfrac12 \rangle = \tfrac12 - \tfrac12 = 0$. Hai hàm số này trực giao.

::: figure fig:function-angle {fig=a1-function-angle width=0.95}
Tích trong của hai hàm số trên $[0, 1]$ là diện tích có dấu dưới đồ thị tích của chúng. (a) Với $f = 1$ và $g = x$, tích là $x$, và diện tích được tô là $\tfrac12$. (b) Với $f = 1$ và $g = x - \tfrac12$, diện tích màu xám phía dưới trục triệt tiêu diện tích được tô phía trên, nên tích trong bằng 0 và hai hàm số trực giao.
:::

::: example ex:orth-not-inner (Các phép nhân không phải là tích trong)
1. $\langle \mathbf{u}, \mathbf{v} \rangle = u_1 v_1 - u_2 v_2$ trên $\mathbb{R}^2$ vi phạm quy tắc 3, vì $\langle \mathbf{e}_2, \mathbf{e}_2 \rangle = -1$.
2. $\langle \mathbf{u}, \mathbf{v} \rangle = u_1 v_1$ trên $\mathbb{R}^2$ cũng vi phạm quy tắc 3, vì $\langle \mathbf{e}_2, \mathbf{e}_2 \rangle = 0$ trong khi $\mathbf{e}_2 \neq \mathbf{0}$.
3. $\langle p, q \rangle = p(0) q(0)$ trên các đa thức bậc không quá 1 cho $\langle x, x \rangle = 0$, nên nó vi phạm quy tắc 3 theo cùng cách đó. Nó chỉ đo các đa thức tại một điểm, và $x$ bằng 0 tại điểm đó.
:::

## Độ dài và góc

Các chứng minh ở Chương 1 cho bất đẳng thức Cauchy-Schwarz, bất đẳng thức tam giác và định lý Pythagore chỉ dùng ba quy tắc trên. Vì vậy chúng đúng trong mọi không gian tích trong. Ta trình bày lại các chứng minh bằng ngôn ngữ mới, vì phần còn lại của chương dựa trên chúng.

::: proposition prop:orth-pythagoras (Định lý Pythagore trong không gian tích trong)
Cho $\mathbf{u}$ và $\mathbf{v}$ là các vectơ của một không gian tích trong. Khi đó $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + 2\langle \mathbf{u}, \mathbf{v} \rangle + \lVert \mathbf{v} \rVert^2$. Nói riêng, nếu $\mathbf{u}$ và $\mathbf{v}$ trực giao thì $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2$.
:::

::: proof
Theo tính tuyến tính ở từng vị trí và tính đối xứng,
$$ \langle \mathbf{u} + \mathbf{v}, \mathbf{u} + \mathbf{v} \rangle = \langle \mathbf{u}, \mathbf{u} \rangle + \langle \mathbf{u}, \mathbf{v} \rangle + \langle \mathbf{v}, \mathbf{u} \rangle + \langle \mathbf{v}, \mathbf{v} \rangle = \lVert \mathbf{u} \rVert^2 + 2\langle \mathbf{u}, \mathbf{v} \rangle + \lVert \mathbf{v} \rVert^2 . $$
Nếu $\langle \mathbf{u}, \mathbf{v} \rangle = 0$ thì số hạng ở giữa bằng 0.
:::

::: lean prop:orth-pythagoras
:::

::: theorem thm:orth-cauchy-schwarz (Bất đẳng thức Cauchy-Schwarz trong không gian tích trong)
Cho $\mathbf{u}$ và $\mathbf{v}$ là các vectơ của một không gian tích trong. Khi đó $|\langle \mathbf{u}, \mathbf{v} \rangle| \le \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$, và dấu bằng xảy ra khi và chỉ khi một trong hai vectơ là bội của vectơ kia. Ngoài ra $\lVert \mathbf{u} + \mathbf{v} \rVert \le \lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$.
:::

::: proof
Nếu $\mathbf{u} = \mathbf{0}$ thì cả hai vế bằng 0 và $\mathbf{u} = 0\mathbf{v}$. Giả sử $\mathbf{u} \neq \mathbf{0}$, đặt $t = \langle \mathbf{v}, \mathbf{u} \rangle / \langle \mathbf{u}, \mathbf{u} \rangle$ và $\mathbf{r} = \mathbf{v} - t\mathbf{u}$. Khi đó $\langle \mathbf{r}, \mathbf{u} \rangle = \langle \mathbf{v}, \mathbf{u} \rangle - t \langle \mathbf{u}, \mathbf{u} \rangle = 0$, nên $t\mathbf{u}$ và $\mathbf{r}$ trực giao. Theo @prop:orth-pythagoras,
$$ \lVert \mathbf{v} \rVert^2 = t^2 \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{r} \rVert^2 \ge t^2 \lVert \mathbf{u} \rVert^2 = \frac{\langle \mathbf{u}, \mathbf{v} \rangle^2}{\lVert \mathbf{u} \rVert^2} . $$
Nhân với $\lVert \mathbf{u} \rVert^2$ rồi lấy căn bậc hai. Dấu bằng xảy ra khi và chỉ khi $\mathbf{r} = \mathbf{0}$, tức là khi $\mathbf{v} = t\mathbf{u}$. Ngược lại, nếu $\mathbf{v} = c\mathbf{u}$ thì cả hai vế bằng $|c| \, \lVert \mathbf{u} \rVert^2$; còn nếu $\mathbf{u} = c\mathbf{v}$ với $\mathbf{u} \neq \mathbf{0}$ thì $c \neq 0$ và $\mathbf{v} = c^{-1}\mathbf{u}$.

Với bất đẳng thức tam giác, @prop:orth-pythagoras và phần thứ nhất cho $\lVert \mathbf{u} + \mathbf{v} \rVert^2 \le \lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert + \lVert \mathbf{v} \rVert^2 = (\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert)^2$.
:::

::: lean thm:orth-cauchy-schwarz
:::

Vậy với $\mathbf{u}$ và $\mathbf{v}$ khác không, thương $\langle \mathbf{u}, \mathbf{v} \rangle / (\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert)$ nằm giữa $-1$ và $1$, và nó là côsin của đúng một [[angle]] $\theta$ trong $[0, \pi]$, như trong @def:angle. Với $f = 1$ và $g = x$ trên $[0, 1]$,
$$ \cos \theta = \frac{1/2}{1 \cdot (1/\sqrt3)} = \frac{\sqrt3}{2}, \qquad \theta = 30^\circ . $$
Góc giữa hai hàm số không có hình vẽ riêng, nhưng nó tuân theo mọi quy luật của góc trong mặt phẳng, vì hai vectơ bất kỳ sinh ra một không gian có số chiều không quá 2.

::: example ex:orth-make-orthogonal (Làm cho một đa thức trực giao với 1)
Trên các đa thức bậc không quá 2, dùng tích trong $\langle p, q \rangle = \int_{-1}^{1} p(x) q(x) \, dx$; chứng minh của @ex:orth-functions cũng đúng trên $[-1, 1]$. Với số $c$ nào thì $x^2 - c$ trực giao với hằng số 1? Ta cần
$$ \langle x^2 - c, 1 \rangle = \int_{-1}^{1} (x^2 - c) \, dx = \tfrac23 - 2c = 0, $$
nên $c = \tfrac13$. Liệu $x^2 - \tfrac13$ có trực giao với $x$ không? Tích $x^3 - \tfrac13 x$ là một hàm lẻ, nên tích phân của nó trên $[-1, 1]$ bằng 0. Ngoài ra $\langle 1, x \rangle = \int_{-1}^1 x \, dx = 0$. Vậy $1$, $x$ và $x^2 - \tfrac13$ đôi một trực giao. @exr:orth-legendre tiếp tục danh sách này.
:::

::: pitfall pit:orth-depends-on-product
Tính trực giao phụ thuộc vào tích trong. Các vectơ $\mathbf{u} = (1, 1)$ và $\mathbf{v} = (3, -2)$ có $\mathbf{u} \cdot \mathbf{v} = 1$, nên chúng không trực giao đối với tích vô hướng. Với tích có trọng số $w_1 = 2$ và $w_2 = 3$, ta có $\langle \mathbf{u}, \mathbf{v} \rangle_w = 2 \cdot 3 + 3 \cdot (-2) = 0$, và chúng trực giao. Trước khi nói “trực giao”, hãy nói rõ bạn dùng tích trong nào.
:::

::: pitfall pit:orth-length-not-additive
Độ dài không cộng được: $\lVert \mathbf{u} + \mathbf{v} \rVert$ không vượt quá $\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$, và dấu bằng chỉ xảy ra khi một vectơ là bội không âm của vectơ kia. Chính bình phương các độ dài mới cộng được, và chỉ với các vectơ trực giao.
:::

::: check chk:inner-products
1. $\langle \mathbf{u}, \mathbf{v} \rangle = u_1 v_1 + u_1 v_2 + u_2 v_1 + u_2 v_2$ có phải là một tích trong trên $\mathbb{R}^2$ không? Hãy thử $\mathbf{u} = \mathbf{v} = (1, -1)$.
2. Với tích trong @eq:orth-integral trên $[0, 1]$, tìm độ dài của $x^2$.
3. Tìm một vectơ khác không trực giao với $(1, 1)$ đối với tích có trọng số $w_1 = 2$ và $w_2 = 3$.
:::
