---
title: "Lời giải"
source: content/T4-elliptic-curves/10-complex-multiplication/solutions.md
source_hash: "f111743a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cmul-examples
1. Vì $(-x)^3 - (-x) = -(x^3 - x) = -y^2 = (-iy)^2$, ánh xạ gửi $E$ vào chính nó, với $O \mapsto O$, và nó là ánh xạ hữu tỉ. Nó là $[i]^3 = [-1][i] = [-i]$. 2. $\alpha = 2i$, vì $2i \cdot 1 = 2i$ và $2i \cdot 2i = -4$ nằm trong $\Lambda_{2i}$. 3. Có. Tự đồng cấu $[\omega]$ xác định trên $\mathbb{C}$ và không nằm trong $\mathbb{Z}$. Dàn của nó vị tự với $\Lambda_\omega$, nên $\tau = \omega$ (@exr:cmul-lattice-x3-plus-1).
:::

::: answer chk:cmul-orders
1. $\beta = 3i$ cho $\operatorname{disc} = (6i)^2 = -36 = 3^2 \cdot (-4)$, nên chuẩn dẫn là 3. 2. Không. Chuẩn của nó là $(1 + 5)/4 = 3/2$, nhưng mọi phần tử của một vành bậc hai ảo đều có chuẩn nguyên theo @lem:cmul-integral. 3. Theo @eq:cmul-end-lattice, $\operatorname{End}(E) \cong R(\Lambda)$ với $\Lambda = \varpi\mathbb{Z}[i]$. Vành này chứa $\mathbb{Z}[i]$, chính là $\mathcal{O}_K$ với $K = \mathbb{Q}(i)$. Theo phần 2 của @thm:cmul-orders, mọi vành bậc hai ảo của $K$ đều nằm trong $\mathcal{O}_K$, nên $R(\Lambda) = \mathbb{Z}[i]$.
:::

::: answer chk:cmul-forms
1. $x \mapsto x - y$ cho $[5, -2, 1]$, phép hoán đổi cho $[1, 2, 5]$, và $x \mapsto x - y$ cho $[1, 0, 4]$. 2. Không: $|b| = a$ nhưng $b < 0$. Bước biến đổi $x \mapsto x + y$ cho $[2, 2, 3]$, là một dạng rút gọn. 3. Ở đây $a \le \sqrt{8/3}$, nên $a = 1$, $b = 0$ và $c = 2$. Vậy $h(-8) = 1$, với dạng $[1, 0, 2]$.
:::

::: answer chk:cmul-j-values
1. $\mathbb{Z}[\sqrt{-3}] = \mathcal{O}_{-12}$, nên dạng là $[1, 0, 3]$ với $\tau_f = \sqrt{-3}$, và $j = 54000 = 2 \cdot 30^3$. 2. Khi đó $\operatorname{Re}\tau_f = -b/(2a)$ bằng $0$ hoặc $-1/2$, nên $q = e^{2\pi i\tau_f}$ là số thực. Các hệ số của @eq:cmul-q-expansion là số nguyên, nên $j(\tau_f)$ là số thực. 3. Hai, vì $\mathbb{Z}[\sqrt{-5}] = \mathcal{O}_{-20}$, $h(-20) = 2$ và @prop:cmul-forms-curves áp dụng được.
:::

::: answer chk:cmul-integrality
1. Dạng rút gọn nguyên thủy duy nhất có biệt thức $-16$ là $[1, 0, 4]$, vì $[2, 0, 2]$ không nguyên thủy. Vậy $H_{-16}(x) = x - j(2i) = x - 287496$. 2. Theo @eq:cmul-h-20, các nghiệm là $632000 \pm \sqrt{632000^2 + 681472000} = 632000 \pm 282880\sqrt5$, và $\sqrt5$ là số vô tỉ. 3. $j$ của nó là số hữu tỉ và có bậc $h(D)$ trên $\mathbb{Q}$ theo @thm:cmul-integrality, nên $h(D) = 1$.
:::

::: answer chk:cmul-counting
1. $A + B = 9 \equiv 1 \pmod 4$, nên $A = 7$ và $a_{53} = 14$. 2. 8 điểm của chứng minh nằm trong $E(\mathbb{F}_p)$. 3. $19 = 5^2 - 5 \cdot 2 + 2^2$ với $5$ lẻ, $2$ chẵn và $5 + 2 \equiv 1 \pmod 3$. Vậy $a_{19} = 8$ và $\#E(\mathbb{F}_{19}) = 16 - 8 + 4 = 12$.
:::

## Bài tập

::: solution exr:cmul-forms-twenty
Ở đây $3a^2 \le 20$, nên $a \in \{1, 2\}$, và $b$ chẵn vì $b^2 \equiv -20 \pmod 4$. Với $a = 1$, $b = 0$ và $c = 20/4 = 5$. Với $a = 2$, $b \in \{0, 2\}$. Khi đó $b = 0$ cho $c = 20/8$, không phải số nguyên, và $b = 2$ cho $c = 24/8 = 3$. Các dạng rút gọn là $[1, 0, 5]$ và $[2, 2, 3]$, nên $h(-20) = 2$. Nghiệm của chúng là $\sqrt{-5} \approx 2.236i$ trên trục ảo và $(-1 + \sqrt{-5})/2 \approx -0.5 + 1.118i$ trên cạnh trái.
:::

::: solution exr:cmul-sqrt-minus-three
(a) Với $\beta = \sqrt{-3}$, @eq:cmul-disc cho $(2\sqrt{-3})^2 = -12 = 2^2 \cdot (-3)$, nên chuẩn dẫn là 2. Thật vậy, $\mathbb{Z} + 2\mathbb{Z}[\omega] = \mathbb{Z} + \mathbb{Z}(-1 + \sqrt{-3}) = \mathbb{Z}[\sqrt{-3}]$. (b) Một phần tử khả nghịch có chuẩn $x^2 + 3y^2 = 1$, nên $y = 0$ và $x = \pm1$. Trong sáu phần tử khả nghịch của $\mathbb{Z}[\omega]$, chỉ có $\pm1$ nằm trong $\mathcal{O}$, vì $\omega \notin \mathbb{Z}[\sqrt{-3}]$. (c) $[1, 0, 3]$ có $\tau_f = \sqrt{-12}/2 = \sqrt{-3}$. Với $D = -12$, $a \le 2$ và $b$ chẵn. Với $a = 1$ ta được $[1, 0, 3]$. Với $a = 2$, $b = 0$ cho $c = 12/8$, và $b = 2$ cho $[2, 2, 2]$, không nguyên thủy. Vậy $h(-12) = 1$.
:::

::: solution exr:cmul-j-i
Các số hạng là $1/q \approx 535.4917$, $744$, $c_1q \approx 367.6696$, $c_2q^2 \approx 74.9561$, $c_3q^3 \approx 5.6287$, $c_4q^4 \approx 0.2462$ và $c_5q^5 \approx 0.0076$. Các tổng riêng là $535.492$, $1279.492$, $1647.161$, $1722.117$, $1727.746$, $1727.992$ và $1728.000$. Từ $c_1q$ trở đi, mỗi số hạng nhỏ hơn một phần tư số hạng trước nó, nên tổng ổn định nhanh.
:::

::: solution exr:cmul-primary
Với $p = 5 = 1^2 + 2^2$, các cặp là $(\pm1, \pm2)$ và $(\pm2, \pm1)$. Với $B$ chẵn, ta giữ $(\pm1, \pm2)$. Khi đó $A + B$ bằng $3$ hoặc $-1$ khi $A = 1$, và bằng $1$ hoặc $-3$ khi $A = -1$. Vậy $A = -1$ và $a_5 = -2$. Các giá trị của $x^3 - x$ tại $x = 0, \dots, 4$ là $0, 0, 1, 4, 0$, nên có $3 + 2 + 2 = 7$ điểm afin và $\#E(\mathbb{F}_5) = 8 = 5 + 1 + 2$.

Với $p = 17 = 1^2 + 4^2$, ta giữ $(\pm1, \pm4)$. Khi đó $A + B$ bằng $5$ hoặc $-3$ khi $A = 1$, cả hai đều $\equiv 1 \pmod 4$, và bằng $3$ hoặc $-5$ khi $A = -1$. Vậy $A = 1$ và $a_{17} = 2$. Giá trị $x^3 - x$ bằng 0 tại $x = 0, 1, 16$. Nó là một bình phương khác không tại $x = 4, 5, 7, 10, 12, 13$, với các giá trị $9, 1, 13, 4, 16, 8$, và không phải bình phương tại tám giá trị $x$ còn lại. Vậy $\#E(\mathbb{F}_{17}) = 1 + 3 + 12 = 16 = 17 + 1 - 2$.
:::

::: solution exr:cmul-lean-i-four
Vì $i^2 = -1$, nên $i^4 = (i^2)^2 = 1$, và $i^2 = -1 \neq 1$. Đẳng cấu @eq:cmul-end-lattice là một đẳng cấu vành gửi $[i]$ tới $i$. Vậy $[i]^4 = 1$ và $[i]^2 = [-1] \neq 1$, và $[i]$ có cấp 4.

```lean
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.NormNum.Eq

example : Complex.I ^ 4 = 1 ∧ Complex.I ^ 2 ≠ 1 := by
  refine ⟨?_, ?_⟩
  · rw [show (4 : ℕ) = 2 * 2 by norm_num, pow_mul, Complex.I_sq]
    norm_num
  · rw [Complex.I_sq]
    norm_num
```
:::

::: solution exr:cmul-h-twenty-three
(a) Ở đây $3a^2 \le 23$, nên $a \le 2$, và $b$ lẻ. Với $a = 1$, $b = 1$ và $c = 24/4 = 6$. Với $a = 2$, $b = \pm1$ và $c = 24/8 = 3$. Cả hai dấu đều được phép, vì $|b| < a < c$. Vậy $h(-23) = 3$. (b) Các nghiệm là $\tau = (-1 + \sqrt{-23})/4$ với $[2, 1, 3]$ và $(1 + \sqrt{-23})/4 = -\bar\tau$ với $[2, -1, 3]$. Khi đó $e^{2\pi i(-\bar\tau)}$ là liên hợp của $q = e^{2\pi i\tau}$, và các $c_n$ là số thực, nên hai giá trị của $j$ liên hợp với nhau. Với $[1, 1, 6]$, $b = a$ và $q$ là số thực. (c) Tổng là $-3493225.69997 + 2 \cdot 737.84998 = -3491750.00001$, khớp với $-3491750$ tới các chữ số được hiển thị.
:::

::: solution exr:cmul-omega
(a) $[\omega]^2[\omega] = [\omega]^3 = 1 = [\deg[\omega]]$, nên $[\omega]^2$ là đẳng giống đối ngẫu theo phần 1 của @thm:isog-dual. Theo @eq:cmul-omega-relation, nó bằng $-1 - [\omega]$. (b) Theo các phần 1, 4 và 5 của @thm:isog-dual, $\deg(a + b[\omega])$ bằng $(a + b[\omega])(a + b[\omega]^2) = a^2 + ab([\omega] + [\omega]^2) + b^2[\omega]^3 = a^2 - ab + b^2$. (c) Các nghiệm của $a^2 - ab + b^2 = 3$ là $\pm(1, -1)$, $\pm(2, 1)$ và $\pm(1, 2)$. Chúng cho $\pm(1 - [\omega])$, $\pm(2 + [\omega])$ và $\pm(1 + 2[\omega])$. Ở đây $[\omega](1 - [\omega]) = 1 + 2[\omega]$ và $[\omega]^2(1 - [\omega]) = -2 - [\omega]$, nên mỗi tự đồng cấu đó là $u(1 - [\omega])$ với một trong sáu phần tử khả nghịch $u$. Một phần tử khả nghịch là một tự đẳng cấu, nên $\ker u(1 - [\omega]) = \ker(1 - [\omega]) = \{O, (0, \pm1)\}$ theo Mục 10.1.
:::

::: solution exr:cmul-a-thirteen
Như trong Mục 10.6, $A = 3$, $a_{13} = 6$ và $\#E(\mathbb{F}_{13}) = 8$. Giá trị $x^3 - x$ bằng 0 tại $x = 0, 1, 12$. Nó bằng 3 tại $x = 5$ và bằng 10 tại $x = 8$, cả hai đều là bình phương, vì $4^2 = 16 \equiv 3$ và $6^2 = 36 \equiv 10$. Tại tám giá trị $x$ còn lại, nó không phải bình phương. Vậy $E(\mathbb{F}_{13})$ gồm $O$, $(0, 0)$, $(1, 0)$, $(12, 0)$, $(5, \pm4)$ và $(8, \pm6)$, tám điểm. Ở đây $i = 5$, vì $5^2 = 25 \equiv -1$. Vậy $(5, \pm4)$ là $(i, \pm(1 - i))$ và $(8, \pm6)$ là $(-i, \pm(1 + i))$. Bốn điểm này có $2P = (0, 0)$ theo chứng minh, và các điểm còn lại nằm trong $E[2]$.
:::

::: solution exr:cmul-lattice-x3-plus-1
(a) Với $y^2 = x^3 + ax + b$, $c_4 = -48a$ và $c_6 = -864b$. Với $a = 0$ và $b = 1$, @thm:ctor-j-agree cho $g_2 = 0$ và $g_3 = -864/216 = -4$. (b) Theo @eq:ell-scaling, $g_2(\omega\Lambda) = \omega^{-4} \cdot 0 = 0$ và $g_3(\omega\Lambda) = \omega^{-6}g_3(\Lambda) = g_3(\Lambda)$. Theo @thm:ctor-j-agree, có đúng một dàn có các bất biến này, nên $\omega\Lambda = \Lambda$. (c) Vì $\omega c \in \Lambda$, dàn $c(\mathbb{Z} + \mathbb{Z}\omega)$ nằm trong $\Lambda$. Cho $\mu \in \Lambda$, và chọn $\nu \in \mathbb{Z}[\omega]$ với $|\mu/c - \nu| \le 1/\sqrt3$. Khi đó $\mu - \nu c \in \Lambda$ và $|\mu - \nu c| \le |c|/\sqrt3 < |c|$. Theo cách chọn $c$, $\mu = \nu c$.
:::

::: solution exr:cmul-seven-isogeny
(a) $x_0^2 = (49 - 14\sqrt{-7} - 7)/4 = (21 - 7\sqrt{-7})/2$ và $7x_0 = (-49 + 7\sqrt{-7})/2$. Vậy $x_0^2 + 7x_0 + 14 = -14 + 14 = 0$. Khi đó $A = -21/2 + (3/2)\sqrt{-7}$ và $B = (63 - 21\sqrt{-7})/2 - 35 = -7/2 - (21/2)\sqrt{-7}$. (b) $A' = 21 - 3\sqrt{-7}$. Vì $A^2 = (189 - 63\sqrt{-7})/2$ và $4B = -14 - 42\sqrt{-7}$, ta được $B' = 217/2 + (21/2)\sqrt{-7} = (7/2)(31 + 3\sqrt{-7})$. (c) Ta có $A'^2 = 378 - 126\sqrt{-7}$, nên
$$ A'^2 - 3B' = \tfrac{105}{2}(1 - 3\sqrt{-7}) , \qquad A'^2 - 4B' = 16B = -56(1 + 3\sqrt{-7}) . $$
Tiếp theo, $(1 - 3\sqrt{-7})^3 = -188 + 180\sqrt{-7}$, và $(31 + 3\sqrt{-7})^2(1 + 3\sqrt{-7}) = (898 + 186\sqrt{-7})(1 + 3\sqrt{-7}) = 16(-188 + 180\sqrt{-7})$. Vậy công thức $j = 256(A'^2 - 3B')^3/(B'^2(A'^2 - 4B'))$ của chứng minh cho
$$ j = \frac{256 \cdot 105^3/8}{(49/4) \cdot 16 \cdot (-56)} = -\frac{37044000}{10976} = -3375 . $$
:::

::: solution exr:cmul-compute
(a) `J` trả về $-262537412640768000.000\ldots$, với 40 chữ số thập phân đầu tiên bằng 0. Số này bằng $-640320^3$. Phần ảo vào khoảng $10^{-61}$, một sai số làm tròn, vì $b = a$ làm cho $q$ là số thực. (b) Có 50 biệt thức trong khoảng này, và cả 50 lời gọi đều thành công ở 200 bit, với cùng kết quả như ở 400 bit. Bậc lớn nhất là $h(-95) = 8$. Hệ số lớn nhất là hạng tử tự do của $H_{-95}$, bằng $107789694576540010002976771996177148681640625 \approx 1.08 \cdot 10^{44}$, có 147 bit. (c) Với $D = -95$, `Hilbert` thất bại ở 128 bit và thành công ở 160 bit.
:::

::: solution exr:cmul-reduced-unique-proof
(a) Nếu $|x| \ge |y|$ thì $f(x, y) \ge ax^2 - |b||x||y| + cy^2 \ge (a - |b|)x^2 + cy^2 \ge (a - |b| + c)y^2$, vì $a \ge |b|$. Trường hợp $|y| \ge |x|$ làm tương tự với $c \ge |b|$.

(b) Tại $(x, y)$ nguyên tố cùng nhau: nếu $y = 0$ thì $x = \pm1$ và $f = a$. Nếu $x = 0$ thì $f = c \ge a$. Nếu $xy \ne 0$ thì (a) cho $f \ge a - |b| + c \ge c \ge a$. Vậy $a$ là giá trị nhỏ nhất.

(c) Cho $g$ có các cột $(p, r)$ và $(q, s)$. Khi đó $a' = f(p, r)$ và $c' = f(q, s)$, và $g$ hoán vị các cặp nguyên tố cùng nhau. Vậy $f$ và $f'$ nhận cùng các giá trị tại đó, và $a' = a$ theo (b). Giả sử $a < c$. Theo (b), giá trị $a$ chỉ đạt được tại $\pm(1, 0)$, nên $(p, r) = \pm(1, 0)$. Khi đó $g = \pm\begin{pmatrix} 1 & q \\ 0 & 1 \end{pmatrix}$, và $f'$ có hệ số giữa $b' = b + 2aq$. Cả $b$ và $b'$ đều nằm trong $(-a, a]$, nên $|2aq| < 2a$, $q = 0$ và $f' = f$. Nếu $a' < c'$, cùng lập luận với $f = f' \circ g^{-1}$ cho $f = f'$. Ngược lại thì $a = c$ và $a' = c'$. Khi đó $b^2 = D + 4a^2 = b'^2$, và $b, b' \ge 0$ theo @def:cmul-reduced, nên một lần nữa $f' = f$.
:::

::: solution exr:cmul-orders-proof
Cho $\alpha = x + y\sqrt{-d}$ với $\operatorname{Tr}\alpha = 2x \in \mathbb{Z}$ và $N(\alpha) = x^2 + dy^2 \in \mathbb{Z}$. Đặt $u = 2x$. Khi đó $4dy^2 = 4N(\alpha) - u^2 \in \mathbb{Z}$. Nếu $y = r/s$ ở dạng tối giản thì $s^2 \mid 4d$, và $s \mid 2$ vì $d$ không có ước chính phương. Vậy $y = v/2$ với $v \in \mathbb{Z}$, và $u^2 + dv^2 \equiv 0 \pmod 4$. Các số chính phương là 0 hoặc $1 \pmod 4$.

Nếu $d \equiv 1 \pmod 4$ thì $u^2 + v^2 \equiv 0$ buộc $u$ và $v$ chẵn. Nếu $d \equiv 2 \pmod 4$ thì $u$ chẵn, rồi $2v^2 \equiv 0 \pmod 4$, nên $v$ chẵn. Trong cả hai trường hợp, $-d \equiv 2, 3 \pmod 4$ và $\alpha \in \mathbb{Z}[\sqrt{-d}]$. Nếu $d \equiv 3 \pmod 4$ thì $u^2 - v^2 \equiv 0$, nên $u \equiv v \pmod 2$ và $\alpha = (u - v)/2 + v(1 + \sqrt{-d})/2$. Ngược lại, $\sqrt{-d}$ có vết 0 và chuẩn $d$, còn $(1 + \sqrt{-d})/2$ có vết 1 và chuẩn $(1 + d)/4 \in \mathbb{Z}$ khi $d \equiv 3 \pmod 4$. Mỗi phần tử sinh $\beta$ thỏa mãn $\beta^2 = \operatorname{Tr}(\beta)\beta - N(\beta)$, nên $\mathbb{Z} + \mathbb{Z}\beta$ đóng với phép nhân. Tổng và tích của các phần tử của nó lại có vết và chuẩn nguyên. Vậy $\mathcal{O}_K = \mathbb{Z} + \mathbb{Z}\beta$ là một vành bậc hai ảo. Theo @eq:cmul-disc, biệt thức của nó là $(2\sqrt{-d})^2 = -4d$ hoặc $(\sqrt{-d})^2 = -d$.
:::

::: solution exr:cmul-gaussian-factor
(a) $(1 + [i])(0, 0) = (0, 0) + (0, 0) = O$. Vì $\deg(1 + [i]) = 2$, hạt nhân của nó có nhiều nhất 2 điểm theo @thm:isog-kernel-degree, nên nó là $\{O, (0, 0)\}$. (b) $P \in \ker(2 + 2[i])$ khi và chỉ khi $2P \in \ker(1 + [i])$, và điều này xác định $H$. Vì $\#H = 8 = \deg(2 + 2[i])$, ánh xạ là tách được theo @thm:isog-kernel-degree. (c) $H \subseteq E(\mathbb{F}_p) = \ker(1 - \varphi)$, và $1 - \varphi \neq 0$. Theo @lem:isog-factor, $1 - \varphi = \lambda(2 + 2[i])$ với $\lambda \in \operatorname{End}(E) = \mathbb{Z}[[i]]$. Viết $\lambda = u + v[i]$. Khi đó $\varphi = 1 - (2u - 2v) - (2u + 2v)[i]$, nên $A = 1 - 2u + 2v$ lẻ, $B = -2u - 2v$ chẵn, và $A + B = 1 - 4u \equiv 1 \pmod 4$.
:::

::: solution exr:cmul-real-boundary
(a) Các chuỗi $g_2 = 60\sum\lambda^{-4}$ và $g_3 = 140\sum\lambda^{-6}$ trên các $\lambda \neq 0$ cho các giá trị liên hợp trên $\bar{\Lambda} = \{\bar\lambda : \lambda \in \Lambda\}$. Vậy $j(\bar\Lambda) = \overline{j(\Lambda)}$ theo @eq:ell-j. Vì $\bar\Lambda_\tau = \mathbb{Z} + \mathbb{Z}\bar\tau = \Lambda_{-\bar\tau}$, nên $j(-\bar\tau) = \overline{j(\tau)}$. (b) Chỉ cần chứng minh $j(-\bar\tau) = j(\tau)$. Trên trục ảo, $-\bar\tau = \tau$. Trên các cạnh $\operatorname{Re}\tau = \mp1/2$, ta có $-\bar\tau = \tau \pm 1$. Trên cung tròn, $\bar\tau = 1/\tau$, nên $-\bar\tau = -1/\tau = S\tau$. Trong mỗi trường hợp, $-\bar\tau$ tương đương với $\tau$. (c) Nếu $j(\tau)$ là số thực thì $j(-\bar\tau) = j(\tau)$, nên $-\bar\tau = g\tau$ với một $g$ nào đó theo @thm:ell-uniformization. Cả hai điểm đều nằm trong $F$. Nếu chúng bằng nhau thì $\tau$ nằm trên trục ảo. Nếu không, theo khẳng định thứ hai của @prop:ell-fundamental-domain, $\tau$ nằm trên biên của $F$.
:::

::: solution exr:cmul-eisenstein-proof
(a) 12 điểm là các $P$ với $2P \in \ker(1 - [\omega])$, tức là $\ker 2(1 - [\omega])$. Bậc của nó là $4 \cdot 3 = 12$, bằng số điểm của hạt nhân, nên nó tách được theo @thm:isog-kernel-degree. (b) Hạt nhân nằm trong $E(\mathbb{F}_p) = \ker(1 - \varphi)$. Theo @lem:isog-factor, $1 - \varphi = 2(1 - [\omega])\lambda$ với $\lambda \in \operatorname{End}(E) = \mathbb{Z}[[\omega]]$. (c) Khi đó $1 - \varphi = (1 - a) - b[\omega]$ chia hết cho 2, nên $a$ lẻ và $b$ chẵn. Nó cũng chia hết cho $1 - \omega$. Vì $\omega \equiv 1 \pmod{1 - \omega}$, số nguyên $1 - a - b$ chia hết cho $1 - \omega$. Lấy chuẩn, $3 \mid (1 - a - b)^2$, nên $a + b \equiv 1 \pmod 3$.
:::

::: solution exr:cmul-gauss1801
(a) Dạng $ax^2 + 2bxy + cy^2$ của Gauss là dạng $[a, 2b, c]$ của ta, với biệt thức $4b^2 - 4ac = 4(b^2 - ac) = -4n$. Điều kiện $\gcd(a, 2b, c) = 1$ chính là tính nguyên thủy của ta. (b) Nếu $B^2 - 4ac = -4n$ thì $B^2 \equiv 0 \pmod 4$, nên $B$ chẵn. Trong cả hai cách thiết lập, quan hệ tương đương đều cho bởi $\mathrm{SL}_2(\mathbb{Z})$, nên số lớp đếm được trùng nhau. (c) Các giá trị $D = -4n$ trong @eq:cmul-class-one-list là $-4, -8, -12, -16, -28$, nên $n = 1, 2, 3, 4, 7$, với các dạng $x^2 + ny^2$. Danh sách bao quát $|D| \le 400$. Gauss cũng đếm các dạng như $2x^2 + 2xy + 2y^2$, có $\gcd(a, b, c) = 1$ theo ký hiệu của ông nhưng $\gcd(a, 2b, c) = 2$, những dạng mà phép đếm của ta bỏ ra ngoài.
:::

::: solution exr:cmul-heegner1952
(a) Cho $m = x^2 + x + k$ là hợp số với $0 \le x \le k - 2$, và $\ell$ là ước nguyên tố nhỏ nhất của nó. Khi đó $\ell^2 \le m \le k^2 - 2k + 2 < k^2$, nên $\ell \le k - 1$. Dạng $f = [\ell, 2x + 1, m/\ell]$ có biệt thức $(2x + 1)^2 - 4m = 1 - 4k = -p$. Một số nguyên tố chia hết cả ba hệ số thì bình phương của nó chia hết $p$, nên $f$ nguyên thủy, và $f(1, 0) = \ell$. Dạng $[1, 1, k]$ có $x^2 + xy + ky^2 = (x + y/2)^2 + (k - 1/4)y^2$. Các giá trị của nó là số chính phương khi $y = 0$, và ít nhất là $k - 1/4$ trong trường hợp còn lại. Vậy nó không nhận giá trị nguyên tố $\ell$. Các dạng tương đương nhận cùng các giá trị, nên $h(-p) \ge 2$.

(b) Nếu $h(-p) > 1$ thì có một dạng rút gọn $[a, b, c]$ với $a \ge 2$, vì $a = 1$ buộc dạng phải là $[1, 1, k]$. Ở đây $b$ lẻ, nên đặt $x = (|b| - 1)/2$. Khi đó $4(x^2 + x + k) = b^2 + p = 4ac$, và $x^2 + x + k = ac$ là hợp số vì $c \ge a \ge 2$. Ngoài ra $3a^2 \le p$ cho $x \le (a - 1)/2 \le k - 2$, vì ở đây $p \ge 11$.

(c) Theo @thm:cmul-class-one và @eq:cmul-class-one-list, $h(-p) = 1$ chỉ với các số nguyên tố $p = 7, 11, 19, 43, 67, 163$, nên $k = 2, 3, 5, 11, 17, 41$. Với $k = 41$, các giá trị từ $x = 0$ tới $39$ lần lượt là $41, 43, 47, 53, \dots, 1601$, tất cả đều nguyên tố. Tại $x = 40$, giá trị là $41^2$.
:::
