---
title: Bài tập
source: content/D2-combinatorics/09-mobius-inversion/exercises.md
source_hash: "bef48544"
translator: agent
reviewed_by: ""
---

::: exercise exr:mob-hasse-small {level=1}
1. Vẽ biểu đồ Hasse của $D_{30}$ và $B_3$, và cho một đẳng cấu giữa chúng.
2. Liệt kê các đoạn $[s, t]$ của $D_{12}$ có đúng 4 phần tử, và cho biết đoạn nào trong số đó là xích.
3. Tìm mọi phản xích của $D_{12}$ có 2 phần tử.
:::

::: exercise exr:mob-mu-small {level=1 lean=true}
1. Tính $\mu(\hat{0}, t)$ với mỗi $t$ trong tập sắp thứ tự gồm $\hat{0}$, hai nguyên tử $a, b$, hai phần tử $c, d$ mà mỗi phần tử phủ cả $a$ lẫn $b$, và $\hat{1}$ nằm trên $c$ và $d$.
2. Tính $\mu(\hat{0}, \hat{1})$ cho tập sắp thứ tự gồm $\hat{0}$, một xích $a < b$, một phần tử $c$, và $\hat{1}$, trong đó $a$ và $c$ phủ $\hat{0}$ còn $\hat{1}$ phủ $b$ và $c$.
3. Kiểm tra cả hai đáp số bằng @thm:mob-hall.
:::

::: exercise exr:mob-d36 {level=1}
1. Tìm số phần tử của mỗi hạng trong $D_{36}$.
2. Tính $\mu(1, d)$ với 9 ước $d$ của 36, một lần bằng @eq:mob-recursion và một lần bằng @thm:mob-divisor, và kiểm tra rằng tổng các giá trị bằng 0.
3. Chứng tỏ rằng đoạn $[2, 36]$ đẳng cấu với $D_{18}$, và tìm $\mu(2, 36)$.
:::

::: exercise exr:mob-pi4 {level=1 compute=true}
1. Kiểm tra rằng $\Pi_4$ có $1, 6, 7, 1$ phần tử hạng $0, 1, 2, 3$.
2. Kiểm tra các giá trị $\mu(\hat{0}, \sigma)$ trong @fig:mob-opening bằng @eq:mob-partition-mu, và kiểm tra rằng tổng các giá trị của mỗi hạng bằng $(-1)^{4-k} c(4, k)$.
3. Chạy `Partitions` và `Mobius` của `examples/D2/poset` với $n = 5$ và $n = 6$, và so sánh $\mu(\hat{0}, \hat{1})$ với @thm:mob-partition-lattice.
:::

::: exercise exr:mob-mirsky {level=2}
Cho $P$ là một tập sắp thứ tự hữu hạn trong đó xích dài nhất có $k$ phần tử. Với $t \in P$, gọi $h(t)$ là số phần tử của xích dài nhất có phần tử lớn nhất là $t$.

1. Chứng tỏ rằng nếu $s < t$, thì $h(s) < h(t)$.
2. Suy ra rằng các tập $\{t : h(t) = j\}$, với $j = 1, \dots, k$, là $k$ phản xích phủ $P$, và rằng không thể phủ $P$ bằng ít phản xích hơn.
3. Chứng tỏ rằng một tập sắp thứ tự có $mn + 1$ phần tử có một xích gồm $m + 1$ phần tử hoặc một phản xích gồm $n + 1$ phần tử.
:::

::: exercise exr:mob-chains-product {level=2}
1. Tìm $\mu((i, j), (i', j'))$ trong $C_a \times C_b$ với mọi $(i, j) \le (i', j')$.
2. Chứng tỏ rằng các xích tối đại của $C_a \times C_b$ là các đường đi trên lưới từ $(0, 0)$ đến $(a, b)$, và đếm chúng.
3. Đếm các xích tối đại của $D_n$ với $n = p_1^{a_1} \cdots p_r^{a_r}$.
:::

::: exercise exr:mob-ie-exactly {level=2}
Cho $A_1, \dots, A_n$ là các tập con của một tập hữu hạn $U$, và gọi $S_j$ là tổng các $\lvert A_J \rvert$ trên các $J \subseteq [n]$ cỡ $j$.

1. Dùng công thức cho $f(J)$ trong chứng minh của @prop:mob-inclusion-exclusion để chứng tỏ rằng số phần tử của $U$ nằm trong đúng $k$ tập là $\sum_{j \ge k} (-1)^{j-k} \binom{j}{k} S_j$.
2. Tìm theo cách này số các hoán vị của $[5]$ có đúng 2 điểm bất động.
:::

::: exercise exr:mob-totient {level=2 lean=true}
1. Tính $\varphi(360)$ bằng @prop:mob-totient-sum.
2. Chứng tỏ rằng $\sum_{d \mid n} \mu(d)^2 = 2^r$, trong đó $r$ là số thừa số nguyên tố của $n$.
3. Cho $g(n) = \sum_{d \mid n} \mu(d) \, \varphi(d)$. Chứng tỏ rằng $g(p^a) = 2 - p$ với $a \ge 1$, và rằng $g(mn) = g(m) g(n)$ khi $\gcd(m, n) = 1$.
:::

::: lean exr:mob-totient
:::

::: exercise exr:mob-lyndon-six {level=2 compute=true}
1. Liệt kê 9 từ Lyndon nhị phân độ dài 6.
2. Tìm phân tích Lyndon của $0110100110010110$ bằng @alg:mob-duval.
3. Chạy `LyndonWords` của `examples/D2/poset` với $k = 3$ và $n \le 8$, và so sánh các số đếm với @eq:mob-lyndon.
:::

::: exercise exr:mob-zeta-chains {level=2}
Cho $P$ là một tập sắp thứ tự hữu hạn địa phương, và đặt $\eta = \zeta - \delta$.

1. Chứng tỏ rằng $2 \delta - \zeta$ khả nghịch trong $I(P)$, và rằng $(2 \delta - \zeta)^{-1}(s, t)$ là số tất cả các xích từ $s$ đến $t$, với mọi độ dài.
2. Trong $B_n$, chứng tỏ rằng số các xích từ $\varnothing$ đến $[n]$ là số Fubini của Chương 8.
3. Trong xích $C_n$, tìm số các xích từ $0$ đến $n$ bằng hai cách.
:::

::: exercise exr:mob-partition-egf {level=3}
Cho $m_n = \mu(\hat{0}, \hat{1})$ trong $\Pi_n$, và cho $M(x) = \sum_{n \ge 1} m_n x^n/n!$.

1. Chứng tỏ rằng $\mu(\hat{0}, \sigma) = \prod_{B \in \sigma} m_{\lvert B \rvert}$, mà không dùng @thm:mob-partition-lattice.
2. Dùng @eq:mob-recursion và @thm:lbl-exponential-formula để chứng tỏ rằng $\exp M(x) = 1 + x$.
3. Suy ra lại @thm:mob-partition-lattice.
:::

::: exercise exr:mob-subspace-recursion {level=3}
Cho $m_k = \mu(\{\mathbf{0}\}, \mathbb{F}_p^k)$.

1. Chứng tỏ rằng $\sum_{j=0}^{k} \binom{k}{j}_p m_j = 0$ với $k \ge 1$, với $m_0 = 1$.
2. Đặt $x = -1$ trong @eq:qan-q-binomial để chứng tỏ rằng $m_j = (-1)^j p^{\binom{j}{2}}$ thỏa mãn các phương trình này.
3. Suy ra @thm:mob-subspace bằng quy nạp theo $k$, và tìm tổng các $\mu(\{\mathbf{0}\}, W)$ trên các mặt phẳng $W$ của $\mathbb{F}_2^4$.
:::

::: exercise exr:mob-hall-fubini {level=3}
1. Đếm các xích từ $\hat{0}$ đến $\hat{1}$ trong $\Pi_4$ theo độ dài của chúng, và kiểm tra @eq:mob-hall.
2. Chứng minh $\sum_{i} (-1)^i \, i! \, S(k, i) = (-1)^k$ bằng hàm sinh mũ của các phân hoạch tập hợp có thứ tự, đếm theo số khối của chúng.
3. Một tập sắp thứ tự có $\hat{0}$, $\hat{1}$ và $m$ phần tử nằm giữa chúng, không có hai phần tử nào trong số đó so sánh được. Tìm $\mu(\hat{0}, \hat{1})$ bằng @eq:mob-hall.
:::

::: exercise exr:mob-forests {level=3 compute=true}
Một rừng là một đồ thị không có chu trình. Số các rừng trên $[n]$ là $1, 2, 7, 38$ với $n = 1, 2, 3, 4$.

1. Giải thích vì sao lập luận của @prop:mob-connected-graphs cho số các cây trên $[n]$ bằng tổng các $\mu(\tau, \hat{1})$ nhân với tích các số rừng của các khối của $\tau$.
2. Tính số các cây trên $[4]$ theo cách này, và so sánh với công thức Cayley.
3. Chạy `ConnectedByInversion` của `examples/D2/poset` với $n \le 6$, và sửa nó để đếm các cây từ các số rừng $1, 2, 7, 38, 291, 2932$.
:::

::: exercise exr:mob-weisner {level=4 source=weisner1935}
L. Weisner nghiên cứu phép nghịch đảo các tổng trên một dàn năm 1935. Cho $L$ là một dàn hữu hạn.

1. Cho $a \ne \hat{0}$. Chứng minh rằng $\sum_{x : x \vee a = \hat{1}} \mu(\hat{0}, x) = 0$.
2. Đảo ngược thứ tự để chứng tỏ rằng $\sum_{x : x \wedge a = \hat{0}} \mu(x, \hat{1}) = 0$ khi $a \ne \hat{1}$.
3. Trong $\Pi_n$, lấy $a = [n - 1] \, \{n\}$ trong dạng thứ hai. Chứng tỏ rằng $\mu(\hat{0}, \hat{1}) = -(n - 1) \, \mu_{\Pi_{n-1}}(\hat{0}, \hat{1})$, và suy ra @thm:mob-partition-lattice.
:::

::: exercise exr:mob-hall-generators {level=4 source=hall1936}
P. Hall đếm các bộ phần tử sinh ra một nhóm hữu hạn bằng nghịch đảo Möbius trên các nhóm con của nó. Đây là trường hợp của một không gian vectơ. Cho $V = \mathbb{F}_p^k$ và $s \ge 1$.

1. Gọi $f(W)$ là số các bộ $(\mathbf{v}_1, \dots, \mathbf{v}_s)$ gồm các vectơ của $V$ có bao tuyến tính là $W$. Chứng tỏ rằng $\sum_{Z \subseteq W} f(Z) = p^{s \dim W}$.
2. Suy ra rằng $f(V) = \sum_{j=0}^{k} (-1)^{k-j} p^{\binom{k-j}{2}} \binom{k}{j}_p \, p^{sj}$.
3. Chứng tỏ trực tiếp rằng $f(V) = (p^s - 1)(p^s - p) \cdots (p^s - p^{k-1})$, và kiểm tra hai công thức với $p = 2$, $k = 2$ và $s = 3$.
4. Thay các không gian con bằng các ước của $n$ để chứng tỏ rằng số các $k \in [n]$ với $\gcd(k, n) = 1$ bằng $\sum_{d \mid n} \mu(n/d) \, d$.
:::

::: exercise exr:mob-rota-chromatic {level=4 source=rota1964}
G.-C. Rota dùng hàm Möbius để viết đa thức sắc số của một đồ thị. Cho $G$ là một đồ thị trên $[n]$. Một cách tô màu đúng của $G$ bằng $x$ màu là một ánh xạ $h : [n] \to [x]$ cho hai đầu mút của mỗi cạnh các màu khác nhau, và [đa thức sắc số]{.idx} $P_G(x)$ đếm các ánh xạ này. Dàn liên kết $L_G$ của $G$ là tập các phân hoạch $\sigma \in \Pi_n$ mà mỗi khối sinh ra một đồ thị con liên thông của $G$, sắp theo quan hệ mịn hơn.

1. Với một ánh xạ $h : [n] \to [x]$, gọi $\kappa(h)$ là phân hoạch thành các thành phần của đồ thị gồm các cạnh $uv$ của $G$ với $h(u) = h(v)$. Chứng tỏ rằng $\kappa(h) \in L_G$, và rằng $\kappa(h) \ge \sigma$ khi và chỉ khi $h$ hằng trên các khối của $\sigma$.
2. Chứng minh rằng $P_G(x)$ bằng $\sum_{\sigma \in L_G} \mu_{L_G}(\hat{0}, \sigma) \, x^{\lvert \sigma \rvert}$.
3. Tìm $L_G$ và hàm Möbius của nó cho đường đi có các cạnh $\{1, 2\}$ và $\{2, 3\}$, và kiểm tra công thức với $x (x - 1)^2$.
:::

::: exercise exr:mob-crapo {level=4 source=crapo1966}
Trong một dàn hữu hạn, $y$ là một phần bù của $a$ nếu $a \wedge y = \hat{0}$ và $a \vee y = \hat{1}$. H. Crapo chứng minh năm 1966 rằng với mỗi $a$,
$$ \mu(\hat{0}, \hat{1}) = \sum \mu(\hat{0}, y) \, \zeta(y, z) \, \mu(z, \hat{1}) , $$
lấy tổng trên các cặp $(y, z)$ gồm các phần bù của $a$.

1. Kiểm tra công thức trong $B_3$ với $a = \{1\}$.
2. Suy ra rằng $\mu(\hat{0}, \hat{1}) = 0$ nếu có một phần tử không có phần bù.
3. Chứng tỏ rằng trong $D_n$, phần tử $p$ không có phần bù khi $p^2 \mid n$, và so sánh với @thm:mob-divisor.
4. Chứng tỏ rằng trong $\Pi_3$ mỗi phần tử đều có phần bù, và kiểm tra công thức với $a = \{1, 2\} \{3\}$.
:::
