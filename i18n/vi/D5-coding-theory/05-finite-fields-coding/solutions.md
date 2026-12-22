---
title: "Lời giải"
source: content/D5-coding-theory/05-finite-fields-coding/solutions.md
source_hash: "9ca06309"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ffc-opening
1. Trên $\mathbb{F}_2$, đó là hai phần tử của $\mathbb{F}_4$ nằm ngoài $\mathbb{F}_2$, tức $\alpha^5$ và $\alpha^{10}$. Trên $\mathbb{F}_4$, đó là 12 phần tử nằm ngoài $\mathbb{F}_4$.
2. Trong một trường, mọi phần tử khác không đều có nghịch đảo. Modulo 256, số 2 không có nghịch đảo, vì 2 chia hết 256.
3. Có $\varphi(255) = 128$ phần tử sinh.
:::

::: answer chk:ffc-primitive
1. Có $\varphi(15)/4 = 2$ đa thức, cụ thể là $x^4 + x + 1$ và $x^4 + x^3 + 1$. Đa thức $x^4 + x^3 + x^2 + x + 1$ bất khả quy nhưng không nguyên thủy, vì nó chia hết $x^5 - 1$.
2. Với $i = 4$, vì $g^4 = -1$.
3. Các trạng thái $1$ và $x$ có chu kỳ 2, vì $x^2 = 1$. Trạng thái $1 + x$ có chu kỳ 1, vì $x(1 + x) = x + 1$.
:::

::: answer chk:ffc-cyclotomic
1. Trên $\mathbb{F}_2$, các bậc là 1 và 4. Trên $\mathbb{F}_4$, các bậc là 1, 2 và 2, vì 4 có cấp 2 modulo 5. Trên $\mathbb{F}_{11}$, cả năm bậc đều bằng 1, vì $11 \equiv 1 \pmod 5$.
2. Đúng khi $q \equiv 1 \pmod n$. Chỉ trong trường hợp này lớp kề của 1 mới có kích thước 1, và khi đó mọi lớp kề đều vậy.
:::

::: answer chk:ffc-trace
1. Có $2^7 = 128$ phần tử trên $\mathbb{F}_2$, và $16$ phần tử trên $\mathbb{F}_{16}$.
2. Chỉ với $a = 0$, theo tính duy nhất trong @thm:ffc-trace-functionals.
3. Ta có $\operatorname{Tr}(1) = 1 + 1 = 2$, và $\operatorname{Tr}(i) = i + i^3 = i - i = 0$.
:::

::: answer chk:ffc-fourier
1. Ở đây $\alpha = 1$, và $V = v$.
2. Biến đổi thứ nhất là $(n, 0, \dots, 0)$, theo tổng trong chứng minh của @thm:ffc-fourier-inverse. Biến đổi thứ hai là $(1, 1, \dots, 1)$.
3. Lớp kề của 5 modulo 15 là $\{5, 10\}$. Vậy $V_5 = V_{20} = V_{10}^2 = V_5^4$, và $V_5$ nằm trong $\mathbb{F}_4$. Nhưng $\alpha^4 \ne \alpha$.
:::

::: answer chk:ffc-polynomials
1. Ta có $\deg t_4 = 10 - \deg r_3 = 6$.
2. Đúng khi $f$ không có nghiệm trong $\mathbb{F}_q$.
:::

::: answer chk:ffc-package
1. Số đó là $2 \cdot 3 + 1 = 7$.
2. Hàm `Of` chọn một đa thức nguyên thủy, còn đa thức của AES không nguyên thủy.
:::

## Bài tập

::: solution exr:ffc-log-f8
| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $g^k$ | $1$ | $g$ | $g^2$ | $g + 1$ | $g^2 + g$ | $g^2 + g + 1$ | $g^2 + 1$ |

Tích bằng $g^{6 + 4} = g^{10} = g^3 = g + 1$. Nghịch đảo của $g + 1 = g^3$ là $g^4 = g^2 + g$.
:::

::: solution exr:ffc-cosets-nine
Các lớp kề là $\{0\}$, $\{1, 2, 4, 8, 7, 5\}$ và $\{3, 6\}$. Vậy các nhân tử có bậc 1, 6 và 2. Các phần tử $\alpha^3$ và $\alpha^6$ là hai nghiệm của $x^2 + x + 1$ trong $\mathbb{F}_4$. Từ $x^9 - 1 = (x^3 - 1)(x^6 + x^3 + 1)$ ta được
$$ x^9 - 1 = (x + 1)(x^2 + x + 1)(x^6 + x^3 + 1) . $$
Cấp của 2 modulo 9 là 6, nên trường nhỏ nhất là $\mathbb{F}_{64}$.
:::

::: solution exr:ffc-trace-f4
Trong $\mathbb{F}_4$ ta có $\operatorname{Tr}(a) = a + a^2$. Vết bằng 0 tại $0$ và $1$, và bằng 1 tại hai phần tử còn lại. Trong $\mathbb{F}_8$ ta có $\operatorname{Tr}(a) = a + a^2 + a^4$. Vậy $\operatorname{Tr}(1) = 1$ và $\operatorname{Tr}(g) = g + g^2 + (g^2 + g) = 0$. Khi đó $\operatorname{Tr}(g^3) = \operatorname{Tr}(g) + \operatorname{Tr}(1) = 1$. Các liên hợp có cùng vết. Vậy vết bằng 1 tại $1, g^3, g^5, g^6$ và bằng 0 tại $0, g, g^2, g^4$.
:::

::: solution exr:ffc-primitive-three
Ở đây $N = 8$, và 2 là ước nguyên tố duy nhất của nó. Vậy $f$ nguyên thủy đúng khi $x^8 = 1$ và $x^4 \ne 1$ modulo $f$. Có $\varphi(8)/2 = 2$ đa thức như vậy. Modulo $x^2 + x + 2$ ta có $x^2 = 2x + 1$ và $x^4 = 4x^2 + 4x + 1 = x^2 + x + 1 = 2$. Modulo $x^2 + 2x + 2$ ta có $x^2 = x + 1$ và $x^4 = x^2 + 2x + 1 = 2$. Trong cả hai trường hợp, $x^8 = 4 = 1$. Vậy đây là hai đa thức cần tìm. Đa thức bất khả quy thứ ba, $x^2 + 1$, cho $x^4 = 1$.
:::

::: solution exr:ffc-primitive-mersenne
Vì $2^1 - 1$ không phải số nguyên tố, ta có $m \ge 2$. Cho $f$ bất khả quy bậc $m$. Các nghiệm của nó trong $\mathbb{F}_{2^m}$ khác 0 và 1, nên cấp của chúng chia hết số nguyên tố $2^m - 1$ và khác 1. Vậy mỗi nghiệm là một phần tử sinh. Với $m = 11$, có $(2^{11} - 2)/11 = 186$ đa thức bất khả quy và $\varphi(23 \cdot 89)/11 = 22 \cdot 88/11 = 176$ đa thức nguyên thủy.
:::

::: solution exr:ffc-coset-count
Hãy xếp các thặng dư $s$ theo $d = n/\gcd(n, s)$. Với mỗi ước $d$ của $n$ có $\varphi(d)$ thặng dư, đó là các $s = (n/d)t$ với $t$ nguyên tố cùng nhau với $d$. Phép nhân với $q$ không làm thay đổi $d$. Theo @prop:ffc-coset-degree, mỗi thặng dư này nằm trong một lớp kề kích thước $e_d$. Vậy chúng tạo thành $\varphi(d)/e_d$ lớp kề.

Với $n = 63$, các ước $1, 3, 7, 9, 21, 63$ cho $1/1 + 2/2 + 6/3 + 6/6 + 12/6 + 36/6 = 13$ nhân tử.
:::

::: solution exr:ffc-trace-kernel
Đặt $\lambda(b) = b^q - b$. Ánh xạ này $\mathbb{F}_q$-tuyến tính với hạt nhân $\mathbb{F}_q$, nên ảnh của nó có số chiều $m - 1$. Vì $\operatorname{Tr}(b^q) = \operatorname{Tr}(b)$, ảnh nằm trong hạt nhân của vết. Hạt nhân này cũng có số chiều $m - 1$, nên hai không gian bằng nhau. Với $q = 2$, đa thức $x^2 + x + c$ có nghiệm $b$ đúng khi $c = b^2 - b$.
:::

::: solution exr:ffc-reciprocal
Nếu $f$ là đa thức tối tiểu của một phần tử sinh $g$ thì $f^{*}$ là đa thức monic bậc $m$ có nghiệm $g^{-1}$, và đây là một phần tử sinh. Theo @eq:ffc-minpoly, đa thức tối tiểu của nó có bậc $m$, nên đó chính là $f^{*}$. Vì $(f^{*})^{*} = f$, chiều ngược lại suy ra ngay.

Hãy giải @eq:ffc-recurrence theo $u_t$. Ta được $f_0 u_t = -f_1 u_{t+1} - \dots - f_{m-1} u_{t+m-1} - u_{t+m}$. Vậy dãy đọc ngược thỏa mãn hệ thức truy hồi của $f^{*}$.

Nếu $f = f^{*}$ thì $g^{-1} = g^{2^i}$ với một $0 \le i < m$ nào đó. Vậy $2^m - 1$ chia hết $2^i + 1 \le 2^{m-1} + 1$. Với $m \ge 3$ điều này không thể xảy ra, vì $2^{m-1} + 1 < 2^m - 1$. Vậy các đa thức nguyên thủy tạo thành các cặp $\{f, f^{*}\}$.
:::

::: solution exr:ffc-fourier-product
Theo @thm:ffc-fourier-inverse, $u_i = \frac{1}{n} \sum_k U_k \alpha^{-ik}$. Vậy biến đổi của từ $(u_i v_i)$ có thành phần
$$ \sum_i u_i v_i \alpha^{ij} = \frac{1}{n} \sum_k U_k \sum_i v_i \alpha^{i(j-k)} = \frac{1}{n} \sum_k U_k V_{j-k} . $$
Biến đổi của $V$ có thành phần $\sum_j V_j \alpha^{ij} = n v_{-i}$ tại $i$, chỉ số lấy modulo $n$.
:::

::: solution exr:ffc-m-sequence
Đặt $R = \mathbb{F}_2[x]/(f)$ và gọi $\lambda \colon R \to \mathbb{F}_2$ là ánh xạ tuyến tính với $\lambda(x^t) = u_t$ khi $0 \le t < m$. Dãy $\lambda(x^t)$ cũng thỏa mãn @eq:ffc-recurrence, nên $\lambda(x^t) = u_t$ với mọi $t$. Vì $u$ khác 0, ta có $\lambda \ne 0$. Trong một chu kỳ, $x^t$ chạy qua mọi phần tử khác không của $R$. Hạt nhân của $\lambda$ có $2^{m-1}$ phần tử, nên $\lambda$ bằng 1 tại $2^{m-1}$ phần tử còn lại.
:::

::: solution exr:ffc-repeated-roots
Trong đặc số $p$ ta có $x^n - 1 = (x^{n'} - 1)^{p^a}$. Gọi $s$ là số lớp kề chia đường tròn của $q$ modulo $n'$. Theo @thm:ffc-xn-factor, đa thức $x^{n'} - 1$ là tích của $s$ đa thức bất khả quy phân biệt, nên mỗi đa thức đó xuất hiện trong $x^n - 1$ đúng $p^a$ lần. Theo tính phân tích duy nhất, một ước monic có số mũ từ $0$ đến $p^a$ ứng với mỗi đa thức đó. Vậy có $(p^a + 1)^s$ ước. Với $n = 14 = 2 \cdot 7$ và $q = 2$ ta có $s = 3$. Vậy $x^{14} - 1 = (x + 1)^2 (x^3 + x + 1)^2 (x^3 + x^2 + 1)^2$, với $3^3 = 27$ ước.
:::

::: solution exr:ffc-dual-power-basis
Với $0 \le j < m$, gọi $\alpha_j = \alpha^{q^j}$ là các nghiệm của $f$. Chúng phân biệt, nên $f'(\alpha_j) = \prod_{l \ne j} (\alpha_j - \alpha_l) \ne 0$. Với $0 \le k < m$, xét
$$ P(x) = \sum_{j=0}^{m-1} \frac{\alpha_j^k}{f'(\alpha_j)} \cdot \frac{f(x)}{x - \alpha_j} . $$
Bậc của nó nhỏ hơn $m$, và tại $\alpha_j$ nó nhận giá trị $\alpha_j^k$. Theo @prop:dual-lagrange, ta có $P = x^k$.

Ánh xạ $a \mapsto a^{q^j}$ cố định các hệ số của $f$. Vậy nó biến $b_i$ thành hệ số của $x^i$ trong $f(x)/(x - \alpha_j)$, và biến $\alpha^k b_i/f'(\alpha)$ thành hệ số của $x^i$ trong số hạng thứ $j$ của tổng. Do đó $\operatorname{Tr}(\alpha^k b_i/f'(\alpha))$ là hệ số của $x^i$ trong $x^k$. Hệ số này bằng 1 khi $i = k$ và bằng 0 trong trường hợp còn lại.

Với $\mathbb{F}_4$ ta có $f = x^2 + x + 1$, $f' = 1$ và $f(x)/(x - \alpha) = x + \alpha + 1$. Cơ sở đối ngẫu là $\alpha + 1, 1$, như trong @ex:ffc-dual-f4.
:::

::: solution exr:ffc-idempotents
Gọi $V$ là biến đổi của $v$ trong trường $\mathbb{F}_{2^m}$, với $m$ là cấp của 2 modulo $n$. Theo @prop:ffc-convolution và @thm:ffc-fourier-inverse, đẳng thức $v * v = v$ nghĩa là $V_j^2 = V_j$ với mọi $j$, nên mọi $V_j$ bằng 0 hoặc 1. Theo @prop:ffc-conjugate-spectrum, $v$ là một từ trên $\mathbb{F}_2$ đúng khi $V_{2j} = V_j^2$. Với các giá trị 0 và 1, điều này nói rằng $V$ không đổi trên mỗi lớp kề. Vậy có $2^s$ cách chọn.

Với chính các từ, ta có $v(x)^2 = v(x^2)$ trên $\mathbb{F}_2$. Vậy $v * v = v$ nói rằng $v_{2i} = v_i$ với mọi $i$, và $v$ cũng không đổi trên các lớp kề. Với $n = 7$, đó là 8 tổng của các từ có các chữ số 1 tại $\{0\}$, tại $\{1, 2, 4\}$ và tại $\{3, 5, 6\}$.
:::

::: hint exr:ffc-zech-large
1. Trong đặc số 2, đẳng thức $1 + (1 + g^i) = g^i$ cho quy tắc thứ nhất, và $(1 + g^i)^2 = 1 + g^{2i}$ cho quy tắc thứ hai. Với quy tắc thứ ba, hãy chia $1 + g^i$ cho $g^i$.
2. Ta có $g^{10} = g^4 + 1$ và $g^8 = g^3 \cdot g^5 = g^5 + g^3 = g^3 + g^2 + 1$. Vậy $g^{18} = (g^4 + 1)(g^3 + g^2 + 1) = g + 1$. Nhờ phép nhân đôi, 30 thặng dư $i \ne 0$ tạo thành sáu lớp kề của $1, 3, 5, 7, 11, 15$, và chỉ cần một giá trị trong mỗi lớp kề. Giá trị $Z(1) = 18$ cho $Z(18) = 1$ trong lớp kề của 5 và $Z(30) = 17$ trong lớp kề của 15. Khi đó $Z(17) = 30$ nằm trong lớp kề của 3, $Z(14) = Z(17) - 17 = 13$ nằm trong lớp kề của 7, và $Z(13) = 14$ nằm trong lớp kề của 11. Vì $3 \equiv 2 \cdot 17$, ta có $Z(3) = 2 Z(17) = 60 \equiv 29$.
3. Số lớp lần lượt là 4, 8 và 31, như phép thử `TestZechClasses` trong `examples/D5/gf` tìm được.
:::

::: solution exr:ffc-degree-eight
Phép thử `TestDegreeEight` trong `examples/D5/gf` duyệt qua 256 đa thức monic bậc 8, giữ lại các đa thức qua được `Irreducible`, và đếm các giá trị của `OrderOfX`. Cấp 255 xuất hiện ở 16 đa thức, cấp 85 ở 8 đa thức, cấp 51 ở 4 đa thức và cấp 17 ở 2 đa thức. Với mỗi cấp $d$ như vậy, số đa thức là $\varphi(d)/8$, vì 2 có cấp 8 modulo $d$.
:::

::: solution exr:ffc-lean-pow-card
```lean
import Mathlib.FieldTheory.Finite.Basic

/-- Every element of a finite field with q elements satisfies a ^ q = a. -/
example {K : Type*} [Field K] [Fintype K] (a : K) : a ^ Fintype.card K = a :=
  FiniteField.pow_card a

/-- The same from a ^ (q - 1) = 1 for a ≠ 0. -/
example {K : Type*} [Field K] [Fintype K] (a : K) : a ^ Fintype.card K = a := by
  rcases eq_or_ne a 0 with rfl | ha
  · exact zero_pow Fintype.card_ne_zero
  · have h : Fintype.card K = Fintype.card K - 1 + 1 :=
      (Nat.sub_add_cancel Fintype.card_pos).symm
    rw [h, pow_succ, FiniteField.pow_card_sub_one_eq_one a ha, one_mul]
```
:::
