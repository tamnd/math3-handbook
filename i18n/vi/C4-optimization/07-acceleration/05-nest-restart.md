---
title: "Khởi động lại và cái giá của tăng tốc"
source: content/C4-optimization/07-acceleration/05-nest-restart.md
source_hash: "b995624e"
translator: agent
reviewed_by: ""
---

Trên một hàm lồi mạnh, tốc độ $1/k^2$ của @alg:nest-agd quá chậm, còn @alg:nest-agd-strong phải biết $\mu$. Một phép khởi động lại sửa được điều này. Sau đó mục này bàn về sai số trong gradient và về một phương trình vi phân.

## Gợn sóng

Trên một hàm lồi mạnh, $f(x_k)$ tăng lên hết lần này đến lần khác. @fig:nest-ripples chạy @alg:nest-agd trên thung lũng $\frac12 (x^2 + 100 y^2)$ từ $(1, 1)$ với $L = 100$. Bước đầu tiên đưa $y$ về không, nên lần chạy là một bài toán theo $x$ với $\lambda = \mu = 1$. Tọa độ $x_k$ đổi dấu sau $k = 36$, $68$, $100$ và $131$, và $f(x_k)$ có các cực tiểu địa phương tại $k = 37$, $69$, $100$, $132$ và $163$. Ta có $f(x_{100}) = 2.05 \cdot 10^{-8}$, nhưng $f(x_{200}) = 6.70 \cdot 10^{-6}$ và $f(x_{300}) = 2.13 \cdot 10^{-6}$.

::: figure fig:nest-ripples {fig=c4-nest-ripples width=0.85}
Phương pháp Nesterov @alg:nest-agd trên $\frac12 (x^2 + 100 y^2)$ từ $(1, 1)$, trong 300 bước, trên thang lôgarit. Các giá trị $f(x_k)$ giảm tới $2 \cdot 10^{-8}$ gần $k = 100$ rồi lại tăng lên trên $10^{-6}$. Đường nét đứt là cận $400/(k + 1)^2$ của @thm:nest-convex-rate.
:::

Động lượng gây ra các gợn sóng. Trên một vectơ riêng với trị riêng $\lambda$, đặt $h = \lambda/L$. Với một động lượng hằng $m$, một bước tác động lên tọa độ $u_k$ theo
$$ u_{k+1} = (1 + m)(1 - h) u_k - m (1 - h) u_{k-1} . $$
Khi $m$ gần $1$, các nghiệm đặc trưng thỏa $z^2 - 2(1 - h) z + (1 - h) = 0$. Với $h$ nhỏ, chúng có môđun $\sqrt{1 - h}$ và argument $\theta \approx \sqrt{h}$, nên tọa độ đổi dấu sau mỗi $\pi/\theta$ bước. Với $\lambda = \mu$ con số này là $\pi \sqrt{\kappa} \approx 31.4$ bước, gần với các khoảng cách đo được $32$, $32$ và $31$. Động lượng của @alg:nest-agd tiến tới $1$, nên trên một hàm lồi mạnh nó luôn trở nên quá lớn ở cuối.

## Khởi động lại thích nghi

Một động lượng lớn có ích khi ở xa điểm cực tiểu và có hại khi ở gần nó, và việc $f$ tăng lên là một dấu hiệu của trường hợp thứ hai.

::: definition def:nest-restart (Khởi động lại thích nghi)
**Khởi động lại thích nghi** theo giá trị hàm là thay đổi sau đây của @alg:nest-agd, do O'Donoghue và Candès đưa ra [@odonoghue2015]. Nếu một bước cho $f(x_{k+1}) > f(x_k)$, phương pháp giữ $x_{k+1}$, đặt $t = 1$ và $y_{k+1} = x_{k+1}$, rồi tiếp tục.
:::

::: lean def:nest-restart
:::

::: algorithm alg:nest-restart (Phương pháp Nesterov với khởi động lại thích nghi) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và gradient của nó, hằng số $L$, một điểm xuất phát $x_0$ và một số bước $n$.
1. đặt $x = y = x_0$ và $t = 1$; ghi lại $f(x)$
2. với $k = 0, 1, \dots, n - 1$:
3. | đặt $x^+ = y - \nabla f(y)/L$
4. | nếu $f(x^+) > f(x)$: ghi nhận $k$ là một lần khởi động lại, đặt $t = 1$ và $y = x^+$
5. | ngược lại: đặt $t^+ = (1 + \sqrt{1 + 4t^2})/2$, $y = x^+ + \frac{t - 1}{t^+} (x^+ - x)$ và $t = t^+$
6. | đặt $x = x^+$; ghi lại $f(x)$
7. trả về $x$, bản ghi và các bước khởi động lại
:::

Hàm `Restart` trong `examples/C4/accel/` làm theo thuật toán. Sau bước gradient, nó chạy

```go file=examples/C4/accel/accel.go region=restart
if p.F(next) > tr.F[len(tr.F)-1] { // f went up: forget the momentum
    restarts = append(restarts, k)
    t = 1
    copy(y, next)
} else {
    tn := NextT(t)
    m := (t - 1) / tn
    for i := range y {
        y[i] = next[i] + m*(next[i]-x[i])
    }
    t = tn
}
```

@fig:nest-restart lặp lại lần chạy của @fig:nest-ripples với khởi động lại. Phương pháp khởi động lại sau $k = 37$, $75$, $113$, và cứ thế tới $265$, cứ 38 bước một lần, mỗi lần tại đáy của một gợn sóng. Nó đạt $f(x_{300}) = 5.1 \cdot 10^{-27}$, so với $2.1 \cdot 10^{-6}$ khi không khởi động lại (`TestRateAndRestart`). Lôgarit thập phân của $f$ giảm khoảng $0.086$ mỗi bước, gấp mười lần con số $0.0087$ của phương pháp hạ gradient.

::: figure fig:nest-restart {fig=c4-nest-restart width=0.85}
Lần chạy của @fig:nest-ripples với khởi động lại thích nghi @alg:nest-restart, trên thang lôgarit. Các điểm đánh dấu những bước ngay sau một lần khởi động lại. Các giá trị giảm theo hình bậc thang, gần một đường thẳng. Đường chấm chấm là lần chạy không khởi động lại.
:::

O'Donoghue và Candès cũng khởi động lại khi $\langle \nabla f(y_k), x_{k+1} - x_k \rangle > 0$. Phép thử này không cần giá trị nào của $f$.

## Khởi động lại cố định

O'Donoghue và Candès phân tích khởi động lại thích nghi trên các hàm bậc hai. Khởi động lại sau những khoảng cố định có một chứng minh ngắn cho tốc độ tuyến tính.

::: proposition prop:nest-restart-linear (Khởi động lại cố định) {lean="none: chứng minh cần tốc độ hội tụ của phương pháp tăng tốc, mà Mathlib không có"}
Cho $f$ là $\mu$-lồi mạnh và L-trơn với điểm cực tiểu $x^*$, và cho $K \ge 1$ với $K + 1 \ge \sqrt{8 \kappa}$. Chạy @alg:nest-agd trong $K$ bước từ $\hat x_0 = x_0$, và gọi điểm lặp cuối là $\hat x_1$. Khởi động lại từ $\hat x_1$ với $t = 1$ trong $K$ bước nữa, và cứ thế. Khi đó với mỗi $j \ge 0$
$$ f(\hat x_j) - f^* \le 2^{-j} \big( f(x_0) - f^* \big) . $$ {#eq:nest-restart-linear}
:::

::: proof
Một chu kỳ là một lần chạy @alg:nest-agd từ $\hat x_j$, nên @thm:nest-convex-rate với $k = K$ cho
$$ f(\hat x_{j+1}) - f^* \le \frac{2L \lVert \hat x_j - x^* \rVert^2}{(K + 1)^2} . $$
Vì $\nabla f(x^*) = 0$, cận @eq:cvxf-strong-lower tại $x^*$ cho $\lVert \hat x_j - x^* \rVert^2 \le \frac{2}{\mu} (f(\hat x_j) - f^*)$. Kết hợp lại,
$$ f(\hat x_{j+1}) - f^* \le \frac{4 \kappa}{(K + 1)^2} \big( f(\hat x_j) - f^* \big) \le \frac12 \big( f(\hat x_j) - f^* \big) , $$
vì $(K + 1)^2 \ge 8 \kappa$. Quy nạp theo $j$ cho @eq:nest-restart-linear.
:::

Vậy $\lceil \log_2 (1/\varepsilon) \rceil$ chu kỳ, mỗi chu kỳ khoảng $\sqrt{8 \kappa}$ bước, giảm khoảng cách giá trị đi một hệ số $\varepsilon$. Tổng cộng khoảng $4.1 \sqrt{\kappa} \log(1/\varepsilon)$ bước, cùng bậc với cận dưới @thm:nest-lower-strong. Giá trị $\mu$ chỉ tham gia vào việc chọn $K$: trên thung lũng $K = 28$, vì $\sqrt{800} \approx 28.3$, trong khi khởi động lại thích nghi tự tìm ra khoảng 38 bước của nó mà không cần $\mu$.

## Sai số trong gradient

Tăng tốc nhạy với sai số trong gradient hơn phương pháp hạ gradient. Giả sử các gradient chính xác tới một mức $\delta$ theo nghĩa của Devolder, Glineur và Nesterov [@devolder2014]. Khi đó sai số của phương pháp hạ gradient giữ ở bậc $\delta$, nhưng sai số của phương pháp nhanh có thể tăng như $k \delta$: động lượng mang các sai số cũ đi tiếp. Họ chỉ ra rằng mọi phương pháp bậc nhất có tốc độ $1/k^2$ với gradient chính xác đều tích lũy sai số theo cách này.

## Một phương trình vi phân

Khi bước tiến về $0$, phương pháp hạ gradient đi theo dòng gradient $X' = -\nabla f(X)$. Su, Boyd và Candès đã tìm ra giới hạn của phương pháp Nesterov [@su2016].

::: proposition prop:nest-ode (Phương trình vi phân của phương pháp Nesterov) {lean="none: giới hạn của các bước lặp về nghiệm của một phương trình vi phân không có trong Mathlib"}
Cho $f$ lồi và L-trơn với một điểm cực tiểu $x^*$. Chạy @alg:nest-agd với bước $s \le 1/L$ thay cho $1/L$. Khi $s \to 0$, các điểm lặp $x_k$ đi theo nghiệm $X(t)$, tại thời điểm $t = k \sqrt{s}$, của
$$ X'' + \frac{3}{t} X' + \nabla f(X) = 0 , \qquad X(0) = x_0 , \quad X'(0) = 0 . $$ {#eq:nest-ode}
Với mỗi $t > 0$,
$$ f(X(t)) - f^* \le \frac{2 \lVert x_0 - x^* \rVert^2}{t^2} . $$ {#eq:nest-ode-rate}
:::

Để thấy phương trình, viết $x_{k+1} - x_k = m_{k-1} (x_k - x_{k-1}) - s \nabla f(y_k)$ với $m_{k-1} \approx 1 - 3/k = 1 - 3\sqrt{s}/t$, đặt $x_k = X(k \sqrt{s})$, giữ các số hạng bậc $s$, rồi chia cho $s$. Ta được @eq:nest-ode. Vậy ma sát $3/t$ đến từ động lượng $1 - 3/(k + 3)$ của @sec:nest-method. Quả cầu nặng, với một động lượng hằng $1 - c \sqrt{s}$, có ma sát hằng $c$. Su, Boyd và Candès chứng minh sự hội tụ tới nghiệm; ta chỉ chứng minh tốc độ, bằng một hàm năng lượng.

::: proof (Chứng minh @eq:nest-ode-rate)
Đặt $V(t) = X + \frac{t}{2} X' - x^*$ và
$$ E(t) = t^2 \big( f(X(t)) - f^* \big) + 2 \lVert V(t) \rVert^2 . $$
Theo @eq:nest-ode, $V' = \frac32 X' + \frac{t}{2} X'' = -\frac{t}{2} \nabla f(X)$. Vậy
$$ E' = 2t (f(X) - f^*) + t^2 \langle \nabla f(X), X' \rangle - 2t \Big\langle X - x^* + \frac{t}{2} X', \nabla f(X) \Big\rangle = 2t \big( f(X) - f^* - \langle \nabla f(X), X - x^* \rangle \big) . $$
Theo tính lồi @eq:cvxf-first-order tại $X$ hướng về $x^*$, $E' \le 0$. Vì $X'(0) = 0$, $t^2 (f(X(t)) - f^*) \le E(t) \le E(0) = 2 \lVert x_0 - x^* \rVert^2$.
:::

Với $t = 2 t_{k-1} \sqrt{s}$ và $s = 1/L$, một nửa của $E$ là năng lượng @eq:nest-energy tới bậc chính, và tốc độ $1/t^2$ chính là tốc độ $L/k^2$ của @thm:nest-convex-rate.

::: check chk:nest-restart
Lấy $\kappa = 100$. @prop:nest-restart-linear chọn $K$ nào, và nó bảo đảm bao nhiêu bước để giảm $f - f^*$ đi một hệ số $10^{-6}$? So sánh với 84 bước của @alg:nest-agd-strong và 653 bước của phương pháp hạ gradient trên thung lũng.
:::
