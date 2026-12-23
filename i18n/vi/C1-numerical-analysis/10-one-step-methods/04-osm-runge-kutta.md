---
title: Phương pháp Runge-Kutta
source: content/C1-numerical-analysis/10-one-step-methods/04-osm-runge-kutta.md
source_hash: "771bfa38"
translator: agent
reviewed_by: ""
---

Phương pháp Heun đạt bậc 2 với hai giá trị của $f$ mỗi bước và không cần đạo hàm nào của $f$. Một phương pháp Runge-Kutta tính $f$ tại nhiều điểm bên trong bước, gọi là các nấc, và tổ hợp các hệ số góc sao cho bước đi khớp với đa thức Taylor của nghiệm đến một lũy thừa cao của $h$.

## Các nấc và bảng

::: definition def:osm-runge-kutta (Phương pháp Runge-Kutta)
Cho $s \ge 1$, cho $A = (a_{ij})$ là một ma trận cỡ $s \times s$ và $b, c \in \mathbb{R}^{s}$. **Phương pháp Runge-Kutta** với $s$ nấc và các hệ số này thực hiện bước
$$ k_i = f\Big( t_n + c_i h, \; y_n + h \sum_{j = 1}^{s} a_{ij} k_j \Big) \quad (i = 1, \dots, s) , \qquad y_{n + 1} = y_n + h \sum_{i = 1}^{s} b_i k_i . $$ {#eq:osm-runge-kutta}
Phương pháp là [hiện]{.idx} nếu $a_{ij} = 0$ khi $j \ge i$, và là [ẩn]{.idx} trong trường hợp ngược lại. Điểm $Y_i = y_n + h \sum_j a_{ij} k_j$ là [giá trị nấc]{.idx} thứ $i$, và $k_i$ là hệ số góc tại điểm đó.
:::

::: lean def:osm-runge-kutta
:::

Trong một phương pháp hiện, $k_1 = f(t_n, y_n)$, và mỗi $k_i$ chỉ dùng $k_1, \dots, k_{i - 1}$, nên các hệ số góc được tính lần lượt từng cái một. Một phương pháp ẩn cần giải một hệ để tìm $k_1, \dots, k_s$; @sec:osm-implicit xét các trường hợp đơn giản nhất. Ta luôn giả sử $c_i = \sum_j a_{ij}$: thời điểm $t_n + c_i h$ của một nấc khớp với bước đi từ $y_n$ đến $Y_i$.

Các hệ số được viết trong một **bảng Butcher**:
$$ \begin{array}{c|ccc} c_1 & a_{11} & \cdots & a_{1s} \\ \vdots & \vdots & & \vdots \\ c_s & a_{s1} & \cdots & a_{ss} \\ \hline & b_1 & \cdots & b_s \end{array} \qquad\qquad \begin{array}{c|cccc} 0 & & & & \\ \frac{1}{2} & \frac{1}{2} & & & \\ \frac{1}{2} & 0 & \frac{1}{2} & & \\ 1 & 0 & 0 & 1 & \\ \hline & \frac{1}{6} & \frac{1}{3} & \frac{1}{3} & \frac{1}{6} \end{array} $$ {#eq:osm-tableau}
Với các phương pháp hiện, các số không trên và phía trên đường chéo được bỏ đi. Phương pháp Euler là bảng với $s = 1$, $c_1 = 0$, $a_{11} = 0$, $b_1 = 1$. Phương pháp Heun có $c = (0, 1)$, $a_{21} = 1$ và $b = (\frac{1}{2}, \frac{1}{2})$. [Phương pháp trung điểm]{.idx} có $c = (0, \frac{1}{2})$, $a_{21} = \frac{1}{2}$ và $b = (0, 1)$: nó thực hiện một nửa bước Euler, rồi một bước đầy đủ với hệ số góc tại nửa bước.

Bảng bên phải của @eq:osm-tableau là **phương pháp Runge-Kutta cổ điển**, hay RK4, của Kutta [@kutta1901]:
$$ \begin{aligned} k_1 &= f(t_n, y_n), & k_2 &= f(t_n + \tfrac{1}{2} h, y_n + \tfrac{1}{2} h k_1), \\ k_3 &= f(t_n + \tfrac{1}{2} h, y_n + \tfrac{1}{2} h k_2), & k_4 &= f(t_n + h, y_n + h k_3), \end{aligned} \qquad y_{n + 1} = y_n + \frac{h}{6} (k_1 + 2 k_2 + 2 k_3 + k_4) . $$ {#eq:osm-rk4}

```go file=examples/C1/ode/ode.go region=rk4
k1 := f(t, y)
k2 := f(t+h/2, axpy(y, h/2, k1))
k3 := f(t+h/2, axpy(y, h/2, k2))
k4 := f(t+h, axpy(y, h, k3))
z := make([]float64, len(y))
for i := range y {
    z[i] = y[i] + h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])
}
return z
```

Với $f$ không phụ thuộc vào $y$, bước đi là $y_n + \frac{h}{6} (g(t_n) + 4 g(t_n + \frac{1}{2} h) + g(t_n + h))$, tức công thức Simpson cho $\int g$. Ví dụ: @fig:osm-stages cho thấy một bước với $h = 1$ cho $y' = t - y^{2}$, $y(0) = 1$. Các hệ số góc là $k_1 = -1$; $k_2 = f(\frac{1}{2}, 0.5) = 0.25$; $k_3 = f(\frac{1}{2}, 1.125) = -0.765625$; $k_4 = f(1, 0.234375) = 0.9450684$. Trung bình có trọng số của chúng là $-0.1810303$, nên $y_1 = 0.8189697$, so với $y(1) = 0.8333834$. Ngay cả với bước lớn như vậy, sai số chỉ là $0.014$.

::: figure fig:osm-stages {fig=c1-osm-stages width=0.8}
Một bước của phương pháp Runge-Kutta cổ điển với $h = 1$ cho $y' = t - y^{2}$ xuất phát từ $y(0) = 1$, trên trường hướng. Bốn điểm nấc cùng với các hệ số góc $k_1, \dots, k_4$ của chúng (các đoạn ngắn), và bước đi từ $y_0 = 1$ theo trung bình có trọng số $(k_1 + 2 k_2 + 2 k_3 + k_4)/6$ đến $y_1 = 0.819$. Nghiệm (màu nhấn) đạt $0.833$.
:::

Một chương trình cho một bảng hiện bất kỳ tính các giá trị nấc theo từng hàng.

```go file=examples/C1/ode/ode.go region=explicit-rk
s := len(T.B)
k := make([][]float64, s)
for i := 0; i < s; i++ {
    yi := append([]float64(nil), y...) // the stage value Y_i
    for j := 0; j < i; j++ {
        for m := range yi {
            yi[m] += h * T.A[i][j] * k[j][m]
        }
    }
    k[i] = f(t+T.C[i]*h, yi) // the slope k_i = f(t + c_i h, Y_i)
}
z := append([]float64(nil), y...)
for i := 0; i < s; i++ {
    for m := range z {
        z[m] += h * T.B[i] * k[i][m]
    }
}
return z
```

Nếu $f$ Lipschitz với hằng số $L$, thì các hệ số góc của một phương pháp hiện là các hàm Lipschitz của $y_n$, theo quy nạp theo $i$. Vì vậy hàm số gia $\Phi = \sum_i b_i k_i$ Lipschitz, với một hằng số dần tới $L \sum_i \lvert b_i \rvert$ khi $h \to 0$, và @thm:osm-convergence áp dụng được.

## Các điều kiện bậc

::: theorem thm:osm-order-conditions (Các điều kiện bậc) {lean="none: chứng minh so sánh các khai triển Taylor theo h của phương pháp và của nghiệm đến bậc 4, và nó dài"}
Cho một phương pháp Runge-Kutta hiện thỏa $c_i = \sum_j a_{ij}$ với mọi $i$. Nó có bậc ít nhất 1, 2 hoặc 3 với mọi $f$ có đủ nhiều đạo hàm liên tục khi và chỉ khi các điều kiện trong một, hai hoặc bốn hàng đầu được thỏa:
$$ \begin{aligned} &\textstyle \sum_i b_i = 1 , \\ &\textstyle \sum_i b_i c_i = \frac{1}{2} , \\ &\textstyle \sum_i b_i c_i^{2} = \frac{1}{3} , \qquad \sum_{i, j} b_i a_{ij} c_j = \frac{1}{6} , \\ &\textstyle \sum_i b_i c_i^{3} = \frac{1}{4} , \quad \sum_{i, j} b_i c_i a_{ij} c_j = \frac{1}{8} , \quad \sum_{i, j} b_i a_{ij} c_j^{2} = \frac{1}{12} , \quad \sum_{i, j, k} b_i a_{ij} a_{jk} c_k = \frac{1}{24} . \end{aligned} $$ {#eq:osm-order-conditions}
Nó có bậc ít nhất 4 khi và chỉ khi cả tám điều kiện được thỏa.
:::

::: proof
Ta chứng minh các khẳng định đến bậc 3; trường hợp bậc 4 là cùng phép tính đó tiến thêm một bước [@hairer1993, Section II.2]. Với thành phần phụ $t$ của @sec:osm-ivp, và $c_i = \sum_j a_{ij}$, phương pháp cho cùng các giá trị với hệ ôtônôm như với hệ ban đầu. Vì vậy cho $y' = f(y)$. Viết $f$, $f' = \partial f / \partial y$ và $f''$ (một ánh xạ song tuyến tính) tại $y = y(t_n)$, và bắt đầu bước đi từ $y_n = y(t_n)$.

*Nghiệm.* Từ $y' = f(y)$ ta có $y'' = f' f$ và $y''' = f''(f, f) + f' f' f$, nên
$$ y(t_n + h) = y + h f + \tfrac{1}{2} h^{2} f' f + \tfrac{1}{6} h^{3} \big( f''(f, f) + f' f' f \big) + O(h^{4}) . $$
*Phương pháp.* Mỗi hệ số góc là $k_j = f + O(h)$, nên $Y_i - y = h c_i f + O(h^{2})$, và khi đó $k_j = f + h c_j f' f + O(h^{2})$. Đặt điều này vào $Y_i - y = h \sum_j a_{ij} k_j$:
$$ Y_i - y = h c_i f + h^{2} \Big( \sum_j a_{ij} c_j \Big) f' f + O(h^{3}) . $$
Định lý Taylor cho $f$ tại $y$ cho $k_i = f + f'(Y_i - y) + \frac{1}{2} f''(Y_i - y, Y_i - y) + O(h^{3})$, nghĩa là
$$ k_i = f + h c_i f' f + h^{2} \Big( \sum_j a_{ij} c_j \Big) f' f' f + \tfrac{1}{2} h^{2} c_i^{2} f''(f, f) + O(h^{3}) . $$
Vậy $y_{n + 1} = y + h \sum_i b_i k_i$ bằng
$$ y + h \Big( \sum_i b_i \Big) f + h^{2} \Big( \sum_i b_i c_i \Big) f' f + h^{3} \Big( \sum_{i, j} b_i a_{ij} c_j \Big) f' f' f + \tfrac{1}{2} h^{3} \Big( \sum_i b_i c_i^{2} \Big) f''(f, f) + O(h^{4}) . $$
Nếu các điều kiện của các hàng đầu được thỏa, các số hạng khớp với các số hạng của $y(t_n + h)$ đến lũy thừa $h^{p}$, và $\tau_{n + 1} = O(h^{p + 1})$.

*Điều kiện cần.* Với $y' = k t^{k - 1}$, bước đi từ $y(t_n)$, với $t_n = 0$, cộng thêm $h \sum_i b_i k (c_i h)^{k - 1}$, còn nghiệm cộng thêm $h^{k}$. Vậy $\tau_{n + 1} = h^{k} (1 - k \sum_i b_i c_i^{k - 1})$, và bậc $p \ge k$ buộc $\sum_i b_i c_i^{k - 1} = 1/k$. Với $y' = y$, vectơ các hệ số góc $k_1, \dots, k_s$ là $(I - hA)^{-1} \mathbf{1} \, y_n$, trong đó $\mathbf{1}$ là vectơ gồm toàn số một, nên
$$ y_{n + 1} = \big( 1 + h b^{\mathsf T} \mathbf{1} + h^{2} b^{\mathsf T} A \mathbf{1} + h^{3} b^{\mathsf T} A^{2} \mathbf{1} + \dots \big) y_n , $$
còn nghiệm cho $e^{h} y_n$. Với $A \mathbf{1} = c$, bậc 3 buộc $b^{\mathsf T} A c = \sum_{i, j} b_i a_{ij} c_j = \frac{1}{6}$.
:::

Bốn điều kiện của bậc 4 đến từ bốn số hạng mới của $y''''$: $f'''(f, f, f)$, $f''(f' f, f)$, $f' f''(f, f)$ và $f' f' f' f$. Mỗi số hạng như vậy là một [vi phân sơ cấp]{.idx} và tương ứng với một [cây có gốc]{.idx}. Butcher đã tìm ra quy tắc tổng quát: phương pháp có bậc $p$ khi và chỉ khi một điều kiện được thỏa với mỗi cây có gốc có không quá $p$ đỉnh [@butcher1963]. Số điều kiện cho các bậc từ 1 đến 8 là $1, 2, 4, 8, 17, 37, 85, 200$. @exr:osm-rooted-trees khai triển quy tắc này.

Ví dụ: phương pháp Heun bậc 3 có $c = (0, \frac{1}{3}, \frac{2}{3})$, $a_{21} = \frac{1}{3}$, $a_{32} = \frac{2}{3}$ và $b = (\frac{1}{4}, 0, \frac{3}{4})$. Các điều kiện được thỏa: $\frac{1}{4} + \frac{3}{4} = 1$, $\frac{3}{4} \cdot \frac{2}{3} = \frac{1}{2}$, $\frac{3}{4} \cdot \frac{4}{9} = \frac{1}{3}$ và $b_3 a_{32} c_2 = \frac{3}{4} \cdot \frac{2}{3} \cdot \frac{1}{3} = \frac{1}{6}$.

::: theorem thm:osm-rk4-order (Phương pháp cổ điển có bậc 4) {lean="none: chứng minh so sánh các khai triển Taylor theo h của phương pháp và của nghiệm đến bậc 4, và nó dài"}
Phương pháp Runge-Kutta cổ điển @eq:osm-rk4 có bậc 4.
:::

::: proof
Ở đây $c = (0, \frac{1}{2}, \frac{1}{2}, 1)$ và $b = (\frac{1}{6}, \frac{1}{3}, \frac{1}{3}, \frac{1}{6})$. Vectơ $A c$ có các phần tử $(A c)_i = \sum_j a_{ij} c_j$, tức là $(0, 0, \frac{1}{4}, \frac{1}{2})$. Tương tự, $A c^{2} = (0, 0, \frac{1}{8}, \frac{1}{4})$ và $A A c = (0, 0, 0, \frac{1}{4})$. Bây giờ kiểm tra @eq:osm-order-conditions:
$$ \begin{gathered} \textstyle \sum b_i = 1, \quad \sum b_i c_i = \frac{1}{6} + \frac{1}{6} + \frac{1}{6} = \frac{1}{2}, \quad \sum b_i c_i^{2} = \frac{1}{12} + \frac{1}{12} + \frac{1}{6} = \frac{1}{3}, \\ \textstyle b^{\mathsf T} A c = \frac{1}{12} + \frac{1}{12} = \frac{1}{6}, \quad \sum b_i c_i^{3} = \frac{1}{24} + \frac{1}{24} + \frac{1}{6} = \frac{1}{4}, \quad \sum b_i c_i (A c)_i = \frac{1}{24} + \frac{1}{12} = \frac{1}{8}, \\ \textstyle b^{\mathsf T} A c^{2} = \frac{1}{24} + \frac{1}{24} = \frac{1}{12}, \quad b^{\mathsf T} A A c = \frac{1}{24} . \end{gathered} $$
Cả tám điều kiện được thỏa, nên theo @thm:osm-order-conditions bậc ít nhất là 4. Trên $y' = y$, bước đi nhân với $1 + h + \frac{1}{2} h^{2} + \frac{1}{6} h^{3} + \frac{1}{24} h^{4}$, biểu thức này khác $e^{h}$ ở số hạng $h^{5}$, nên bậc đúng bằng 4.
:::

## Cần bao nhiêu nấc

::: proposition prop:osm-butcher-barrier (Các rào cản Butcher) {lean="none: chứng minh cần lý thuyết cây có gốc của Butcher cho các điều kiện bậc, mà Mathlib không có"}
Một phương pháp Runge-Kutta hiện với $s$ nấc có bậc không quá $s$. Với $p \ge 5$, một phương pháp hiện bậc $p$ cần ít nhất $p + 1$ nấc [@butcher1964].
:::

Chứng minh của khẳng định thứ nhất là @exr:osm-stage-barrier: trên $y' = y$, bước đi nhân $y_n$ với một đa thức theo $h$ có bậc không quá $s$. Đến bậc 4, bậc có thể bằng số nấc, điều này khiến RK4 là một lựa chọn rất có lợi. Bậc 5 cần 6 nấc, còn bậc 7 và 8 cần 9 và 11 nấc [@butcher2016].

Để kiểm tra bậc của một chương trình, hãy tính các sai số $e(h)$ tại một thời điểm cố định cho một dãy bước $h, h/2, h/4, \dots$. Nếu $e(h) \approx C h^{p}$, thì $\log_2 (e(h) / e(h/2)) \approx p$. @fig:osm-order-check làm việc này cho sáu phương pháp trên $y' = y \cos t$.

::: figure fig:osm-order-check {fig=c1-osm-order-check width=0.8}
Sai số tại $t = 2$ của $y' = y \cos t$, $y(0) = 1$ theo số bước $n = 10, 20, \dots, 320$, trên các thang lôgarit. Các phương pháp là phương pháp Euler và phương pháp Euler ẩn (bậc 1), phương pháp Heun và phương pháp hình thang (bậc 2), phương pháp Heun bậc 3 và phương pháp Runge-Kutta cổ điển. Các bậc đo được từ hai bước cuối là $1.00$, $1.00$, $2.00$, $2.00$, $2.96$ và $4.00$.
:::

::: pitfall pit:osm-order-smooth
Bậc là một khẳng định cho $f$ trơn và $h$ nhỏ. Nếu $f$ hoặc một trong vài đạo hàm đầu tiên của nó có bước nhảy bên trong khoảng, chẳng hạn tại một điểm chuyển chế độ trong một mô hình, thì bậc đo được giảm xuống, thường còn 1 hoặc 2. Khi đó một chương trình nên dừng lại và khởi động lại tại bước nhảy.
:::

::: check chk:osm-runge-kutta
1. Viết bảng Butcher của phương pháp trung điểm và kiểm tra các điều kiện bậc 2.
2. Bảng với $c = (0, 1)$, $a_{21} = 1$, $b = (1, 0)$ có bậc 2 không?
3. Các sai số $4.1 \cdot 10^{-6}$ và $2.6 \cdot 10^{-7}$ được đo với $h$ và $h/2$. Chúng gợi ý bậc nào?
:::
