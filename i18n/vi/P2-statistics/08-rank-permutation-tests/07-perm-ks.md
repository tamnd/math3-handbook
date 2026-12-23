---
title: Kiểm định Kolmogorov-Smirnov
source: content/P2-statistics/08-rank-permutation-tests/07-perm-ks.md
source_hash: "67b44015"
translator: agent
reviewed_by: ""
---

Các kiểm định cho đến giờ hỏi về một tâm. Đôi khi câu hỏi là về toàn bộ phân phối: dữ liệu này có đến từ phân phối $F_0$ không? [[empirical-distribution-function|Hàm phân phối thực nghiệm]] $F_n$ (@def:desc-ecdf) ước lượng toàn bộ phân phối, và khoảng cách lớn nhất của nó tới $F_0$ cho một [[goodness-of-fit-test|kiểm định độ phù hợp]] có phân phối dưới giả thuyết không như nhau với mọi $F_0$ liên tục. Khác với kiểm định khi bình phương của @prop:hyt-pearson-lr, nó không cần gộp dữ liệu thành các ô.

## Thống kê

::: definition def:perm-ks (Thống kê Kolmogorov-Smirnov)
Với một mẫu i.i.d. có hàm phân phối thực nghiệm $F_n$ và một hàm phân phối liên tục $F_0$, thống kê Kolmogorov-Smirnov là
$$ D_n = \sup_x |F_n(x) - F_0(x)| . $$
**Kiểm định Kolmogorov-Smirnov** của $H_0$: “phân phối là $F_0$” bác bỏ khi $D_n$ lớn.
:::

::: lean def:perm-ks
:::

Theo [[glivenko-cantelli-theorem|định lý Glivenko-Cantelli]], $D_n \to 0$ hầu chắc chắn dưới $H_0$ (@thm:desc-glivenko-cantelli). Dưới một phân phối khác $F$, $D_n$ tiến về $\sup_x |F(x) - F_0(x)| > 0$. P1 đã phát biểu rằng phân phối của $D_n$ dưới $H_0$ không phụ thuộc vào $F_0$ (@prop:sim-ks-free) và để chứng minh lại làm bài tập. Đây là chứng minh, cùng với một công thức tính $D_n$ trong $n$ bước.

::: theorem thm:perm-ks-distribution-free (Thống kê không phụ thuộc vào $F_0$)
Cho $X_1, \dots, X_n$ là i.i.d. với một hàm phân phối liên tục $F_0$. Khi đó
$$ D_n = \max_{1 \le i \le n} \max\Bigl(\frac in - F_0(X_{(i)}), \; F_0(X_{(i)}) - \frac{i-1}{n}\Bigr) , $$
và $D_n$ có phân phối của cùng biểu thức đó khi thay $F_0(X_{(i)})$ bằng các thống kê thứ tự $U_{(i)}$ của $n$ biến i.i.d. có phân phối đều trên $[0, 1]$.
:::

::: proof
Viết $x_{(0)} = -\infty$ và $x_{(n+1)} = \infty$, với $F_0(x_{(0)}) = 0$ và $F_0(x_{(n+1)}) = 1$. Trên $[x_{(i)}, x_{(i+1)})$, hàm $F_n$ bằng $\frac in$, và $F_0$ tăng từ $F_0(x_{(i)})$ đến giới hạn trái $F_0(x_{(i+1)})$ của nó, theo tính liên tục. Vậy cận trên đúng của $|F_n - F_0|$ ở đó là số lớn hơn trong $|\frac in - F_0(x_{(i)})|$ và $|F_0(x_{(i+1)}) - \frac in|$. Mỗi đại lượng $\pm(\frac in - F_0(x_{(i)}))$ và $\pm(F_0(x_{(i+1)}) - \frac in)$ không vượt quá một số hạng của công thức, vì $F_0(x_{(i)}) - \frac in < F_0(x_{(i)}) - \frac{i-1}{n}$ và $\frac in - F_0(x_{(i+1)}) < \frac{i+1}{n} - F_0(x_{(i+1)})$. Ngược lại, mỗi số hạng của công thức là một giá trị hoặc một giới hạn trái của $F_n - F_0$ hoặc $F_0 - F_n$. Vậy $D_n$ là giá trị lớn nhất của các số hạng.

Cho $U_i = F_0(X_i)$. Với $u \in (0, 1)$, cho $q = \max\{x : F_0(x) = u\}$, giá trị này tồn tại vì $F_0$ liên tục và tiến về 0 và 1. Khi đó $F_0(x) \le u$ khi và chỉ khi $x \le q$, nên $P(U_i \le u) = F_0(q) = u$: mỗi $U_i$ có phân phối đều trên $[0, 1]$, và các $U_i$ độc lập. Vì $F_0$ không giảm, $F_0(X_{(i)})$ là giá trị nhỏ thứ $i$ trong các $U_j$. Vậy $D_n$ là cùng một hàm của $U_{(1)}, \dots, U_{(n)}$ với mọi $F_0$ liên tục.
:::

::: lean thm:perm-ks-distribution-free
:::

```go file=examples/P2/rank/ks.go region=ks
xs := slices.Sorted(slices.Values(x))
n := float64(len(xs))
d := 0.0
for i, v := range xs {
    u := F(v)
    // F_n jumps from i/n to (i+1)/n at xs[i]
    d = max(d, float64(i+1)/n-u, u-float64(i)/n)
}
return d
```

Phân phối chính xác của $D_n$ với $n$ nhỏ đến từ các thống kê thứ tự đều, bằng mô phỏng hoặc bằng một thuật toán chính xác. Với $n$ lớn, Kolmogorov tìm ra giới hạn [@kolmogorov1933b]: với $t > 0$,
$$ P(\sqrt n \, D_n \le t) \to K(t) = 1 - 2 \sum_{k=1}^\infty (-1)^{k-1} e^{-2k^2 t^2} . $$ {#eq:perm-kolmogorov}
Ta phát biểu nó mà không chứng minh. Vì $K(1.36) = 0.9505$ và $K(1.224) = 0.900$, kiểm định bác bỏ ở mức 0.05 khi $\sqrt n \, D_n > 1.36$. @fig:perm-kolmogorov cho thấy phân phối của $\sqrt n D_n$ đã gần $K$ đến mức nào ngay với $n = 50$. Smirnov công bố một bảng của $K$ năm 1948 [@smirnov1948].

::: figure fig:perm-kolmogorov {fig=p2-perm-kolmogorov width=0.68}
Hàm phân phối thực nghiệm của 5000 giá trị mô phỏng của $\sqrt n D_n$ với $n = 50$ điểm đều (hạt giống 87), cùng giới hạn $K(t)$ của Kolmogorov dưới dạng đường cong nét đứt.
:::

::: example ex:perm-lan-ks (Thời gian chờ của Lan so với một phân phối mũ)
Phân phối của 12 lần chờ xe buýt của Lan (@ex:perm-bus-rank-sum) có phải là phân phối mũ với trung bình 1, tức là với thời gian chờ trung bình 10 phút, không? Ở đây $F_0(x) = 1 - e^{-x}$. Các thời gian chờ đã sắp xếp là 0.02, 0.05, 0.11, 0.21, 0.29, 0.42, 0.49, 0.59, 0.60, 0.88, 1.09 và 2.66. Số hạng lớn nhất trong 24 số hạng của công thức nằm tại $x_{(9)} = 0.60$, nơi $F_0(0.60) = 0.451$ và $F_n(0.60) = \frac{9}{12}$, nên $D_{12} = 0.75 - 0.451 = 0.299$. Phân phối giới hạn cho $1 - K(\sqrt{12} \cdot 0.299) = 1 - K(1.035) = 0.234$, và phân phối chính xác cho 0.191. Kiểm định không bác bỏ (@fig:perm-ks).
:::

::: figure fig:perm-ks {fig=p2-perm-ks width=0.68}
Hàm phân phối thực nghiệm của 12 lần chờ của Lan (bậc thang) so với hàm phân phối mũ có trung bình 1 (đường cong). Đoạn thẳng đứng tại $x = 0.60$ đánh dấu khoảng cách lớn nhất, $D_{12} = 0.299$.
:::

::: pitfall pit:perm-ks-estimated (Tham số được khớp từ chính dữ liệu đó)
Phân phối dưới giả thuyết không của $D_n$ giả thiết rằng $F_0$ được cố định trước khi xem dữ liệu. Giả sử bạn khớp trung bình và phương sai của một phân phối chuẩn với dữ liệu rồi tính $D_n$ so với phân phối đã khớp. Khi đó $F_0$ đi theo dữ liệu, $D_n$ nhỏ đi, và bảng của $K$ cho các giá trị p quá lớn. Thay vào đó, hãy tính phân phối dưới giả thuyết không bằng mô phỏng từ mô hình đã khớp, như bootstrap tham số của Chương 9 làm (@def:boot-parametric).
:::

## Hai mẫu

Với các mẫu $X_1, \dots, X_m$ và $Y_1, \dots, Y_n$ có các hàm phân phối thực nghiệm $F_m$ và $G_n$, thống kê hai mẫu là $D_{m,n} = \sup_t |F_m(t) - G_n(t)|$. Cả hai hàm chỉ thay đổi tại các điểm dữ liệu, và các bước nhảy chỉ phụ thuộc vào thứ tự của các giá trị gộp. Vậy $D_{m,n}$ là một thống kê hạng, và dưới $H_0 : F = G$ với $F$ liên tục, phân phối của nó là như nhau với mọi $F$ (@thm:perm-ranks-uniform). Khi $m, n \to \infty$, $\sqrt{mn/(m+n)} \, D_{m,n}$ cũng có phân phối giới hạn $K$.

Với thời gian chờ xe buýt, $D_{12,15} = \frac{29}{60} = 0.483$, đạt tại $t = 0.60$, nơi $F_{12}(t) = \frac{9}{12}$ và $G_{15}(t) = \frac{4}{15}$. Giá trị p hai phía chính xác, một phép đếm trên $\binom{27}{12}$ cách chia, là 0.061, và phân phối giới hạn cho $1 - K(1.248) = 0.089$. Với các mẫu nhỏ này, giới hạn là một chỉ dẫn kém.

::: check chk:perm-ks
1. Một quan sát $x_1$ được kiểm định so với phân phối đều trên $[0, 1]$. Chứng tỏ rằng $D_1 = \max(u, 1 - u)$ với $u = x_1$, và tìm $P(D_1 \le 0.9)$.
2. Với $n = 400$, những giá trị nào của $D_n$ làm kiểm định bác bỏ ở mức 0.05?
3. Vì sao $D_{m,n}$ là một thống kê hạng?
:::
