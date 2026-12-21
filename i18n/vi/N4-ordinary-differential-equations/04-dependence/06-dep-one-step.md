---
title: Sai số của một phương pháp một bước
source: content/N4-ordinary-differential-equations/04-dependence/06-dep-one-step.md
source_hash: "35d26605"
translator: agent
reviewed_by: ""
---

Một phương pháp số thay phương trình bằng một quy tắc đi từ một điểm của lưới tới điểm tiếp theo. Ở mỗi bước nó mắc một sai số nhỏ, gọi là sai số địa phương. Sau đó phương trình mang sai số này tới cuối khoảng, nơi nó có thể đã tăng lên hoặc giảm đi. Một dạng rời rạc của bất đẳng thức Grönwall chặn sai số toàn cục ở cuối khoảng. Mục này chứng minh chặn đó và kiểm tra nó bằng một chương trình.

## Phương pháp một bước

Cho $\mathbf{f}$ liên tục trên $[t_0, T] \times \mathbb{R}^n$, cho $N$ là số bước, $h = (T - t_0)/N$ và $t_k = t_0 + kh$. Phương pháp Euler, phương pháp Heun và phương pháp Runge-Kutta cổ điển của @alg:foe-rk4 đều có dạng
$$ \mathbf{y}_{k+1} = \mathbf{y}_k + h \, \boldsymbol{\Phi}(t_k, \mathbf{y}_k, h) , \qquad k = 0, 1, \dots, N - 1 , $$ {#eq:dep-one-step}
với một hàm $\boldsymbol{\Phi}$ mà phương pháp tính từ các giá trị của $\mathbf{f}$. Với phương pháp Euler, $\boldsymbol{\Phi}(t, \mathbf{y}, h) = \mathbf{f}(t, \mathbf{y})$. Với phương pháp Heun
$$ \boldsymbol{\Phi}(t, \mathbf{y}, h) = \tfrac12 \big( \mathbf{f}(t, \mathbf{y}) + \mathbf{f}\big(t + h, \mathbf{y} + h \mathbf{f}(t, \mathbf{y})\big) \big) . $$
Với phương pháp Runge-Kutta cổ điển, $\boldsymbol{\Phi} = \tfrac16(\mathbf{s}_1 + 2\mathbf{s}_2 + 2\mathbf{s}_3 + \mathbf{s}_4)$ với bốn hệ số góc của @alg:foe-rk4. Giá trị mới chỉ phụ thuộc vào giá trị cuối cùng, vì thế các phương pháp như vậy được gọi là phương pháp một bước.

::: definition def:dep-increment (Hàm số gia)
Một hàm $\boldsymbol{\Phi}$ như trong @eq:dep-one-step là hàm số gia của phương pháp. Nó thỏa một điều kiện Lipschitz với hằng số $\Lambda$ nếu
$$ \lVert \boldsymbol{\Phi}(t, \mathbf{u}, h) - \boldsymbol{\Phi}(t, \mathbf{v}, h) \rVert \le \Lambda \lVert \mathbf{u} - \mathbf{v} \rVert $$
với mọi $t \in [t_0, T]$, mọi $\mathbf{u}, \mathbf{v} \in \mathbb{R}^n$ và mọi $h \in (0, h_0]$.
:::

::: lean def:dep-increment
:::

Khi $\mathbf{f}$ thỏa một điều kiện Lipschitz với hằng số $L$, hàm số gia của mỗi phương pháp trong ba phương pháp trên cũng vậy. Với phương pháp Euler, $\Lambda = L$. Với phương pháp Heun, bất đẳng thức tam giác cho
$$ \lVert \boldsymbol{\Phi}(t, \mathbf{u}, h) - \boldsymbol{\Phi}(t, \mathbf{v}, h) \rVert \le \tfrac12 L \lVert \mathbf{u} - \mathbf{v} \rVert + \tfrac12 L \big( \lVert \mathbf{u} - \mathbf{v} \rVert + hL \lVert \mathbf{u} - \mathbf{v} \rVert \big) , $$
nên $\Lambda = L(1 + \tfrac12 hL)$. Cách đếm tương tự cho bốn hệ số góc của phương pháp Runge-Kutta cho $\Lambda = L\big(1 + \tfrac12 hL + \tfrac16 h^2L^2 + \tfrac1{24} h^3L^3\big)$ (@exr:dep-rk4-lipschitz). Với $hL \le 1$ cả hai đều nhỏ hơn $2L$.

## Sai số địa phương và cấp

Cho $\mathbf{x}$ là nghiệm chính xác trên $[t_0, T]$. Sai số địa phương đo một bước của phương pháp bám theo nghiệm chính xác tốt đến đâu, khi bước đó xuất phát trên nghiệm.

::: definition def:dep-order (Sai số địa phương và cấp)
Sai số địa phương của phương pháp tại thời điểm $t$ với bước $h$ là
$$ \boldsymbol{\tau}(t, h) = \mathbf{x}(t + h) - \mathbf{x}(t) - h \, \boldsymbol{\Phi}\big(t, \mathbf{x}(t), h\big) . $$ {#eq:dep-local-error}
Phương pháp có cấp $p$ nếu với mỗi $\mathbf{f}$ thuộc lớp $C^p$ có các số $C$ và $h_0 > 0$ sao cho $\lVert \boldsymbol{\tau}(t, h) \rVert \le C h^{p+1}$ với mọi $t \in [t_0, T - h]$ và $h \in (0, h_0]$.
:::

::: lean def:dep-order
:::

Số mũ là $p + 1$ chứ không phải $p$. Một phương pháp thực hiện $N = (T - t_0)/h$ bước, và $N$ sai số địa phương cỡ $h^{p+1}$ cộng lại thành một sai số cỡ $h^p$. Định lý dưới đây làm cho cách đếm này chính xác.

Cấp đến từ định lý Taylor. Với phương pháp Euler,
$$ \boldsymbol{\tau}(t, h) = \mathbf{x}(t + h) - \mathbf{x}(t) - h \mathbf{x}'(t) , $$
và đa thức Taylor bậc $1$ của mỗi tọa độ cho $\lVert \boldsymbol{\tau}(t, h) \rVert_\infty \le \tfrac12 h^2 \max \lVert \mathbf{x}'' \rVert_\infty$. Vậy phương pháp Euler có cấp $1$. Với phương pháp Heun ta cần hai đạo hàm của nghiệm. Với $\mathbf{f}$ thuộc lớp $C^2$, quy tắc dây chuyền cho
$$ \mathbf{x}'' = \partial_t \mathbf{f}(t, \mathbf{x}) + D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}) \, \mathbf{f}(t, \mathbf{x}) , $$
và do đó $\mathbf{x}(t + h) = \mathbf{x} + h \mathbf{f} + \tfrac12 h^2 (\partial_t \mathbf{f} + D_{\mathbf{x}} \mathbf{f} \, \mathbf{f}) + O(h^3)$, với mọi số hạng lấy tại $(t, \mathbf{x}(t))$. Hệ số góc thứ hai của phương pháp Heun là
$$ \mathbf{f}\big(t + h, \mathbf{x} + h\mathbf{f}\big) = \mathbf{f} + h \, \partial_t \mathbf{f} + h \, D_{\mathbf{x}} \mathbf{f} \, \mathbf{f} + O(h^2) , $$
nên $h \boldsymbol{\Phi} = h \mathbf{f} + \tfrac12 h^2 (\partial_t \mathbf{f} + D_{\mathbf{x}} \mathbf{f} \, \mathbf{f}) + O(h^3)$. Các số hạng tới $h^2$ triệt tiêu trong @eq:dep-local-error, và phương pháp Heun có cấp $2$.

Với cấp $4$ khai triển có nhiều số hạng hơn nhiều. Một phương pháp với $s$ hệ số góc
$$ \mathbf{s}_i = \mathbf{f}\Big( t + c_i h, \; \mathbf{y} + h \sum_{j < i} a_{ij} \mathbf{s}_j \Big) , \qquad \boldsymbol{\Phi} = \sum_{i = 1}^{s} b_i \mathbf{s}_i $$
được mô tả bởi các số $a_{ij}$, $b_i$ và $c_i$, với $c_i = \sum_j a_{ij}$. Butcher tìm ra một cách liệt kê các điều kiện trên các số này cho mỗi cấp, với một điều kiện cho mỗi cây có gốc. Với cấp $4$ có tám cây và tám điều kiện [@hairer1993, Section II.2].

::: proposition prop:dep-rk4-order (Phương pháp cổ điển có cấp 4)
Một phương pháp với $c_i = \sum_j a_{ij}$ có cấp $4$ khi
$$ \begin{aligned} & \textstyle\sum_i b_i = 1 , && \textstyle\sum_i b_i c_i = \frac12 , && \textstyle\sum_i b_i c_i^2 = \frac13 , && \textstyle\sum_{i,j} b_i a_{ij} c_j = \frac16 , \\ & \textstyle\sum_i b_i c_i^3 = \frac14 , && \textstyle\sum_{i,j} b_i c_i a_{ij} c_j = \frac18 , && \textstyle\sum_{i,j} b_i a_{ij} c_j^2 = \frac1{12} , && \textstyle\sum_{i,j,k} b_i a_{ij} a_{jk} c_k = \frac1{24} . \end{aligned} $$
Phương pháp Runge-Kutta cổ điển thỏa các điều kiện này, nên nó có cấp $4$.
:::

::: proof
Việc tám điều kiện cho cấp $4$ là định lý của Butcher trong [@hairer1993, Section II.2], và ta không chứng minh nó ở đây. Với phương pháp cổ điển, $b = (\tfrac16, \tfrac13, \tfrac13, \tfrac16)$, $c = (0, \tfrac12, \tfrac12, 1)$, và các $a_{ij}$ khác không duy nhất là $a_{21} = a_{32} = \tfrac12$ và $a_{43} = 1$. Khi đó $\sum b_i c_i = \tfrac16 + \tfrac16 + \tfrac16 = \tfrac12$, $\sum b_i a_{ij} c_j = b_3 a_{32} c_2 + b_4 a_{43} c_3 = \tfrac16$, và tổng cuối cùng chỉ có một số hạng $b_4 a_{43} a_{32} c_2 = \tfrac1{24}$. Năm tổng còn lại được kiểm tra theo cùng cách.
:::

Bốn điều kiện đầu là các điều kiện cho cấp $3$, và hai điều kiện đầu là các điều kiện cho cấp $2$. Với phương trình vô hướng $y' = \lambda y$ phương pháp cho $y_{k+1} = R(h\lambda) y_k$ với $R(z) = 1 + z + \tfrac12 z^2 + \tfrac16 z^3 + \tfrac1{24} z^4$, đa thức Taylor bậc $4$ của $e^z$. Điều này phù hợp với cấp, nhưng không chứng minh nó, vì một phương trình tuyến tính không thấy hết các điều kiện.

## Một bất đẳng thức Grönwall rời rạc

Sai số của một phương pháp thỏa một bất đẳng thức từ bước này sang bước kế tiếp. Đó là dạng rời rạc của giả thiết trong @cor:dep-gronwall-affine.

::: proposition prop:dep-discrete-gronwall (Bất đẳng thức Grönwall cho dãy số)
Cho $e_0, e_1, \dots$ là các số với $e_{k+1} \le (1 + a) e_k + b$ với mọi $k$, trong đó $a > 0$ và $b \ge 0$. Khi đó
$$ e_k \le e^{ka} e_0 + \frac{b}{a} \big( e^{ka} - 1 \big) \qquad \text{khi } e_0 \ge 0 . $$ {#eq:dep-discrete-gronwall}
:::

::: proof
Quy nạp theo $k$,
$$ e_k \le (1 + a)^k e_0 + b \big( 1 + (1 + a) + \dots + (1 + a)^{k-1} \big) = (1 + a)^k e_0 + \frac{b}{a} \big( (1 + a)^k - 1 \big) . $$
Thật vậy, bước từ $k$ sang $k + 1$ nhân chặn này với $1 + a$ và cộng thêm $b$, điều đó cho chặn với $k + 1$. Vì $1 + a \le e^a$ nên $(1 + a)^k \le e^{ka}$, và vế phải tăng khi $(1 + a)^k$ tăng.
:::

::: lean prop:dep-discrete-gronwall
:::

Chặn này có cùng dạng với @eq:dep-gronwall-affine, với $ka$ thay cho $L(t - a)$. Phiên bản liên tục suy ra từ phiên bản rời rạc bằng một giới hạn, và phiên bản rời rạc là công cụ cho các phương pháp số.

## Sai số toàn cục

::: theorem thm:dep-global-error (Sai số toàn cục của một phương pháp một bước)
Cho phương pháp @eq:dep-one-step có một hàm số gia với hằng số Lipschitz $\Lambda$ và một sai số địa phương với $\lVert \boldsymbol{\tau}(t, h) \rVert \le C h^{p+1}$ dọc theo nghiệm $\mathbf{x}$. Khi đó với $h \le h_0$ và mọi $k \le N$
$$ \lVert \mathbf{y}_k - \mathbf{x}(t_k) \rVert \le e^{\Lambda(t_k - t_0)} \lVert \mathbf{y}_0 - \mathbf{x}(t_0) \rVert + \frac{C h^p}{\Lambda} \big( e^{\Lambda (t_k - t_0)} - 1 \big) . $$ {#eq:dep-global-error}
:::

::: proof
Đặt $e_k = \lVert \mathbf{y}_k - \mathbf{x}(t_k) \rVert$. Theo @eq:dep-local-error, $\mathbf{x}(t_{k+1}) = \mathbf{x}(t_k) + h \boldsymbol{\Phi}(t_k, \mathbf{x}(t_k), h) + \boldsymbol{\tau}(t_k, h)$. Lấy @eq:dep-one-step trừ đi đẳng thức này:
$$ \mathbf{y}_{k+1} - \mathbf{x}(t_{k+1}) = \mathbf{y}_k - \mathbf{x}(t_k) + h \big( \boldsymbol{\Phi}(t_k, \mathbf{y}_k, h) - \boldsymbol{\Phi}(t_k, \mathbf{x}(t_k), h) \big) - \boldsymbol{\tau}(t_k, h) . $$
Vậy $e_{k+1} \le (1 + h\Lambda) e_k + C h^{p+1}$. @prop:dep-discrete-gronwall với $a = h\Lambda$ và $b = Ch^{p+1}$ cho @eq:dep-global-error, vì $b/a = Ch^p/\Lambda$ và $ka = \Lambda(t_k - t_0)$.
:::

::: lean thm:dep-global-error
:::

Với một điểm xuất phát chính xác, một phương pháp cấp $p$ có sai số toàn cục không quá một hằng số nhân $h^p$ trên một khoảng cố định. Chia đôi bước sẽ chia sai số cho khoảng $2^p$. Hằng số chứa thừa số $e^{\Lambda (T - t_0)}$, như trong @thm:dep-continuous, và trên một khoảng dài nó có thể rất lớn. Định lý không nói gì về bước làm cho sai số nhỏ. Nó nói sai số giảm như thế nào khi bước giảm.

Điều kiện Lipschitz toàn cục quá mạnh với hầu hết các phương trình, nhưng chứng minh của @lem:dep-near bỏ được nó. Lấy một ống compact bán kính $r$ quanh đồ thị của $\mathbf{x}$ và một hằng số $\Lambda$ cho $\boldsymbol{\Phi}$ trên ống đó. Chừng nào các điểm $\mathbf{y}_k$ còn ở trong ống, chứng minh cho @eq:dep-global-error, và với $h$ nhỏ chặn này nhỏ hơn $r$, nên theo quy nạp mọi điểm ở lại trong ống.

@fig:dep-local-global minh họa chứng minh cho phương pháp Euler trên $y' = y$, với một bước lớn đến mức có thể nhìn thấy các sai số. Qua mỗi điểm $(t_k, y_k)$ có một nghiệm chính xác. Sai số địa phương của bước tiếp theo là khoảng cách giữa nghiệm này và $y_{k+1}$. Phương trình mang mỗi khoảng cách tới cuối khoảng, dọc theo các nghiệm chính xác, và nhân nó với $e^{T - t_{k+1}}$. Ở cuối khoảng các khoảng cách đã được mang tới nằm cạnh nhau, và chúng cộng lại thành sai số toàn cục. Hairer, Nørsett và Wanner gọi hình này là chiếc quạt của Lady Windermere [@hairer1993].

::: figure fig:dep-local-global {fig=n4-dep-local-global width=0.55}
Phương pháp Euler với $h = 0.5$ cho $y' = y$, $y(0) = 1$ trên $[0, 2]$ cho $y_k = 1.5^k$ (các chấm). Các đường cong nét đứt là các nghiệm chính xác qua các điểm $(t_k, y_k)$. Mỗi đoạn ngắn có màu là sai số địa phương của một bước. Phương trình mang nó tới $t = 2$, nơi nó trở thành khoảng cách giữa hai đường cong nét đứt cạnh nhau. Bốn khoảng cách cộng lại thành sai số toàn cục $e^2 - 1.5^4 \approx 2.33$.
:::

## Đo cấp

Một chương trình có thể đo cấp mà không cần nghiệm chính xác. Cho $\mathbf{y}^{(n)}$ là giá trị tại $T$ sau $n$ bước. Nếu sai số xử sự như $\mathbf{C} h^p$ với một vectơ hằng $\mathbf{C}$ thì $\mathbf{y}^{(n)} - \mathbf{y}^{(2n)} \approx \mathbf{C} h^p (1 - 2^{-p})$ và $\mathbf{y}^{(2n)} - \mathbf{y}^{(4n)} \approx \mathbf{C} (h/2)^p (1 - 2^{-p})$. Tỉ số của hai hiệu này xấp xỉ $2^p$.

::: algorithm alg:dep-order (Đo cấp)
1. đầu vào: một phương pháp một bước, trường $\mathbf{f}$, khoảng $[t_0, T]$, giá trị $\mathbf{y}_0$ và một số $n$
2. với $m = n, 2n, 4n$: chạy phương pháp với $m$ bước và giữ giá trị cuối $\mathbf{y}^{(m)}$
3. đặt $d_1 = \lVert \mathbf{y}^{(n)} - \mathbf{y}^{(2n)} \rVert_\infty$ và $d_2 = \lVert \mathbf{y}^{(2n)} - \mathbf{y}^{(4n)} \rVert_\infty$
4. trả về $\log_2 (d_1 / d_2)$
:::

Hàm `Order` của gói `rk` là thuật toán này. Nó dùng `Solve` từ Chương 1 cho bước 2.

```go file=examples/N4/rk/adaptive.go region=order
end := func(k int) []float64 {
    _, ys := Solve(m, f, t0, t1, y0, k)
    return ys[k]
}
y1, y2, y4 := end(n), end(2*n), end(4*n)
d1, d2 := 0.0, 0.0
for i := range y1 {
    d1 = math.Max(d1, math.Abs(y1[i]-y2[i]))
    d2 = math.Max(d2, math.Abs(y2[i]-y4[i]))
}
return math.Log2(d1 / d2)
```

Với lò xo $x' = v$, $v' = -x$ trên $[0, 2]$ với $(x, v)(0) = (1, 0)$ chương trình cho các số sau. Phương pháp thứ tư là phương pháp cấp $5$ bên trong bộ giải của @sec:dep-step-control.

| $n$ | Euler | Heun | Runge-Kutta | cấp 5 |
| --- | --- | --- | --- | --- |
| 10 | 1.134 | 2.039 | 4.038 | 5.058 |
| 20 | 1.078 | 2.024 | 4.024 | 5.043 |
| 40 | 1.041 | 2.013 | 4.013 | 5.025 |
| 80 | 1.021 | 2.007 | 4.007 | 5.019 |

Các cấp đo được dần tới $1$, $2$, $4$ và $5$ khi $n$ tăng. Với $n$ nhỏ, số hạng tiếp theo của sai số, cỡ $h^{p+1}$, vẫn còn đáng kể. Một cấp đo được không ổn định gần một số nguyên là dấu hiệu của một lỗi trong chương trình, hoặc của một trường không đủ trơn.

@fig:dep-order so sánh ba phương pháp của Chương 1 theo chi phí của chúng. Khối lượng tính toán của một phương pháp là số lần tính $\mathbf{f}$: một lần mỗi bước với phương pháp Euler, hai lần với phương pháp Heun và bốn lần với phương pháp Runge-Kutta. Trên thang lôgarit, sai số theo khối lượng tính toán là một đường thẳng có hệ số góc $-p$. Với con lắc trên $[0, 10]$, phương pháp Runge-Kutta với $1600$ lần tính chính xác hơn phương pháp Euler với $6400$ lần tính, hơn $10^5$ lần. Một phương pháp cấp cao tốn nhiều hơn cho mỗi bước nhưng tốn ít hơn cho một độ chính xác cho trước, chừng nào nghiệm còn trơn.

::: figure fig:dep-order {fig=n4-dep-order width=0.8}
Sai số tại $t = 10$ với con lắc $x' = v$, $v' = -\sin x$, $(x, v)(0) = (1, 0)$, theo số lần tính trường, cả hai trên thang lôgarit. Các lần chạy dùng $n = 100, 200, \dots, 6400$ bước. Các đường của phương pháp Euler, phương pháp Heun và phương pháp Runge-Kutta có hệ số góc $-1$, $-2$ và $-4$.
:::

::: check chk:dep-one-step
1. Một phương pháp có sai số địa phương $Ch^3$. Cấp của nó là bao nhiêu, và sai số toàn cục của nó thay đổi thế nào khi $h$ được chia cho $10$?
2. Với phương pháp Euler trên $y' = -2y$, $y(0) = 1$, trên $[0, 1]$ ta có thể lấy $\Lambda = 2$, và $|y''| \le 4$ cho $C = 2$. Hãy chặn sai số toàn cục tại $t = 1$.
3. Tại sao một chương trình có thể đo cấp của một phương pháp mà không cần biết nghiệm chính xác?
:::
