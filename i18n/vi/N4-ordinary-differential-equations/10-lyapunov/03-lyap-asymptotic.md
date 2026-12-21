---
title: "Ổn định tiệm cận và miền hút"
source: content/N4-ordinary-differential-equations/10-lyapunov/03-lyap-asymptotic.md
source_hash: "6e8837f1"
translator: agent
reviewed_by: ""
---

Trong @ex:lyap-find-quadratic, hàm $V = x_1^2 + 2 x_2^2$ thỏa mãn $\dot V = -2V$, nên $V(\mathbf{x}(t)) = V(\boldsymbol{\xi}) e^{-2t}$ dần tới $0$. Vì $V \ge \lVert \mathbf{x} \rVert^2$, mọi nghiệm đều dần tới $\mathbf{0}$. Ở đây $\dot V$ âm tại mọi điểm trừ điểm cân bằng, và chính điều này khiến các nghiệm quay về. Mục này chứng minh rằng một $\dot V$ âm cho ta tính ổn định tiệm cận, và dùng các tập mức của $V$ để tìm một miền gồm những điểm bị hút.

## Hàm Lyapunov chặt

Một hàm Lyapunov $V \colon U \to \mathbb{R}$ tại $\mathbf{p}$ với $\dot V(\mathbf{x}) < 0$ với mọi $\mathbf{x} \in U$ mà $\mathbf{x} \ne \mathbf{p}$ được gọi là một **hàm Lyapunov chặt**. Năng lượng của con lắc trong @ex:lyap-pendulum không chặt, dù có hay không có ma sát, vì $\dot E = 0$ ở mọi nơi có $x_2 = 0$.

::: theorem thm:lyap-asymptotic (Định lý Lyapunov về ổn định tiệm cận)
Cho $\mathbf{f}$ thuộc lớp $C^1$ trên tập mở $W \subseteq \mathbb{R}^n$, và cho $\mathbf{p} \in W$ là một điểm cân bằng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$. Nếu $\mathbf{f}$ có một hàm Lyapunov chặt tại $\mathbf{p}$, thì $\mathbf{p}$ là một điểm cân bằng ổn định tiệm cận.
:::

::: proof
Kế hoạch: $V$ giảm dọc theo mỗi nghiệm gần $\mathbf{p}$; nếu giới hạn của nó dương, nghiệm sẽ ở lại nơi $\dot V$ bị chặn xa khỏi $0$, và $V$ sẽ rơi xuống dưới $0$.

Theo @thm:lyap-stability, $\mathbf{p}$ ổn định. Chọn $\varepsilon > 0$ với $\overline{B}_\varepsilon \subseteq U$, và cho $\delta$ như trong @def:lyap-stable ứng với $\varepsilon$ này. Ta chứng tỏ rằng $\eta = \delta$ thỏa mãn @def:lyap-asymptotic. Cho $\boldsymbol{\xi} \in B_\delta$. Khi đó $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$ tồn tại và nằm trong $B_\varepsilon$ với mọi $t \ge 0$. Theo @eq:lyap-chain, hàm $v(t) = V(\mathbf{x}(t))$ không tăng, và $v \ge 0$. Vậy $v(t)$ dần tới một giới hạn $L \ge 0$ khi $t \to \infty$, và $v(t) \ge L$ với mọi $t \ge 0$.

Bước 1: $L = 0$. Giả sử $L > 0$. Vì $V$ liên tục và $V(\mathbf{p}) = 0$, có một $\rho \in (0, \varepsilon)$ với $V < L$ trên $B_\rho$. Vì $v(t) \ge L$, nghiệm không bao giờ đi vào $B_\rho$. Vậy nó ở lại trong tập compact $K = \{ \mathbf{x} : \rho \le \lVert \mathbf{x} - \mathbf{p} \rVert \le \varepsilon \}$. Hàm liên tục $\dot V$ âm trên $K$, nên nó có một giá trị lớn nhất $-\mu < 0$ ở đó. Khi đó $v(t) = v(0) + \int_0^t \dot V(\mathbf{x}(s)) \, ds \le v(0) - \mu t$, là số âm khi $t$ lớn. Điều này mâu thuẫn với $v \ge 0$.

Bước 2: $\mathbf{x}(t) \to \mathbf{p}$. Giả sử không phải vậy. Khi đó có một $\rho \in (0, \varepsilon)$ và các thời điểm $t_k \to \infty$ với $\mathbf{x}(t_k) \in K$, trong đó $K$ như ở Bước 1. Giá trị nhỏ nhất $m$ của $V$ trên $K$ là dương, nên $v(t_k) \ge m$ với mọi $k$. Điều này mâu thuẫn với $v(t) \to 0$.
:::

Chứng minh chỉ cần $\dot V < 0$ trên $B_\varepsilon$ bỏ đi $\mathbf{p}$, và chỉ cho một nghiệm ở lại trong một tập compact. Ta sẽ dùng lại dạng này cho các tập mức dưới.

::: example ex:lyap-cubic-pair (Tuyến tính hóa là một phép quay)
Xét $x_1' = -x_2 - x_1^3$, $x_2' = x_1 - x_2^3$. Tuyến tính hóa tại $\mathbf{0}$ là phép quay $x_1' = -x_2$, $x_2' = x_1$, một tâm. Với $V = x_1^2 + x_2^2$,
$$ \dot V = 2 x_1 (-x_2 - x_1^3) + 2 x_2 (x_1 - x_2^3) = -2 (x_1^4 + x_2^4) , $$
là số âm trừ tại $\mathbf{0}$. Vậy $V$ là một hàm Lyapunov chặt trên $\mathbb{R}^2$, và $\mathbf{0}$ ổn định tiệm cận. Sự suy giảm là chậm: từ $x_1^4 + x_2^4 \ge \frac12 V^2$ ta được $\dot V \le -V^2$, nên $V(\mathbf{x}(t)) \le V(\boldsymbol{\xi}) / (1 + V(\boldsymbol{\xi}) t)$. Từ $x_1^4 + x_2^4 \le V^2$ ta được $\dot V \ge -2V^2$ và một cận dưới cùng loại. Vậy $V$ giảm như $1/t$, không theo hàm mũ. Mục 10.7 chỉ ra rằng các dấu $+x_1^3$ và $+x_2^3$ làm gốc tọa độ không ổn định (@ex:lyap-cubic-unstable). Phần tuyến tính trong hai hệ là như nhau, và các số hạng bậc ba quyết định.
:::

## Miền hút

Một điểm cân bằng ổn định tiệm cận hút các điểm của một hình cầu nào đó. Trong các ứng dụng, điều ta quan tâm là tập tất cả các điểm mà nó hút.

::: definition def:lyap-basin (Miền hút)
Cho $\mathbf{p}$ là một điểm cân bằng ổn định tiệm cận của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$. **Miền hút** của $\mathbf{p}$ là tập $\mathcal{A}(\mathbf{p})$ gồm các điểm $\boldsymbol{\xi} \in W$ mà nghiệm $\varphi_t(\boldsymbol{\xi})$ tồn tại với mọi $t \ge 0$ và dần tới $\mathbf{p}$ khi $t \to \infty$.
:::

::: lean def:lyap-basin
:::

Theo @def:lyap-asymptotic, miền hút chứa hình cầu $B_\eta$. Nó là một tập bất biến (@def:exu-invariant), vì hai điểm trên cùng một quỹ đạo có cùng tương lai sai khác một phép tịnh tiến thời gian. Nó cũng là tập mở, do tính liên tục của dòng (@exr:lyap-basin-open). Khi $\mathcal{A}(\mathbf{p}) = W$, ta nói $\mathbf{p}$ ổn định tiệm cận toàn cục. Trong @ex:lyap-cubic-pair gốc tọa độ ổn định tiệm cận toàn cục, vì $V$ chặt trên toàn bộ $\mathbb{R}^2$ và mọi đĩa $V \le c$ đều compact. Mệnh đề sau trình bày lập luận này trong trường hợp tổng quát.

::: proposition prop:lyap-sublevel (Các tập mức dưới nằm trong miền hút)
Cho $\mathbf{p}$ là một điểm cân bằng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, cho $V \colon U \to \mathbb{R}$ là một hàm Lyapunov tại $\mathbf{p}$, và cho $c > 0$. Giả sử tập
$$ \Omega_c = \{ \mathbf{x} \in U : V(\mathbf{x}) \le c \} $$ {#eq:lyap-sublevel}
là compact. Khi đó $\Omega_c$ bất biến dương, và mỗi nghiệm xuất phát trong $\Omega_c$ tồn tại với mọi $t \ge 0$. Nếu thêm vào đó $\dot V(\mathbf{x}) < 0$ với mọi $\mathbf{x} \in \Omega_c$ mà $\mathbf{x} \ne \mathbf{p}$, thì $\mathbf{p}$ ổn định tiệm cận và $\Omega_c \subseteq \mathcal{A}(\mathbf{p})$.
:::

::: proof
Cho $\boldsymbol{\xi} \in \Omega_c$ và $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$. Giả sử nghiệm rời khỏi $\Omega_c$, và cho $t_1 \ge 0$ là cận trên đúng của các thời điểm $s$ với $\mathbf{x}([0, s]) \subseteq \Omega_c$. Khi đó $\mathbf{x}(t_1) \in \Omega_c$, vì $\Omega_c$ đóng. Vì $U$ mở, $\mathbf{x}(t) \in U$ với $t$ thuộc một khoảng $[t_1, t_1 + h)$ nào đó. Trên $[0, t_1 + h)$ nghiệm nằm trong $U$, nên $V(\mathbf{x}(t))$ không tăng ở đó, và $V(\mathbf{x}(t)) \le V(\boldsymbol{\xi}) \le c$. Vậy $\mathbf{x}(t) \in \Omega_c$ trên $[0, t_1 + h)$, mâu thuẫn với cách chọn $t_1$. Do đó $\mathbf{x}(t) \in \Omega_c$ chừng nào nó còn tồn tại, và theo @thm:exu-blowup nó tồn tại với mọi $t \ge 0$.

Bây giờ cho $\dot V < 0$ trên $\Omega_c$ bỏ đi $\mathbf{p}$. Tập $U' = \{ \mathbf{x} \in U : V(\mathbf{x}) < c \}$ mở và chứa $\mathbf{p}$, và thu hẹp của $V$ lên $U'$ là một hàm Lyapunov chặt. Vậy $\mathbf{p}$ ổn định tiệm cận theo @thm:lyap-asymptotic. Với $\boldsymbol{\xi} \in \Omega_c$, hai bước của chứng minh @thm:lyap-asymptotic vẫn đúng khi thay $\overline{B}_\varepsilon$ bằng $\Omega_c$, vì nghiệm ở lại trong tập compact $\Omega_c$. Ở Bước 1, tập $K$ bây giờ là $\Omega_c$ bỏ đi $B_\rho$, là tập compact và không chứa $\mathbf{p}$. Vậy $\mathbf{x}(t) \to \mathbf{p}$.
:::

Chứng minh dùng tính compact của $\Omega_c$ hai lần: cho sự tồn tại của các nghiệm với mọi $t \ge 0$, và cho giá trị lớn nhất của $\dot V$ trên $K$. Với $V = x_1^2 / (1 + x_1^2) + x_2^2$ trên $\mathbb{R}^2$, tập $V \le c$ không bị chặn khi $c \ge 1$, và khi đó mệnh đề không nói gì về nó.

::: example ex:lyap-basin (Một miền hút có biên đã biết)
Xét hệ
$$ x_1' = -x_1 + x_1^2 x_2 , \qquad x_2' = -x_2 . $$ {#eq:lyap-basin-system}
Với $V = x_1^2 + x_2^2$ ta được $\dot V = -2 x_1^2 + 2 x_1^3 x_2 - 2 x_2^2$. Trong tọa độ cực, đây là $\dot V = 2 r^2 (r^2 \cos^3 s \sin s - 1)$. Giá trị lớn nhất của $\cos^3 s \sin s$ là $3\sqrt3/16$, tại $s = \pi/6$. Vậy $\dot V < 0$ trên đĩa $0 < r^2 < c^* = 16 / (3\sqrt3) \approx 3.079$. Mỗi đĩa đóng $V \le c$ với $c < c^*$ là compact, nên theo @prop:lyap-sublevel đĩa mở $V < c^*$ nằm trong miền hút. Trên biên của nó, $\dot V = 0$ tại các góc $\pi/6$ và $7\pi/6$.

Ở đây miền hút được biết chính xác. Phương trình thứ hai cho $x_2 = \xi_2 e^{-t}$. Nếu $\xi_1 = 0$, thì $x_1 = 0$ với mọi $t$. Nếu $\xi_1 \ne 0$, thì $u = 1/x_1$ là nghiệm của phương trình tuyến tính $u' = u - \xi_2 e^{-t}$, với nghiệm $u(t) = C e^t + \frac12 \xi_2 e^{-t}$, trong đó $C = 1/\xi_1 - \frac12 \xi_2$. Nếu $1 - \frac12 \xi_1 \xi_2 > 0$, thì $u$ không có không điểm với $t \ge 0$ và $|u| \to \infty$, nên $x_1 \to 0$. Nếu $1 - \frac12 \xi_1 \xi_2 \le 0$, thì $x_1$ không dần tới $0$, và nó bùng nổ trong thời gian hữu hạn trừ khi $\xi_1 \xi_2 = 2$ (@exr:lyap-basin-exact). Vậy $\mathcal{A}(\mathbf{0}) = \{ x_1 x_2 < 2 \}$, và biên của miền hút là hyperbol $x_1 x_2 = 2$, gồm hai quỹ đạo.
:::

@fig:lyap-basin cho thấy đĩa chỉ là một phần nhỏ của miền hút. Một hàm Lyapunov cho một miền chắc chắn bị hút, và miền đó thường nhỏ hơn nhiều so với miền hút. Một $V$ khác cho một miền khác, và hợp của các miền như vậy vẫn nằm trong miền hút.

::: figure fig:lyap-basin {fig=n4-lyap-basin width=0.8}
Miền hút $x_1 x_2 < 2$ của gốc tọa độ đối với @eq:lyap-basin-system (tô bóng), giới hạn bởi hai nhánh của hyperbol $x_1 x_2 = 2$, cũng là các quỹ đạo. Đĩa $V < c^*$ (màu nhấn) là ước lượng từ @prop:lyap-sublevel; $\dot V$ triệt tiêu tại hai điểm được đánh dấu trên biên của nó. Các quỹ đạo từ bên trong miền hút dần tới $\mathbf{0}$, và các quỹ đạo từ bên ngoài đi ra khỏi hình.
:::

## Tìm miền hút bằng chương trình

Khi chưa biết miền hút, một chương trình có thể ước lượng nó. Ta lấy một lưới điểm, giải từ mỗi điểm, và đánh dấu những điểm có nghiệm đi tới gần $\mathbf{p}$.

::: algorithm alg:lyap-basin (Ước lượng miền hút trên một lưới)
1. đầu vào: trường $\mathbf{f}$, điểm cân bằng $\mathbf{p}$, một lưới điểm trong một hình chữ nhật, thời điểm cuối $T$, bước $h$, và hai bán kính $r < R$
2. với mỗi điểm $\boldsymbol{\xi}$ của lưới, đặt $\mathbf{x} = \boldsymbol{\xi}$ và $t = 0$
3. $\quad$ khi $t \le T$:
4. $\quad\quad$ nếu $\lVert \mathbf{x} - \mathbf{p} \rVert < r$, đánh dấu $\boldsymbol{\xi}$ là bị hút và chuyển sang điểm tiếp theo
5. $\quad\quad$ nếu $\lVert \mathbf{x} - \mathbf{p} \rVert \ge R$ hoặc $\mathbf{x}$ không phải là một số, đánh dấu $\boldsymbol{\xi}$ là không bị hút và chuyển sang điểm tiếp theo
6. $\quad\quad$ thay $\mathbf{x}$ bằng một bước của @alg:foe-rk4 với bước $h$, và $t$ bằng $t + h$
7. $\quad$ đánh dấu $\boldsymbol{\xi}$ là không bị hút
:::

Bán kính $r$ cần đủ nhỏ để hình cầu $B_r$ nằm trong một miền đã biết là bị hút, chẳng hạn một tập $\Omega_c$ của @prop:lyap-sublevel. Khi đó một điểm được đánh dấu là bị hút thì đúng là bị hút, sai khác sai số của các bước. Một điểm được đánh dấu là không bị hút có thể chỉ là chậm, nên ước lượng miền hút nghiêng về phía nhỏ. Gói Go `lyapunov` của tập này có phương pháp này dưới tên `Basin`. Vòng lặp của các bước 3 đến 6 như sau.

```go file=examples/N4/lyapunov/lyapunov.go region=lyap-basin
for t := 0.0; t <= T; t += h {
    d := math.Hypot(x[0]-eq[0], x[1]-eq[1])
    switch {
    case d < r:
        return true
    case !(d < R): // also true for NaN
        return false
    }
    x = rk.RK4(f, t, x, h)
}
return false
```

Phần kiểm thử của gói chạy phương pháp trên @eq:lyap-basin-system với một lưới $41 \times 41$ điểm trên hình vuông $[-4, 4]^2$, $T = 40$, $h = 0.01$, $r = 10^{-3}$ và $R = 100$. Mọi điểm lưới với $|x_1 x_2 - 2| \ge 0.1$ đều rơi vào đúng phía của hyperbol. Tỉ lệ điểm lưới được đánh dấu là bị hút là $0.6847$. Tỉ lệ chính xác của diện tích hình vuông nằm trong miền hút là $1 - (28 - 12 \ln 2)/64 \approx 0.6925$, và chênh lệch đến từ các điểm lưới gần hyperbol.

::: check chk:lyap-asymptotic
1. $V = x_1^2 + x_2^2$ có phải là một hàm Lyapunov chặt tại $\mathbf{0}$ của $x_1' = -x_1$, $x_2' = -x_2 + x_1 x_2$ trên toàn bộ $\mathbb{R}^2$ không? Nó chặt trên đĩa nào?
2. Điểm cân bằng $0$ của $x' = -x + x^3$ ổn định tiệm cận. Tìm miền hút của nó.
3. Vì sao miền hút của một điểm cân bằng ổn định tiệm cận không bao giờ chứa một điểm cân bằng thứ hai?
:::
