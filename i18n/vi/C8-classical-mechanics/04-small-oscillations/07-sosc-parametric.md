---
title: "Cộng hưởng tham số"
source: content/C8-classical-mechanics/04-small-oscillations/07-sosc-parametric.md
source_hash: "bc6cbfeb"
translator: agent
reviewed_by: ""
---

Một đứa trẻ trên một cái đu không cần ai đẩy từ bên ngoài. Đứng lên và ngồi xổm xuống hai lần trong mỗi lần đu là đủ. Điều này thay đổi một hệ số của phương trình.

## Một con lắc có trụ di động

Ta lấy một mô hình đơn giản có cùng hiệu ứng: một con lắc có độ dài $\ell$ mà trụ của nó chuyển động lên xuống với độ cao $z(t)$. Với góc $q$ tính từ vị trí thấp nhất,
$$ L = \tfrac12m\bigl( \ell^2q'^2 + 2\ell z'q'\sin q + z'^2 \bigr) - mg(z - \ell\cos q) , \qquad q'' = -\frac{g + z''}{\ell}\sin q . $$ {#eq:sosc-pivot}
Với các góc nhỏ ta được phương trình Hill
$$ q'' = -c(t)\,q , \qquad c(t) = \frac{g + z''(t)}{\ell} . $$ {#eq:sosc-hill}
Nếu $z$ tuần hoàn, thì $c$ có cùng chu kỳ, mà ta gọi là $\tau$.

Cho $M$ là [[monodromy-matrix|ma trận đơn đạo]] của @eq:sosc-hill (@def:lvar-monodromy): nó đưa $(q, q')$ tại thời điểm $0$ đến $(q, q')$ tại thời điểm $\tau$.

::: proposition prop:sosc-trace (Phép thử vết)
Cho $c \colon \mathbb{R} \to \mathbb{R}$ liên tục với chu kỳ $\tau$, và cho $M$ là ma trận đơn đạo của $q'' = -c(t)q$. Khi đó $\det M = 1$.

1. Nếu $\lvert\operatorname{tr}M\rvert < 2$, thì mọi nghiệm bị chặn với mọi $t \in \mathbb{R}$, cùng với đạo hàm của nó.
2. Nếu $\lvert\operatorname{tr}M\rvert > 2$, thì có một nghiệm $q \ne 0$ với $q(t + \tau) = \rho\,q(t)$ và $\lvert\rho\rvert > 1$, nên nó không bị chặn.
3. Cho $c(t) = \nu^2(1 + \varepsilon p(t))$ với $\nu > 0$ và một hàm liên tục $p$ có chu kỳ $\tau$. Nếu $\nu$ không là một bội của $\pi/\tau$, thì $\lvert\operatorname{tr}M\rvert < 2$ với mọi $\varepsilon$ nhỏ.
:::

::: proof
Hệ cho $(q, q')$ có một ma trận với vết $0$, nên $\det M = 1$ theo công thức Abel (@thm:lvar-abel). Các nhân tử là các nghiệm của $\rho^2 - (\operatorname{tr}M)\rho + 1 = 0$, và tích của chúng là $1$.

1. Các nghiệm là $e^{\pm i\alpha}$ với $0 < \alpha < \pi$. Chúng khác nhau và có giá trị tuyệt đối $1$. Vậy các nghiệm của phương trình vi phân bị chặn trên $[0, \infty)$ theo phần 2 của @prop:lvar-multiplier-stability. Điều này cũng đúng với $q(-t)$, có ma trận đơn đạo đồng dạng với $M^{-1}$ và có cùng vết.

2. Các nghiệm là thực và khác nhau với tích $1$, nên một trong chúng có $\lvert\rho\rvert > 1$. Xuất phát tại một vectơ riêng của $M$ ứng với $\rho$. Các nghiệm $q(t + \tau)$ và $\rho\,q(t)$ có cùng giá trị ban đầu tại $t = 0$, nên chúng bằng nhau.

3. Với $\varepsilon = 0$ các nghiệm $\cos\nu t$ và $\sin(\nu t)/\nu$ cho $\operatorname{tr}M = 2\cos\nu\tau$. Số này nằm hẳn giữa $-2$ và $2$, vì $\nu\tau$ không là một bội của $\pi$. Vết phụ thuộc liên tục vào $\varepsilon$ (@thm:dep-continuous).
:::

::: lean prop:sosc-trace
:::

Đây là phép thử @thm:lvar-hill của N4. Trường hợp $\lvert\operatorname{tr}M\rvert = 2$ không được quyết định. Với $c = 0$ vết là $2$ và $q = t$ không bị chặn. Với $c = 1$ và $\tau = 2\pi$ vết cũng là $2$ và mọi nghiệm bị chặn.

::: definition def:sosc-parametric-resonance (Cộng hưởng tham số)
Một dao động tử $q'' = -\nu^2(1 + \varepsilon p(t))q$ với $\nu > 0$ và một hàm tuần hoàn $p$ ở trong **cộng hưởng tham số** nếu nó có một nghiệm không bị chặn.
:::

::: lean def:sosc-parametric-resonance
:::

Theo phần 3, một thay đổi yếu của hệ số chỉ có thể làm điều này nếu $\nu$ gần với $j\pi/\tau$ với một $j = 1, 2, \dots$ nào đó. Với tốc độ $\Omega = 2\pi/\tau$ điều này là $\Omega \approx 2\nu/j$. Với $p = \cos\Omega t$ và $\varepsilon$ nhỏ, trường hợp mạnh nhất là $j = 1$: thay đổi hệ số với tần số gấp đôi tần số của cái đu. Một lực cộng hưởng tại $\Omega = \nu$, và chuyển động tăng như $t$. Ở đây chuyển động cần một điểm xuất phát khác $0$, rồi nó tăng theo thừa số $\lvert\rho\rvert$ trong mỗi chu kỳ.

## Biểu đồ Mathieu

Với $z''$ tỉ lệ với $\cos\Omega t$ ta chọn đơn vị thời gian sao cho $\Omega = 1$ và được
$$ x'' + (a + b\cos t)\,x = 0 , \qquad \tau = 2\pi . $$ {#eq:sosc-mathieu}
Đây là [[mathieu-equation|phương trình Mathieu]] của N4 với $t$ thay cho $2t$: nếu $x$ là nghiệm của @eq:sosc-mathieu, thì $y(t) = x(2t)$ là nghiệm của $y'' + (4a + 4b\cos 2t)y = 0$. Với $b = 0$ vết là $2\cos(2\pi\sqrt{a})$, có giá trị tuyệt đối $2$ tại $a = j^2/4$. Ở đó các lưỡi không ổn định của @fig:sosc-mathieu chạm trục.

::: figure fig:sosc-mathieu {fig=c8-sosc-mathieu width=0.85}
Biểu đồ ổn định của $x'' + (a + b\cos t)x = 0$. Trong các miền tô màu $\lvert\operatorname{tr}M\rvert > 2$, và có các nghiệm không bị chặn. Các lưỡi chạm trục $b = 0$ tại $a = \frac14$, $1$ và $\frac94$ (các chấm). Một phần hẹp của miền ổn định vươn vào $a < 0$, nơi con lắc đứng ngược.
:::

::: example ex:sosc-swing (Một cái đu được bơm với tần số gấp đôi)
Cho $a = \frac14$ và $b = 0.05$. Tần số của cái đu là $\frac12$, và hệ số thay đổi với tốc độ $1$, lên xuống $20$ phần trăm. Vết là $-2.02467$. Nhân tử lớn hơn có $\lvert\rho\rvert = 1.17$, nên chuyển động tăng $17$ phần trăm trong mỗi nửa lần đu. Sau $15$ nửa lần đu nó lớn hơn mười lần. Với $a = 0.3$ và cùng $b$, vết là $-1.932$, và chuyển động vẫn bị chặn.
:::

::: algorithm alg:sosc-floquet-trace (Vết Floquet)
1. đầu vào: một hàm liên tục $c$ với chu kỳ $\tau > 0$, và số bước $N \ge 1$
2. đặt $h = \tau/N$, và xuất phát với hai cột $(x, v) = (1, 0)$ và $(0, 1)$
3. với $i = 0, \dots, N - 1$: thực hiện một bước của @alg:foe-rk4 cho $x' = v$, $v' = -c(t)x$ từ $t = ih$, cho cả hai cột
4. cho $M$ là ma trận của hai cột
5. trả về $\operatorname{tr}M$ và $\det M$
:::

Định thức chính xác là $1$, nên $\lvert\det M - 1\rvert$ là một phép kiểm tra $N$. Đây là một bước của vòng lặp.

```go file=examples/C8/modes/modes.go region=trace
t := float64(i) * h
a0, a1, a2 := a(t), a(t+h/2), a(t+h)
for j := range x { // the two columns of the matrix
    x1, v1 := v[j], -a0*x[j]
    x2, v2 := v[j]+h/2*v1, -a1*(x[j]+h/2*x1)
    x3, v3 := v[j]+h/2*v2, -a1*(x[j]+h/2*x2)
    x4, v4 := v[j]+h*v3, -a2*(x[j]+h*x3)
    x[j] += h / 6 * (x1 + 2*x2 + 2*x3 + x4)
    v[j] += h / 6 * (v1 + 2*v2 + 2*v3 + v4)
}
```

## Con lắc ngược

Một con lắc dựng đứng sẽ đổ. Nhưng nếu trụ của nó chuyển động lên xuống đủ nhanh, nó có thể đứng vững. Khi đó nó là một **con lắc Kapitza**. Cho $\phi$ là góc tính từ vị trí thẳng đứng hướng lên và $z = d\cos\Omega t$ với biên độ $d > 0$. Trong @eq:sosc-pivot ta đặt $q = \pi + \phi$, và với $\phi$ nhỏ
$$ \phi'' = \frac{g - d\,\Omega^2\cos\Omega t}{\ell}\,\phi . $$ {#eq:sosc-inverted}

::: proposition prop:sosc-kapitza (Con lắc ngược)
Cho $\alpha = d/\ell$ và $\kappa = g\ell/(d^2\Omega^2)$, và cho $M$ là ma trận đơn đạo của @eq:sosc-inverted với $\tau = 2\pi/\Omega$. Với $\kappa > 0$ cố định,
$$ \operatorname{tr}M = 2 - 4\pi^2\bigl( \tfrac12 - \kappa \bigr)\alpha^2 + O(\alpha^3) \qquad (\alpha \to 0) . $$ {#eq:sosc-kapitza-trace}
Vậy nếu $d^2\Omega^2 > 2g\ell$, tức là $\kappa < \frac12$, và $\alpha$ đủ nhỏ với $\kappa$ này, thì mọi nghiệm của @eq:sosc-inverted bị chặn. Nếu $d^2\Omega^2 < 2g\ell$ và $\alpha$ đủ nhỏ, thì có một nghiệm không bị chặn.
:::

::: proof
Với $s = \Omega t$ phương trình là $d^2\phi/ds^2 = f(s)\phi$, trong đó $f = \beta - \alpha\cos s$ và $\beta = g/(\ell\Omega^2) = \kappa\alpha^2$. Phép đổi biến thời gian không làm thay đổi vết. Lấy tích phân hai lần: một nghiệm thỏa mãn $\phi(s) = \phi(0) + \phi'(0)s + \int_0^s(s - r)f(r)\phi(r)\,dr$. Thế công thức này vào chính nó nhiều lần liên tiếp, cho hai cột của $M$. Điều này cho một chuỗi hội tụ $\operatorname{tr}M = 2 + I_1 + I_2 + \cdots$ với
$$ I_n = \int_{0 < s_1 < \dots < s_n < 2\pi}(2\pi - s_n + s_1)(s_2 - s_1)\cdots(s_n - s_{n-1})\,f(s_1)\cdots f(s_n)\,ds_1\cdots ds_n . $$
Với $f = F$ không đổi vết là $2\cosh(2\pi\sqrt{F})$, nên khi đó $I_n$ là $J_nF^n$ với $J_n = 2(2\pi)^{2n}/(2n)!$. Các thừa số khác đều dương, nên nói chung $\lvert I_n\rvert \le J_n(\alpha + \beta)^n$. Tổng theo $n \ge 3$ là $O(\alpha^3)$.

Số hạng thứ nhất là $I_1 = 2\pi\int_0^{2\pi}f\,ds = 4\pi^2\beta$. Trong $I_2$ thừa số $h(s_2 - s_1)$ với $h(x) = x(2\pi - x)$ là một hàm chẵn của $s_2 - s_1$ khi ta kéo dài $h$ với chu kỳ $2\pi$. Vậy $I_2$ là một nửa tích phân trên cả hình vuông. Phần có $\beta^2$ là $O(\alpha^4)$, và phần có $\alpha\beta$ bằng $0$, vì tích phân của $\cos$ trên một chu kỳ bằng $0$. Phần có $\alpha^2$ là
$$ \frac{\alpha^2}{2}\int_0^{2\pi}h(x)\int_0^{2\pi}\cos s\cos(s + x)\,ds\,dx = \frac{\pi\alpha^2}{2}\int_0^{2\pi}x(2\pi - x)\cos x\,dx = -2\pi^2\alpha^2 . $$
Tổng là @eq:sosc-kapitza-trace. Với $\kappa < \frac12$ và $\alpha$ nhỏ, vết nhỏ hơn $2$ một chút, và với $\kappa > \frac12$ nó lớn hơn một chút. Bây giờ dùng @prop:sosc-trace.
:::

::: lean prop:sosc-kapitza
:::

::: example ex:sosc-kapitza (Một trụ di chuyển một phần mười độ dài)
Cho $g/\ell = 1$ và $\alpha = d/\ell = 0.1$. Điều kiện giới hạn là $\Omega > \sqrt{2g\ell}/d = 14.142$. Với $N = 2000$, @alg:sosc-floquet-trace cho

| $\Omega$ | $10$ | $14$ | $14.5$ | $15$ | $20$ |
| --- | --- | --- | --- | --- | --- |
| $\operatorname{tr}M$ | $2.206$ | $2.005$ | $1.991$ | $1.979$ | $1.901$ |

Tại $\Omega = 10$ vị trí thẳng đứng không ổn định: một nghiệm tăng theo thừa số $1.568$ trong mỗi chu kỳ của trụ. Vết đi qua $2$ tại $\Omega = 14.173$, cao hơn $14.142$ một chút. Với $\alpha = 0.05$ hai số là $28.300$ và $28.284$. @fig:sosc-kapitza cho thấy vết với mọi tốc độ.
:::

::: figure fig:sosc-kapitza {fig=c8-sosc-kapitza width=0.85}
Vết của con lắc ngược với $d/\ell = 0.1$ và $g/\ell = 1$ theo tốc độ $\Omega$ của trụ. Phần tô màu có $\operatorname{tr}M < 2$. Các chấm đánh dấu $\Omega = 10$, $14$, $15$ và $20$. Đường nét đứt là $\sqrt{2g\ell}/d = 14.142$, gần chỗ vết đi qua $2$.
:::

Mệnh đề chỉ được chứng minh cho phương trình tuyến tính và trong giới hạn $d/\ell$ nhỏ. Các số với $d/\ell = 0.1$ là do tính toán. Cả hai đều không chứng minh rằng con lắc phi tuyến ổn định, vì cùng lý do như trong @prop:lzn-center-fails. Vì sao trụ giữ được con lắc đứng vững thì @prop:kam-kapitza giải thích, bằng cách lấy trung bình chuyển động nhanh, cả với các góc lớn.

::: check chk:sosc-parametric
1. Tính $M$ với $c(t) = \nu^2$ không đổi và $\tau > 0$ bất kỳ, và kiểm tra $\det M = 1$.
2. Một cái đu có chu kỳ $3$ s. Trụ của nó phải chuyển động với chu kỳ nào để có cộng hưởng tham số mạnh nhất?
3. Một thanh dài $\ell = 0.2$ m, là một con lắc toán học, và trụ của nó chuyển động với biên độ $d = 3$ mm. Ước lượng số vòng quay ít nhất mỗi phút của động cơ giữ nó đứng thẳng, với $g = 9.81$ m/s$^2$.
:::
