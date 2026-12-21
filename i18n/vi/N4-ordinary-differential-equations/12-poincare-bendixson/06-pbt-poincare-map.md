---
title: "Ánh xạ Poincaré và tính ổn định của chu trình"
source: content/N4-ordinary-differential-equations/12-poincare-bendixson/06-pbt-poincare-map.md
source_hash: "04b31f2d"
translator: agent
reviewed_by: ""
---

Poincaré đưa việc nghiên cứu một quỹ đạo tuần hoàn về việc nghiên cứu một ánh xạ từ một đoạn thẳng vào chính nó. Hãy theo các nghiệm bắt đầu trên một đoạn cắt ngang qua một điểm của quỹ đạo cho tới khi chúng quay lại đoạn cắt ngang. Ánh xạ gửi mỗi điểm xuất phát tới điểm quay về của nó có điểm của quỹ đạo là một điểm bất động, và đạo hàm của nó tại đó quyết định các nghiệm ở gần có tiến tới quỹ đạo hay không.

## Ánh xạ quay về

Cho $\Gamma$ là một quỹ đạo tuần hoàn chu kỳ $T$, cho $\mathbf{p} \in \Gamma$, và cho $L = \{ \mathbf{p} + s \mathbf{v} : |s| < \delta \}$ là một đoạn cắt ngang qua $\mathbf{p}$ với pháp tuyến $\mathbf{n}$, sao cho $\mathbf{n} \cdot \mathbf{f}(\mathbf{p}) > 0$. Hàm $G(t, \boldsymbol{\eta}) = \mathbf{n} \cdot (\varphi_t(\boldsymbol{\eta}) - \mathbf{p})$ thuộc lớp $C^1$ (@thm:dep-differentiable), với $G(T, \mathbf{p}) = 0$ và
$$ \partial_t G(T, \mathbf{p}) = \mathbf{n} \cdot \mathbf{f}(\mathbf{p}) > 0 . $$
Theo định lý hàm ẩn (@thm:implicit-function) có một hàm $\tau$ thuộc lớp $C^1$ gần $\mathbf{p}$ với $\tau(\mathbf{p}) = T$ và $G(\tau(\boldsymbol{\eta}), \boldsymbol{\eta}) = 0$. Vậy điểm $\varphi_{\tau(\boldsymbol{\eta})}(\boldsymbol{\eta})$ nằm trên đường thẳng chứa $L$, và nó nằm gần $\mathbf{p}$ khi $\boldsymbol{\eta}$ gần $\mathbf{p}$.

::: definition def:pbt-poincare-map (Ánh xạ Poincaré)
**Ánh xạ Poincaré**, hay ánh xạ quay về, của $\Gamma$ trên $L$ là hàm $P$ xác định với $|s|$ nhỏ bởi
$$ \varphi_{\tau(\mathbf{p} + s \mathbf{v})}(\mathbf{p} + s \mathbf{v}) = \mathbf{p} + P(s) \, \mathbf{v} . $$
Số $\tau(\mathbf{p} + s \mathbf{v})$ là *thời gian quay về*.
:::

::: lean def:pbt-poincare-map
:::

Hàm $P$ thuộc lớp $C^1$, với $P(0) = 0$. Với $s$ nhỏ, thời gian $\tau$ là thời điểm $t > 0$ đầu tiên mà nghiệm gặp $L$. Thật vậy, quỹ đạo $\Gamma$ chỉ gặp $L$ tại $\mathbf{p}$ (@prop:pbt-one-crossing). Vậy $\varphi_t(\mathbf{p})$ cách $L$ một khoảng dương khi $\varepsilon \le t \le T - \varepsilon$, và do tính liên tục $\varphi_t(\boldsymbol{\eta})$ cũng vậy khi $\boldsymbol{\eta}$ gần $\mathbf{p}$. Các điểm bất động của $P$ là các quỹ đạo tuần hoàn cắt $L$, và các phép lặp $P^k(s)$ là các điểm cắt liên tiếp của một nghiệm. Theo @thm:pbt-monotone ánh xạ này tăng: hai nghiệm không thể đổi thứ tự của chúng trên $L$.

Với @eq:pbt-polar, $L$ trên nửa dương của trục $x$ và $s = r - 1$, @eq:pbt-polar-solution cho
$$ P(s) = \big( 1 + ((1 + s)^{-2} - 1) e^{-4\pi} \big)^{-1/2} - 1 , \qquad P'(0) = e^{-4\pi} , $$
và thời gian quay về là $2\pi$ với mọi $s$. Đạo hàm $P'(0)$ rất nhỏ: một vòng thu khoảng cách tới đường tròn đi một thừa số $e^{-4\pi} \approx 3.5 \cdot 10^{-6}$.

## Đạo hàm của ánh xạ

Đạo hàm $P'(0)$ không cần biết gì về các nghiệm gần $\Gamma$, chỉ cần biết chính $\Gamma$.

::: theorem thm:pbt-cycle-stability (Tính ổn định của một chu trình)
Cho $\gamma(t) = \varphi_t(\mathbf{p})$ là một nghiệm tuần hoàn chu kỳ $T$ và cho $P$ là ánh xạ Poincaré của nó trên một đoạn cắt ngang qua $\mathbf{p}$. Khi đó
$$ P'(0) = \exp \int_0^T \operatorname{div} \mathbf{f}(\gamma(t)) \, dt . $$ {#eq:pbt-multiplier}
Nếu $P'(0) < 1$ thì mọi nghiệm bắt đầu gần $\Gamma$ đều dần tới $\Gamma$, và $\Gamma$ là một chu trình giới hạn hút. Nếu $P'(0) > 1$ thì $\Gamma$ là một chu trình giới hạn đẩy.
:::

::: proof
Cho $M = D_{\boldsymbol{\xi}} \varphi_T(\mathbf{p})$, đạo hàm của dòng theo điểm ban đầu. Theo @thm:dep-differentiable nó là giá trị tại $T$ của nghiệm của phương trình biến phân $Y' = D\mathbf{f}(\gamma(t)) \, Y$ với $Y(0) = I$. Theo @ex:dep-variational-velocity, $\gamma'(t) = \mathbf{f}(\gamma(t))$ là nghiệm của phương trình này, nên $M \mathbf{f}(\mathbf{p}) = \mathbf{f}(\gamma(T)) = \mathbf{f}(\mathbf{p})$.

Cho $\ell$ là dạng tuyến tính với $\ell(\mathbf{v}) = 1$ và $\ell(\mathbf{f}(\mathbf{p})) = 0$; nó tồn tại vì $\mathbf{v}$ và $\mathbf{f}(\mathbf{p})$ độc lập. Khi đó $P(s) = \ell(\varphi_{\tau(\boldsymbol{\eta})}(\boldsymbol{\eta}) - \mathbf{p})$ với $\boldsymbol{\eta} = \mathbf{p} + s \mathbf{v}$. Theo quy tắc dây chuyền,
$$ P'(0) = \ell \big( \mathbf{f}(\mathbf{p}) \, D\tau(\mathbf{p}) \mathbf{v} + M \mathbf{v} \big) = \ell(M \mathbf{v}) . $$
Do đó trong cơ sở $\mathbf{f}(\mathbf{p})$, $\mathbf{v}$ ma trận của $M$ là $\begin{pmatrix} 1 & \ast \\ 0 & P'(0) \end{pmatrix}$, và $\det M = P'(0)$. Công thức Liouville (@thm:dep-liouville) cho $\det M = \exp \int_0^T \operatorname{tr} D\mathbf{f}(\gamma(t)) \, dt$, và vết của $D\mathbf{f}$ là divergence.

Cho $P'(0) < 1$, và chọn $k$ với $P'(0) < k < 1$. Với $|s|$ nhỏ, $|P(s)| \le k |s|$, nên các phép lặp $P^j(s)$ dần tới $0$ theo cấp số nhân, và khoảng cách từ các điểm cắt tới $\mathbf{p}$ cũng vậy. Giữa hai lần cắt, nghiệm chạy trong một khoảng thời gian gần $T$, và do tính liên tục của dòng nó ở gần $\Gamma$. Một nghiệm bắt đầu gần $\Gamma$ gặp $L$ gần $\mathbf{p}$ trong một khoảng thời gian gần $T$, do tính liên tục của dòng và @lem:pbt-flow-box. Vậy nó dần tới $\Gamma$. Không có quỹ đạo tuần hoàn nào khác nằm gần $\Gamma$, vì nó sẽ cho một điểm bất động thứ hai của $P$. Với $P'(0) > 1$, hãy áp dụng điều này cho $-\mathbf{f}$, có ánh xạ Poincaré là $P^{-1}$.
:::

Số $P'(0)$ không phụ thuộc vào cách chọn $\mathbf{p}$ hay $L$, vì vế phải của @eq:pbt-multiplier không phụ thuộc. Ma trận $M$ là ma trận đơn đạo của phương trình biến phân dọc theo $\gamma$, một hệ tuyến tính có hệ số tuần hoàn chu kỳ $T$. Các trị riêng của nó là các nhân tử Floquet của @def:lvar-floquet-multiplier, và chứng minh cho thấy chúng là $1$, từ hướng dọc theo quỹ đạo, và $P'(0)$. Một quỹ đạo tuần hoàn là *hyperbolic* khi $P'(0) \ne 1$.

Với @eq:pbt-polar divergence là $2 - 4r^2$, bằng $-2$ trên đường tròn đơn vị, và @eq:pbt-multiplier lại cho $P'(0) = e^{-4\pi}$. Với hình vành khăn @eq:pbt-annulus tích phân bằng $-14.066$, và với chu trình van der Pol khi $\mu = 1$, ở đó $\operatorname{div} \mathbf{f} = \mu (1 - x^2)$, nó bằng $-7.059$, nên $P'(0) \approx 8.6 \cdot 10^{-4}$ (@fig:pbt-poincare-map). Một chu trình ở lâu hơn tại nơi divergence âm thì hút nhanh hơn. Khi $P'(0) = 1$ phép thử không kết luận được, như với chu trình nửa ổn định của @exr:pbt-semistable.

## Định lý Liénard

Năm 1928 Liénard chứng minh rằng chu trình van der Pol là duy nhất, cho một lớp phương trình chứa nó. Ta phát biểu kết quả; [@hirsch2013, Chapter 12] đưa ra một chứng minh nghiên cứu ánh xạ $\alpha \mapsto \beta$ của @sec:pbt-trapping bằng các ước lượng năng lượng giống như trong @prop:pbt-van-der-pol.

::: proposition prop:pbt-lienard (Định lý Liénard)
Xét $x'' + g(x) x' + h(x) = 0$, trong đó $g$ và $h$ thuộc lớp $C^1$ trên $\mathbb{R}$, $h$ lẻ với $h(x) > 0$ khi $x > 0$, và $g$ chẵn. Đặt $G(x) = \int_0^x g$, và giả sử $G$ có đúng một không điểm dương $a$, $G < 0$ trên $(0, a)$, và $G$ dương và tăng trên $(a, \infty)$ với $G(x) \to \infty$. Khi đó hệ có đúng một quỹ đạo tuần hoàn, và nó hút mọi quỹ đạo khác điểm cân bằng $\mathbf{0}$.
:::

Phương trình van der Pol có $g(x) = \mu (x^2 - 1)$, $h(x) = x$, $G(x) = \mu (x^3/3 - x)$ và $a = \sqrt3$. Vậy với mọi $\mu > 0$ chu trình của nó là duy nhất, và mọi nghiệm khác $\mathbf{0}$ đều dần tới nó.

::: figure fig:pbt-poincare-map {fig=n4-pbt-poincare-map panels=2 width=1.0}
Ánh xạ Poincaré của hệ van der Pol với $\mu = 1$ trên nửa dương của trục $x$, tính bằng @alg:pbt-poincare-map. (a) Đồ thị của $P$ và đường chéo; điểm bất động là $s^* = 2.0086$, với $P'(s^*) \approx 8.6 \cdot 10^{-4}$. Các bậc thang cho thấy các phép lặp từ $s = 0.2$. (b) Quỹ đạo tương ứng trong mặt phẳng.
:::

## Tính ánh xạ

Ánh xạ được tính bằng cách theo các nghiệm cho tới khi chúng quay lại mặt cắt. Điểm quay về là không điểm của hàm $\mathbf{n} \cdot (\mathbf{x} - \mathbf{p})$ dọc theo một bước, và phương pháp cát tuyến tìm nó bằng cách điều chỉnh độ dài của bước cuối.

::: algorithm alg:pbt-poincare-map (Một lần quay về mặt cắt)
1. đầu vào: trường $\mathbf{f}$, một điểm $\mathbf{p}$ và một hướng $\mathbf{v}$ của mặt cắt, một tham số $s$, một bước $h > 0$ và một số bước $N$
2. $\mathbf{n} \leftarrow (-v_2, v_1)$, $g(\mathbf{x}) = \mathbf{n} \cdot (\mathbf{x} - \mathbf{p})$, $\mathbf{x} \leftarrow \mathbf{p} + s \mathbf{v}$, $t \leftarrow 0$
3. $\sigma \leftarrow$ dấu của $\mathbf{n} \cdot \mathbf{f}(\mathbf{x})$; nếu nó bằng $0$ thì dừng và báo lỗi
4. lặp lại $N$ lần:
5. $\quad$ $\mathbf{y} \leftarrow$ một bước của @alg:foe-rk4 với độ dài $h$ từ $\mathbf{x}$
6. $\quad$ nếu $\sigma g(\mathbf{x}) < 0 \le \sigma g(\mathbf{y})$: tìm $\theta \in (0, h]$ với $g = 0$ sau một bước độ dài $\theta$ từ $\mathbf{x}$ bằng phương pháp cát tuyến bắt đầu tại $0$ và $h$; trả về tham số của điểm cuối và thời gian $t + \theta$
7. $\quad$ $\mathbf{x} \leftarrow \mathbf{y}$, $t \leftarrow t + h$
8. dừng và báo lỗi: không quay về
:::

Phép thử ở bước 6 bỏ qua điểm xuất phát, nơi $g = 0$, và nó chỉ đếm những lần cắt cùng hướng với lần cắt đầu tiên. Hàm `Return` của gói Go `poincare` làm theo thuật toán này.

```go file=examples/N4/poincare/poincare.go region=return
x := c.Point(s)
fx := f(0, x)
sigma := -c.V[1]*fx[0] + c.V[0]*fx[1]
if sigma == 0 {
    return 0, 0, ErrTangent
}
sigma = math.Copysign(1, sigma)
t := 0.0
for k := 0; k < maxSteps; k++ {
    y := rk.RK4(f, 0, x, h)
    g0, g1 := sigma*c.side(x), sigma*c.side(y)
    if g0 < 0 && g1 >= 0 {
        // secant method for the step theta with side = 0
        a, b := 0.0, h
        ga, gb := g0, g1
        z := y
        for it := 0; it < 50 && math.Abs(gb) > 1e-14; it++ {
            th := b - gb*(b-a)/(gb-ga)
            z = rk.RK4(f, 0, x, th)
            a, ga = b, gb
            b, gb = th, sigma*c.side(z)
        }
        return c.coord(z), t + b, nil
    }
    x = y
    t += h
}
return 0, 0, ErrNoReturn
```

Một điểm bất động của $P$ là một không điểm của $P(s) - s$, và hàm `Cycle` tìm nó bằng phương pháp cát tuyến. Với hệ cực, các phép kiểm thử của gói khôi phục $P(s)$ từ công thức ở trên với sai số $10^{-8}$ và nhân tử $e^{-4\pi}$ với sai số $0.1\%$. Với hệ van der Pol khi $\mu = 1$, chúng tìm được chu trình qua $(2.0086, 0)$ với chu kỳ $6.6633$, và một tỉ sai phân của $P$ cho $\log P'(s^*) \approx -7.06$, khớp với giá trị $-7.059$ của @eq:pbt-multiplier.

## Dao động hồi phục

Với $\mu$ nhỏ, chu trình van der Pol gần đường tròn bán kính $2$, và chu kỳ của nó gần $2\pi$. Với $\mu$ lớn nó đổi hình dạng. Trong mặt phẳng Liénard, viết $y = \mu w$ và $F(x) = \mu \hat F(x)$ với $\hat F(x) = x^3/3 - x$. Khi đó
$$ x' = \mu \big( w - \hat F(x) \big) , \qquad w' = -x / \mu . $$
Xa đường cong $w = \hat F(x)$, biến $x$ chuyển động nhanh, với tốc độ cỡ $\mu$, trong khi $w$ chuyển động chậm, với tốc độ cỡ $1/\mu$. Vậy nghiệm nhảy theo phương nằm ngang tới đường cong rồi bò chậm dọc theo một trong các nhánh ngoài $|x| \ge 1$ của nó, cho tới khi tới một chỗ gập tại $x = \pm 1$ và nhảy sang nhánh kia. Cú nhảy từ chỗ gập $(1, -\frac23)$ đáp xuống tại $x = -2$, vì $\hat F(-2) = -\frac23$. Trên nhánh $w = \hat F(x)$ ta có $w' = (x^2 - 1) x' = -x/\mu$, nên thời gian bò từ $x = 2$ tới $x = 1$ là
$$ \mu \int_1^2 \frac{x^2 - 1}{x} \, dx = \mu \Big( \frac32 - \ln 2 \Big) . $$
Hai nhánh cho chu kỳ $T \approx (3 - 2\ln 2) \mu \approx 1.614 \mu$, và biên độ vẫn gần $2$. Những sự tích tụ chậm với sự giải phóng đột ngột như vậy được gọi là *dao động hồi phục*; van der Pol đã dùng chúng để mô hình hóa nhịp tim. @fig:pbt-relaxation cho thấy chu trình và nghiệm $x(t)$ với $\mu = 10$, ở đó chu kỳ tính được là $19.08$. Số hạng chính $16.14$ lệch khoảng $3$. Số hạng tiếp theo của khai triển là $7.014 \, \mu^{-1/3}$, đến từ thời gian ở gần các chỗ gập, và nó đưa ước lượng lên $19.4$.

::: figure fig:pbt-relaxation {fig=n4-pbt-relaxation panels=2 width=1.0}
Dao động hồi phục của phương trình van der Pol với $\mu = 10$. (a) Chu trình (màu nhấn) trong mặt phẳng của $x$ và $w = y / \mu$ đi theo các nhánh ngoài của đường bậc ba $w = x^3/3 - x$ (nét đứt) và nhảy ngang qua tại các chỗ gập. (b) Nghiệm $x(t)$ bò chậm rồi nhảy, với chu kỳ $19.08$.
:::

::: check chk:pbt-poincare-map
1. Một chu trình có $P'(0) = 0.2$. Một nghiệm ở gần cần khoảng bao nhiêu vòng để đến gần hơn $10^{-6}$ lần?
2. $\int_0^T \operatorname{div} \mathbf{f}(\gamma(t)) \, dt$ bằng bao nhiêu với một quỹ đạo đóng của một hệ Hamilton $\mathbf{x}' = J \nabla H$?
3. Tính chu kỳ mà $(3 - 2\ln 2)\mu$ dự đoán với $\mu = 5$, và so sánh nó với giá trị tính được $11.61$.
:::
