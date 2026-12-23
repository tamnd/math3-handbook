---
title: Định lý phân tích Hadamard
source: content/N5-complex-analysis/11-entire/07-ent-hadamard.md
source_hash: "6bd61e50"
translator: agent
reviewed_by: ""
---

Thừa số $e^{g}$ trong định lý Weierstrass có thể là một hàm nguyên bất kỳ không có không điểm. Với các hàm có cấp hữu hạn, Hadamard chứng tỏ rằng $g$ là một đa thức, và rằng tích có thể lấy với một nhân tử sơ cấp cố định. Khi đó các không điểm xác định hàm, sai khác hữu hạn hằng số.

## Giống

::: definition def:ent-genus (Giống)
Cho $a_1, a_2, \dots$ là các số phức khác không với $|a_n| \to \infty$ và số mũ hội tụ hữu hạn. [Giống]{.idx} của dãy là số nguyên nhỏ nhất $p \ge 0$ với $\sum_n |a_n|^{-(p + 1)} < \infty$. Tích $\prod_n E_p(z/a_n)$ với $p$ này là [tích chính tắc]{.idx} của dãy.
:::

::: lean def:ent-genus
:::

Theo @thm:ent-weierstrass với mọi $p_n = p$, tích chính tắc hội tụ và là hàm nguyên. Nếu $\lambda$ là số mũ hội tụ, thì $p \le \lambda \le p + 1$. Các không điểm khác $0$ của $\sin \pi z$ có giống $1$, và các không điểm của $\cos \sqrt{z}$ có giống $0$.

## Định lý

::: theorem thm:ent-hadamard (Định lý phân tích Hadamard) {lean="none: the factorization theorem of Hadamard is not in Mathlib; the proof is long"}
Cho $f$ là hàm nguyên có cấp hữu hạn $\rho$, có một không điểm cấp $m \ge 0$ tại $0$ và các không điểm khác $a_1, a_2, \dots$, lặp lại theo cấp của chúng. Cho $p$ là số nguyên với $p \le \rho < p + 1$. Khi đó $\sum_n |a_n|^{-(p + 1)} < \infty$, và
$$ f(z) = z^m e^{g(z)} \prod_{n} E_p \Big( \frac{z}{a_n} \Big) $$ {#eq:ent-hadamard}
với $g$ là một đa thức có bậc không vượt quá $p$.
:::

::: proof
Cho $f_0(z) = f(z)/z^m$. Nó là hàm nguyên với $f_0(0) \ne 0$. Trên $|z| = r \ge 1$ ta có $|f_0| \le |f|$, nên $f_0$ thỏa cùng các cận $M(r) \le e^{r^{\lambda}}$. Cố định $\lambda$ với $\rho < \lambda < p + 1$. Theo @prop:ent-zero-count, $\sum |a_n|^{-(p + 1)} < \infty$ và $n(R) \le R^{\lambda}$ với $R$ lớn. Theo @thm:ent-weierstrass với $p_n = p$, ta có $f_0 = e^{g} P$ với $P = \prod E_p(z/a_n)$ và $g$ là hàm nguyên.

Bước 1. Từ chứng minh của @prop:ent-elementary-bound, $E_p'(w)/E_p(w) = -w^p/(1 - w)$. Vậy @eq:ent-log-derivative cho, ngoài các không điểm,
$$ \frac{f_0'}{f_0}(z) = g'(z) + \sum_n \frac{(z/a_n)^p}{z - a_n} . $$
Mỗi số hạng bằng $\frac{1}{z - a_n}$ cộng một đa thức có bậc nhỏ hơn $p$. Lấy đạo hàm $p$ lần, từng số hạng (@cor:cif-series):
$$ \Big( \frac{f_0'}{f_0} \Big)^{(p)}(z) = g^{(p + 1)}(z) + (-1)^p p! \sum_n \frac{1}{(z - a_n)^{p + 1}} . $$ {#eq:ent-hadamard-product}

Bước 2. Cố định $R$ sao cho không có không điểm nào trên $|z| = R$, và cho $\beta_a(z) = \frac{R(z - a)}{R^2 - \bar a z}$ như trong @sec:ent-jensen. Như trong chứng minh của @thm:ent-jensen, $F = f_0 / \prod_{|a_n| < R} \beta_{a_n}$ không có không điểm trên một đĩa $D(0, R')$ với $R' > R$, và $|F| = |f_0|$ trên $|z| = R$. Viết $F = e^{H}$ ở đó. Công thức Schwarz (@prop:harm-schwarz-formula) cho $H(Rz)$ cho, với $|z| < R$,
$$ H(z) = \frac{1}{2\pi} \int_0^{2\pi} \frac{Re^{it} + z}{Re^{it} - z} \log |f_0(Re^{it})| \, dt + i \operatorname{Im} H(0) . $$
Ta lấy đạo hàm $p + 1$ lần dưới dấu tích phân (@prop:cif-integral-holomorphic). Mặt khác, $H' = F'/F$ bằng $f_0'/f_0$ trừ đi tổng của các $\beta_a'/\beta_a = \frac{1}{z - a} + \frac{\bar a}{R^2 - \bar a z}$ trên các $|a_n| < R$. Cùng với @eq:ent-hadamard-product điều này cho
$$ \begin{aligned} g^{(p + 1)}(z) = {} & - (-1)^p p! \sum_{|a_n| > R} \frac{1}{(z - a_n)^{p + 1}} + p! \sum_{|a_n| < R} \frac{\bar a_n^{\, p + 1}}{(R^2 - \bar a_n z)^{p + 1}} \\ & + \frac{(p + 1)!}{\pi} \int_0^{2\pi} \frac{Re^{it}}{(Re^{it} - z)^{p + 2}} \log |f_0(Re^{it})| \, dt . \end{aligned} $$

Bước 3. Cố định $z$, và cho $R \to \infty$ qua các giá trị sao cho không có không điểm nào trên $|z| = R$. Lấy $R \ge 2|z|$. Tổng thứ nhất là phần đuôi của một chuỗi hội tụ, vì $|z - a_n| \ge |a_n|/2$ với $|a_n| \ge 2|z|$. Trong tổng thứ hai, $|R^2 - \bar a_n z| \ge R^2/2$ và $|a_n| < R$, nên mỗi số hạng không vượt quá $(2/R)^{p+1}$. Có $n(R) \le R^{\lambda}$ số hạng, và tổng của chúng không vượt quá $2^{p+1} R^{\lambda - p - 1} \to 0$. Trong tích phân, phân thức không vượt quá $2^{p + 2} R^{-(p + 1)}$. Viết $u = \log |f_0(Re^{it})|$ và $u^+ = \max(u, 0)$. Khi đó $|u| = 2u^+ - u$, tích phân của $u^+$ không vượt quá $2\pi R^{\lambda}$, và $-\int u \, dt \le -2\pi \log |f_0(0)|$ theo @eq:ent-jensen. Vậy
$$ \int_0^{2\pi} |u| \, dt \le 4\pi R^{\lambda} - 2\pi \log |f_0(0)| , $$
và số hạng tích phân không vượt quá một hằng số nhân $R^{\lambda - p - 1} \to 0$. Do đó $g^{(p + 1)}(z) = 0$ với mọi $z$, và $g$ là một đa thức có bậc không vượt quá $p$.
:::

**Định lý phân tích Hadamard** biến các câu hỏi về $f$ thành các câu hỏi về các không điểm của nó và một đa thức. Số nguyên $p$ không vượt quá $\rho$, nên bậc của $g$ cũng không vượt quá $\rho$. @exr:ent-hadamard-borel cho một chứng minh thứ hai, với một bổ đề của Borel và Carathéodory thay cho công thức Schwarz.

## Hệ quả

Hàm sin là ví dụ đầu tiên. Hàm $\sin \pi z$ có cấp $1$ theo @prop:ent-order-examples, và có các không điểm đơn tại các số nguyên. Ở đây $p = 1$, nên
$$ \sin \pi z = z e^{az + b} \prod_{n \ne 0} \Big( 1 - \frac{z}{n} \Big) e^{z/n} = z e^{az + b} \prod_{n \ge 1} \Big( 1 - \frac{z^2}{n^2} \Big) . $$
Hàm sin và $z \prod (1 - z^2/n^2)$ là hàm lẻ, nên $e^{az + b}$ là hàm chẵn, và $a = 0$. Khi $z \to 0$, thương chia cho $z$ dần tới $\pi$ ở vế trái và tới $e^{b}$ ở vế phải. Đây là một chứng minh thứ hai của @thm:ent-sine-product.

Với $\cos \sqrt{z}$ cấp là $\frac{1}{2}$ và $p = 0$. Các không điểm là $a_k = ((k - \frac{1}{2})\pi)^2$ với $k \ge 1$, và giá trị tại $0$ bằng $1$, nên
$$ \cos \sqrt{z} = \prod_{k = 1}^{\infty} \Big( 1 - \frac{4z}{(2k - 1)^2 \pi^2} \Big) . $$
@fig:ent-hadamard cho thấy hàm này và các không điểm của nó trên nửa trục dương. Trên nửa trục âm, $\cos \sqrt{z} = \cosh \sqrt{|z|}$ không có không điểm.

::: figure fig:ent-hadamard {fig=n5-ent-hadamard width=0.56}
Hàm $\cos \sqrt{x}$ với $-3 \le x \le 130$, một hàm có cấp $\frac{1}{2}$. Các không điểm của nó trên nửa trục dương là $((k - \frac{1}{2})\pi)^2$: $2.47$, $22.2$, $61.7$ và $120.9$ trong khoảng này. Chúng tăng như $k^2$, nên $n(r)$ gần bằng $\sqrt{r}/\pi$, và $\sum_k a_k^{-s} < \infty$ đúng khi $s > \frac{1}{2}$.
:::

Một đa thức $g$ bậc $d$ cho $e^{g}$ có cấp $d$, một số nguyên. Vậy một hàm có cấp hữu hạn với hữu hạn không điểm có cấp là số nguyên. Điều này cho hệ quả sau.

::: corollary cor:ent-noninteger-order (Hàm có cấp không nguyên) {lean="none: rests on thm:ent-hadamard"}
Một hàm nguyên có cấp hữu hạn $\rho$ không phải là số nguyên có vô hạn không điểm. Nó nhận mọi giá trị $w \in \mathbb{C}$ vô hạn lần.
:::

Chứng minh là @exr:ent-noninteger-proof. Hàm $\cos \sqrt{z}$ là một ví dụ. Với cấp nguyên hệ quả không còn đúng: $e^{z}$ có cấp $1$ và bỏ qua giá trị $0$.

Một hàm có cấp hữu hạn không có không điểm có dạng $e^{g}$ với $g$ là đa thức, theo @eq:ent-hadamard khi không có tích. Điều này cho định lý Picard nhỏ cho các hàm có cấp hữu hạn: một hàm nguyên khác hằng có cấp hữu hạn bỏ qua nhiều nhất một giá trị. @exr:laur-little-picard của Chương 5 thực hiện chứng minh này.

::: check chk:ent-hadamard
1. Viết $\cos \pi z$ dưới dạng @eq:ent-hadamard. $m$, $p$ và $g$ bằng bao nhiêu?
2. Một hàm nguyên có cấp $\frac{3}{2}$ không có không điểm. Tại sao điều này không thể xảy ra?
3. Cho $f$ là hàm nguyên có cấp $1$, với $f(0) = 1$ và không có không điểm. $f$ có thể là gì?
:::
