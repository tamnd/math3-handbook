---
title: Hàm giải tích
source: content/N5-complex-analysis/02-complex-power-series/08-cps-analytic.md
source_hash: "958e8534"
translator: agent
reviewed_by: ""
---

N1 gọi một hàm thực là [[analytic-function|giải tích]] tại một điểm khi nó là tổng của một chuỗi lũy thừa gần điểm đó (@def:analytic-at). Cùng định nghĩa đó cho một biến phức cho ta lớp hàm mà phần còn lại của tập sách này nghiên cứu.

::: definition def:cps-analytic (Hàm giải tích)
Cho $U \subseteq \mathbb{C}$ là tập mở. Một hàm $f : U \to \mathbb{C}$ là **giải tích** tại $c \in U$ khi có $r > 0$ và các số phức $a_n$ với
$$ f(z) = \sum_{n=0}^{\infty} a_n (z - c)^n \qquad \text{với } |z - c| < r . $$
Nó là một **hàm giải tích biến phức** trên $U$ khi nó giải tích tại mỗi điểm của $U$.
:::

::: lean def:cps-analytic
:::

Theo @prop:cps-coefficients, các hệ số tại $c$ là $a_n = f^{(n)}(c)/n!$, nên chuỗi tại mỗi điểm là chuỗi Taylor của $f$ tại đó.

## Dời tâm

Chứng minh của định lý tiếp theo khai triển mỗi lũy thừa $(z - c)^n$ quanh tâm mới và cộng các số hạng theo một thứ tự khác.

::: lemma lem:cps-double-series (Chuỗi kép)
Cho $u_{n,k}$ là các số phức với $n, k \ge 0$ thỏa $\sum_n \sum_k |u_{n,k}| < \infty$. Khi đó mọi tổng bên trong dưới đây hội tụ tuyệt đối, và
$$ \sum_{n=0}^{\infty} \sum_{k=0}^{\infty} u_{n,k} = \sum_{k=0}^{\infty} \sum_{n=0}^{\infty} u_{n,k} . $$
:::

::: proof
Với các số hạng $|u_{n,k}| \ge 0$, mỗi tổng lặp bằng cận trên đúng $S$ của các tổng hữu hạn $\sum_{(n,k) \in F} |u_{n,k}|$ trên các tập hữu hạn $F$. Gọi $A$ và $B$ là vế trái và vế phải, và cho $\varepsilon > 0$. Chọn một tập hữu hạn $F$ với $\sum_{F} |u_{n,k}| > S - \varepsilon$. Khi đó $A - \sum_F u_{n,k}$ là tổng lặp của các số hạng ở ngoài $F$, nên môđun của nó không quá $S - \sum_F |u_{n,k}| < \varepsilon$. Điều tương tự đúng với $B$, nên $|A - B| < 2\varepsilon$, và $A = B$.
:::

::: lean lem:cps-double-series
:::

::: theorem thm:cps-recentering (Chuỗi lũy thừa là giải tích trong đĩa của nó)
Cho $f(z) = \sum_{n=0}^{\infty} a_n (z - c)^n$ có bán kính $R > 0$, và cho $|b - c| = r < R$. Khi đó
$$ f(z) = \sum_{k=0}^{\infty} b_k (z - b)^k \quad \text{với } |z - b| < R - r , \qquad b_k = \sum_{n=k}^{\infty} \binom{n}{k} a_n (b - c)^{n-k} = \frac{f^{(k)}(b)}{k!} . $$ {#eq:cps-recentering}
Vậy $f$ giải tích trên đĩa hội tụ của nó.
:::

::: proof
Cho $|z - b| = s < R - r$. Công thức nhị thức cho
$$ a_n (z - c)^n = a_n \big( (z - b) + (b - c) \big)^n = \sum_{k=0}^{n} \binom{n}{k} a_n (b - c)^{n-k} (z - b)^k . $$
Đặt $u_{n,k} = \binom{n}{k} a_n (b - c)^{n-k} (z - b)^k$ với $k \le n$ và $u_{n,k} = 0$ với $k > n$. Khi đó
$$ \sum_n \sum_k |u_{n,k}| = \sum_n |a_n| (r + s)^n < \infty , $$
vì $r + s < R$ và chuỗi hội tụ tuyệt đối bên trong đĩa của nó (@thm:cps-cauchy-hadamard). Theo @lem:cps-double-series ta có thể cộng theo $n$ trước, và điều đó cho $f(z) = \sum_k b_k (z - b)^k$. Chuỗi của $b_k$ hội tụ tuyệt đối, vì nó là một phần của chuỗi kép. Chuỗi mới có bán kính ít nhất $R - r$, nên @prop:cps-coefficients cho $b_k = f^{(k)}(b)/k!$.
:::

::: lean thm:cps-recentering
:::

Bán kính thực sự quanh $b$ có thể lớn hơn $R - r$. @fig:cps-recentering cho thấy trường hợp $f(z) = 1/(1 - z)$, với $c = 0$, $R = 1$ và $b = -1/2$. Ở đây
$$ \frac{1}{1 - z} = \frac{1}{\frac32 - (z + \frac12)} = \sum_{k=0}^{\infty} \left( \frac23 \right)^{k+1} \left( z + \frac12 \right)^k , $$
với bán kính $3/2$, trong khi định lý chỉ hứa hẹn $1/2$.

::: figure fig:cps-recentering {fig=n5-cps-recentering width=0.65}
Đĩa hội tụ $|z| < 1$ của $\sum z^n = 1/(1 - z)$, đĩa $|z + \frac12| < \frac12$ mà @thm:cps-recentering hứa hẹn quanh $b = -\frac12$, và đĩa thực sự $|z + \frac12| < \frac32$ của chuỗi quanh $b$. Đường tròn đơn vị và đường tròn lớn đi qua cực điểm $1$, và đường tròn nhỏ tiếp xúc với đường tròn đơn vị tại $-1$.
:::

## Tổng, tích và thương

::: proposition prop:cps-analytic-operations (Các phép toán trên hàm giải tích)
Cho $f$ và $g$ giải tích tại $c$. Khi đó $f + g$ và $f g$ giải tích tại $c$. Nếu $g(c) \ne 0$ thì $1/g$ và $f/g$ giải tích tại $c$.
:::

::: proof
Lấy các chuỗi của $f$ và $g$ trên một đĩa chung $|z - c| < r$. Tổng của chúng là một chuỗi của $f + g$, và tích Cauchy của chúng là một chuỗi của $f g$ (@thm:cauchy-product).

Với thương, cho $g(z) = \sum b_n (z - c)^n$ với $b_0 = g(c) \ne 0$, và viết $g = b_0 (1 - u)$, $u(z) = -\sum_{n \ge 1} (b_n / b_0) (z - c)^n$. Đặt $v(t) = \sum_{n \ge 1} |b_n / b_0| t^n$, và chọn $\rho > 0$ với $v(\rho) < 1$. Với $|z - c| < \rho$ ta có $|u(z)| < 1$, và
$$ \frac{1}{g(z)} = \frac{1}{b_0} \sum_{m=0}^{\infty} u(z)^m . $$
Mỗi $u^m$ là một chuỗi lũy thừa có các hệ số với môđun không quá môđun các hệ số của $v^m$. Vì $\sum_m v(|z - c|)^m < \infty$, @lem:cps-double-series cho phép ta gom các lũy thừa của $z - c$, và điều đó cho một chuỗi lũy thừa của $1/g$. Khi đó $f/g = f \cdot (1/g)$.
:::

::: lean prop:cps-analytic-operations
:::

Vậy các hàm hữu tỉ giải tích ở nơi mẫu số khác $0$, và $e^z$, $\sin z$ và $\cos z$ giải tích trên $\mathbb{C}$ theo @thm:cps-recentering.

::: example ex:cps-log-analytic (Lôgarit chính là giải tích)
Cho $c$ nằm trong mặt phẳng có vết cắt $\mathbb{C}^-$. Với $|z - c| < |c|$, đặt
$$ F(z) = \operatorname{Log} c + \sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{n c^n} (z - c)^n . $$
Theo @thm:cps-holomorphic và chuỗi hình học, $F'(z) = 1/z$. Gọi $D$ là đĩa tâm $c$ có bán kính bằng khoảng cách từ $c$ tới vết cắt $(-\infty, 0]$. Đĩa này lồi và nằm trong $\mathbb{C}^-$. Trên $D$, hàm $F - \operatorname{Log}$ có đạo hàm $0$ và triệt tiêu tại $c$, nên $F = \operatorname{Log}$ trên $D$ (@thm:hol-zero-derivative). Vậy $\operatorname{Log}$ giải tích trên mặt phẳng có vết cắt.
:::

::: corollary cor:cps-analytic-holomorphic (Hàm giải tích là hàm chỉnh hình)
Một hàm giải tích trên một tập mở $U$ thì chỉnh hình trên $U$, và mọi đạo hàm của nó đều giải tích trên $U$. Tại mỗi $c \in U$, chuỗi lũy thừa của nó là chuỗi Taylor $\sum_n f^{(n)}(c) (z - c)^n / n!$ của nó.
:::

::: proof
Theo @thm:cps-holomorphic, $f$ khả vi phức tại mỗi $c \in U$, và $f'$ là chuỗi đạo hàm gần $c$, lại là một chuỗi lũy thừa quanh $c$. Quy nạp và @prop:cps-coefficients cho phần còn lại.
:::

::: lean cor:cps-analytic-holomorphic
:::

Chương 4 chứng minh điều ngược lại. Trên đường thẳng thực, điều ngược lại không đúng (@pit:cps-real-series).

::: check chk:cps-analytic
1. Khai triển $1/(1 - z)$ quanh $b = i$ và tìm bán kính của chuỗi mới.
2. Dùng @eq:cps-recentering để tìm chuỗi của $e^z$ quanh một điểm $b$.
3. Hàm $1/(1 + z^2)$ có giải tích trên $\mathbb{C} \setminus \{i, -i\}$ không? Vì sao?
:::
