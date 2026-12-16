---
title: Lời giải
source: content/D2-combinatorics/09-mobius-inversion/solutions.md
source_hash: "b78b0e35"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mob-posets
1. $360 = 2^3 \cdot 3^2 \cdot 5$, nên $D_{360} \cong C_3 \times C_2 \times C_1$ và một xích tối đại có độ dài $3 + 2 + 1 = 6$. Mỗi xích nhân lần lượt với các số nguyên tố $2, 2, 2, 3, 3, 5$ theo một thứ tự nào đó, nên có $6!/(3! \, 2! \, 1!) = 60$ xích.
2. $\{2, 3, 5\}$ là một phản xích. Các xích $1 \mid 2 \mid 6 \mid 30$, $3 \mid 15$ và $5 \mid 10$ phủ $D_{30}$, và một phản xích gặp mỗi xích nhiều nhất một lần, nên nó có nhiều nhất 3 phần tử.
3. $[2, 24] = \{2, 4, 6, 8, 12, 24\}$. Ánh xạ $d \mapsto d/2$ đưa nó lên $D_{12}$. Vậy biểu đồ Hasse của nó có các đoạn nối $2$ với $4$, $2$ với $6$, $4$ với $8$, $4$ với $12$, $6$ với $12$, $8$ với $24$ và $12$ với $24$.
:::

::: answer chk:mob-lattices
1. $12 \vee 18 = 36$ và $12 \wedge 18 = 6$. Đoạn $[2, 36]$ là $\{2, 4, 6, 12, 18, 36\}$.
2. Các khối của infimum là các giao khác rỗng, $\{1\}, \{2\}, \{3\}, \{4\}$, nên infimum là $\hat{0}$. Trong supremum, 1 được nối với 2, 3 với 4 và 1 với 3, nên supremum là $\hat{1}$.
3. $\sigma$ có 3 khối, nên $[\sigma, \hat{1}] \cong \Pi_3$ theo @prop:mob-partition-intervals, và có 5 phân hoạch $\tau$ như vậy.
:::

::: answer chk:mob-incidence
1. $\zeta^2(1, 12) = 6$, số ước của 12. $(\zeta - \delta)^2(1, 12) = 4$, ứng với các xích $1 < d < 12$ với $d = 2, 3, 4, 6$.
2. Một đa xích là $0 \le u_1 \le \dots \le u_{k-1} \le n$, một đa tập cỡ $k - 1$ lấy từ $n + 1$ giá trị. Vậy $\zeta^k(0, n) = \binom{n + k - 1}{k - 1}$.
3. $(\zeta f)(i, j) = \sum_{i \le u \le j} f(u, j)$. Với $j > i$, chỉ $u = j$ và $u = j - 1$ cho các số hạng khác 0, và chúng cho $1 - 1 = 0$. Với $j = i$ tổng bằng 1.
:::

::: answer chk:mob-mobius
1. Các nguyên tử nhận $-1$, và $\mu(\hat{0}, \hat{1}) = -(1 - 3) = 2$.
2. Theo định lý tích, $\mu = (-1)^3 = -1$. Đây là $(-1)^{\lvert T \setminus S \rvert}$ với $S = \varnothing$ và $T = \{1, 2, 3\}$.
3. $f(\{1, 2, 3\}) = \sum_{K} (-1)^{3 - \lvert K \rvert} 2^{\lvert K \rvert} = (2 - 1)^3 = 1$. Thật vậy $g(J) = 2^{\lvert J \rvert}$ là tổng của $f \equiv 1$ trên các tập con của $J$.
:::

::: answer chk:mob-computing
1. $360/4 = 90 = 2 \cdot 3^2 \cdot 5$, nên $\mu(4, 360) = 0$. $105/3 = 35 = 5 \cdot 7$, nên $\mu(3, 105) = 1$.
2. $k = 3$, nên $\mu(U, W) = (-1)^3 3^3 = -27$.
3. $\sigma$ có 3 khối, nên $\mu(\sigma, \hat{1}) = (-1)^2 2! = 2$. Các khối cỡ $2, 1, 3$ cho $\mu(\hat{0}, \sigma) = (-1)(1)(2) = -2$.
:::

::: answer chk:mob-hall
1. $c_1 = 1$ và $c_2 = 3$, mỗi xích ứng với một phân hoạch có một cặp. Vậy $-1 + 3 = 2 = (-1)^2 2!$.
2. $00001$, $00011$, $00101$, $00111$, $01011$, $01111$. Có 6 từ, và @eq:mob-lyndon cho $(32 - 2)/5 = 6$.
3. $I_4 = (81 - 9)/4 = 18$.
:::

## Bài tập

::: solution exr:mob-hasse-small
1. Cả hai đều là hình lập phương. Ánh xạ đưa một tập con $S$ của $\{1, 2, 3\}$ thành tích của các số nguyên tố trong $2, 3, 5$ có chỉ số thuộc $S$ là một đẳng cấu $B_3 \to D_{30}$.
2. Các đoạn $[1, 6] = \{1, 2, 3, 6\}$ và $[2, 12] = \{2, 4, 6, 12\}$. Cả hai đều là hình vuông, không phải xích.
3. $\{2, 3\}$, $\{3, 4\}$ và $\{4, 6\}$.
:::

::: solution exr:mob-mu-small
1. $\mu(\hat{0}, a) = \mu(\hat{0}, b) = -1$, $\mu(\hat{0}, c) = \mu(\hat{0}, d) = -(1 - 2) = 1$, và $\mu(\hat{0}, \hat{1}) = -(1 - 2 + 2) = -1$.
2. $\mu(\hat{0}, a) = -1$, $\mu(\hat{0}, b) = -(1 - 1) = 0$, $\mu(\hat{0}, c) = -1$ và $\mu(\hat{0}, \hat{1}) = -(1 - 1 + 0 - 1) = 1$.
3. Ở phần 1, $c_1 = 1$, $c_2 = 4$ và $c_3 = 4$, nên $-1 + 4 - 4 = -1$. Ở phần 2, $c_1 = 1$, $c_2 = 3$ và $c_3 = 1$, nên $-1 + 3 - 1 = 1$.
:::

::: solution exr:mob-d36
1. $D_{36} \cong C_2 \times C_2$ có $1, 2, 3, 2, 1$ phần tử hạng $0$ đến $4$.
2. Các giá trị tại $1, 2, 3, 4, 6, 9, 12, 18, 36$ là $1, -1, -1, 0, 1, 0, 0, 0, 0$. Tổng của chúng bằng 0.
3. $d \mapsto d/2$ đưa $[2, 36]$ lên $D_{18}$. Vậy $\mu(2, 36) = \mu(18) = 0$.
:::

::: solution exr:mob-pi4
1. Hạng $k$ gồm các phân hoạch thành $4 - k$ khối, và $S(4, 4), S(4, 3), S(4, 2), S(4, 1)$ là $1, 6, 7, 1$.
2. Một cặp cho $-1$, một khối ba phần tử cho $2$, hai cặp cho $(-1)^2 = 1$, và $\hat{1}$ cho $-3! = -6$. Các tổng theo hạng là $1$, $-6$, $4 \cdot 2 + 3 \cdot 1 = 11$ và $-6$. Chúng là $c(4, 4)$, $-c(4, 3)$, $c(4, 2)$ và $-c(4, 1)$.
3. Chương trình cho $24$ với $n = 5$ và $-120$ với $n = 6$, tức là $(-1)^4 4!$ và $(-1)^5 5!$.
:::

::: solution exr:mob-mirsky
1. Một xích dài nhất kết thúc tại $s$, nối thêm $t$, là một xích kết thúc tại $t$ có thêm một phần tử.
2. Theo phần 1, hai phần tử có cùng giá trị $h$ không so sánh được, nên mỗi tập là một phản xích. Các giá trị của $h$ nằm trong $1, \dots, k$, nên $k$ tập phủ $P$. Một xích có $k$ phần tử gặp mỗi phản xích nhiều nhất một lần, nên nó cần $k$ phản xích khác nhau.
3. Nếu không có xích nào có $m + 1$ phần tử, thì $k \le m$, và $P$ được phủ bởi nhiều nhất $m$ phản xích. Một trong số đó có ít nhất $(mn + 1)/m > n$ phần tử.
:::

::: solution exr:mob-chains-product
1. Theo @thm:mob-product, giá trị là tích của các giá trị trên hai xích. Nó bằng 1 nếu $(i', j') = (i, j)$ hoặc $(i + 1, j + 1)$, bằng $-1$ nếu $(i', j')$ là $(i + 1, j)$ hoặc $(i, j + 1)$, và bằng 0 trong các trường hợp còn lại.
2. Một xích tối đại đi từ $(0, 0)$ đến $(a, b)$ bằng các bước mà mỗi bước cộng 1 vào một tọa độ, nên nó là một đường đi trên lưới. Có $\binom{a + b}{a}$ xích như vậy.
3. Tương tự, một xích tối đại của $C_{a_1} \times \dots \times C_{a_r}$ là một từ có $a_i$ chữ $i$. Có $(a_1 + \dots + a_r)!/(a_1! \cdots a_r!)$ xích như vậy.
:::

::: solution exr:mob-ie-exactly
1. Số đó bằng $\sum_{\lvert J \rvert = k} f(J) = \sum_{\lvert J \rvert = k} \sum_{K \supseteq J} (-1)^{\lvert K \rvert - k} \lvert A_K \rvert$. Một tập $K$ cỡ $j$ chứa $\binom{j}{k}$ tập $J$ cỡ $k$, nên tổng bằng $\sum_j (-1)^{j-k} \binom{j}{k} S_j$.
2. Gọi $A_i$ là các hoán vị giữ cố định $i$. Khi đó $S_j = \binom{5}{j} (5 - j)! = 120/j!$. Tổng bằng $60 - 3 \cdot 20 + 6 \cdot 5 - 10 \cdot 1 = 20$, tức là $\binom{5}{2} D_3 = 10 \cdot 2$.
:::

::: solution exr:mob-totient
1. $\varphi(360) = 360 \cdot \frac12 \cdot \frac23 \cdot \frac45 = 96$.
2. $\mu(d)^2$ bằng 1 với các ước không có ước chính phương và bằng 0 với các ước còn lại. Các ước không có ước chính phương là tích các tập con của $r$ số nguyên tố, và có $2^r$ ước như vậy.
3. Các ước của $p^a$ với $\mu \ne 0$ là $1$ và $p$, nên $g(p^a) = 1 - \varphi(p) = 2 - p$. Nếu $\gcd(m, n) = 1$, mỗi ước của $mn$ có dạng $d e$ với $d \mid m$, $e \mid n$, theo đúng một cách, và $\mu(de) \varphi(de) = \mu(d) \varphi(d) \, \mu(e) \varphi(e)$. Vậy tổng tách thành một tích.
:::

::: solution exr:mob-lyndon-six
1. $000001$, $000011$, $000101$, $000111$, $001011$, $001101$, $001111$, $010111$, $011111$.
2. $011 \cdot 01 \cdot 0011 \cdot 001011 \cdot 0$. Các nhân tử là các từ Lyndon, và chúng giảm dần theo thứ tự từ điển.
3. Các số đếm với $n = 1, \dots, 8$ là $3, 3, 8, 18, 48, 116, 312, 810$, đúng như @eq:mob-lyndon cho.
:::

::: solution exr:mob-zeta-chains
1. $2 \delta - \zeta = \delta - \eta$ có 1 trên đường chéo, nên nó khả nghịch theo @thm:mob-incidence-inverse. Trên $[s, t]$ các lũy thừa $\eta^i$ triệt tiêu với $i > \ell$, và $(\delta - \eta) \sum_{i=0}^{\ell} \eta^i = \delta - \eta^{\ell + 1}$. Vậy nghịch đảo là $\sum_i \eta^i$ trên $[s, t]$, và giá trị của nó tại $(s, t)$ là $\sum_i c_i$, số tất cả các xích.
2. Một xích độ dài $i$ từ $\varnothing$ đến $[n]$ thêm các phần tử thành $i$ nhóm khác rỗng, theo thứ tự. Đây là một phân hoạch tập hợp có thứ tự của $[n]$, và tổng số là số Fubini $1, 1, 3, 13, 75, \dots$.
3. Một xích từ 0 đến $n$ là một cách chọn các phần tử bên trong của nó, một tập con của $\{1, \dots, n - 1\}$, nên có $2^{n-1}$ xích. Theo phần 1, số đó bằng $\sum_i \binom{n-1}{i-1} = 2^{n-1}$, vì $\eta^i(0, n) = \binom{n-1}{i-1}$.
:::

::: hint exr:mob-partition-egf
Ở phần 1, dùng @prop:mob-partition-intervals cho $[\hat{0}, \sigma]$ và @thm:mob-product. Ở phần 2, @eq:mob-recursion cho tổng các $\mu(\hat{0}, \sigma)$ trên $\sigma \in \Pi_n$. Tổng đó bằng 1 với $n = 1$ và bằng 0 với $n \ge 2$. Lấy một tích các trọng số $m_{\lvert B \rvert}$ trên các khối, và lấy tổng trên các phân hoạch tập hợp của $[n]$. Theo chứng minh của công thức mũ với trọng số thay cho số đếm, kết quả bằng $n!$ nhân với hệ số của $x^n$ trong $\exp M(x)$.
:::

::: hint exr:mob-subspace-recursion
Ở phần 1, các đoạn $[\{\mathbf{0}\}, W]$ với $\dim W = j$ là các bản sao của $L_j(p)$, và có $\binom{k}{j}_p$ đoạn như vậy. Ở phần 2, thừa số $1 + q^0 x$ triệt tiêu tại $x = -1$. Với các mặt phẳng của $\mathbb{F}_2^4$, tổng bằng $\binom{4}{2}_2 \cdot 2 = 35 \cdot 2 = 70$.
:::

::: hint exr:mob-hall-fubini
Ở phần 1 các số là $c_1 = 1$, $c_2 = 13$ và $c_3 = 18$, và $-1 + 13 - 18 = -6$. Ở phần 2, chuỗi của các phân hoạch tập hợp có thứ tự với $u$ đánh dấu các khối là $1/(1 - u (\exp x - 1))$, và $u = -1$ cho $\exp(-x)$. Ở phần 3 đáp số là $m - 1$.
:::

::: hint exr:mob-forests
Một đồ thị không có cạnh nối các khối của $\sigma$ là một rừng khi và chỉ khi phần của nó trên mỗi khối là một rừng. Các rừng có các thành phần đúng bằng các khối của $\hat{1}$ là các cây. Với $n = 4$ tổng bằng $38 - (4 \cdot 7 + 3 \cdot 4) + 2 \cdot 6 \cdot 2 - 6 = 16 = 4^2$.
:::

::: hint exr:mob-weisner
Ở phần 1, viết $\delta(x \vee a, \hat{1}) = \sum_{y \ge x \vee a} \mu(y, \hat{1})$, nhân với $\mu(\hat{0}, x)$ và lấy tổng trên mọi $x$. Đổi thứ tự lấy tổng: $y \ge x \vee a$ nghĩa là $y \ge a$ và $y \ge x$, và $\sum_{x \le y} \mu(\hat{0}, x) = \delta(\hat{0}, y)$ bằng 0 với $y \ge a > \hat{0}$. Ở phần 3, các $x$ với $x \wedge a = \hat{0}$ là $\hat{0}$ và $n - 1$ cặp $\{i, n\}$, và $[\{i, n\}, \hat{1}] \cong \Pi_{n-1}$.
:::

::: hint exr:mob-hall-generators
Ở phần 1, các bộ trong $W^s$ được phân loại theo bao tuyến tính của chúng. Phần 2 là @thm:mob-inversion-below cùng với @thm:mob-subspace và @thm:qan-subspace-count. Ở phần 3, ma trận $k \times s$ có các cột $\mathbf{v}_i$ có hạng $k$, nên các hàng của nó độc lập trong $\mathbb{F}_p^s$; dùng @eq:qan-independent. Cả hai công thức đều cho $42$. Ở phần 4, phân loại các $k \in [n]$ theo $\gcd(k, n)$, và nghịch đảo từ trên xuống trong $D_n$.
:::

::: hint exr:mob-rota-chromatic
Đi theo chứng minh của @thm:mob-partition-lattice bên trong $L_G$. Số các ánh xạ hằng trên các khối của $\sigma$ là $x^{\lvert \sigma \rvert}$, và các ánh xạ với $\kappa(h) = \hat{0}$ là các cách tô màu đúng. Với đường đi, $L_G$ gồm $\hat{0}$, các phân hoạch $\{1, 2\} \{3\}$ và $\{1\} \{2, 3\}$, và $\hat{1}$, với các giá trị $1, -1, -1, 1$. Tổng bằng $x^3 - 2 x^2 + x$.
:::

::: hint exr:mob-crapo
Trong $B_3$, phần bù duy nhất của $\{1\}$ là $\{2, 3\}$, và công thức cho $1 \cdot (-1) = -1$. Ở phần 2 tổng là rỗng. Ở phần 3, một phần bù $y$ của $p$ cần $\operatorname{lcm}(p, y) = n$, nên $p^2 \mid y$, và khi đó $\gcd(p, y) = p$. Ở phần 4, các phần bù của $\{1, 2\} \{3\}$ là hai phân hoạch có một cặp còn lại, và công thức cho $1 + 1 = 2$.
:::
