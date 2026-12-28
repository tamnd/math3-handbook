---
title: "Các điểm tựa trù mật"
source: content/C17-convex-analysis/01-separation/06-csep-bishop-phelps.md
source_hash: "2f6feaf5"
translator: agent
reviewed_by: ""
---

Theo @thm:cvxs-supporting, mỗi điểm biên của một tập lồi đóng trong $\mathbb{R}^n$ có một siêu phẳng tựa. Trong vô hạn chiều, điều này không còn đúng, và định lý Bishop-Phelps thay nó bằng một phát biểu về tính trù mật.

## Điểm tựa

::: definition def:csep-support-point (Điểm tựa) {lean="none: Mathlib không có điểm tựa"}
Cho $C$ là một tập con lồi của một không gian định chuẩn $X$. Một điểm $x_0 \in C$ là một **điểm tựa** của $C$ nếu một $f \in X^*$ nào đó với $f \ne 0$ có $f(x_0) = \sup_C f$. Một $f$ như vậy là một phiếm hàm tựa của $C$ tại $x_0$.
:::

Một điểm tựa nằm trên biên của $C$. Nếu $x_0$ là một điểm trong và $f(z) > 0$, thì $x_0 + t z \in C$ với $t > 0$ nhỏ, và $f(x_0 + t z) > f(x_0)$.

Chiều ngược lại không đúng. Trong $\ell^2$, mỗi điểm của nón $\ell^2_+$ là một điểm biên, theo @sec:csep-core. Cho $x_0 = (1, \frac12, \frac13, \dots)$, và cho $f \in \ell^2$ có $f(x_0) = \sup f(\ell^2_+)$. Supremum này hữu hạn, nên $f_n \le 0$ với mỗi $n$, và supremum bằng $0$. Khi đó $\sum_n f_n / n = 0$ cho $f = 0$, nên $x_0$ không phải là một điểm tựa. Nhưng một điểm có $x_m = 0$ là một điểm tựa, với phiếm hàm $-e_m$, và các điểm này trù mật trong $\ell^2_+$.

## Một nón có điểm trong

Với $f \in X^*$ có $\lVert f \rVert = 1$ và $0 < k < 1$, cho
$$ K(f, k) = \{ x \in X : k \lVert x \rVert \le f(x) \} . $$ {#eq:csep-bp-cone}
Đây là một nón lồi đóng, vì $x \mapsto k \lVert x \rVert - f(x)$ liên tục, lồi và thuần nhất dương. Nó có điểm trong. Vì $\lVert f \rVert = 1 > k$, một $z$ nào đó với $\lVert z \rVert = 1$ có $f(z) > k$. Với $\lVert w \rVert < \delta$ ta được $f(z + w) > f(z) - \delta$ và $k \lVert z + w \rVert < k (1 + \delta)$. Vậy $z + w \in K(f, k)$ khi $\delta \le (f(z) - k)/(1 + k)$. Ngoài ra $K \cap (-K) = \{ 0 \}$, vì $x, -x \in K$ cho $k \lVert x \rVert \le f(x)$ và $k \lVert x \rVert \le -f(x)$.

Vậy quan hệ $x \preceq y$ khi $y - x \in K(f, k)$ là một thứ tự bộ phận trên $X$. Một điểm $x_0$ của một tập $C$ là cực đại đối với thứ tự này khi $(x_0 + K) \cap C = \{ x_0 \}$. @fig:csep-cone-order cho thấy một điểm như vậy của một hình elip.

::: figure fig:csep-cone-order {fig=c17-csep-cone-order width=0.8}
Hình elip $C$, phiếm hàm $f(z) = z_2$ và $k = 0.9$. Nón $x + K$ tại điểm $x$ cắt $C$ theo một tập có một điểm cực đại $x_0$, và nón $x_0 + K$ chỉ gặp $C$ tại $x_0$.
:::

::: lemma lem:csep-cone-order (Các điểm cực đại đối với thứ tự nón) {lean="none: không dự định nối với Lean"}
Cho $C$ là một tập con đóng khác rỗng của một không gian Banach $X$. Cho $f \in X^*$ có $\lVert f \rVert = 1$ và bị chặn trên trên $C$, cho $0 < k < 1$, và cho $K = K(f, k)$. Khi đó với mỗi $x \in C$ có một $x_0 \in C$ với $x_0 - x \in K$ và $(x_0 + K) \cap C = \{ x_0 \}$.
:::

::: proof
Cho $x_1 = x$. Khi đã có $x_n \in C$, cho $C_n = C \cap (x_n + K)$, một tập đóng chứa $x_n$, và chọn $x_{n+1} \in C_n$ với $f(x_{n+1}) \ge \sup_{C_n} f - 2^{-n}$. Vì $x_{n+1} \in x_n + K$ và $K + K \subseteq K$, ta có $C_{n+1} \subseteq C_n$.

Với $y \in C_{n+1}$ ta có $y - x_{n+1} \in K$ và $y \in C_n$, nên
$$ k \lVert y - x_{n+1} \rVert \le f(y) - f(x_{n+1}) \le \sup_{C_n} f - f(x_{n+1}) \le 2^{-n} . $$
Vậy $C_{n+1}$ nằm trong hình cầu bán kính $2^{-n}/k$ quanh $x_{n+1}$. Với $m > n$, điểm $x_m$ thuộc $C_{n+1}$, nên $(x_n)$ là một dãy Cauchy. Giới hạn $x_0$ của nó thuộc mỗi tập đóng $C_n$, vì $x_m \in C_n$ với $m \ge n$.

Khi đó $x_0 \in C_1$ cho $x_0 - x \in K$. Cho $y \in C$ với $y - x_0 \in K$. Vì $x_0 \in x_n + K$, ta cũng có $y \in x_n + K$, nên $y \in C_n$ với mỗi $n$. Khi đó $\lVert y - x_{n+1} \rVert \le 2^{-n}/k$ với mỗi $n$, và $y = x_0$.
:::

## Định lý Bishop-Phelps

Trong chứng minh của **định lý Bishop-Phelps**, @lem:csep-cone-order cho một điểm cực đại $x_0$ đối với thứ tự của $K(g, k)$, với $\lVert g \rVert = 1$. Một phiếm hàm $h$ tách $C$ khỏi nón mở $x_0 + \operatorname{int} K$, nên nó tựa $C$ tại $x_0$. Vì $h \ge 0$ trên nón, $h$ gần $g$ khi $k$ nhỏ.

::: theorem thm:csep-bishop-phelps (Định lý Bishop-Phelps) {lean="none: chứng minh được để lại cho một lượt làm sau"}
Cho $C$ là một tập con lồi đóng khác rỗng của một không gian Banach $X$.

1. Các điểm tựa của $C$ trù mật trong biên của $C$.
2. Nếu $C$ bị chặn, các phiếm hàm $f \in X^*$ đạt được $\sup_C f$ trù mật trong $X^*$.
:::

::: proof
Bước 1: các điểm cực đại là điểm tựa. Cho $g \in X^*$ với $\lVert g \rVert = 1$, cho $0 < k < 1$, và cho $x_0 \in C$ có $(x_0 + K) \cap C = \{ x_0 \}$ với $K = K(g, k)$. Tập $U = \{ w : k \lVert w \rVert < g(w) \}$ mở, lồi và khác rỗng, và $U \subseteq K \setminus \{ 0 \}$. Vậy $x_0 + U$ không gặp $C$. Phần 1 của @thm:csep-separation cho $h \in X^*$ và $\alpha$ với $h(c) \le \alpha < h(x_0 + w)$ với $c \in C$ và $w \in U$, sau khi đổi dấu. Cho $w \to 0$ trong $U$ dọc theo một tia để được $h(x_0) \ge \alpha \ge \sup_C h$. Vì $x_0 \in C$, ta cũng có $h(x_0) \le \sup_C h$, nên $h(x_0) = \alpha = \sup_C h$, và $h \ne 0$. Khi đó $x_0$ là một điểm tựa, và $h \ge 0$ trên $U$.

Bước 2: phần 1. Cho $x$ là một điểm biên của $C$, và cho $\varepsilon > 0$. Chọn $y \notin C$ với $\lVert y - x \rVert < \varepsilon / 2$. Theo @thm:hahn-separation-strict, một $g \in X^*$ nào đó với $\lVert g \rVert = 1$ có $g(y) > \sup_C g$. @lem:csep-cone-order với $k = \frac12$ cho $x_0 \in C$ với $x_0 - x \in K(g, \frac12)$ và $x_0$ cực đại. Theo bước 1, điểm $x_0$ là một điểm tựa. Và
$$ \tfrac12 \lVert x_0 - x \rVert \le g(x_0) - g(x) \le \sup_C g - g(x) < g(y) - g(x) \le \lVert y - x \rVert < \tfrac{\varepsilon}{2} . $$
Vậy $\lVert x_0 - x \rVert < \varepsilon$.

Bước 3: phần 2. Cho $g \in X^*$ và $\varepsilon > 0$. Nếu $g = 0$, thì $g$ đạt được supremum của nó. Nếu không, ta có thể co giãn và giả sử $\lVert g \rVert = 1$. Cho $k = \min(\frac18, \frac{\varepsilon}{3})$. Vì $C$ bị chặn, $g$ bị chặn trên trên $C$. @lem:csep-cone-order và bước 1 cho $x_0$ và $h$, được co giãn để $\lVert h \rVert = 1$, với $h(x_0) = \sup_C h$, $h \ge 0$ trên $U$. Ta chứng minh $\lVert h - g \rVert \le \varepsilon$.

Chọn $z$ với $\lVert z \rVert \le 1$ và $g(z) > 1 - k$. Khi đó $z \in U$, vì $k \lVert z \rVert \le k < 1 - k < g(z)$. Cho $x \in \ker g$ với $\lVert x \rVert \le 1$, và cho $0 < t < (1 - k)/k - 1$. Khi đó $k \lVert z \pm t x \rVert \le k (1 + t) < 1 - k < g(z \pm t x)$, nên $z \pm t x \in U$. Do đó $h(z) \pm t h(x) \ge 0$, và $\lvert h(x) \rvert \le h(z) / t \le 1/t$. Cho $t$ dần tới cận trên của nó. Trên hình cầu đơn vị của $\ker g$, điều này cho
$$ \lvert h(x) \rvert \le \delta , \qquad \delta = \frac{k}{1 - 2k} . $$
Theo @thm:hahn-norming, thu hẹp của $h$ lên $\ker g$ có một mở rộng $\psi \in X^*$ với $\lVert \psi \rVert \le \delta$. Khi đó $h - \psi$ triệt tiêu trên $\ker g$, nên $h - \psi = \lambda g$ với một số $\lambda$, theo @lem:csep-kernels.

Bây giờ $\lvert \lambda \rvert = \lVert h - \psi \rVert$ nằm giữa $1 - \delta$ và $1 + \delta$. Ngoài ra $\lambda g(z) = h(z) - \psi(z) \ge -\delta$, nên $\lambda \ge -\delta/(1 - k)$. Với $k \le \frac18$ ta có $\delta \le \frac16$ và $\delta/(1 - k) < 1 - \delta$. Vậy $\lambda \ge 1 - \delta$, và $\lvert \lambda - 1 \rvert \le \delta$. Sau cùng
$$ \lVert h - g \rVert \le \lVert h - \lambda g \rVert + \lvert \lambda - 1 \rvert = \lVert \psi \rVert + \lvert \lambda - 1 \rvert \le 2 \delta = \frac{2k}{1 - 2k} \le \frac{8k}{3} \le \varepsilon . $$
:::

## Một ví dụ trong $c_0$

Cho $C$ là hình cầu đơn vị đóng của $c_0$, nên $X^* = \ell^1$ (@sec:bop-dual) và $\sup_C f = \lVert f \rVert_1$. Phiếm hàm $g = (2^{-n})_{n \ge 1}$ có $\lVert g \rVert_1 = 1$. Với $x \in C$ ta có $1 - g(x) = \sum_n 2^{-n} (1 - x_n)$. Mỗi số hạng là $\ge 0$, và các số hạng có $x_n < \frac12$ là dương, vì $x_n \to 0$. Vậy $g(x) < 1$, và $g$ không đạt được supremum của nó trên $C$.

Phiếm hàm $h_N = (2^{-1}, \dots, 2^{-N}, 0, 0, \dots)$ đạt được supremum $\lVert h_N \rVert_1$ của nó tại điểm $(1, \dots, 1, 0, 0, \dots)$ của $C$, với $N$ số một. Và $\lVert g - h_N \rVert_1 = 2^{-N}$. Cùng lập luận đó chứng tỏ rằng các phiếm hàm đạt được supremum của chúng trên $C$ là các phiếm hàm có giá hữu hạn, một tập trù mật của $\ell^1$.

Phần 2 cần một tập bị chặn. Với nón không bị chặn $C = \ell^2_+$, các phiếm hàm đạt được supremum của chúng là các $f$ có $f_n \le 0$ với mỗi $n$, và chúng đạt nó tại $0$. Chúng không lập thành một tập trù mật.

## Định lý James

Định lý James, được phát biểu mà không chứng minh [@james1964], cho biết khi nào các phiếm hàm đạt được chuẩn của chúng lấp đầy đối ngẫu.

::: theorem thm:csep-james (Định lý James) {lean="none: Mathlib không có chứng minh của định lý James"}
Một không gian Banach $X$ là phản xạ nếu mỗi $f \in X^*$ đạt được chuẩn của nó trên $\overline{B}_X$.
:::

Chiều ngược lại dễ. Nếu $X$ phản xạ, thì $\overline{B}_X$ compact yếu (@thm:wtop-reflexive-ball). Mỗi $f \in X^*$ liên tục yếu, nên nó đạt được giá trị lớn nhất của nó trên $\overline{B}_X$, và giá trị lớn nhất này là $\lVert f \rVert$.

::: check chk:csep-bishop-phelps
1. Tìm mọi điểm tựa của hình tròn đơn vị đóng của $\mathbb{R}^2$, và một phiếm hàm tựa tại mỗi điểm.
2. Phiếm hàm $(1, 0, 0, \dots) \in \ell^1$ có đạt được supremum của nó trên hình cầu đơn vị đóng của $c_0$ không? Tại đâu?
3. Trong @eq:csep-bp-cone, mô tả $K(f, k)$ với $X = \mathbb{R}^2$ mang chuẩn Euclid, $f(x) = x_2$ và $k = \frac{1}{\sqrt 2}$.
:::
