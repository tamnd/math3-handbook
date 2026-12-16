---
title: Lời giải
source: content/P2-statistics/08-rank-permutation-tests/solutions.md
source_hash: "2500fbcf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:perm-symmetry
1. Theo thứ tự, các giá trị là 0.3, 2.5, 4.0, 7.1, 7.1, và hai giá trị 7.1 chia nhau các hạng 4 và 5. Các hạng là $2, 4.5, 1, 4.5, 3$.
2. Ba hạng còn lại có thể theo bất kỳ thứ tự nào trong $3! = 6$ thứ tự, nên xác suất là $\frac{6}{120} = \frac{1}{20}$.
3. Không. Các biến hoán đổi được có cùng phân phối, và $X$ với $2X$ có cùng phân phối chỉ khi $P(|X| > t) = P(|X| > 2^k t)$ với mọi $k$, điều này buộc $X = 0$.
:::

::: answer chk:perm-sign
1. $P(S \ge 10) = \frac{66 + 12 + 1}{4096} = \frac{79}{4096} = 0.019$, nên giá trị p hai phía là $0.039$.
2. $1 - 2 \cdot \frac{1}{32} = 0.9375$.
3. Một trong mười hiệu số bằng 0. Nó không mang dấu, nên kiểm định loại bỏ nó.
:::

::: answer chk:perm-signed-rank
1. Dấu của các hạng 1 và 2 cho $W^+ = 0, 1, 2, 3$, mỗi giá trị với xác suất $\frac14$.
2. Các giá trị tuyệt đối 0.4, 1.5, 2.2, 3.1 có các hạng từ 1 đến 4, nên $W^+ = 1 + 3 + 4 = 8$. Các trung bình Walsh có chứa $-1.5$ là $-1.5$, $-0.55$, $0.35$ và $0.8$.
3. Phân phối dưới giả thuyết không của $W^+$ cần các dấu là những đồng xu cân đối độc lập với các độ lớn $|D_i|$, điều này đúng khi phân phối của $D$ đối xứng quanh $m_0$. Kiểm định dấu chỉ dùng các dấu, và $P(D > m_0) = \frac12$ đúng với mọi phân phối có trung vị $m_0$.
:::

::: answer chk:perm-rank-sum
1. Theo thứ tự: 2.0 ($y$), 3.1 ($x$), 4.2 ($y$), 5.4 ($x$), 6.6 ($y$). Vậy $W = 1 + 3 + 5 = 9$ và $U = 2 + 1 = 3$, và $W = U + \frac{3 \cdot 4}{2} = 9$.
2. $E W = \frac{10 \cdot 21}{2} = 105$ và $\operatorname{Var} W = \frac{100 \cdot 21}{12} = 175$, nên độ lệch chuẩn là $13.2$.
3. Hai: $xyyx$ và $yxxy$.
:::

::: answer chk:perm-permutation
1. Các nhóm $x$ là $\{5, 7\}, \{5, 1\}, \{5, 2\}, \{7, 1\}, \{7, 2\}, \{1, 2\}$ cho các hiệu $4.5, -1.5, -0.5, 0.5, 1.5, -4.5$. Chỉ cách chia quan sát được đạt 4.5, nên giá trị p là $\frac16$.
2. $\frac{1}{20} = 0.05$.
3. Khoảng $\sqrt{0.04 \cdot 0.96 / 999} = 0.0062$.
:::

::: answer chk:perm-kruskal
1. $H = \frac{12}{42} \cdot \frac{9 + 49 + 121}{2} - 21 = 25.571 - 21 = 4.571$.
2. Các hiệu là $-1, 1, 0, -1, 1$, nên $\sum d_i^2 = 4$ và $\rho_s = 1 - \frac{24}{120} = 0.8$.
3. Cặp điểm 1 và 2, và cặp điểm 4 và 5, là ngược chiều. Vậy $D = 2$, $C = 8$ và $\tau = \frac{6}{10} = 0.6$.
:::

::: answer chk:perm-ks
1. $F_1$ bằng 0 ở dưới $u$ và bằng 1 từ $u$ trở đi. Khoảng cách lớn nhất tới $F_0(x) = x$ là $u$, khi $x$ tăng đến $u$, hoặc $1 - u$, tại $x = u$. Vậy $P(D_1 \le 0.9) = P(0.1 \le U \le 0.9) = 0.8$.
2. $\sqrt{400} \, D_n > 1.36$, tức là $D_n > 0.068$.
3. $F_m(t)$ và $G_n(t)$ đếm các giá trị của mỗi mẫu tại hoặc dưới $t$. Tại các điểm dữ liệu gộp, các số đếm này chỉ phụ thuộc vào thứ tự của mẫu gộp, và cận trên đúng đạt được tại một điểm dữ liệu.
:::

::: answer chk:perm-efficiency
1. Khoảng $\frac{100}{0.637} = 157$.
2. $f(0) = \frac14$, nên $4 \sigma^2 f(0)^2 = 4 \cdot \frac{\pi^2}{3} \cdot \frac{1}{16} = \frac{\pi^2}{12} = 0.822$.
3. Bất đẳng thức $fh \ge fg$ phải đúng ở mọi nơi $f > 0$. Mật độ $f$ có thể đặt khối lượng xác suất bên ngoài $[-\sqrt5, \sqrt5]$, nơi $g < 0 = h$.
:::

## Bài tập

::: solution exr:perm-sign-small
1. $P(S \ge 9) = \frac{220 + 66 + 12 + 1}{4096} = \frac{299}{4096} = 0.073$, nên giá trị p hai phía là $0.146$.
2. $P(S \ge 10) = \frac{79}{4096}$ cho giá trị hai phía $0.039$, trong khi $S = 9$ cho $0.146$. Kiểm định bác bỏ khi có từ 10 ngày trở lên nghiêng về một tuyến, với mức chính xác $0.039$.
:::

::: solution exr:perm-rank-sum-small
1. Theo thứ tự: 1.8, 2.4 ($x$), 2.9 ($y$), 3.1 ($x$), 3.6, 4.0, 5.2 ($y$). Vậy $W = 3 + 5 + 6 + 7 = 21$, và $U = 4 + 4 + 3 = 11$. Quả thật $W = 11 + \frac{4 \cdot 5}{2}$.
2. $W_x = 1 + 2 + 4 = 7$. Các tập con có tổng không vượt quá 7 là $\{1, 2, 3\}$ và $\{1, 2, 4\}$, nên giá trị p là $\frac{2}{35} = 0.057$.
:::

::: solution exr:perm-spearman-five
1. Các hạng của $y$ là $2, 1, 4, 3, 5$. Các hiệu là $-1, 1, -1, 1, 0$, nên $\rho_s = 1 - \frac{6 \cdot 4}{120} = 0.8$. Cặp 1 và 2, và cặp 3 và 4, là ngược chiều, nên $\tau = \frac{8 - 2}{10} = 0.6$.
2. Các hạng không thay đổi, nên $\rho_s$ và $\tau$ giữ nguyên. Hệ số tương quan Pearson giảm xuống $0.756$.
:::

::: solution exr:perm-signed-rank-four
1. $W^+$ là tổng của một tập con của $\{1, 2, 3, 4\}$. Các tổng từ 3 đến 7 mỗi tổng có hai tập con, chẳng hạn $3 = 3 = 1 + 2$; các tổng khác có một.
2. $E W^+ = \frac{80}{16} = 5 = \frac{4 \cdot 5}{4}$ và $E (W^+)^2 = \frac{520}{16} = 32.5$, nên phương sai là $7.5 = \frac{4 \cdot 5 \cdot 9}{24}$.
3. Giá trị p hai phía nhỏ nhất là $\frac{2}{16} = 0.125$. Tổng quát nó bằng $\frac{2}{2^n}$, không vượt quá 0.05 từ $n = 6$ trở đi.
:::

::: solution exr:perm-rank-moments
1. $R_i$ có phân phối đều trên $1, \dots, N$, nên $E R_i = \frac{N+1}{2}$ và $E R_i^2 = \frac{(N+1)(2N+1)}{6}$, điều này cho $\frac{N^2 - 1}{12}$.
2. Tổng là hằng số, nên $0 = \operatorname{Var} \sum_i R_i = N \operatorname{Var} R_1 + N(N-1) \operatorname{Cov}(R_1, R_2)$, và $\operatorname{Cov}(R_1, R_2) = -\frac{N+1}{12}$.
3. $W$ là tổng của $n$ hạng, nên $E W = \frac{n(N+1)}{2}$ và $\operatorname{Var} W = n \frac{N^2 - 1}{12} - n(n-1) \frac{N+1}{12} = \frac{mn(N+1)}{12}$.
:::

::: solution exr:perm-hodges-lehmann
1. Theo thứ tự, các trung bình Walsh là $-0.4$, 0.15, 0.35, 0.55, 0.7, 0.9, 0.95, 1.1, 1.1, 1.3, 1.5, 1.5, 1.7, 1.9, 2.3. Giá trị thứ 8 là giá trị ước lượng, 1.1. Trung bình là 1.04 và trung vị là 1.1.
2. Chỉ giá trị có độ lớn nhỏ nhất là âm, nên $W^+ = 15 - 1 = 14$. Chỉ $W^+ = 14$ và $15$ là lớn như vậy, nên giá trị p là $\frac{2}{32} = 0.0625$.
:::

::: solution exr:perm-median-interval
1. Theo @prop:perm-sign-interval, độ tin cậy là $1 - 2 P(S \le 3)$ với $S \sim \operatorname{Bin}(15, \frac12)$, và $P(S \le 3) = \frac{576}{32768}$. Điều này cho $0.965$. Với $P(S \le 4) = \frac{1941}{32768}$, khoảng thứ hai có độ tin cậy $0.882$.
2. Các hiệu số đã sắp xếp cho $[x_{(4)}, x_{(12)}] = [8, 49]$. Khoảng hạng có dấu $[4.0, 41.5]$ có độ tin cậy xấp xỉ như vậy và ngắn hơn, vì nó còn dùng cả các độ lớn.
:::

::: solution exr:perm-two-sample-three
1. Mọi giá trị $x$ đều lớn hơn mọi giá trị $y$, nên không cách chia nào khác của 6 giá trị cho $\bar x - \bar y$ lớn hơn. Giá trị p một phía là $\frac{1}{20}$, và giá trị p hai phía là $\frac{2}{20} = 0.1$, từ cách chia quan sát được và cách chia đối xứng của nó.
2. Các hạng của $x$ là 4, 5, 6, tổng hạng lớn nhất, nên các giá trị p là như nhau. Mỗi cách chia và cách chia đối xứng của nó cho cùng $|\bar x - \bar y|$, nên luôn có ít nhất 2 trong 20 cách chia đạt hoặc vượt giá trị quan sát được.
:::

::: solution exr:perm-kw-two-groups
1. Vế trái là $\sum_i R_i - N \frac{N+1}{2} = 0$.
2. Với $W = n_2 \bar R_2$, phần 1 cho $n_2 (\bar R_2 - \frac{N+1}{2}) = W - E W = -n_1 (\bar R_1 - \frac{N+1}{2})$. Vậy $\sum_i n_i (\bar R_i - \frac{N+1}{2})^2 = (W - E W)^2 (\frac{1}{n_1} + \frac{1}{n_2}) = \frac{N (W - EW)^2}{mn}$, và $H = \frac{12 (W - EW)^2}{mn(N+1)}$.
:::

::: solution exr:perm-ks-small
1. Các thứ tự $xxyy$ và $yyxx$ cho $D = 1$; 4 thứ tự còn lại cho $D = \frac12$. Vậy $P(D_{2,2} = 1) = \frac13$ và $P(D_{2,2} = \frac12) = \frac23$.
2. $D_{3,3} = 1$ chỉ với $xxxyyy$ và $yyyxxx$. $D_{3,3} = \frac13$ khi hai số đếm không bao giờ chênh nhau quá 1 dọc theo thứ tự; có 8 thứ tự như vậy. 10 thứ tự còn lại cho $\frac23$.
:::

::: solution exr:perm-compute
1. Các giá trị của $c$ là 3, 8, 25 và 52, với $P(W^+ \le c) = 0.020, 0.024, 0.024, 0.024$. Các giá trị chuẩn là 4.0, 8.3, 25.5 và 52.5, nên xấp xỉ chuẩn gần với giá trị chính xác từ $n = 10$ trở đi.
2. Với $U$, các giá trị là 2, 13 và 23, với các xác suất $0.016, 0.025, 0.022$. Các giá trị chuẩn là 3.1, 13.3 và 24.1.
3. Một lần chạy cho $0.0515$, nằm trong sai số Monte Carlo $\sqrt{0.05 \cdot 0.95 / 2000} = 0.005$ quanh 0.05, như @prop:perm-monte-carlo-valid dự đoán.
:::

::: hint exr:perm-spearman-null
Các hạng có trung bình $\frac{n+1}{2}$ và phương sai $\frac{n^2 - 1}{12}$, điều này cho công thức của phần 1. Khi biết $R$, vectơ $S$ vẫn có phân phối đều. Trong phần 2, khai triển phương sai thành một tổng kép và dùng hiệp phương sai $-\frac{n+1}{12}$ với $j \ne i$. Trong phần 3, $0.809 \cdot 3 = 2.43$ cho giá trị chuẩn hai phía $0.015$.
:::

::: hint exr:perm-randomized-level
$\gamma = \frac{0.05 \cdot 512 - 20}{72} = \frac{7}{90} = 0.078$. Tổng quát, chọn ngưỡng cắt với $P(\text{vượt ngưỡng}) \le \alpha < P(\text{tại hoặc vượt ngưỡng})$ và đặt $\gamma = \frac{\alpha - P(\text{vượt ngưỡng})}{P(\text{tại ngưỡng})}$.
:::

::: hint exr:perm-are-laplace
Laplace: $\sigma^2 = 2$, $f(0) = \frac12$, $\int f^2 = \frac14$. Đều: $\sigma^2 = \frac1{12}$, $f(0) = 1$, $\int f^2 = 1$. Logistic: $12 \cdot \frac{\pi^2}{3} \cdot \frac{1}{36} = \frac{\pi^2}{9} = 1.097$.
:::

::: hint exr:perm-wilcoxon1945
Ánh xạ mỗi hạng $r$ thành $2n + 1 - r$. Có 4 tập con có tổng không vượt quá 17 và 12 tập con có tổng không vượt quá 19, trong 252 tập con, nên các giá trị p là $0.016$ và $0.048$. Với phần 3, lấy trung bình các hạng của một nhóm giá trị bằng nhau giữ nguyên tổng của chúng và làm giảm tổng bình phương các độ lệch.
:::

::: hint exr:perm-mann-whitney
Nếu giá trị lớn nhất là một $Y$, nó lớn hơn cả $m$ giá trị $X_i$ và thêm $m$ vào $U$. Với phần 2, dùng $E U = \frac mN E U_{m-1,n} + \frac nN (m + E U_{m,n-1})$ và tương tự cho $E U^2$.
:::

::: hint exr:perm-hodges-lehmann-source
Mọi số hạng của $f_c^2$ đều không âm, và $\int \varphi^2 = \frac{1}{2\sqrt\pi}$. Phương sai là $1 - \varepsilon + \varepsilon c^2$. Trong phần 3, chia @eq:perm-are-wilcoxon cho @prop:perm-are-sign: tỉ số bằng $\frac32$ với phân phối chuẩn và bằng 3 với phân phối đều.
:::
