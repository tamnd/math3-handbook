---
title: Nghiệm dạng chuỗi lũy thừa
source: content/N4-ordinary-differential-equations/06-series-solutions/01-frob-ordinary.md
source_hash: "0fda378c"
translator: agent
reviewed_by: ""
---

Chương 5 đã chứng minh rằng một phương trình tuyến tính với các hệ số liên tục có nghiệm trên toàn bộ khoảng, nhưng không cho công thức nào của các nghiệm đó. Khi các hệ số là chuỗi lũy thừa, các nghiệm cũng là chuỗi lũy thừa, và hệ số của chúng suy ra từ một hệ thức truy hồi. Mục này tìm hệ thức truy hồi và chứng minh rằng chuỗi hội tụ xa ít nhất bằng các chuỗi của các hệ số.

## Hệ thức truy hồi

Lấy phương trình Airy $y'' = t y$ của @ex:foe-airy và thử một [[power-series|chuỗi lũy thừa]] $y = \sum_{k \ge 0} a_k t^k$. Bên trong khoảng hội tụ, chuỗi có thể được lấy đạo hàm từng số hạng, nên
$$ y'' = \sum_{k \ge 0} (k + 2)(k + 1) a_{k+2} t^k , \qquad t y = \sum_{k \ge 1} a_{k-1} t^k . $$
Hai chuỗi bằng nhau đúng khi các hệ số của chúng bằng nhau: $2 a_2 = 0$ và $(k + 2)(k + 1) a_{k+2} = a_{k-1}$ với $k \ge 1$. Các giá trị $a_0 = y(0)$ và $a_1 = y'(0)$ là tự do, và hệ thức truy hồi cho mọi hệ số khác từ chúng. Với $a_0 = 1$, $a_1 = 0$ và với $a_0 = 0$, $a_1 = 1$ ta được hai nghiệm,
$$ y_1(t) = 1 + \frac{t^3}{6} + \frac{t^6}{180} + \frac{t^9}{12960} + \cdots , \qquad y_2(t) = t + \frac{t^4}{12} + \frac{t^7}{504} + \frac{t^{10}}{45360} + \cdots . $$ {#eq:frob-airy-series}
Mỗi hệ số bằng hệ số đứng trước nó ba vị trí chia cho một tích của hai số gần $k$. Vậy $|a_{k+3}| \le |a_k| / (k + 2)^2$, các chuỗi hội tụ với mọi $t$, và các hàm là nghiệm trên $\mathbb{R}$. Chúng tạo thành một hệ nghiệm cơ bản, vì định thức Wronski của chúng tại $0$ bằng $1$.

Cùng phép tính đó áp dụng được cho mỗi phương trình
$$ y'' + p(t) y' + q(t) y = 0 $$ {#eq:frob-second-order}
có các hệ số là chuỗi lũy thừa $p(t) = \sum_{m} p_m t^m$ và $q(t) = \sum_m q_m t^m$. Tích của hai chuỗi lũy thừa là tích Cauchy, nên $p y'$ có hệ số $\sum_{j \le k} (j + 1) a_{j+1} p_{k-j}$ tại $t^k$, và phương trình trở thành
$$ (k + 2)(k + 1) \, a_{k+2} = -\sum_{j=0}^{k} \big( (j + 1) a_{j+1} p_{k-j} + a_j q_{k-j} \big) , \qquad k \ge 0 . $$ {#eq:frob-recurrence}
Vế phải chỉ chứa $a_0, \dots, a_{k+1}$, nên một lần nữa $a_0$ và $a_1$ quyết định mọi hệ số. Câu hỏi là chuỗi có hội tụ không.

::: definition def:frob-ordinary-point (Điểm thường)
Một điểm $t_0$ là một **điểm thường** của @eq:frob-second-order nếu $p$ và $q$ giải tích tại $t_0$, tức là chúng được cho bởi các chuỗi lũy thừa theo $t - t_0$ với bán kính hội tụ dương. Một điểm không phải là điểm thường là một điểm kỳ dị.
:::

::: lean def:frob-ordinary-point
:::

Với một phương trình $P(t) y'' + Q(t) y' + R(t) y = 0$ có các hệ số đa thức, ta chia cho $P$. Một điểm với $P(t_0) \ne 0$ là điểm thường, vì khi đó $Q/P$ và $R/P$ giải tích tại $t_0$ ([[analytic-function|hàm giải tích]]). Một không điểm của $P$ nói chung là một điểm kỳ dị. Với phương trình Legendre $(1 - t^2) y'' - 2t y' + 2y = 0$ của @ex:lvar-legendre, các điểm $\pm 1$ là kỳ dị và mọi điểm khác là điểm thường.

## Hội tụ nhờ chuỗi trội

Chứng minh áp dụng cho các hệ $\mathbf{x}' = A(t) \mathbf{x}$, chứa @eq:frob-second-order dưới dạng hệ đồng hành với $\mathbf{x} = (y, y')$ và
$$ A(t) = \begin{pmatrix} 0 & 1 \\ -q(t) & -p(t) \end{pmatrix} . $$
Một hàm ma trận $A(t) = \sum_m A_m t^m$ với các ma trận $A_m$ là một chuỗi lũy thừa nếu mỗi phần tử của nó là một chuỗi lũy thừa. Một chuỗi $\mathbf{x}(t) = \sum_k \mathbf{x}_k t^k$ giải hệ đúng khi
$$ (k + 1) \, \mathbf{x}_{k+1} = \sum_{j=0}^{k} A_{k-j} \mathbf{x}_j , \qquad k \ge 0 , $$ {#eq:frob-system-recurrence}
theo cùng phép so sánh hệ số.

::: theorem thm:frob-analytic (Nghiệm tại một điểm thường)
Cho $A(t) = \sum_{m \ge 0} A_m t^m$ hội tụ khi $|t| < R$. Với mỗi $\mathbf{x}_0 \in \mathbb{R}^n$, các vectơ $\mathbf{x}_k$ của @eq:frob-system-recurrence cho một chuỗi $\mathbf{x}(t) = \sum_k \mathbf{x}_k t^k$ hội tụ khi $|t| < R$, và $\mathbf{x}$ là nghiệm của $\mathbf{x}' = A(t) \mathbf{x}$, $\mathbf{x}(0) = \mathbf{x}_0$, trên $(-R, R)$. Nói riêng, cho $0$ là một điểm thường của @eq:frob-second-order, và cho các chuỗi của $p$ và $q$ hội tụ khi $|t| < R$. Khi đó mỗi nghiệm của @eq:frob-second-order là tổng của chuỗi Taylor của nó trên $(-R, R)$, với các hệ số @eq:frob-recurrence.
:::

::: proof
Cố định $r$ với $0 < r < R$. Chuỗi $\sum_m A_m r^m$ hội tụ, nên các số hạng của nó bị chặn: $\lVert A_m \rVert \le M r^{-m}$ với mọi $m$ và một $M$ nào đó. Định nghĩa các số $c_k$ bởi $c_0 = \lVert \mathbf{x}_0 \rVert$ và
$$ (k + 1) \, c_{k+1} = M \sum_{j=0}^{k} r^{-(k-j)} c_j . $$
Bằng quy nạp theo $k$, $\lVert \mathbf{x}_k \rVert \le c_k$: bước quy nạp suy ra từ @eq:frob-system-recurrence và bất đẳng thức tam giác. Bây giờ đặt $C(t) = c_0 (1 - t/r)^{-Mr}$. Đạo hàm logarit của nó là $C'/C = M/(1 - t/r) = M \sum_{m} r^{-m} t^m$, nên $C' = M \big( \sum_m r^{-m} t^m \big) C$. So sánh hệ số cho thấy các hệ số Taylor của $C$ thỏa hệ thức truy hồi của các $c_k$, với cùng $c_0$. Vậy các $c_k$ là các hệ số của [[binomial-series|chuỗi nhị thức]] của $c_0 (1 - t/r)^{-Mr}$, chuỗi này hội tụ khi $|t| < r$. Khi đó $\sum_k \mathbf{x}_k t^k$ hội tụ tuyệt đối khi $|t| < r$, theo tiêu chuẩn so sánh.

Bên trong [[radius-of-convergence|bán kính hội tụ]] của nó, chuỗi có thể được lấy đạo hàm từng số hạng, và $A(t) \mathbf{x}(t)$ là tích Cauchy của hai chuỗi hội tụ tuyệt đối. Vậy @eq:frob-system-recurrence nói rằng $\mathbf{x}' = A \mathbf{x}$ khi $|t| < r$. Vì $r < R$ là tùy ý, chuỗi hội tụ và giải hệ trên $(-R, R)$. Theo tính duy nhất của @thm:exu-picard-lindelof, nó là nghiệm với $\mathbf{x}(0) = \mathbf{x}_0$. Với hệ đồng hành, thành phần đầu tiên của $\mathbf{x}$ là $y$, và các hệ số của nó thỏa @eq:frob-recurrence.
:::

Các số $c_k$ được gọi là một chuỗi trội của các $\mathbf{x}_k$. Phương pháp chuỗi trội thay bài toán bằng một bài toán có các hệ số lớn hơn mà ta giải được dưới dạng đóng. Chứng minh cho nhiều hơn sự hội tụ. Nó chặn $\lVert \mathbf{x}(t) \rVert$ bởi $C(|t|)$, và cận này chỉ bùng nổ tại $|t| = r$.

::: example ex:frob-radius (Bán kính có thể nhỏ hơn khoảng)
Phương trình $y'' + \frac{1}{1 + t^2} \, y = 0$ có một hệ số liên tục trên $\mathbb{R}$, nên mọi nghiệm tồn tại trên $\mathbb{R}$ theo @thm:lvar-global. Chuỗi $\frac{1}{1 + t^2} = \sum_m (-1)^m t^{2m}$ có bán kính $1$, và @thm:frob-analytic chỉ cho sự hội tụ của các nghiệm khi $|t| < 1$. Mỗi điểm $t_0 \in \mathbb{R}$ là điểm thường, nên các nghiệm giải tích trên $\mathbb{R}$, nhưng chuỗi Taylor tại $0$ không nhất thiết hội tụ ra ngoài $1$. Vật cản nằm ở các không điểm $\pm i$ của $1 + t^2$, bên ngoài đường thẳng thực. N5 giải thích điều này bằng các hàm biến phức.
:::

## Tính các hệ số

Hệ thức truy hồi @eq:frob-recurrence là một chương trình. Nó cần khoảng $k$ phép toán cho hệ số $a_{k+2}$, nên $n$ hệ số tốn khoảng $n^2$ phép toán.

::: algorithm alg:frob-recurrence (Các hệ số của một nghiệm chuỗi)
1. đầu vào: các hệ số $p_0, p_1, \dots$ và $q_0, q_1, \dots$, các giá trị $a_0 = y(0)$ và $a_1 = y'(0)$, số hệ số $n$
2. với $k = 0, 1, \dots, n - 3$: đặt $s = \sum_{j=0}^{k} \big( (j + 1) a_{j+1} p_{k-j} + a_j q_{k-j} \big)$ và $a_{k+2} = -s / \big( (k + 2)(k + 1) \big)$
3. trả về $a_0, \dots, a_{n-1}$
:::

Hàm `Recurrence` của gói `series`, trong `examples/N4/series/series.go`, cài đặt vòng lặp:

```go file=examples/N4/series/series.go region=recurrence
for k := 0; k+2 < n; k++ {
    s := 0.0
    for j := 0; j <= k; j++ {
        s += float64(j+1)*a[j+1]*coef(p, k-j) + a[j]*coef(q, k-j)
    }
    a[k+2] = -s / float64((k+2)*(k+1))
}
```

Với phương trình Airy, $p = 0$ và $q = -t$. Với $60$ hệ số và các giá trị ban đầu của $\mathrm{Ai}$ từ @ex:foe-airy, các bài kiểm thử của gói tìm được $\mathrm{Ai}(1) = 0.135292416312881$ và $\mathrm{Ai}(-2) = 0.227407428201686$, với mọi chữ số đều đúng. Một chuỗi hội tụ với mọi $t$ vẫn cần nhiều số hạng hơn khi $|t|$ lớn hơn. @fig:frob-partial-sums so sánh các tổng riêng với nghiệm tính bằng phương pháp Runge-Kutta.

::: figure fig:frob-partial-sums {fig=n4-frob-partial-sums width=0.9}
Các tổng riêng của chuỗi của $\mathrm{Ai}$ tới bậc $6$, $12$ và $24$ (nét mảnh, chấm, đứt), so với $\mathrm{Ai}$ tính bằng phương pháp Runge-Kutta (nét liền), với $-8 \le t \le 3$. Mỗi tổng riêng gần $\mathrm{Ai}$ ở gần $0$ và rời khỏi nó ở một khoảng cách tăng theo bậc. Các tổng riêng bậc $6$, $12$ và $24$ cách $\mathrm{Ai}$ không quá $0.02$ cho tới khoảng $t = -1.7$, $-2.8$ và $-4.5$.
:::

Khi $|t|$ lớn, các số hạng của chuỗi lúc đầu tăng rồi sau đó giảm, và chúng đổi dấu xen kẽ khi $t < 0$. Một tổng của các số hạng lớn cho một kết quả nhỏ sẽ mất chữ số trong số học dấu phẩy động. Vậy chuỗi tốt ở gần $0$, và ở xa thì các phương pháp khác thay thế: tích phân số phương trình, hoặc các dạng tiệm cận của @sec:frob-hermite-airy.

::: check chk:frob-ordinary
1. Tìm các điểm kỳ dị của $t(1 - t) y'' + (1 - 2t) y' + y = 0$.
2. Dùng @eq:frob-recurrence để tìm $a_2$, $a_3$ và $a_4$ cho $y'' + t y' + y = 0$, và so sánh với $e^{-t^2/2}$.
3. @thm:frob-analytic đảm bảo bán kính nào cho các nghiệm của $(4 - t^2) y'' + y = 0$ tại $0$?
:::
