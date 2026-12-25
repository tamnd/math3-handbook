---
title: "Lời giải"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/solutions.md
source_hash: "32f01920"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dlwt-opening
1. Tích $\prod(x - \zeta y)$ trên các căn bậc ba của đơn vị là $x^3 - y^3$. Với $x = 1$ và $y = e$, ta được $1 - e^3$.
2. Không. Vì $\sqrt8 = 2\sqrt2$, các số mũ phụ thuộc tuyến tính trên $\mathbb{Q}$, và $e^{\sqrt8} = (e^{\sqrt2})^2$.
3. Không gian sinh có cơ sở $\gamma_1 = 1$, và các tọa độ là $\frac12$ và $-\frac13$. Với $d = 6$, ta được $\delta_1 = \frac16$, $k_{11} = 3$ và $k_{21} = -2$. Số $M$ nhỏ nhất là $2$.
:::

::: answer chk:dlwt-ring
1. Các số hạng hỗn hợp triệt tiêu, và tích là $[2\sqrt2] - [0]$. Các giá trị là $(e^{\sqrt2} - 1)(e^{\sqrt2} + 1)$ và $e^{2\sqrt2} - 1$. Chúng bằng nhau.
2. Thứ tự là $1 - 5i \prec 1 + 5i \prec 2 - i \prec 2$. Các số $1 \pm 5i$ có phần thực nhỏ hơn.
3. Gọi $\lambda, \lambda'$ là các số mũ lớn nhất và $\mu, \mu'$ là các số mũ nhỏ nhất của $A$ và $A'$. Chứng minh của @lem:dlwt-no-zero-divisors cũng dùng được cho các số mũ nhỏ nhất. Vậy $\lambda + \lambda'$ và $\mu + \mu'$ là số mũ của $[0]$, và cả hai đều bằng $0$. Vì $\mu \preceq \lambda$ và $\mu' \preceq \lambda'$, @lem:dlwt-order cho $\mu = \lambda$. Vậy $A$ có một số hạng.
:::

::: answer chk:dlwt-reduction
1. Các hệ số là số nguyên, nên $B = A$. Khi đó $C = (2 - [\sqrt5])(2 - [-\sqrt5]) = 5 - 2[\sqrt5] - 2[-\sqrt5]$. Vậy $n = 3$, với các hệ số $5$, $-2$, $-2$.
2. Tổng thứ nhất là đầy đủ: $\frac12$ là liên hợp của chính nó, và $i$, $-i$ có cùng hệ số. Tổng thứ hai thiếu hai liên hợp kia của $\sqrt[3]{2}$. Tổng thứ ba có một hệ số không phải là số nguyên.
3. Tính chất này được dùng ở chỗ giá trị của một tích bằng không vì một thừa số có giá trị bằng không.
:::

::: answer chk:dlwt-integrals
1. Bậc là $np - 1 = 14$. Không điểm tại $\alpha_i$ có cấp $4$, và hai không điểm kia có cấp $5$.
2. Nó làm cho mọi hệ số của khai triển tại $\alpha_k$ là số nguyên đại số. Có $np - 1$ thừa số bậc nhất, và mỗi thừa số nhận một $l$.
3. Ta có $J_1 = 4(e^{\sqrt2} + e^{-\sqrt2}) - (20 + 4\sqrt2) = 17.4254\ldots - 25.6568\ldots = -8.2313\ldots$. Số này không phải là $-25.6568\ldots$, vì giá trị của $C$ khác không.
:::

::: answer chk:dlwt-proof
1. Với $\alpha_1 = 0$, $\alpha_2 = 2$ và $l = 1$, ta có $D_1 = -2$, $D_2 = 2$, $D = -4$ và $b = -2$. Chứng minh chỉ tránh số nguyên tố $2$.
2. Số mũ $\alpha_1 = 0$ được cả hai tự đẳng cấu của $\mathbb{Q}(\sqrt2)$ cố định, nên $J_1$ cũng vậy. Tự đẳng cấu khác phần tử đơn vị biến $\alpha_2$ thành $\alpha_3$ và $J_2$ thành $J_3 \neq J_2$.
3. Ở @eq:dlwt-permutation. Ở đó, $\beta_k$ được thay bằng $\beta_{\tau(k)}$, nhờ vậy tổng của $J_i$ trở thành tổng của $J_{\tau(i)}$.
:::

::: answer chk:dlwt-consequences
1. Số thứ nhất và số cuối cùng. Tổng hình thức của số cuối cùng là $\frac{1}{4i}([2i] - [-2i])$. Số thứ hai là $1$ và số thứ ba là $3$.
2. Không. Số $\pi^2$ siêu việt, nên các số mũ $\pm i\pi^2$ không phải là số đại số.
3. Dây cung $1 = 2\sin\frac s2$ cho $s = \frac\pi3$ hoặc $s = \frac{5\pi}{3}$. Bán kính và dây cung là số đại số, nên $s$ siêu việt theo @prop:dlwt-arcs. Đây lại là định lý Lindemann.
:::

::: answer chk:dlwt-e-functions
1. Ở đây $a_{2k} = (-1)^k$ và $a_{2k+1} = 0$. Mọi $a_n$ là số nguyên có giá trị tuyệt đối không quá $1$, và $\cos'' + \cos = 0$.
2. Với $k = 2$, ta được $a_4 = \frac{1}{16}\binom42 = \frac38$. Kiểm tra lại: $\frac38 \cdot \frac{1}{4!} = \frac{1}{64} = \frac{1}{(2!)^2 2^4}$.
3. Giá trị của mỗi $f_i$ tại $0$ là số đại số $a_0$. Vậy các giá trị tại $0$ không bao giờ độc lập đại số.
:::

::: answer chk:dlwt-schanuel
1. Hai trong các số $1$, $\sqrt2$, $e$, $e^{\sqrt2}$ độc lập đại số. Hai số đầu là số đại số, nên hai số đó là $e$ và $e^{\sqrt2}$. Điều này đã được biết, theo @thm:dlwt-independence.
2. Các số $i\pi$, $2i\pi$, $-1$, $1$ đều đại số trên $\mathbb{Q}(\pi)$. Vậy không có hai số nào trong chúng độc lập đại số, và giả thuyết khi thiếu điều kiện này là sai.
3. Số $\log\pi$ là số thực và khác $0$, nên $i\pi$ và $\log\pi$ độc lập tuyến tính. Hai trong các số $i\pi$, $\log\pi$, $-1$, $\pi$ độc lập đại số. Vậy $\pi$ và $\log\pi$ cũng vậy, và nói riêng, $\log\pi$ siêu việt.
:::

## Bài tập

::: solution exr:dlwt-cube-root
Các liên hợp là các nghiệm của $x^3 - 2$. Từ $\prod(x - \gamma) = x^3 - 2$, ta được $\prod(1 + \gamma e) = 1 + e\sum\gamma + e^2(\gamma_1\gamma_2 + \gamma_1\gamma_3 + \gamma_2\gamma_3) + e^3\gamma_1\gamma_2\gamma_3$, trong đó $\gamma_1, \gamma_2, \gamma_3$ là ba nghiệm. Tổng các nghiệm và tổng các tích của hai nghiệm bằng $0$, và tích của cả ba bằng $2$. Vậy kết quả là $1 + 2e^3$.
:::

::: solution exr:dlwt-log-two
Đặt $w = \log2$, nên $w \neq 0$ và $e^w - 2e^0 = 0$. Nếu $w$ là số đại số, thì các số mũ $w$ và $0$ là các số đại số phân biệt, và các hệ số $1$ và $-2$ khác không. Điều này mâu thuẫn với @thm:dlwt-linear.
:::

::: solution exr:dlwt-arctan
Đặt $\alpha = \arctan2$. Khi đó $\alpha \neq 0$ và $\tan\alpha = 2$. Nếu $\alpha$ là số đại số, thì $\tan\alpha$ siêu việt theo @cor:dlwt-functions, nhưng $2$ thì không.
:::

::: solution exr:dlwt-formal-product
Sáu số hạng là $[0] - [1] + [2]$ và $[1] - [2] + [3]$. Các số hạng có số mũ $1$ và $2$ triệt tiêu, và tích là $[0] + [3]$. Đây là hằng đẳng thức $(1 + y)(1 - y + y^2) = 1 + y^3$ với $y = [1]$.
:::

::: solution exr:dlwt-pi-twice
Nếu $\pi$ là số đại số, thì $i\pi$ và $-i\pi$ cũng vậy. Thứ nhất, $e^{i\pi} + e^0 = 0$ là một hệ thức với các số mũ phân biệt $i\pi$ và $0$. Thứ hai, $\sin\pi = 0$ cho $e^{i\pi} - e^{-i\pi} = 0$, một hệ thức với các số mũ phân biệt $i\pi$ và $-i\pi$. Mỗi hệ thức đều mâu thuẫn với định lý.
:::

::: solution exr:dlwt-pairs
Nếu $a + b\sqrt2 = 0$ với $a$, $b$ hữu tỉ, thì $a = b = 0$, vì $\sqrt2$ là số vô tỉ. Vậy $1$ và $\sqrt2$ độc lập tuyến tính trên $\mathbb{Q}$, và ta áp dụng được @thm:dlwt-independence. Ba số thì không độc lập đại số. Bình phương của số cuối cùng là $e \cdot e^{\sqrt2}$, nên chúng thỏa mãn $x_3^2 - x_1x_2 = 0$.
:::

::: solution exr:dlwt-arc-end
Đầu mút kia là $(\cos s, \sin s)$, hoặc $(\cos s, -\sin s)$ nếu cung đi theo chiều âm. Vì $s \neq 0$ là số đại số, $\cos s$ và $\sin s$ siêu việt theo @cor:dlwt-functions. Ở đây, một cung với $s > 2\pi$ cũng được phép, vì lập luận không dùng cận trên nào của $s$.
:::

::: solution exr:dlwt-hyperbolic
Các số $\sinh\alpha$ và $\cosh\alpha$ là các giá trị của $\frac12([\alpha] - [-\alpha])$ và $\frac12([\alpha] + [-\alpha])$. Vì $\alpha \neq -\alpha$, các tổng hình thức này có các số mũ khác không, và các giá trị siêu việt theo @prop:dlwt-decide. Nói riêng, $\cosh\alpha \neq 0$, nên $\tanh\alpha$ xác định. Nếu $\beta = \tanh\alpha$ là số đại số, thì $(1 - \beta)e^\alpha - (1 + \beta)e^{-\alpha} = 0$. Hiệu của các hệ số là $(1 - \beta) - (-(1 + \beta)) = 2$, nên chúng không cùng bằng không. Điều này mâu thuẫn với @thm:dlwt-linear.
:::

::: solution exr:dlwt-tan-fixed
Cho $x \neq 0$ là một nghiệm. Nếu $x$ là số đại số, thì $\tan x$ siêu việt theo @cor:dlwt-functions. Nhưng $\tan x = x$ là số đại số, và ta có mâu thuẫn.
:::

::: solution exr:dlwt-order-products
Với số thực $r > 0$, các số $\operatorname{Re}(rz) = r\operatorname{Re}z$ và $\operatorname{Im}(rz) = r\operatorname{Im}z$ bảo toàn mọi phép so sánh. Với khẳng định thứ hai, cộng $-z - w$ vào hai vế của $z \prec w$ và dùng phần 2 của @lem:dlwt-order.

Số $u$ có tính chất này khi và chỉ khi $u$ là số thực và $u > 0$. Giả sử $u$ có tính chất này. Từ $0 \prec i$, ta được $0 \prec ui$, và từ $-ni \prec 1$ với mọi số nguyên $n$, ta được $-nui \prec u$. Viết $u = a + bi$. Khi đó $ui = -b + ai$. Điều kiện thứ nhất nói rằng $b < 0$, hoặc $b = 0$ và $a > 0$. Điều kiện thứ hai nói rằng $nb \leq a$ với mọi số nguyên $n$, nên $b = 0$. Do đó $u = a > 0$.
:::

::: solution exr:dlwt-pair-three
Ở đây $f_1(x) = (x - \sqrt2)^2(x + \sqrt2)^3$. Với $a = 2\sqrt2$, ta có
$$ f_1(\sqrt2 + y) = y^2(a + y)^3 = a^3y^2 + 3a^2y^3 + 3ay^4 + y^5, \qquad f_1(-\sqrt2 + y) = y^3(y - a)^2 = a^2y^3 - 2ay^4 + y^5 . $$
Vì $a^2 = 8$ và $a^3 = 16\sqrt2$, điều này cho
$$ F_1(\sqrt2) = 2 \cdot 16\sqrt2 + 6 \cdot 24 + 24 \cdot 6\sqrt2 + 120 = 264 + 176\sqrt2, \qquad F_1(-\sqrt2) = 48 - 96\sqrt2 + 120 = 168 - 96\sqrt2 . $$
Vậy $J_1 = -(432 + 80\sqrt2)$ và $J_2 = -(432 - 80\sqrt2)$. Tích là $N = 432^2 - 2 \cdot 80^2 = 173824$, và $N/(2!)^2 = 43456 = 3 \cdot 14485 + 1$. Mặt khác, $D_1 = 2\sqrt2$ và $D_2 = -2\sqrt2$, nên $D = -8$, $b = 1$, và $(-1)^2 \cdot (-8)^3 = -512 = 3 \cdot (-171) + 1$. Cả hai đều đồng dư với $1$ theo môđun $3$.
:::

::: solution exr:dlwt-omega
Với $x \leq 0$, vế trái không quá $0$. Trên $x > 0$, hàm $xe^x$ tăng, với giới hạn $0$ tại $0$ và giá trị $e > 1$ tại $1$. Vậy có đúng một nghiệm, $x = 0.5671\ldots$. Nếu nó là số đại số, thì $xe^x - e^0 = 0$ là một hệ thức với các số mũ phân biệt $x$ và $0$ và với các hệ số đại số khác không. Điều này mâu thuẫn với @thm:dlwt-linear.
:::

::: solution exr:dlwt-e-coefficients
Với $\sin\beta z$, ta có $a_{2k+1} = (-1)^k\beta^{2k+1}$ và $a_{2k} = 0$. Nếu $l\beta$ là số nguyên đại số và $h \geq 1$ lớn hơn hoặc bằng $\operatorname{house}(\beta)$, thì nhà của các hệ số không quá $h^n$, và $l^n$ là một mẫu số chung cho đến chỉ số $n$. Cả hai điều kiện đều đúng.

Với $\sum z^n$, ta có $a_n = n!$. Vì $n! \geq (n/e)^n$, số này lớn hơn $n^{n/2}$ với $n$ đủ lớn, và điều kiện 2 không đúng.

Với $\sum z^n/(n!)^2$, ta có $a_n = 1/n!$. Điều kiện 2 đúng. Nhưng nếu $da_n = d/n!$ là một số nguyên, thì $d \geq n!$, và số này lớn hơn $n^{n/2}$ với $n$ đủ lớn. Vậy điều kiện 3 không đúng.
:::

::: solution exr:dlwt-log-independent
Nếu $a\log2 + b\log3 = 0$ với $a$, $b$ hữu tỉ, ta nhân với một mẫu số chung. Khi đó $2^a3^b = 1$ với các số nguyên, nên $a = b = 0$ theo sự phân tích duy nhất ra thừa số nguyên tố. Vậy $z_1 = \log2$ và $z_2 = \log3$ độc lập tuyến tính trên $\mathbb{Q}$. Theo giả thuyết, hai trong các số $\log2$, $\log3$, $2$, $3$ độc lập đại số, và chúng phải là $\log2$ và $\log3$.
:::

::: solution exr:dlwt-polynomial-value
Viết $P(\alpha, y) = \sum_jp_jy^j$ với các $p_j$ đại số, không cùng bằng không. Khi đó $P(\alpha, e^\alpha)$ là giá trị của tổng hình thức $A = \sum_jp_j[j\alpha]$. Các số mũ $j\alpha$ phân biệt, vì $\alpha \neq 0$. Vậy $A \neq 0$, và giá trị khác không theo @thm:dlwt-linear.

Theo @prop:dlwt-decide, giá trị là số đại số khi và chỉ khi chỉ có số mũ $0$ xuất hiện, tức là $p_j = 0$ với mọi $j \geq 1$. Vậy nó là số đại số khi và chỉ khi đa thức $P(\alpha, y)$ là hằng.
:::

::: solution exr:dlwt-tower
Lấy $z_1 = 1$ và $z_2 = e$. Chúng độc lập tuyến tính trên $\mathbb{Q}$, vì $e$ là số vô tỉ. Hai trong các số $1$, $e$, $e$, $e^e$ độc lập đại số, và tất cả đều nằm trong $\mathbb{Q}(e, e^e)$. Vậy $e$ và $e^e$ độc lập đại số.

Bây giờ lấy $z_1 = 1$, $z_2 = e$, $z_3 = e^e$. Một hệ thức tuyến tính giữa chúng với hệ số hữu tỉ là một hệ thức đa thức giữa $e$ và $e^e$. Theo phần thứ nhất, mọi hệ số của nó bằng không, nên ba số này độc lập tuyến tính. Ba trong các số $1$, $e$, $e^e$, $e$, $e^e$, $e^{e^e}$ độc lập đại số, và tất cả đều nằm trong trường sinh bởi $e$, $e^e$ và $e^{e^e}$. Vậy ba số này độc lập đại số.
:::

::: solution exr:dlwt-linear-form
Đặt $\eta = a_0 + a_1e + a_2e^2$. Ta có thể giả sử $a_0 \neq 0$. Nếu $a_0 = 0$, thì $\lvert\eta\rvert \geq \lvert\eta\rvert/e = \lvert a_1 + a_2e\rvert$, và nếu thêm $a_1 = 0$, thì $\lvert\eta\rvert \geq e^2$. Vậy một cận cho các dạng có hệ số đầu tiên khác $0$ cho ta một cận cho mọi dạng.

*Các phân số.* Cho $p > 2$ là một số nguyên tố với $p \nmid a_0$, và gọi $Q$, $P_1$, $P_2$ là các số nguyên của @prop:dliu-hermite-fractions với $m = 2$ và $s = p$. Khi đó
$$ Q\eta = (a_0Q + a_1P_1 + a_2P_2) + a_1(Qe - P_1) + a_2(Qe^2 - P_2) . $$
Số trong ngoặc thứ nhất là một số nguyên. Theo môđun $p$, nó là $a_0Q \equiv a_02^p \not\equiv 0$. Vậy giá trị tuyệt đối của nó ít nhất là $1$. Theo phần 3 của mệnh đề, phần còn lại không quá
$$ H(e + 2e^2)\frac{2^{3p-1}}{(p-1)!} \leq \frac{9H \cdot 8^p}{(p-1)!} , $$
vì $e + 2e^2 < 18$. Giả sử $18H \cdot 8^p \leq (p-1)!$. Khi đó phần còn lại không quá $\frac12$, và $\lvert\eta\rvert \geq 1/(2\lvert Q\rvert)$.

*Độ lớn của $Q$.* Đa thức $x^{p-1}(x-1)^p(x-2)^p$ có bậc $3p - 1$, và tổng các giá trị tuyệt đối của các hệ số của nó không quá $2^p3^p$. Vậy $\lvert Q\rvert \leq \lvert F(0)\rvert \leq (3p)!\,6^p \leq (3p)^{3p}6^p$.

*Cách chọn $p$.* Đặt $X = \max(\log H, 200)$. Từ $(p-1)! \geq \frac1p(p/e)^p$, ta thấy rằng $18H \cdot 8^p \leq (p-1)!$ suy ra từ
$$ p(\log p - 1 - \log8) \geq \log H + \log(18p) . $$
Với $p \geq X$, ta có $\log p > 5.29$ và $1 + \log8 < 3.08$. Vậy vế trái ít nhất là $2.2p$. Ngoài ra, $\log(18p) \leq p$ và $\log H \leq p$, nên bất đẳng thức đúng. Ta cần một số nguyên tố $p > X$ không là ước của $a_0$. Tích của các số nguyên tố khác nhau là ước của $a_0$ không quá $H$, nên tổng các lôgarit của chúng không quá $\log H \leq X$. Theo @thm:cheb-bounds, có ít nhất $c_1n/\log n$ số nguyên tố không vượt quá $n$, với $c_1 > 0$. Ít nhất một nửa trong số đó lớn hơn $\sqrt n$ nếu $n$ đủ lớn, và khi đó tổng các lôgarit của chúng ít nhất là $\frac14c_1n$. Theo @prop:cheb-primorial, tổng các lôgarit của các số nguyên tố không vượt quá $X$ không quá $X\log4$. Vậy tồn tại một hằng số tuyệt đối $c_2$ sao cho tổng các lôgarit của các số nguyên tố trong $(X, c_2X]$ lớn hơn $X$. Không phải tất cả chúng đều là ước của $a_0$. Lấy một số nguyên tố $p$ như vậy.

*Cận.* Ta có $p \leq c_2X$, nên $\log(2\lvert Q\rvert) \leq 3p\log(3p) + p\log6 + \log2 \leq c_3X\log X$. Thương của $X\log X$ và $\log H \cdot \log\log H$ bị chặn với $H \geq 3$, vì $\log\log 3 > 0$. Vậy
$$ \lvert\eta\rvert \geq \frac{1}{2\lvert Q\rvert} \geq e^{-c\log H\log\log H} = H^{-c\log\log H} . $$
Mọi hằng số đều có thể tính được. Popken chứng minh một cận tốt hơn, trong đó số mũ vẫn bị chặn khi $H \to \infty$ [@popken1929].
:::

::: solution exr:dlwt-lean
Khẳng định thứ nhất là một bổ đề về tích của các đơn thức. Khẳng định thứ hai cần một instance: Mathlib biết rằng một không gian vectơ trên $\mathbb{Q}$ có tính chất “có một tổng của hai số mũ chỉ được đạt tới một lần”. Đây là điều mà @lem:dlwt-no-zero-divisors chứng minh bằng thứ tự.

```lean
import Mathlib.Algebra.Group.UniqueProds.VectorSpace
import Mathlib.Algebra.MonoidAlgebra.NoZeroDivisors
import Mathlib.Analysis.Complex.Basic

open AddMonoidAlgebra in
example (z w : ℂ) :
    (single z 1 * single w 1 : AddMonoidAlgebra ℂ ℂ) = single (z + w) 1 := by
  rw [single_mul_single, one_mul]

example (a b : AddMonoidAlgebra ℂ ℂ) (ha : a ≠ 0) (hb : b ≠ 0) :
    a * b ≠ 0 :=
  mul_ne_zero ha hb
```
:::
