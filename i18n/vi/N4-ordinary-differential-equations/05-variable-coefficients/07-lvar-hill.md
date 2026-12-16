---
title: Phương trình Hill
source: content/N4-ordinary-differential-equations/05-variable-coefficients/07-lvar-hill.md
source_hash: "39558bf9"
translator: agent
reviewed_by: ""
---

Với một dao động tử có độ cứng thay đổi tuần hoàn, lý thuyết tổng quát của @sec:lvar-floquet thu về một con số duy nhất. Mục này cho thấy vết của ma trận đơn đạo quyết định tính ổn định, và tính nó cho phương trình Mathieu trên một lưới các tham số.

## Vết quyết định

Một phương trình
$$ y'' + Q(t) y = 0 $$ {#eq:lvar-hill}
với một hàm liên tục $Q$ có chu kỳ $T$ là một **phương trình Hill**. Như một hệ cho $(y, y')$, nó có ma trận $A(t) = \begin{bmatrix} 0 & 1 \\ -Q(t) & 0 \end{bmatrix}$, với vết $0$. Cho $y_1$, $y_2$ là các nghiệm với $(y_1, y_1')(0) = (1, 0)$ và $(y_2, y_2')(0) = (0, 1)$. Khi đó
$$ M = \begin{bmatrix} y_1(T) & y_2(T) \\ y_1'(T) & y_2'(T) \end{bmatrix} , \qquad \det M = 1 $$
theo @eq:lvar-det-m, và các nhân tử là các nghiệm của $\rho^2 - \Delta \rho + 1 = 0$, trong đó
$$ \Delta = \operatorname{tr} M = y_1(T) + y_2'(T) . $$ {#eq:lvar-discriminant}

::: theorem thm:lvar-hill (Tính ổn định của phương trình Hill)
Cho $\Delta$ là vết @eq:lvar-discriminant của @eq:lvar-hill.

1. Nếu $|\Delta| < 2$ thì mọi nghiệm bị chặn trên $\mathbb{R}$.
2. Nếu $|\Delta| > 2$ thì có một nghiệm với $|y(t)| + |y'(t)| \to \infty$ khi $t \to \infty$.
3. Nếu $\Delta = 2$, có một nghiệm khác không có chu kỳ $T$. Nếu $\Delta = -2$, có một nghiệm khác không có chu kỳ $2T$.
:::

::: proof
Với $|\Delta| < 2$, các nghiệm của $\rho^2 - \Delta\rho + 1$ là hai số phức liên hợp $\rho$, $\bar\rho$ với $\rho \ne \bar\rho$ và $|\rho|^2 = \rho\bar\rho = 1$. Chúng phân biệt, nên $M$ chéo hóa được trên $\mathbb{C}$, $M = S \operatorname{diag}(\rho, \bar\rho) S^{-1}$, và $M^k = S \operatorname{diag}(\rho^k, \bar\rho^k) S^{-1}$ bị chặn với mọi số nguyên $k$, dương và âm. Vì $\mathbf{x}(kT + \tau) = \Phi(\tau) M^k \mathbf{x}(0)$ với $0 \le \tau < T$, mọi nghiệm bị chặn trên $\mathbb{R}$.

Với $|\Delta| > 2$, các nghiệm là số thực, với tích bằng $1$, nên một trong hai có $|\rho| > 1$. Phần 3 của @prop:lvar-multiplier-stability cho nghiệm cần tìm.

Với $\Delta = \pm 2$, đa thức là $(\rho \mp 1)^2$, nên $\pm 1$ là một nhân tử, và @prop:lvar-floquet-solution cho nghiệm tuần hoàn.
:::

Trong trường hợp 2, nhân tử còn lại là $1/\rho$, nên cũng có một nghiệm dần tới $0$, và mọi nghiệm không phải là bội của nó đều không bị chặn. Trong trường hợp 3, mọi nghiệm bị chặn khi $M = \pm I$, và nếu không thì $M$ là một khối Jordan và một số nghiệm tăng tuyến tính. Vậy tính ổn định chỉ thay đổi tại những chỗ $\Delta = \pm 2$, và tại đó phương trình có một nghiệm có chu kỳ $T$ hoặc $2T$.

::: example ex:lvar-hill-constant (Một hệ số hằng)
Với $Q = \omega^2$, $\omega > 0$, ta có $y_1 = \cos \omega t$, $y_2 = \frac1\omega \sin \omega t$ và $\Delta = 2\cos \omega T$. Vậy $|\Delta| < 2$ trừ khi $\omega T$ là một bội của $\pi$. Khi đó $M = \pm I$, và mọi nghiệm có chu kỳ $T$ hoặc $2T$. Với $Q = -\omega^2 < 0$, $\Delta = 2 \cosh \omega T > 2$, và $e^{\omega t}$ tăng.
:::

## Phương trình Mathieu

Phương trình
$$ y'' + (a - 2q \cos 2t) \, y = 0 $$ {#eq:lvar-mathieu}
với các tham số thực $a$ và $q$ là **phương trình Mathieu**. Nó là một phương trình Hill với chu kỳ $\pi$. Với $q = 0$, nó là trường hợp của @ex:lvar-hill-constant với $\omega = \sqrt{a}$ và $T = \pi$, nên $\Delta = 2\cos(\pi\sqrt{a})$ với $a > 0$. Ta có $|\Delta| < 2$ trừ tại các điểm $a = k^2$, $k = 0, 1, 2, \dots$, và $\Delta > 2$ với $a < 0$.

Với $q \ne 0$, không có công thức cho $\Delta$, nên ta tính nó. Hàm `HillTrace` của gói `floquet` tính $\Delta$ bằng @alg:lvar-monodromy cho hệ của @eq:lvar-hill, và `MathieuChart` tính giá trị của nó trên một lưới.

::: algorithm alg:lvar-mathieu-chart (Biểu đồ ổn định của phương trình Mathieu)
1. đầu vào: một lưới các điểm $(a_i, q_j)$ và số bước $N$
2. với mỗi điểm: tính $\Delta(a_i, q_j)$ bằng @alg:lvar-monodromy với $T = \pi$ và $N$ bước
3. đánh dấu điểm là ổn định nếu $|\Delta| < 2$ và không ổn định trong trường hợp còn lại
4. trả về các dấu
:::

```go file=examples/N4/floquet/floquet.go region=chart
chart := make([][]bool, nq)
for j := range chart {
    chart[j] = make([]bool, na)
    q := float64(j) * dq
    for i := range chart[j] {
        a := a0 + float64(i)*da
        tr := HillTrace(func(t float64) float64 { return a - 2*q*math.Cos(2*t) }, math.Pi, steps)
        chart[j][i] = math.Abs(tr) < 2
    }
}
return chart
```

@fig:lvar-mathieu-chart vẽ kết quả. Tập không ổn định gồm các lưỡi bắt đầu tại các điểm $a = k^2$ của trục $q = 0$ và mở rộng khi $q$ tăng. Các bài kiểm thử của gói kiểm tra biểu đồ tại sáu điểm, đối chiếu với các vết của một phép tính riêng.

::: figure fig:lvar-mathieu-chart {fig=n4-lvar-mathieu-chart width=0.85}
Biểu đồ ổn định của phương trình Mathieu $y'' + (a - 2q\cos 2t)y = 0$ với $-1 \le a \le 10$ và $0 \le q \le 4$, từ dấu của $|\Delta| - 2$ trên một lưới $441 \times 161$ điểm. Các vùng tô đậm là không ổn định: $|\Delta| > 2$. Các lưỡi bắt đầu tại $a = 0, 1, 4, 9$, nơi tần số riêng $\sqrt{a}$ bằng $0, 1, 2, 3$. Các chấm đánh dấu các tham số của @fig:lvar-opening và @fig:lvar-pumped.
:::

## Cộng hưởng tham số

Lưỡi tại $a = 1$ là rộng nhất. Tại đó tần số riêng của dao động tử là $1$, và hệ số dao động với tần số $2$, gấp đôi tần số riêng. Xích đu hoạt động theo cách này: người chơi nâng và hạ khối tâm hai lần trong mỗi lần đu trọn vẹn, điều này làm thay đổi độ cứng của dao động tử với tần số gấp đôi tần số của nó. Với $a = 1$ và $q = 0.1$, vết tính được là $\Delta = -2.0247$, nên các nhân tử là $-1.170$ và $-0.855$. Nghiệm tăng có số mũ $\operatorname{Re} \mu = \frac1\pi \ln 1.170 = 0.050$, gần với $q/2$. Biên độ của nó tăng theo thừa số $e^{0.05t}$, như trong @fig:lvar-opening. Sự tăng do một thay đổi tuần hoàn của một tham số, chứ không do một ngoại lực, được gọi là *cộng hưởng tham số*.

Biểu đồ cũng cho thấy hiệu ứng ngược lại. Với $a < 0$ và $q = 0$, phương trình là $y'' = |a| y$, một trạng thái cân bằng không ổn định. Nhưng với $|a|$ nhỏ, có một vùng ổn định với $q > 0$: điểm $(a, q) = (-0.1, 0.5)$ có $\Delta = 1.762$. Một con lắc được giữ lộn ngược là một hệ như vậy. Cho điểm treo chuyển động lên xuống theo $d \cos \nu t$. Trong hệ quy chiếu gắn với điểm treo, trọng lực trở thành $g - d\nu^2 \cos \nu t$, và góc $\varphi$ tính từ phương thẳng đứng hướng lên thỏa mãn, tới cấp một,
$$ \varphi'' = \frac{g - d\nu^2 \cos \nu t}{\ell} \, \varphi . $$
Với thời gian mới $s = \nu t/2$, đây là phương trình Mathieu với $a = -4g/(\ell\nu^2)$ và $q = -2d/\ell$. Dấu của $q$ không quan trọng, vì phép dịch $s \mapsto s + \pi/2$ đổi dấu nó. Vậy $a = -0.1$, $|q| = 0.5$ nghĩa là $d = \ell/4$ và $\nu^2 = 40 g/\ell$. Một dao động đủ nhanh của điểm treo làm cho vị trí thẳng đứng hướng lên trở nên ổn định, như @fig:lvar-pumped cho thấy.

::: figure fig:lvar-pumped {fig=n4-lvar-pumped width=0.8}
Hai nghiệm của phương trình Mathieu với $y(0) = 1$ và $y'(0) = 0$ trên $[0, 6\pi]$. Nét liền: $a = -0.1$, $q = 0.5$, với $\Delta = 1.762$, một nghiệm bị chặn dao động với hai thang thời gian. Nét đứt: $a = -0.1$, $q = 0.4$, với $\Delta = 2.232$ và nhân tử $1.611$, một nghiệm đạt tới $10.3$ gần $t = 5.5\pi$. Một dao động yếu hơn của điểm treo không làm ổn định con lắc ngược.
:::

::: check chk:lvar-hill
1. Tìm $\Delta$ cho $y'' + 4y = 0$ với chu kỳ $T = \pi$, và mô tả các nghiệm.
2. Một phương trình Hill có $\Delta = 3$. Tìm các nhân tử và phần thực của các số mũ.
3. Vì sao các nhân tử của một phương trình Hill không bao giờ là $2$ và $3$?
:::
