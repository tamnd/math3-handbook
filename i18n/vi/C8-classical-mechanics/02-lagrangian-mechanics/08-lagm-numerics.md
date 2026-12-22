---
title: "Tính một hệ Lagrangian"
source: content/C8-classical-mechanics/02-lagrangian-mechanics/08-lagm-numerics.md
source_hash: "358f2585"
translator: agent
reviewed_by: ""
---

Con lắc có một công thức cho chuyển động của nó. Với con lắc kép ta tính toán, và năng lượng cho ta biết phép tính tốt đến đâu. Gói Go `examples/C8/lagrange` có mọi chương trình của mục này.

## Con lắc kép

Để dùng một phương pháp Runge-Kutta ta cần trường vectơ của @prop:lagm-second-order-field. Vậy ta giải @eq:lagm-double-equations để tìm các gia tốc bằng nghịch đảo của ma trận @eq:lagm-double-matrix.

::: algorithm alg:lagm-double-pendulum (Con lắc kép)
1. đầu vào: điểm xuất phát $y_0 = (\theta_1, \theta_2, v_1, v_2)$, bước $h > 0$ và số bước $N$
2. định nghĩa trường $Z(\theta_1, \theta_2, v_1, v_2)$ bằng các bước 3 đến 6:
3. $\quad$ đặt $s = \sin(\theta_1 - \theta_2)$ và $c = \cos(\theta_1 - \theta_2)$
4. $\quad$ đặt $r_1 = -sv_2^2 - 2\sin\theta_1$ và $r_2 = sv_1^2 - \sin\theta_2$
5. $\quad$ đặt $D = 2 - c^2$, $a_1 = (r_1 - cr_2)/D$ và $a_2 = (2r_2 - cr_1)/D$
6. $\quad$ trả về $(v_1, v_2, a_1, a_2)$
7. với $k = 0, \dots, N - 1$: tính $y_{k+1}$ từ $y_k$ bằng một bước của @alg:foe-rk4 cho $y' = Z(y)$
8. trả về $y_0, \dots, y_N$ và giá trị $\lvert E(y_k) - E(y_0)\rvert$ lớn nhất
:::

Ở đây $E = v_1^2 + \frac12v_2^2 + v_1v_2\cos(\theta_1 - \theta_2) - 2\cos\theta_1 - \cos\theta_2$ là năng lượng của @ex:lagm-natural-energy. Các bước 3 đến 6 là mã này, trong đó `y` giữ hai góc rồi đến hai vận tốc.

```go file=examples/C8/lagrange/lagrange.go region=double
s, c := math.Sincos(y[0] - y[1])
r1 := -s*y[3]*y[3] - 2*math.Sin(y[0])
r2 := s*y[2]*y[2] - math.Sin(y[1])
d := 2 - c*c
return State{y[2], y[3], (r1 - c*r2) / d, (2*r2 - c*r1) / d}
```

::: example ex:lagm-energy-error (Năng lượng kiểm tra bước)
Xuất phát từ trạng thái nghỉ tại $\theta_1 = 2.5$, $\theta_2 = 2$, như trong @fig:lagm-opening. Trên $0 \le t \le 10$ sai số lớn nhất của năng lượng là

| bước $h$ | $0.02$ | $0.01$ | $0.005$ |
| --- | --- | --- | --- |
| $\lvert E(t) - E(0)\rvert$ lớn nhất | $1.66 \times 10^{-5}$ | $1.11 \times 10^{-6}$ | $7.22 \times 10^{-8}$ |

Chia đôi bước làm sai số giảm $14.9$ lần và $15.4$ lần, gần với $2^4 = 16$. Đây là điều mà cấp $4$ của phương pháp dự đoán (@prop:dep-rk4-order). Một dấu sai trong trường sẽ để lại một sai số không giảm. @fig:lagm-energy-error cho thấy sai số theo thời gian.
:::

::: figure fig:lagm-energy-error {fig=c8-lagm-energy-error width=0.95}
Sai số năng lượng lớn nhất của con lắc kép cho đến thời điểm $t$, với ba bước của phương pháp Runge-Kutta, trên một thang các lũy thừa của mười. Mỗi lần chia đôi bước dời cả đường cong xuống một thừa số gần $16$.
:::

## Phần dư

Năng lượng là một số, và một đường cong sai có thể giữ nguyên nó. Phép kiểm tra thứ hai đặt đường cong được tính vào các phương trình Lagrange. Nó chỉ cần hàm $L$, và không cần phương trình nào lập bằng tay, nên nó cũng tìm ra các lỗi trong các phương trình.

::: algorithm alg:lagm-residual (Phần dư của các phương trình Lagrange)
1. đầu vào: một hàm $L(q, v)$, các điểm $q_0, \dots, q_N$ của một đường cong tại các thời điểm cách nhau một bước $h$, và một $\varepsilon > 0$ nhỏ
2. với $k = 0, \dots, N - 1$:
3. $\quad$ đặt $\bar{q}_k = \frac12(q_k + q_{k+1})$ và $v_k = (q_{k+1} - q_k)/h$
4. $\quad$ tính $P_k \approx \partial L/\partial v$ và $G_k \approx \partial L/\partial q$ tại $(\bar{q}_k, v_k)$ bằng các sai phân trung tâm với $\varepsilon$
5. $\quad$ nếu $k \ge 1$, đặt $r_k = (P_k - P_{k-1})/h - \frac12(G_k + G_{k-1})$
6. trả về phần tử $\lvert r_k^i\rvert$ lớn nhất của mọi $r_k$
:::

```go file=examples/C8/lagrange/lagrange.go region=residual
m, v := make([]float64, n), make([]float64, n)
for i := range m {
    m[i] = (q[k][i] + q[k+1][i]) / 2
    v[i] = (q[k+1][i] - q[k][i]) / h
}
now := append(partials(l, m, v, m, eps), partials(l, m, v, v, eps)...)
for i := 0; k > 0 && i < n; i++ {
    r := (now[n+i]-before[n+i])/h - (now[i]+before[i])/2
    worst = math.Max(worst, math.Abs(r))
}
before = now
```

Mọi sai phân và trung bình đều là trung tâm. Vậy với một đường cong trơn, $r_k$ khác hiệu của vế trái trừ vế phải của @eq:lagm-lagrange tại $t_k$ một lượng $O(h^2)$, cộng với sai số của các sai phân với $\varepsilon$. Với chuyển động chính xác của con lắc có biên độ $\pi/2$ với $h = 10^{-3}$ và $\varepsilon = 10^{-4}$ phần dư là $1.3 \times 10^{-7}$. Đường cong $\frac{\pi}{2}\cos t$ không phải là một chuyển động, và phần dư của nó là $0.57$. Với con lắc kép được tính, phần dư là $0.0079$ tại $h = 0.01$ và $0.0020$ tại $h = 0.005$, nhỏ hơn bốn lần.

## Hai chuyển động tách xa nhau

::: example ex:lagm-chaos (Một độ lệch $10^{-8}$)
Cho một con lắc kép thứ hai xuất phát từ trạng thái nghỉ tại $\theta_1 = 2.5 + 10^{-8}$, $\theta_2 = 2$. @fig:lagm-chaos cho thấy cả hai chuyển động. Trong một thời gian dài bạn không phân biệt được chúng, nhưng khoảng cách của chúng tăng theo một thừa số gần như không đổi trong mỗi đơn vị thời gian. Tại $t = 20.5$ nó vượt qua $10^{-2}$, gấp một triệu lần lúc đầu. Ngay sau đó, hai con lắc không còn gì giống nhau. Các bước $0.01$, $0.005$ và $0.001$ cho cùng thời điểm này với sai số $0.01$.
:::

::: figure fig:lagm-chaos {fig=c8-lagm-chaos width=1.0}
Hai con lắc kép có các điểm xuất phát lệch nhau $10^{-8}$ ở $\theta_1$. (a) Góc $\theta_2$ của cả hai theo thời gian. (b) Khoảng cách của hai cặp góc, trên một thang các lũy thừa của mười. Đường nét đứt là $10^{-2}$.
:::

Đây là hành vi mà @def:dep-sensitive mô tả: gần mỗi điểm xuất phát có các điểm xuất phát mà chuyển động của chúng đạt đến một khoảng cách cố định. Hình vẽ là một thí nghiệm, không phải một chứng minh. Nó cũng giới hạn những gì ta có thể tính. Một sai số làm tròn, gần $10^{-16}$, lớn lên theo cùng cách, nên sau một thời gian chuyển động được tính không phải là chuyển động của điểm xuất phát mà bạn đã gõ vào. Từ trạng thái nghỉ tại $\theta_1 = \theta_2 = 1$ hai chuyển động ở gần nhau: khoảng cách vẫn dưới $10^{-2}$ tại $t = 40$. Vậy một hệ có các chuyển động đều đặn và không đều đặn bên cạnh nhau. Các chương cuối của tập này trở lại với điều đó.

::: pitfall pit:lagm-energy-check (Một sai số năng lượng nhỏ không phải là một sai số nhỏ)
Trong lần chạy của @ex:lagm-chaos sai số năng lượng vẫn rất nhỏ, cả sau khi hai chuyển động đã tách xa nhau. Cả hai giữ nguyên năng lượng, và nhiều nhất một chuyển động là chuyển động mà bạn hỏi. Năng lượng kiểm tra bước của phương pháp. Nó không kiểm tra vị trí trên mặt năng lượng.
:::

::: check chk:lagm-numerics
1. Kiểm tra bước 5 của @alg:lagm-double-pendulum: chứng tỏ rằng $(a_1, a_2)$ là nghiệm của @eq:lagm-double-equations.
2. Với $L = \frac12v^2$, @alg:lagm-residual tính gì từ ba điểm $q_0, q_1, q_2$?
3. Trong @ex:lagm-chaos khoảng cách tăng từ $10^{-8}$ đến $10^{-2}$ trong thời gian $20.5$. Với tốc độ này, khi nào một sai số $10^{-16}$ sẽ đạt đến $10^{-2}$?
:::
