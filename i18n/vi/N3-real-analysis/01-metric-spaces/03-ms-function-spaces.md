---
title: Không gian dãy và không gian hàm
source: content/N3-real-analysis/01-metric-spaces/03-ms-function-spaces.md
source_hash: "a72b06f7"
translator: agent
reviewed_by: ""
---

Một điểm của $\mathbb{R}^n$ là một danh sách $n$ số. Một dãy số thực $x = (x_1, x_2, x_3, \dots)$ là một danh sách không bao giờ kết thúc, và một hàm trên một khoảng là một danh sách có một mục cho mỗi điểm của khoảng đó. Ba khoảng cách của @sec:ms-distances có các dạng tương tự cho các danh sách dài hơn này, với tổng được thay bằng chuỗi hay tích phân và giá trị lớn nhất được thay bằng cận trên đúng. Vấn đề mới duy nhất là một chuỗi có thể phân kỳ và một cận trên đúng có thể bằng vô cùng. Vì vậy mỗi không gian dưới đây chỉ chứa các dãy hay các hàm mà khoảng cách là hữu hạn.

## Ba không gian dãy

::: definition def:ms-sequence-spaces (Các không gian $\ell^1$, $\ell^2$ và $\ell^\infty$)
Cho $x = (x_k)$ và $y = (y_k)$ là các dãy số thực, đánh chỉ số bởi $k = 1, 2, 3, \dots$

1. $\ell^1$ là tập các dãy có $\sum_{k=1}^\infty |x_k|$ hữu hạn, với mêtric $d_1(x, y) = \sum_{k=1}^\infty |x_k - y_k|$.
2. $\ell^2$ là tập các dãy có $\sum_{k=1}^\infty x_k^2$ hữu hạn, với mêtric $d_2(x, y) = \big( \sum_{k=1}^\infty (x_k - y_k)^2 \big)^{1/2}$.
3. $\ell^\infty$ là tập các dãy bị chặn, với mêtric $d_\infty(x, y) = \sup_k |x_k - y_k|$.

Đây là các **không gian dãy** của chương này. Ta viết $\lVert x \rVert_1 = d_1(x, 0)$, $\lVert x \rVert_2 = d_2(x, 0)$ và $\lVert x \rVert_\infty = d_\infty(x, 0)$.
:::

Mỗi khoảng cách là một số hữu hạn. Với $\ell^1$, các số hạng $|x_k - y_k| \le |x_k| + |y_k|$ có tổng hội tụ, nên tiêu chuẩn so sánh (@thm:comparison-test) cho một $d_1(x, y)$ hữu hạn. Với $\ell^2$, bất đẳng thức $(s - t)^2 \le 2s^2 + 2t^2$, tức là $(s + t)^2 \ge 0$ viết ở dạng khác, cho kết quả tương tự. Với $\ell^\infty$, nếu $|x_k| \le M$ và $|y_k| \le M'$ với mọi $k$, thì $|x_k - y_k| \le M + M'$. Tên $\ell^p$ thuộc về một họ có một không gian cho mỗi $p \ge 1$, mà @exr:ms-lp-spaces xét đến.

::: example ex:ms-sequence-spaces (Phần tử và không phải phần tử)
1. Dãy $x_k = 1/k$ thuộc $\ell^2$, vì $\sum 1/k^2$ hội tụ. Nó không thuộc $\ell^1$, vì chuỗi điều hòa phân kỳ.
2. Dãy $x_k = 2^{-k}$ thuộc cả ba không gian, với $\lVert x \rVert_1 = 1$, $\lVert x \rVert_2 = (1/3)^{1/2}$ và $\lVert x \rVert_\infty = 1/2$.
3. Dãy hằng $x_k = 1$ thuộc $\ell^\infty$ và không thuộc hai không gian kia.
4. Cho $e^{(n)}$ là dãy có số 1 ở vị trí $n$ và số 0 ở mọi vị trí khác. Với $m \ne n$, $d_1(e^{(m)}, e^{(n)}) = 2$, $d_2(e^{(m)}, e^{(n)}) = \sqrt{2}$ và $d_\infty(e^{(m)}, e^{(n)}) = 1$. Vậy mỗi không gian trong ba không gian này chứa vô hạn điểm cách nhau một khoảng cố định. Trong $\mathbb{R}^n$ điều này không thể xảy ra bên trong một tập bị chặn, theo định lý Bolzano-Weierstrass, và Chương 4 quay lại sự khác biệt này.
:::

Các ví dụ gợi ý các bao hàm $\ell^1 \subseteq \ell^2 \subseteq \ell^\infty$, và chúng đúng. Một dãy thuộc $\ell^2$ có $x_k^2 \to 0$, nên nó bị chặn. Một dãy thuộc $\ell^1$ có $|x_k| \le 1$ với mọi $k$ đủ lớn, và khi đó $x_k^2 \le |x_k|$, nên tiêu chuẩn so sánh đặt nó vào $\ell^2$.

Với $\ell^1$ và $\ell^\infty$, bất đẳng thức tam giác đến từ đường thẳng, như trong mặt phẳng. Với $\ell^1$, cộng các bất đẳng thức $|x_k - z_k| \le |x_k - y_k| + |y_k - z_k|$ theo $k$. Với $\ell^\infty$, vế phải không quá $d_\infty(x, y) + d_\infty(y, z)$ với mỗi $k$, nên cận trên đúng của các vế trái không quá tổng này. Với $\ell^2$, ta cần bất đẳng thức Cauchy-Schwarz cho chuỗi.

::: theorem thm:ms-cauchy-schwarz-sequences (Bất đẳng thức Cauchy-Schwarz cho dãy)
Cho $x$ và $y$ thuộc $\ell^2$. Khi đó chuỗi $\sum_{k=1}^\infty x_k y_k$ hội tụ tuyệt đối, và
$$ \Big| \sum_{k=1}^\infty x_k y_k \Big| \le \lVert x \rVert_2 \, \lVert y \rVert_2 . $$
Hơn nữa $d_2$ thỏa mãn bất đẳng thức tam giác, nên $\ell^2$ với $d_2$ là một không gian mêtric.
:::

::: proof
Với mỗi $n$, @lem:ms-cauchy-schwarz-sums áp dụng cho $|x_1|, \dots, |x_n|$ và $|y_1|, \dots, |y_n|$ cho
$$ \sum_{k=1}^n |x_k y_k| \le \Big( \sum_{k=1}^n x_k^2 \Big)^{1/2} \Big( \sum_{k=1}^n y_k^2 \Big)^{1/2} \le \lVert x \rVert_2 \, \lVert y \rVert_2 . $$
Các tổng riêng của $\sum |x_k y_k|$ tăng và bị chặn, nên chuỗi hội tụ, và tổng của nó không quá $\lVert x \rVert_2 \lVert y \rVert_2$. Vậy $\sum x_k y_k$ hội tụ tuyệt đối (@def:absolute-convergence), và $|\sum x_k y_k| \le \sum |x_k y_k|$ cho bất đẳng thức.

Với bất đẳng thức tam giác, lấy $x$, $y$ và $z$ thuộc $\ell^2$. Với mỗi $n$, @prop:ms-euclidean-triangle trong $\mathbb{R}^n$ cho
$$ \Big( \sum_{k=1}^n (x_k - z_k)^2 \Big)^{1/2} \le \Big( \sum_{k=1}^n (x_k - y_k)^2 \Big)^{1/2} + \Big( \sum_{k=1}^n (y_k - z_k)^2 \Big)^{1/2} \le d_2(x, y) + d_2(y, z) . $$
Cho $n \to \infty$. Vế trái dần tới $d_2(x, z)$, vì hàm căn bậc hai liên tục, và cận ở vế phải không phụ thuộc vào $n$. Vậy $d_2(x, z) \le d_2(x, y) + d_2(y, z)$. Tính dương và tính đối xứng thấy rõ từ công thức.
:::

Chứng minh này có một khuôn mẫu lặp lại trong giải tích. Chứng minh một bất đẳng thức cho các tổng hữu hạn, nhận xét rằng cận không phụ thuộc vào số các số hạng, rồi chuyển qua giới hạn. Các bất đẳng thức dạng $\le$ được giữ nguyên qua giới hạn; các bất đẳng thức ngặt thì không nhất thiết.

## Hàm bị chặn và khoảng cách đều

Cho $X$ là một tập bất kỳ, và cho $B(X)$ là tập các hàm bị chặn $f \colon X \to \mathbb{R}$. N1 đã định nghĩa chuẩn đều $\lVert f \rVert_X = \sup_{x \in X} |f(x)|$ của một hàm bị chặn (@def:uniform-norm) và dùng nó để đo sự hội tụ đều. Ở đây ta viết $\lVert f \rVert_\infty$ cho nó, như với dãy. Khoảng cách đều giữa hai hàm bị chặn là
$$ d_\infty(f, g) = \lVert f - g \rVert_\infty = \sup_{x \in X} |f(x) - g(x)| , $$
cận trên đúng của các khoảng cách theo chiều đứng giữa hai đồ thị (@fig:ms-uniform-distance).

::: figure fig:ms-uniform-distance {fig=n3-ms-uniform-distance width=0.6}
Các hàm $f(x) = \tfrac32 - (x - 1)^2$ và $g(x) = \tfrac{x}{2}$ trên $[0, 2]$. Khoảng cách theo chiều đứng lớn nhất giữa hai đồ thị đạt tại $x = \tfrac34$, nơi $f - g = \tfrac{17}{16}$. Vậy $d_\infty(f, g) = \tfrac{17}{16}$.
:::

::: theorem thm:ms-uniform-distance (Không gian các hàm bị chặn)
Với mỗi tập $X$, khoảng cách đều $d_\infty$ là một mêtric trên $B(X)$.
:::

::: proof
Hiệu của hai hàm bị chặn là bị chặn, nên $d_\infty(f, g)$ là một số hữu hạn, và nó không nhỏ hơn 0. Nếu $d_\infty(f, g) = 0$ thì $|f(x) - g(x)| \le 0$ với mỗi $x$, nên $f = g$. Tính đối xứng đúng vì $|f(x) - g(x)| = |g(x) - f(x)|$. Với bất đẳng thức tam giác, áp dụng quy tắc $\lVert u + v \rVert_\infty \le \lVert u \rVert_\infty + \lVert v \rVert_\infty$ của @prop:fs-norm-rules cho $u = f - g$ và $v = g - h$, có tổng bằng $f - h$.
:::

Với $X = \{1, 2, 3, \dots\}$, một hàm trên $X$ là một dãy, và $B(X)$ là $\ell^\infty$. Với $X = \{1, \dots, n\}$, $B(X)$ là $\mathbb{R}^n$ với $d_\infty$. Vậy $B(X)$ chứa các ví dụ trước với khoảng cách cực đại. Nó là không gian lớn nhất trong chương này, và @exr:ms-kuratowski chỉ ra rằng mỗi không gian mêtric nằm bên trong một không gian thuộc loại này.

Trong ngôn ngữ của $B(X)$, một dãy các hàm bị chặn $f_n$ hội tụ đều tới $f$ trên $X$ khi và chỉ khi $d_\infty(f_n, f) \to 0$, theo @prop:fs-uniform-norm. Vậy sự hội tụ đều, mà N1 xem như một khái niệm riêng, là sự hội tụ của một dãy điểm trong một không gian mêtric. Chương 2 định nghĩa sự hội tụ trong mỗi không gian mêtric, và Chương 7 nghiên cứu không gian các hàm liên tục với mêtric này.

## Khoảng cách $L^1$

Khoảng cách đều nhìn vào khoảng cách lớn nhất giữa hai đồ thị. Một khoảng cách khác nhìn vào mọi khoảng cách cùng lúc, qua tích phân của chúng. Cho $C[a, b]$ là tập các hàm liên tục $f \colon [a, b] \to \mathbb{R}$, và đặt
$$ d_1(f, g) = \int_a^b |f(x) - g(x)| \, dx . $$
Đây là diện tích giữa hai đồ thị (@fig:ms-l1-distance). Hàm $|f - g|$ liên tục, nên tích phân tồn tại (@thm:continuous-integrable).

::: figure fig:ms-l1-distance {fig=n3-ms-l1-distance width=0.6}
Cùng hai hàm như trong @fig:ms-uniform-distance. Diện tích tô đậm giữa hai đồ thị là $d_1(f, g)$. Hai đồ thị cắt nhau tại $x = (3 + \sqrt{17})/4$, nên diện tích gồm hai mảnh, và giá trị của nó vào khoảng $1.44$.
:::

::: proposition prop:ms-l1-distance (Khoảng cách $L^1$)
Hàm $d_1$ là một mêtric trên $C[a, b]$.
:::

::: proof
Tích phân của một hàm không âm là không âm, nên $d_1(f, g) \ge 0$, và tính đối xứng là rõ ràng. Với bất đẳng thức tam giác, lấy tích phân $|f - h| \le |f - g| + |g - h|$ trên $[a, b]$ và dùng tính tuyến tính và tính đơn điệu của tích phân (@thm:integral-properties). Với tính dương, cho $f \ne g$. Khi đó $|f - g|$ liên tục, không âm, và dương tại một điểm nào đó. Vậy tích phân của nó dương theo @prop:ri-positive-integral, và $d_1(f, g) > 0$.
:::

Chứng minh tính dương đã dùng tính liên tục. Trên tập lớn hơn gồm các hàm khả tích, hàm bằng 1 tại điểm $a$ và bằng 0 ở mọi nơi khác khác với hàm không, nhưng diện tích giữa chúng bằng 0. Vậy $d_1$ không phải là một mêtric ở đó, và việc sửa khiếm khuyết này dẫn tới không gian $L^1$ của Lebesgue, mà Chương 13 gặp.

Hai mêtric trên $C[a, b]$ so sánh được theo một chiều. Khoảng cách $|f - g|$ không quá $d_\infty(f, g)$ tại mỗi điểm, nên
$$ d_1(f, g) \le (b - a)\, d_\infty(f, g) . $$ {#eq:ms-l1-uniform}
Không có bất đẳng thức nào theo chiều ngược lại. Trên $[0, 1]$, các hàm $f_n(x) = x^n$ có $d_1(f_n, 0) = 1/(n + 1)$, dần tới 0, trong khi $d_\infty(f_n, 0) = 1$ với mọi $n$. Vậy dãy $f_n$ dần tới 0 theo mêtric $d_1$ nhưng không theo mêtric $d_\infty$. Khác với ba khoảng cách trên $\mathbb{R}^n$, hai mêtric tự nhiên trên cùng một không gian hàm có thể không thống nhất về việc dãy nào hội tụ.

::: check chk:ms-function-spaces
1. Cho $x_k = 1/k$ và $y_k = 1/(k + 1)$. Tính $d_\infty(x, y)$ trong $\ell^\infty$, và tổng $\sum_k |x_k - y_k|$ bằng cách khử liên tiếp. Vì sao tổng này không phải là một khoảng cách của $\ell^1$?
2. Tính $d_\infty(f, g)$ và $d_1(f, g)$ với $f(x) = x$ và $g(x) = x^2$ trên $[0, 1]$.
3. $x_k = 1/\sqrt{k}$ có thuộc $\ell^2$ không? Nó có thuộc $\ell^\infty$ không?
:::
