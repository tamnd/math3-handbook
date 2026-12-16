---
title: Bài tập
source: content/P2-statistics/08-rank-permutation-tests/exercises.md
source_hash: "4a6e40eb"
translator: agent
reviewed_by: ""
---

::: exercise exr:perm-sign-small {level=1}
Kenji so sánh hai tuyến đường đến trường trong 12 ngày, mỗi ngày đo thời gian của cả hai tuyến. Tuyến mới nhanh hơn trong 9 ngày và chậm hơn trong 3 ngày.

1. Tìm giá trị p hai phía của kiểm định dấu cho giả thuyết “trung vị không khác nhau”.
2. Phải có bao nhiêu ngày trong 12 ngày nghiêng về một tuyến thì kiểm định dấu hai phía mới bác bỏ ở mức 0.05? Tìm mức chính xác của kiểm định này.
:::

::: exercise exr:perm-rank-sum-small {level=1}
Hai mẫu là $x = (1.8, 3.1, 2.4)$ và $y = (2.9, 4.0, 3.6, 5.2)$.

1. Xếp hạng 7 giá trị cùng nhau. Tìm tổng hạng $W$ của mẫu $y$ và số đếm $U$ các cặp có $x_i < y_j$, và kiểm tra @prop:perm-u-pairs.
2. Tìm tổng hạng $W_x$ của mẫu $x$. Liệt kê các tập con gồm 3 hạng trong 7 hạng có tổng không vượt quá $W_x$, và tìm giá trị p một phía chính xác cho giả thuyết “$y$ có xu hướng lớn hơn”.
:::

::: exercise exr:perm-spearman-five {level=1}
Năm học sinh cho biết số giờ học của mình, $x = (2, 3, 5, 6, 8)$, và điểm số của mình, $y = (61, 58, 70, 66, 79)$.

1. Tìm $\rho_s$ và hệ số $\tau$ của Kendall.
2. Hệ số tương quan Pearson của dữ liệu là $r = 0.901$. Một lỗi đánh máy biến điểm 79 thành 790. Đại lượng nào trong $r$, $\rho_s$ và $\tau$ thay đổi?
:::

::: exercise exr:perm-signed-rank-four {level=2}
1. Liệt kê 16 mẫu dấu với $n = 4$ và chứng tỏ rằng phân phối dưới giả thuyết không của $W^+$ trên $0, 1, \dots, 10$ là $\frac{1}{16}(1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1)$.
2. Kiểm tra trung bình và phương sai của @prop:perm-signed-rank-moments trên phân phối này.
3. Chứng tỏ rằng với $n = 4$, không kiểm định hạng có dấu hai phía nào ở mức 0.05 bác bỏ được. Giá trị $n$ nhỏ nhất để có thể bác bỏ là bao nhiêu?
:::

::: exercise exr:perm-rank-moments {level=2}
Cho $(R_1, \dots, R_N)$ có phân phối đều trên các hoán vị của $1, \dots, N$, như trong @thm:perm-ranks-uniform.

1. Chứng tỏ rằng $E R_i = \frac{N+1}{2}$ và $\operatorname{Var} R_i = \frac{N^2 - 1}{12}$.
2. Dùng $\sum_i R_i = \frac{N(N+1)}{2}$ để chứng tỏ rằng $\operatorname{Cov}(R_i, R_j) = -\frac{N+1}{12}$ với $i \ne j$.
3. Suy ra trung bình và phương sai của tổng hạng $W$ trong @prop:perm-rank-sum-moments.
:::

::: exercise exr:perm-hodges-lehmann {level=2}
Năm hiệu số ghép cặp là $1.1, -0.4, 2.3, 0.7, 1.5$.

1. Liệt kê 15 trung bình Walsh và tìm giá trị ước lượng Hodges-Lehmann. So sánh nó với trung bình và trung vị.
2. Tìm $W^+$ và giá trị p một phía chính xác của kiểm định hạng có dấu cho $\theta = 0$ với $\theta > 0$.
:::

::: exercise exr:perm-median-interval {level=2}
1. Với $n = 15$, chứng tỏ rằng $[X_{(4)}, X_{(12)}]$ là một khoảng tin cậy cho trung vị với độ tin cậy $0.965$, và $[X_{(5)}, X_{(11)}]$ có độ tin cậy $0.882$.
2. Tìm khoảng thứ nhất cho các hiệu số của Darwin trong @ex:perm-darwin, và so sánh nó với khoảng của kiểm định hạng có dấu.
:::

::: exercise exr:perm-two-sample-three {level=2}
Hai mẫu cỡ 3 là $x = (12, 15, 19)$ và $y = (8, 10, 11)$.

1. Tìm các giá trị p hoán vị một phía và hai phía của $\bar x - \bar y$.
2. Chứng tỏ rằng kiểm định tổng hạng cho cùng các giá trị p ở đây. Giải thích vì sao không kiểm định hai phía nào dựa trên 20 cách chia có thể đạt giá trị p dưới 0.1.
:::

::: exercise exr:perm-kw-two-groups {level=2}
Lấy $k = 2$ nhóm trong @def:perm-kruskal-wallis, với các cỡ $m$ và $n$ và $N = m + n$. Cho $W$ là tổng hạng của nhóm thứ hai.

1. Chứng tỏ rằng $n_1 (\bar R_1 - \frac{N+1}{2}) + n_2 (\bar R_2 - \frac{N+1}{2}) = 0$.
2. Suy ra $H = \frac{(W - E W)^2}{\operatorname{Var} W}$, với các mômen của @prop:perm-rank-sum-moments. Vậy với hai nhóm, kiểm định Kruskal-Wallis là kiểm định tổng hạng hai phía với xấp xỉ chuẩn.
:::

::: exercise exr:perm-ks-small {level=2}
1. Với $m = n = 2$, liệt kê 6 thứ tự của mẫu gộp và tìm phân phối dưới giả thuyết không của $D_{2,2}$.
2. Với $m = n = 3$, chứng tỏ rằng $P(D_{3,3} = 1) = \frac{2}{20}$, $P(D_{3,3} = \frac23) = \frac{10}{20}$ và $P(D_{3,3} = \frac13) = \frac{8}{20}$.
:::

::: exercise exr:perm-compute {level=2 compute=true}
Dùng gói `examples/P2/rank`.

1. Với $n = 8, 10, 15, 20$, dùng `SignedRankNull` để tìm $c$ lớn nhất với $P(W^+ \le c) \le 0.025$. So sánh $c$ với giá trị chuẩn $\frac{n(n+1)}{4} - 1.96 \sqrt{\frac{n(n+1)(2n+1)}{24}}$.
2. Làm tương tự cho $U$ với `RankSumNull(m, m)` với $m = 5, 8, 10$.
3. Rút 2000 cặp mẫu chuẩn cỡ 5 có cùng phân phối, và chạy `PermutationTest` với `AbsDiffMeans` và $B = 99$ trên mỗi cặp. Ước lượng xác suất để $\hat p \le 0.05$.
:::

::: exercise exr:perm-spearman-null {level=3}
Cho $X$ và $Y$ độc lập, có các phân phối liên tục, và cho $(X_i, Y_i)$ là các bản sao i.i.d.

1. Chứng tỏ rằng $\rho_s = \frac{12}{n(n^2 - 1)} \sum_i \bigl(R_i - \frac{n+1}{2}\bigr)\bigl(S_i - \frac{n+1}{2}\bigr)$, và rằng khi độc lập, các hạng $S$ có phân phối đều và độc lập với các hạng $R$.
2. Dùng @exr:perm-rank-moments để chứng tỏ rằng $E \rho_s = 0$ và $\operatorname{Var} \rho_s = \frac{1}{n - 1}$.
3. Với dữ liệu của @ex:perm-curved, với $n = 10$, so sánh $\rho_s \sqrt{n - 1}$ với phân vị chuẩn và với giá trị p hoán vị $0.0068$.
:::

::: exercise exr:perm-randomized-level {level=3}
Kiểm định dấu hai phía với $n = 9$ có các mức $0.039$ và $0.180$ (@pit:perm-discrete-level).

1. Tìm $\gamma$ sao cho kiểm định bác bỏ khi $S \in \{0, 1, 8, 9\}$, và bác bỏ với xác suất $\gamma$ khi $S \in \{2, 7\}$, có mức đúng bằng $0.05$.
2. Chứng tỏ rằng một [[randomized-test|kiểm định ngẫu nhiên hóa]] (@def:hyt-randomized) loại này tồn tại với mọi $\alpha$ và mọi $n$.
3. Hai nhà phân tích có cùng dữ liệu có thể đi đến các quyết định khác nhau với kiểm định này. Hãy bàn xem mức chính xác có đáng với cái giá này không.
:::

::: exercise exr:perm-are-laplace {level=3}
Dùng @prop:perm-are-sign và @eq:perm-are-wilcoxon.

1. Với mật độ Laplace $f(x) = \frac12 e^{-|x|}$, chứng tỏ rằng hiệu quả của kiểm định dấu so với kiểm định $t$ bằng 2, và hiệu quả của kiểm định Wilcoxon bằng $\frac32$.
2. Với mật độ đều trên $[-\frac12, \frac12]$, chứng tỏ rằng hai hiệu quả bằng $\frac13$ và 1.
3. Với mật độ logistic của @chk:perm-efficiency, $\int f^2 = \frac16$. Tìm hiệu quả của kiểm định Wilcoxon.
:::

::: exercise exr:perm-wilcoxon1945 {level=4 source=wilcoxon1945}
Wilcoxon đưa ra kiểm định tổng hạng cho hai mẫu có cùng cỡ $n$ và tìm phân phối dưới giả thuyết không của nó bằng phép đếm [@wilcoxon1945].

1. Chứng tỏ rằng phân phối dưới giả thuyết không của tổng hạng của một trong hai mẫu đối xứng quanh $\frac{n(2n+1)}{2}$.
2. Với $n = 5$, đếm các tập con gồm 5 hạng trong 10 hạng có tổng không vượt quá 17, và không vượt quá 19. Tìm các giá trị p một phía.
3. Wilcoxon gán cho các giá trị bằng nhau trung bình các hạng của chúng. Chứng tỏ rằng hạng trung bình giữ nguyên tổng $\frac{N(N+1)}{2}$ của mọi hạng, và rằng chúng làm giảm phương sai của hạng của một giá trị đơn lẻ.
:::

::: exercise exr:perm-mann-whitney {level=4 source=mann1947}
Mann và Whitney tìm phân phối dưới giả thuyết không của $U$ với các cỡ mẫu không bằng nhau bằng một công thức truy hồi và chứng minh rằng $U$ tiệm cận chuẩn [@mann1947]. Cho $p_{m,n}(u) = P(U = u)$ dưới $H_0$, với $U = \#\{(i, j) : X_i < Y_j\}$.

1. Lấy điều kiện theo việc giá trị lớn nhất trong $N = m + n$ giá trị là một $X$ hay một $Y$ để chứng tỏ rằng
$$ p_{m,n}(u) = \frac{m}{N} \, p_{m-1,n}(u) + \frac{n}{N} \, p_{m,n-1}(u - m) . $$
2. Dùng công thức truy hồi và quy nạp theo $N$ để chứng minh $E U = \frac{mn}{2}$ và $\operatorname{Var} U = \frac{mn(N+1)}{12}$.
3. So sánh công thức truy hồi này với công thức của @alg:perm-rank-sum-null.
:::

::: exercise exr:perm-hodges-lehmann-source {level=4 source=hodges1956}
Hodges và Lehmann chứng minh cận của @thm:perm-hodges-lehmann-bound và hỏi hiệu quả có thể lớn đến đâu [@hodges1956].

1. Cho $f_c = (1 - \varepsilon)\varphi + \varepsilon \varphi_c$, trong đó $\varphi$ là mật độ chuẩn tắc, $\varphi_c(x) = \frac1c \varphi(\frac xc)$ và $0 < \varepsilon < 1$. Chứng tỏ rằng $\int f_c^2 \ge \frac{(1 - \varepsilon)^2}{2\sqrt\pi}$.
2. Suy ra rằng hiệu quả của kiểm định Wilcoxon so với kiểm định $t$ tiến ra vô cùng khi $c \to \infty$.
3. Chứng tỏ rằng hiệu quả của kiểm định Wilcoxon so với kiểm định dấu là $\frac{3 (\int f^2)^2}{f(0)^2}$, và tìm nó với phân phối chuẩn và phân phối đều.
:::

## Cùng trao đổi

- Một kiểm định hạng bỏ đi độ lớn của các giá trị và giữ lại thứ tự của chúng. Hãy bàn về một nghiên cứu mà độ lớn quan trọng đến mức một kiểm định hạng sẽ gây hiểu lầm, và một nghiên cứu mà thứ tự là tất cả những gì có thể tin được.
- Kiểm định hoán vị cho các cây đậu của Sara dựa trên việc cô chọn cây một cách ngẫu nhiên. Hãy bàn xem điều gì thay đổi nếu cô bón phân cho 4 cây gần cửa sổ nhất.
- Hai kiểm định trên cùng dữ liệu cho các giá trị p 0.041 và 0.075. Hãy thảo luận theo nhóm xem một báo cáo nên nói gì, và vì sao nó phải nêu tên kiểm định trước khi xem dữ liệu.
