---
title: "Nguyên lý cực đại mạnh"
source: content/N9-partial-differential-equations/03-laplace-equation/03-plp-maximum.md
source_hash: "06a789dd"
translator: agent
reviewed_by: ""
---

## Tập liên thông

::: theorem thm:plp-strong-maximum (Nguyên lý cực đại mạnh cho hàm điều hòa) {lean="none: Mathlib has the maximum principle only for complex differentiable functions, not for harmonic functions on R^n"}
Cho $U$ là một tập mở và cho $u$ điều hòa trên $U$.

1. Cho $U$ liên thông. Nếu có một điểm $x_0 \in U$ với $u(x_0) \ge u(x)$ với mọi $x \in U$ thì $u$ là hằng trên $U$.
2. Cho $U$ bị chặn và khác rỗng, liên thông hay không, và cho $u$ liên tục trên $\bar U$. Khi đó
$$ \max_{\bar U} u = \max_{\partial U} u . $$ {#eq:plp-weak-maximum}

Cả hai phần cũng đúng cho cực tiểu.
:::

::: proof
*Phần 1.* Đặt $M = u(x_0)$ và $W = \{ x \in U : u(x) = M \}$. Khi đó $W$ khác rỗng, và tập này đóng trong $U$ vì $u$ liên tục. Ta chứng tỏ rằng $W$ mở. Cho $x \in W$ và $\bar B(x, r) \subseteq U$. Theo @eq:plp-mean-value
$$ 0 = M - u(x) = \frac{1}{\omega_n r^n} \int_{B(x, r)} \big( M - u(y) \big) \, dy . $$
Hàm dưới dấu tích phân liên tục và lớn hơn hay bằng $0$. Nếu nó dương tại một điểm thì nó dương ở gần điểm đó, và khi ấy tích phân cũng dương. Vậy $u = M$ trên $B(x, r)$, và $B(x, r) \subseteq W$. Vì $U$ liên thông nên $W = U$.

*Phần 2.* Tập $\bar U$ là compact, nên $u$ đạt một giá trị cực đại $M$ trên $\bar U$, tại một điểm $x_0$. Nếu $x_0 \in \partial U$ thì ta đã xong. Trong trường hợp ngược lại, cho $V$ là thành phần liên thông của $U$ chứa $x_0$. Tập này mở, vì mỗi hình cầu trong $U$ quanh một điểm của $V$ là liên thông và do đó nằm trong $V$. Theo phần 1, $u = M$ trên $V$, và do tính liên tục, $u = M$ trên $\bar V$.

Tập $V$ bị chặn và khác rỗng, nên nó không đóng: các tập con vừa mở vừa đóng duy nhất của $\mathbb{R}^n$ là $\emptyset$ và $\mathbb{R}^n$. Cho $z \in \bar V \setminus V$. Nếu $z$ thuộc $U$ thì một hình cầu trong $U$ quanh $z$ sẽ cắt $V$, và khi đó $z \in V$. Vậy $z \in \partial U$, và $u(z) = M$.

Với cực tiểu, ta dùng $-u$.
:::

Phần thứ nhất là **nguyên lý cực đại mạnh cho hàm điều hòa**. Phần thứ hai không cần tập liên thông. Nó thường được gọi là nguyên lý cực đại yếu. @fig:plp-maximum minh họa ý tưởng của phần thứ nhất.

::: figure fig:plp-maximum {fig=n9-plp-maximum width=0.8}
Một chuỗi hình cầu trong một tập liên thông $U$, đi từ $x_0$ đến $x$. Tâm của mỗi hình cầu nằm trong hình cầu đứng trước nó. Nếu $u$ đạt cực đại tại $x_0$ thì $u$ là hằng trên hình cầu thứ nhất. Vậy hàm đạt cực đại tại tâm tiếp theo, và cứ thế cho đến $x$.
:::

::: pitfall pit:plp-connected (Một cực đại bên trong không làm cho $u$ là hằng)
Cho $U$ là hợp của hai hình cầu mở có bao đóng rời nhau, $u = 1$ trên hình cầu thứ nhất và $u = 0$ trên hình cầu thứ hai. Khi đó $u$ điều hòa trên $U$ và đạt cực đại tại mọi điểm của hình cầu thứ nhất, nhưng $u$ không là hằng. Lý do là $U$ không liên thông. Phần 1 chỉ đúng trên thành phần chứa điểm cực đại. Phần 2 vẫn đúng: $u = 1$ trên biên của hình cầu thứ nhất.
:::

::: pitfall pit:plp-unbounded (Tập không bị chặn)
Trên nửa không gian $x_n > 0$, hàm $u = x_n$ điều hòa và bằng $0$ trên biên, nhưng bên trong nó không nhỏ hơn hay bằng $0$. Phần 2 cần một tập bị chặn, hoặc một điều kiện ở vô cực (@exr:plp-exterior).
:::

## Bài toán Dirichlet có nhiều nhất một nghiệm

Cho $U$ bị chặn. [[dirichlet-problem|Bài toán Dirichlet]] có nguồn là bài toán tìm $u$ lớp $C^2$ trên $U$ và liên tục trên $\bar U$ với
$$ -\Delta u = f \ \text{ trên } U , \qquad u = g \ \text{ trên } \partial U . $$ {#eq:plp-dirichlet}

::: corollary cor:plp-uniqueness (Tính duy nhất và sự phụ thuộc vào dữ kiện) {lean="none: needs the maximum principle for harmonic functions on R^n, which Mathlib does not have"}
Cho $U$ bị chặn, mở và khác rỗng. Cho $u_1$ và $u_2$ lớp $C^2$ trên $U$ và liên tục trên $\bar U$. Giả sử chúng là nghiệm của @eq:plp-dirichlet với cùng một hàm $f$ trên $U$ và với các giá trị biên $g_1$ và $g_2$. Khi đó
$$ \max_{\bar U} |u_1 - u_2| = \max_{\partial U} |g_1 - g_2| . $$ {#eq:plp-dependence}
Đặc biệt, @eq:plp-dirichlet có nhiều nhất một nghiệm.
:::

::: proof
Hàm $w = u_1 - u_2$ điều hòa trên $U$ và liên tục trên $\bar U$, với các giá trị biên $g_1 - g_2$. Theo phần 2 của @thm:plp-strong-maximum, áp dụng cho $w$ và cho $-w$, cả $\max w$ lẫn $\max (-w)$ đều đạt được trên $\partial U$. Số lớn hơn trong hai số này là $\max |w|$. Nếu $g_1 = g_2$ thì số đó bằng $0$.
:::

Vậy bài toán Dirichlet có hai trong ba tính chất của một bài toán đặt chỉnh (@def:pcl-well-posed): tính duy nhất và sự phụ thuộc vào dữ kiện. Sự tồn tại khó hơn. Chương 4 chứng minh nó cho các hình cầu, rồi cho nhiều tập khác.

::: example ex:plp-hot-side (Tâm của hình vuông)
Cho $Q = (0, 1)^2$. Cho $u$ là một hàm điều hòa bị chặn trên $Q$, thác triển liên tục được lên $\partial Q$ trừ các góc, với giá trị $1$ trên cạnh trên và $0$ trên các cạnh còn lại. Một hàm như vậy tồn tại: chương trình vẽ @fig:plp-opening tính tổng chuỗi của nó, gồm các số hạng $\sin(k\pi x) \sinh(k\pi y)$. Giá trị của $u$ tại tâm $c$ bằng bao nhiêu?

Quay hình vuông một góc $90$, $180$ và $270$ độ. Ta được thêm ba hàm điều hòa, mỗi hàm có giá trị $1$ trên một trong các cạnh kia. Tổng $s$ của bốn hàm có giá trị biên $1$, trừ tại các góc. Nếu $s = 1$ trên $Q$ thì $4u(c) = s(c) = 1$ và $u(c) = \frac14$.

Không thể áp dụng trực tiếp @cor:plp-uniqueness, vì $s$ không có giá trị tại các góc $p_1, \dots, p_4$. Đặt $w = s - 1$, một hàm bị chặn, và cho $\varepsilon > 0$. Hàm $q(x) = \sum_j \log \frac{2}{|x - p_j|}$ điều hòa và dương trên $Q$, và nó dần tới $\infty$ tại các góc. Vậy $w - \varepsilon q$ có giới hạn không vượt quá $0$ tại các điểm biên không phải là góc, và nó dần tới $-\infty$ tại các góc.

Nếu $w - \varepsilon q$ có một giá trị dương trên $Q$ thì nó sẽ có một cực đại dương trong $Q$. Theo nguyên lý cực đại mạnh, nó sẽ là một hằng số dương, trái với các giới hạn của nó tại biên. Do đó $w \le \varepsilon q$ với mỗi $\varepsilon > 0$, và vì vậy $w \le 0$. Cùng lập luận đó cho $-w$ cho ta $w = 0$.
:::

## So sánh khi có nguồn

Khi $\Delta w \ge 0$, cực đại cũng nằm trên biên. Ta chứng minh điều này trực tiếp, vì các mục sau cần đến nó.

::: lemma lem:plp-weak-maximum (Nguyên lý cực đại yếu) {lean="none: Mathlib has no weak maximum principle for functions with a nonnegative Laplacian on R^n"}
Cho $U$ bị chặn, mở và khác rỗng. Cho $w$ lớp $C^2$ trên $U$ và liên tục trên $\bar U$, với $\Delta w \ge 0$ trên $U$. Khi đó $\max_{\bar U} w = \max_{\partial U} w$.
:::

::: proof
Cho $\varepsilon > 0$ và $w_\varepsilon(x) = w(x) + \varepsilon |x|^2$. Khi đó $\Delta w_\varepsilon \ge 2n\varepsilon > 0$. Tại một điểm cực đại trong $U$, mọi $\partial^2 w_\varepsilon / \partial x_j^2$ đều không vượt quá $0$, nên $w_\varepsilon$ không có cực đại trong $U$. Cực đại của nó trên tập compact $\bar U$ nằm trên $\partial U$. Cho $|x| \le R$ trên $\bar U$. Khi đó với $x \in \bar U$
$$ w(x) \le w_\varepsilon(x) \le \max_{\partial U} w_\varepsilon \le \max_{\partial U} w + \varepsilon R^2 . $$
Cho $\varepsilon \to 0$.
:::

::: proposition prop:plp-bound (So sánh, và một chặn bằng hàm bậc hai) {lean="none: needs the weak maximum principle for the Laplacian on R^n, which Mathlib does not have"}
Cho $U$ bị chặn, mở và khác rỗng. Cho $u$ và $v$ lớp $C^2$ trên $U$ và liên tục trên $\bar U$.

1. Nếu $-\Delta u \le -\Delta v$ trên $U$ và $u \le v$ trên $\partial U$ thì $u \le v$ trên $U$.
2. Cho $u$ là nghiệm của @eq:plp-dirichlet với $|f| \le F$ trên $U$, và cho $U \subseteq \bar B(c, R)$. Khi đó với mọi $x \in U$
$$ |u(x)| \le \max_{\partial U} |g| + \frac{F}{2n} \big( R^2 - |x - c|^2 \big) . $$ {#eq:plp-bound}
:::

::: proof
*Phần 1.* Đặt $w = u - v$. Khi đó $\Delta w \ge 0$ trên $U$ và $w \le 0$ trên $\partial U$. Theo @lem:plp-weak-maximum, $w \le 0$.

*Phần 2.* Cho $v(x)$ là vế phải của @eq:plp-bound. Khi đó $-\Delta v = \frac{F}{2n} \cdot 2n = F$, nên $-\Delta(\pm u) = \pm f \le -\Delta v$. Biên $\partial U$ nằm trong $\bar B(c, R)$, nên $v \ge \max |g| \ge \pm u$ trên $\partial U$. Phần 1 cho $\pm u \le v$.
:::

::: example ex:plp-square (Giữa hai hàm bậc hai)
Cho $u$ là nghiệm của $-\Delta u = 1$ trên hình vuông $Q = (0, 1)^2$, với $u = 0$ trên $\partial Q$. Đây là độ cao của một màng dưới một tải trọng không đổi. Đặt $c = (\frac12, \frac12)$. Khi đó với mọi $x \in Q$
$$ \frac14 \Big( \frac14 - |x - c|^2 \Big) \le u(x) \le \frac14 \Big( \frac12 - |x - c|^2 \Big) . $$ {#eq:plp-square}
Vế phải suy ra từ phần 2 của @prop:plp-bound, vì $Q$ nằm trong hình cầu tâm $c$ với $R^2 = \frac12$. Với vế trái, trước hết $u \ge 0$ trên $Q$, theo phần 1 áp dụng cho $0$ và $u$. Hàm $v = \frac14(\frac14 - |x - c|^2)$ thỏa mãn $-\Delta v = 1$, và nó bằng $0$ trên đường tròn bán kính $\frac12$ tâm $c$, nơi $u \ge 0$. Vậy $v \le u$ trong hình tròn này, và bên ngoài nó $v \le 0 \le u$.

Tại tâm, $0.0625 \le u(c) \le 0.125$. Các phương trình năm điểm của @sec:plp-discrete cho $u(c) = 0.0737$.
:::

::: check chk:plp-maximum
1. Một hàm điều hòa trên một tập liên thông bị chặn $U$ liên tục trên $\bar U$, với $0 \le u \le 1$ trên $\partial U$, và cả hai giá trị đều đạt được. Đẳng thức $u(x) = 1$ có thể đúng tại một điểm $x \in U$ nào đó không?
2. Hai bộ dữ kiện biên sai khác nhau không quá $0.01$. Hai hàm điều hòa tương ứng có thể sai khác nhau bao nhiêu trong $U$?
3. Chặn nghiệm của $-\Delta u = f$, $|f| \le 1$, với $u = 0$ trên biên của một tập trong $\mathbb{R}^3$ nằm trong một hình cầu bán kính $1$.
:::
