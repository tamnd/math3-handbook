---
title: "Phương pháp Nesterov"
source: content/C4-optimization/07-acceleration/03-nest-method.md
source_hash: "dc482a8b"
translator: agent
reviewed_by: ""
---

Quả cầu nặng của @sec:nest-heavy-ball có thể thất bại trên các hàm lồi mạnh không phải là hàm bậc hai (@prop:nest-heavy-ball-fails). Năm 1983 Nesterov thay đổi hai điều [@nesterov1983]. Ông lấy gradient tại điểm mà động lượng đưa tới, và ông cho động lượng tăng theo một dãy cố định. Kết quả hội tụ với mọi hàm lồi L-trơn, với tốc độ $1/k^2$ của cận dưới @thm:nest-lower-convex. Trong mục này $f$ lồi và L-trơn với một điểm cực tiểu $x^*$, và $f^* = f(x^*)$.

## Phương pháp

::: definition def:nest-accelerated (Phương pháp gradient tăng tốc)
Cho $f$ lồi và L-trơn, và cho $x_0 \in \mathbb{R}^n$. **Phương pháp gradient tăng tốc** bắt đầu từ $y_0 = x_0$ và $t_0 = 1$, và với $k = 0, 1, 2, \dots$ đặt
$$ x_{k+1} = y_k - \frac1L \nabla f(y_k), \qquad t_{k+1} = \frac{1 + \sqrt{1 + 4 t_k^2}}{2}, \qquad y_{k+1} = x_{k+1} + \frac{t_k - 1}{t_{k+1}} \big( x_{k+1} - x_k \big) . $$ {#eq:nest-agd}
:::

::: lean def:nest-accelerated
:::

Phương pháp này còn được gọi là phương pháp Nesterov. Ta dùng dạng của Beck và Teboulle [@beck2009], những người dùng nó với một bước gần kề trong FISTA (Chương 10). Điểm $y_k$ là điểm ngoại suy. Số $m_k = (t_k - 1)/t_{k+1}$ là [[momentum-coefficient|động lượng]] của bước $k$.

Quả cầu nặng @eq:nest-heavy-ball lấy gradient tại $x_k$. Phương pháp Nesterov trước hết di chuyển theo động lượng tới $y_k = x_k + m_{k-1}(x_k - x_{k-1})$ rồi sửa bước di chuyển đó bằng gradient tại đó. Nếu động lượng mang điểm lặp đi quá xa lên một vách của thung lũng, gradient tại $y_k$ thấy vách đó và đẩy ngược lại.

Bằng quy nạp, $y_k$ và $x_k$ nằm trong $x_0 + \operatorname{span}\{\nabla f(y_0), \dots, \nabla f(y_{k-1})\}$. Vậy phương pháp này là một [[first-order-method|phương pháp bậc nhất]] (@def:nest-first-order-model), và các cận dưới của @sec:nest-lower-bounds áp dụng cho nó.

## Dãy $t_k$

Vì $t_0 = 1$, động lượng đầu tiên là $m_0 = 0$, nên hai bước đầu tiên là các bước của phương pháp hạ gradient.

::: proposition prop:nest-t-sequence (Dãy của phương pháp Nesterov)
Các số $t_k$ của @eq:nest-agd thỏa mãn, với mỗi $k \ge 0$,
$$ t_{k+1}^2 - t_{k+1} = t_k^2 $$ {#eq:nest-t-identity}
và
$$ \frac{k + 2}{2} \le t_k \le k + 1 . $$ {#eq:nest-t-bounds}
:::

::: proof
Số $t_{k+1}$ là nghiệm lớn hơn của $s^2 - s - t_k^2 = 0$, vì các nghiệm là $(1 \pm \sqrt{1 + 4t_k^2})/2$. Đây là @eq:nest-t-identity.

Với các cận, dùng quy nạp. Chúng đúng với $t_0 = 1$. Vì $\sqrt{1 + 4t^2} \ge 2t$ với $t \ge 0$, ta có $t_{k+1} \ge (1 + 2t_k)/2 = t_k + \frac12$. Vì $\sqrt{1 + 4t^2} \le 1 + 2t$, ta có $t_{k+1} \le t_k + 1$. Cộng các bước này vào $t_0 = 1$.
:::

::: lean prop:nest-t-sequence
:::

Phép kiểm thử `TestTSequence` kiểm tra @eq:nest-t-identity với $k \le 1000$, và @exr:nest-lean-t-sequence chứng minh nó trong Lean. Với $t_k \approx (k + 2)/2$, động lượng là
$$ m_k = \frac{t_k - 1}{t_{k+1}} \approx \frac{k}{k + 3} = 1 - \frac{3}{k + 3} . $$
Số $3$ xuất hiện lại trong phương trình vi phân của @sec:nest-restart.

## Thuật toán

::: algorithm alg:nest-agd (Phương pháp Nesterov với dãy $t_k$) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và gradient của nó, hằng số $L$, một điểm xuất phát $x_0$ và một số bước $n$.
1. đặt $x = y = x_0$ và $t = 1$; ghi lại $f(x)$
2. với $k = 0, 1, \dots, n - 1$:
3. | đặt $g = \nabla f(y)$, $x^+ = y - g/L$ và $t^+ = (1 + \sqrt{1 + 4t^2})/2$
4. | đặt $y = x^+ + \frac{t - 1}{t^+} (x^+ - x)$, rồi $x = x^+$ và $t = t^+$
5. | ghi lại $f(x)$
6. trả về $x$ và bản ghi
:::

Hàm `AGD` trong `examples/C4/accel/` làm theo thuật toán này. Thân vòng lặp của nó là

```go file=examples/C4/accel/accel.go region=agd
tn := NextT(t)
m := (t - 1) / tn // the momentum coefficient
for i := range x {
    next := y[i] - g[i]/L // a gradient step from the extrapolated point
    y[i] = next + m*(next-x[i])
    x[i] = next
}
t = tn
```

## Tốc độ

::: theorem thm:nest-convex-rate (Tốc độ của phương pháp Nesterov) {lean="none: Mathlib không có tốc độ hội tụ cho các phương pháp tăng tốc"}
Cho $f$ lồi và L-trơn với một điểm cực tiểu $x^*$. Các điểm lặp của @eq:nest-agd thỏa mãn, với mỗi $k \ge 1$,
$$ f(x_k) - f^* \le \frac{2L \lVert x_0 - x^* \rVert^2}{(k + 1)^2} . $$ {#eq:nest-convex-rate}
:::

Cận dưới @thm:nest-lower-convex là $3L \lVert x_0 - x^* \rVert^2 / (32 (k + 1)^2)$, nhỏ hơn $64/3$ lần (một hệ số hằng). Vậy trong trường hợp xấu nhất không phương pháp bậc nhất nào vượt phương pháp Nesterov quá hệ số này. Phương pháp hạ gradient, với cận của @thm:gdes-convex-rate, cần khoảng bình phương số bước.

## Một hàm Lyapunov

Chứng minh của @thm:gdes-convex-rate dùng việc các giá trị $f(x_k)$ giảm, và ở đây chúng không phải lúc nào cũng giảm (@prop:nest-not-monotone). Một **hàm Lyapunov của một phương pháp** là một số $E_k$ tính từ các điểm lặp, không tăng từ bước này sang bước sau và chặn sai số. Nó đóng vai trò như năng lượng của một hệ có ma sát.

::: proposition prop:nest-lyapunov (Một năng lượng không tăng) {lean="none: Mathlib không có các cận năng lượng cho các phương pháp tăng tốc, và chứng minh là một chuỗi cận dài"}
Cho $f$ lồi và L-trơn với một điểm cực tiểu $x^*$, chạy @eq:nest-agd, và viết $v_k = f(x_k) - f^*$. Với $k \ge 1$ đặt
$$ u_k = t_{k-1} x_k - (t_{k-1} - 1) x_{k-1} - x^* , \qquad E_k = \frac2L t_{k-1}^2 v_k + \lVert u_k \rVert^2 . $$ {#eq:nest-energy}
Khi đó $E_{k+1} \le E_k$ với mỗi $k \ge 1$, và $E_1 \le \lVert x_0 - x^* \rVert^2$.
:::

Chứng minh có ba bước: một bất đẳng thức cơ bản cho một bước gradient, việc dùng nó đối với $x_k$ và đối với $x^*$ với các trọng số $t_k - 1$ và $1$, và một phép nhân với $t_k$. Ở bước cuối, đồng nhất thức @eq:nest-t-identity biến $t_k^2 - t_k$ thành $t_{k-1}^2$, và phần đại số khép lại. @exr:nest-convex-rate-proof viết ra các phần thường quy.

::: proof
Bước 1. Đặt $y^+ = y - \nabla f(y)/L$. Mức giảm đủ @eq:cvxf-sufficient-decrease và điều kiện bậc nhất @eq:cvxf-first-order tại $y$, với $\nabla f(y) = -L(y^+ - y)$, cho với mỗi $x$
$$ f(x) - f(y^+) \ge \frac L2 \lVert y^+ - y \rVert^2 + L \langle y^+ - y, y - x \rangle . $$ {#eq:nest-basic}

Bước 2. Cố định $k \ge 1$, và viết $s = t_k \ge 1$ và $d = x_{k+1} - y_k$. Áp dụng @eq:nest-basic với $y = y_k$, đối với $x = x_k$ với trọng số $s - 1$ và đối với $x = x^*$ với trọng số $1$. Tổng là
$$ (s - 1) v_k - s v_{k+1} \ge \frac{sL}{2} \lVert d \rVert^2 + L \langle d, s y_k - (s - 1) x_k - x^* \rangle . $$

Bước 3. Nhân với $s$. Ở vế trái $s(s - 1) = t_{k-1}^2$ theo @eq:nest-t-identity. Ở vế phải đặt $a = s d$ và $b = s y_k - (s - 1) x_k - x^*$, để vế phải là $\frac L2 (\lVert a + b \rVert^2 - \lVert b \rVert^2)$. Phép cập nhật $y_k$ trong @eq:nest-agd cho $b = u_k$ và $a + b = u_{k+1}$. Nhân với $2/L$:
$$ \frac2L t_{k-1}^2 v_k - \frac2L t_k^2 v_{k+1} \ge \lVert u_{k+1} \rVert^2 - \lVert u_k \rVert^2 , $$
nghĩa là $E_{k+1} \le E_k$. Với $E_1$, áp dụng @eq:nest-basic với $y = x_0$ và $x = x^*$, rồi biến đổi về bình phương đủ theo cùng cách.
:::

Beck và Teboulle bắt đầu tại $t_1 = 1$ [@beck2009, Lemma 4.1], nên $t_k$ của họ là $t_{k-1}$ của chúng ta.

::: proof (Chứng minh @thm:nest-convex-rate)
Theo @prop:nest-lyapunov, $\frac2L t_{k-1}^2 v_k \le E_k \le E_1 \le \lVert x_0 - x^* \rVert^2$. Theo @eq:nest-t-bounds, $t_{k-1} \ge (k + 1)/2$, nên $t_{k-1}^2 \ge (k + 1)^2/4$. Do đó
$$ f(x_k) - f^* = v_k \le \frac{L \lVert x_0 - x^* \rVert^2}{2 t_{k-1}^2} \le \frac{2L \lVert x_0 - x^* \rVert^2}{(k + 1)^2} . $$
:::

## Phương pháp không đơn điệu

::: proposition prop:nest-not-monotone (Các giá trị có thể tăng) {lean="none: ví dụ cần các cận cho các căn bậc hai lồng nhau trong các bước lặp, điều dài để kiểm tra trong Lean"}
Phương pháp Nesterov không phải là một phương pháp giảm: có các hàm lồi L-trơn và các điểm xuất phát với $f(x_{k+1}) > f(x_k)$ với một $k$ nào đó. Ví dụ, cho $f(x) = \frac12 x^2$ trên $\mathbb{R}$, lấy $L = 2$ và $x_0 = 1$. Khi đó $f(x_5) > f(x_4)$.
:::

::: proof
Hàm này L-trơn với $L = 2$, vì $f'' = 1 \le 2$. Bước là $x_{k+1} = y_k - y_k/2 = y_k/2$. Từ $t_1 = (1 + \sqrt5)/2$, $t_2 \approx 2.1935$, $t_3 \approx 2.7498$ và $t_4 \approx 3.2949$ các động lượng là $m_0 = 0$, $m_1 \approx 0.2818$, $m_2 \approx 0.4340$ và $m_3 \approx 0.5311$. Các điểm lặp là:

- $x_1 = 0.5$ và $y_1 = x_1$, vì $m_0 = 0$;
- $x_2 = 0.25$ và $y_2 = 0.25 - 0.2818 \cdot 0.25 \approx 0.1796$;
- $x_3 \approx 0.0898$ và $y_3 \approx 0.0898 - 0.4340 \cdot 0.1602 \approx 0.0202$;
- $x_4 \approx 0.0101$ và $y_4 \approx 0.0101 - 0.5311 \cdot 0.0797 \approx -0.0322$;
- $x_5 \approx -0.0161$.

Vậy $\lvert x_5 \rvert > \lvert x_4 \rvert$ và $f(x_5) \approx 1.3 \cdot 10^{-4} > f(x_4) \approx 5.1 \cdot 10^{-5}$. Động lượng đã mang $y_4$ vượt qua điểm cực tiểu.
:::

Trong $E_k$, một lần tăng của khoảng cách giá trị được bù bằng một lần giảm của $\lVert u_k \rVert^2$. Trên thung lũng $\frac12 (x^2 + 100 y^2)$ các lần tăng là lớn (@fig:nest-ripples). Phép kiểm thử `TestRateAndRestart` kiểm tra ở đó rằng $f$ tăng tại một số bước và rằng @eq:nest-convex-rate đúng với $k \le 300$. @sec:nest-restart dùng các lần tăng để khởi động lại phương pháp.

## Hai tốc độ trên một bài toán

Để cho thấy độ dốc của hai cận, một bài toán cần có độ cong ở mọi thang, như @eq:gdes-octaves trong Chương 6. @fig:nest-rates dùng
$$ f(x) = \frac12 \sum_{i=1}^{N} \frac{1}{i^2} \Big( x_i - \frac{1}{\sqrt{i}} \Big)^2 \qquad \text{on } \mathbb{R}^N, \ N = 20000 , $$ {#eq:nest-scales}
với $L = 1$, $f^* = 0$ và $\lVert x_0 - x^* \rVert^2 = \sum_{i \le N} 1/i \approx 10.48$ từ $x_0 = 0$. Giữa $k = 100$ và $k = 1000$, độ dốc của $\log f(x_k)$ theo $\log k$ là khoảng $-1.00$ với phương pháp hạ gradient và $-1.95$ với phương pháp Nesterov. Tại $k = 1000$ các khoảng cách giá trị là $1.25 \cdot 10^{-4}$ và $9.6 \cdot 10^{-7}$.

::: figure fig:nest-rates {fig=c4-nest-rates width=0.85}
Phương pháp hạ gradient với bước $1/L$ và phương pháp Nesterov @eq:nest-agd trên @eq:nest-scales xuất phát từ $0$, trên các trục lôgarit. Các đường nét đứt là các cận trên $L \lVert x_0 - x^* \rVert^2/(2k)$ và $2L \lVert x_0 - x^* \rVert^2/(k + 1)^2$, có độ dốc $-1$ và $-2$. Đường chấm chấm là cận dưới của @thm:nest-lower-convex. Nó đúng với hàm xấu nhất, không phải với hàm này, nên phương pháp Nesterov có thể cắt qua nó.
:::

::: check chk:nest-method
Cho $f(x, y) = \frac12 (x^2 + 4y^2)$ với $L = 4$, và bắt đầu @eq:nest-agd tại $x_0 = (1, 1)$. Tính $x_1$, $x_2$, $y_2$ và $x_3$, rồi so sánh $f(x_3)$ với cận @eq:nest-convex-rate và với $f$ tại điểm lặp thứ ba của phương pháp hạ gradient với bước $1/4$.
:::
