---
title: "Lời giải"
source: content/P8-high-dimensional-probability/09-vc-dimension/solutions.md
source_hash: "39fcdad4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vcu-opening
1. Cận là $2M e^{-2Nt^2}$. Với $N = 1000$ và $t = 0.05$, cận này là $2M e^{-5} = 0.01348 M$, và nhỏ hơn $1$ khi $M \le 74$.
2. Với mỗi $A$, có một biến cố có xác suất $1$ mà trên đó $P_N(A) \to P(A)$. Với một họ không đếm được các tập $A$, giao của các biến cố này có thể rỗng. Ngay cả với một họ đếm được, sự hội tụ cũng có thể không đều.
3. Sai số bằng $0$ với $\emptyset$ và $S$, và bằng $\lvert \frac kN - \frac12 \rvert$ với $\{0\}$ và $\{1\}$. Vậy cận trên đúng là $\lvert \frac kN - \frac12 \rvert$.
:::

::: answer chk:vcu-symmetrization
1. Cận trên đúng là $\frac12 \lvert \varepsilon_1 + \varepsilon_2 \rvert$. Số này bằng $1$ hoặc $0$, mỗi giá trị có xác suất $\frac12$, nên $R_2(\mathcal{F}) = \frac12$.
2. Cận trên đúng trên $\mathcal{F} \cup \{0\}$ là số lớn hơn trong hai số $0$ và $\sup_f \frac1N \sum_i \varepsilon_i f(X_i)$, và cả hai số đều không vượt quá $\sup_f \lvert \frac1N \sum_i \varepsilon_i f(X_i) \rvert$.
3. Với xác suất $1$, các điểm đôi một khác nhau. Tập tốt nhất chứa đúng các điểm có $\varepsilon_i = 1$, và cận trên đúng là tỉ lệ của các điểm này. Kỳ vọng của tỉ lệ này là $\frac12$.
:::

::: answer chk:vcu-dimension
1. Với các nửa đường thẳng, $\Pi(N) = N + 1$. Với các đoạn, một tập con khác rỗng được xác định bởi điểm đầu và điểm cuối, nên $\Pi(N) = \frac{N(N+1)}{2} + 1$. Các điểm lặp lại không cho số lớn hơn.
2. Một tập mà $\mathcal{A}$ tách hoàn toàn cũng bị $\mathcal{B}$ tách hoàn toàn. Vậy số chiều của $\mathcal{A}$ không vượt quá số chiều của $\mathcal{B}$.
3. Bất đẳng thức $\lvert x - c \rvert^2 < r^2$ có nghĩa là $-\lvert x \rvert^2 + 2 \langle c, x \rangle + r^2 - \lvert c \rvert^2 > 0$. Các hàm này thuộc không gian sinh bởi $1$, $x_1$, $x_2$ và $\lvert x \rvert^2$, nên số chiều không vượt quá $4$. Giá trị thật là $3$ (@exr:vcu-discs).
:::

::: answer chk:vcu-sauer
1. Với $d = 3$, cận là $176 < 200$, và với $d = 4$, cận là $386$. Vậy $d \ge 4$.
2. Các tập đó là $\emptyset$ và $\{1\}, \ldots, \{7\}$. Lớp này tách hoàn toàn $\emptyset$ và mỗi tập có một điểm, nhưng không tách hoàn toàn cặp nào. Có $8$ tập như vậy, nên trong @lem:vcu-pajor dấu bằng xảy ra.
3. Có thể có $\Pi(6) = 63$, vì $\sum_{k \le 5} \binom 6k = 63$, và lớp gồm mọi tập có nhiều nhất $5$ điểm có giá trị này. Với $N = 7$, cận là $128 - 7 - 1 = 120$, nên không thể có $127$.
:::

::: answer chk:vcu-uniform
1. Ở bước mà cận trên đúng trên $\mathcal{A}$ trở thành một giá trị lớn nhất trên một tập hữu hạn $T$ gồm các vectơ. Bản thân lớp có thể vô hạn.
2. Ta có $\log 2 + 10 \log(e \cdot 10^5) = 125.8$, nên cận là $2 \sqrt{2 \cdot 125.8/10^6} = 0.032$.
3. Không suy ra được điều nào. Số chiều là vô cực, nên không có tốc độ chung cho mọi phân phối. Nhưng định lý không cho biết gì về một phân phối riêng lẻ.
:::

::: answer chk:vcu-covering
1. Các giá trị của hàm phân phối phải cách nhau ít nhất $\frac14$, nên có thể là $0, \frac14, \ldots, 1$. Số xếp là $5$.
2. Hai tập khác nhau có khoảng cách ít nhất là $1/\sqrt n$, nên số xếp là $2^n$. Cận ít nhất là $(2 \sqrt n)^{7n}$.
3. Trong cận hợp trên các cặp. Một cách xếp vô hạn sẽ chứa các cách xếp hữu hạn có $k$ lớn hơn cận.
:::

::: answer chk:vcu-functions
1. Vế trái là $\mathbb{E} \sup_t \varepsilon_1 \lvert t \rvert = \mathbb{E} \, \varepsilon_1 = 0$. Vế phải là $\mathbb{E} \sup_t \varepsilon_1 t = 1$.
2. Cận trên đúng là một tổng: $R_N(\mathcal{F}) \le \frac{BR}{\sqrt N} + b_0 \, \mathbb{E} \big\lvert \frac1N \sum_i \varepsilon_i \big\rvert \le \frac{BR + b_0}{\sqrt N}$, nếu $\lvert X_1 \rvert \le R$ hầu chắc chắn.
3. Số điểm có $Y_i \langle w, X_i \rangle < \gamma$ chỉ có thể giảm, nhưng vế phải tiến tới $\infty$. Cận không cho biết gì khi $\gamma \le 2/\sqrt N$.
:::

::: answer chk:vcu-learning
1. Tập các vectơ giá trị có nhiều nhất $M$ phần tử, với độ dài không vượt quá $\sqrt N$. Như trong @eq:vcu-one-sided, $R_N(\mathcal{F}) \le \sqrt{2 \log M/N}$, nên cận là $2 \sqrt{2 \log M / N}$.
2. Tập $\{X_1, \ldots, X_N\}$ không sai lần nào trên mẫu. Với một điểm mới, tập này trả lời $0$ với xác suất $1$, nên xác suất sai là $1$.
3. Lấy các điểm $\varepsilon, 2\varepsilon, \ldots, \lfloor 1/\varepsilon \rfloor \varepsilon$. Một đoạn $[a, b]$ với $b - a \ge \varepsilon$ chứa bội nhỏ nhất $j \varepsilon \ge a$ với $j \ge 1$. Với $a > 0$, bội này nhỏ hơn $a + \varepsilon \le b$, và với $a = 0$, bội này là $\varepsilon \le b$.
:::

::: answer chk:vcu-computing
1. Kết quả là $\Pi(k) = 2^k$ với $k = 0, 1, 2, 3$, $d = 3$ và $s = 8$.
2. Các số $\frac{i+1}{3} - x$ là $0.133$, $0.167$ và $0.1$, còn các số $x - \frac i3$ là $0.2$, $0.167$ và $0.233$. Kết quả là $0.233$.
3. Số hạng này là $3 \sqrt{2 \log 40/10000} = 0.081$.
:::

## Bài tập

::: solution exr:vcu-unit-intervals
Số chiều là $2$. Với $\{0, \frac12\}$, các số $a = 5, -1, \frac14, 0$ lần lượt cắt ra $\emptyset$, $\{0\}$, $\{\frac12\}$ và cả hai điểm. Với $x < y < z$, một đoạn chứa $x$ và $z$ sẽ chứa $y$, nên không có ba điểm nào bị tách hoàn toàn.
:::

::: solution exr:vcu-seven
Để một tập có $d$ điểm bị tách hoàn toàn, cần có $2^d$ tập khác nhau, và $2^3 > 7$. Bảy tập $\{1, \ldots, j\}$ với $j = 0, \ldots, 6$ tách hoàn toàn $\{1\}$. Chúng không tách hoàn toàn cặp $x < y$ nào, vì không có tập nào chứa $y$ mà không chứa $x$. Vậy số chiều là $1$.
:::

::: solution exr:vcu-three-points
Các đoạn cắt ra mọi tập con trừ $\{1, 3\}$, tức là $7$ tập con. Lớp này tách hoàn toàn $\emptyset$, ba tập có một điểm và ba cặp, kể cả $\{1, 3\}$: các vết $\emptyset$, $\{1\}$, $\{3\}$ và $\{1, 3\}$ lần lượt đến từ $\emptyset$, $\{1\}$, $\{3\}$ và $\{1, 2, 3\}$. Lớp này không tách hoàn toàn $\{1, 2, 3\}$. Vậy lớp tách hoàn toàn $7$ tập, và trong bổ đề dấu bằng xảy ra.
:::

::: solution exr:vcu-one-function
1. Ta có $\mathbb{E} \, \frac1N \sum_i \varepsilon_i f(X_i) = 0$, vì các dấu độc lập với mẫu và có kỳ vọng $0$.
2. Cận trên đúng là số lớn hơn trong hai số $0$ và $\frac12(\varepsilon_1 + \varepsilon_2)$. Số này bằng $1$ với xác suất $\frac14$, và bằng $0$ nếu không. Vậy $R_2 = \frac14$.
:::

::: solution exr:vcu-pajor
Với $\mathcal{A} = \emptyset$, không có gì cần chứng minh. Nếu $F = \emptyset$ và $\mathcal{A} = \{\emptyset\}$ thì $\mathcal{A}$ tách hoàn toàn một tập, là $\emptyset$. Bây giờ cho $F$ có ít nhất một điểm $x$, và giả sử bổ đề đúng với $F' = F \setminus \{x\}$. Cho $\mathcal{A}_0$ gồm các phần tử của $\mathcal{A}$ không chứa $x$, và cho $\mathcal{A}_1$ gồm các tập $A \setminus \{x\}$ với các phần tử $A$ chứa $x$. Cả hai là các lớp gồm các tập con của $F'$, và $\lvert \mathcal{A} \rvert = \lvert \mathcal{A}_0 \rvert + \lvert \mathcal{A}_1 \rvert$. Cho $\mathcal{S}_0$ và $\mathcal{S}_1$ lần lượt là lớp các tập con của $F'$ mà $\mathcal{A}_0$ và $\mathcal{A}_1$ tách hoàn toàn. Theo giả thiết quy nạp, $\lvert \mathcal{A} \rvert \le \lvert \mathcal{S}_0 \rvert + \lvert \mathcal{S}_1 \rvert = \lvert \mathcal{S}_0 \cup \mathcal{S}_1 \rvert + \lvert \mathcal{S}_0 \cap \mathcal{S}_1 \rvert$.

Mỗi $B \in \mathcal{S}_0 \cup \mathcal{S}_1$ bị $\mathcal{A}$ tách hoàn toàn, vì $x \notin B$. Với $B \in \mathcal{S}_0 \cap \mathcal{S}_1$, tập $B \cup \{x\}$ cũng bị $\mathcal{A}$ tách hoàn toàn: một tập con không chứa $x$ đến từ $\mathcal{A}_0$, và một tập con chứa $x$ đến từ $\mathcal{A}_1$. Các tập thuộc loại thứ nhất không chứa $x$, còn các tập thuộc loại thứ hai chứa $x$. Vậy $\mathcal{A}$ tách hoàn toàn ít nhất $\lvert \mathcal{A} \rvert$ tập.
:::

::: solution exr:vcu-powers
1. Ta có $\binom Nd = \prod_{j=0}^{d-1} \frac{N - j}{d - j}$, và $\frac{N-j}{d-j} \ge \frac Nd$ với $0 \le j < d$, vì $d(N - j) - N(d - j) = j(N - d) \ge 0$. Cận trên là @eq:vcu-binomial.
2. Với mỗi danh sách $(a_1, \ldots, a_d)$ gồm các phần tử của $\{0, 1, \ldots, N\}$, ta lấy tập các phần tử của danh sách, bỏ đi số $0$. Mỗi tập con của $\{1, \ldots, N\}$ có nhiều nhất $d$ điểm là tập ứng với một danh sách nào đó. Có $(N + 1)^d$ danh sách. Với $d = 0$, cả hai vế bằng $1$.
:::

::: solution exr:vcu-discs
*Cận dưới.* Lấy các đỉnh của một tam giác có ba cạnh dài $1$. Một hình tròn nhỏ quanh một đỉnh chỉ chứa đỉnh đó, một hình tròn nhỏ ở xa không chứa đỉnh nào, và một hình tròn lớn chứa cả ba. Hình tròn có bán kính $0.6$ quanh trung điểm của một cạnh chứa cả hai đầu của cạnh đó. Đỉnh thứ ba cách trung điểm này $\frac{\sqrt3}{2} > 0.6$.

*Cận trên.* Cho $x_1, \ldots, x_4$ là bốn điểm khác nhau. Các điều kiện $\sum_i v_i = 0$ và $\sum_i v_i x_i = 0$ là ba phương trình tuyến tính với $v \in \mathbb{R}^4$, nên có một nghiệm $v \ne 0$. Đổi dấu $v$ nếu cần, ta có $\sum_i v_i \lvert x_i \rvert^2 \ge 0$. Giả sử một hình tròn cắt ra các điểm có $v_i > 0$, và đặt $f(x) = r^2 - \lvert x - c \rvert^2$. Khi đó $f(x_i) > 0$ khi và chỉ khi $v_i > 0$. Vậy mọi số hạng của $\sum_i v_i f(x_i)$ ít nhất là $0$, và có một số hạng dương, vì $\sum_i v_i = 0$ và $v \ne 0$. Nhưng $\sum_i v_i f(x_i) = -\sum_i v_i \lvert x_i \rvert^2 \le 0$. Vậy không có bốn điểm nào bị tách hoàn toàn.
:::

::: solution exr:vcu-complement
1. Nếu $B = A \cap F$ thì $F \setminus B = A^c \cap F$. Khi $B$ chạy qua mọi tập con của $F$ thì $F \setminus B$ cũng chạy qua mọi tập con của $F$. Với hàm tăng trưởng, ta có $\mathbf{1}_{A^c}(x_i) = 1 - \mathbf{1}_A(x_i)$, nên số các vectơ của hai lớp bằng nhau với mỗi cách chọn các điểm.
2. Số chiều là $2$. Với $x < y$, các nửa đường thẳng cắt ra $\emptyset$, $\{x\}$ và $\{x, y\}$, còn $(x, \infty)$ cắt ra $\{y\}$. Với ba điểm $x < y < z$, không có phần tử nào của lớp cắt ra $\{x, z\}$.
:::

::: solution exr:vcu-tail
Viết $Z$ thành một hàm $h$ của các điểm $x_1, \ldots, x_N$. Theo quy tắc về cận trên đúng, $h$ là cận trên đúng trên một lớp đếm được, nên $h$ đo được. Nếu chỉ $x_k$ thay đổi thì $P_N f$ thay đổi một lượng $\frac1N \lvert f(x_k) - f(x_k') \rvert \le \frac1N$ với mỗi $f \in \mathcal{F}$, còn $Pf$ không thay đổi. Vậy $P_N f - Pf$ và giá trị tuyệt đối của hiệu này thay đổi nhiều nhất $\frac1N$, và cận trên đúng cũng vậy. Phần 2 của @prop:mart-azuma với $c_k = \frac1N$ có $\sum_k c_k^2 = \frac1N$ và cho cả hai cận với $e^{-Nt^2/2}$.
:::

::: solution exr:vcu-k-intervals
Số chiều là $2k$. Lấy $2k$ điểm theo thứ tự tăng dần và một tập con $B$. Giữa hai khối gồm các điểm liền nhau của $B$ có một điểm không thuộc $B$. Vậy $m$ khối cần ít nhất $2m - 1$ điểm, và $m \le k$. Lấy một đoạn cho mỗi khối, ta cắt ra được $B$. Với $2k + 1$ điểm $x_1 < \cdots < x_{2k+1}$, lấy $B = \{x_1, x_3, \ldots, x_{2k+1}\}$. Một đoạn chứa hai điểm của $B$ sẽ chứa một điểm không thuộc $B$. Vậy sẽ cần đến $k + 1$ đoạn.
:::

::: solution exr:vcu-linear
*Cận trên.* Cho $x_1, \ldots, x_{k+1}$ là các điểm khác nhau của $S$. Ánh xạ $f \mapsto (f(x_1), \ldots, f(x_{k+1}))$ là tuyến tính, nên ảnh của ánh xạ này có số chiều không vượt quá $k$. Có một vectơ $v \ne 0$ thỏa mãn $\sum_i v_i f(x_i) = 0$ với mọi $f \in L$. Đổi dấu $v$ nếu cần, ta có một $v_i$ dương. Giả sử $\{f > 0\}$ cắt ra các điểm có $v_i > 0$. Khi đó $v_i f(x_i) > 0$ với các $i$ này. Với các $i$ còn lại, $v_i \le 0$ và $f(x_i) \le 0$, nên $v_i f(x_i) \ge 0$. Khi đó tổng sẽ dương, mâu thuẫn. Vậy không có $k + 1$ điểm nào bị tách hoàn toàn.

*Cận dưới.* Với $k = 0$, lớp chỉ có một phần tử $\emptyset$ và có số chiều $0$. Cho $k \ge 1$. Trong không gian đối ngẫu $L^*$, xét các phép lấy giá trị $\delta_x(f) = f(x)$ với $x \in S$. Nếu $\delta_x(f) = 0$ với mọi $x$ thì $f = 0$. Vậy các $\delta_x$ sinh ra $L^*$, và có các điểm $x_1, \ldots, x_k$ mà các phép lấy giá trị tại đó là một cơ sở của $L^*$. Khi đó $f \mapsto (f(x_1), \ldots, f(x_k))$ là một song ánh từ $L$ đến $\mathbb{R}^k$. Với một tập con $B$, chọn $f$ có giá trị $1$ tại các điểm của $B$ và $-1$ tại các điểm còn lại.
:::

::: solution exr:vcu-radon
1. Các điều kiện $\sum_i v_i = 0$ và $\sum_i v_i x_i = 0$ là $n + 1$ phương trình tuyến tính với $v \in \mathbb{R}^{n+2}$. Lấy một nghiệm $v \ne 0$, và đặt $I = \{i : v_i > 0\}$ và $J = \{i : v_i \le 0\}$. Cả hai tập đều khác rỗng, và $\sigma = \sum_{i \in I} v_i = \sum_{i \in J} (-v_i) > 0$. Điểm $\sum_{i \in I} \frac{v_i}{\sigma} x_i = \sum_{i \in J} \frac{-v_i}{\sigma} x_i$, gọi là $y$, thuộc cả hai bao lồi.
2. Giả sử một nửa không gian $H$ cắt ra các điểm $x_i$ với $i \in I$. Khi đó $H$ lồi và chứa $y$. Phần bù của $H$ cũng lồi, và chứa các $x_i$ với $i \in J$. Vậy phần bù này chứa $y$, mâu thuẫn.
3. Với một tập con $B$, cho $a_i = -1$ nếu $e_i \in B$ và $a_i = 1$ nếu không. Cho $b = 0$ nếu $0 \in B$, và $b = -\frac12$ nếu không. Khi đó $\langle a, 0 \rangle = 0 \le b$ khi và chỉ khi $0 \in B$, và $\langle a, e_i \rangle = a_i \le b$ khi và chỉ khi $e_i \in B$.
:::

::: solution exr:vcu-sine
1. Với một $j$ cố định, ta có
$$ m x_j = 2^{-j} + \sum_{i<j} (1 - y_i) 2^{i-j} + (1 - y_j) + \sum_{i>j} (1 - y_i) 2^{i-j} . $$
Tổng cuối là một số nguyên chẵn, nên không làm thay đổi $\sin(\pi m x_j)$. Cho $\theta$ là tổng của hai số hạng đầu. Số này ít nhất là $2^{-j}$, và không vượt quá $2^{-j} + \sum_{i<j} 2^{i-j} = 2^{-j} + 1 - 2^{1-j} = 1 - 2^{-j}$. Vậy $0 < \theta < 1$ và $\sin(\pi\theta) > 0$. Với $y_j = 1$, giá trị sin là $\sin(\pi\theta) > 0$. Với $y_j = 0$, giá trị sin là $\sin(\pi\theta + \pi) < 0$.
2. Ta có $m = 1 + 2 + 4 + 8 = 15$. Các số $m x_j$ là $7.5$, $3.75$ và $1.875$. Mỗi số nhỏ hơn một số nguyên chẵn một lượng nhỏ hơn $1$, nên cả ba giá trị sin đều âm.
:::

::: solution exr:vcu-lower
1. Lớp cắt ra tập các điểm có $\frac{N_j}{N} > \frac1d$. Với một $A$ như vậy, số $P_N(A) - P(A)$ là tổng của các số hạng dương $\frac{N_j}{N} - \frac1d$. Tổng của mọi số hạng bằng $0$, nên tổng của các số hạng dương bằng một nửa tổng các giá trị tuyệt đối.
2. Áp dụng bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ $\frac32$ và $3$ cho $\lvert Y \rvert^{2/3} \cdot \lvert Y \rvert^{4/3}$, ta được $\mathbb{E} Y^2 \le (\mathbb{E} \lvert Y \rvert)^{2/3} (\mathbb{E} Y^4)^{1/3}$. Lấy lũy thừa $\frac32$. Ở đây $\mathbb{E} Y^2 > 0$. Với mômen cấp bốn, đặt $p = \frac1d$. Khi đó $Y$ là tổng của $N$ biến quy tâm độc lập $\xi_i$ nhận các giá trị $1 - p$ và $-p$. Đặt $\sigma^2 = \mathbb{E} Y^2 = Np(1 - p)$. Trong $\mathbb{E}(\sum_i \xi_i)^4$, chỉ còn lại các số hạng gồm các cặp, nên $\mathbb{E} Y^4 \le N \, \mathbb{E} \xi_1^4 + 3 (N \, \mathbb{E} \xi_1^2)^2 \le \sigma^2 + 3 \sigma^4$, vì $\lvert \xi_i \rvert \le 1$. Vì $p \le \frac12$ và $Np \ge 1$, ta có $\sigma^2 \ge \frac12$. Vậy $\sigma^2 \le 2 \sigma^4$ và $\mathbb{E} Y^4 \le 5 \sigma^4$.
3. Theo phần 2, $\mathbb{E} \lvert Y \rvert \ge \sigma^3/(\sqrt5 \, \sigma^2) = \sigma/\sqrt5 \ge \sqrt{N/(10d)}$, vì $\sigma^2 \ge \frac{N}{2d}$. Mọi $N_j$ có cùng phân phối. Vậy kỳ vọng trong phần 1 ít nhất là $\frac12 \cdot d \cdot \frac1N \sqrt{\frac{N}{10d}} = \frac{1}{2\sqrt{10}} \sqrt{\frac dN}$.
4. Lớp $\{\emptyset, S\}$ tách hoàn toàn mỗi tập có một điểm, nên có số chiều $1$. Sai số với $\emptyset$ và với $S$ bằng $0$.
:::

::: solution exr:vcu-net
1. Giả sử mẫu không cắt một tập $A \in \mathcal{A}$ có $P(A) \ge \varepsilon$. Theo quy tắc, có các $C_k \in \mathcal{C}$ sao cho $\mathbf{1}_{C_k} \to \mathbf{1}_A$ tại mỗi điểm. Khi đó $P(C_k) \to P(A) > \frac\varepsilon2$, và với $k$ đủ lớn, tập $C_k$ trùng với $A$ tại $N$ điểm của mẫu. Vậy $E_1$ xảy ra. Tập $E_1$ là một biến cố vì $\mathcal{C}$ đếm được.
2. Cho mẫu thứ nhất cố định và thuộc $E_1$. Cho $C$ là tập đầu tiên trong một danh sách của $\mathcal{C}$ mà mẫu không cắt và có $q = P(C) > \frac\varepsilon2$. Số điểm của $X'$ trong $C$ có kỳ vọng $Nq$ và có phương sai không vượt quá $Nq$. Theo bất đẳng thức Chebyshev (@thm:chebyshev-inequality), số này nhỏ hơn $\frac12 Nq$ với xác suất không vượt quá $\frac{4}{Nq} \le \frac{8}{N\varepsilon} \le \frac12$, vì $N\varepsilon \ge 80 \log 2 > 16$. Nếu không, số này ít nhất là $\frac12 Nq \ge \frac14 \varepsilon N$, và $E_2$ xảy ra. Vậy $\mathbb{P}(E_2) \ge \frac12 \mathbb{P}(E_1)$.
3. Việc đổi chỗ không làm thay đổi phân phối của $2N$ điểm. Cố định các điểm này và chỉ xét các phép đổi chỗ ngẫu nhiên. Biến cố ứng với một tập $C$ chỉ phụ thuộc vào dạng của $C$ trên $2N$ điểm, và có nhiều nhất $\Pi(2N)$ dạng. Cố định một dạng. Nếu cả hai điểm của một cặp nào đó thuộc $C$ thì $X$ luôn cắt $C$. Nếu không, cho $h$ là số các cặp có một điểm thuộc $C$. Biến cố xảy ra chỉ khi $h \ge \varepsilon N/4$ và cả $h$ điểm này nằm trong mẫu thứ hai. Xác suất của điều này là $2^{-h} \le 2^{-\varepsilon N/4}$. Dùng cận hợp trên các dạng, ta được khẳng định cần chứng minh.
4. Theo các phần 2 và 3 và @eq:vcu-sauer, $\mathbb{P}(E_1) \le 2 \, (2eN/d)^d \, 2^{-\varepsilon N/4}$. Vế phải không vượt quá $\frac12$ nếu $4 \, (2eN/d)^d \le 2^{\varepsilon N/4}$. Vì $4^{1/d} \le 4$, chỉ cần có $\log \frac{8eN}{d} \le \frac{\log 2}{4} \cdot \frac{\varepsilon N}{d}$. Đặt $u = \varepsilon N/d$ và $\ell = \log \frac2\varepsilon \ge \log 2$. Khi đó $u \ge 80 \ell$ và $\log \frac{8eN}{d} = \log(4e) + \log u + \ell$. Hiệu $\frac{\log 2}{4} u - \log u$ tăng khi $u \ge 6$. Vậy ta chỉ cần xét trường hợp $u = 80 \ell$, tức là $\log(4e) + \log 80 + \log \ell + \ell \le 20 \ell \log 2$. Với $\ell = \log 2$, vế trái là $7.09$ và vế phải là $9.61$. Với $\ell$ lớn hơn, vế trái có đạo hàm không vượt quá $1 + \frac{1}{\log 2} < 2.5$, còn vế phải có đạo hàm $20 \log 2 > 13$.
:::

::: solution exr:vcu-haussler
1. Ta quy nạp theo $m$. Với $m = 0$, có một vectơ và không có cạnh nào. Cho $m \ge 1$. Cho $V_0$ và $V_1$ lần lượt là tập các $u \in \{0, 1\}^{m-1}$ có $(u, 0) \in V$ và có $(u, 1) \in V$. Khi đó $\lvert V \rvert = \lvert V_0 \cup V_1 \rvert + \lvert V_0 \cap V_1 \rvert$. Các cạnh ở vị trí cuối ứng với các $u \in V_0 \cap V_1$. Các cạnh còn lại là các cạnh của $V_0$ hoặc của $V_1$. Mỗi cạnh trong số đó là một cạnh của $V_0 \cup V_1$, và một cạnh có mặt trong cả hai tập là một cạnh của $V_0 \cap V_1$. Lớp $V_0 \cup V_1$ có số chiều không vượt quá $d$. Nếu $V_0 \cap V_1$ khác rỗng và tách hoàn toàn $B$ thì $V$ tách hoàn toàn $B \cup \{m\}$, nên $V_0 \cap V_1$ có số chiều không vượt quá $d - 1$. Theo giả thiết quy nạp, $V$ có nhiều nhất
$$ d \, \lvert V_0 \cup V_1 \rvert + (d - 1) \lvert V_0 \cap V_1 \rvert + \lvert V_0 \cap V_1 \rvert = d \, \lvert V \rvert $$
cạnh.
2. Với $z > 0$, đặt $V_z = \{v : w(v) \ge z\}$. Một cạnh có hai đầu $v, v'$ có trọng số $\min(w(v), w(v')) = \int_0^\infty \mathbf{1}_{v, v' \in V_z} \, dz$. Theo phần 1 cho các tập $V_z$, tổng trên mọi cạnh không vượt quá $\int_0^\infty d \, \lvert V_z \rvert \, dz = d \sum_v w(v)$.
3. Các điểm $Y_1, \ldots, Y_{s-1}$ chia các chỉ số $1, \ldots, k$ thành các nhóm có cùng vectơ, và có nhiều nhất $\Pi(s - 1)$ nhóm. Điểm cuối chia một nhóm có $b$ phần tử thành $b_1$ chỉ số có $Y_s \in A_i$ và $b_2$ chỉ số còn lại. Nếu có cạnh ở vị trí cuối thì cạnh này có trọng số $\min(b_1, b_2) \ge b_1 b_2/b$. Nếu không có cạnh này thì số $b_1 b_2/b$ bằng $0$. Tích $b_1 b_2$ là số các cặp $i < j$ của nhóm có $Y_s \in A_i \mathbin{\triangle} A_j$. Với mỗi cặp, điều này xảy ra với xác suất ít nhất là $\varepsilon^2$. Vậy kỳ vọng của trọng số ứng với nhóm này ít nhất là $\frac1b \cdot \frac{b(b-1)}{2} \varepsilon^2 = \frac{\varepsilon^2}{2} (b - 1)$. Tổng trên các nhóm ít nhất là $\frac{\varepsilon^2}{2} (k - \Pi(s - 1))$.
4. Các điểm $Y_1, \ldots, Y_s$ có vai trò như nhau, nên kỳ vọng của tổng trọng số các cạnh là như nhau ở mỗi vị trí. Theo phần 2, tổng trọng số không vượt quá $dk$. Nếu $k \le \Pi(s - 1)$ thì không có gì cần chứng minh thêm. Cho $k > \Pi(s - 1)$. Khi đó
$$ dk \ge s \cdot \frac{\varepsilon^2}{2} \big( k - \Pi(s - 1) \big) \ge 2d \, \big( k - \Pi(s - 1) \big) , $$
và $k \le 2 \Pi(s - 1)$. Vì $d \le 4d - 1 \le s - 1 < 4d/\varepsilon^2$, @eq:vcu-sauer cho $k \le 2 (4e/\varepsilon^2)^d$. Không có $\log k$, vì mẫu không cần phân biệt mọi cặp cùng một lúc: một điểm mới chỉ cần chia nhiều nhóm, tính trung bình.
:::

::: solution exr:vcu-table
1. Phần kiểm thử `TestHalfPlaneTable` cho các trung bình sau. Cận là $2 \sqrt{2 \log(2c(N))/N}$.

| $N$ | số mẫu | trung bình | cận | trung bình nhân với $\sqrt N$ |
| --- | --- | --- | --- | --- |
| $10$ | $1000$ | $0.3734$ | $2.043$ | $1.18$ |
| $30$ | $500$ | $0.2251$ | $1.411$ | $1.23$ |
| $100$ | $200$ | $0.1231$ | $0.890$ | $1.23$ |
| $300$ | $50$ | $0.0716$ | $0.568$ | $1.24$ |
| $1000$ | $20$ | $0.0425$ | $0.341$ | $1.34$ |

2. Không. Cột cuối luôn nằm giữa $1.18$ và $1.34$, và trung bình cuối có sai số chuẩn là $0.002$. Cận nhân với $\sqrt N$ tăng $1.67$ lần từ hàng đầu đến hàng cuối. Chương 10 chứng minh rằng kỳ vọng không vượt quá một hằng số nhân với $1/\sqrt N$.
:::

::: solution exr:vcu-lean-line
Với ba điểm, cho $B$ gồm điểm nhỏ nhất và điểm lớn nhất. Nếu $am \le b$, $aM \le b$ và $m < y < M$ thì $ay \le b$.

```lean
example :
    (∀ B ⊆ ({0, 1} : Finset ℝ), ∃ a b : ℝ, ∀ x ∈ ({0, 1} : Finset ℝ), x ∈ B ↔ a * x ≤ b) ∧
    ∀ F : Finset ℝ, F.card = 3 → ∃ B ⊆ F, ¬ ∃ a b : ℝ, ∀ x ∈ F, x ∈ B ↔ a * x ≤ b := by
  constructor
  · intro B _
    refine ⟨if (1 : ℝ) ∈ B then -1 else 1, if (0 : ℝ) ∈ B then 0 else -1 / 2, ?_⟩
    intro x hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl <;> split_ifs <;> simp [*] <;> norm_num
  · intro F hF
    have hne : F.Nonempty := Finset.card_pos.mp (by omega)
    have two : ({F.min' hne, F.max' hne} : Finset ℝ).card < F.card :=
      Finset.card_le_two.trans_lt (by omega)
    obtain ⟨y, hyF, hy⟩ := Finset.exists_mem_notMem_of_card_lt_card two
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hy
    have low : F.min' hne < y := lt_of_le_of_ne (F.min'_le y hyF) (Ne.symm hy.1)
    have high : y < F.max' hne := lt_of_le_of_ne (F.le_max' y hyF) hy.2
    refine ⟨{F.min' hne, F.max' hne}, ?_, ?_⟩
    · intro x hx
      simp only [Finset.mem_insert, Finset.mem_singleton] at hx
      rcases hx with rfl | rfl
      · exact F.min'_mem hne
      · exact F.max'_mem hne
    · rintro ⟨a, b, h⟩
      have hmin := (h _ (F.min'_mem hne)).1 (by simp)
      have hmax := (h _ (F.max'_mem hne)).1 (by simp)
      have out : ¬ a * y ≤ b := fun hle => by
        have := (h y hyF).2 hle
        simp [hy.1, hy.2] at this
      rcases le_total 0 a with ha | ha <;> nlinarith
```
:::
