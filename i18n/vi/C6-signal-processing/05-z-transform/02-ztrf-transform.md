---
title: "Biến đổi z"
source: content/C6-signal-processing/05-z-transform/02-ztrf-transform.md
source_hash: "fec413e2"
translator: agent
reviewed_by: ""
---

Hai chuỗi của Mục 5.1 hội tụ trên hai phần khác nhau của mặt phẳng. Mỗi tín hiệu có phần riêng của nó.

## Định nghĩa

::: definition def:ztrf-z-transform (Biến đổi z, miền hội tụ)
Cho $x$ là một tín hiệu. **Biến đổi z** của nó là
$$ X(z) = \sum_{n \in \mathbb{Z}} x[n]\, z^{-n} , $$ {#eq:ztrf-transform}
xác định tại mỗi $z \in \mathbb{C} \setminus \{0\}$ mà tại đó tổng hội tụ tuyệt đối. **Miền hội tụ** của $x$ là tập con mở lớn nhất của $\mathbb{C} \setminus \{0\}$ mà trên đó tổng hội tụ tuyệt đối.
:::

::: lean def:ztrf-z-transform
:::

Tín hiệu $x = (3, 0, 1)$ tại các thời điểm $-1, 0, 1$ có $X(z) = 3z + \frac1z$. Miền hội tụ của mọi tín hiệu hữu hạn là $\mathbb{C} \setminus \{0\}$.

Trên đường tròn đơn vị, $X(e^{i\omega}) = \sum_n x[n] e^{-in\omega} = \hat x(\omega)$. Vậy biến đổi $\hat x$ của @def:ltis-frequency-response là biến đổi z trên đường tròn đơn vị. Còn $X(\rho e^{i\omega})$ là biến đổi $\hat x$ của tín hiệu $x[n] \rho^{-n}$.

Sự hội tụ tuyệt đối tại $z$ chỉ phụ thuộc vào $|z|$, nên miền hội tụ là hợp của các đường tròn quanh $0$. Hai số $r, R \in [0, \infty]$ mô tả nó:
$$ r = \limsup_{n \to \infty} |x[n]|^{1/n} , \qquad \frac1R = \limsup_{n \to \infty} |x[-n]|^{1/n} . $$ {#eq:ztrf-radii}

::: proposition prop:ztrf-region (Miền hội tụ là một hình vành khăn) {lean="none: the annulus of convergence needs the root test for two sided Laurent series with the radii of eq:ztrf-radii, which Mathlib does not have"}
Cho $x$ là một tín hiệu, và cho $r$ và $R$ là các số của @eq:ztrf-radii.

(a) Tổng @eq:ztrf-transform hội tụ tuyệt đối khi $r < |z| < R$. Nó không hội tụ tuyệt đối khi $0 < |z| < r$, và cũng không khi $|z| > R$.

(b) Nếu $r < R$ thì miền hội tụ là hình vành khăn $r < |z| < R$. Trên đó $X$ chỉnh hình, và @eq:ztrf-transform là chuỗi Laurent của nó quanh $0$. Nếu $r \ge R$ thì miền hội tụ rỗng.

(c) Nếu hai tín hiệu có cùng biến đổi z trên một hình vành khăn chung $r' < |z| < R'$ nằm trong cả hai miền hội tụ thì chúng bằng nhau.
:::

::: proof
(a) Tổng lấy theo $n \ge 0$ là một chuỗi lũy thừa theo $\frac1z$ với các hệ số $x[n]$. Theo công thức Cauchy-Hadamard (@thm:cps-cauchy-hadamard), nó hội tụ tuyệt đối khi $|\frac1z| < \frac1r$, và các số hạng của nó không dần tới $0$ khi $|\frac1z| > \frac1r$. Tổng lấy theo $n < 0$ là một chuỗi lũy thừa theo $z$ với các hệ số $x[-n]$. Nó hội tụ tuyệt đối khi $|z| < R$, và các số hạng của nó không dần tới $0$ khi $|z| > R$.

(b) Với $r < R$ thì miền hội tụ chứa hình vành khăn mở theo (a), và mọi điểm khác của miền nằm trên một trong hai đường tròn. Một tập mở có một điểm như vậy chứa các điểm ở cả hai phía của đường tròn, và (a) loại trừ một phía. Hai chuỗi lũy thừa là các hàm chỉnh hình, nên $X$ cũng vậy. Với $r \ge R$ thì tổng chỉ có thể hội tụ tuyệt đối khi $|z| = r = R$, và một tập con của một đường tròn không chứa tập mở khác rỗng nào.

(c) Chuỗi Laurent của một hàm trên một hình vành khăn là duy nhất (@prop:laur-uniqueness).
:::

Mệnh đề không nói gì về hai đường tròn biên, và nói chung không có khẳng định nào đúng cho chúng. Hai tín hiệu $x[n] = 1$ và $x[n] = \frac{1}{(n+1)^2}$ với $n \ge 0$, và $x[n] = 0$ với $n < 0$, đều có miền hội tụ $|z| > 1$. Trên đường tròn $|z| = 1$ tổng thứ nhất không bao giờ hội tụ, còn tổng thứ hai luôn hội tụ.

Miền hội tụ có thể rỗng. Tín hiệu hằng $x[n] = 1$ với mọi $n$ có $r = R = 1$, và tổng của nó không hội tụ tại $z$ nào. Tín hiệu $\frac{1}{1 + n^2}$ cũng có $r = R = 1$. Tổng của nó hội tụ tuyệt đối trên đường tròn đơn vị và không ở nơi nào khác, nên nó có biến đổi $\hat x$ nhưng không có hình vành khăn nào.

## Một công thức, hai tín hiệu

::: example ex:ztrf-two-sequences (Hai dãy có chung một công thức)
Cho $a \ne 0$. Tín hiệu $u[n] = a^n$ với $n \ge 0$ và $u[n] = 0$ với $n < 0$ có biến đổi $U(z) = \sum_{n \ge 0} \big( \frac az \big)^n = \frac{1}{1 - a/z}$ khi $|z| > |a|$. Tín hiệu $v[n] = -a^n$ với $n < 0$ và $v[n] = 0$ với $n \ge 0$ có
$$ V(z) = -\sum_{m \ge 1} \Big( \frac za \Big)^m = -\frac{z/a}{1 - z/a} = \frac{1}{1 - a/z} \qquad (|z| < |a|) . $$
Công thức thì giống nhau, còn hai miền hội tụ là phía ngoài và phía trong của đường tròn đi qua $a$. Với $a = 0.7$ chỉ có $u$ nằm trong $\ell^1$, và với $a = 1.5$ chỉ có $v$.
:::

Vậy một biến đổi z là một công thức cùng với một hình vành khăn. Không cực điểm nào nằm trong hình vành khăn, vì $X$ chỉnh hình ở đó. Các đường tròn đi qua các cực điểm của một hàm hữu tỉ cắt mặt phẳng thành các hình vành khăn, mỗi hình ứng với một tín hiệu. Xem @fig:ztrf-regions.

::: figure fig:ztrf-regions {fig=c6-ztrf-regions width=1}
Ba tín hiệu (hàng trên) và miền hội tụ của chúng (hàng dưới, màu xám), với đường tròn đơn vị vẽ nét đứt và các cực điểm vẽ bằng dấu chéo. (a) $0.7^n$ với $n \ge 0$ có miền hội tụ ở phía ngoài đường tròn đi qua $0.7$. (b) $-1.5^n$ với $n < 0$ có miền hội tụ ở phía trong đường tròn đi qua $1.5$. (c) Tổng của hai tín hiệu này có hình vành khăn nằm giữa hai đường tròn.
:::

Nếu miền hội tụ chứa đường tròn đơn vị thì $x \in \ell^1$. Chiều ngược lại sai với $\frac{1}{1+n^2}$. Với các bộ lọc đệ quy của Mục 5.3 thì nó đúng.

## Các quy tắc

::: proposition prop:ztrf-rules (Các quy tắc của biến đổi z) {lean="none: thư viện này chỉ có các biến đổi của phần (a) và (b), chưa có các miền và các quy tắc khác"}
Cho $x$ và $y$ có các biến đổi $X$ và $Y$ với các miền hội tụ khác rỗng $A_x$ và $A_y$, và cho $c \in \mathbb{C} \setminus \{0\}$.

(a) Với $k \in \mathbb{Z}$, tín hiệu bị dời $S^k x$ có biến đổi $z^{-k} X(z)$ và miền hội tụ $A_x$.

(b) Tín hiệu $c^n x[n]$ có biến đổi $X(z/c)$ và miền hội tụ $|c| A_x$.

(c) Tín hiệu $n\, x[n]$ có biến đổi $-z X'(z)$ và miền hội tụ $A_x$.

(d) Nếu $A_x \cap A_y$ khác rỗng thì với $\alpha, \beta \in \mathbb{C}$, tín hiệu $\alpha x + \beta y$ có biến đổi $\alpha X + \beta Y$, và miền hội tụ của nó chứa $A_x \cap A_y$.

(e) Nếu $A_x \cap A_y$ khác rỗng thì tổng $\sum_k x[k]\, y[n-k]$ hội tụ tuyệt đối với mọi $n$. Biến đổi của $x * y$ là $X(z)\, Y(z)$, và miền hội tụ của nó chứa $A_x \cap A_y$.
:::

::: proof
Phần (a) là @exr:ztrf-shift. Với (b), $\sum_n c^n x[n] z^{-n} = \sum_n x[n] (z/c)^{-n}$. Phần (d) cộng hai tổng hội tụ tuyệt đối.

(c) Ta được lấy đạo hàm từng số hạng của một chuỗi Laurent trên hình vành khăn của nó, nên $-zX'(z) = \sum_n n\, x[n] z^{-n}$. Vì $n^{1/n} \to 1$ nên thừa số $n$ không làm thay đổi các số $r$ và $R$ của @eq:ztrf-radii.

(e) Cho $z \in A_x \cap A_y$. Vì mọi số hạng đều không âm, ta được lấy tổng theo thứ tự bất kỳ:
$$ \sum_n \sum_k |x[k]\, y[n-k]|\, |z|^{-n} = \Big( \sum_k |x[k]| |z|^{-k} \Big) \Big( \sum_m |y[m]| |z|^{-m} \Big) < \infty . $$
Vậy tổng bên trong hữu hạn với mỗi $n$, và cũng phép đổi thứ tự ấy, khi bỏ các dấu giá trị tuyệt đối, cho $X(z) Y(z)$.
:::

Phần (e) biến một tích chập thành một tích, như @eq:ltis-product-rule làm trên đường tròn, nhưng nó cũng dùng được cho những tín hiệu tăng lên.

Các miền hội tụ trong (d) và (e) có thể lớn hơn phần giao. Cho $x[n] = 2^n$ với $n \ge 0$, có miền hội tụ $|z| > 2$, và cho $y = \delta - 2S\delta$. Khi đó $X(z) Y(z) = \frac{1}{1 - 2/z} \cdot \big( 1 - \frac2z \big) = 1$, nên $x * y = \delta$, và miền hội tụ của nó là toàn bộ $\mathbb{C} \setminus \{0\}$. Không điểm của $Y$ đã khử cực điểm của $X$.

## Trở lại tín hiệu

::: theorem thm:ztrf-inversion (Nghịch đảo của biến đổi z) {lean="none: the inversion formula needs the circle integral of a Laurent series on an annulus term by term, which Mathlib does not give in this form"}
Cho $x$ có miền hội tụ khác rỗng $A$. Cho $\rho$ là một bán kính với $\{ |z| = \rho \} \subset A$, và cho đường tròn $|z| = \rho$ chạy một vòng ngược chiều kim đồng hồ. Khi đó với mọi $n \in \mathbb{Z}$
$$ x[n] = \frac{1}{2\pi i} \oint_{|z| = \rho} X(z)\, z^{n-1}\, dz . $$ {#eq:ztrf-inversion}
Nếu $X$ mở rộng được thành một hàm trên một tập mở chứa hình tròn $|z| \le \rho$, chỉnh hình trừ tại hữu hạn điểm, thì
$$ x[n] = \sum_{|p| < \rho} \operatorname{Res}\big( X(z)\, z^{n-1},\, p \big) , $$ {#eq:ztrf-residues}
trong đó tổng lấy theo các điểm kỳ dị $p$ của $X(z) z^{n-1}$ trong hình tròn $|z| < \rho$, kể cả $p = 0$ nếu nó là một điểm như vậy.
:::

::: proof
Theo @prop:ztrf-region, $X(z) = \sum_m x[-m]\, z^m$ là chuỗi Laurent của $X$ trên $A$. Theo @thm:laur-laurent hệ số của $z^m$ trong chuỗi này là $\frac{1}{2\pi i} \oint X(z)\, z^{-m-1}\, dz$, và đường tròn được có bán kính bất kỳ bên trong miền hội tụ. Đặt $m = -n$. Đây là @eq:ztrf-inversion. Công thức thứ hai là định lý thặng dư (@thm:res-residue-theorem) cho hàm $X(z)\, z^{n-1}$. Không điểm kỳ dị nào nằm trên đường tròn, vì đường tròn nằm trong $A$.
:::

Với $\frac{1}{1 - a/z}$, một đường tròn đi bên ngoài $a$ cho tín hiệu $u$ của @ex:ztrf-two-sequences, và một đường tròn đi bên trong $a$ cho $v$. Với $\rho = 1$ và $z = e^{i\omega}$ đó là công thức nghịch đảo @eq:ltis-inversion.

::: example ex:ztrf-inversion (Một cực điểm kép)
Cho $X(z) = \frac{1}{(1 - 0.5/z)^2}$ trên miền $|z| > 0.5$. Với $n \ge 0$, hàm $X(z) z^{n-1} = \frac{z^{n+1}}{(z - 0.5)^2}$ có một điểm kỳ dị, là một cực điểm cấp $2$ tại $0.5$. Theo @prop:res-higher-pole thặng dư của nó là đạo hàm của $z^{n+1}$ tại $0.5$, nên $x[n] = (n+1)\, 0.5^n$. Với $n < 0$, cho $\rho \to \infty$ trong @eq:ztrf-inversion. Tích phân không quá $C \rho^n$, và số này dần tới $0$, nên $x[n] = 0$. Các mẫu đầu tiên là $1, 1, 0.75, 0.5, 0.3125$.
:::

::: check chk:ztrf-transform
1. Tìm biến đổi và miền hội tụ của $x[n] = 0.5^{|n|}$. Nó có hai cực điểm nào?
2. Công thức $\frac{1}{1 - 0.5/z} + \frac{1}{1 - 3/z}$ thuộc về ba tín hiệu. Hãy nêu các miền hội tụ của chúng. Tín hiệu nào trong số đó nằm trong $\ell^1$?
3. Dùng @prop:ztrf-rules[(c)] để tìm biến đổi của $n\, a^n$ với $n \ge 0$.
:::
