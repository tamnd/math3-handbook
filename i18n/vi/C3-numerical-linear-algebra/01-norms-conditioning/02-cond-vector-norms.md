---
title: Chuẩn vectơ
source: content/C3-numerical-linear-algebra/01-norms-conditioning/02-cond-vector-norms.md
source_hash: "495649a1"
translator: agent
reviewed_by: ""
---

Một [[norm|chuẩn]] trên $F^n$, với $F = \mathbb{R}$ hoặc $\mathbb{C}$, là một hàm $x \mapsto \lVert x \rVert$ dương với $x \ne 0$, thỏa $\lVert cx \rVert = |c| \, \lVert x \rVert$, và thỏa bất đẳng thức tam giác (@def:rn-norm). Chuẩn 1, chuẩn 2 và chuẩn max của A2 (@eq:man-p-norms) là ba thành viên của một họ. Các vectơ của $F^n$ là cột, và $y^* = \bar y^{\mathsf T}$ là chuyển vị liên hợp, nên $y^* x = \sum_i \bar y_i x_i$.

## Các chuẩn p

::: definition def:cond-p-norm (Chuẩn p)
Cho $1 \le p < \infty$. **Chuẩn $p$** của $x \in F^n$ là
$$ \lVert x \rVert_p = \Big( \sum_{i=1}^n |x_i|^p \Big)^{1/p} , $$ {#eq:cond-p-norm}
và $\lVert x \rVert_\infty = \max_i |x_i|$.
:::

::: lean def:cond-p-norm
:::

Ví dụ: với $x = (3, -4, 12)$, $\lVert x \rVert_1 = 19$, $\lVert x \rVert_2 = \sqrt{169} = 13$ và $\lVert x \rVert_\infty = 12$. Phép thử `TestPNorms` của gói `norms` kiểm tra các giá trị này bằng hàm `PNorm`.

Tên gọi $\lVert x \rVert_\infty$ là hợp lý, vì $\lVert x \rVert_p \to \lVert x \rVert_\infty$ khi $p \to \infty$. Thật vậy, nếu $m = \lVert x \rVert_\infty$, thì $m \le \lVert x \rVert_p \le n^{1/p} m$, và $n^{1/p} \to 1$. Với $p < 1$, công thức @eq:cond-p-norm không cho một chuẩn: với $p = \frac12$, các vectơ $e_1$ và $e_2$ có chuẩn 1, nhưng $e_1 + e_2$ có chuẩn $(1 + 1)^2 = 4$.

@fig:cond-unit-balls cho thấy các quả cầu đơn vị $\{x : \lVert x \rVert_p \le 1\}$ trong mặt phẳng. Chúng lớn dần theo $p$: nếu $p \le q$, thì $\lVert x \rVert_q \le \lVert x \rVert_p$. Để thấy điều này, hãy chia tỉ lệ $x$ sao cho $\lVert x \rVert_p = 1$. Khi đó mỗi $|x_i| \le 1$, nên $|x_i|^q \le |x_i|^p$, và tổng các $|x_i|^q$ không quá 1.

::: figure fig:cond-unit-balls {fig=c3-cond-unit-balls width=0.6}
Các quả cầu đơn vị của các chuẩn $p$ trong $\mathbb{R}^2$ với $p = 1, 1.5, 2, 4$ và $\infty$, từ trong ra ngoài. Tất cả chạm các trục ở khoảng cách 1. Trên đường chéo, điểm biên là $2^{-1/p} (1, 1)$. Quả cầu của chuẩn 1 là hình thoi, và đối ngẫu của nó, quả cầu của chuẩn $\infty$, là hình vuông.
:::

## Bất đẳng thức Hölder

Bất đẳng thức tam giác của các chuẩn $p$ không hiển nhiên khi $p \ne 1, 2, \infty$. Nó suy ra từ một bất đẳng thức cho tích. Với $1 \le p \le \infty$, số mũ liên hợp $q$ được định nghĩa bởi $1/p + 1/q = 1$, với $q = \infty$ khi $p = 1$ và $q = 1$ khi $p = \infty$.

::: theorem thm:cond-holder (Bất đẳng thức Hölder)
Cho $1 \le p \le \infty$ và cho $q$ là số mũ liên hợp. Với mọi $x, y \in F^n$,
$$ |y^* x| \le \sum_{i=1}^n |x_i| \, |y_i| \le \lVert x \rVert_p \, \lVert y \rVert_q . $$ {#eq:cond-holder}
Với mỗi $x$ có một $y \ne 0$ sao cho cả hai bất đẳng thức đều là đẳng thức.
:::

::: proof
Bất đẳng thức thứ nhất là bất đẳng thức tam giác cho môđun. Với $p = 1$, bất đẳng thức thứ hai đúng vì $|y_i| \le \lVert y \rVert_\infty$, và $p = \infty$ là cùng trường hợp đó với $x$ và $y$ đổi chỗ. Vậy cho $1 < p < \infty$. Trước hết ta chứng minh bất đẳng thức Young
$$ ab \le \frac{a^p}{p} + \frac{b^q}{q} \qquad (a, b \ge 0) . $$ {#eq:cond-young}
Nó hiển nhiên nếu $a = 0$ hoặc $b = 0$. Ngược lại, hàm lôgarit là lõm và $1/p + 1/q = 1$, nên
$$ \log\Big( \frac{a^p}{p} + \frac{b^q}{q} \Big) \ge \frac1p \log a^p + \frac1q \log b^q = \log ab . $$
Bây giờ cho $x, y \ne 0$, vì các trường hợp khác là hiển nhiên. Đặt $a_i = |x_i| / \lVert x \rVert_p$ và $b_i = |y_i| / \lVert y \rVert_q$. Khi đó $\sum_i a_i^p = \sum_i b_i^q = 1$, và @eq:cond-young cho
$$ \sum_i a_i b_i \le \frac1p \sum_i a_i^p + \frac1q \sum_i b_i^q = \frac1p + \frac1q = 1 . $$
Nhân với $\lVert x \rVert_p \, \lVert y \rVert_q$.

Với đẳng thức, cho $x \ne 0$ và $1 < p < \infty$, và đặt $y_i = x_i |x_i|^{p-2}$, với $y_i = 0$ khi $x_i = 0$. Khi đó $\bar y_i x_i = |x_i|^p$, nên $y^* x = \lVert x \rVert_p^p$. Vì $(p - 1) q = p$, $\lVert y \rVert_q = (\sum_i |x_i|^p)^{1/q} = \lVert x \rVert_p^{p/q}$, và $\lVert x \rVert_p \, \lVert y \rVert_q = \lVert x \rVert_p^{1 + p/q} = \lVert x \rVert_p^p$. Với $p = 1$, lấy $y_i = x_i / |x_i|$, hoặc $y_i = 0$ khi $x_i = 0$. Với $p = \infty$, lấy $y = e_k$, trong đó $|x_k|$ là môđun lớn nhất.
:::

::: lean thm:cond-holder
:::

Với $p = 2$, đây là bất đẳng thức Cauchy-Schwarz. Trường hợp đẳng thức cho một công thức của chuẩn $p$ dưới dạng một giá trị lớn nhất:
$$ \lVert x \rVert_p = \max_{\lVert y \rVert_q = 1} |y^* x| . $$ {#eq:cond-p-norm-max}
Với mỗi $y$, hàm $x \mapsto |y^* x|$ thỏa bất đẳng thức tam giác, và giá trị lớn nhất của các hàm như vậy cũng thỏa. Vậy $\lVert x + z \rVert_p \le \lVert x \rVert_p + \lVert z \rVert_p$, đó là bất đẳng thức Minkowski, và chuẩn $p$ là một chuẩn với mọi $p \ge 1$.

## Chuẩn đối ngẫu

Công thức @eq:cond-p-norm-max ghép chuẩn $p$ với chuẩn $q$. Mọi chuẩn đều có một bạn đồng hành như vậy.

::: definition def:cond-dual-norm (Chuẩn đối ngẫu)
Cho $\lVert \cdot \rVert$ là một chuẩn trên $F^n$. **Chuẩn đối ngẫu** của nó là
$$ \lVert y \rVert_D = \max_{x \ne 0} \frac{|y^* x|}{\lVert x \rVert} = \max_{\lVert x \rVert = 1} |y^* x| . $$ {#eq:cond-dual-norm}
Một **vectơ đối ngẫu** của $x \ne 0$ là một vectơ $y$ với $\lVert y \rVert_D = 1$ và $y^* x = \lVert x \rVert$.
:::

::: lean def:cond-dual-norm
:::

Giá trị lớn nhất tồn tại vì mặt cầu đơn vị của chuẩn là đóng và bị chặn, như với chuẩn toán tử (@def:man-operator-norm). Chuẩn đối ngẫu là một chuẩn: nó dương, vì $|y^* y| > 0$ với $y \ne 0$, và nó thỏa bất đẳng thức tam giác như một giá trị lớn nhất của các hàm $y \mapsto |y^* x|$. Định nghĩa cho dạng tổng quát của bất đẳng thức Hölder:
$$ |y^* x| \le \lVert y \rVert_D \, \lVert x \rVert . $$ {#eq:cond-dual-holder}
Theo @thm:cond-holder, đối ngẫu của chuẩn $p$ là chuẩn $q$. Vậy chuẩn 1 và chuẩn $\infty$ đối ngẫu với nhau, và chuẩn 2 là đối ngẫu của chính nó. Phép thử `TestDualVector` kiểm tra các vectơ đối ngẫu của `DualVector` với $p = 1, 2, 3$ và $\infty$.

::: proposition prop:cond-dual-dual (Đối ngẫu của đối ngẫu)
Đối ngẫu của chuẩn đối ngẫu là chuẩn ban đầu: $\lVert x \rVert_{DD} = \lVert x \rVert$ với mọi $x \in F^n$. Một cách tương đương, mọi $x \ne 0$ đều có một vectơ đối ngẫu.
:::

::: proof
Theo @eq:cond-dual-holder, $|y^* x| \le \lVert y \rVert_D \, \lVert x \rVert$, nên $\lVert x \rVert_{DD} \le \lVert x \rVert$. Với bất đẳng thức kia, cho $x \ne 0$ và $x_0 = x / \lVert x \rVert$. Quả cầu đơn vị $B$ của chuẩn là đóng, lồi và có $0$ là một điểm trong, và $x_0$ nằm trên biên của nó. Một tập lồi đóng có điểm trong có một siêu phẳng tựa tại mỗi điểm trên biên của nó [@hornjohnson2013, Section 5.5]. Vậy có một hàm tuyến tính thực khác không $\ell$ trên $F^n$ với $\ell(z) \le \ell(x_0)$ với mọi $z \in B$. Mọi hàm tuyến tính thực trên $F^n$ có dạng $\ell(z) = \operatorname{Re}(y^* z)$, và vì $\ell(0) = 0 < \ell(x_0)$, ta có thể chia tỉ lệ $y$ sao cho $\ell(x_0) = 1$. Với $z \in B$, chọn $\theta$ với $e^{i\theta} y^* z = |y^* z|$. Khi đó $e^{i\theta} z \in B$, và $|y^* z| = \ell(e^{i\theta} z) \le 1$. Vậy $\lVert y \rVert_D \le 1$. Ngoài ra $|y^* x_0| \le 1$ và $\operatorname{Re}(y^* x_0) = 1$, nên $y^* x_0 = 1$, $\lVert y \rVert_D = 1$ và $y^* x = \lVert x \rVert$. Vectơ $y$ này là một vectơ đối ngẫu của $x$, và nó cho thấy $\lVert x \rVert_{DD} \ge \lVert x \rVert$.
:::

::: lean prop:cond-dual-dual
:::

Ví dụ: các vectơ đối ngẫu của $x = (3, -4, 12)$ là $y = (1, -1, 1)$ với chuẩn 1, $y = x/13$ với chuẩn 2, và $y = (0, 0, 1)$ với chuẩn $\infty$. Một vectơ đối ngẫu không nhất thiết duy nhất. Với chuẩn $\infty$ và $x = (1, 1)$, mọi $y = (t, 1 - t)$ với $0 \le t \le 1$ đều là một vectơ đối ngẫu.

## Chuẩn tuyệt đối và chuẩn đơn điệu

Các chuẩn $p$ chỉ nhìn thấy môđun của các phần tử. Không phải chuẩn nào cũng vậy: $\lVert x \rVert = \lVert Mx \rVert_2$ với một $M$ khả nghịch là một chuẩn, và với $M$ có các hàng $(1, 1)$ và $(0, 1)$, nó cho các giá trị khác nhau tại $(1, 1)$ và $(1, -1)$. Ta viết $|x|$ cho vectơ các môđun $|x_i|$, và $|x| \le |y|$ khi $|x_i| \le |y_i|$ với mỗi $i$.

::: definition def:cond-absolute-norm (Chuẩn tuyệt đối và chuẩn đơn điệu)
Một chuẩn trên $F^n$ là **tuyệt đối** nếu $\lVert\, |x| \,\rVert = \lVert x \rVert$ với mọi $x$. Nó là **đơn điệu** nếu $|x| \le |y|$ kéo theo $\lVert x \rVert \le \lVert y \rVert$.
:::

::: lean def:cond-absolute-norm
:::

Các chuẩn $p$ có cả hai tính chất, và Bauer, Stoer và Witzgall đã chứng minh rằng hai tính chất này là một [@bauerstoerwitzgall1961]. Một dạng thứ ba của tính chất này, về ma trận đường chéo, là dạng mà các chương sau dùng.

::: proposition prop:cond-absolute-monotone (Chuẩn tuyệt đối là đơn điệu) {lean="none: bước từ chuẩn tuyệt đối sang chuẩn đơn điệu cần một lập luận lồi theo từng tọa độ, và Mathlib không có chuẩn tuyệt đối hay chuẩn đơn điệu trên F^n"}
Với một chuẩn trên $F^n$, các điều sau là tương đương.

1. Chuẩn là đơn điệu.
2. Chuẩn là tuyệt đối.
3. Với mọi ma trận đường chéo $D = \operatorname{diag}(d_1, \dots, d_n)$, chuẩn toán tử là $\lVert D \rVert = \max_i |d_i|$.
:::

::: proof
(1) kéo theo (2): các vectơ $x$ và $|x|$ có cùng các môđun, nên $|x| \le \big|\, |x| \,\big|$ và $\big|\, |x| \,\big| \le |x|$, và tính đơn điệu cho cả hai bất đẳng thức giữa $\lVert x \rVert$ và $\lVert\, |x| \,\rVert$.

(2) kéo theo (1): cho chuẩn là tuyệt đối và $|x| \le |y|$. Thay $x$ và $y$ bằng $|x|$ và $|y|$, điều này không làm thay đổi chuẩn của chúng. Ta có thể đi từ $|x|$ tới $|y|$ bằng cách tăng từng phần tử một, nên chỉ cần chứng minh rằng việc tăng một phần tử không làm giảm chuẩn. Cố định mọi phần tử trừ phần tử $k$, và cho $f(t)$ là chuẩn của vectơ có $t$ ở phần tử $k$, với $t$ thực. Hàm $f$ là lồi theo bất đẳng thức tam giác, và chẵn, vì chuẩn là tuyệt đối. Với $0 \le s \le t$ và $t > 0$, viết $s = \lambda t + (1 - \lambda)(-t)$ với $\lambda = (t + s)/(2t)$. Khi đó $f(s) \le \lambda f(t) + (1 - \lambda) f(-t) = f(t)$.

(1) kéo theo (3): $|Dx| \le \max_i |d_i| \cdot |x|$ theo từng phần tử, nên $\lVert Dx \rVert \le \max_i |d_i| \, \lVert x \rVert$. Nếu $|d_k|$ là lớn nhất, thì $\lVert D e_k \rVert = |d_k| \, \lVert e_k \rVert$, nên cận đạt được.

(3) kéo theo (1): cho $|x| \le |y|$. Đặt $d_i = x_i / y_i$ khi $y_i \ne 0$, và $d_i = 0$ trong trường hợp còn lại, khi đó $x_i = 0$. Khi đó $x = Dy$ và $|d_i| \le 1$, nên $\lVert x \rVert \le \lVert D \rVert \, \lVert y \rVert \le \lVert y \rVert$.
:::

Phản ví dụ: chuẩn $\lVert x \rVert = \lVert Mx \rVert_2$ ở trên không tuyệt đối, vì $(1, 1)$ có chuẩn $\sqrt5$ và $(1, -1)$ có chuẩn 1. Nó cũng không đơn điệu: $x = (1, 0)$ có chuẩn 1, còn $y = (1, -\frac12)$ có $My = (\frac12, -\frac12)$ và chuẩn $1/\sqrt2$, dù $|x| \le |y|$.

::: check chk:cond-vector-norms
1. Tìm $\lVert x \rVert_1$, $\lVert x \rVert_2$, $\lVert x \rVert_4$ và $\lVert x \rVert_\infty$ với $x = (1, -2, 2)$.
2. Tìm một vectơ đối ngẫu của $x = (1, -2, 2)$ với chuẩn 1 và với chuẩn $\infty$.
3. Chứng minh rằng $\lVert x \rVert = 2|x_1| + |x_2|$ là một chuẩn tuyệt đối trên $\mathbb{R}^2$, và tìm chuẩn đối ngẫu của nó.
:::
