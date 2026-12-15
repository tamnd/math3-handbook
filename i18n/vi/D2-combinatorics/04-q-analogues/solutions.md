---
title: Lời giải
source: content/D2-combinatorics/04-q-analogues/solutions.md
source_hash: "4661bffb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qan-integers
1. $[5]_q! = 1 + 4q + 9q^2 + 15q^3 + 20q^4 + 22q^5 + 20q^6 + 15q^7 + 9q^8 + 4q^9 + q^{10}$, và $1 + 4 + 9 + 15 + 20 + 22 + 20 + 15 + 9 + 4 + 1 = 120$.
2. $[2]_q + q^2 [3]_q = (1 + q) + (q^2 + q^3 + q^4) = [5]_q$.
3. $[3]_2 = 7$, $[3]_3 = 13$ và $[3]_5 = 31$.
:::

::: answer chk:qan-gaussian-binomial
1. $\binom{5}{2}_q = \frac{(1 - q^5)(1 - q^4)}{(1 - q)(1 - q^2)} = (1 + q^2)(1 + q + q^2 + q^3 + q^4)$. Theo quy tắc thứ hai, $\binom{4}{2}_q + q^3 \binom{4}{1}_q = (1 + q + 2q^2 + q^3 + q^4) + (q^3 + q^4 + q^5 + q^6)$. Cả hai cho $1 + q + 2q^2 + 2q^3 + 2q^4 + q^5 + q^6$.
2. Các từ $10001$ và $01010$. Hệ số của $q^3$ là 2.
3. Hệ số là 1. Từ duy nhất có một nghịch thế là $0^{n-k-1} 1 0 1^{k-1}$.
:::

::: answer chk:qan-partitions-in-box
1. Đường đi là E, E, N, N, E, N, E trong hộp có 3 hàng và 4 cột. Các hàng phía trên đường có $3, 2, 2$ ô tính từ trên xuống, nên $\lambda = (3, 2, 2)$. Sau các chữ 1 lần lượt có $3, 3, 1, 0$ chữ 0, và $3 + 3 + 1 = 7 = |\lambda|$.
2. Các phân hoạch có tối đa 2 phần, mỗi phần không lớn hơn 3, là $\emptyset$, $(1)$, $(2)$, $(1, 1)$, $(3)$, $(2, 1)$, $(3, 1)$, $(2, 2)$, $(3, 2)$, $(3, 3)$. Kích thước của chúng cho $1 + q + 2q^2 + 2q^3 + 2q^4 + q^5 + q^6 = \binom{5}{2}_q$.
3. Các số hạng $j = 0, 1, 2$ là $1$, $q (1 + q)^2$ và $q^4$. Tổng là $1 + q + 2q^2 + q^3 + q^4 = \binom{4}{2}_q$.
:::

::: answer chk:qan-subspaces
1. $(8 - 1)(8 - 2)(8 - 4) = 168$.
2. Cộng vectơ thứ hai vào vectơ thứ nhất: các hàng $(1, 0, 1)$ và $(0, 1, 1)$. Các phần tử trụ nằm ở cột 1 và cột 2, và @eq:qan-free-row cho $\lambda = (1, 1)$.
3. Các phần tử tự do nằm ở các vị trí $(1, 2)$, $(1, 4)$ và $(2, 4)$. Vậy có $3^3 = 27$ không gian con, với $\lambda = (2, 1)$.
:::

::: answer chk:qan-binomial-theorem
1. Tích là $1 + (1 + q + q^2 + q^3) x + (q + q^2 + 2q^3 + q^4 + q^5) x^2 + (q^3 + q^4 + q^5 + q^6) x^3 + q^6 x^4$. Đây là $\sum_k q^{\binom{k}{2}} \binom{4}{k}_q x^k$.
2. Chỉ có $S = \{1, 3\}$.
3. Ở vế trái, các cặp thừa số $q^i x$ với $i_1 \le i_2$ và $i_1 + i_2 = 3$ là $(0, 3)$ và $(1, 2)$. Ở vế phải, $1/((1 - q)(1 - q^2))$ đếm các phân hoạch của 3 thành các phần 1 và 2, đó là $1 + 1 + 1$ và $1 + 2$. Cả hai vế đều cho 2.
:::

::: answer chk:qan-chains
1. $[3]_3! = 1 \cdot 4 \cdot 13 = 52$.
2. $\binom{3}{2}_q \binom{4}{1}_q = (1 + q + q^2)(1 + q + q^2 + q^3) = 1 + 2q + 3q^2 + 3q^3 + 2q^4 + q^5$. Tại $q = 1$ giá trị này là $12 = 4!/(1! \, 2! \, 1!)$.
3. Một xích là một cách chọn mặt phẳng $V_1$, nên có 7 xích. Phần 2 cho $\binom{3}{2, 1}_2 = \binom{3}{2}_2 = 7$.
:::

## Bài tập

::: solution exr:qan-small-factorials
1. Các giai thừa là $1$, $1 + q$, $1 + 2q + 2q^2 + q^3$, $1 + 3q + 5q^2 + 6q^3 + 5q^4 + 3q^5 + q^6$, và $[5]_q!$ từ @chk:qan-integers. Các bậc $0, 1, 3, 6, 10$ là $\binom{n}{2}$, và tổng các hệ số là $n!$.
2. Viết mỗi $i$ với $0 \le i < mn$ dưới dạng $i = a + m b$ với $0 \le a < m$ và $0 \le b < n$. Đây là một song ánh, nên $[mn]_q = \sum_a q^a \sum_b (q^m)^b = [m]_q \, [n]_{q^m}$.
:::

::: solution exr:qan-recurrence-rows
1. $\binom{7}{1}_q = [7]_q$, $\binom{7}{2}_q = 1 + q + 2q^2 + 2q^3 + 3q^4 + 3q^5 + 3q^6 + 2q^7 + 2q^8 + q^9 + q^{10}$, và $\binom{7}{3}_q$ có các hệ số $1, 1, 2, 3, 4, 4, 5, 4, 4, 3, 2, 1, 1$.
2. $\binom{6}{3}_q$ có các hệ số $1, 1, 2, 3, 3, 3, 3, 2, 1, 1$, và $q^4 \binom{6}{2}_q$ cộng thêm $1, 1, 2, 2, 3, 2, 2, 1, 1$ vào các hệ số của $q^4, \dots, q^{12}$. Tổng là hàng của phần 1.
:::

::: solution exr:qan-box-count
Các phân hoạch của 4 có tối đa 3 phần, mỗi phần không lớn hơn 3, là $(3, 1)$, $(2, 2)$ và $(2, 1, 1)$. Hệ số của $q^4$ trong $\binom{6}{3}_q$ là 3. Các phân hoạch của 3 là $(3)$, $(2, 1)$ và $(1, 1, 1)$, và cả ba đều nằm vừa hộp, nên hệ số của $q^3$ cũng là 3.
:::

::: solution exr:qan-small-subspaces
1. Các đường thẳng của $\mathbb{F}_3^2$ được sinh bởi $(1, 0)$, $(0, 1)$, $(1, 1)$ và $(1, 2)$, tức $\binom{2}{1}_3 = 4$. Mặt phẳng duy nhất là $\mathbb{F}_3^2$.
2. Mỗi $\mathbf{a}$ khác không cho mặt phẳng $\mathbf{a} \cdot \mathbf{x} = 0$. Ví dụ $x_1 = 0$ cho $\{000, 010, 001, 011\}$, và $x_1 + x_2 + x_3 = 0$ cho $\{000, 110, 101, 011\}$.
3. Các số đếm là $1, 31, 155, 155, 31, 1$.
:::

::: solution exr:qan-pascal-rules
1. Quy đồng các số hạng của quy tắc thứ nhất với mẫu $[k]_q! \, [n - k]_q!$. Tử số của tổng là $[n - 1]_q! \, ([k]_q + q^k [n - k]_q)$. Theo @eq:qan-q-add, biểu thức trong ngoặc là $[n]_q$, nên tổng là $\binom{n}{k}_q$. Quy tắc thứ hai cho $[n - k]_q + q^{n-k} [k]_q = [n]_q$ theo cùng cách.
2. Hiệu của hai quy tắc là $(1 - q^{n-k}) \binom{n-1}{k-1}_q - (1 - q^k) \binom{n-1}{k}_q = 0$. Chia cho $1 - q$.
:::

::: solution exr:qan-vandermonde-proof
1. Giả sử $n$ chữ đầu chứa $k - j$ chữ 1 và $m$ chữ cuối chứa $j$ chữ 1. Các nghịch thế bên trong hai phần cho $\binom{n}{k-j}_q \binom{m}{j}_q$. Mỗi chữ trong $k - j$ chữ 1 của phần đầu đứng trước mỗi chữ trong $m - j$ chữ 0 của phần sau, điều này cho thừa số $q^{(m-j)(k-j)}$.
2. Lấy $m = n = k$, dùng $\binom{n}{n-j}_q = \binom{n}{j}_q$ và thay $j$ bằng $n - j$. Tại $q = 1$ đây là $\sum_j \binom{n}{j}^2 = \binom{2n}{n}$.
:::

::: solution exr:qan-gl2
1. $(p^2 - 1)(p^2 - p)$ cho $6$, $48$ và $480$.
2. Gọi $D$ là ma trận đường chéo. Khi đó $\det (DA) = d \det A$, và phép nhân với $D^{-1}$ là ánh xạ ngược. Vậy cả $p - 1$ giá trị khác không của định thức xuất hiện cùng số lần, và $|\mathrm{SL}_2(\mathbb{F}_p)| = (p^2 - 1)(p^2 - p)/(p - 1) = p (p^2 - 1)$.
:::

::: solution exr:qan-containing-line
1. Cố định một cơ sở có thứ tự của $W$. Số cách mở rộng nó thành các vectơ độc lập $\mathbf{v}_1, \dots, \mathbf{v}_k$ là $(p^n - p^i) \cdots (p^n - p^{k-1})$. Mỗi $U \supseteq W$ số chiều $k$ xuất hiện $(p^k - p^i) \cdots (p^k - p^{k-1})$ lần. Thương là $\prod_{j=i}^{k-1} (p^{n-j} - 1)/(p^{k-j} - 1) = \binom{n-i}{k-i}_p$.
2. Số dãy $\mathbf{w}_1, \dots, \mathbf{w}_{n-k}$ với $\mathbf{w}_j$ nằm ngoài bao tuyến tính của $U$ và $\mathbf{w}_1, \dots, \mathbf{w}_{j-1}$ là $(p^n - p^k) \cdots (p^n - p^{n-1})$. Mỗi $W$ như vậy có $(p^{n-k} - 1) \cdots (p^{n-k} - p^{n-k-1})$ cơ sở có thứ tự. Thương là $\prod_{j=0}^{n-k-1} p^{k+j}/p^j = p^{k(n-k)}$.
:::

::: solution exr:qan-minus-one
Tại $q = -1$ quy tắc trở thành $\binom{n}{k}_{-1} = \binom{n-1}{k-1}_{-1} + (-1)^k \binom{n-1}{k}_{-1}$. Cho $n = 2m$. Với $k = 2c + 1$ hai số hạng là $\binom{m-1}{c}$ và $-\binom{m-1}{c}$, có tổng 0. Với $k = 2c$ tổng là $\binom{m-1}{c-1} + \binom{m-1}{c} = \binom{m}{c}$. Cho $n = 2m + 1$. Khi đó $n - 1$ chẵn, và số hạng có chỉ số dưới lẻ bằng 0. Còn lại $\binom{m}{c}$ với $k = 2c$ và với $k = 2c + 1$.
:::

::: hint exr:qan-rref-proof
1. Nếu cột $n$ chứa một phần tử trụ, đó là phần tử trụ cuối cùng, hàng cuối là $(0, \dots, 0, 1)$, và các hàng còn lại tạo thành một ma trận cỡ $(k - 1) \times (n - 1)$. Ngược lại, cột $n$ tự do trong cả $k$ hàng.
2. $U^{\perp}$ là tập nghiệm của $k$ phương trình độc lập, nên có số chiều $n - k$. Phần bù trực giao của nó chứa $U$, và hai số chiều bằng nhau.
:::

::: hint exr:qan-cauchy-induction
Thừa số với $i = 0$ là $1 + x$, và các thừa số còn lại là $P_{n-1}(qx)$. So sánh các hệ số của $x^k$, và dùng $k - 1 + \binom{k-1}{2} = \binom{k}{2}$.
:::

::: hint exr:qan-alternating-sum
1. Đặt $x = -1$ trong @eq:qan-q-binomial. Thừa số với $i = 0$ bằng 0.
2. Theo @eq:qan-symmetry các số hạng ứng với $k$ và $n - k$ triệt tiêu nhau. Với $n = 2$ tổng là $1 - q$, và với $n = 4$ tổng là $(1 - q)(1 - q^3)$.
:::

::: hint exr:qan-euler-products
1. Tách thừa số với $i = 0$ ra. Khi đó $a_k = q^k a_k + q^{k-1} a_{k-1}$ với $a_0 = 1$, và $q^{0 + 1 + \dots + (k-1)} = q^{\binom{k}{2}}$.
2. Ở đây $(1 - x) G(x) = G(qx)$, nên $(1 - q^k) b_k = b_{k-1}$.
3. Tích của hai chuỗi là $\prod_i (1 - q^i x) / (1 - q^i x) = 1$.
:::

::: hint exr:qan-galois-numbers
1. Cả hai vế bằng $(q - 1) [n]_q! / ([k - 1]_q! \, [n - k]_q!)$.
2. Theo @eq:qan-pascal-1, $G_{n+1} = G_n + \sum_k q^k \binom{n}{k}_q$. Viết $q^k = 1 + (q^k - 1)$ và dùng phần 1.
3. Các giá trị là $1, 2, 5, 16, 67, 374, 2825$.
:::

::: hint exr:qan-unimodal
1. Hệ số của $q^i (1 + \dots + q^{d-2i})$ là $a_i - a_{i-1}$.
2. Với $a \le b$, $[a]_q [b]_q = \sum_{t=0}^{a-1} q^t [a + b - 1 - 2t]_q$. Mọi mảnh của một tích có cùng tâm, nên tổng của chúng đơn đỉnh đối xứng.
3. Dùng @eq:qan-multinomial-product và phần 2.
:::

::: hint exr:qan-symmetric-matrices
1. Nếu $B$ khả nghịch, với mỗi $\mathbf{b}$ có đúng một $c$ làm $A$ khả nghịch. Nếu $B$ có hạng $n - 2$, với hạt nhân sinh bởi $\mathbf{v}$, thì $A$ khả nghịch khi và chỉ khi $\mathbf{b} \cdot \mathbf{v} = 1$. Trong các trường hợp còn lại $A$ suy biến.
2. Các giá trị là $1, 4, 28, 448, 13888$. Công thức nói rằng $N_n = 2^n N_{n-1}$ với $n$ chẵn và $N_n = (2^n - 1) N_{n-1}$ với $n$ lẻ. Tìm một hệ thức truy hồi cho $M_n$ với cùng cách chia trường hợp, hoặc xem [@macwilliams1969].
:::

::: hint exr:qan-q-lucas
Gom $n$ thừa số của @eq:qan-q-binomial tại $q = \omega$ thành $a$ khối gồm $d$ thừa số, để tích bằng $(1 - (-x)^d)^a \prod_{i<b} (1 + \omega^i x)$. So sánh các hệ số của $x^{cd + e}$, và kiểm tra rằng các lũy thừa của $\omega$ và các dấu khớp nhau. Với $d = 2$ định lý cho @exr:qan-minus-one.
:::
