---
title: "Phép lũy thừa là Diophantus"
source: content/F5-computability/13-hilberts-tenth-problem/04-mrdp-exponential.md
source_hash: "bffc18c2"
translator: agent
reviewed_by: ""
---

Một đa thức có bậc cố định, nên nó tăng nhiều nhất như một lũy thừa cố định của các đầu vào. Quan hệ $m = n^k$ tăng nhanh hơn mọi lũy thừa như vậy, và dù thế các dãy Pell vẫn cho phép một hệ đa thức biểu diễn nó.

::: definition def:mrdp-exponential-diophantine (Quan hệ Diophantus mũ)
Một **quan hệ Diophantus mũ** là một quan hệ $R \subseteq \mathbb{N}^n$ có dạng $R(a) \iff \exists x_1 \cdots \exists x_k \, E(a, x) = F(a, x)$, trong đó $E$ và $F$ được dựng từ các biến và các hằng trong $\mathbb{N}$ bằng $+$, $\cdot$ và $u^v$.
:::

::: lean def:mrdp-exponential-diophantine
:::

Mỗi quan hệ Diophantus đều là Diophantus mũ. Định lý tiếp theo cho chiều ngược lại: thay mỗi hạng thức con $u^v$, bắt đầu từ trong cùng, bằng một ẩn mới $w$ với $w = u^v$, rồi dùng @prop:mrdp-closure.

::: theorem thm:mrdp-exponential (Phép lũy thừa là Diophantus)
Quan hệ $\{ (a, k, y) : a \ge 2, \, k \ge 1, \, y = y_k(a) \}$ và quan hệ $\{ (m, n, k) : m = n^k \}$ là Diophantus. Do đó mọi quan hệ Diophantus mũ đều là Diophantus.
:::

::: proof
Bước 1. Mọi ẩn đều chạy trên $\mathbb{N}$, và $d = a^2 - 1$. Ta chứng tỏ rằng với $a \ge 2$ và $k \ge 1$, $y = y_k(a)$ đúng khi có các ẩn thỏa mãn
$$ \begin{gathered} x^2 - d y^2 = 1 , \quad u^2 - d v^2 = 1 , \quad s^2 - (b^2 - 1) t^2 = 1 , \quad v = (r + 1) y^2 , \\ b = 1 + 4 p y = a + q u , \quad s = x + c u , \quad t = k + 4 w y , \quad y = k + e . \end{gathered} $$
Đánh số các phương trình theo thứ tự từ (1) đến (8). Các ràng buộc $a \ge 2$ và $k \ge 1$ là $a = g + 2$ và $k = h + 1$.

Giả sử các phương trình đều đúng. Theo @thm:mrdp-pell-solutions, $(x, y) = (x_i, y_i)$, $(u, v) = (x_n, y_n)$ và $(s, t) = (x_j(b), y_j(b))$ với $i, n, j$ nào đó, trong đó $x_i$ là viết tắt của $x_i(a)$; (5) cho $b \ge a \ge 2$. Theo (8), $y \ge 1$, nên $i \ge 1$. Theo (4), $y_i^2 \mid y_n$ và $v > 0$, nên $n \ge 1$, và phần 4 của @prop:mrdp-congruences cho $y \mid n$. Do đó $i \le y_i \le n$. Theo (5) và phần 1, $t \equiv j \pmod{4y}$, nên $j \equiv k \pmod{4y}$ theo (7). Theo (5) và phần 2, $s \equiv x_j \pmod u$, nên $x_j \equiv x_i \pmod{x_n}$ theo (6). Gọi $j'$ là số dư của $j$ theo môđun $4n$. Khi đó $x_{j'} \equiv x_j$ theo phần 5, và @prop:mrdp-step-down cho $j' = i$ hoặc $j' = 4n - i$. Vì $4y \mid 4n$, ta có $k \equiv \pm i \pmod{4y}$. Vì $1 \le i \le y$ và $1 \le k \le y$, $k \equiv -i$ là không thể, và $k \equiv i$ buộc $k = i$. Vậy $y = y_k(a)$.

Ngược lại, cho $y = y_k(a)$ và $x = x_k(a)$. Lấy $N = 2ky$, $u = x_N$ và $v = y_N$. Đồng dư thức $y_{kl} \equiv l \, x_k^{l - 1} y_k \pmod{y_k^3}$ từ chứng minh của phần 4, với $l = 2y$, cho $y^2 \mid v$, và $v \ge 1$, từ đó có $r$. Bây giờ $v$ chẵn theo phần 1, nên $u^2 = 1 + d v^2$ lẻ, và $\gcd(u, y) = 1$ vì $y \mid v$ và $\gcd(u, v) = 1$. Theo định lý phần dư Trung Hoa có $b \ge a$ với $b \equiv 1 \pmod{4y}$ và $b \equiv a \pmod u$, từ đó có $p$ và $q$. Đặt $s = x_k(b)$ và $t = y_k(b)$. Khi đó $t \equiv k \pmod{4y}$ theo phần 1, và $t \ge k$, từ đó có $w$. Ngoài ra $s \equiv x \pmod u$ theo phần 2, và $s \ge x$ vì $x_k(a)$ tăng theo $a$, từ đó có $c$. Cuối cùng $e = y - k \ge 0$.

Bước 2. Cho $n, k \ge 1$, đặt $z = y_{k + 1}(n + 1)$, $a = z + n^2 + 1$ và $M = 2an - n^2 - 1$. Khi đó $n^k < (2n + 1)^k \le z < M$, theo cận $(2a - 1)^k \le y_{k + 1}(a)$ với cơ sở $n + 1$. Phần 3 của @prop:mrdp-congruences với $m = n \le a$ cho $x_k(a) - y_k(a)(a - n) \equiv n^k \pmod M$. Vậy $m = n^k$ đúng khi có $z, a, M, x, y, f, g, h$ với $z = y_{k + 1}(n + 1)$, $a = z + n^2 + 1$, $M = 2an - n^2 - 1$, $x = x_k(a)$, $y = y_k(a)$ và
$$ x + y n + M f = m + y a + M g , \qquad m + h + 1 = M . $$
Phương trình thứ hai nói rằng $m < M$, và phương trình thứ nhất nói rằng $m \equiv x - y(a - n) \pmod M$, điều này xác định duy nhất $m$. Các quan hệ $z = y_{k + 1}(n + 1)$ và $y = y_k(a)$ là Diophantus theo Bước 1, và $x = x_k(a)$ thêm vào phương trình $x^2 - d y^2 = 1$. Các trường hợp $n = 0$ hoặc $k = 0$ là $m = 1$ nếu $k = 0$, và $m = 0$ nếu $n = 0 < k$. Gộp mọi trường hợp lại nhờ @prop:mrdp-closure.
:::

::: lean thm:mrdp-exponential
:::

Các nhân chứng rất lớn. Với $a = 2$ và $k = 2$, `PellWitness` cho $y = 4$, $N = 16$, $u = 708158977$, $b = 10622384657$, và $s$ có $21$ chữ số. Với $2^3$, `PowWitness` cho $z = 204$, $a = 209$, $M = 831$, $x = 36516689$, $y = 174723$, $f = 0$, $g = 420$ và $h = 822$.

## Hệ số nhị thức, giai thừa và tích

::: proposition prop:mrdp-binomial (Hệ số nhị thức, giai thừa, tích) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Các quan hệ sau là Diophantus: $m = \binom{n}{k}$; $m = x!$; $m = \prod_{k = 1}^{y} (a + b k)$ với $b \ge 1$; và $a \preceq b$, nghĩa là mỗi chữ số nhị phân $1$ của $a$ cũng là một chữ số $1$ của $b$.
:::

::: proof
Hệ số nhị thức. Đặt $u = 2^n + 1$. Khi đó $(u + 1)^n = \sum_i \binom{n}{i} u^i$, và mỗi $\binom{n}{i} \le 2^n < u$, nên $\binom{n}{k}$ là chữ số ở vị trí $k$ của $(u + 1)^n$ trong cơ số $u$. Vậy $m = \binom{n}{k}$ đúng khi $u = 2^n + 1$, $(u + 1)^n = w u^{k + 1} + m u^k + v$, $v < u^k$ và $m < u$ với $u, v, w$ nào đó. Đây là điều kiện Diophantus mũ, nên là Diophantus theo @thm:mrdp-exponential.

Giai thừa. Cho $r > (2x)^{x + 1}$. Khi đó
$$ \frac{r^x}{\binom{r}{x}} = \frac{x!}{\prod_{i < x} (1 - i / r)} \le \frac{x!}{1 - x^2 / r} = x! + \frac{x! \, x^2}{r - x^2} < x! + 1 , $$
nhờ $\prod_{i < x} (1 - i/r) \ge 1 - x^2 / r$ và $x! \, x^2 + x^2 < (2x)^{x + 1}$ với $x \ge 1$. Vậy $x! = \lfloor r^x / \binom{r}{x} \rfloor$, tức là $m \binom{r}{x} \le r^x < (m + 1) \binom{r}{x}$ với $r = (2x)^{x + 1} + 1$. Điều này cũng đúng với $x = 0$.

Tích. Đặt $M = b (a + b y)^y + 1$, khi đó $\gcd(b, M) = 1$ và có $q$ với $b q \equiv a \pmod M$. Khi đó
$$ b^y \, y! \binom{q + y}{y} = \prod_{k = 1}^{y} (b q + b k) \equiv \prod_{k = 1}^{y} (a + b k) \pmod M , $$
và tích này nhỏ hơn $M$. Vậy nó là số dư của $b^y y! \binom{q + y}{y}$ theo môđun $M$, một điều kiện Diophantus theo hai phần đầu.

Phép che bit. Quan hệ $a \preceq b$ ở đây không phải là công thức $x \preceq y$ của Chương 9, vốn nói rằng $x \le y$. Định lý Lucas nói rằng $\binom{b}{a} \equiv \prod_i \binom{b_i}{a_i} \pmod 2$, trong đó $a_i$ và $b_i$ là các chữ số nhị phân [@lucas1878]. Nó suy ra từ $(1 + X)^b \equiv \prod_i (1 + X^{2^i})^{b_i} \pmod 2$, vì $(1 + X)^2 \equiv 1 + X^2$. Thừa số $\binom{0}{1}$ bằng $0$ và các thừa số khác bằng $1$, nên $a \preceq b$ đúng khi $\binom{b}{a}$ lẻ, tức là $\binom{b}{a} = 2w + 1$ với $w$ nào đó.
:::

Gói Go kiểm tra ba công thức đối chiếu với phép tính trực tiếp với $n \le 20$, $x \le 12$ và $a, b, y \le 6$, và kiểm tra $a \preceq b$ đối chiếu với phép thử theo từng bit với $a, b \le 64$.

::: check chk:mrdp-exponential
1. Trong Bước 1, phương trình nào buộc $j \equiv k \pmod{4y}$, và phương trình nào buộc $x_j \equiv x_i \pmod u$?
2. $5 \preceq 13$ có đúng không? Hãy tính $\binom{13}{5} \bmod 2$.
3. Vì sao mẹo hệ số nhị thức cần $u > 2^n$?
:::
