---
title: "Lời giải"
source: content/F5-computability/13-hilberts-tenth-problem/solutions.md
source_hash: "f93f096e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mrdp-problem
1. $a = 2x$ và $a = 3x + 1$.
2. $a \ne b$ khi và chỉ khi $(a - b)^2 = x + 1$ với một $x$ nào đó.
3. Với $x_1$ thay cho $x_1 + 2$, giá trị $x_1 = 1$ sẽ cho $a = x_2 + 2$, tức là mọi số từ $2$ trở đi, kể cả các số nguyên tố.
:::

::: answer chk:mrdp-goal
1. Không. $K$ là c.e., nên là Diophantus theo @thm:mrdp-mrdp, nhưng $\overline{K}$ không là c.e. (@prop:cenum-k-ce), nên nó không là Diophantus theo @thm:mrdp-ce.
2. Nếu không có nó, giá trị dương duy nhất của $1 - p^2$ là $1$. Thừa số $a$ làm cho giá trị bằng $a$ ở những chỗ $p(a, x) = 0$.
3. Một phương pháp trên $\mathbb{Z}$ sẽ cho một phương pháp trên $\mathbb{N}$ nhờ phép thế bốn bình phương của @sec:mrdp-problem, mà trên $\mathbb{N}$ thì không có phương pháp nào.
:::

::: answer chk:mrdp-pell
1. $x_3(3) = 99$ và $y_3(3) = 35$, và $99^2 - 8 \cdot 35^2 = 9801 - 9800 = 1$.
2. Theo phần 1 với $a - 1 = 4$, $y_{10}(5) \equiv 10 \equiv 2 \pmod 4$.
3. Với $i = 0$ nó sai: với $a = 2$ và $n = 1$, $x_0 \equiv x_2 \pmod{x_1}$, và $2$ không bằng $0$ cũng không bằng $4$.
:::

::: answer chk:mrdp-exponential
1. Phương trình (7), với $t \equiv j \pmod{4y}$ suy từ $b \equiv 1 \pmod{4y}$ trong (5). Phương trình (6), với $s \equiv x_j \pmod u$ suy từ $b \equiv a \pmod u$ trong (5).
2. Có: $5 = 101_2$ và $13 = 1101_2$. Thật vậy $\binom{13}{5} = 1287$ là số lẻ.
3. Các chữ số $\binom{n}{i}$ phải nhỏ hơn cơ số, nếu không các phép nhớ sẽ trộn chúng lẫn nhau, và chúng có thể lớn tới $2^n$.
:::

::: answer chk:mrdp-bounded
1. Mọi số nguyên tố $p \le Q$ đều chia hết $Q! = t$, và không số nguyên tố nào chia hết cả $t$ lẫn $1 + kt$.
2. $288 = 15 \cdot 19 + 3$.
3. Chứng minh cần một $Q$ duy nhất lớn hơn $u$ và chặn $|P|$ tại mọi nhân chứng, để các số dư modulo mỗi $p > Q$ là các nhân chứng $x_i \le u$. Không có $u$ thì không có $Q$ như vậy. Sau đó @cor:mrdp-bounded bỏ chặn này bằng cách biến $u$ thành một ẩn.
:::

::: answer chk:mrdp-theorem
1. Trường hợp $\forall z < t \, \psi$, thông qua @cor:mrdp-bounded.
2. $L_1$ có các chữ số $1, 0, 0, 1, 0, 0, 1, 0$ và $M_1$ có $1, 0, 0, 1, 0, 0, 0, 0$.
3. Một thanh ghi mà không lệnh nào thay đổi thì chứa $0$ trong suốt lần chạy, nên $\mathrm{dec}(z, n + 1)$ luôn nhảy tới $n + 1$.
:::

## Bài tập

::: solution exr:mrdp-odd-composites
$a = (2x + 3)(2y + 3)$: cả hai thừa số đều lẻ và ít nhất bằng $3$, và mọi hợp số lẻ đều có một phân tích như vậy.
:::

::: solution exr:mrdp-order
$x \le y$ là $\exists w \, (x + w = y)$. Khi đó $z = \max(x, y)$ là $(z = x \wedge y \le x) \vee (z = y \wedge x \le y)$, và $\min$ cũng vậy với $\le$ đảo chiều. Hãy dùng @prop:mrdp-closure.
:::

::: solution exr:mrdp-descent
Bước hạ là $(x, y) \mapsto (2x - 3y, 2y - x)$. Nó cho $(26, 15)$, $(7, 4)$, $(2, 1)$, $(1, 0)$, bốn bước, nên $(97, 56) = (x_4(2), y_4(2))$.
:::

::: solution exr:mrdp-coprime
Với $a, b \ge 1$, $\gcd(a, b) = 1$ khi và chỉ khi $a x = b y + 1$ với các $x, y \in \mathbb{N}$ nào đó. Nếu $\gcd(a, b) = 1$, lấy $x \ge 1$ với $a x \equiv 1 \pmod b$. Ngược lại, một ước chung thì chia hết $1$. Vì $\gcd(a, 0) = a$, tập đó là $\{ (a, b) : \exists x \, \exists y \, a x = b y + 1 \} \cup \{ (0, 1) \}$, và phương trình bao gồm cả $(1, 0)$.
:::

::: solution exr:mrdp-not-divides
$x \nmid y$ khi và chỉ khi $x = 0$ và $y \ge 1$, hoặc $y = q x + r$ với $1 \le r < x$. Cả hai phần đều là Diophantus, với $r = s + 1$ và $r + w + 1 = x$, và hợp của chúng cũng vậy.
:::

::: solution exr:mrdp-double
Với $m = n$, $x_{2n} = x_n^2 + d y_n^2 = 2 x_n^2 - 1$, do $d y_n^2 = x_n^2 - 1$, và $y_{2n} = 2 x_n y_n$. Vậy $x_6(2) = 2 \cdot 676 - 1 = 1351$ và $y_6(2) = 2 \cdot 26 \cdot 15 = 780$.
:::

::: solution exr:mrdp-mod-a
Quy nạp theo $n$ với $x_{n + 1} = 2a x_n - x_{n - 1}$. Modulo $a - 1$, ta có $2a \equiv 2$ và $x_0 = 1$, $x_1 = a \equiv 1$, và $2 - 1 = 1$. Modulo $a + 1$, ta có $2a \equiv -2$ và $x_1 = a \equiv -1$, và $-2 (-1)^n - (-1)^{n - 1} = (-1)^{n + 1}$.
:::

::: solution exr:mrdp-power-two
$a$ không là lũy thừa của $2$ khi và chỉ khi $a = 0$ hoặc $a$ có một ước lẻ ít nhất bằng $3$. Vậy tập đó là $\{ 0 \} \cup \{ (2x + 3)(y + 1) : x, y \in \mathbb{N} \}$, hợp của hai tập Diophantus. Các lũy thừa của $2$ là $\{ a : \exists k \, a = 2^k \}$, là Diophantus theo @thm:mrdp-exponential và @prop:mrdp-closure.
:::

::: solution exr:mrdp-primes-bounded
$p$ là số nguyên tố khi và chỉ khi $p \ge 2$ và $\forall k \le p \, (k \le 1 \vee k = p \vee k \nmid p)$. Quan hệ trong ngoặc là Diophantus theo @exr:mrdp-not-divides và @prop:mrdp-closure, nên @cor:mrdp-bounded với $y = p$ làm cho toàn bộ quan hệ là Diophantus.
:::

::: solution exr:mrdp-register-small
Lần chạy là $(1; 0, 3)$, $(2; 0, 2)$, nên $s = 1$. Ta cần $B/2 > 2$ và $B/2 > 3 + 1$, nên $K = 4$ và $B = 16$. Khi đó $I = 17$, $R_1 = 3 + 2 \cdot 16 = 35$, $Z_1 = 17$, $L_1 = 1$, $L_2 = 16$, $M_1 = 1$ và $X_1 = 16$. Điều kiện (9) cho $R_1$ là $35 + 16 = 51 \equiv 3 + 16 \cdot 35 = 563 \pmod{256}$, và nó đúng. Phép kiểm thử `TestRegisterSmall` kiểm tra các số này.
:::

::: solution exr:mrdp-pell-units
Nếu $y \ge 1$ thì $x^2 = 1 + d y^2 \ge a^2$, nên $x + y \sqrt{d} \ge \varepsilon$. Đặt $\alpha = x + y \sqrt{d} \ge 1$, và chọn $n$ với $\varepsilon^n \le \alpha < \varepsilon^{n + 1}$. Khi đó $\beta = \alpha (a - \sqrt{d})^n = r + s \sqrt{d}$ với các số nguyên $r, s$, $r^2 - d s^2 = 1$ và $1 \le \beta < \varepsilon$. Nghịch đảo $r - s \sqrt{d}$ của nó nằm trong $(0, 1]$, nên $r > 0$ và $s \ge 0$. Theo phần đầu, $(r, s) = (1, 0)$, nên $\alpha = \varepsilon^n$.
:::

::: solution exr:mrdp-gcd-y
Nếu $m = 0$ hoặc $n = 0$ thì khẳng định là hiển nhiên, vì $y_0 = 0$. Đặt $g = \gcd(m, n)$. Theo phần 4 của @prop:mrdp-congruences, $y_g$ chia hết $y_m$ và $y_n$. Ngược lại, viết $u m = v n + g$ với $u, v \in \mathbb{N}$. Khi đó $y_{um} = x_g y_{vn} + x_{vn} y_g$. Một ước chung $c$ của $y_m$ và $y_n$ chia hết $y_{um}$ và $y_{vn}$, do đó chia hết $x_{vn} y_g$. Vì $\gcd(x_{vn}, y_{vn}) = 1$, ta có $c \mid y_g$.
:::

::: solution exr:mrdp-infinitely-many
Cho $p(x_1, \dots, x_k)$, xem nó là một đa thức theo $x_1, \dots, x_k, z$ trong đó $z$ không xuất hiện. Đa thức này có vô số không điểm trong $\mathbb{N}^{k + 1}$ khi và chỉ khi $p$ có một không điểm trong $\mathbb{N}^k$. Vậy một thuật toán cho câu hỏi mới sẽ giải được bài toán của Hilbert, trái với @thm:mrdp-tenth.
:::

::: solution exr:mrdp-positive
$p(x_1, \dots, x_k) = 0$ có nghiệm trong $\mathbb{N}$ khi và chỉ khi $p(x_1 - 1, \dots, x_k - 1) = 0$ có nghiệm trong các số nguyên dương. Một thuật toán cho các số nguyên dương sẽ giải được bài toán trên $\mathbb{N}$, trái với @thm:mrdp-tenth.
:::

::: solution exr:mrdp-matiyasevich1970
Đẳng thức đúng tại $n = 0$, và giá trị tại $n + 1$ là $F_{n + 2} F_n - F_{n + 1}^2$, bằng đối của giá trị tại $n$. Với các nghiệm, ta quy nạp theo $y$. Nếu $y \le 1$, chúng là $(0, 1)$ và $(1, 1)$. Nếu $y \ge 2$ thì $1 \le x < y$, và $y > 2x$ sẽ cho $y(y - x) - x^2 > x^2 \ge 1$. Vậy $(y - x, x)$ là một nghiệm với $y - x \le x < y$, bằng $(F_n, F_{n + 1})$, và $(x, y) = (F_{n + 1}, F_{n + 2})$.

Với $Q = \left(\begin{smallmatrix} 1 & 1 \\ 1 & 0 \end{smallmatrix}\right)$, ta có $Q^n = F_n Q + F_{n - 1} \mathrm{Id}$, nên $Q^{nl} \equiv F_{n - 1}^l \mathrm{Id} + l F_{n - 1}^{l - 1} F_n Q \pmod{F_n^2}$ và $F_{nl} \equiv l F_{n - 1}^{l - 1} F_n$. Như trong phần 4 của @prop:mrdp-congruences, $F_n \mid F_m$ cho $m = nl$ với $n \ge 3$. Viết $m = qn + r$ với $0 \le r < n$. Nếu $q \ge 1$, công thức cộng $F_{i + j} = F_i F_{j + 1} + F_{i - 1} F_j$ cho $F_m = F_{qn} F_{r + 1} + F_{qn - 1} F_r$. Ở đây $F_n \mid F_{qn}$, và $\gcd(F_{qn}, F_{qn - 1}) = 1$ theo đẳng thức trên, nên $F_n \mid F_r$. Điều này cũng đúng với $q = 0$, và $F_r < F_n$ buộc $r = 0$. Khi đó $F_n^2 \mid F_m$ cho $F_n \mid l F_{n - 1}^{l - 1}$, nên $F_n \mid l$.
:::

::: solution exr:mrdp-davis1973
Nếu $p = rs$ với $1 < r < p$ thì $r \mid (p - 1)!$. Nếu $p$ là số nguyên tố, không thừa số nào của $(p - 1)!$ chia hết cho $p$. Vậy $p$ là số nguyên tố khi và chỉ khi $p \ge 2$, $m = (p - 1)!$ và $\gcd(m, p) = 1$, là Diophantus theo @prop:mrdp-binomial và @exr:mrdp-coprime. Các số nguyên tố sinh đôi là các $p$ mà $p$ và $p + 2$ đều là số nguyên tố, một phép hội. Việc tập này có vô hạn hay không là một mệnh đề dạng $\forall n \, \exists p > n$, không phải một câu hỏi về tính giải được, và theo @exr:mrdp-infinitely-many không có phương pháp chung nào quyết định được các câu hỏi như vậy.
:::

::: solution exr:mrdp-compute
1. `CheckPell` không tìm thấy lỗi nào. Nó kiểm tra phương trình, các chặn, các công thức cộng và các phần 1, 3 và 4 của @prop:mrdp-congruences cho mọi chỉ số tới $50$, và phần 5 cùng @prop:mrdp-step-down modulo $x_m$ với $m \le 12$.
2. `Check` đạt với mọi đầu vào chẵn, và $s = 3x/2 + 1$: mỗi hai lần giảm tốn ba bước, và lần kiểm tra cuối ở dòng 1 tốn một bước.
3. Điều kiện (9) cho $R_1$ không thỏa, vì các chữ số không còn đi theo lần chạy.
:::

::: solution exr:mrdp-lean
```lean
import Mathlib.NumberTheory.PellMatiyasevic

example : (26 : ℤ) ^ 2 - 3 * 15 ^ 2 = 1 := by norm_num

example (n : ℕ) :
    Pell.xn (by norm_num : 1 < 2) n * Pell.xn (by norm_num : 1 < 2) n
      - 3 * Pell.yn (by norm_num : 1 < 2) n * Pell.yn (by norm_num : 1 < 2) n = 1 :=
  Pell.pell_eq (by norm_num : 1 < 2) n
```

Trong Mathlib, `Pell.pell_eq` phát biểu $x_n^2 - (a \cdot a - 1) y_n^2 = 1$ trong $\mathbb{N}$, và với $a = 2$ thừa số $2 \cdot 2 - 1$ rút gọn về $3$ bằng tính toán. Đây là đẳng thức của @def:mrdp-pell-sequence, và $(26, 15)$ là cặp với $n = 3$.
:::
