---
title: "Đạo hàm"
source: content/N9-partial-differential-equations/03-laplace-equation/05-plp-derivatives.md
source_hash: "fe0878c4"
translator: agent
reviewed_by: ""
---

## Cận cho gradient

Một hàm điều hòa là trung bình các giá trị của chính nó. Nếu ta dời hình cầu đi một chút thì trung bình chỉ thay đổi một chút. Điều này chặn các đạo hàm bằng độ lớn của hàm.

::: proposition prop:plp-gradient (Cận cho các đạo hàm) {lean="none: needs the mean value property for harmonic functions on balls of R^n, which Mathlib has only in the plane"}
Cho $u$ điều hòa trên $U$ và cho $\bar B(x, r) \subseteq U$.

1. $\displaystyle |\nabla u(x)| \le \frac{2 \omega_{n-1}}{\omega_n r} \max_{\partial B(x, r)} |u| \le \frac{n}{r} \max_{\partial B(x, r)} |u|$.
2. Với mỗi đa chỉ số $\alpha$ với $|\alpha| = k \ge 1$,
$$ |D^\alpha u(x)| \le \Big( \frac{nk}{r} \Big)^k \max_{\bar B(x, r)} |u| . $$ {#eq:plp-derivative-bound}
:::

::: proof
*Phần 1.* Cho $e$ là một vectơ đơn vị và cho $h > 0$ đủ nhỏ để $\bar B(x, r + h) \subseteq U$. Gọi $M_h$ là giá trị lớn nhất của $|u|$ trên $\bar B(x, r + h)$. Đặt $B = B(x, r)$ và $B' = B(x + he, r)$. Theo tính chất giá trị trung bình trên cả hai hình cầu,
$$ u(x + he) - u(x) = \frac{1}{\omega_n r^n} \Big( \int_{B' \setminus B} u \, dy - \int_{B \setminus B'} u \, dy \Big) , $$
vì phần $B \cap B'$ triệt tiêu lẫn nhau. Một đường thẳng song song với $e$ cắt $B$ theo một khoảng, và cắt $B'$ theo cùng khoảng đó dịch đi $h$. Vậy nó cắt $B' \setminus B$ theo một tập có độ dài không quá $h$. Các đường thẳng cắt $B$ tạo thành một hình cầu số chiều $n - 1$, bán kính $r$. Do đó thể tích của $B' \setminus B$ không vượt quá $h \omega_{n-1} r^{n-1}$, và điều tương tự đúng cho $B \setminus B'$. Vì vậy
$$ \frac{|u(x + he) - u(x)|}{h} \le \frac{2 \omega_{n-1} r^{n-1}}{\omega_n r^n} \, M_h = \frac{2 \omega_{n-1}}{\omega_n r} \, M_h . $$
Cho $h \to 0$. Do tính liên tục đều, $M_h$ dần tới giá trị lớn nhất của $|u|$ trên $\bar B(x, r)$. Theo phần 2 của @thm:plp-strong-maximum cho $u$ và $-u$, giá trị này là giá trị lớn nhất trên $\partial B(x, r)$. Vậy cận thứ nhất đúng cho $|e \cdot \nabla u(x)|$. Nếu $\nabla u(x) \ne 0$, ta lấy $e = \nabla u(x)/|\nabla u(x)|$.

Với cận thứ hai ta cần $2\omega_{n-1} \le n\omega_n$. Hình cầu đơn vị chứa hình nón kép gồm các điểm $(y, t)$ với $y \in \mathbb{R}^{n-1}$ và $|y| < 1 - |t|$. Thể tích của hình nón kép là $\omega_{n-1} \int_{-1}^1 (1 - |t|)^{n-1} \, dt = \frac{2 \omega_{n-1}}{n}$.

*Phần 2.* Ta quy nạp theo $k$. Với $k = 1$, khẳng định suy ra từ phần 1. Cho $k \ge 2$ và viết $D^\alpha u = \partial_i (D^\beta u)$ với $|\beta| = k - 1$. Hàm $D^\beta u$ điều hòa theo @cor:plp-smooth. Đặt $M = \max_{\bar B(x, r)} |u|$. Phần 1 trên hình cầu bán kính $\frac{r}{k}$ cho
$$ |D^\alpha u(x)| \le \frac{nk}{r} \max_{\bar B(x, r/k)} |D^\beta u| . $$
Với $y \in \bar B(x, \frac{r}{k})$, hình cầu đóng tâm $y$ bán kính $\frac{(k-1) r}{k}$ nằm trong $\bar B(x, r)$. Theo giả thiết quy nạp trên hình cầu này,
$$ |D^\beta u(y)| \le \Big( \frac{n(k - 1) k}{(k - 1) r} \Big)^{k-1} M = \Big( \frac{nk}{r} \Big)^{k-1} M . $$
Tích của hai cận là @eq:plp-derivative-bound.
:::

Hằng số thứ nhất bằng $\frac{4}{\pi} \cdot \frac1r$ trong mặt phẳng và bằng $\frac32 \cdot \frac1r$ trong $\mathbb{R}^3$. @exr:plp-gradient chứng minh cận $\frac{n}{r}$ bằng định lý divergence.

::: example ex:plp-gradient-numbers (Một gradient nhiệt độ)
Trong một vật không có nguồn nhiệt, mọi nhiệt độ đều nằm giữa $0$ và $100$ độ. Gradient có thể lớn đến đâu tại một điểm cách bề mặt $2$ cm? Áp dụng phần 1 cho $u - 50$, một hàm có độ lớn không quá $50$. Với $n = 3$ và mỗi $r < 2$, gradient không vượt quá $\frac{3}{2r} \cdot 50$. Vậy nó không vượt quá $37.5$ độ trên mỗi cm.
:::

## Tính giải tích

::: proposition prop:plp-analytic (Hàm điều hòa là giải tích) {lean="none: thư viện này chỉ có trường hợp mặt phẳng, chưa có trường hợp `ℝⁿ`"}
Cho $u$ điều hòa trên $U$ và cho $\bar B(x_0, r) \subseteq U$. Khi đó với $|h| < \frac{r}{2 e n^{3/2}}$, chuỗi Taylor của $u$ tại $x_0$ hội tụ tuyệt đối, và
$$ u(x_0 + h) = \sum_\alpha \frac{D^\alpha u(x_0)}{\alpha!} \, h^\alpha . $$ {#eq:plp-taylor}
:::

::: proof
Đặt $M = \max_{\bar B(x_0, r)} |u|$ và $s = \frac{r}{2}$. Khi đó $|h| < s$. Với mỗi điểm $y$ trên đoạn thẳng từ $x_0$ đến $x_0 + h$, hình cầu $\bar B(y, s)$ nằm trong $\bar B(x_0, r)$. Theo @eq:plp-derivative-bound và định lý đa thức,
$$ \sum_{|\alpha| = k} \frac{|D^\alpha u(y)|}{\alpha!} \, |h^\alpha| \le M \Big( \frac{nk}{s} \Big)^k \sum_{|\alpha| = k} \frac{|h^\alpha|}{\alpha!} = M \Big( \frac{nk}{s} \Big)^k \frac{(|h_1| + \dots + |h_n|)^k}{k!} . $$
Ở đây $|h_1| + \dots + |h_n| \le \sqrt n \, |h|$, và $\frac{k^k}{k!} \le e^k$, vì $\frac{k^k}{k!}$ là một số hạng của chuỗi của $e^k$. Vậy vế trái không vượt quá $M q^k$ với
$$ q = \frac{e n^{3/2} |h|}{s} = \frac{2 e n^{3/2} |h|}{r} < 1 . $$
Với $y = x_0$, điều này cho thấy chuỗi hội tụ tuyệt đối. Theo công thức Taylor (phần 1 của @thm:taylor-higher-order-rn), hiệu giữa $u(x_0 + h)$ và tổng các số hạng với $|\alpha| < k$ là một tổng cùng dạng, với một điểm $y$ nào đó trên đoạn thẳng. Hiệu này không vượt quá $M q^k$, một số dần tới $0$.
:::

Vậy một hàm điều hòa trên một tập liên thông $U$ mà bằng $0$ trên một hình cầu nhỏ thì bằng $0$ trên toàn bộ $U$. Để thấy điều này, gọi $E$ là tập các điểm của $U$ tại đó mọi $D^\alpha u$ đều bằng $0$. Tập này đóng trong $U$. Theo @eq:plp-taylor nó mở. Nó khác rỗng, nên $E = U$.

## Định lý Liouville

::: corollary cor:plp-liouville (Định lý Liouville) {lean="none: thư viện này chỉ có trường hợp mặt phẳng, chưa có trường hợp `ℝⁿ`"}
Cho $u$ điều hòa trên toàn bộ $\mathbb{R}^n$.

1. Nếu $u$ bị chặn thì $u$ là hằng.
2. Nếu có $C$ và một số nguyên $k \ge 0$ với $|u(x)| \le C(1 + |x|)^k$ với mọi $x$ thì $u$ là một đa thức bậc không quá $k$.
:::

::: proof
Cho $|u| \le M$. Theo @prop:plp-gradient, $|\nabla u(x)| \le \frac{nM}{r}$ với mỗi $r > 0$. Cho $r \to \infty$. Khi đó $\nabla u = 0$, và $u$ là hằng theo @prop:zero-derivative-constant-rn. Phần 2 dùng các đạo hàm cấp $k + 1$ theo cùng cách đó, và @exr:plp-polynomial yêu cầu chứng minh phần này.
:::

Đa thức $x_1^2 - x_2^2$ cho thấy phần 2 là tốt nhất có thể với $k = 2$. Một cận ở một phía là đủ cho phần 1 (@exr:plp-positive).

## Giới hạn

::: proposition prop:plp-limits (Giới hạn của các hàm điều hòa) {lean="none: Mathlib has no theorem that a locally uniform limit of harmonic functions on R^n is harmonic"}
Cho $u_1, u_2, \dots$ điều hòa trên $U$, và cho $u_k \to u$ đều trên mỗi tập con compact của $U$. Khi đó $u$ điều hòa trên $U$, và $D^\alpha u_k \to D^\alpha u$ đều trên mỗi tập con compact của $U$, với mỗi $\alpha$.
:::

::: proof
Giới hạn $u$ là một hàm liên tục. Với $\bar B(x, r) \subseteq U$, các hàm hội tụ đều trên mặt cầu, nên $M_{u_k}(x, r) \to M_u(x, r)$. Vì $M_{u_k}(x, r) = u_k(x) \to u(x)$, ta được $u(x) = M_u(x, r)$. Theo @thm:plp-converse, $u$ điều hòa.

Cho $K \subset U$ compact. Chọn $r > 0$ sao cho tập $K_r$ gồm mọi điểm có khoảng cách đến $K$ không quá $r$ nằm trong $U$. Tập này compact. Với $x \in K$ và $|\alpha| = m \ge 1$, cận @eq:plp-derivative-bound cho hàm điều hòa $u_k - u$ cho
$$ |D^\alpha u_k(x) - D^\alpha u(x)| \le \Big( \frac{nm}{r} \Big)^m \max_{K_r} |u_k - u| \longrightarrow 0 . $$
:::

Với các hàm tổng quát, điều này sai: $\frac1k \sin(kx) \to 0$ đều trên $\mathbb{R}$, nhưng các đạo hàm $\cos(kx)$ không hội tụ.

::: check chk:plp-derivatives
1. Cho $u$ điều hòa trên $B(0, 1) \subset \mathbb{R}^2$ với $|u| \le 1$. Chặn $|\nabla u(0)|$, và so sánh với $u = x_1$.
2. Một hàm điều hòa trên $\mathbb{R}^n$ với $|u(x)| \le 5 + \sqrt{|x|}$ có là hằng không?
3. Cho $u$ điều hòa trên $\mathbb{R}^2$ và bằng $0$ khi $x_1^2 + x_2^2 < 1$. Giá trị $u(7, 7)$ bằng bao nhiêu?
:::
