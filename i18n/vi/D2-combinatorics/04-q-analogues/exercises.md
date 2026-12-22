---
title: Bài tập
source: content/D2-combinatorics/04-q-analogues/exercises.md
source_hash: "2f4919dc"
translator: agent
reviewed_by: ""
---

::: exercise exr:qan-small-factorials {level=1}
1. Khai triển $[n]_q!$ với $n \le 5$. Kiểm tra rằng bậc là $\binom{n}{2}$, các hệ số có tổng $n!$ và đọc như nhau theo cả hai chiều.
2. Chứng minh $[mn]_q = [m]_q \, [n]_{q^m}$ với $m, n \ge 1$.
:::

::: exercise exr:qan-recurrence-rows {level=1 compute=true}
1. Tính hàng 7 của @fig:qan-q-pascal theo @eq:qan-pascal-1, với $k \le 3$.
2. Kiểm tra $\binom{7}{3}_q$ theo @eq:qan-pascal-2 và bằng `Gaussian` của `examples/D2/qbinom`.
:::

::: exercise exr:qan-box-count {level=1}
Liệt kê các phân hoạch của 4 nằm vừa hộp $3 \times 3$, và tìm hệ số của $q^4$ trong $\binom{6}{3}_q$ ở @fig:qan-q-pascal. Làm tương tự với các phân hoạch của 3.
:::

::: exercise exr:qan-small-subspaces {level=1 compute=true}
1. Liệt kê các không gian con số chiều 1 và 2 của $\mathbb{F}_3^2$, và kiểm tra số lượng của chúng bằng @thm:qan-subspace-count.
2. Liệt kê 7 mặt phẳng của $\mathbb{F}_2^3$ dưới dạng tập vectơ, mỗi mặt phẳng cho bởi một phương trình $a_1 x_1 + a_2 x_2 + a_3 x_3 = 0$.
3. Chạy `CountSubspaces` của `examples/D2/qbinom` với $p = 2$ và $n = 5$, và so sánh với $\binom{5}{k}_2$.
:::

::: exercise exr:qan-pascal-rules {level=2 lean=true}
1. Chứng minh cả hai quy tắc của @thm:qan-pascal từ định nghĩa @eq:qan-gaussian, bằng @eq:qan-q-add.
2. Trừ hai quy tắc cho nhau, và suy ra $[k]_q \binom{n-1}{k}_q = [n - k]_q \binom{n-1}{k-1}_q$ với $1 \le k \le n - 1$.
:::

::: exercise exr:qan-vandermonde-proof {level=2}
1. Chứng minh $\binom{m + n}{k}_q = \sum_j q^{(m - j)(k - j)} \binom{m}{j}_q \binom{n}{k - j}_q$ bằng cách cắt từ sau $n$ chữ đầu tiên của nó.
2. Suy ra $\sum_{j=0}^{n} q^{j^2} \binom{n}{j}_q^2 = \binom{2n}{n}_q$. Tại $q = 1$ đẳng thức này nói gì?
:::

::: exercise exr:qan-gl2 {level=2 compute=true}
1. Tính $|\mathrm{GL}_2(\mathbb{F}_p)|$ với $p = 2, 3, 5$ theo @eq:qan-gl-order, và kiểm tra các giá trị bằng `CountGL` của `examples/D2/qbinom`.
2. Gọi $\mathrm{SL}_2(\mathbb{F}_p)$ là tập các ma trận $2 \times 2$ có định thức 1. Chứng minh rằng với mỗi $d \ne 0$, ánh xạ $A \mapsto \begin{bmatrix} d & 0 \\ 0 & 1 \end{bmatrix} A$ là một song ánh từ các ma trận có định thức 1 đến các ma trận có định thức $d$. Suy ra $|\mathrm{SL}_2(\mathbb{F}_p)| = p (p^2 - 1)$.
:::

::: exercise exr:qan-containing-line {level=2}
1. Cho $W$ là một không gian con số chiều $i$ của $\mathbb{F}_p^n$. Chứng minh rằng số không gian con số chiều $k \ge i$ chứa $W$ là $\binom{n - i}{k - i}_p$. Đếm các cặp gồm một cơ sở có thứ tự của $W$ được mở rộng thành các vectơ độc lập $\mathbf{v}_1, \dots, \mathbf{v}_k$, như trong chứng minh của @thm:qan-subspace-count.
2. Cho $U$ có số chiều $k$. Chứng minh rằng số không gian con $W$ số chiều $n - k$ với $U \cap W = \{\mathbf{0}\}$ là $p^{k(n - k)}$. Đếm các dãy $n - k$ vectơ độc lập với $U$ và với nhau.
:::

::: exercise exr:qan-minus-one {level=2}
Chứng minh rằng $\binom{n}{k}_{-1} = 0$ khi $n$ chẵn và $k$ lẻ, và trong các trường hợp còn lại $\binom{n}{k}_{-1} = \binom{\lfloor n/2 \rfloor}{\lfloor k/2 \rfloor}$. Dùng @eq:qan-pascal-1 tại $q = -1$ và quy nạp theo $n$.
:::

::: exercise exr:qan-rref-proof {level=3}
1. Phân loại các ma trận $k \times n$ ở dạng bậc thang rút gọn với $k$ phần tử trụ trên $\mathbb{F}_p$ theo việc cột $n$ có chứa một phần tử trụ hay không. Chứng minh rằng hai lớp có $\binom{n-1}{k-1}_p$ và $p^k \binom{n-1}{k}_p$ phần tử. Điều này chứng minh @eq:qan-pascal-1 tại $q = p$ bằng không gian con.
2. Với một không gian con $U$ của $\mathbb{F}_p^n$, gọi $U^{\perp}$ là tập các $\mathbf{x}$ với $\mathbf{u} \cdot \mathbf{x} = 0$ với mọi $\mathbf{u} \in U$. Chứng minh rằng $\dim U^{\perp} = n - \dim U$ và $(U^{\perp})^{\perp} = U$, và suy ra đẳng thức đầu tiên của @eq:qan-symmetry tại $q = p$.
:::

::: exercise exr:qan-cauchy-induction {level=3 lean=true}
Đặt $P_n(x) = \prod_{i=0}^{n-1} (1 + q^i x)$. Chứng minh rằng $P_n(x) = (1 + x) \, P_{n-1}(qx)$, và dùng điều đó cùng quy tắc thứ nhất @eq:qan-pascal-1 để đưa ra một chứng minh thứ hai của @thm:qan-q-binomial-theorem bằng quy nạp.
:::

::: exercise exr:qan-alternating-sum {level=3 lean=true}
1. Chứng minh rằng $\sum_{k=0}^{n} (-1)^k q^{\binom{k}{2}} \binom{n}{k}_q = 0$ với $n \ge 1$.
2. Chứng minh rằng $\sum_{k=0}^{n} (-1)^k \binom{n}{k}_q = 0$ với $n$ lẻ. Tính tổng này với $n = 2$ và $n = 4$.
:::

::: lean exr:qan-alternating-sum
:::

::: exercise exr:qan-euler-products {level=3}
1. Đặt $F(x) = \prod_{i \ge 0} (1 + q^i x) = \sum_k a_k x^k$. Chứng minh rằng $F(x) = (1 + x) F(qx)$, suy ra $(1 - q^k) a_k = q^{k-1} a_{k-1}$, và chứng minh lại @eq:qan-euler-distinct.
2. Chứng minh @eq:qan-euler-all theo cùng cách từ $G(x) = \prod_{i \ge 0} (1 - q^i x)^{-1}$.
3. Nhân @eq:qan-euler-distinct với $-x$ thay cho $x$ với @eq:qan-euler-all, và suy ra $\sum_{j + k = m} (-1)^j q^{\binom{j}{2}} / ((q)_j \, (q)_k) = 0$ với $m \ge 1$.
:::

::: exercise exr:qan-galois-numbers {level=3 compute=true}
Đặt $G_n(q) = \sum_{k=0}^{n} \binom{n}{k}_q$, để $G_n(p)$ là số tất cả các không gian con của $\mathbb{F}_p^n$.

1. Chứng minh $(q^k - 1) \binom{n}{k}_q = (q^n - 1) \binom{n-1}{k-1}_q$.
2. Suy ra $G_{n+1}(q) = 2 G_n(q) + (q^n - 1) G_{n-1}(q)$ từ @eq:qan-pascal-1.
3. Tính $G_n(2)$ với $n \le 6$, và kiểm tra $G_4(2)$ so với `CountSubspaces`.
:::

::: exercise exr:qan-unimodal {level=4 source=sylvester1878b}
Gọi một đa thức $a_0 + a_1 q + \dots + a_d q^d$ với $a_d \ne 0$ và các hệ số không âm là đơn đỉnh đối xứng khi $a_i = a_{d-i}$ với mọi $i$ và các hệ số đơn đỉnh.

1. Chứng minh rằng một đa thức đơn đỉnh đối xứng là một tổng, với hệ số không âm, của các đa thức $q^i (1 + q + \dots + q^{d - 2i})$ với $0 \le 2i \le d$.
2. Chứng minh rằng tích của hai đa thức đơn đỉnh đối xứng là đơn đỉnh đối xứng. Suy ra $[n]_q!$ đơn đỉnh đối xứng.
3. Thương @eq:qan-gaussian không phải là một tích dạng này. Dùng @thm:qan-unimodal và @eq:qan-multinomial-product để chứng minh rằng mỗi hệ số $q$-đa thức đều đơn đỉnh đối xứng.
:::

::: exercise exr:qan-symmetric-matrices {level=4 compute=true source=macwilliams1969}
Gọi $N_n$ là số ma trận đối xứng khả nghịch $n \times n$ trên $\mathbb{F}_2$, và $M_n$ là số ma trận đối xứng có hạng $n - 1$.

1. Viết một ma trận đối xứng dưới dạng $A = \begin{bmatrix} B & \mathbf{b} \\ \mathbf{b}^{\mathsf T} & c \end{bmatrix}$ với $B$ có cỡ $n - 1$. Chứng minh rằng $N_n = 2^{n-1} (N_{n-1} + M_{n-1})$.
2. Đếm bằng máy tính để kiểm tra $N_n = 2^{n(n+1)/2} \prod_{i=1}^{\lceil n/2 \rceil} (1 - 2^{1 - 2i})$ với $n \le 5$, và chứng minh đẳng thức này.
:::

::: exercise exr:qan-q-lucas {level=4}
Cho $\omega$ là một số phức với $\omega^d = 1$ và $\omega^j \ne 1$ với $0 < j < d$. Viết $n = ad + b$ và $k = cd + e$ với $0 \le b, e < d$. Chứng minh định lý $q$-Lucas
$$ \binom{n}{k}_{\omega} = \binom{a}{c} \binom{b}{e}_{\omega} . $$
Bắt đầu từ $\prod_{i=0}^{d-1} (1 + \omega^i x) = 1 - (-x)^d$ và @eq:qan-q-binomial tại $q = \omega$. Với $d = 2$ định lý cho điều gì?
:::
