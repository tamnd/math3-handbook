---
title: "Các hàm hợp lưu"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/07-hygf-confluent.md
source_hash: "421b5f5d"
translator: agent
reviewed_by: ""
---

## Bớt đi một tham số

Trong $F(a, b; c; \frac zb)$, ta cho $b \to \infty$. Điểm kỳ dị $z = b$ của phương trình dời ra vô cùng, nơi đã có sẵn một điểm kỳ dị khác. Trong chuỗi, $\frac{(b)_n}{b^n} \to 1$, và một tham số không còn nữa.

::: definition def:hygf-confluent (Các hàm siêu bội hợp lưu) {lean="none: Mathlib có chuỗi của M, chia cho một thừa số gamma, như một trường hợp của một hàm tổng quát hơn, nhưng không có U"}
Với $a \in \mathbb{C}$, $c \in \mathbb{C} \setminus \{0, -1, -2, \dots\}$ và $z \in \mathbb{C}$, **hàm siêu bội hợp lưu** $M$ là
$$ M(a, c, z) = \sum_{n=0}^{\infty} \frac{(a)_n}{(c)_n \, n!} \, z^n . $$ {#eq:hygf-kummer-m}
Với $\operatorname{Re} a > 0$, $c \in \mathbb{C}$ và $\operatorname{Re} z > 0$, đặt
$$ U(a, c, z) = \frac{1}{\Gamma(a)} \int_0^\infty e^{-zt} t^{a-1} (1 + t)^{c-a-1} \, dt . $$ {#eq:hygf-kummer-u}
:::

Tỉ số của hai số hạng liên tiếp của $M$ là $\frac{(n + a) \, z}{(n + c)(n + 1)}$. Tỉ số này tiến tới 0, nên $M$ là hàm nguyên theo $z$. Người ta gọi $M$ là hàm Kummer và $U$ là hàm Tricomi. Một số hàm mà ta đã biết là các trường hợp của $M$:
$$ M(a, a, z) = e^z , \qquad \operatorname{erf} x = \frac{2x}{\sqrt\pi} \, M \big( \tfrac12, \tfrac32, -x^2 \big) , \qquad \gamma(a, x) = \frac{x^a}{a} \, M(a, a + 1, -x) . $$ {#eq:hygf-confluent-members}
Hai công thức cuối là @exr:hygf-erf và @exr:hygf-incomplete.

*Phương trình.* Các hệ số $u_n$ của $M$ thỏa mãn $(n + 1)(n + c) u_{n+1} = (n + a) u_n$. Như trong @prop:hygf-ode, điều này có nghĩa là $\theta (\theta + c - 1) w = z (\theta + a) w$, tức là
$$ z w'' + (c - z) w' - a w = 0 . $$ {#eq:hygf-kummer-equation}
Hàm $U$ cũng thỏa mãn phương trình này. Đặt $\varphi(t) = e^{-zt} t^{a-1} (1 + t)^{c-a-1}$. Với $w = \int_0^\infty \varphi(t) \, dt$, @lem:gmfn-parameter cho phép ta lấy đạo hàm dưới dấu tích phân, và vế trái của @eq:hygf-kummer-equation là
$$ \int_0^\infty \varphi(t) \, \big( z t^2 - (c - z) t - a \big) \, dt = -\int_0^\infty \frac{d}{dt} \Big( e^{-zt} t^a (1 + t)^{c-a} \Big) \, dt = 0 . $$

::: proposition prop:hygf-kummer (Phép biến đổi Kummer) {lean="none: Mathlib có chuỗi này như một trường hợp của một hàm tổng quát hơn, nhưng không có phép biến đổi nào"}
Với $c \notin \{0, -1, -2, \dots\}$, ta có $\; M(a, c, z) = e^z M(c - a, c, -z)$.
:::

::: proof
Theo tích của hai chuỗi, hệ số của $z^n$ ở vế phải là
$$ \sum_{k=0}^{n} \frac{(-1)^k (c - a)_k}{(c)_k \, k! \, (n - k)!} = \frac{1}{n!} \sum_{k=0}^{n} \frac{(-n)_k (c - a)_k}{(c)_k \, k!} = \frac{1}{n!} \cdot \frac{(a)_n}{(c)_n} . $$
Ở đây ta đã dùng $\frac{n!}{(n - k)!} = (-1)^k (-n)_k$, rồi dùng tổng Vandermonde (@cor:hygf-vandermonde) với $b = c - a$.
:::

Với $a = -n$, trong đó $n \ge 0$ là số nguyên, $M(a, c, z)$ là một đa thức. Với $c = 1$, đây là các đa thức Laguerre, được nghiên cứu trong Chương 8. @fig:hygf-confluent cho thấy ba đa thức trong số đó, và một hàm không phải là đa thức.

::: figure fig:hygf-confluent {fig=n23-hygf-confluent width=0.8}
Các hàm $M(a, 1, x)$ với $a = -1, -2, -3$ và $a = \frac12$. Với $a = -n$, hàm là một đa thức bậc $n$ có $n$ không điểm dương. Với $a = \frac12$, hàm tăng như $e^x/\sqrt{\pi x}$.
:::

## Đối số lớn

Bổ đề Watson là công cụ cho $U$. Các số mũ trong @thm:asxp-watson là số thực. Ở đây $a$ là số phức, nên trước hết ta chứng minh một dạng của bổ đề với số mũ phức. Chứng minh vẫn như cũ.

::: lemma lem:hygf-watson (Bổ đề Watson với một số mũ phức) {lean="none: Mathlib có tích phân gamma nhưng không có khai triển nào cho tích phân Laplace"}
Cho $\operatorname{Re} \alpha > 0$. Cho $f \colon (0, \infty) \to \mathbb{C}$ liên tục từng khúc, với $|f(t)| \le C e^{\kappa t}$ khi $t \ge 1$. Giả sử với mỗi $N \ge 1$, ta có $f(t) = \sum_{n < N} h_n t^{\alpha + n - 1} + O(t^{\operatorname{Re} \alpha + N - 1})$ khi $t \to 0$. Cho $0 < \delta < \frac\pi2$. Khi đó, đều với $|\operatorname{Arg} \zeta| \le \frac\pi2 - \delta$,
$$ \int_0^\infty e^{-\zeta t} f(t) \, dt \sim \zeta^{-\alpha} \sum_{n=0}^{\infty} h_n \, \Gamma(\alpha + n) \, \zeta^{-n} \qquad (\zeta \to \infty) . $$
:::

::: proof
Cho $N \ge 1$, và gọi $f_N$ là hiệu của $f$ và $N$ số hạng đầu. Với $t \ge 1$, mỗi số hạng có giá trị tuyệt đối không vượt quá $|h_n| \, t^{\operatorname{Re} \alpha + N - 1}$. Vậy có một hằng số $B$ sao cho $|f_N(t)| \le B \, t^{\operatorname{Re} \alpha + N - 1} e^{\kappa_1 t}$ với mọi $t > 0$, trong đó $\kappa_1 = \max(\kappa, 0)$. Với $|\operatorname{Arg} \zeta| \le \frac\pi2 - \delta$, ta có $\operatorname{Re} \zeta \ge |\zeta| \sin \delta$. Nếu $|\zeta| \sin \delta \ge 2 \kappa_1$ thì
$$ \bigg| \int_0^\infty e^{-\zeta t} f_N(t) \, dt \bigg| \le B \, \frac{\Gamma(\operatorname{Re} \alpha + N)}{(\operatorname{Re} \zeta - \kappa_1)^{\operatorname{Re} \alpha + N}} \le B \, \Gamma(\operatorname{Re} \alpha + N) \Big( \frac{2}{|\zeta| \sin \delta} \Big)^{\operatorname{Re} \alpha + N} . $$
Cận này là $O(|\zeta^{-\alpha - N}|)$, vì $|\zeta^{-\alpha}|$ và $|\zeta|^{-\operatorname{Re} \alpha}$ khác nhau một thừa số bị chặn. Còn $N$ số hạng đầu cho các biểu thức $h_n \Gamma(\alpha + n) \zeta^{-\alpha - n}$. Công thức này là tích phân gamma khi $\zeta > 0$, và cả hai vế chỉnh hình với $\operatorname{Re} \zeta > 0$.
:::

::: theorem thm:hygf-confluent-asymptotic (Các hàm hợp lưu tại vô cùng) {lean="none: Mathlib có chuỗi của M như một trường hợp của một hàm tổng quát hơn, nhưng không có khai triển nào tại vô cùng"}
Cho $0 < \delta < \frac\pi2$.

1. Cho $\operatorname{Re} a > 0$ và $c \in \mathbb{C}$. Hàm $U(a, c, z)$ có một thác triển chỉnh hình từ $\operatorname{Re} z > 0$ lên hình quạt $|\arg z| < \frac{3\pi}{2}$, và đều với $|\arg z| \le \frac{3\pi}{2} - \delta$
$$ U(a, c, z) \sim z^{-a} \sum_{n=0}^{\infty} \frac{(a)_n (a - c + 1)_n}{n!} \, (-z)^{-n} \qquad (z \to \infty) . $$ {#eq:hygf-u-asymptotic}
2. Cho $a$ và $c$ đều không thuộc $\{0, -1, -2, \dots\}$. Đều với $|\operatorname{Arg} z| \le \frac\pi2 - \delta$
$$ M(a, c, z) \sim \frac{\Gamma(c)}{\Gamma(a)} \, e^z z^{a - c} \sum_{n=0}^{\infty} \frac{(1 - a)_n (c - a)_n}{n!} \, z^{-n} \qquad (z \to \infty) . $$ {#eq:hygf-m-asymptotic}
:::

Trong phần 1, hình quạt rộng hơn một vòng đầy đủ. Vì vậy, ở đây các điểm $z$ ứng với $\arg z$ và $\arg z - 2\pi$ là khác nhau. Hình quạt nằm trên mặt Riemann của lôgarit, và $z^s = e^{s (\ln |z| + i \arg z)}$ với acgumen đã cho.

::: proof
*Phần 1, thác triển.* Hàm $f(t) = t^{a-1} (1 + t)^{c-a-1}$ chỉnh hình trên mặt phẳng có vết cắt, tức là với $|\arg t| < \pi$. Kế hoạch là quay đường lấy tích phân. Với $|\gamma| < \pi$, đặt
$$ U_\gamma(z) = \frac{1}{\Gamma(a)} \int_0^\infty e^{-z e^{i\gamma} r} f(e^{i\gamma} r) \, e^{i\gamma} \, dr , \qquad |\arg z + \gamma| < \frac\pi2 . $$
Đây là tích phân của $e^{-zt} f(t)$ dọc theo tia $\arg t = \gamma$. Tích phân hội tụ, vì $\operatorname{Re}(z e^{i\gamma}) > 0$ và $f$ tăng không nhanh hơn một lũy thừa. Theo @lem:gmfn-parameter, $U_\gamma$ chỉnh hình trong hình quạt tương ứng, và $U_0 = U$.

Cho $\gamma_1 < \gamma_2$, và cho $z$ thuộc các hình quạt của cả hai góc này. Với mọi $\gamma$ giữa hai góc, $\cos(\arg z + \gamma) \ge \eta$ với một $\eta > 0$ nào đó. Theo định lý Cauchy (@thm:cint-simply-connected), các tích phân của $e^{-zt} f(t)$ dọc theo hai tia từ $|t| = r$ đến $|t| = R$ khác nhau bởi các tích phân dọc theo hai cung. Tích phân trên cung lớn có giá trị tuyệt đối không vượt quá $C R^{K} e^{-\eta |z| R}$ với các hằng số $C$ và $K$, và tích phân trên cung nhỏ là $O(r^{\operatorname{Re} a})$. Cả hai tiến tới 0 khi $R \to \infty$ và $r \to 0$. Vậy $U_{\gamma_1}(z) = U_{\gamma_2}(z)$. Các hình quạt ứng với $|\gamma| < \pi$ phủ $|\arg z| < \frac{3\pi}{2}$, và kết hợp lại, các hàm $U_\gamma$ là một hàm chỉnh hình trên hình quạt đó.

*Phần 1, khai triển.* Ở gần $t = 0$, ta có $f(t) = \sum_n \frac{(-1)^n (a - c + 1)_n}{n!} t^{a + n - 1}$. Ta dùng @lem:hygf-watson cho hàm $f(e^{i\gamma} r) e^{i\gamma}$ của $r$, với $\alpha = a$ và $\zeta = z e^{i\gamma}$. Các hệ số của hàm này chứa thừa số $e^{i\gamma(a + n)}$, và $\zeta^{-a-n} = e^{-i\gamma(a + n)} z^{-a-n}$. Vậy với mỗi $\gamma$, bổ đề cho cùng các số hạng
$$ \frac{\Gamma(a + n)}{\Gamma(a)} \cdot \frac{(-1)^n (a - c + 1)_n}{n!} \, z^{-a-n} = \frac{(a)_n (a - c + 1)_n}{n!} \, z^{-a} (-z)^{-n} , $$
đều với $|\arg z + \gamma| \le \frac\pi2 - \frac\delta2$. Năm giá trị $\gamma = 0$, $\pm \frac\pi2$, $\pm (\pi - \frac\delta2)$ cùng nhau phủ $|\arg z| \le \frac{3\pi}{2} - \delta$.

*Phần 2 với $\operatorname{Re} c > \operatorname{Re} a > 0$.* Như trong chứng minh của @thm:hygf-euler-integral, nhưng với chuỗi của $e^{zt}$, ta được
$$ M(a, c, z) = \frac{\Gamma(c)}{\Gamma(a) \Gamma(c - a)} \int_0^1 e^{zt} t^{a-1} (1 - t)^{c-a-1} \, dt = \frac{\Gamma(c) \, e^z}{\Gamma(a) \Gamma(c - a)} \int_0^1 e^{-zt} t^{c-a-1} (1 - t)^{a-1} \, dt . $$ {#eq:hygf-m-integral}
Phần của tích phân cuối trên $[\frac12, 1]$ là $O(e^{-\operatorname{Re} z/2})$, nhỏ hơn mọi lũy thừa của $\frac1z$ trong hình quạt. Đối với phần trên $(0, \frac12]$, ta dùng @lem:hygf-watson với $\alpha = c - a$ và $h_n = \frac{(1 - a)_n}{n!}$. Từ đó ta được @eq:hygf-m-asymptotic.

*Phần 2 trong trường hợp tổng quát.* Như trong @eq:hygf-raise-c và @eq:hygf-raise-b, việc so sánh các hệ số cho thấy
$$ \begin{aligned} M(a, c, z) &= M(a, c + 1, z) + \tfrac{a}{c (c + 1)} \, z \, M(a + 1, c + 2, z) , \\ M(a, c, z) &= M(a + 1, c + 1, z) - \tfrac{c - a}{c (c + 1)} \, z \, M(a + 1, c + 2, z) . \end{aligned} $$ {#eq:hygf-confluent-raise}
Giả sử @eq:hygf-m-asymptotic đúng cho hai hàm ở vế phải của dòng thứ nhất. Khi đó vế trái có một khai triển $\frac{\Gamma(c)}{\Gamma(a)} e^z z^{a-c} \sum_n p_n z^{-n}$, trong đó $p_n$ là một đa thức của $a$ và $c$. Với $\operatorname{Re} c > \operatorname{Re} a > 0$, ta biết rằng $p_n = \frac{(1 - a)_n (c - a)_n}{n!}$, vì các hệ số của một khai triển là duy nhất. Hai đa thức trùng nhau trên một tập mở thì bằng nhau, nên đẳng thức này đúng với mọi $a$ và $c$. Đối với dòng thứ hai, $p_n$ là một hàm hữu tỉ của $a$ và $c$ với mẫu số $a$, và cùng lập luận đó dùng được. Bây giờ ta tiến hành như trong chứng minh của @thm:hygf-continuation. Dòng thứ nhất làm tăng $c - a$ và chứng minh khẳng định với $\operatorname{Re} a > 0$ và mọi $c$. Sau đó dòng thứ hai làm tăng $a$ và chứng minh khẳng định với mọi $a \notin \{0, -1, -2, \dots\}$.
:::

Trong nửa mặt phẳng trái, khai triển của $M$ suy ra từ phép biến đổi Kummer. Ở đó $M$ có cỡ của $z^{-a}$, nếu $c - a$ không thuộc $\{0, -1, -2, \dots\}$. Vậy $M$ tăng như $e^z$ ở một phía và có dáng điệu của một lũy thừa ở phía kia, và @sec:asxp-stokes giải thích một sự thay đổi như vậy. Hàm $U$ là nghiệm của @eq:hygf-kummer-equation không chứa $e^z$ khi $z \to +\infty$. Tính chất này xác định $U$ sai khác một thừa số, vì $M$ và $U$ độc lập tuyến tính (@exr:hygf-wronskian).

::: example ex:hygf-u-ten (Một giá trị của U)
Với $a = c = 1$, ta có $U(1, 1, z) = \int_0^\infty \frac{e^{-zt}}{1 + t} \, dt$, và theo @eq:asxp-integral-laplace, tích phân này bằng $\frac1z S(\frac1z)$ với hàm $S$ của Chương 5. Khai triển là $\frac1z \big( 1 - \frac1z + \frac{2}{z^2} - \frac{6}{z^3} + \cdots \big)$. Tại $z = 10$, bốn số hạng cho $0.0914$, còn $U(1, 1, 10) = 0.0915633$. Sai số $-0.00016$ có giá trị tuyệt đối nhỏ hơn số hạng bị bỏ đầu tiên $0.00024$.

Đối với $M(\frac12, 1, 10)$, ba số hạng của @eq:hygf-m-asymptotic cho $\frac{e^{10}}{\sqrt{10 \pi}} \big( 1 + \frac{1}{40} + \frac{9}{3200} \big) = 4039.09$, và giá trị đúng là $4042.75$.
:::

## Các hàm Bessel

Các hàm Bessel thuộc họ hợp lưu, với đối số thuần ảo. Cho $\nu$ là số thực với $2\nu \notin \{-1, -2, -3, \dots\}$. Với $x > 0$ và hàm $J_\nu$ của @def:frob-bessel,
$$ J_\nu(x) = \frac{(x/2)^\nu}{\Gamma(\nu + 1)} \, e^{-ix} \, M \big( \nu + \tfrac12, 2\nu + 1, 2ix \big) . $$ {#eq:hygf-bessel}
Để chứng minh, đặt $w(z) = M(\nu + \frac12, 2\nu + 1, z)$ và $f(x) = e^{-ix} w(2ix)$. Ta thay $w = e^{ix} f$ vào @eq:hygf-kummer-equation với $z = 2ix$, nhân với $2i e^{-ix}$, và được
$$ x f'' + (2\nu + 1) f' + x f = 0 , \qquad f(0) = 1 . $$
Đối với một chuỗi lũy thừa $f = \sum f_n x^n$, phương trình này nói rằng $n (n + 2\nu) f_n = -f_{n-2}$ với $n \ge 1$, trong đó $f_{-1} = 0$. Thừa số $n (n + 2\nu)$ khác 0. Vậy $f_n = 0$ với $n$ lẻ, và $f_{2m} = \frac{(-1)^m}{4^m \, m! \, (\nu + 1)_m}$. Đây là chuỗi @eq:frob-bessel-series không có thừa số $\frac{(x/2)^\nu}{\Gamma(\nu + 1)}$.

::: check chk:hygf-confluent
1. Dùng phép biến đổi Kummer để viết $\operatorname{erf} x$ thành $e^{-x^2}$ nhân với một chuỗi có các số hạng dương.
2. Số hạng chính của $M(2, 5, -x)$ khi $x \to \infty$ là gì?
3. Với những $a$ và $c$ nào thì chuỗi trong @eq:hygf-u-asymptotic dừng, và vì sao khi đó chuỗi cho giá trị chính xác của $U$? Trước hết, hãy thử $a - c + 1 = 0$.
:::
