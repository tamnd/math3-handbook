---
title: Nhiều nhóm và tương quan hạng
source: content/P2-statistics/08-rank-permutation-tests/06-perm-kruskal.md
source_hash: "4600fc81"
translator: agent
reviewed_by: ""
---

Kiểm định tổng hạng so sánh hai nhóm. Cùng ý tưởng đó so sánh $k$ nhóm, và nó cũng đo mức độ hai biến cùng biến động. Mục này trình bày kiểm định của Kruskal và Wallis, các hệ số tương quan hạng của Spearman và Kendall, và một kiểm định hoán vị cho tính độc lập.

## Kiểm định Kruskal-Wallis

Cho nhóm $i$ có $n_i$ giá trị, với $i = 1, \dots, k$, tổng cộng $N = n_1 + \dots + n_k$ giá trị, và kiểm định giả thuyết rằng mọi nhóm đến từ cùng một phân phối liên tục. Xếp hạng $N$ giá trị gộp và cho $\bar R_i$ là hạng trung bình trong nhóm $i$. Dưới $H_0$, mỗi $\bar R_i$ gần hạng trung bình chung $\frac{N+1}{2}$.

::: definition def:perm-kruskal-wallis (Thống kê Kruskal-Wallis)
Thống kê Kruskal-Wallis là
$$ H = \frac{12}{N(N+1)} \sum_{i=1}^k n_i \Bigl(\bar R_i - \frac{N+1}{2}\Bigr)^2 . $$
**Kiểm định Kruskal-Wallis** bác bỏ $H_0$ khi $H$ lớn.
:::

::: lean def:perm-kruskal-wallis
:::

Với $k = 2$, $H$ là bình phương của tổng hạng đã chuẩn hóa, $\frac{(W - E W)^2}{\operatorname{Var} W}$. Tổng quát, $H$ là một thống kê hạng, nên phân phối của nó dưới giả thuyết không là như nhau với mọi phân phối liên tục, và một chương trình có thể tính nó bằng cách hoán vị các hạng. Trung bình và giới hạn của nó đơn giản.

::: proposition prop:perm-kruskal-wallis-limit (Trung bình và giới hạn của $H$) {lean="none: needs the central limit theorem for samples without replacement; Mathlib does not have it"}
Dưới $H_0$, khi không có giá trị nào bằng nhau, $E H = k - 1$. Khi mọi $n_i \to \infty$, $H$ hội tụ theo phân phối về [[chi-squared-distribution|phân phối khi bình phương]] $\chi^2(k - 1)$.
:::

::: proof
Ta chứng minh trung bình và phát biểu giới hạn [@kruskal1952]. Các hạng trong nhóm $i$ là $n_i$ lần rút không hoàn lại từ $\{1, \dots, N\}$. Theo hiệp phương sai $-\frac{N+1}{12}$ của hai hạng, đã tìm trong chứng minh của @prop:perm-rank-sum-moments,
$$ \operatorname{Var} \bar R_i = \frac{1}{n_i^2} \Bigl( n_i \frac{N^2-1}{12} - n_i (n_i - 1) \frac{N+1}{12} \Bigr) = \frac{(N+1)(N - n_i)}{12 \, n_i} . $$
Vì $E \bar R_i = \frac{N+1}{2}$, đây là $E(\bar R_i - \frac{N+1}{2})^2$. Do đó $E H = \frac{12}{N(N+1)} \sum_i \frac{(N+1)(N - n_i)}{12} = \frac1N \sum_i (N - n_i) = k - 1$.
:::

::: example ex:perm-three-groups (Ba loại phân bón)
Tom, Ana và Kenji mỗi người thử một loại phân bón trên các luống cà chua của mình và ghi lại sản lượng của mỗi luống tính bằng kilôgam (mô phỏng, hạt giống 81):

- Tom: 21.1, 21.6, 18.6, 21.0, 22.5, 20.1;
- Ana: 24.7, 24.3, 21.5, 23.3, 23.2;
- Kenji: 26.2, 24.1, 19.9, 24.3, 24.9, 23.9.

Hai giá trị 24.3 cùng nhận hạng trung bình 13.5. Các tổng hạng là 28, 53.5 và 71.5, nên các hạng trung bình là 4.67, 10.70 và 11.92, so với hạng trung bình chung 9 (@fig:perm-kruskal). Khi đó $H = 6.99$, và phân phối $\chi^2(2)$ cho giá trị p $e^{-H/2} = 0.030$. Một kiểm định hoán vị Monte Carlo trên các hạng với $B = 9999$ (hạt giống 82) cho 0.021.
:::

::: figure fig:perm-kruskal {fig=p2-perm-kruskal width=0.82}
Sản lượng của ba nhóm trong @ex:perm-three-groups (bên trái) và các hạng của chúng trong mẫu gộp gồm 17 giá trị (bên phải). Các vạch ngắn là các hạng trung bình 4.67, 10.70 và 11.92, và đường nét đứt là hạng trung bình chung 9.
:::

Chương 11 so sánh trung bình của các nhóm bằng kiểm định $F$ của phân tích phương sai. Kiểm định Kruskal-Wallis là phiên bản hạng của nó, với cùng công dụng và không cần mô hình chuẩn.

## Tương quan hạng

Với các cặp $(X_1, Y_1), \dots, (X_n, Y_n)$, [[correlation|hệ số tương quan]] đo mức độ các điểm nằm gần một đường thẳng. Các hạng đo một điều rộng hơn: mức độ quan hệ gần với một quan hệ đơn điệu. Cho $R_i$ là hạng của $X_i$ trong các giá trị $X$ và $S_i$ là hạng của $Y_i$ trong các giá trị $Y$.

::: definition def:perm-spearman (Các hệ số tương quan hạng của Spearman và Kendall)
**Hệ số tương quan hạng Spearman** $\rho_s$ là hệ số tương quan của các cặp $(R_i, S_i)$. Gọi các cặp $i < j$ là cùng chiều khi $(X_i - X_j)(Y_i - Y_j) > 0$ và ngược chiều khi nó âm. Với $C$ cặp cùng chiều và $D$ cặp ngược chiều, **hệ số tau Kendall** là $\tau = \frac{C - D}{n(n-1)/2}$.
:::

::: lean def:perm-spearman
:::

Cả hai nằm trong $[-1, 1]$, và cả hai bằng 1 khi $Y$ là một hàm tăng của $X$, kể cả khi hàm đó cong. Khi không có giá trị nào bằng nhau, $\sum_i R_i = \sum_i S_i = \frac{n(n+1)}{2}$ và $\sum_i R_i^2 = \sum_i S_i^2 = \frac{n(n+1)(2n+1)}{6}$. Với $d_i = R_i - S_i$, điều này cho công thức
$$ \rho_s = 1 - \frac{6 \sum_i d_i^2}{n(n^2 - 1)} . $$ {#eq:perm-spearman-d}

::: example ex:perm-curved (Một quan hệ cong)
Mười cặp được mô phỏng với $Y = e^X$ cộng nhiễu (hạt giống 83). Hệ số tương quan là $r = 0.846$, hệ số Spearman $\rho_s = 0.809$ và hệ số Kendall $\tau = 0.674$ (@fig:perm-spearman). Điểm có $y = 33.9$ kéo $r$ lên. Trong các hạng, nó chỉ là thêm một bậc ở trên cùng.
:::

::: figure fig:perm-spearman {fig=p2-perm-spearman width=0.82}
Bên trái: mười cặp của @ex:perm-curved, một đám mây cong và tăng với một điểm nằm cao hơn hẳn các điểm còn lại. Bên phải: cùng các cặp đó dưới dạng hạng $(R_i, S_i)$, leo lên lưới $10 \times 10$ gần đường chéo của nó. Điểm ở xa là góc trên bên phải, cao hơn điểm kế tiếp một bậc.
:::

## Một kiểm định hoán vị cho tính độc lập

Nếu các cặp là i.i.d. và $X$ độc lập với $Y$, thì khi biết các giá trị $X$, các giá trị $Y$ là một mẫu i.i.d., do đó hoán đổi được. Vậy mọi cách gán các giá trị $Y$ cho các giá trị $X$ đều có khả năng như nhau, và @thm:perm-exact-level áp dụng được với các hoán vị của các giá trị $Y$. Bất kỳ thước đo sự phụ thuộc nào cũng có thể làm thống kê. Dưới $H_0$, $\rho_s$ có trung bình 0 và phương sai $\frac{1}{n-1}$ (@exr:perm-spearman-null). Với dữ liệu của @ex:perm-curved, $9999$ hoán vị (hạt giống 84) cho $|\rho_s| \ge 0.809$ trong 67 trường hợp, và $\hat p = \frac{68}{10\,000} = 0.0068$.

::: check chk:perm-kruskal
1. Ba nhóm, mỗi nhóm 2 giá trị, có các tổng hạng 3, 7 và 11. Tìm $H$.
2. Năm cặp có các hạng $(1, 2), (2, 1), (3, 3), (4, 5), (5, 4)$. Tìm $\rho_s$ bằng @eq:perm-spearman-d.
3. Với các cặp của câu 2, tìm $C$, $D$ và $\tau$.
:::
