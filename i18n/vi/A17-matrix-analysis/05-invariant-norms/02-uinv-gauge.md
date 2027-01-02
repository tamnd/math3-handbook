---
title: Các hàm cỡ
source: content/A17-matrix-analysis/05-invariant-norms/02-uinv-gauge.md
source_hash: "e36284c9"
translator: agent
reviewed_by: ""
---

Một chuẩn bất biến unita chỉ phụ thuộc vào các giá trị kỳ dị, nên nó là một hàm của một danh sách trong $\mathbb{R}^n$. Trong mục này ta tìm các hàm xuất hiện như vậy. Với $x \in \mathbb{R}^n$ ta viết $|x| = (|x_1|, \dots, |x_n|)$, và $x \le y$ nghĩa là $x_i \le y_i$ với mỗi $i$. Các vectơ $e_1, \dots, e_n$ là cơ sở chuẩn của $\mathbb{R}^n$.

::: definition def:uinv-gauge (Hàm cỡ đối xứng) {lean="none: Mathlib có các chuẩn, nhưng không có lớp chuẩn này"}
Một hàm $\Phi : \mathbb{R}^n \to [0, \infty)$ là một hàm cỡ đối xứng nếu nó là một chuẩn trên $\mathbb{R}^n$ và
$$ \Phi(Px) = \Phi(x) \quad \text{và} \quad \Phi(Dx) = \Phi(x) $$
với mỗi $x \in \mathbb{R}^n$, mỗi ma trận hoán vị $P$ và mỗi ma trận chéo $D$ có các phần tử chéo $\pm 1$.
:::

Vậy một hàm cỡ đối xứng không đổi khi bạn sắp xếp lại các phần tử hoặc đổi dấu của chúng. Nói riêng $\Phi(x) = \Phi(|x|) = \Phi(|x|^\downarrow)$. Các ví dụ mà ta dùng nhiều nhất là các hàm sau. Với $1 \le p < \infty$, đặt
$$ \Phi_p(x) = \Big( \sum_{i = 1}^n |x_i|^p \Big)^{1/p} , \qquad \Phi_\infty(x) = \max_i |x_i| , $$
và với $1 \le k \le n$, đặt $\Phi_{(k)}(x) = S_k(|x|)$, tổng của $k$ số lớn nhất trong các số $|x_i|$. Mỗi hàm này không đổi khi đổi thứ tự và đổi dấu. Ở dưới, @lem:uinv-holder-lists chứng minh rằng $\Phi_p$ là một chuẩn. Hàm $\Phi_{(k)}$ là một chuẩn theo @eq:majz-max-form. Nó là giá trị lớn nhất của $\sum_{i \in I} |x_i|$ trên các tập $I$ có $k$ phần tử, và mỗi tổng này thỏa mãn bất đẳng thức tam giác. Giá trị lớn nhất của các hàm như vậy cũng thỏa mãn bất đẳng thức đó. Ngoài ra $\Phi_{(k)}(x) \ge \max_i |x_i|$, và số này dương khi $x \ne 0$. Chú ý rằng $\Phi_{(1)} = \Phi_\infty$ và $\Phi_{(n)} = \Phi_1$.

@fig:uinv-gauges cho thấy các hình cầu đơn vị của một vài hàm trong số này với $n = 2$.

::: figure fig:uinv-gauges {fig=a17-uinv-gauges width=0.95}
Các hình cầu đơn vị $\{x \in \mathbb{R}^2 : \Phi(x) \le 1\}$ của $\Phi_1$ (xanh mòng két), $\Phi_{3/2}$ (tím), $\Phi_2$ (cam), $\Phi_4$ (đỏ) và $\Phi_\infty$ (xanh dương). Với $n = 2$, các hàm Ky Fan là $\Phi_{(1)} = \Phi_\infty$ và $\Phi_{(2)} = \Phi_1$. Hãy để ý rằng mỗi quả cầu nằm giữa hình vuông xanh mòng két và hình vuông xanh dương, như @eq:uinv-gauge-bounds nói. Mỗi quả cầu không đổi qua các phép đối xứng qua các đường nét đứt.
:::

::: lemma lem:uinv-gauge-monotone (Các hàm cỡ là đơn điệu) {lean="none: Mathlib không có hàm cỡ đối xứng và không có tính trội"}
Cho $\Phi$ là một hàm cỡ đối xứng trên $\mathbb{R}^n$, và cho $x, y \in \mathbb{R}^n$.

1. Nếu $|x_i| \le |y_i|$ với mỗi $i$, thì $\Phi(x) \le \Phi(y)$.
2. Nếu $x$ và $y$ có các phần tử $\ge 0$ và $x \prec_w y$, thì $\Phi(x) \le \Phi(y)$.
:::

::: proof
Phần 1. Vì $\Phi(x) = \Phi(|x|)$, ta có thể giả sử $0 \le x \le y$. Trước hết cho $x$ và $y$ chỉ khác nhau ở phần tử thứ $i$, nên $0 \le x_i \le y_i$. Nếu $y_i = 0$, thì $x = y$, và không có gì phải chứng minh. Vậy cho $y_i > 0$. Cho $y'$ là $y$ với phần tử thứ $i$ được thay bằng $-y_i$, nên $\Phi(y') = \Phi(y)$. Đặt $t = x_i/y_i \in [0, 1]$. Khi đó
$$ x = \frac{1 + t}{2} \, y + \frac{1 - t}{2} \, y' , $$
vì phần tử thứ $i$ của vế phải là $\frac{1 + t}2 y_i - \frac{1 - t}2 y_i = ty_i = x_i$, và các phần tử khác là các phần tử của $y$. Theo bất đẳng thức tam giác, $\Phi(x) \le \frac{1 + t}2 \Phi(y) + \frac{1 - t}2 \Phi(y') = \Phi(y)$. Trong trường hợp tổng quát, cho $z^{(j)}$ có các phần tử $y_1, \dots, y_j, x_{j + 1}, \dots, x_n$, nên $z^{(0)} = x$ và $z^{(n)} = y$. Các danh sách $z^{(j - 1)}$ và $z^{(j)}$ chỉ khác nhau ở phần tử thứ $j$, và $0 \le x_j \le y_j$. Vậy $\Phi(z^{(j - 1)}) \le \Phi(z^{(j)})$ với mỗi $j$, và $\Phi(x) \le \Phi(y)$.

Phần 2. Theo phần 2 của @thm:majz-weak, có một $u \in \mathbb{R}^n$ với $x \le u$ và $u \prec y$. Theo phần 4 của @thm:majz-hlp, $u = \sum_P t_PPy$ với các trọng số $t_P \ge 0$ có tổng bằng $1$, trong đó $P$ chạy qua các ma trận hoán vị. Vậy
$$ \Phi(u) \le \sum_P t_P \Phi(Py) = \sum_P t_P \Phi(y) = \Phi(y) . $$
Vì $0 \le x \le u$, ta có $|x_i| \le |u_i|$ với mỗi $i$, và phần 1 cho $\Phi(x) \le \Phi(u) \le \Phi(y)$.
:::

Dấu có vai trò trong phần 2. Với $n = 1$, danh sách $(-2)$ bị trội yếu bởi $(1)$, nhưng $\Phi(-2) = 2\Phi(1)$.

Phần 1 cũng cho các cận. Cho $m = \max_i |x_i| = |x_j|$. Khi đó $|me_j| \le |x|$, nên $m\Phi(e_j) \le \Phi(x)$. Bất đẳng thức tam giác cho $x = \sum_i x_ie_i$ cho cận trên. Vì $\Phi(e_j) = \Phi(e_1)$ do tính đối xứng,
$$ \Phi(e_1) \max_i |x_i| \le \Phi(x) \le \Phi(e_1) \sum_{i = 1}^n |x_i| . $$ {#eq:uinv-gauge-bounds}
Do đó $|\Phi(x) - \Phi(y)| \le \Phi(x - y) \le \Phi(e_1) \sum_i |x_i - y_i|$, và $\Phi$ liên tục.

Tiếp theo ta chứng minh rằng $\Phi_p$ là một chuẩn. Chứng minh cho bất đẳng thức Hölder cho các danh sách, điều mà Mục 5.4 cần. Với $1 \le p \le \infty$, số mũ liên hợp $q$ được cho bởi $1/p + 1/q = 1$, với $q = \infty$ khi $p = 1$ và $q = 1$ khi $p = \infty$. Với một số thực $t$, đặt $\operatorname{sgn} t = 1$ nếu $t \ge 0$ và $\operatorname{sgn} t = -1$ nếu $t < 0$, nên $t \operatorname{sgn} t = |t|$.

::: lemma lem:uinv-holder-lists (Bất đẳng thức Hölder cho các danh sách) {lean="none: Mathlib có bất đẳng thức Hölder cho các tổng hữu hạn, nhưng không có dạng này với giá trị lớn nhất"}
Cho $1 \le p \le \infty$ với số mũ liên hợp $q$. Với $x, y \in \mathbb{R}^n$,
$$ \Big| \sum_{i = 1}^n x_iy_i \Big| \le \Phi_p(x)\Phi_q(y) , $$
và với mỗi $x$ có một $y$ với $\Phi_q(y) = 1$ và $\sum_i x_iy_i = \Phi_p(x)$. Vậy $\Phi_p(x) = \max\{\sum_i x_iy_i : \Phi_q(y) \le 1\}$, và $\Phi_p$ là một hàm cỡ đối xứng.
:::

::: proof
Trường hợp $p = 1$ suy ra từ $\sum_i |x_i||y_i| \le \max_j |y_j| \sum_i |x_i|$, và trường hợp $p = \infty$ là như vậy với $x$ và $y$ đổi chỗ cho nhau. Cho $1 < p < \infty$, nên $1 < q < \infty$. Trước hết ta chứng minh bất đẳng thức Young: $ab \le a^p/p + b^q/q$ với $a, b \ge 0$. Điều này rõ ràng nếu $a = 0$ hoặc $b = 0$. Trong trường hợp còn lại, dùng hàm $-\log$, hàm này lồi trên $(0, \infty)$ theo @prop:convex-second-derivative, vì đạo hàm cấp hai của nó là $1/t^2 > 0$. Với các trọng số $1/p$ và $1/q$,
$$ -\log\Big(\frac{a^p}{p} + \frac{b^q}{q}\Big) \le -\frac1p \log a^p - \frac1q \log b^q = -\log(ab) , $$
và hàm lôgarit tăng. Bây giờ $\Phi_p(x) = 0$ chỉ với $x = 0$, và bất đẳng thức là rõ ràng nếu $x = 0$ hoặc $y = 0$. Trong trường hợp còn lại, đặt $a_i = |x_i|/\Phi_p(x)$ và $b_i = |y_i|/\Phi_q(y)$. Khi đó $\sum_i a_i^p = \sum_i b_i^q = 1$, và bất đẳng thức Young cho
$$ \frac{\sum_i |x_iy_i|}{\Phi_p(x)\Phi_q(y)} = \sum_i a_ib_i \le \frac1p \sum_i a_i^p + \frac1q \sum_i b_i^q = \frac1p + \frac1q = 1 . $$
Vậy $|\sum_i x_iy_i| \le \sum_i |x_iy_i| \le \Phi_p(x)\Phi_q(y)$.

Bây giờ đến vectơ $y$. Với $x = 0$, lấy $y = e_1$. Cho $x \ne 0$. Với $p = 1$, lấy $y_i = \operatorname{sgn} x_i$. Với $p = \infty$, chọn $j$ với $|x_j| = \max_i |x_i|$ và lấy $y = (\operatorname{sgn} x_j)e_j$. Với $1 < p < \infty$, lấy
$$ y_i = \frac{\operatorname{sgn}(x_i)\, |x_i|^{p - 1}}{\Phi_p(x)^{p - 1}} . $$
Khi đó $\sum_i x_iy_i = \sum_i |x_i|^p/\Phi_p(x)^{p - 1} = \Phi_p(x)$. Vì $(p - 1)q = p$, ta được $\Phi_q(y)^q = \sum_i |x_i|^p/\Phi_p(x)^p = 1$. Trong mọi trường hợp $\Phi_q(y) = 1$ và $\sum_i x_iy_i = \Phi_p(x)$. Cùng với phần thứ nhất, điều này cho công thức với giá trị lớn nhất.

Công thức cho bất đẳng thức tam giác. Chọn $y$ với $\Phi_q(y) \le 1$ và $\sum_i (x_i + x'_i)y_i = \Phi_p(x + x')$. Khi đó $\Phi_p(x + x') = \sum_i x_iy_i + \sum_i x'_iy_i \le \Phi_p(x) + \Phi_p(x')$. Ngoài ra $\Phi_p(cx) = |c|\Phi_p(x)$, và $\Phi_p(x) > 0$ khi $x \ne 0$. Việc đổi thứ tự và đổi dấu không làm thay đổi $\Phi_p$.
:::

Bây giờ ta chuyển sang ma trận. Với một hàm cỡ đối xứng $\Phi$ trên $\mathbb{R}^n$ và $A \in M_n$, đặt
$$ \lVert A \rVert_\Phi = \Phi(\sigma(A)) = \Phi(\sigma_1(A), \dots, \sigma_n(A)) . $$

::: theorem thm:uinv-von-neumann (von Neumann) {lean="none: Mathlib không có chuẩn bất biến unita"}
1. Với mỗi hàm cỡ đối xứng $\Phi$ trên $\mathbb{R}^n$, hàm $A \mapsto \lVert A \rVert_\Phi$ là một chuẩn bất biến unita trên $M_n$.
2. Với mỗi chuẩn bất biến unita $N$ trên $M_n$, hàm $\Phi_N(x) = N(\operatorname{diag}(x))$ là một hàm cỡ đối xứng trên $\mathbb{R}^n$, và $N(A) = \Phi_N(\sigma(A))$ với mỗi $A \in M_n$.
3. Các ánh xạ $\Phi \mapsto \lVert \cdot \rVert_\Phi$ và $N \mapsto \Phi_N$ là các song ánh, và mỗi ánh xạ là nghịch đảo của ánh xạ kia.
:::

::: proof
Phần 1. Số $\lVert A \rVert_\Phi$ là $\ge 0$. Nếu $\lVert A \rVert_\Phi = 0$, thì $\sigma(A) = 0$, nên $\lVert Ax \rVert \le \sigma_1(A)\lVert x \rVert = 0$ với mỗi $x$ theo @eq:wmin-sigma-bounds, và $A = 0$. Với một số phức $c$ ta có $(cA)^*(cA) = |c|^2A^*A$, nên $\sigma(cA) = |c|\sigma(A)$ và $\lVert cA \rVert_\Phi = |c| \lVert A \rVert_\Phi$. Với bất đẳng thức tam giác, cho $A, B \in M_n$. Theo @cor:wmin-singular-sum,
$$ \sum_{i = 1}^k \sigma_i(A + B) \le \sum_{i = 1}^k \big(\sigma_i(A) + \sigma_i(B)\big) \qquad (k = 1, \dots, n) . $$
Danh sách $\sigma(A) + \sigma(B)$ giảm, vì nó là tổng của hai danh sách giảm, nên vế phải là $S_k(\sigma(A) + \sigma(B))$. Do đó $\sigma(A + B) \prec_w \sigma(A) + \sigma(B)$, và cả hai danh sách có các phần tử $\ge 0$. Phần 2 của @lem:uinv-gauge-monotone cho
$$ \lVert A + B \rVert_\Phi = \Phi(\sigma(A + B)) \le \Phi(\sigma(A) + \sigma(B)) \le \Phi(\sigma(A)) + \Phi(\sigma(B)) . $$
Cuối cùng $\sigma(UAV) = \sigma(A)$ với $U$ và $V$ unita, như ta đã thấy ở Mục 5.1. Vậy $\lVert UAV \rVert_\Phi = \lVert A \rVert_\Phi$.

Phần 2. Ánh xạ $x \mapsto \operatorname{diag}(x)$ từ $\mathbb{R}^n$ vào $M_n$ là tuyến tính và đơn ánh, nên $\Phi_N$ là một chuẩn trên $\mathbb{R}^n$. Cho $P$ là một ma trận hoán vị với $Pe_j = e_{\pi(j)}$. Khi đó $(Px)_{\pi(j)} = x_j$, và
$$ P\operatorname{diag}(x)P^Te_{\pi(j)} = P\operatorname{diag}(x)e_j = x_je_{\pi(j)} = (Px)_{\pi(j)} e_{\pi(j)} . $$
Vậy $P\operatorname{diag}(x)P^T = \operatorname{diag}(Px)$. Ma trận $P$ là trực giao thực, do đó là unita, nên $\Phi_N(Px) = N(P\operatorname{diag}(x)P^T) = \Phi_N(x)$. Một ma trận chéo $D$ có các phần tử $\pm 1$ là unita, và $D\operatorname{diag}(x) = \operatorname{diag}(Dx)$, nên $\Phi_N(Dx) = \Phi_N(x)$. Do đó $\Phi_N$ là một hàm cỡ đối xứng. Theo @cor:spec-svd, có các ma trận unita $U$ và $V$ với $A = U\operatorname{diag}(\sigma(A))V^*$. Do đó $N(A) = N(\operatorname{diag}(\sigma(A))) = \Phi_N(\sigma(A))$.

Phần 3. Phần 2 nói rằng chuẩn $\lVert \cdot \rVert_{\Phi_N}$ là $N$. Ngược lại, bắt đầu với $\Phi$ và đặt $N = \lVert \cdot \rVert_\Phi$. Ma trận $\operatorname{diag}(x)^*\operatorname{diag}(x) = \operatorname{diag}(|x_1|^2, \dots, |x_n|^2)$ có các trị riêng $|x_i|^2$, nên $\sigma(\operatorname{diag}(x)) = |x|^\downarrow$. Do đó $\Phi_N(x) = \Phi(|x|^\downarrow) = \Phi(x)$, và $\Phi_N = \Phi$.
:::

Vậy mỗi chuẩn bất biến unita có dạng $\lVert \cdot \rVert_\Phi$, và từ nay ta dùng ký hiệu này. Các chuẩn của các ví dụ có tên riêng. Chuẩn Ky Fan $k$ là tổng của $k$ giá trị kỳ dị lớn nhất,
$$ \lVert A \rVert_{(k)} = \sigma_1(A) + \dots + \sigma_k(A) , $$
chuẩn của $\Phi_{(k)}$. Chuẩn Schatten $p$ là chuẩn của $\Phi_p$: $\lVert A \rVert_p = (\sum_i \sigma_i(A)^p)^{1/p}$ với $1 \le p < \infty$, và $\lVert A \rVert_\infty = \sigma_1(A) = \lVert A \rVert$. Chuẩn Schatten $2$ là chuẩn Frobenius, vì $\sum_i \sigma_i(A)^2 = \operatorname{tr} A^*A$. Chuẩn Schatten $1$, tức $\lVert A \rVert_1 = \lVert A \rVert_{(n)}$, là chuẩn vết, còn gọi là chuẩn hạt nhân. Ở Mục 5.1 ta đã gặp $\lVert \cdot \rVert_\infty$, $\lVert \cdot \rVert_2$ và $\lVert \cdot \rVert_1$.

Một chuẩn bất biến unita trên các ma trận chữ nhật được xây dựng theo cùng cách. Cho $A$ là ma trận cỡ $m \times n$, đặt $s = \max(m, n)$, và cho $\hat A$ là ma trận cỡ $s \times s$ có $A$ ở góc trên bên trái và các số $0$ ở các chỗ còn lại. Khi đó $\hat A^*\hat A$ có các trị riêng của $A^*A$ và một số số $0$, nên $\sigma_i(\hat A) = \sigma_i(A)$ với mỗi $i$. Với một hàm cỡ đối xứng $\Phi$ trên $\mathbb{R}^s$, ta đặt $\lVert A \rVert_\Phi = \lVert \hat A \rVert_\Phi = \Phi(\sigma_1(A), \dots, \sigma_s(A))$. Khi đó các kết quả của chương này cho ma trận vuông áp dụng được cho $\hat A$. Chương 6 dùng dạng này.

::: check chk:uinv-gauge
1. Cho $A = \begin{pmatrix} 0 & 2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$. Tìm $\sigma(A)$, ba chuẩn Ky Fan của $A$ và $\lVert A \rVert_2$.
2. Hàm $\Phi(x) = |x_1| + 2|x_2|$ có phải là một hàm cỡ đối xứng trên $\mathbb{R}^2$ không?
3. Chứng minh rằng $\Phi(x) = \max(\Phi_\infty(x), \Phi_1(x)/2)$ là một hàm cỡ đối xứng trên $\mathbb{R}^3$.
:::
