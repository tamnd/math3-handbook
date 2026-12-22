---
title: "Lời giải"
source: content/D5-coding-theory/06-cyclic-codes/solutions.md
source_hash: "f0692baf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cycc-opening
1. Mã thứ nhất là mã cyclic, vì phép dịch vòng đổi chỗ $1010$ và $0101$. Mã thứ hai thì không, vì từ dịch vòng của $1100$ là $0110$.
2. Ta có $x^3 + 2x^4 = 2 + x^3$, tức là từ $(2, 0, 0, 1)$.
3. Đó là $\mathbb{F}_q^n$, vì các từ dịch vòng của từ đó và các bội của chúng sinh ra toàn không gian.
:::

::: answer chk:cycc-ideals
1. Ta có $g = 1 + x + \dots + x^{n-1}$ và $h = x - 1$.
2. Có $2^{15 - 11} = 16$ từ mã.
3. Trong $R_7$, từ này bằng $x^5 (1 + x + x^3)$, và $x$ là phần tử khả nghịch. Vậy $1 + x + x^3 \in C$.
:::

::: answer chk:cycc-encoding
1. Ta có $m = x^3$ và $x^6 \bmod g = 1 + x^2$. Vậy từ mã là $1010001$.
2. Số dư của $1 + x + x^2 + x^3 + x^5 + x^6$ là $x + x^2 = x^4 \bmod g$. Vậy lỗi nằm ở vị trí 4, và từ đã gửi là $1111111$.
3. Độ dài là 4, trên các vị trí $0, 1, 2, 3$. Theo chiều còn lại của đường tròn, cần 5 vị trí.
:::

::: answer chk:cycc-zeros
1. Tập xác định là $T = \{0, 1, 2, 4, 8\}$ và số chiều là 10. Mã chứa các từ có trọng số chẵn của mã Hamming.
2. Tổng $c_0 + \dots + c_{n-1} = c(1)$ bằng 0 với mọi từ mã.
3. Có $2^3 = 8$ mã, với các số chiều $23, 22, 12, 12, 11, 11, 1, 0$.
:::

::: answer chk:cycc-idempotent
1. Với mã lặp, đó là $1 + x + \dots + x^{n-1}$, vì biến đổi của nó bằng 1 tại 0 và bằng 0 ở những chỗ còn lại. Với mã trọng số chẵn, đó là $x + x^2 + \dots + x^{n-1}$.
2. Đó là mã cyclic có đa thức sinh là đa thức kiểm tra $h$ của $C$. Tập xác định của nó là phần bù của $T$.
3. Không, vì $(1 + x)^2 = 1 + x^2$. Nó sinh ra mã trọng số chẵn, có lũy đẳng là $x + x^2$.
:::

::: answer chk:cycc-qr
1. Với $71$, $73$, $79$, $89$ và $97$.
2. Ta có $10^2 - 10 + 1 = 91 < 103$, nên trọng số lẻ nhỏ nhất ít nhất là 11.
3. Ở chỗ $W_0 = d^2 = 1$. Với $d$ chẵn, tích $c c'$ bằng 0.
:::

::: answer chk:cycc-limits
1. Có $15 \cdot 4 = 60$ tự đẳng cấu.
2. Tập xác định của nó là $3^{-1} T = 5 T = \{5, 3, 6\}$. Vậy đó là mã với $g = 1 + x^2 + x^3$.
3. Đó là @cor:cycc-odd-distance. Chứng minh của nó cho khoảng cách tối thiểu bằng $12 - 1$.
:::

## Bài tập

::: solution exr:cycc-length-nine
Các lớp kề $\{0\}$, $\{3, 6\}$ và $\{1, 2, 4, 8, 7, 5\}$ cho các nhân tử $1 + x$, $1 + x + x^2$ và $1 + x^3 + x^6$. Tích của các tập con là

| $g$ | $\dim$ | $g$ | $\dim$ |
| --- | --- | --- | --- |
| $1$ | 9 | $1 + x^3 + x^6$ | 3 |
| $1 + x$ | 8 | $(1 + x)(1 + x^3 + x^6)$ | 2 |
| $1 + x + x^2$ | 7 | $1 + x + \dots + x^8$ | 1 |
| $1 + x^3$ | 6 | $x^9 - 1$ | 0 |
:::

::: solution exr:cycc-sum-zero
Tổng là $c(1)$, và nó bằng 0 đúng khi $x - 1$ chia hết $c(x)$. Vì $x - 1$ chia hết $x^n - 1$, mã này là mã cyclic với $g = x - 1$. Vậy $h = 1 + x + \dots + x^{n-1}$, đa thức này trùng với đa thức đảo ngược của nó, và mã đối ngẫu là mã lặp. Từ $11 \dots 1$ có tổng bằng $n$, nên nó thuộc mã đúng khi đặc số của $\mathbb{F}_q$ chia hết $n$.
:::

::: solution exr:cycc-other-seven
Ta có $h = (1 + x)(1 + x + x^3) = 1 + x^2 + x^3 + x^4$ và $h^* = 1 + x + x^2 + x^4$. Các hàng là $1110100$, $0111010$ và $0011101$. Với thông điệp $m = 1 + x$, ta cần $x^3 + x^4$ modulo $g$. Ở đây $x^3 = 1 + x^2$ và $x^4 = x + x^3 = 1 + x + x^2$, nên số dư là $x$. Từ mã là $0101100$.
:::

::: solution exr:cycc-smallest
Một mã cyclic chứa $c$ thì chứa iđêan $(c)$ của $R_n$, và $(c)$ là một mã cyclic. Trong $\mathbb{F}_q[x]$, iđêan này ứng với iđêan sinh bởi $c(x)$ và $x^n - 1$, và phần tử sinh monic của iđêan đó là ước chung lớn nhất (@prop:ufd-pid-bezout). Ước chung lớn nhất này chia hết $x^n - 1$, nên nó là đa thức sinh. Với $c = 0$, nó bằng $x^n - 1$.

Với $1111000$, ta có $c = 1 + x + x^2 + x^3 = (1 + x)^3$, và ước chung lớn nhất với $x^7 - 1$ là $1 + x$. Mã cần tìm là mã trọng số chẵn.
:::

::: solution exr:cycc-lattice
Giao và tổng của các iđêan là iđêan. Một từ thuộc cả hai mã đúng khi $g_1$ và $g_2$ cùng chia hết nó, nên $C_1 \cap C_2$ có đa thức sinh $\operatorname{lcm}(g_1, g_2)$, và đa thức này chia hết $x^n - 1$. Tổng ứng với iđêan $(g_1, g_2)$ của $\mathbb{F}_q[x]$, nên nó có đa thức sinh $\gcd(g_1, g_2)$.

Lũy đẳng của $C_1 \cap C_2$ là $e_1 e_2$. Phần tử này nằm trong cả hai mã, và với $c$ thuộc cả hai mã, ta có $e_1 e_2 c = e_1 c = c$.
:::

::: solution exr:cycc-dual-zeros
Theo @thm:cycc-dual, đa thức sinh của $C^{\perp}$ bằng $x^k h(1/x)$ nhân với một hằng số. Các nghiệm của nó là nghịch đảo của các nghiệm của $h$, và các nghiệm này là các $\alpha^j$ với $j \notin T$. Vậy tập xác định là $T' = \{-j : j \notin T\}$.

Ta có $C \subseteq C^{\perp}$ đúng khi $T' \subseteq T$. Điều này nói rằng $j \notin T$ kéo theo $-j \in T$. Tự đối ngẫu nghĩa là $T' = T$. Nhưng $0 \in T'$ đúng khi $0 \notin T$, nên điều này không bao giờ xảy ra.
:::

::: solution exr:cycc-four-codes
Có bốn mã đúng khi có hai lớp kề chia đường tròn (@prop:cycc-count). Một trong hai lớp là $\{0\}$, nên $K_1$ phải chứa mọi thặng dư khác không. Mọi phần tử của $K_1$ đều là lũy thừa của $q$, nên chúng khả nghịch. Do đó mọi thặng dư khác không đều khả nghịch, $n$ là số nguyên tố, và $q$ sinh ra nhóm. Ngược lại, nếu $n$ là số nguyên tố và $q$ sinh ra nhóm thì $K_1$ chứa cả $n - 1$ thặng dư khác không.

Với $q = 2$, các số nguyên tố đó là $3, 5, 11, 13$ và $19$.
:::

::: solution exr:cycc-crc16
1. Ta có $g(1) = 4 = 0$ trong $\mathbb{F}_2$. Một từ lỗi $e$ không được phát hiện là một bội của $g$, nên $e(1) = 0$ và trọng số của nó chẵn.
2. Hai lỗi tạo thành $x^i (1 + x^j)$ với $1 \le j \le 32766$ trong một khối $32767$ bit. Vì $g(0) \ne 0$, đa thức $g$ chỉ chia hết từ này khi $x^j = 1$ modulo $g$, tức là chỉ khi $32767$ chia hết $j$. Trong một khối $32768$ bit, các lỗi tại vị trí 0 và $32767$ không được phát hiện.
3. Có $2^{15}$ mẫu có chữ số 1 ở cả hai đầu, và chỉ riêng $g$ bị bỏ sót. Tỉ lệ là $2^{-15}$.
:::

::: solution exr:cycc-hamming-q
Vì $q \equiv 1 \pmod{q - 1}$, ta có $n = 1 + q + \dots + q^{r-1} \equiv r$. Vậy $\gcd(n, q - 1) = \gcd(r, q - 1) = 1$.

Cấp của $\alpha$ là $n$. Giả sử $\alpha^i = a \alpha^j$ với $a \in \mathbb{F}_q^\times$. Khi đó $a = \alpha^{i-j}$ thỏa mãn $a^n = 1$ và $a^{q-1} = 1$, nên $a = 1$ và $i \equiv j \pmod n$.

Vậy $n$ lũy thừa của $\alpha$, xem như các cột trên $\mathbb{F}_q$, lấy đúng một vectơ từ mỗi lớp trong $n$ lớp vectơ tỉ lệ với nhau. Theo @thm:cycc-zeros, mã có tập xác định $K_1$ được cho bởi $\sum_i c_i \alpha^i = 0$. Đây là một mã như trong @def:hgol-hamming.
:::

::: solution exr:cycc-repeated
1. Trong đặc số 2, ta có $x^n - 1 = (1 + x)^n$. Vậy các mã có $g = (1 + x)^i$ với $0 \le i \le n$, và $i$ lớn hơn cho mã nhỏ hơn.
2. Ở đây $g = 1 + x^{n/2}$. Các từ mã là $u(x) + x^{n/2} u(x)$ với $\deg u < n/2$, và đó là các từ $(u, u)$.
3. Với $f = \sum_i f_i x^i$, ta được $f^2 = \sum_i f_i x^{2i}$, và sau $a$ bước, $f^n = \sum_i f_i x^{ni} = f(1)$ trong $R_n$. Nếu $f$ lũy đẳng thì $f = f^n = f(1)$, nên $f$ bằng 0 hoặc 1. Một phần tử $e \in C$ với $ec = c$ với mọi $c \in C$ thỏa mãn $e^2 = e$, và nó sinh ra $C$. Vậy chỉ $\{0\}$ và toàn không gian có một phần tử như vậy.
:::

::: solution exr:cycc-idempotent-power
Theo @prop:ffc-coset-degree, trường $\mathbb{F}_q[x]/(f_i)$ có $q^{d}$ phần tử với $d$ chia hết $m$. Vậy $q^d - 1$ chia hết $q^m - 1$, và mọi phần tử khác không của trường có lũy thừa bậc $q^m - 1$ bằng 1. Thành phần thứ $i$ của $g$ bằng 0 đúng khi $f_i$ chia hết $g$. Vậy $e = g^{q^m - 1}$ có thành phần 0 tại các $i$ này và thành phần 1 tại các chỉ số còn lại.

Theo @prop:cycc-crt, $C$ là tập các bộ bằng 0 tại các $i$ loại thứ nhất. Vậy $e \in C$, $e^2 = e$, và $ec = c$ đúng với các $c \in C$. Đặc biệt, $C$ được sinh bởi $e$. Một phần tử với $ec = c$ trên $C$ có thành phần 1 tại mỗi $i$ loại thứ hai, nên nó là duy nhất trong $C$. Một lũy đẳng có các thành phần 0 và 1. Nếu nó sinh ra $C$ thì các thành phần của nó bằng 1 đúng tại các chỉ số loại thứ hai.

Với $n = 7$, ta có $m = 3$ và $e = g^7 = g \cdot g^2 \cdot g^4$. Trong $R_7$, ta có $g^2 = 1 + x^2 + x^6$ và $g^4 = 1 + x^4 + x^5$. Tích của $g$ và $g^2$ là $x + x^5 + x^6$. Nhân với $g^4$, ta được $x + x^2 + x^4$.
:::

::: solution exr:cycc-perfect-differences
Trong chứng minh với $u = -1$, trong $d^2$ hiệu có $d$ hiệu bằng 0 và $d^2 - d$ hiệu khác. Cả $p - 1 = d^2 - d$ thặng dư khác không đều xuất hiện, nên mỗi thặng dư xuất hiện đúng một lần.

Chẳng hạn, với $p = 7$ và $B = \{0, 1, 3\}$, các hiệu là $1, 3, 2$ và các số đối của chúng $6, 4, 5$.
:::

::: solution exr:cycc-burst-correct
Gọi $W$ là không gian các từ bằng 0 ngoài $\min(2b, n)$ vị trí đầu tiên. Cho $c \in W$ là một từ mã. Gọi $u$ là phần của $c$ trên $b$ vị trí đầu tiên và đặt $v = u - c$. Khi đó $u$ và $v$ bằng 0 hoặc là các cụm lỗi độ dài nhiều nhất $b$, và chúng có cùng hội chứng. Theo giả thiết $u = v$, nên $c = 0$. Vậy $W \cap C = \{0\}$ và $\min(2b, n) + k \le n$. Vì $k \ge 1$, điều này cho $2b \le n - k$.

Về chương trình, $g = (1 + x + x^2)(1 + x + x^4)$ chia hết $x^{15} - 1$. Có $15 \cdot (1 + 1 + 2) = 60$ cụm lỗi độ dài nhiều nhất 3. Phép thử `TestBurstCorrection` trong `examples/D5/cyclic` tìm được 60 hội chứng khác không đôi một khác nhau. Ở đây $n - k = 6 = 2 \cdot 3$, nên không có mã nào có cùng $n - k$ sửa được các cụm lỗi dài hơn.
:::

::: hint exr:cycc-qr-self-dual
1. Theo @exr:cycc-dual-zeros, tập xác định của $C^{\perp}$ là $\{-j : j \notin Q\}$. Với $p \equiv 7 \pmod 8$, ta có $-N = Q$, nên tập này là $Q \cup \{0\}$. Khi đó $C$ là tổng của $C^{\perp}$ và không gian sinh bởi $11 \dots 1$. Hãy tính tích vô hướng của các từ mở rộng, và so sánh số chiều.
2. Các từ dịch vòng của lũy đẳng sinh sinh ra $C$. Theo @alg:cycc-qr, lũy đẳng sinh có trọng số $(p - 1)/2$, nên mỗi từ dịch vòng mở rộng có trọng số $(p + 1)/2$, một bội của 4. Hãy dùng @prop:lcod-even-weights. Với $p = 47$, cận căn bậc hai cho $d \ge 8$, và $11$ là số đầu tiên từ đó trở đi đồng dư với 3 modulo 4.
3. Ở đây $-1 \in Q$, nên tập xác định của $C^{\perp}$ là $N \cup \{0\}$.
:::

::: solution exr:cycc-qr-weights
Phép thử `TestResidueWeights` in ra các số này. Các giá trị khác không cho đến nửa đầu là

| $p$ | các $A_w$ khác không với $0 < w \le (p + 1)/2$ |
| --- | --- |
| 7 | $A_3 = A_4 = 7$ |
| 17 | $A_5 = 34$, $A_6 = A_7 = 68$, $A_8 = A_9 = 85$ |
| 23 | $A_7 = 253$, $A_8 = 506$, $A_{11} = A_{12} = 1288$ |
| 31 | $A_7 = 155$, $A_8 = 465$, $A_{11} = 5208$, $A_{12} = 8680$, $A_{15} = A_{16} = 18259$ |

Phần bù của một từ mã là một từ mã, nên $A_{p-w} = A_w$. Giá trị $w$ đầu tiên trên mỗi hàng là khoảng cách tối thiểu.

Mã mở rộng có $A_{2i-1} + A_{2i}$ từ trọng số $2i$, và $A_{2i-1}$ từ trong số đó có chữ số 1 tại $\infty$. Các tự đẳng cấu chuyển $\infty$ tới mọi vị trí, nên với mỗi vị trí trong $p + 1$ vị trí, số từ như vậy có chữ số 1 tại đó là như nhau. Đếm các chữ số 1 theo hai cách, ta được $(p + 1) A_{2i-1} = 2i (A_{2i-1} + A_{2i})$.
:::

::: solution exr:cycc-lean-factor
```lean
import Mathlib.Algebra.CharP.Two
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination

open Polynomial

/-- The factorization of x ^ 7 - 1 over the field with two elements. -/
example : (X ^ 7 - 1 : (ZMod 2)[X]) = (X + 1) * (X ^ 3 + X + 1) * (X ^ 3 + X ^ 2 + 1) := by
  have h : (2 : (ZMod 2)[X]) = 0 := by
    have h2 : (2 : ZMod 2) = 0 := rfl
    rw [show (2 : (ZMod 2)[X]) = C 2 from rfl, h2, C_0]
  linear_combination (-(X ^ 6 + X ^ 5 + 2 * X ^ 4 + 2 * X ^ 3 + X ^ 2 + X + 1)) * h
```

Trên các số nguyên, tích bằng $x^7 + 2x^6 + 2x^5 + 4x^4 + 4x^3 + 2x^2 + 2x + 1$. Nó khác $x^7 - 1$ đúng bằng hai lần đa thức ở dòng cuối.
:::
