---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/06-mobius-functions-of-lattices/solutions.md
source_hash: "c70b16c2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mfl-opening

1. Hệ thức truy hồi cho $\mu(\hat{0}, \hat{1}) = -(1 - 1 - 1 - 1) = 2$. Với $a = 12$, các phân hoạch $x < \hat{1}$ thỏa mãn $x \vee a = \hat{1}$ là $13$ và $23$, nên $\mu(\hat{0}, \hat{1}) = -(-1 - 1) = 2$.
2. Các phân hoạch đó là bốn cặp $13$, $14$, $23$, $24$, bốn bộ ba $123$, $124$, $134$, $234$, hai phân hoạch $13|24$ và $14|23$, và $\hat{1}$. Tổng các giá trị của chúng là $-4 + 8 + 2 - 6 = 0$.
:::

::: answer chk:mfl-mobius-algebra

1. $e_a \cdot e_c = 0$, vì $a \ne c$. Ngoài ra $e_c \cdot c = e_c$, vì $c = e_{\hat{0}} + e_a + e_c$ theo phần 2 của @prop:mfl-idempotents.
2. Theo phần 2 của @prop:mfl-idempotents, $\hat{1}$ là tổng của cả năm phần tử $e_x$, và $b = e_{\hat{0}} + e_b$. Vậy $\hat{1} - b = e_a + e_c + e_{\hat{1}}$.
3. $f_{\varnothing} = \varnothing - \{1\} - \{2\} + \{1, 2\}$, $f_{\{1\}} = \{1\} - \{1, 2\}$, $f_{\{2\}} = \{2\} - \{1, 2\}$ và $f_{\{1, 2\}} = \{1, 2\}$.
:::

::: answer chk:mfl-weisner

1. Các phần tử $x < \hat{1}$ thỏa mãn $x \vee b = \hat{1}$ là $a$ và $c$. Vậy $\mu(\hat{0}, \hat{1}) = -(\mu(\hat{0}, a) + \mu(\hat{0}, c)) = -(-1 + 0) = 1$.
2. Với nguyên tử $2$, không có $x < 12$ nào thỏa mãn $\operatorname{lcm}(x, 2) = 12$, nên tổng là tổng rỗng và $\mu(1, 12) = 0$. Với nguyên tử $3$, chỉ $x = 4$ thỏa mãn $\operatorname{lcm}(x, 3) = 12$, và $\mu(1, 12) = -\mu(1, 4) = 0$. Hai giá trị bằng nhau.
3. Các phần tử $x$ thỏa mãn $x \wedge c = \hat{0}$ là $\hat{0}$ và $b$. Tổng là $\mu(\hat{0}, \hat{1}) + \mu(b, \hat{1}) = 1 - 1 = 0$.
:::

::: answer chk:mfl-signs

1. Dàn $\Pi_4$ là dàn nửa môđula và là dàn nguyên tử, và $\rho(\hat{1}) - \rho(12) = 2$. Vậy $\mu(12, \hat{1}) > 0$. Đoạn $[12, \hat{1}]$ gồm $12$, ba phần tử $123$, $124$, $12|34$, và $\hat{1}$. Vậy $\mu(12, \hat{1}) = -(1 - 3) = 2$.
2. Các nguyên tử của $D_{36}$ là $2$ và $3$, và các hội của các nguyên tử là $1$, $2$, $3$ và $6$. Bốn phần tử này là các phần tử thỏa mãn $\mu(1, x) \ne 0$.
3. Ở bước $x \wedge a = \hat{0} \lessdot a$. Khi phần tử $a$ không phải là nguyên tử, $x \wedge a$ có thể khác $\hat{0}$, và có thể không bị $a$ phủ. Khi đó điều kiện về quan hệ phủ không dùng được, và $x$ có thể không phải là đối nguyên tử.
:::

::: answer chk:mfl-crosscuts

1. Một đồ thị trên bốn điểm có nhiều nhất hai cạnh thì không liên thông. Vậy $N_0 = N_1 = N_2 = 0$, và $\mu(\hat{0}, \hat{1}) = -16 + 15 - 6 + 1 = -6$.
2. Tập các nguyên tử $\{a, b\}$ và tập các đối nguyên tử $\{b, c\}$ là các nhát cắt ngang. Tập $\{a, c\}$ không phải là một phản xích. Với $\{a, b\}$, tập duy nhất có hội bằng $\hat{1}$ và giao bằng $\hat{0}$ là $\{a, b\}$. Với $\{b, c\}$, tập đó là $\{b, c\}$. Cả hai đều cho $(-1)^2 = 1 = \mu(\hat{0}, \hat{1})$.
3. Với $z \ne \hat{0}$, tổng trên các tập con của $A_z$ phải bằng $0$, nên $A_z$ phải khác rỗng. Nếu $A_z$ rỗng thì tổng bằng $1$.
:::

::: answer chk:mfl-crapo

1. Phần bù duy nhất của $\{1\}$ là $\{2, 3\}$. Tổng là $\mu(\varnothing, 23) \, \mu(23, 123) = 1 \cdot (-1) = -1 = \mu(\varnothing, 123)$.
2. Các phần bù của $12$ là $13$ và $23$. Chúng không so sánh được với nhau, nên tổng là $(-1)(-1) + (-1)(-1) = 2$.
3. Ở chỗ dùng @eq:mfl-weisner trong $[\hat{0}, y]$, vì chỗ đó cần $b > \hat{0}$. Khi $b = \hat{0}$, mỗi tổng bên trong chỉ có một hạng tử là $\mu(\hat{0}, z)$.
:::

::: answer chk:mfl-closures

1. Các tập đóng $w \ge 3$ là $3$, $13$, $23$ và $123$. Với mỗi tập đó, phần tử $z \ge 3$ duy nhất thỏa mãn $\overline{z} = w$ là $z = w$, vì $12 \not\ge 3$. Vậy các tổng là $1$, $-1$, $-1$, $1$. Trong $Q$, đoạn $[3, 123]$ có bốn phần tử và là một bản sao của $B_2$, với cùng các giá trị đó.
2. $\mu(\varnothing, P) = 0$, vì $P$ không phải là một phản xích. $\mu(\{a\}, P) = 0$, vì $\{b, c\}$ không phải là một phản xích. $\mu(\varnothing, \{a, b\}) = (-1)^2 = 1$.
3. Chỉ có ánh xạ $f(a) = f(b) = 1$, $f(c) = 2$ thỏa mãn, nên $\Omega^{\circ}(P, 2) = 1$. Ngoài ra, xét theo giá trị $k$ của $f(c)$, ta có $\Omega(P, m) = \sum_{k=1}^{m} k^2 = \frac{m (m + 1)(2m + 1)}{6}$. Vậy $\Omega(P, -2) = \frac{(-2)(-1)(-3)}{6} = -1 = (-1)^3 \cdot 1$.
:::

::: answer chk:mfl-determinant

1. Ma trận có các hàng $(1, 1, 1)$, $(1, 2, 1)$ và $(1, 1, 3)$. Định thức của nó là $5 - 2 - 1 = 2 = \varphi(1) \varphi(2) \varphi(3)$.
2. Các hàng là $(f(0), f(0), f(0))$, $(f(0), f(1), f(1))$ và $(f(0), f(1), f(2))$. Các giá trị là $g(0) = f(0)$, $g(1) = f(1) - f(0)$ và $g(2) = f(2) - f(1)$.
:::

::: solution exr:mfl-small
Trong $M_3$, hệ thức truy hồi cho $\mu(\hat{0}, \hat{1}) = -(1 - 3) = 2$. Trong $H$, ta được $\mu(\hat{0}, a) = \mu(\hat{0}, b) = -1$, $\mu(\hat{0}, c) = -(1 - 1) = 0$, $\mu(\hat{0}, d) = 0$, và $\mu(\hat{0}, \hat{1}) = -(1 - 1 - 1 + 0 + 0) = 1$. Hai xích tối đại $\hat{0}, a, c, \hat{1}$ và $\hat{0}, b, d, \hat{1}$ có độ dài $3$, nên $H$ là dàn phân bậc có hạng $3$. Các nguyên tử $a$ và $b$ phủ $a \wedge b = \hat{0}$, nhưng $a \vee b = \hat{1}$ không phủ $a$, vì $a < c < \hat{1}$. Vậy $H$ không phải là dàn nửa môđula. Quy tắc về dấu sẽ cho $(-1)^3 \mu(\hat{0}, \hat{1}) \ge 0$, nhưng $(-1)^3 \cdot 1 = -1$.
:::

::: solution exr:mfl-weisner-three
Với $a = \{1\}$: nếu $1 \notin z$ thì không có $x$ nào thỏa mãn $x \cup a = z$, và tổng là tổng rỗng. Nếu $1 \in z$ thì $x = z$ hoặc $x = z \setminus \{1\}$, và $(-1)^{\lvert z \rvert} + (-1)^{\lvert z \rvert - 1} = 0$. Với $a = \{1, 2\}$: nếu $3 \in w$ thì không có $x$ nào thỏa mãn $x \cap a = w$. Nếu $w \subseteq \{1, 2\}$ thì $x = w$ hoặc $x = w \cup \{3\}$, và công thức $\mu(x, \{1, 2, 3\}) = (-1)^{3 - \lvert x \rvert}$ cho hai hạng tử trái dấu.
:::

::: solution exr:mfl-crosscut-chain
Với $n = 1$, không có nguyên tử nào, $N_0 = 1$, và $\mu = 1$. Với $n = 2$, nguyên tử duy nhất là $\hat{1}$, $N_1 = 1$, và $\mu = -1$. Với $n \ge 3$, nguyên tử duy nhất $c_1$ khác $\hat{1}$, nên không tập nào gồm các nguyên tử có hội bằng $\hat{1}$, và $\mu = 0$. Với $n \ge 3$, một phản xích có nhiều nhất một phần tử, và xích tối đại duy nhất là $L$. Vậy các nhát cắt ngang là các tập $\{c\}$ với $\hat{0} < c < \hat{1}$. Tập rỗng có hội bằng $\hat{0}$, và $\{c\}$ có hội bằng $c$. Vậy không có tập nào được đếm trong @eq:mfl-crosscut-general, và cả hai vế đều bằng $0$.
:::

::: solution exr:mfl-divisors-complement
Các cặp $1, 12$ và $3, 4$ là các cặp phần bù. Một phần tử $x$ thỏa mãn $\gcd(2, x) = 1$ là $1$ hoặc $3$, khi đó $\operatorname{lcm}(2, x)$ bằng $2$ hoặc $6$. Một phần tử $x$ thỏa mãn $\gcd(6, x) = 1$ là $1$, khi đó $\operatorname{lcm} = 6$. Vậy $2$ và $6$ không có phần bù, và @cor:mfl-no-complement cho $\mu(1, 12) = 0$. Các nguyên tử là $2$ và $3$, các hội của chúng là $1$, $2$, $3$, $6$, và $12$ không nằm trong số đó. Vậy @cor:mfl-atoms cũng cho $0$.
:::

::: solution exr:mfl-chain-algebra
Trên một xích, $\mu(y, x)$ bằng $1$ khi $y = x$, bằng $-1$ nếu $x$ phủ $y$, và bằng $0$ trong các trường hợp còn lại. Vậy $e_0 = 0$, $e_1 = 1 - 0$ và $e_2 = 2 - 1$. Khi đó $e_1 e_1 = 1 - 0 - 0 + 0 = 1 - 0 = e_1$, và $e_1 e_2 = 1 \wedge 2 - 1 \wedge 1 - 0 \wedge 2 + 0 \wedge 1 = 1 - 1 - 0 + 0 = 0$.
:::

::: solution exr:mfl-diamonds
Với $n = 1$, $M_1$ là một xích có ba phần tử và $\mu = 0$. Cho $n \ge 2$ và cho $a$ là một nguyên tử. Theo @eq:mfl-weisner-recursion, các phần tử $x < \hat{1}$ thỏa mãn $x \vee a = \hat{1}$ là $n - 1$ nguyên tử còn lại, nên $\mu = n - 1$. Theo @thm:mfl-crosscut, $N_0 = N_1 = 0$ và $N_k = \binom{n}{k}$ với $k \ge 2$, vì hai nguyên tử khác nhau bất kỳ có hội bằng $\hat{1}$. Vậy $\mu = \sum_{k \ge 2} (-1)^k \binom{n}{k} = 0 - 1 + n$. Theo @thm:mfl-crapo, các phần bù của $a$ là các nguyên tử còn lại. Chúng không so sánh được với nhau, và mỗi phần bù cho $(-1)(-1) = 1$. Với $n = 1$, nguyên tử không có phần bù, và ta lại được $0$. Không phần tử nào có hai phần bù so sánh được: mỗi phần tử $\hat{0}$ và $\hat{1}$ chỉ có một phần bù, và các phần bù của một nguyên tử là các nguyên tử. Điều này phù hợp với @eq:mfl-crapo-modular, vì $M_n$ có hạng $2$ và là dàn môđula.
:::

::: solution exr:mfl-partitions
Cho $n \ge 2$. Nếu một khối của $x$ chứa hai phần tử của $\{1, \dots, n - 1\}$ thì hai phần tử đó nằm trong cùng một khối của $x \wedge a$. Vậy $x \wedge a = \hat{0}$ nghĩa là mỗi khối của $x$ chứa nhiều nhất một phần tử của $\{1, \dots, n - 1\}$. Khi đó $x = \hat{0}$, hoặc $x$ là nguyên tử có một khối kích thước hai là $\{i, n\}$. Theo phần 2 của @thm:mfl-weisner với $w = \hat{0}$, ta có $\mu(\hat{0}, \hat{1}) + \sum_{i=1}^{n-1} \mu(\{i, n\}, \hat{1}) = 0$. Theo @prop:mob-partition-intervals, với mỗi nguyên tử $x$, đoạn $[x, \hat{1}]$ là một bản sao của $\Pi_{n-1}$. Vậy $\mu_n = -(n - 1) \mu_{n-1}$, và từ $\mu_1 = 1$ ta được $\mu_n = (-1)^{n-1} (n - 1)!$.
:::

::: solution exr:mfl-subspaces
Cho $a$ là một siêu phẳng, tức là một không gian con có số chiều $n - 1$. Nếu $x \cap a = \{\mathbf{0}\}$ thì $\dim x \le 1$, nên $x$ là $\{\mathbf{0}\}$ hoặc là một đường thẳng không nằm trong $a$. Số đường thẳng như vậy là $\frac{p^n - 1}{p - 1} - \frac{p^{n-1} - 1}{p - 1} = p^{n-1}$. Với một đường thẳng $x$, ánh xạ $U \mapsto U / x$ là một đẳng cấu từ $[x, \mathbb{F}_p^n]$ lên dàn các không gian con của $\mathbb{F}_p^n / x$, là không gian có số chiều $n - 1$. Vậy phần 2 của @thm:mfl-weisner với $w = \{\mathbf{0}\}$ cho $\mu_n + p^{n-1} \mu_{n-1} = 0$. Từ $\mu_0 = 1$ ta được $\mu_n = (-1)^n p^{0 + 1 + \dots + (n-1)} = (-1)^n p^{\binom{n}{2}}$.
:::

::: solution exr:mfl-coatoms
Trong dàn đối ngẫu $L^{*}$, các nguyên tử là các đối nguyên tử của $L$, các phép hội là các phép giao của $L$, và $\mu_{L^{*}}(\hat{1}, \hat{0}) = \mu_L(\hat{0}, \hat{1})$ theo @eq:mfl-dual-mu. Tập $X$ nằm trong $L^{*}$ bỏ đi phần tử nhỏ nhất $\hat{1}$, và chứa mọi nguyên tử của $L^{*}$. Vậy khẳng định suy ra từ dạng của @thm:mfl-crosscut cho các tập như thế. Chứng minh trực tiếp như sau. Gọi $g(y)$ là tổng của $(-1)^{\lvert S \rvert}$ trên các tập $S \subseteq X$ thỏa mãn $\bigwedge S = y$. Với mỗi $z$, tổng $\sum_{y \ge z} g(y)$ là tổng trên các tập con của $X^z = \{t \in X : t \ge z\}$. Mỗi phần tử $z \ne \hat{1}$ nằm dưới một đối nguyên tử, nên $X^z$ chỉ rỗng khi $z = \hat{1}$. Vậy $\sum_{y \ge z} g(y) = \delta(z, \hat{1})$. Đây là các phương trình xác định $\mu(\cdot, \hat{1})$, nên $g(\hat{0}) = \mu(\hat{0}, \hat{1})$. Trong $B_3$, giao của hai đối nguyên tử là một tập có một phần tử. Vậy chỉ cả ba đối nguyên tử cùng nhau mới có giao bằng $\varnothing$, và $\mu = -1$.
:::

::: solution exr:mfl-lcm
Vì $\operatorname{lcm}(i, j) = i j / \gcd(i, j)$, ma trận bằng $D \, [1 / \gcd(i, j)] \, D$ với $D = \operatorname{diag}(1, \dots, n)$. Vậy định thức bằng tích của $(n!)^2$ và định thức @eq:mfl-determinant ứng với $f(k) = 1/k$. Trong dàn các ước, $\mu(d, k) = \mu(k/d)$ theo @thm:mob-divisor, nên

$$ g(k) = \sum_{d \mid k} \frac{\mu(k/d)}{d} = \frac{1}{k} \sum_{e \mid k} \mu(e) \, e = \frac{1}{k} \prod_{p \mid k} (1 - p) , $$

vì $\mu(e) \ne 0$ chỉ khi $e$ là tích của các ước nguyên tố phân biệt của $k$. Vậy định thức bằng $(n!)^2 \prod_k g(k) = \prod_{k} k \prod_{p \mid k} (1 - p)$. Với $n = 3$, ma trận có các hàng $(1, 2, 3)$, $(2, 2, 6)$, $(3, 6, 3)$, định thức của nó là $-30 + 24 + 18 = 12$, và công thức cho $1 \cdot (-2) \cdot (-6) = 12$.
:::

::: solution exr:mfl-strict-chain
Một ánh xạ bảo toàn thứ tự ngặt là một dãy tăng ngặt $f(x_1) < \dots < f(x_n)$ trong $[m]$, tức là một tập con kích thước $n$. Vậy $\Omega^{\circ}(P, m) = \binom{m}{n}$. Từ $\Omega(P, m) = \binom{m + n - 1}{n}$ ta có

$$ \begin{aligned} \Omega(P, -m) &= \frac{(-m + n - 1)(-m + n - 2) \cdots (-m)}{n!} \\ &= (-1)^n \frac{m (m - 1) \cdots (m - n + 1)}{n!} = (-1)^n \binom{m}{n} . \end{aligned} $$
:::

::: solution exr:mfl-intervals
1. Giao của hai đoạn là một đoạn hoặc là $\varnothing$, và $\{1, \dots, n\}$ là một đoạn. Vậy $I_n$ là một hệ tập đóng trên $\{1, \dots, n\}$ (@def:dml-closure-system), và các tập đóng của nó lập thành một dàn, như @sec:dml-closure chỉ ra.
2. Đánh số các phần tử của $I_n$, và cho `less(x, y)` báo quan hệ bao hàm thực sự. Chương trình in ra $-1, 1, 0, 0, 0, 0, 0, 0$.
3. Các nguyên tử là các tập $\{i\}$. Hội của một tập khác rỗng gồm các nguyên tử là đoạn nhỏ nhất chứa chúng, đi từ $i$ nhỏ nhất đến $i$ lớn nhất. Vậy một tập gồm các nguyên tử có hội bằng $\{1, \dots, n\}$ khi và chỉ khi nó chứa $\{1\}$ và $\{n\}$. Với $n = 1$, $N_1 = 1$ và $\mu = -1$. Với $n = 2$, $N_2 = 1$ và $\mu = 1$. Với $n \ge 3$, các tập đó là $\{\{1\}, \{n\}\} \cup T$, trong đó $T$ là một tập con bất kỳ của tập gồm $n - 2 \ge 1$ nguyên tử ở giữa, và tổng các dấu của chúng bằng $0$.
:::

::: solution exr:mfl-complemented
1. Duyệt qua `All(n)` với $n \le 7$, giữ lại các dàn `l` thỏa mãn `l.IsComplemented()`, và in ra `FromLattice(l).MuFrom(Bot)[Top]`, trong đó `Bot` và `Top` lấy từ kết quả của `FromLattice`. Không có giá trị nào bằng $0$.
2. Lấy $\hat{0}$, các nguyên tử $a$, $b$, $c$, các phần tử $p$, $q$, $r$ và $\hat{1}$. Cho $p$ nằm trên $b$ và $c$, $q$ nằm trên $a$ và $b$, $r$ chỉ nằm trên $a$, và $\hat{1}$ nằm trên mọi phần tử. Mỗi phần tử có một phần bù, chẳng hạn: $a$ và $p$, $b$ và $r$, $c$ và $q$, $\hat{0}$ và $\hat{1}$. Các giá trị $\mu(\hat{0}, x)$ là $1$ tại $\hat{0}$, $-1$ tại mỗi nguyên tử, $1$ tại $p$ và tại $q$, $0$ tại $r$, và $\mu(\hat{0}, \hat{1}) = -(1 - 3 + 1 + 1 + 0) = 0$.
:::

::: solution exr:mfl-gcd-power
Cho $t \in [m]^k$, và đặt $e = \gcd(t_1, \dots, t_k, m)$. Khi đó $t = e s$ với $s \in [m/e]^k$ và $\gcd(s_1, \dots, s_k, m/e) = 1$, và mỗi $s$ như vậy cho một $t$. Vậy có đúng $J_k(m/e)$ bộ ứng với $e$ này, và $m^k = \sum_{e \mid m} J_k(m/e) = \sum_{d \mid m} J_k(d)$. Theo @thm:mob-inversion-below trong dàn các ước, $J_k$ là hàm $g$ của @prop:mfl-determinant với $f(x) = x^k$, và công thức định thức suy ra với $S = [n]$. Với $k = 1$, $J_1(m)$ đếm các số $i \in [m]$ thỏa mãn $\gcd(i, m) = 1$, tức là bằng $\varphi(m)$.
:::

::: solution exr:mfl-nbb
1. Chứng minh của @thm:mfl-crosscut chỉ ra điều này cho mọi $x$, không chỉ cho $\hat{1}$.
2. Cho $a_0 = a_0(S)$ chặn dưới tập $D \subseteq S$. Vì $a_0 \lhd d$ với mỗi $d \in D$, ta có $a_0 \notin D$, nên $D \subseteq S \setminus \{a_0\}$. Khi đó $a_0 \le \bigvee D \le \bigvee (S \setminus \{a_0\})$. Vậy ba tập $S$, $S \setminus \{a_0\}$ và $S \cup \{a_0\}$ có cùng hội.
3. Nếu $a_0 \in S$ thì $S^{*} = S \setminus \{a_0\}$ vẫn chứa $D$, và mỗi nguyên tử chặn dưới một tập con của $S^{*}$ cũng chặn dưới một tập con của $S$. Vậy $a_0(S^{*}) = a_0$. Bây giờ cho $a_0 \notin S$. Khi đó $S^{*} = S \cup \{a_0\}$ chứa $D$. Giả sử một nguyên tử $a^{\prime} \lhd a_0$ chặn dưới một tập $D^{\prime} \subseteq S^{*}$ nào đó. Nếu $a_0 \notin D^{\prime}$ thì $D^{\prime} \subseteq S$, mâu thuẫn với cách chọn $a_0$. Nếu $a_0 \in D^{\prime}$, đặt $D^{\prime\prime} = (D^{\prime} \setminus \{a_0\}) \cup D \subseteq S$. Khi đó $a^{\prime} \lhd d$ với mỗi $d \in D^{\prime\prime}$, vì $a^{\prime} \lhd a_0 \lhd d$ khi $d \in D$. Ngoài ra $\bigvee D^{\prime\prime} \ge \bigvee D^{\prime} \ge a^{\prime}$, vì $a_0 \le \bigvee D$. Vậy $a^{\prime}$ chặn dưới $D^{\prime\prime}$, lại là một mâu thuẫn. Vậy $a_0(S^{*}) = a_0$.
4. Theo các phần 2 và 3, phép gán $S \mapsto S^{*}$ biến họ gồm các tập không phải là NBB có hội bằng $x$ vào chính họ đó, $S^{**} = S$, và $\lvert S^{*} \rvert = \lvert S \rvert \pm 1$. Vậy tổng của các dấu ứng với các tập này bằng $0$, và phần 1 cho định lý. Trong $\Pi_3$, tập $\{13, 23\}$ bị $12$ chặn dưới. Vậy các tập NBB có hội bằng $\hat{1}$ là $\{12, 13\}$ và $\{12, 23\}$, và tổng bằng $2 = \mu(\hat{0}, \hat{1})$.
:::

::: solution exr:mfl-lean
Khai triển định thức bằng `Matrix.det_fin_three`. Các phần tử của ma trận là $f(\min(i, j))$, và thủ tục đơn giản hóa `Fin.reduceLE` quyết định mỗi phép so sánh giữa hai hằng trong `Fin 3`. Phần còn lại là đẳng thức $f_0 f_1 f_2 - f_0 f_1^2 - f_0^2 f_2 + f_0^2 f_1 = f_0 (f_1 - f_0)(f_2 - f_1)$, và `ring` chứng minh đẳng thức đó.

```lean
import Mathlib

open Matrix

theorem chain_three_det (f : Fin 3 → ℚ) :
    (Matrix.of fun i j : Fin 3 => f (min i j)).det = f 0 * (f 1 - f 0) * (f 2 - f 1) := by
  rw [Matrix.det_fin_three]
  simp only [Matrix.of_apply, min_def, Fin.reduceLE, ↓reduceIte]
  ring
```
:::
