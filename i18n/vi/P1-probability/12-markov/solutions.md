---
title: Lời giải
source: content/P1-probability/12-markov/solutions.md
source_hash: "c501ed59"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:markov-property
1. $P(2, 3) P(3, 2) P(2, 1) = \frac12 \cdot \frac13 \cdot \frac12 = \frac{1}{12}$.
2. Thêm hai ngày nắng rồi một ngày không nắng: $0.7 \cdot 0.7 \cdot 0.3 = 0.147$.
3. Các trạng thái là 0, 1, 2. Các hàng là $P(0, 1) = 1$; $P(1, 0) = P(1, 2) = \frac12$; $P(2, 1) = 1$. Mọi phần tử khác bằng 0.
:::

::: answer chk:markov-n-step
1. $P^2(1, j) = \sum_k P(1, k) P(k, j) = P(2, j)$, vì $P(1, 2) = 1$. Vậy hàng là $\left(\frac12, 0, \frac12\right)$.
2. $P^2(2, 0) = 0.2 \cdot 0.7 + 0.3 \cdot 0.3 + 0.5 \cdot 0.2 = 0.14 + 0.09 + 0.10 = 0.33$.
3. Theo @eq:markov-ck với $m = n$, $P^{2n}(i, i) = \sum_k P^n(i, k) P^n(k, i)$. Mọi số hạng đều không âm, nên tổng không nhỏ hơn số hạng ứng với $k = j$.
:::

::: answer chk:markov-classes
1. Với $0 < p < 1$ các lớp là $\{0\}$, $\{1, 2, 3\}$ và $\{4\}$. Các lớp $\{0\}$ và $\{4\}$ là đóng; $\{1, 2, 3\}$ thì không, vì xích đi từ 1 đến 0.
2. Hành trình $1 \to 2 \to 3 \to 1$ cho thấy mọi trạng thái liên thông với nhau, nên xích là tối giản. $P(3, 3) = \frac13 > 0$, nên $d(3) = 1$, và mọi trạng thái có chu kỳ 1 theo @prop:markov-period-class.
3. Chu trình 5 đỉnh là một chu trình lẻ, nên nó không phải đồ thị hai phía, và chu kỳ là 1 theo @ex:markov-graph-period. Chu trình 6 đỉnh là đồ thị hai phía, và chu kỳ là 2.
:::

::: answer chk:markov-hitting
1. Các phương trình là $r_1 = \frac12 r_2 + \frac12$, $r_2 = \frac12 r_1 + \frac12 r_3$, $r_3 = \frac12 r_2$. Phương trình ở giữa nói rằng $r_1, r_2, r_3$ lập thành cấp số cộng với $r_0 = 1$ và $r_4 = 0$, nên $r_1 = \frac34$. Với độ dài, $k_1 = 1 + \frac12 k_2$, $k_3 = 1 + \frac12 k_2$, và $k_2 = 1 + \frac12 (k_1 + k_3) = 2 + \frac12 k_2$, nên $k_2 = 4$.
2. Với trạng thái bằng độ dài chuỗi ngửa hiện tại, $k_0 = 1 + \frac12 k_1 + \frac12 k_0$, $k_1 = 1 + \frac12 k_2 + \frac12 k_0$, $k_2 = 1 + \frac12 k_0$, và $k_3 = 0$. Nghiệm là $k_0 = 14$.
3. Cho $A = \{\text{nắng}\}$. Khi đó $k_C = 1 + 0.4 k_C + 0.3 k_R$ và $k_R = 1 + 0.3 k_C + 0.5 k_R$. Phương trình thứ hai cho $k_R = 2 + 0.6 k_C$, và khi đó phương trình thứ nhất cho $0.42 k_C = 1.6$, nên $k_C = \frac{80}{21} \approx 3.81$ ngày. Để kiểm tra, thời gian quay lại trung bình về nắng là $1 + 0.2 k_C + 0.1 k_R = 1 + \frac{16}{21} + \frac{9}{21} = \frac{46}{21}$, đúng như @eq:markov-kac nói.
:::

::: answer chk:markov-recurrence
1. $P^{2n}(0, 0) = a_n$, và cận trên của @lem:markov-central-binomial cho khẳng định. $P^4(0, 0) = \binom42 2^{-4} = \frac{6}{16} = \frac38$, nhỏ hơn $\frac{1}{\sqrt5} \approx 0.447$.
2. Các trạng thái 0 và 3 là hấp thụ, nên chúng hồi quy. Các trạng thái 1 và 2 tạo thành một lớp không đóng, nên chúng tạm thời.
3. Theo @prop:markov-returns-geometric số lần quay lại trung bình là $\frac{3/4}{1/4} = 3$. Theo @thm:recurrence-criterion, $\sum_{n \ge 0} P^n(i, i) = \frac{1}{1 - 3/4} = 4$: lần thăm tại thời điểm 0 và 3 lần quay lại.
:::

::: answer chk:markov-stationary
1. Các phương trình là $\pi_1 = \frac12 \pi_2 + \frac13 \pi_3$, $\pi_2 = \pi_1 + \frac13 \pi_3$, $\pi_3 = \frac12 \pi_2 + \frac13 \pi_3$. Phương trình cuối cho $\pi_3 = \frac34 \pi_2$, và phương trình đầu cho $\pi_1 = \frac34 \pi_2$. Vậy $\pi = \frac{1}{10}(3, 4, 3)$, và thời gian quay lại trung bình về 1 là $\frac{10}{3}$.
2. $\pi = \left(\frac{b}{a + b}, \frac{a}{a + b}\right)$. Kiểm tra: $\pi(0) a = \pi(1) b$, nên các dòng giữa hai trạng thái cân bằng.
3. $\pi(1) = \frac38$, nên thời gian quay lại trung bình là $\frac83$.
:::

::: answer chk:markov-convergence
1. $\frac12 (0.3 + 0 + 0.3) = 0.3$, đạt được tại biến cố $\{1\}$, trạng thái thứ nhất.
2. $\frac12 \sum_j |P(0, j) - \pi(j)|$. Trạng thái thứ nhất có $0.7 - \frac{21}{46} = \frac{11.2}{46}$, và nó là trạng thái duy nhất với $P(0, j) > \pi(j)$. Theo @prop:markov-tv-formula khoảng cách là $\frac{11.2}{46} \approx 0.2435$.
3. Chu trình 6 đỉnh là đồ thị hai phía. Tô các đỉnh của nó màu đen và trắng; các đỉnh kề nhau có màu khác nhau. Mỗi bước đổi màu của mỗi bản sao, nên hai bản sao luôn có màu khác nhau, và chúng không bao giờ ở cùng một đỉnh.
:::

::: answer chk:markov-ergodic
1. Mỗi đỉnh có bậc 2, nên phân phối dừng là đều, $\frac17$ tại mỗi đỉnh, và thời gian quay lại trung bình là 7.
2. $P(3, 1) = \frac13 > 0$, nhưng $P(1, 3) = 0$. Cân bằng chi tiết sẽ cần $\pi(3) \cdot \frac13 = \pi(1) \cdot 0$, nên $\pi(3) = 0$. Nhưng phân phối dừng là $\frac{1}{10}(3, 4, 3)$, với $\pi(3) > 0$, và nó là phân phối dừng duy nhất.
3. Mỗi ô có bậc 14, nên phân phối dừng là đều, và thời gian quay lại trung bình là 64 nước đi.
:::

## Bài tập

::: solution exr:markov-weather-paths
1. $P(S, C) P(C, C) P(C, R) = 0.2 \cdot 0.4 \cdot 0.3 = 0.024$.
2. $P^3(0, 2) = 0.57 \cdot 0.1 + 0.25 \cdot 0.3 + 0.18 \cdot 0.5 = 0.057 + 0.075 + 0.09 = 0.222$.
3. Chỉ giữ các trạng thái nắng và nhiều mây. Bắt đầu với $(1, 0)$, và nhân với các hàng thu hẹp về các trạng thái này: $(0.7, 0.2)$, rồi $(0.7 \cdot 0.7 + 0.2 \cdot 0.3, \ 0.7 \cdot 0.2 + 0.2 \cdot 0.4) = (0.55, 0.22)$, rồi $(0.451, 0.198)$. Xác suất là $0.451 + 0.198 = 0.649$.
:::

::: solution exr:markov-two-state
1. Với $n = 0$ công thức cho 1. Theo @eq:markov-n-step, $P^{n+1}(0, 0) = P^n(0, 0)(1 - a) + (1 - P^n(0, 0)) b = b + (1 - a - b) P^n(0, 0)$. Thay công thức với $n$ vào vế phải: $b + (1 - a - b)\frac{b}{a + b} = \frac{b}{a + b}$, và số hạng thứ hai nhận thêm một thừa số $1 - a - b$.
2. Phân phối dừng là $\left(\frac{b}{a + b}, \frac{a}{a + b}\right)$. Vì $|1 - a - b| < 1$, $P^n(0, 0) \to \frac{b}{a + b} = \pi(0)$, với tốc độ $|1 - a - b|^n$.
3. Với $a = b = 1$ xích luân phiên giữa 0 và 1. Công thức vẫn đúng và cho $P^n(0, 0) = \frac12 (1 + (-1)^n)$, không có giới hạn: xích có chu kỳ 2.
:::

::: solution exr:markov-doubly-stochastic
Với phân phối đều $u(i) = \frac{1}{|S|}$, $\sum_i u(i) P(i, j) = \frac{1}{|S|} \sum_i P(i, j) = \frac{1}{|S|}$, vì cột của $j$ có tổng bằng 1. Với bộ bài, cho $q(\rho)$ là xác suất để lần xáo áp dụng hoán vị $\rho$. Xác suất đi từ thứ tự $\sigma$ đến thứ tự $\tau$ là $q(\rho)$ với hoán vị duy nhất $\rho$ đưa $\sigma$ thành $\tau$. Với một $\tau$ cố định, mỗi $\rho$ đến từ đúng một $\sigma$, nên cột của $\tau$ có tổng $\sum_\rho q(\rho) = 1$. Ma trận là ngẫu nhiên kép, và phân phối đều là dừng.
:::

::: solution exr:markov-classes-find
Các hành trình $1 \to 2 \to 1$ và $3 \to 4 \to 5 \to 3$ cho các lớp $\{1, 2\}$ và $\{3, 4, 5\}$, và 6 là hấp thụ. Không có mũi tên nào đi vào 1 hoặc 2 từ các trạng thái khác, và không có mũi tên nào rời 6. Lớp đóng là $\{6\}$. Lớp $\{1, 2\}$ không đóng ($2 \to 3$), và $\{3, 4, 5\}$ không đóng ($5 \to 6$). Các trạng thái 1 và 2 có chu kỳ 2. Một lần quay lại 3, 4 hoặc 5 đi vòng quanh chu trình $3 \to 4 \to 5 \to 3$, nên các trạng thái này có chu kỳ 3.
:::

::: solution exr:markov-roulette
Ở đây $\rho = \frac{19}{18}$. Xác suất phá sản là $\frac{\rho^{10} - \rho^{20}}{1 - \rho^{20}} \approx 0.632$, và số lần cược trung bình là $\frac{10}{q - p} - \frac{20}{q - p} \cdot \frac{1 - \rho^{10}}{1 - \rho^{20}} \approx 97.7$, với $q - p = \frac{1}{37}$. Trong một cuộc chơi công bằng, xác suất phá sản là $\frac12$ và trung bình là $10 \cdot 10 = 100$ lần cược. Lợi thế nhỏ $\frac{1}{37}$ mỗi lần cược làm xác suất phá sản tăng thêm $0.13$.
:::

::: solution exr:markov-function
Biết $Y_0 = a$ và $Y_1 = a$, xích đã có $X_0 = 1$ và $X_1 = 2$, vì $2 \to 3$ sẽ cho $Y_1 = b$. Khi đó $X_2 = 3$ và $Y_2 = b$. Vậy $\mathbb{P}(Y_2 = a \mid Y_1 = a, Y_0 = a) = 0$. Biết $Y_0 = b$ và $Y_1 = a$, xích đã có $X_0 = 3$, $X_1 = 1$, nên $X_2 = 2$ và $Y_2 = a$: xác suất có điều kiện bằng 1. Cả hai điều kiện đều có xác suất dương $\frac13$. Phân phối của $Y_2$ khi biết quá khứ phụ thuộc vào nhiều hơn $Y_1$, nên $(Y_n)$ không phải là một xích Markov. Trạng thái $a$ che giấu việc xích đang ở 1 hay ở 2.
:::

::: solution exr:markov-patterns
1. Cho trạng thái là 0 (chưa có tiến triển) hoặc 1 (lần tung cuối là ngửa). Một lần ngửa từ 0 chuyển đến 1. Từ 1, một lần ngửa giữ trạng thái 1, và một lần sấp kết thúc việc chờ. Vậy $k_0 = 1 + \frac12 k_1 + \frac12 k_0$ và $k_1 = 1 + \frac12 k_1$. Khi đó $k_1 = 2$ và $k_0 = 2 + k_1 = 4$.
2. Các phương trình của @chk:markov-hitting cho $k_0 = 2 + k_1$, $k_1 = \frac32 + \frac34 k_0$, nên $k_0 = \frac72 + \frac34 k_0$ và $k_0 = 14$.
3. Mỗi mẫu xuất hiện tại một cặp thời điểm cho trước với xác suất $\frac14$, nên về lâu dài mỗi mẫu xuất hiện trung bình một lần trong 4 cặp. Các lần xuất hiện của HH có thể chồng lên nhau: các lần tung HHH chứa hai lần. Vậy HH đến thành cụm, và các khoảng trống giữa các cụm trung bình dài hơn 4. Các lần xuất hiện của HT không thể chồng lên nhau. Trong xích, một lần thất bại của HT tại trạng thái 1 là một lần ngửa, giữ bước ngẫu nhiên ở 1. Còn một lần thất bại của HH tại trạng thái 1 là một lần sấp, đưa nó về 0.
:::

::: solution exr:markov-reflecting-walk
Theo @thm:first-step-analysis, $k_N = 0$, $k_0 = 1 + k_1$, và $k_i = 1 + \frac12 (k_{i-1} + k_{i+1})$ với $0 < i < N$. Dãy $N^2 - i^2$ thỏa mãn các phương trình này: $1 + \frac12 (2N^2 - (i - 1)^2 - (i + 1)^2) = 1 + N^2 - i^2 - 1$, và $1 + N^2 - 1 = N^2$. Các phương trình xác định nghiệm: $k_0$ và phương trình đầu cho $k_1$, và các phương trình ở giữa cho mỗi $k_{i+1}$ từ $k_i$ và $k_{i-1}$. Vậy $k_N$ là một hàm tuyến tính của $k_0$, và $k_N = 0$ xác định $k_0$. Nghiệm là hữu hạn, nên nó là nghiệm nhỏ nhất, và $k_i = N^2 - i^2$.
:::

::: solution exr:markov-period-gcd
Các thời điểm quay lại là các tổng $3a + 5b$ với $a, b \ge 0$ và $a + b \ge 1$. Ước chung lớn nhất của 3 và 5 là 1, nên chu kỳ là 1. Tập này là $R(i) = \{3, 5, 6, 8, 9, 10, 11, \dots\}$: các số 1, 2, 4 và 7 bị thiếu, và $8 = 3 + 5$, $9 = 3 \cdot 3$, $10 = 2 \cdot 5$ cho ba phần tử liên tiếp, nên mọi $n \ge 8$ là một phần tử. $N$ nhỏ nhất là 8. Trong @exr:markov-large-returns, $1 = 2 \cdot 3 - 5$ cho $p = 6$ và $q = 5$, và cận $q^2 = 25$ lớn hơn 8 nhiều. Giá trị chính xác $ab - a - b + 1$ với hai số nguyên tố cùng nhau $a$ và $b$ là một định lý của Sylvester.
:::

::: solution exr:markov-biased-walk
1. Một lần quay lại trong $2n$ bước có $n$ bước lên và $n$ bước xuống, nên $P^{2n}(0, 0) = \binom{2n}{n} p^n q^n$. Vì $\binom{2n}{n} \le 2^{2n}$, số này không vượt quá $(4pq)^n$. Ngoài ra $1 - 4pq = (p + q)^2 - 4pq = (p - q)^2 > 0$.
2. Chuỗi $\sum_n (4pq)^n$ hội tụ, nên $\sum_n P^n(0, 0) < \infty$ và 0 là tạm thời. Bước ngẫu nhiên là tối giản, nên mọi trạng thái đều tạm thời.
3. $X_n$ là một tổng các bước độc lập với kỳ vọng $p - q \ne 0$. Theo luật mạnh, $\frac{X_n}{n} \to p - q$ với xác suất 1, nên $|X_n| \to \infty$, và bước ngẫu nhiên chỉ thăm 0 hữu hạn lần.
:::

::: solution exr:markov-king
Bước đi của quân vua là bước ngẫu nhiên trên một đồ thị, nên $\pi(u) = \frac{\deg u}{2|E|}$ theo @ex:markov-graph-walk. Bàn cờ có 4 ô góc bậc 3, 24 ô cạnh bậc 5 và 36 ô bên trong bậc 8. Các bậc có tổng $12 + 120 + 288 = 420$. Một ô góc có $\pi = \frac{3}{420} = \frac{1}{140}$, nên theo @eq:markov-kac thời gian quay lại trung bình là 140 nước đi.
:::

::: solution exr:markov-restart
Biến cố $A$ là hợp rời của các biến cố $\{X_0 = i_0, \dots, X_m = i_m\}$ với $i_m = i$, một biến cố cho mỗi đường đi trong một tập $B$ các đường đi. Lấy tổng @eq:markov-path theo các đường đi này:
$$ \mathbb{P}(A \cap \{X_{m+1} = j_1, \dots, X_{m+n} = j_n\}) = \sum_{(i_0, \dots, i_m) \in B} \mu(i_0) P(i_0, i_1) \cdots P(i_{m-1}, i) \cdot P(i, j_1) P(j_1, j_2) \cdots P(j_{n-1}, j_n) . $$
Tổng của các thừa số đầu là $\mathbb{P}(A)$, và các thừa số cuối không phụ thuộc vào đường đi. Vậy vế trái là $\mathbb{P}(A) \, P(i, j_1) \cdots P(j_{n-1}, j_n)$. Chia cho $\mathbb{P}(A)$ và dùng @eq:markov-path cho xích bắt đầu tại $i$.
:::

::: solution exr:markov-large-returns
Theo nhận xét sau @def:period, có hữu hạn phần tử $a_1, \dots, a_r$ của $A$ có ước chung lớn nhất bằng 1. Trước hết ta tìm các số nguyên $c_1, \dots, c_r$ với $c_1 a_1 + \dots + c_r a_r = 1$, bằng quy nạp theo $r$. Với $r = 1$, $a_1 = 1$ và $c_1 = 1$. Với $r \ge 2$, cho $g$ là ước chung lớn nhất của $a_1, \dots, a_{r-1}$. Theo quy nạp, $g$ là một tổ hợp nguyên của $a_1, \dots, a_{r-1}$. Mỗi ước chung của $g$ và $a_r$ chia hết mọi số $a_1, \dots, a_r$, nên $\gcd(g, a_r) = 1$, và @thm:bezout cho $x g + y a_r = 1$. Thay tổ hợp của $g$ vào phương trình này.

Bây giờ cho $p$ là tổng các số hạng $c_k a_k$ với $c_k > 0$, và cho $q$ là đối của tổng các số hạng với $c_k < 0$. Khi đó $p - q = 1$, và $p \in A$ vì $A$ đóng với phép cộng. Nếu $q = 0$ thì $p = 1 \in A$, và mọi $n \ge 1$ là một tổng các số một, nên $N = 1$ thỏa mãn. Nếu không thì cũng có $q \in A$. Cho $N = q^2$ và $n \ge N$. Chia: $n = aq + b$ với $0 \le b < q$, nên $a \ge q > b$. Khi đó
$$ n = aq + b(p - q) = (a - b) q + b p , $$
một tổng của $a - b \ge 1$ bản sao của $q$ và $b \ge 0$ bản sao của $p$. Vậy $n \in A$.
:::

::: solution exr:markov-mean-time-eq
Theo công thức đuôi (@prop:tail-formula), $k_i = \sum_{m \ge 1} \mathbb{P}_i(H_A \ge m)$; điều này cũng đúng khi $H_A$ có thể bằng $\infty$, với cả hai vế bằng $\infty$. Với $i \notin A$, $\mathbb{P}_i(H_A \ge 1) = 1$, và lập luận bước đầu cho $\mathbb{P}_i(H_A \ge m + 1) = \sum_j P(i, j) \mathbb{P}_j(H_A \ge m)$. Với $j \in A$ và $m \ge 1$ thừa số cuối bằng 0, nên chỉ các $j \notin A$ được tính. Cộng theo $m \ge 1$:
$$ k_i = 1 + \sum_{m \ge 1} \sum_{j \notin A} P(i, j) \, \mathbb{P}_j(H_A \ge m) = 1 + \sum_{j \notin A} P(i, j) \, k_j . $$
Thứ tự của các tổng có thể đổi vì mọi số hạng đều không âm. Về tính nhỏ nhất, cho $(x_i)$ với giá trị trong $[0, \infty]$ thỏa mãn @eq:markov-time-eq. Cùng phép quy nạp như trong chứng minh phần 1 cho thấy $x_i \ge \sum_{m=1}^{n} \mathbb{P}_i(H_A \ge m)$ với mọi $n$: với $i \notin A$,
$$ x_i = 1 + \sum_{j \notin A} P(i, j) \, x_j \ge 1 + \sum_{j \notin A} P(i, j) \sum_{m=1}^{n} \mathbb{P}_j(H_A \ge m) = \sum_{m=1}^{n+1} \mathbb{P}_i(H_A \ge m) . $$
Cho $n \to \infty$.
:::

::: solution exr:markov-central-binomial
Từ $\binom{2n}{n} = \binom{2n-2}{n-1} \frac{(2n)(2n-1)}{n^2}$ ta được $a_n = a_{n-1} \frac{2n - 1}{2n}$, và $a_1 = \frac12$. Vậy $a_n = \prod_{k=1}^{n} \frac{2k - 1}{2k}$. Với cận trên, $(2k - 1)^2 \le (2k - 1)(2k + 1)$ cho $\left(\frac{2k - 1}{2k}\right)^2 \le \frac{2k - 1}{2k + 1}$, và tích của các phân số này theo $k = 1, \dots, n$ rút gọn liên tiếp thành $\frac{1}{2n + 1}$. Với cận dưới, $(2k - 1)^2 \ge (2k - 2) \cdot 2k$ cho $\left(\frac{2k - 1}{2k}\right)^2 \ge \frac{k - 1}{k}$ với $k \ge 2$, và
$$ a_n^2 = \frac14 \prod_{k=2}^{n} \left(\frac{2k - 1}{2k}\right)^2 \ge \frac14 \prod_{k=2}^{n} \frac{k - 1}{k} = \frac{1}{4n} . $$
:::

::: solution exr:markov-geometric-tail
Với mỗi $i$ chọn $m_i$ với $P^{m_i}(i, k) > 0$. Cho $m$ là số $m_i$ lớn nhất, ít nhất bằng 1, và cho $\varepsilon$ là số $P^{m_i}(i, k)$ nhỏ nhất. Khi đó $\mathbb{P}_i(H_k \le m) \ge \mathbb{P}_i(X_{m_i} = k) \ge \varepsilon$ với mọi $i$. Bây giờ quy nạp theo $t$. Biến cố $\{H_k > tm\}$ là hợp rời của các biến cố $A_l = \{H_k > tm, X_{tm} = l\}$, và mỗi $A_l$ chỉ phụ thuộc vào $X_0, \dots, X_{tm}$. Biết $A_l$, xích bắt đầu lại tại $l$ theo @prop:markov-restart, và nó tránh $k$ thêm $m$ bước với xác suất không quá $1 - \varepsilon$. Vậy
$$ \mathbb{P}_i(H_k > (t + 1) m) \le \sum_l \mathbb{P}_i(A_l) (1 - \varepsilon) = \mathbb{P}_i(H_k > tm) (1 - \varepsilon) . $$
Theo công thức đuôi, $\mathbb{E}_i[H_k] = \sum_{s \ge 0} \mathbb{P}_i(H_k > s)$. Gom các $s$ thành các khối $m$ số: khối $tm \le s < (t + 1) m$ đóng góp không quá $m (1 - \varepsilon)^t$, và chuỗi hình học (@prop:ser-geometric) cho cận $\frac{m}{\varepsilon}$. Cuối cùng, theo phân tích bước đầu, $\mathbb{E}_k[T_k] = 1 + \sum_j P(k, j) \mathbb{E}_j[H_k] \le 1 + \frac{m}{\varepsilon}$.
:::

::: solution exr:markov-tv-formula
Cho $B$ là một biến cố. Các điểm của $B$ nằm ngoài $B^*$ có $\mu(i) - \nu(i) \le 0$, và các điểm của $B^*$ nằm ngoài $B$ có $\mu(i) - \nu(i) > 0$. Vậy
$$ \mu(B) - \nu(B) \le \sum_{i \in B \cap B^*} (\mu(i) - \nu(i)) \le \sum_{i \in B^*} (\mu(i) - \nu(i)) = \mu(B^*) - \nu(B^*) . $$
Cùng lập luận với vai trò của $\mu$ và $\nu$ đổi chỗ cho $\nu(B) - \mu(B) \le \nu(C) - \mu(C)$ với phần bù $C$ của $B^*$. Cả hai phân phối có tổng khối lượng 1, nên $\nu(C) - \mu(C) = \mu(B^*) - \nu(B^*)$. Điều này chứng minh đẳng thức thứ nhất, và biến cố $B^*$ đạt giá trị lớn nhất. Với đẳng thức thứ hai, $\sum_i |\mu(i) - \nu(i)|$ là tổng theo $B^*$ của $\mu(i) - \nu(i)$ cộng với tổng theo $C$ của $\nu(i) - \mu(i)$, và hai tổng này bằng nhau.
:::

::: solution exr:markov-lean
Tập `rowStochastic ℝ n` là một vị nhóm con, nên nó đóng với phép nhân và phép lũy thừa. Các bổ đề tổng quát `mul_mem` và `pow_mem` cho vị nhóm con làm việc này:

```lean
open Matrix

example {n : Type*} [Fintype n] [DecidableEq n] (P Q : Matrix n n ℝ)
    (hP : P ∈ rowStochastic ℝ n) (hQ : Q ∈ rowStochastic ℝ n) :
    P * Q ∈ rowStochastic ℝ n :=
  mul_mem hP hQ

example {n : Type*} [Fintype n] [DecidableEq n] (P : Matrix n n ℝ)
    (hP : P ∈ rowStochastic ℝ n) (k : ℕ) :
    P ^ k ∈ rowStochastic ℝ n :=
  pow_mem hP k
```

Ví dụ thứ hai nói rằng $P^k$ là một ma trận chuyển, như đã chứng minh sau @eq:markov-n-step. Mathlib chứng minh nó bằng quy nạp theo $k$: $P^0$ là ma trận đơn vị, ma trận này ngẫu nhiên theo hàng, và $P^{k+1} = P^k P$ là tích của hai ma trận ngẫu nhiên theo hàng, đó là ví dụ thứ nhất. Chứng minh của ví dụ thứ nhất là phép tính $\sum_j \sum_l P(i, l) Q(l, j) = \sum_l P(i, l) = 1$ sau @eq:markov-n-step.
:::

::: solution exr:markov-pagerank-compute
Phép kiểm thử `TestPageRankDamping` của gói Go cho các kết quả sau.

| $d$ | số bước | PageRank của các trang 0 đến 5 |
| --- | --- | ------ |
| $0.5$ | 25 | $0.2389, 0.1532, 0.2502, 0.1220, 0.1138, 0.1220$ |
| $0.85$ | 52 | $0.3347, 0.1747, 0.3381, 0.0526, 0.0473, 0.0526$ |
| $0.99$ | 73 | $0.3949, 0.1978, 0.3951, 0.0042, 0.0038, 0.0042$ |

Các trang 3, 4 và 5 không nhận liên kết nào từ các trang 0, 1 và 2. Người lướt web chỉ đến được chúng bằng một bước nhảy, và sau đó cô ấy sớm đi theo các liên kết quay về 0 và 2. Khi $d$ tăng, các bước nhảy hiếm hơn, và phần của các trang này giảm từ $0.358$ xuống $0.012$. Số bước tăng theo $d$, nhưng chậm hơn so với cận $d^n$ của @exr:markov-pagerank-rate gợi ý: với web này, trị riêng lớn thứ hai của $G$ có môđun khoảng $0.71 d$.
:::

::: solution exr:markov-return-compute
Với các hạt giống của phép kiểm thử `TestReturnFraction`, các tỉ lệ là $0.9919$, $0.7351$ và $0.3388$ với $d = 1, 2, 3$. Các hạt giống khác cho các giá trị khác, sai lệch khoảng $0.01$. Với $d = 3$ tỉ lệ gần $0.3405$: một bước ngẫu nhiên trong không gian có quay lại thường quay lại sớm, và khả năng quay lại lần đầu sau $10^4$ bước là nhỏ. Với $d = 2$ nó thấp hơn 1 nhiều, vì khả năng chưa quay lại tại thời điểm $n$ chỉ giảm như $\frac{\pi}{\ln n}$. Với $d = 1$, một bước ngẫu nhiên $2m$ bước không quay lại với xác suất $a_m$ (xem @exr:markov-biased-walk về phương pháp). Với $m = 5000$, $a_{5000} \approx \frac{1}{\sqrt{5000 \pi}} \approx 0.0080$, và mô phỏng cho $1 - 0.9919 = 0.0081$.
:::

::: solution exr:markov-excursions
Quy nạp theo $r$. Với $r = 1$ khẳng định là $\mathbb{P}_k(\tau_1 = l_1) = \mathbb{P}_k(T_k = l_1)$, đó là định nghĩa. Cho $m = l_1 + \dots + l_r$, và cho $A$ là biến cố $\{L_1 = l_1, \dots, L_r = l_r\}$. Nó chỉ phụ thuộc vào $X_0, \dots, X_m$, và $A \subset \{X_m = k\}$. Nếu $\mathbb{P}_k(A) > 0$ thì theo @prop:markov-restart xích sau thời điểm $m$ là xích bắt đầu tại $k$, nên $\mathbb{P}_k(L_{r+1} = l \mid A) = \mathbb{P}_k(T_k = l)$. Nhân với $\mathbb{P}_k(A)$ và dùng giả thiết quy nạp. Nếu $\mathbb{P}_k(A) = 0$ thì cả hai vế của khẳng định với $r + 1$ bằng 0.
:::

::: solution exr:markov-coupling-glue
1. $Z_0 = Y_0$, vì $T = 0$ nghĩa là $X_0 = Y_0$, nên $Z_0 \sim \nu$. Cố định một lịch sử $h$ của cặp cho đến thời điểm $n$. Nó quyết định liệu $T \le n$ hay không. Nếu $T \le n$ thì $Z_n = X_n$ và $Z_{n+1} = X_{n+1}$, có phân phối $P(X_n, \cdot)$ khi biết $h$. Nếu $T > n$ thì $Z_n = Y_n$, và $Z_{n+1} = Y_{n+1}$: nếu $T = n + 1$ thì dù sao cũng có $X_{n+1} = Y_{n+1}$. Biết $h$, $Y_{n+1}$ có phân phối $P(Y_n, \cdot)$. Vậy trong cả hai trường hợp $\mathbb{P}(Z_{n+1} = z \mid h) = P(Z_n, z)$. Cộng theo các lịch sử $h$ cho $Z$ đường đi $z_0, \dots, z_n$: $\mathbb{P}(Z_0 = z_0, \dots, Z_{n+1} = z_{n+1}) = \mathbb{P}(Z_0 = z_0, \dots, Z_n = z_n) P(z_n, z_{n+1})$. Theo quy nạp đây là @eq:markov-path, và $Z$ là một xích từ $\nu$ theo @prop:markov-path.
2. $(X_n, Z_n)$ là một ghép cặp của $\mu P^n$ và $\nu P^n$, và $X_n \ne Z_n$ chỉ khi $n < T$. Theo @lem:coupling-inequality, $d_{TV}(\mu P^n, \nu P^n) \le \mathbb{P}(T > n)$.
:::

::: solution exr:markov-pagerank-rate
1. $\mu U(j) = \sum_i \mu(i) \frac1m = \frac1m$ với mọi phân phối $\mu$. Vậy $\mu U = \nu U$, và $\mu G - \nu G = (1 - d)(\mu U - \nu U) + d (\mu - \nu) Q = d (\mu - \nu) Q$. Các hàng của $G$ ứng với các trang không có liên kết là đều, và chúng khớp với dạng này với một hàng đều của $Q$.
2. $\sum_j \left|\sum_i (\mu(i) - \nu(i)) Q(i, j)\right| \le \sum_j \sum_i |\mu(i) - \nu(i)| Q(i, j) = \sum_i |\mu(i) - \nu(i)|$, theo bất đẳng thức tam giác và tổng các hàng của $Q$.
3. Theo phần 1 và 2, $\sum_j |\mu G(j) - \nu G(j)| \le d \sum_i |\mu(i) - \nu(i)|$. Áp dụng điều này $n$ lần với $\nu = \pi$, $\pi G = \pi$: $d_{TV}(\mu G^n, \pi) \le d^n \, d_{TV}(\mu, \pi) \le d^n$.
:::

::: solution exr:markov-tree-reversible
Cố định một gốc $r$ và đặt $\pi(r) = 1$. Với một đỉnh $v \ne r$, cho $u$ là đỉnh đứng trước $v$ trên đường đi duy nhất từ $r$ đến $v$, và đặt $\pi(v) = \pi(u) \frac{P(u, v)}{P(v, u)}$, một số dương. Khi đó @eq:markov-detailed-balance đúng với mọi cạnh của cây, theo cách xây dựng. Với một cặp $i \ne j$ không phải là cạnh, $P(i, j) = P(j, i) = 0$, và cả hai vế bằng 0. Với $i = j$ hai vế bằng nhau. Chia cho $\sum_v \pi(v)$ để được một phân phối. Nó thỏa mãn cân bằng chi tiết, nên xích là khả nghịch. Bài toán phá sản của con bạc và xích Ehrenfest là các ví dụ: đồ thị của chúng là một đường đi, mà đường đi là một cây.
:::

::: solution exr:markov-polya-three
1. Số hạng ứng với $(i - 1, j + 1, k)$ chia cho số hạng ứng với $(i, j, k)$ là $\frac{i}{j + 1}$, lớn hơn 1 nếu $i \ge j + 2$. Vậy một số hạng lớn nhất có ba số sai khác nhau không quá 1.
2. Trước hết lấy $n = 3m$. Theo công thức Stirling, $\frac{(3m)!}{(m!)^3} 3^{-3m} \sim \frac{\sqrt{2\pi \cdot 3m}}{(2\pi m)^{3/2}} = \frac{\sqrt3}{2\pi m}$, nên $n Q_n \to \frac{3\sqrt3}{2\pi}$ dọc theo $n = 3m$. Với $n = 3m + 1$ số hạng lớn nhất ở tại $(m + 1, m, m)$, và nó bằng số hạng ứng với $3m$ nhân với $\frac{3m + 1}{3(m + 1)}$. Với $n = 3m + 2$ nó ở tại $(m + 1, m + 1, m)$, và nó bằng số hạng ứng với $3m$ nhân với $\frac{(3m + 1)(3m + 2)}{9 (m + 1)^2}$. Cả hai thừa số đều tiến đến 1. Vậy $n Q_n$ hội tụ dọc theo mỗi lớp của $n$ theo môđulô 3, và nó bị chặn: $Q_n \le \frac{c}{n}$.
3. $P^{2n}(0, 0) \le a_n Q_n \le \frac{1}{\sqrt{2n + 1}} \cdot \frac{c}{n} \le \frac{c}{n^{3/2}}$, và $\sum n^{-3/2}$ hội tụ (@prop:p-series).
4. Trên $\mathbb{Z}^4$, $P^{2n}(0, 0) = \sum_{i+j+k+l=n} \frac{(2n)!}{(i! j! k! l!)^2} 8^{-2n} = a_n \sum \left(\frac{n!}{i! j! k! l!} 4^{-n}\right)^2$. Số hạng lớn nhất của phân phối bốn hộp có cấp $n^{-3/2}$ theo cùng lập luận, nên $P^{2n}(0, 0) \le c \, n^{-2}$, và chuỗi hội tụ.
:::
