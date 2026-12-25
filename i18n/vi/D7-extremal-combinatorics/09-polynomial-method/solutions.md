---
title: "Lời giải"
source: content/D7-extremal-combinatorics/09-polynomial-method/solutions.md
source_hash: "5e8ea780"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:capm-opening
1. Tổng của hai lá bài là $(1, 2, 2, 1)$ modulo 3. Lá bài thứ ba là vectơ đối của tổng này, tức là $(2, 1, 1, 2)$.
2. Có $\binom{3^n}{2}$ cặp điểm, và mỗi đường thẳng chứa 3 cặp trong số đó. Vậy có $\frac{3^n (3^n - 1)}{6}$ đường thẳng. Với $n = 4$, số này là $\frac{81 \cdot 80}{6} = 1080$.
3. Ô vuông ở giữa có $x_1 = x_2 = 0$, và các điểm lớn của nó là bốn góc. Điểm thứ ba có cùng $x_1$ và $x_2$, nên nó nằm trong cùng ô vuông đó. Với hai góc trên một cạnh, điểm thứ ba là điểm giữa của cạnh đó. Với hai góc đối nhau, điểm thứ ba là điểm 0 ở giữa.
:::

::: answer chk:capm-nullstellensatz
1. Bậc cao nhất là 3, và cả $x^2 y$ và $x y^2$ đều có bậc này. Vậy chỉ cần $\lvert S_1 \rvert \ge 3$ và $\lvert S_2 \rvert \ge 2$, và $\lvert S_1 \rvert \ge 2$ cùng với $\lvert S_2 \rvert \ge 3$ cũng đủ.
2. Các trọng số $w_S(a)$ cần nghịch đảo của mỗi hiệu $a - b \ne 0$. Chứng minh cũng dùng việc một đa thức khác 0 có bậc không vượt quá $t$ thì có không quá $t$ nghiệm. Cả hai điều này có thể sai trong một vành như $\mathbb{Z}_6$.
3. Khi đó tích thứ nhất cũng có bậc toàn phần $n$, và số hạng chứa $x_1 \cdots x_n$ của nó có thể triệt tiêu số hạng tương ứng của tích thứ hai. Với các siêu phẳng $x_i = 1$, hai tích bằng nhau và $f = 0$.
:::

::: answer chk:capm-regular-subgraph
1. Có 7 đỉnh và $14 + 1 = 15$ cạnh. Vậy ta có 7 phương trình bậc 2 với 15 biến, và $2 \cdot 7 = 14 < 15$.
2. Một nghiệm có thể có $x_e = 1$ và $x_{e'} = 2$. Khi đó $x_e + x_{e'} = 0$, mặc dù có hai cạnh được chọn. Các bình phương đếm mỗi cạnh được chọn là 1.
3. Có một tập cạnh khác rỗng mà trong đó mỗi đỉnh có bậc 0, 3 hoặc 6.
:::

::: answer chk:capm-slice-rank
1. Hạng lát là 1. Hàm này khác hàm không, và nó là lát $u(x) \, g(y, z)$ với $u = 1$ và $g = 1$.
2. Vectơ 0 có giá rỗng. Không thể có đúng một tọa độ khác 0. Vectơ $(1, -1, 0)$ có hai tọa độ khác 0, và $(1, 1, -2)$ có ba. Vậy các giá là $\emptyset$, mọi cặp và cả tập. Vectơ cuối cùng có $3 > 2 = \dim V$ tọa độ khác 0. Vậy bổ đề cho một cận dưới, và có thể có vectơ vượt cận đó.
3. Với $y \ne z$, mọi số hạng $\lambda(x) \, T(x, y, z)$ đều bằng 0, nên $M$ là ma trận đường chéo. Đó là chỗ dùng điều thứ hai. Điều thứ nhất cho $M(y, y) = \lambda(y) \, T(y, y, y) \ne 0$ trên giá của $\lambda$, nên hạng lớn.
:::

::: answer chk:capm-cap-sets
1. Ta có $\lfloor \frac 83 \rfloor = 2$. Vậy $M(4) = 1 + 4 + 10 = 15$ và $3M(4) = 45$.
2. Chỉ trong bất đẳng thức thứ nhất, ở chỗ $T$ bằng 0 ngoài đường chéo của $A \times A \times A$. Nếu $A$ chứa một đường thẳng $x, y, z$, thì $T(x, y, z) = 1$ với các điểm khác nhau, và @lem:capm-diagonal không áp dụng được.
3. Bất đẳng thức cho $3 \cdot 2.7552^{10}$, vào khoảng $75\,600$. Số này lớn hơn $3^{10} = 59\,049$, nên cận không cho thông tin gì. Số $3M(10) = 15\,579$ nhỏ hơn gần năm lần.
:::

::: answer chk:capm-sunflowers
1. Với $\{1\}, \{2\}, \{3\}$, mỗi điểm thuộc một tập, nên $T = 1 \cdot 1 \cdot 1 = 1$. Đây là một hoa hướng dương với lõi rỗng. Với ba cặp, mỗi điểm thuộc đúng hai tập, nên $T = 0$, và chúng không phải là một hoa hướng dương.
2. Thừa số $n + 1$, vì chỉ có một họ $\mathcal{F}_a$.
3. Trong $\mathbb{F}_3$, các giá trị của $2 - s$ với $s = 0, 1, 2, 3$ là $2, 1, 0, 2$. Chỉ $s = 2$ cho 0, nên $\mathbb{F}_3$ dùng được. Trong $\mathbb{F}_2$, cả $s = 0$ cũng cho 0, nên một điểm nằm ngoài cả ba tập làm cho $T = 0$, và chứng minh không còn đúng.
:::

::: answer chk:capm-constructions
1. Ta có $c(7) \ge c(1) \, c(6) \ge 2 \cdot 112 = 224$. Các tích khác cho không quá $9 \cdot 20 = 180$. Với số chiều 10, tích tốt nhất là $c(4) \, c(6) \ge 20 \cdot 112 = 2240$. Tích $c(5)^2 \ge 45^2 = 2025$ nhỏ hơn.
2. Đó là các phần bù của các bộ ba trong $\mathcal{B}$: $456$, $356$, $246$, $235$, $234$, $145$, $136$, $134$, $126$, $125$.
3. Trong trường hợp $i = j < k$, từ thứ ba có một chữ cái của $A_1$ tại vị trí $i$, nên điều kiện 1 được dùng cho $A_1$. Trong trường hợp $i < j = k$, từ thứ nhất có một chữ cái của $A_2$ tại vị trí $j$, nên điều kiện được dùng cho $A_2$. Với mỗi thứ tự của các chỉ số, ta cần một trong hai phần.
:::

::: answer chk:capm-limits
1. Hai tổng $x_1 + y_1 + z_1$ và $x_2 + y_2 + z_2$ bằng 0. Sáu tổng $x_1 + y_1 + z_2$, $x_1 + y_2 + z_1$, $x_2 + y_1 + z_1$, $x_1 + y_2 + z_2$, $x_2 + y_1 + z_2$, $x_2 + y_2 + z_1$ khác 0. Với $n = 1$, các bộ ba $(0, 0, 0)$ và $(1, 1, 1)$ là một ví dụ. Sáu tổng hỗn hợp bằng 1 hoặc 2.
2. Một cách viết đa thức $T$ thành tổng của $r$ lát trên toàn bộ $\mathbb{F}_3^n$ cho $N \le r$ với mỗi tập không chứa tổng ba màu có $N$ phần tử. Theo @rem:capm-sharp, có những tập như vậy với hơn $2.7^n$ bộ ba khi $n$ lớn. Vậy $r > 2.7^n$ với mọi cách chia nhóm.
3. Ta được $c(n)^{1/n} \le 3 \cdot \big( \frac Cn \big)^{1/n}$. Khi $n \to \infty$, thừa số thứ hai tiến đến 1. Vậy ta chỉ được giới hạn 3.
:::

::: answer chk:capm-computing
1. Các điểm thứ ba của các đường thẳng qua hai điểm ban đầu là $(2, 0)$, $(0, 2)$ và $(2, 2)$. Vậy các điểm $(1, 1)$, $(1, 2)$ và $(2, 1)$ là tự do. Ba điểm này có tọa độ thứ nhất là $1, 1, 2$, nên chúng không tạo thành một đường thẳng. Nhưng $(1, 1) + (1, 2) + (1, 0) = 0$, $(1, 1) + (2, 1) + (0, 1) = 0$ và $(1, 2) + (2, 1) + (0, 0) = 0$. Vậy hai điểm bất kỳ trong số đó loại trừ nhau, và mỗi điểm cho một tập mũ có 4 điểm.
2. Nhóm afin của mặt phẳng có $9 \cdot 48 = 432$ phần tử. Với mỗi bộ ba có thứ tự gồm các điểm không cùng nằm trên một đường thẳng, có đúng một phần tử của nhóm đưa $(0, e_1, e_2)$ đến bộ ba đó. Mỗi bộ ba như vậy nằm trong 3 tập mũ có 4 điểm. Ta được $3 \cdot 432$ cặp gồm một tập mũ và một bộ ba có thứ tự trong tập đó. Mỗi tập mũ chứa $4 \cdot 3 \cdot 2 = 24$ bộ ba có thứ tự, nên có $\frac{3 \cdot 432}{24} = 54$ tập mũ.
3. Không. Các lớp có các số điểm $4, 4, 1$ hoặc $4, 3, 2$ hoặc $3, 3, 3$, lần lượt với $12$, $10$ hoặc $9$ cặp. Ta cần $4 \binom 92 = 144$ cặp trong $13$ lớp. Nếu số lớp của ba loại lần lượt là $9, 0, 4$, thì ta được $108 + 36 = 144$, nên không có mâu thuẫn.
:::

## Bài tập

::: solution exr:capm-third-card
1. Tổng là $(2, 2, 2, 1)$, và vectơ đối của tổng này là $(1, 1, 1, 2)$. Theo từng tọa độ, ta đọc $0, 2, 1$, rồi $1, 1, 1$, rồi $2, 0, 1$ và $1, 0, 2$. Trong mỗi bộ, ba giá trị bằng nhau cả ba hoặc đôi một khác nhau.
2. Mỗi lá bài trong 80 lá bài khác nằm trên đúng một đường thẳng cùng với lá bài đã cho, và mỗi đường thẳng này có hai lá bài khác. Vậy có 40 đường thẳng.
3. Tại mỗi tọa độ, mỗi giá trị $0, 1, 2$ xuất hiện trên 27 lá bài. Vậy tổng của tất cả 81 điểm bằng 0. Mỗi đường thẳng trong 26 đường thẳng có tổng bằng 0, nên tổng của chúng cũng bằng 0. Do đó ba lá bài cuối cùng có tổng bằng 0, và chúng khác nhau, nên chúng tạo thành một đường thẳng.
:::

::: solution exr:capm-bowl
Cho ba điểm của tập này có tổng bằng 0, và gọi các tọa độ thứ nhất của chúng là $a_1, a_2, a_3$, các tọa độ thứ hai là $b_1, b_2, b_3$. Ba phần tử của $\mathbb{F}_3$ có tổng bằng 0 thì bằng nhau cả ba hoặc đôi một khác nhau. Trong trường hợp thứ nhất, tổng các bình phương của chúng là $3a^2 = 0$. Trong trường hợp thứ hai, tổng đó là $0 + 1 + 1 = 2$. Các tọa độ thứ ba có tổng
$$ (a_1^2 + a_2^2 + a_3^2) + (b_1^2 + b_2^2 + b_3^2) = 0 . $$
Mỗi tổng trong ngoặc bằng 0 hoặc 2. Các tổng $0 + 2 = 2$ và $2 + 2 = 1$ khác 0, nên cả hai tổng trong ngoặc bằng 0. Khi đó các $a_i$ bằng nhau và các $b_i$ bằng nhau, nên ba điểm bằng nhau. Theo @eq:capm-all-equal, tập này là một tập mũ.
:::

::: solution exr:capm-m-three
Bậc 0: $1$. Bậc 1: $x_1, x_2, x_3$. Bậc 2: $x_1^2, x_2^2, x_3^2, x_1 x_2, x_1 x_3, x_2 x_3$. Cận của bậc là $\frac{2 \cdot 3}{3} = 2$, nên $M(3) = 1 + 3 + 6 = 10$.

Ánh xạ $\alpha_i \mapsto 2 - \alpha_i$ đổi bậc $k$ thành $6 - k$. Vậy cũng có 10 đơn thức có bậc ít nhất là 4, và có $27 - 20 = 7$ đơn thức bậc 3. Đó là $x_1 x_2 x_3$ và sáu đơn thức $x_i^2 x_j$ với $i \ne j$.
:::

::: solution exr:capm-product-rank
Hàm $T$ là lát $u(x) \, g(y, z)$ với $g(y, z) = v(y) \, w(z)$. Vậy hạng lát của $T$ không vượt quá 1, và nó bằng 0 đúng khi $T = 0$, tức là khi một trong các hàm $u, v, w$ là hàm không.

Cho $A = B = C = \{0, 1\}$, và cho $T(x, y, z)$ bằng 1 với $y = z$ và bằng 0 nếu không. Hàm này là một lát. Nếu nó có dạng $u(x) \, v(y) \, w(z)$, thì $T(0, 0, 0) = T(0, 1, 1) = 1$ sẽ cho $u(0), v(0), w(1) \ne 0$, nên $T(0, 0, 1) \ne 0$. Nhưng $T(0, 0, 1) = 0$.
:::

::: solution exr:capm-all-functions
1. Đó là đa thức $e_a(x) = \prod_{i=1}^{n} \big( 1 - (x_i - a_i)^{p-1} \big)$. Nếu $x_i \ne a_i$ với một $i$ nào đó, thì thừa số này là $1 - 1 = 0$. Tại $a$, mọi thừa số bằng 1. Mỗi biến có số mũ không vượt quá $p - 1$.
2. Một hàm $g$ được cho bởi $\sum_a g(a) \, e_a(x)$, nên có ít nhất một đa thức. Số đa thức có các số mũ không vượt quá $p - 1$ là $p^{p^n}$, vì có $p^n$ đơn thức. Số hàm cũng là $p^{p^n}$. Một ánh xạ từ một tập hữu hạn lên một tập có cùng số phần tử là một song ánh. Vậy có đúng một đa thức cho mỗi hàm.
3. Nếu $g$ chỉ khác 0 tại $a$, thì đa thức của $g$ là $g(a) \, e_a(x)$. Tích của các số hạng $-x_i^{p-1}$ cho đơn thức $\pm g(a) \, x_1^{p-1} \cdots x_n^{p-1}$. Vậy bậc toàn phần là $n(p-1)$, tức là bậc lớn nhất có thể. Đây là tích thứ hai trong chứng minh của @thm:capm-chevalley.
:::

::: solution exr:capm-cauchy-davenport
1. Cho $g \in \mathbb{F}_p$. Hai tập $A$ và $\{g - b : b \in B\}$ có tổng số phần tử lớn hơn $p$. Vậy chúng có một phần tử chung $a = g - b$, và $g = a + b$. Do đó $\lvert A + B \rvert = p$.
2. Đặt $\lvert A \rvert = s + 1$ và $\lvert B \rvert = t + 1$, nên $s + t = \lvert A \rvert + \lvert B \rvert - 2 \le p - 2$. Giả sử $\lvert A + B \rvert \le s + t$. Ta chọn một tập $C \subseteq \mathbb{F}_p$ với $A + B \subseteq C$ và $\lvert C \rvert = s + t$. Đặt $f(x, y) = \prod_{c \in C} (x + y - c)$. Bậc toàn phần của đa thức này là $s + t$. Hệ số của $x^s y^t$ bằng hệ số trong $(x + y)^{s+t}$, tức là $\binom{s+t}{s}$. Số này là một ước của $(s + t)!$, và $s + t < p$, nên nó khác 0 modulo $p$. Theo @thm:capm-nullstellensatz, có $a \in A$ và $b \in B$ với $f(a, b) \ne 0$. Nhưng $a + b \in C$ cho $f(a, b) = 0$, mâu thuẫn. Vậy $\lvert A + B \rvert \ge s + t + 1$.

Với hai đoạn $\{0, \dots, s\}$ và $\{0, \dots, t\}$ mà $s + t < p$, tập tổng là $\{0, \dots, s + t\}$. Vậy không thể cải thiện cận này.
:::

::: solution exr:capm-double-cover
Ta bỏ một siêu phẳng khỏi danh sách. Mỗi đỉnh trừ 0 vẫn được phủ ít nhất một lần, và 0 không được phủ. Theo @thm:capm-cube-cover, danh sách còn lại, gồm $m - 1$ siêu phẳng, có ít nhất $n$ siêu phẳng. Định lý cho phép các siêu phẳng lặp lại, vì chứng minh của nó chỉ dùng tích. Vậy $m \ge n + 1$.

Với $m = n + 1$, lấy $x_i = 1$ với $i = 1, \dots, n$ và $x_1 + \dots + x_n = 1$. Một đỉnh có từ hai số 1 trở lên nằm trong ít nhất hai siêu phẳng trong $n$ siêu phẳng đầu. Một đỉnh có đúng một số 1 nằm trong một siêu phẳng trong số đó và trong siêu phẳng cuối cùng. Gốc tọa độ không nằm trong siêu phẳng nào. Với $n = 1$, danh sách gồm siêu phẳng $x_1 = 1$ hai lần.

Nếu mỗi đỉnh trừ 0 phải được phủ ba lần, thì cùng lập luận đó chỉ cho $m \ge n + 2$. A. Clifton và H. Huang chứng minh rằng số đúng với $n \ge 2$ là $n + 3$ [@cliftonhuang2020].
:::

::: solution exr:capm-permutation
1. Đặt $S = \{b_1, \dots, b_k\}$. Giả sử $f(s) \ne 0$ với một điểm $s \in S^k$. Khi đó $s_i \ne s_j$ với $i \ne j$, nên $s_i = b_{\sigma(i)}$ với một hoán vị $\sigma$. Ta cũng có $a_i + s_i \ne a_j + s_j$ với $i \ne j$, nên các tổng đôi một khác nhau. Vậy ta cần một điểm của $S^k$ có $f \ne 0$.
2. Có $\binom k2$ cặp $i < j$, nên $f$ có bậc toàn phần không vượt quá $k(k-1)$. Các số hạng có bậc này đến từ các phần không chứa $a_i$ và $a_j$. Vậy chúng là các số hạng của
$$ \prod_{i < j} (x_i - x_j)^2 = \Big( \sum_{\pi} \operatorname{sgn}(\pi) \, x_1^{\pi(1)} \cdots x_k^{\pi(k)} \Big)^2 . $$
Ta được $x_1^{k-1} \cdots x_k^{k-1}$ từ các cặp $\pi, \pi'$ với $\pi'(i) = k - 1 - \pi(i)$ với mọi $i$. Với mỗi $\pi$, có đúng một $\pi'$ như vậy. Song ánh $\pi'$ là hợp thành của $\pi$ với ánh xạ đảo ngược thứ tự của $\{0, \dots, k-1\}$. Ánh xạ đảo ngược này có $\binom k2$ nghịch thế, nên $\operatorname{sgn}(\pi') = (-1)^{\binom k2} \operatorname{sgn}(\pi)$. Hệ số là $(-1)^{\binom k2} \, k!$, và hệ số này khác 0 modulo $p$, vì $k < p$.

Vậy $\deg f = k(k-1)$, mỗi số mũ là $t_i = k - 1$, và $\lvert S \rvert = k > t_i$. Theo @thm:capm-nullstellensatz, điểm cần tìm tồn tại.
:::

::: solution exr:capm-line-counts
1. Mỗi cặp trong $\binom s2$ cặp điểm của $A$ nằm trên một đường thẳng, và điểm thứ ba của đường thẳng đó không thuộc $A$. Vậy $\binom s2$ đường thẳng có đúng hai điểm. Mỗi điểm nằm trên $\frac{3^n - 1}{2}$ đường thẳng, nên các số điểm của $A$ trên mọi đường thẳng có tổng $s \cdot \frac{3^n - 1}{2}$. Các đường thẳng có hai điểm đóng góp $2 \binom s2 = s(s-1)$. Vậy có $s \cdot \frac{3^n - 1}{2} - s(s-1)$ đường thẳng có đúng một điểm. Các đường thẳng còn lại không có điểm nào. Tổng cộng có $\frac{3^n(3^n - 1)}{6}$ đường thẳng.
2. Trong không gian 4 chiều có 1080 đường thẳng, và qua mỗi điểm có 40 đường thẳng.

| Tập mũ | hai điểm | một điểm | không có điểm nào |
| --- | --- | --- | --- |
| tích, $s = 16$ | 120 | $640 - 240 = 400$ | 560 |
| 20 điểm | 190 | $800 - 380 = 420$ | 470 |

3. Cho $A$ và $B$ là các tập mũ đầy đủ, và cho $(u, v) \notin A \times B$. Nếu $u \notin A$, thì có hai điểm khác nhau $a, a' \in A$ với $a + a' + u = 0$, vì $A \cup \{u\}$ không phải là tập mũ. Tương tự, nếu $v \notin B$, thì có $b, b' \in B$ với $b + b' + v = 0$. Nếu xảy ra cả hai, thì $(u, v)$ nằm trên một đường thẳng cùng với $(a, b)$ và $(a', b')$. Nếu $u \in A$ và $v \notin B$, thì điểm này nằm trên một đường thẳng cùng với $(u, b)$ và $(u, b')$. Trường hợp $u \notin A$, $v \in B$ cũng như vậy. Vậy ta không thể thêm điểm nào vào $A \times B$.

Tập $\{0, 1\} \subseteq \mathbb{F}_3$ là một tập mũ đầy đủ, vì $\mathbb{F}_3$ là một đường thẳng. Vậy mọi lũy thừa $\{0, 1\}^n$ là đầy đủ. Với $n \ge 3$, tích của một tập mũ có 9 điểm trong không gian 3 chiều và $\{0, 1\}^{n-3}$ có $9 \cdot 2^{n-3} > 2^n$ điểm.
:::

::: solution exr:capm-matrix-rank
1. Cho $M$ có hạng $r$, và cho $g_1, \dots, g_r$ là một cơ sở của không gian sinh bởi các hàng của $M$, được xem là các hàm trên $B$. Mỗi hàng là một tổ hợp của các hàm này, nên $M(x, y) = \sum_i u_i(x) \, g_i(y)$ với các hệ số $u_i(x)$. Ngược lại, cho $M(x, y) = \sum_{i=1}^{r} u_i(x) \, g_i(y)$. Khi đó mỗi hàng thuộc không gian sinh bởi $g_1, \dots, g_r$, nên hạng không vượt quá $r$.
2. Hạng lát là 1 nếu $M \ne 0$, và là 0 nếu $M = 0$. Thật vậy, $T(x, y, z) = 1 \cdot M(x, y)$ là một lát dạng thứ ba, với hàm hằng 1 theo $z$. Hạng của $M$ không có vai trò gì.
:::

::: solution exr:capm-diagonal-k
Như trong @eq:capm-trivial-slices, hạng lát không vượt quá $\lvert A \rvert$. Với cận dưới, ta dùng quy nạp theo $k$, cho mọi tập hữu hạn $A$. Với $k = 2$, hàm này là một ma trận đường chéo không có số 0 trên đường chéo, và hạng của nó là $\lvert A \rvert$.

Cho $k \ge 3$, và cho $T$ là tổng của $r$ lát. Giả sử $a$ lát trong số đó có dạng $u_i(x_1) \, f_i(x_2, \dots, x_k)$. Mỗi lát trong $r - a$ lát còn lại tách riêng một trong các biến $x_2, \dots, x_k$. Theo @lem:capm-support, có một $\lambda \in F^A$ sao cho $\sum_x \lambda(x) \, u_i(x) = 0$ với $a$ hàm $u_i$ này, và giá $S$ của $\lambda$ có ít nhất $\lvert A \rvert - a$ phần tử. Đặt
$$ T'(x_2, \dots, x_k) = \sum_{x_1 \in A} \lambda(x_1) \, T(x_1, x_2, \dots, x_k) . $$
Nhóm gồm $a$ lát đầu cho 0. Trong mỗi lát khác, chẳng hạn $v(x_2) \, g(x_1, x_3, \dots, x_k)$, tổng theo $x_1$ cho $v(x_2)$ nhân với một hàm của $x_3, \dots, x_k$. Đây là một lát cho $k - 1$ biến. Vậy $T'$ có hạng lát không vượt quá $r - a$, trên $A^{k-1}$ và cả trên $S^{k-1}$. Trên $S^{k-1}$, hàm $T'$ khác 0 đúng tại các điểm $(y, \dots, y)$, và giá trị của nó tại mỗi điểm này là $\lambda(y) \, T(y, \dots, y)$. Theo giả thiết quy nạp cho tập $S$, hạng lát của hàm này là $\lvert S \rvert$. Do đó $\lvert A \rvert - a \le \lvert S \rvert \le r - a$, nên $r \ge \lvert A \rvert$.
:::

::: solution exr:capm-field-five
1. Đặt $T(x, y, z) = \prod_{i=1}^{n} \big( 1 - (x_i - 2y_i + z_i)^4 \big)$ trên $\mathbb{F}_5$. Đa thức này bằng 1 nếu $x - 2y + z = 0$, và bằng 0 nếu không. Với $x = y = z$, phương trình đúng. Bây giờ cho $x, y, z \in A$ là một nghiệm. Ba điểm này không thể đôi một khác nhau. Nếu $x = z$, thì $2x = 2y$, nên $x = y$. Nếu $x = y$, thì $z = 2y - x = x$. Nếu $y = z$, thì $x = 2y - z = y$. Vậy cả ba điểm bằng nhau, và trên $A \times A \times A$, hàm $T$ khác 0 đúng trên đường chéo. Theo @lem:capm-diagonal, hạng lát của hàm này là $\lvert A \rvert$. Bậc toàn phần là $4n$, và mọi số mũ không vượt quá 4. Vậy @lem:capm-low-degree với $d = 4$ và $D = 4n$ cho $\lvert A \rvert \le 3 M_5(n)$.
2. Với $n = 4$, tổng không vượt quá $\lfloor \frac{16}{3} \rfloor = 5$. Số các $\alpha \in \{0, 1, 2, \dots\}^4$ có tổng $k$ là $\binom{k+3}{3}$. Với $k = 0, \dots, 5$, các số này là $1, 4, 10, 20, 35, 56$. Với $k = 5$, ta bỏ đi bốn vectơ có một số mũ bằng 5. Vậy $M_5(4) = 1 + 4 + 10 + 20 + 35 + 52 = 122$, và $\lvert A \rvert \le 366$. Số này nhỏ hơn $5^4 = 625$.
:::

::: solution exr:capm-optimum
1. Đạo hàm của $\log \varphi(u) = \log(1 + u + u^2) - \frac 23 \log u$ là
$$ \frac{1 + 2u}{1 + u + u^2} - \frac{2}{3u} = \frac{3u + 6u^2 - 2 - 2u - 2u^2}{3u(1 + u + u^2)} = \frac{4u^2 + u - 2}{3u(1 + u + u^2)} . $$
Tử số tăng với $u > 0$. Tử số bằng $-2$ với $u = 0$ và bằng $3$ với $u = 1$. Vậy với $u > 0$, tử số có đúng một nghiệm $u_0$, và nghiệm này nằm giữa 0 và 1. Hàm $\varphi$ giảm trước $u_0$ và tăng sau $u_0$. Nghiệm đó là $u_0 = \frac{\sqrt{33} - 1}{8} = 0.5930\ldots$

2. Từ $u_0^2 = \frac{2 - u_0}{4}$, ta được $1 + u_0 + u_0^2 = \frac 34 (2 + u_0)$, nên
$$ \varphi(u_0)^3 = \frac{(1 + u_0 + u_0^2)^3}{u_0^2} = \frac{27}{64} \cdot \frac{(2 + u_0)^3}{u_0^2} . $$
Tiếp theo, $u_0^3 = \frac{2u_0 - u_0^2}{4} = \frac{9u_0 - 2}{16}$. Do đó
$$ (2 + u_0)^3 = 8 + 12 u_0 + 6 u_0^2 + u_0^3 = \frac{174 + 177 u_0}{16} . $$
Đặt $w = \frac{1}{u_0}$. Phương trình của $u_0$ trở thành $2w^2 = w + 4$, nên $w = \frac{1 + \sqrt{33}}{4}$. Khi đó
$$ \frac{(2 + u_0)^3}{u_0^2} = \frac{174 w^2 + 177 w}{16} = \frac{87(w + 4) + 177 w}{16} = \frac{66 w + 87}{4} = \frac{207 + 33 \sqrt{33}}{8} . $$
Vậy $\varphi(u_0)^3 = \frac{27}{512} \big( 207 + 33 \sqrt{33} \big)$. Lấy căn bậc ba, ta được khẳng định, với giá trị $2.75510\ldots$
:::

::: solution exr:capm-other-equations
1. Lấy mọi điểm có $x_1 = 1$. Có $p^{n-1}$ điểm như vậy. Với ba điểm trong số đó, tọa độ thứ nhất của tổng là 3, và số này khác 0 modulo $p$, vì $p \ge 5$. Chứng minh không còn đúng ở đường chéo: với $x = y = z \ne 0$, tổng $3x$ khác 0, nên hàm $T$ bằng 0 tại điểm đó. Thật ra $T$ bằng 0 trên toàn bộ $A \times A \times A$ với tập $A$ này, và hạng lát của nó là 0.
2. Cho $x, y, z \in A$ với $ax + by + cz = 0$. Có hai điểm bằng nhau. Nếu $x = y$, thì $0 = (a + b)x + cz = c(z - x)$, nên $z = x$. Hai trường hợp còn lại cũng như vậy. Ngược lại, $x = y = z$ là một nghiệm, vì $a + b + c = 0$. Vậy hàm
$$ T(x, y, z) = \prod_{i=1}^{n} \big( 1 - (a x_i + b y_i + c z_i)^{p-1} \big) $$
trên $A \times A \times A$ khác 0 đúng trên đường chéo. Bậc toàn phần của nó là $(p-1)n$, và các số mũ của nó không vượt quá $p - 1$. Theo @lem:capm-diagonal và @lem:capm-low-degree, ta có $\lvert A \rvert \le 3N$, trong đó $N$ đếm các $\alpha \in \{0, \dots, p-1\}^n$ với $\lvert \alpha \rvert \le \frac{(p-1)n}{3}$. Như trong @eq:capm-chernoff, với $0 < u \le 1$ ta có
$$ N \le \psi(u)^n \qquad \text{với} \qquad \psi(u) = u^{-(p-1)/3} (1 + u + \dots + u^{p-1}) . $$
Ta có $\psi(1) = p$. Đạo hàm của $\log \psi$ tại $u = 1$ là $-\frac{p-1}{3} + \frac{1 + 2 + \dots + (p-1)}{p} = \frac{p-1}{6} > 0$. Vậy $\psi(u) < p$ với một $u < 1$ nào đó gần 1. Ta cố định một $u$ như vậy, chỉ phụ thuộc vào $p$, và lấy $\theta_p = \psi(u)$. (Với $p = 2$, không có $a, b, c$ nào như vậy, vì $1 + 1 + 1 \ne 0$.)
:::

::: solution exr:capm-more-values
1. Ta xem các giá trị $0, 1, 2$ là các phần tử của $\mathbb{F}_3$. Ba phần tử bằng nhau cả ba hoặc đôi một khác nhau đúng khi tổng của chúng bằng 0. Vậy ba vectơ khác nhau tạo thành một hoa hướng dương đúng khi chúng tạo thành một đường thẳng. Do đó $\mathcal{F}$ là một tập mũ, và @thm:capm-ellenberg-gijswijt cho cận cần tìm.
2. Tại mỗi tọa độ $i$, chọn một tập $R_i$ gồm ba trong $D$ giá trị, theo phân phối đều và độc lập. Một vectơ cố định thuộc $R_1 \times \dots \times R_n$ với xác suất $\big( \frac 3D \big)^n$. Vậy số trung bình các thành viên của $\mathcal{F}$ trong tích này là $\lvert \mathcal{F} \rvert \big( \frac 3D \big)^n$, và có một cách chọn cho ít nhất chừng đó thành viên. Ta đổi tên ba giá trị tại mỗi tọa độ thành $0, 1, 2$. Việc đổi tên giữ nguyên tính chất “bằng nhau cả ba” và “đôi một khác nhau”, nên các thành viên trong tích trở thành một họ không có hoa hướng dương với $D = 3$. Theo Phần 1, đây là một tập mũ, và nó có không quá $2.7552^n$ thành viên theo @cor:capm-limit. Vậy $\lvert \mathcal{F} \rvert \big( \frac 3D \big)^n \le 2.7552^n$.
3. Với $D = 4$, ta được $\frac 43 \cdot 2.7552 = 3.6736$, nên $\lvert \mathcal{F} \rvert \le 3.6736^n$. Cận tầm thường là $D^n$, và tỉ số của hai cận là $\big( \frac{2.7552}{3} \big)^n < 0.9185^n$ với mọi $D$.
:::

::: solution exr:capm-olson
1. Từ $(1 + t)^p \equiv 1 + t^p$ modulo $p$, ta được $(1 + t)^q \equiv 1 + t^q$ bằng cách lấy lũy thừa bậc $p$ nhiều lần. Viết $s - 1 = q\ell + b$ với $0 \le b < q$. Khi đó $(1 + t)^{s-1} \equiv (1 + t^q)^{\ell} (1 + t)^b$ modulo $p$. Các số hạng chứa $t^q$, $t^{2q}, \dots$ không đóng góp vào $t^{q-1}$. Vậy $\binom{s-1}{q-1} \equiv \binom{b}{q-1}$. Số này bằng 1 với $b = q - 1$ và bằng 0 với $b < q - 1$. Và $b = q - 1$ có nghĩa là $q$ chia hết $s$.

2. Với $x \in \{0, 1\}^m$, tích $\prod_j \big( 1 + x_j((1 + t)^{a_j} - 1) \big)$ là $(1 + t)^s$ với $s = \sum_j a_j x_j$. Gọi $E_k(x)$ là hệ số của $t^k$ trong tích này. Mỗi biểu thức $(1 + t)^{a_j} - 1$ chia hết cho $t$, nên có không quá $k$ biến xuất hiện trong một số hạng chứa $t^k$. Vậy $E_k$ là một đa thức có bậc toàn phần không vượt quá $k$, và $E_k(x) = \binom sk$ trên $\{0, 1\}^m$. Đặt
$$ P(x) = \sum_{k=0}^{q-1} (-1)^{q-1-k} E_k(x) \in \mathbb{F}_p[x_1, \dots, x_m] . $$
Bậc toàn phần của đa thức này không vượt quá $q - 1$. Tổng trên là hệ số của $t^{q-1}$ trong chuỗi lũy thừa $(1 + t)^s \cdot (1 + t)^{-1}$. Với $s \ge 1$, hệ số này là $\binom{s-1}{q-1}$, và Phần 1 cho các giá trị 1 và 0 như yêu cầu. Điểm duy nhất có $s = 0$ là $x = 0$, vì mọi $a_j \ge 1$. Tại điểm này, giá trị là $(-1)^{q-1}$. Giá trị này bằng 1 với $q$ lẻ. Với $q$ chẵn, ta có $p = 2$, và $-1 = 1$.

3. Viết $g_j = (a_{1j}, \dots, a_{rj})$ với các số nguyên $a_{ij} \ge 1$ làm đại diện. Với mỗi $i$, gọi $P_i$ là đa thức của Phần 2 cho $q_i$ và các số $a_{i1}, \dots, a_{im}$. Khi đó $P = P_1 \cdots P_r$ có bậc toàn phần không vượt quá $\sum_i (q_i - 1) < m$. Trên $\{0, 1\}^m$, đa thức này bằng 1 nếu $\sum_j x_j g_j = 0$ trong $G$, và bằng 0 nếu không. Giả sử không có phần khác rỗng nào của $g_1, \dots, g_m$ có tổng bằng 0. Khi đó $P$ bằng 1 tại gốc tọa độ và bằng 0 tại mọi điểm khác của $\{0, 1\}^m$. Vậy đa thức
$$ f(x) = P(x) - \prod_{j=1}^{m} (1 - x_j) $$
bằng 0 trên toàn bộ $\{0, 1\}^m$. Nhưng bậc toàn phần của $f$ là $m$, và hệ số của $x_1 \cdots x_m$ là $-(-1)^m \ne 0$. Theo @thm:capm-nullstellensatz với $t_j = 1$ và $S_j = \{0, 1\}$, điều này không thể xảy ra.

4. Cho đồ thị có $n$ đỉnh và $m$ cạnh. Bậc trung bình là $\frac{2m}{n} > 2q - 2$, nên $m > n(q-1)$. Đặt $G = \mathbb{Z}_q^n$ với một tọa độ cho mỗi đỉnh. Với cạnh $e$ nối $v$ và $v'$, cho $g_e$ có thành phần 1 tại $v$ và $v'$ và thành phần 0 tại các đỉnh khác. Theo Phần 3, có một tập cạnh khác rỗng $H$ với $\sum_{e \in H} g_e = 0$. Vậy bậc của mỗi đỉnh trong $H$ chia hết cho $q$. Bậc này không vượt quá $2q - 1$, nên nó bằng 0 hoặc $q$. Các cạnh của $H$ và các đầu mút của chúng tạo thành một đồ thị con chính quy bậc $q$.
:::

::: solution exr:capm-dimension-four
1. Một lớp gồm ba siêu phẳng song song $a \cdot x = 0, 1, 2$ ứng với một cặp vectơ $a, -a \ne 0$. Vậy có $\frac{81 - 1}{2} = 40$ lớp. Hai điểm $x \ne y$ nằm trong cùng một siêu phẳng của lớp nếu $a \cdot (x - y) = 0$. Phương trình này có $27 - 1 = 26$ nghiệm $a \ne 0$, nên điều đó xảy ra trong 13 lớp. Ba điểm $x, y, z$ của một tập mũ không cùng nằm trên một đường thẳng, nên $y - x$ và $z - x$ độc lập tuyến tính. Hai phương trình $a \cdot (y - x) = a \cdot (z - x) = 0$ có $9 - 1 = 8$ nghiệm $a \ne 0$, nên ba điểm nằm trong cùng một siêu phẳng trong 4 lớp. Các tổng là $13 \cdot 210 = 2730$ và $4 \cdot 1330 = 5320$.

2. Mỗi siêu phẳng là một bản sao của $\mathbb{F}_3^3$, nên nó chứa không quá $c(3) = 9$ điểm của $A$ (@prop:capm-small-caps). Bảng sau cho mọi bộ ba số không vượt quá 9 có tổng 21.

| Số điểm | $P$ | $T$ | $3T - 16P$ |
| --- | --- | --- | --- |
| $9, 9, 3$ | 75 | 169 | $-693$ |
| $9, 8, 4$ | 70 | 144 | $-688$ |
| $9, 7, 5$ | 67 | 129 | $-685$ |
| $9, 6, 6$ | 66 | 124 | $-684$ |
| $8, 8, 5$ | 66 | 122 | $-690$ |
| $8, 7, 6$ | 64 | 111 | $-691$ |
| $7, 7, 7$ | 63 | 105 | $-693$ |

3. Theo Phần 1, tổng của $3T - 16P$ trên tất cả 40 lớp là $3 \cdot 5320 - 16 \cdot 2730 = -27720 = 40 \cdot (-693)$. Không có lớp nào có giá trị nhỏ hơn $-693$. Vậy mỗi lớp có đúng giá trị này, và các số của lớp là $9, 9, 3$ hoặc $7, 7, 7$. Gọi $h$ là số lớp thuộc loại thứ nhất. Tổng của $P$ là
$$ 75h + 63(40 - h) = 2520 + 12h = 2730 . $$
Vậy $12h = 210$, nhưng 210 không chia hết cho 12. Đây là một mâu thuẫn. Một tập mũ có nhiều hơn 21 điểm chứa một tập mũ có 21 điểm, nên $c(4) \le 20$.
:::

::: solution exr:capm-compute-m
Chương trình của @sec:capm-computing cho các hệ số của $(1 + t + t^2)^n$, và $M(n)$ là tổng của các hệ số ứng với bậc không vượt quá $\lfloor \frac{2n}{3} \rfloor$.

1. Ta có $M(100) = 8845969200673059603962232596619425062261020$, một số có 43 chữ số. Căn của số này là $2.68823\ldots$, như trong bảng.
2. Với $n = 4, 7, 10, \dots, 100$, tức là đúng với các $n \ge 4$ có dạng $3k + 1$. Cận của bậc $\lfloor \frac{2n}{3} \rfloor$ là $2k$ cả với $n = 3k$ lẫn với $n = 3k + 1$. Bậc trung bình $n$ tăng thêm 1, nhưng cận này không tăng. Vậy các bậc được phép nằm thấp hơn mức trung bình nhiều hơn trước, và căn giảm. Trong hai bước còn lại, cận của bậc tăng thêm 1.
3. Đó là $n = 45$, khi $3M(n)$ bằng $1.15$ phần trăm của $3^n$. Với $46 \le n \le 100$, chương trình tìm được các tỉ lệ nhỏ hơn một phần trăm. Với $n > 100$, cận $3 \cdot \big( \frac{2.7552}{3} \big)^n$ của tỉ lệ này nhỏ hơn $0.001$.
:::

::: solution exr:capm-lean
Một tập con của mặt phẳng là một cách chọn chín giá trị chân lý, mỗi điểm một giá trị. Định lý thứ nhất duyệt qua tất cả $2^9 = 512$ cách chọn bằng `decide +kernel`: một cách chọn có 5 điểm chứa một trong 12 đường thẳng. Định lý thứ hai viết số phần tử của $s$ thành một tổng theo chín điểm và đọc ra đường thẳng từ câu trả lời. Định lý cuối cùng quay lại với `ZMod 3`, mà theo định nghĩa chính là `Fin 3`.

```lean
/-- The check of the 512 subsets of the plane, with one variable for each of the 9 points. -/
theorem five_check : ∀ a b c d e f g h i : Bool,
    (a.toNat + b.toNat + c.toNat) + (d.toNat + e.toNat + f.toNat) +
      (g.toNat + h.toNat + i.toNat) = 5 →
    (a && b && c) || (d && e && f) || (g && h && i) ||
    (a && d && g) || (b && e && h) || (c && f && i) ||
    (a && e && i) || (b && f && g) || (c && d && h) ||
    (a && f && h) || (b && d && i) || (c && e && g) := by
  decide +kernel

/-- Five points contain a line. Here the coordinates have the type `Fin 3`. -/
theorem five_points_fin (s : Finset (Fin 3 × Fin 3)) (h : s.card = 5) :
    ∃ x ∈ s, ∃ y ∈ s, ∃ z ∈ s,
      x ≠ y ∧ y ≠ z ∧ x ≠ z ∧ x + y + z = 0 := by
  have hs : ∑ p, (decide (p ∈ s)).toNat = 5 := by
    have e (p : Fin 3 × Fin 3) : (decide (p ∈ s)).toNat = if p ∈ s then 1 else 0 := by
      by_cases hp : p ∈ s <;> simp [hp]
    simp [e, h]
  simp only [Fintype.sum_prod_type, Fin.sum_univ_three] at hs
  have ht := five_check _ _ _ _ _ _ _ _ _ hs
  simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at ht
  rcases ht with (((((((((((k | k) | k) | k) | k) | k) | k) | k) | k) | k) | k) | k) <;>
    exact ⟨_, k.1.1, _, k.1.2, _, k.2, by decide⟩

/-- Five points of the plane over the field with 3 elements contain a line. -/
theorem five_points (s : Finset (ZMod 3 × ZMod 3)) (h : s.card = 5) :
    ∃ x ∈ s, ∃ y ∈ s, ∃ z ∈ s,
      x ≠ y ∧ y ≠ z ∧ x ≠ z ∧ x + y + z = 0 :=
  five_points_fin s h
```
:::
