---
title: Tính các hàm Möbius
source: content/D2-combinatorics/09-mobius-inversion/05-mob-computing.md
source_hash: "0bb4e30b"
translator: agent
reviewed_by: ""
---

Hệ thức truy hồi tìm được $\mu$ trên mọi tập sắp thứ tự hữu hạn, nhưng một công thức thì tốt hơn. Với dàn ước, định lý tích cho hàm Möbius cổ điển của lý thuyết số. Với dàn không gian con và dàn phân hoạch, ta đếm các ánh xạ bằng hai cách rồi nghịch đảo. Dàn phân hoạch một lần nữa cho các đồ thị liên thông của Chương 8.

## Các ước

::: theorem thm:mob-divisor (Hàm Möbius của các ước) {lean="none: needs the divisibility order as a locally finite poset type"}
Sắp các số nguyên dương theo tính chia hết, và cho $a \mid b$. Khi đó $\mu(a, b) = \mu(b/a)$, trong đó $\mu(m) = (-1)^r$ khi $m$ là tích của $r$ số nguyên tố khác nhau, và $\mu(m) = 0$ khi bình phương của một số nguyên tố chia hết $m$.
:::

::: proof
Ánh xạ $d \mapsto d/a$ là một đẳng cấu từ đoạn $[a, b]$ lên $[1, b/a]$, chính là dàn ước của $m = b/a$. Vậy $\mu(a, b) = \mu(1, m)$. Viết $m = p_1^{e_1} \cdots p_r^{e_r}$. Theo @ex:mob-divisors-product, $D_m$ là tích của các xích $C_{e_i}$, và $1$ và $m$ là các vectơ $(0, \dots, 0)$ và $(e_1, \dots, e_r)$. Theo @thm:mob-product, $\mu(1, m)$ là tích của các số $\mu_{C_{e_i}}(0, e_i)$. Mỗi số đó bằng $-1$ khi $e_i = 1$ và bằng $0$ khi $e_i \ge 2$.
:::

Hàm $\mu(m)$ là [hàm Möbius của lý thuyết số]{.idx}. A. F. Möbius dùng các giá trị của nó năm 1832 để nghịch đảo các chuỗi lũy thừa [@mobius1832]. Cùng với @thm:mob-inversion-below trên các ước của $n$, định lý cho [công thức nghịch đảo Möbius]{.idx} cổ điển:
$$ g(n) = \sum_{d \mid n} f(d) \text{ với mọi } n \ge 1 \quad \text{khi và chỉ khi} \quad f(n) = \sum_{d \mid n} \mu(n/d) \, g(d) \text{ với mọi } n \ge 1 . $$ {#eq:mob-classical}
Tổng $\sum_{d \mid n} \mu(d)$ là tổng các $\mu(1, d)$ trên đoạn $[1, n]$, bằng 0 khi $n > 1$ theo @eq:mob-recursion. Bạn cũng có thể thấy điều này từ công thức: các ước không có ước chính phương của $n$ là tích các tập con của $r$ thừa số nguyên tố của nó, và $\sum_k \binom{r}{k} (-1)^k = 0$ khi $r \ge 1$.

::: proposition prop:mob-totient-sum (Hàm phi Euler)
Với mỗi $n \ge 1$, $\sum_{d \mid n} \varphi(d) = n$. Do đó
$$ \varphi(n) = \sum_{d \mid n} \mu(d) \, \frac{n}{d} = n \prod_{p \mid n} \Bigl( 1 - \frac{1}{p} \Bigr) , $$
trong đó tích chạy trên các số nguyên tố chia hết $n$.
:::

::: proof
Phân loại các số $k \in [n]$ theo $d = n/\gcd(k, n)$, một ước của $n$. Viết $k = (n/d) j$. Khi đó $\gcd(k, n) = n/d$ khi và chỉ khi $1 \le j \le d$ và $\gcd(j, d) = 1$. Vậy có $\varphi(d)$ số $k$ có giá trị $d$ này, và tổng các $\varphi(d)$ trên $d \mid n$ bằng $n$.

Theo @eq:mob-classical với $f = \varphi$ và $g(n) = n$, $\varphi(n) = \sum_{d \mid n} \mu(n/d) \, d$, chính là công thức thứ nhất sau phép đổi $d \mapsto n/d$. Chỉ các $d$ không có ước chính phương được tính, và $\mu(d)/d$ là tích của các số $-1/p$ trên các số nguyên tố $p \mid d$. Vậy tổng các $\mu(d)/d$ trên các ước không có ước chính phương là khai triển của tích $\prod_{p \mid n} (1 - 1/p)$.
:::

::: lean prop:mob-totient-sum
:::

## Không gian con

Trong $L_n(p)$, một đoạn $[U, W]$ với $\dim W - \dim U = k$ đẳng cấu với $L_k(p)$. Để thấy điều này, lấy một cơ sở của $U$ và mở rộng nó thành một cơ sở của $W$. $k$ vectơ mới sinh ra một không gian con $Y$ với $U \cap Y = \{\mathbf{0}\}$ và $U + Y = W$. Ánh xạ $Z \mapsto Z \cap Y$ đưa $[U, W]$ vào các không gian con của $Y$, và $X \mapsto U + X$ đi ngược lại. Cả hai đều giữ thứ tự, và $U + (Z \cap Y) = Z$ với mọi $Z \supseteq U$, vì một vectơ $z \in Z$ có dạng $u + y$ với $u \in U$, $y \in Y$, và khi đó $y = z - u \in Z$. Vậy $\mu(U, W)$ chỉ phụ thuộc vào $k$, và ta tính $\mu(\{\mathbf{0}\}, \mathbb{F}_p^k)$.

::: theorem thm:mob-subspace (Hàm Möbius của các không gian con) {lean="none: needs the subspace lattice and Gaussian binomials, long"}
Cho $U \subseteq W$ là các không gian con của $\mathbb{F}_p^n$ với $\dim W - \dim U = k$. Khi đó
$$ \mu(U, W) = (-1)^k p^{\binom{k}{2}} . $$
:::

::: proof
Cho $V = \mathbb{F}_p^k$, và cho $X = \mathbb{F}_p^m$ với một $m \ge k$ nào đó. Với một không gian con $W$ của $V$, gọi $g(W)$ là số các ánh xạ tuyến tính $V \to X$ đưa mọi vectơ của $W$ về $\mathbf{0}$, và $f(W)$ là số các ánh xạ có hạt nhân đúng bằng $W$. Khi đó $g(W) = \sum_{Z \supseteq W} f(Z)$. Một ánh xạ tuyến tính triệt tiêu $W$ được xác định bởi các giá trị của nó trên $k - \dim W$ vectơ mới của một cơ sở của $V$ mở rộng một cơ sở của $W$, nên $g(W) = p^{m (k - \dim W)}$. Một ánh xạ có hạt nhân $\{\mathbf{0}\}$ đưa một cơ sở thành các vectơ độc lập, nên $f(\{\mathbf{0}\}) = (p^m - 1)(p^m - p) \cdots (p^m - p^{k-1})$, theo @eq:qan-independent.

Theo @thm:mob-inversion-above tại $\{\mathbf{0}\}$, với $x = p^m$ và $a_j$ là tổng các $\mu(\{\mathbf{0}\}, W)$ trên các $W$ có số chiều $j$,
$$ \prod_{i=0}^{k-1} (x - p^i) = \sum_{j=0}^{k} a_j \, x^{k - j} . $$
Định lý q-nhị thức @eq:qan-q-binomial tại $q = p$, với $-1/x$ thay cho $x$ và nhân với $x^k$, viết vế trái thành $\sum_j (-1)^j p^{\binom{j}{2}} \binom{k}{j}_p x^{k-j}$. Cả hai vế là các đa thức bậc $k$ theo $x$, và chúng bằng nhau tại vô hạn giá trị $x = p^m$ với $m \ge k$. Vậy các hệ số của chúng bằng nhau, và $a_j = (-1)^j p^{\binom{j}{2}} \binom{k}{j}_p$. Với $j = k$ có một không gian con $W = V$, và $\mu(\{\mathbf{0}\}, V) = a_k = (-1)^k p^{\binom{k}{2}}$.
:::

Với $p = 2$ và $k = 3$, các giá trị $\mu(\{\mathbf{0}\}, W)$ trên @fig:mob-subspace là $1$, $-1$ trên 7 đường thẳng, $2$ trên 7 mặt phẳng và $-8$ ở đỉnh. Tổng là $1 - 7 + 14 - 8 = 0$, đúng như phải thế.

## Phân hoạch tập hợp

Cùng ý tưởng đó áp dụng được trên $\Pi_n$, với mọi ánh xạ thay cho các ánh xạ tuyến tính. Một ánh xạ $h : [n] \to [x]$ có một hạt nhân: phân hoạch tập hợp của $[n]$ có các khối là các tập khác rỗng $h^{-1}(c)$.

::: theorem thm:mob-partition-lattice (Hàm Möbius của $\Pi_n$) {lean="none: rests on prop:mob-partition-intervals"}
Trong $\Pi_n$, $\mu(\hat{0}, \hat{1}) = (-1)^{n-1} (n - 1)!$. Tổng quát hơn, cho $\sigma \le \tau$, và giả sử các khối của $\tau$ chứa $c_1, \dots, c_m$ khối của $\sigma$. Khi đó
$$ \mu(\sigma, \tau) = \prod_{j=1}^{m} (-1)^{c_j - 1} (c_j - 1)! . $$ {#eq:mob-partition-mu}
:::

::: proof
Cho $x \ge 1$ là một số nguyên. Với $\pi \in \Pi_n$, gọi $g(\pi)$ là số các ánh xạ $h : [n] \to [x]$ hằng trên mỗi khối của $\pi$, và $f(\pi)$ là số các ánh xạ có hạt nhân đúng bằng $\pi$. Một ánh xạ hằng trên các khối của $\pi$ khi và chỉ khi hạt nhân của nó thô hơn $\pi$, nên $g(\pi) = \sum_{\tau \ge \pi} f(\tau)$. Gọi $\lvert \tau \rvert$ là số khối của $\tau$. Một ánh xạ hằng trên các khối của $\tau$ là một cách chọn một giá trị cho mỗi khối, nên $g(\tau) = x^{\lvert \tau \rvert}$. Một ánh xạ có hạt nhân $\hat{0}$ là đơn ánh, nên $f(\hat{0}) = x^{\underline{n}}$. Theo @thm:mob-inversion-above tại $\hat{0}$,
$$ x^{\underline{n}} = \sum_{\tau \in \Pi_n} \mu(\hat{0}, \tau) \, x^{\lvert \tau \rvert} . $$ {#eq:mob-falling}
Cả hai vế là các đa thức theo $x$ bằng nhau tại mọi số nguyên dương, nên chúng bằng nhau. Chỉ $\tau = \hat{1}$ có một khối, nên $\mu(\hat{0}, \hat{1})$ là hệ số của $x$ trong $x (x - 1) \cdots (x - n + 1)$. Hệ số này bằng $(-1)(-2) \cdots (-(n - 1)) = (-1)^{n-1} (n - 1)!$.

Với công thức tổng quát, @prop:mob-partition-intervals cho $[\sigma, \tau] \cong \Pi_{c_1} \times \dots \times \Pi_{c_m}$. Áp dụng @thm:mob-product và phần thứ nhất cho mỗi thừa số.
:::

Các giá trị trong @fig:mob-opening được suy ra: $\mu(\hat{0}, \tau)$ bằng $-1$ với một cặp, $2$ với một khối ba phần tử, $1$ với hai cặp và $-6$ ở đỉnh. Nhóm các số hạng của @eq:mob-falling theo số khối $k$ của $\tau$, và so sánh với công thức $x^{\underline{n}} = \sum_k (-1)^{n-k} c(n, k) \, x^k$ của D1. Tổng các $\mu(\hat{0}, \tau)$ trên các $\tau$ có $k$ khối bằng $(-1)^{n-k} c(n, k)$, một [[stirling-first-kind|số Stirling loại một]] có dấu.

## Đồ thị liên thông

Một đồ thị trên $[n]$ có một phân hoạch các đỉnh thành các thành phần liên thông của nó. Với một phân hoạch tập hợp $\sigma$ của $[n]$, gọi $a(\sigma)$ là số các đồ thị không có cạnh nào nối hai khối của $\sigma$, và $c(\sigma)$ là số các đồ thị có các thành phần đúng bằng các khối của $\sigma$. Một đồ thị không có cạnh nối các khối của $\sigma$ khi và chỉ khi phân hoạch thành các thành phần của nó mịn hơn $\sigma$. Vậy
$$ a(\sigma) = \sum_{\tau \le \sigma} c(\tau) , \qquad a(\sigma) = \prod_{B \in \sigma} 2^{\binom{\lvert B \rvert}{2}} , $$
vì các cạnh bên trong các khối là tự do.

::: proposition prop:mob-connected-graphs (Đồ thị liên thông bằng nghịch đảo) {lean="none: rests on the partition lattice"}
Số các đồ thị liên thông trên $[n]$ là
$$ c_n = \sum_{\tau \in \Pi_n} (-1)^{\lvert \tau \rvert - 1} (\lvert \tau \rvert - 1)! \prod_{B \in \tau} 2^{\binom{\lvert B \rvert}{2}} . $$ {#eq:mob-connected}
:::

::: proof
Các đồ thị liên thông là các đồ thị được đếm bởi $c(\hat{1})$. Theo @thm:mob-inversion-below tại $\hat{1}$, $c(\hat{1}) = \sum_\tau a(\tau) \, \mu(\tau, \hat{1})$. Đoạn $[\tau, \hat{1}]$ là $\Pi_{\lvert \tau \rvert}$ theo @prop:mob-partition-intervals, nên $\mu(\tau, \hat{1}) = (-1)^{\lvert \tau \rvert - 1} (\lvert \tau \rvert - 1)!$ theo @thm:mob-partition-lattice.
:::

Với $n = 4$, phân hoạch $\hat{1}$ cho $64$. 4 phân hoạch kiểu $3 + 1$ và 3 phân hoạch kiểu $2 + 2$ cho $-(4 \cdot 8 + 3 \cdot 4) = -44$. 6 phân hoạch có một cặp cho $2 \cdot 6 \cdot 2 = 24$, và $\hat{0}$ cho $-6$. Vậy $c_4 = 64 - 44 + 24 - 6 = 38$, như trong @fig:lbl-opening. `ConnectedByInversion` trong `examples/D2/poset` chạy @eq:mob-connected đến $n = 6$.

Tổng @eq:mob-connected là công thức mũ của Chương 8, đọc từ một phía khác. Cho $G(x) = \sum_n 2^{\binom{n}{2}} x^n/n!$. Các phân hoạch của $[n]$ thành $k$ khối cỡ $b_1, \dots, b_k$ theo một thứ tự cho trước có số lượng $\binom{n}{b_1, \dots, b_k}$, và mỗi phân hoạch thành $k$ khối có $k!$ thứ tự. Vậy các số hạng của @eq:mob-connected có $k$ khối cộng lại bằng $n!$ nhân với hệ số của $x^n$ trong
$$ \frac{(-1)^{k-1} (k - 1)!}{k!} \bigl( G(x) - 1 \bigr)^k = \frac{(-1)^{k-1}}{k} \bigl( G(x) - 1 \bigr)^k . $$
Tổng theo $k$ là $\log G(x)$, chính là @thm:lbl-connected-graphs. Cùng lập luận đó áp dụng được cho mọi lớp có các đối tượng là tập các phần liên thông.

::: check chk:mob-computing
1. Tính $\mu(4, 360)$ và $\mu(3, 105)$ theo thứ tự chia hết.
2. Tìm $\mu(U, W)$ trong $L_5(3)$ khi $\dim U = 1$ và $\dim W = 4$.
3. Dùng @eq:mob-partition-mu để tìm $\mu(\sigma, \hat{1})$ và $\mu(\hat{0}, \sigma)$ trong $\Pi_6$ với $\sigma = \{1, 2\} \{3\} \{4, 5, 6\}$.
:::
