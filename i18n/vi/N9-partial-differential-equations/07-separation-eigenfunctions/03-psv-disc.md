---
title: "Hình tròn và cái trống"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/03-psv-disc.md
source_hash: "3fb7a025"
translator: agent
reviewed_by: ""
---

## Phương trình Bessel

Cho $B$ là hình tròn đơn vị trong $\mathbb{R}^2$. Trong tọa độ cực
$$ \Delta u = u_{rr} + \frac1r u_r + \frac{1}{r^2} u_{\theta\theta} . $$ {#eq:psv-polar}
Ta tìm các tích $u = R(r) \Theta(\theta)$ với $-\Delta u = \lambda u$ và $u = 0$ khi $r = 1$. Nhân với $\frac{r^2}{R\Theta}$ và tách biến:
$$ \frac{r^2 R'' + r R'}{R} + \lambda r^2 = -\frac{\Theta''}{\Theta} = m^2 . $$
Vì $\Theta$ có chu kỳ $2\pi$ nên $m$ là một số nguyên $\ge 0$ và $\Theta$ là một tổ hợp của $\cos m\theta$ và $\sin m\theta$. Phương trình cho $R$ là
$$ r^2 R'' + r R' + (\lambda r^2 - m^2) R = 0 . $$ {#eq:psv-radial}
Với $\lambda > 0$ và $x = \sqrt\lambda \, r$, đây là phương trình Bessel cấp $m$. Vậy phương trình của @sec:frob-bessel đến từ hình tròn, và $R(r) = J_m(\sqrt\lambda \, r)$ là một nghiệm. Đường biên đòi hỏi $J_m(\sqrt\lambda) = 0$. Cho $j_{m,1} < j_{m,2} < \cdots$ là các không điểm dương của $J_m$. Có vô số không điểm như vậy (@sec:frob-bessel-zeros), và @fig:psv-bessel cho thấy những không điểm đầu tiên.

::: figure fig:psv-bessel {fig=n9-psv-bessel width=0.8}
Các hàm Bessel $J_0$, $J_1$ và $J_2$ trên $[0, 12]$ cùng các không điểm của chúng. Các không điểm đầu tiên là $j_{0,1} = 2.40483$, $j_{1,1} = 3.83171$ và $j_{2,1} = 5.13562$.
:::

::: theorem thm:psv-disc (Các hàm riêng của hình tròn) {lean="none: Mathlib has no Bessel functions and no zeros of them"}
1. Với mỗi số nguyên $m \ge 0$, các hàm $R_{m,k}(r) = J_m(j_{m,k} r)$, $k \ge 1$, trực giao và đầy đủ trong không gian $H$ gồm các hàm $f$ trên $(0, 1)$ có $\int_0^1 f^2 \, r \, dr < \infty$, với tích vô hướng $\int_0^1 f g \, r \, dr$. Hơn nữa
$$ \int_0^1 J_m(j_{m,k} r)^2 \, r \, dr = \tfrac12 J_{m+1}(j_{m,k})^2 . $$ {#eq:psv-bessel-norm}
2. Các hàm $J_m(j_{m,k} r) \cos m\theta$ với $m \ge 0$ và $J_m(j_{m,k} r) \sin m\theta$ với $m \ge 1$, trong đó $k \ge 1$, trực giao và đầy đủ trong $L^2(B)$.
3. Mỗi hàm $u$ trong phần 2 có đạo hàm mọi cấp trên $\mathbb{R}^2$. Nó triệt tiêu trên $\partial B$ và thỏa mãn $-\Delta u = j_{m,k}^2 u$.
:::

Phương trình @eq:psv-radial kỳ dị tại $r = 0$, nên định lý khai triển của @sec:strm-expansion không áp dụng được. Điều kiện biên tại $0$ được thay bằng “$R$ bị chặn”. Chứng minh dài, nên đây là kế hoạch.

1. Viết bài toán $-(rR')' + \frac{m^2}{r} R = r f$, $R$ bị chặn, $R(1) = 0$, dưới dạng $R = A_m f$ với một toán tử tích phân.
2. Chứng minh rằng $A_m$ compact, tự liên hợp và đơn ánh trên $H$.
3. Tìm các hàm riêng của nó: chúng là các $R_{m,k}$. Định lý phổ cho phần 1.
4. Chuyển sang hình tròn bằng các hệ số Fourier theo $\theta$.

::: proof
*Bước 1.* Các nghiệm của $(rR')' = \frac{m^2}{r} R$ là $r^m$ và $r^{-m}$, hoặc $1$ và $\log r$ khi $m = 0$. Một trong hai nghiệm bị chặn tại $0$, và một tổ hợp triệt tiêu tại $1$. Với $0 < r, s < 1$, đặt $a = \min(r, s)$, $b = \max(r, s)$ và
$$ G_m(r, s) = \frac{1}{2m} a^m ( b^{-m} - b^m ) \quad (m \ge 1) , \qquad G_0(r, s) = -\log b . $$ {#eq:psv-disc-green}
Đặt $(A_m f)(r) = \int_0^1 G_m(r, s) f(s) \, s \, ds$ với $f \in H$. Theo bất đẳng thức Cauchy-Schwarz, $\int_0^r s |f| \, ds \le \frac{r}{\sqrt2} \lVert f \rVert$, nên các tích phân dưới đây tồn tại. Với $u = A_m f$ và $m \ge 1$, ta có
$$ u(r) = \frac{r^{-m} - r^m}{2m} \int_0^r s^{m+1} f(s) \, ds + \frac{r^m}{2m} \int_r^1 (s^{-m} - s^m) \, s f(s) \, ds , $$ {#eq:psv-disc-solve}
và $u(r) = -\log r \int_0^r s f \, ds - \int_r^1 s \log s \, f \, ds$ khi $m = 0$. Lấy đạo hàm. Các số hạng chứa $f(r)$ triệt tiêu nhau trong $u'$, với hầu hết $r$. Phần còn lại liên tục và $u$ là tích phân của nó, nên $u$ thuộc lớp $C^1$. Đạo hàm cấp hai tồn tại với hầu hết $r$:
$$ (r u')' = \frac{m^2}{r} u - r f , \qquad u(1) = 0 . $$ {#eq:psv-disc-ode}

*Dáng điệu tại $0$.* Hàm $u$ bị chặn. Khi $m \ge 1$, tích phân thứ nhất trong @eq:psv-disc-solve không vượt quá $r^{m+1} \lVert f \rVert$. Tích phân thứ hai không vượt quá $\big( \int_r^1 s^{1-2m} ds \big)^{1/2} \lVert f \rVert$. Đại lượng này không vượt quá $r^{1-m} \lVert f \rVert$ khi $m \ge 2$ và $|\log r|^{1/2} \lVert f \rVert$ khi $m = 1$. Khi $m = 0$, ta dùng $r |\log r| \le 1$ và $\int_0^1 s \log^2 s \, ds < \infty$.

*Bước 2.* Ta có $0 \le G_m \le \frac{1}{2m}$ khi $m \ge 1$, và $\int_0^1 \int_0^1 \log^2 (\max(r, s)) \, r s \, dr \, ds < \infty$. Ánh xạ $f \mapsto \sqrt r f$ biến $H$ lên $L^2(0, 1)$ và bảo toàn chuẩn. Nó biến $A_m$ thành toán tử tích phân với nhân $\sqrt{rs} \, G_m(r, s)$, một nhân bình phương khả tích, thực và đối xứng. Vậy $A_m$ tự liên hợp, và nó compact theo @thm:cst-hilbert-schmidt-kernel và @prop:cst-hs-compact. Nếu $A_m f = 0$ thì @eq:psv-disc-ode cho $r f = 0$ hầu khắp nơi, nên $f = 0$. Do đó $A_m$ đơn ánh.

*Bước 3, mỗi hàm riêng là một $R_{m,k}$ nào đó.* Cho $A_m f = \mu f$ với $f \ne 0$. Khi đó $\mu \ne 0$, và $f = \frac1\mu A_m f$ bị chặn và liên tục. Theo @eq:psv-disc-ode, hàm này thuộc lớp $C^2$ trên $(0, 1]$ và giải @eq:psv-radial với $\lambda = \frac1\mu$, và $f(1) = 0$. Một nghiệm của @eq:psv-radial là chuỗi lũy thừa
$$ f_1(r) = r^m \sum_{i=0}^\infty \frac{m!}{i! \, (i + m)!} \Big( -\frac{\lambda r^2}{4} \Big)^i . $$ {#eq:psv-regular-solution}
Với một nghiệm khác $f_2$, độc lập với $f_1$, định thức Wronski là $f_1 f_2' - f_1' f_2 = \frac{c}{r}$ với $c \ne 0$. Vậy $\big( \frac{f_2}{f_1} \big)' = \frac{c}{r f_1^2}$ gần $0$. Ở đây $f_1$ gần với $r^m$, nên $\frac{f_2}{f_1}$ tăng như $r^{-2m}$, hoặc như $|\log r|$ khi $m = 0$. Do đó $f_2$ không bị chặn trong cả hai trường hợp. Vì vậy $f$ là một bội của $f_1$. Nếu $\lambda < 0$, mọi số hạng của @eq:psv-regular-solution đều $\ge 0$ và số hạng đầu dương, nên $f_1(1) > 0$, điều này bị loại trừ. Vậy $\lambda > 0$, $f_1$ là một bội của $J_m(\sqrt\lambda \, r)$, và $\sqrt\lambda$ là một không điểm của $J_m$.

*Bước 3, mỗi $R_{m,k}$ là một hàm riêng.* Đặt $j = j_{m,k}$, $R = R_{m,k}$ và $v = j^2 A_m R - R$. Theo @eq:psv-disc-ode và @eq:psv-radial, $(rv')' = \frac{m^2}{r} v$. Hàm $v$ bị chặn, nên $v = C r^m$, và $v(1) = 0$ cho $v = 0$. Vậy $A_m R = j^{-2} R$. Các hàm riêng ứng với các trị riêng khác nhau thì trực giao, mỗi không gian riêng có số chiều $1$, và $A_m$ đơn ánh. Theo @thm:cst-spectral, các $R_{m,k}$ đầy đủ trong $H$.

*Chuẩn.* Nhân $r(rR')' + (j^2 r^2 - m^2) R = 0$ với $2R'$. Điều này cho $\big( (rR')^2 \big)' + (j^2 r^2 - m^2)(R^2)' = 0$. Lấy tích phân từ $0$ đến $1$, với số hạng thứ hai lấy tích phân từng phần. Các số hạng biên chứa $R^2$ triệt tiêu, vì $R(1) = 0$ và $m R(0) = 0$. Vậy $R'(1)^2 = 2 j^2 \int_0^1 R^2 \, r \, dr$. Theo @eq:frob-bessel-derivative, $J_m'(j) = -J_{m+1}(j)$ tại một không điểm $j$ của $J_m$, nên $R'(1)^2 = j^2 J_{m+1}(j)^2$.

*Bước 4.* Tính trực giao suy ra từ các tích phân theo $\theta$ và từ phần 1. Cho $f \in L^2(B)$ trực giao với mọi hàm trong phần 2. Theo định lý Fubini trong tọa độ cực, $\alpha_m(r) = \int_0^{2\pi} f(r, \theta) \cos m\theta \, d\theta$ tồn tại với hầu hết $r$. Theo bất đẳng thức Cauchy-Schwarz, hàm này nằm trong $H$. Nó trực giao với mọi $R_{m,k}$, nên $\alpha_m = 0$ hầu khắp nơi. Điều tương tự đúng với $\sin m\theta$. Vậy với hầu hết $r$, mọi hệ số Fourier của $f(r, \cdot) \in L^2(0, 2\pi)$ đều triệt tiêu. Theo @thm:hilb-trig-complete, $f(r, \cdot) = 0$ hầu khắp nơi, và $f = 0$ trong $L^2(B)$.

*Phần 3.* Hàm $r^m \cos m\theta$ là phần thực của $(x + iy)^m$, và $r^m \sin m\theta$ là phần ảo. Theo @eq:frob-bessel-series, $J_m(jr)$ bằng $r^m$ nhân một chuỗi lũy thừa theo $r^2 = x^2 + y^2$ hội tụ khắp nơi. Vậy $u$ trơn trên $\mathbb{R}^2$. Phương trình đúng khi $r > 0$ nhờ phép tách biến, và đúng tại $0$ nhờ tính liên tục.
:::

Dữ kiện trong mặt phẳng cần thêm một nhận xét. Với $\lambda = 0$, các tích là $r^m \cos m\theta$ và $r^m \sin m\theta$, và chúng điều hòa. Với chúng, phương trình $\Delta u = 0$ trong hình tròn được giải bằng chuỗi Fourier của các giá trị biên, như @exr:psv-disc-data cho thấy. Đó lại là công thức Poisson.

## Các âm của một cái trống

Một cái trống bán kính $a$ với tốc độ sóng $c$ chuyển động theo $u_{tt} = c^2 \Delta u$ và $u = 0$ tại vành trống. Các tích $J_m\big( j_{m,k} \frac ra \big) \cos m\theta \, \cos \omega t$ giải bài toán này khi $\omega = \frac{c}{a} \, j_{m,k}$. @fig:psv-drum cho thấy sáu tích thấp nhất trong số đó. Trong hình, $m$ đường kính và $k - 1$ đường tròn tạo thành tập nút.

::: figure fig:psv-drum {fig=n9-psv-drum width=0.95}
Sáu dạng dao động $J_m(j_{m,k} r) \cos m\theta$ của hình tròn đơn vị theo thứ tự các âm của chúng, với $(m, k) = (0,1)$, $(1,1)$, $(2,1)$, $(0,2)$, $(3,1)$, $(1,2)$. Con số bên dưới là tỉ số $\frac{j_{m,k}}{j_{0,1}}$. Phần sẫm màu là dương, phần sáng màu là âm.
:::

::: example ex:psv-drum (Một cái trống không có cao độ rõ ràng)
Bốn âm thấp nhất có các tần số $1$, $1.5933$, $2.1355$ và $2.2954$ theo đơn vị là tần số thấp nhất, bằng $\frac{2.40483 \, c}{2\pi a}$. Với một dây, các số này là $1, 2, 3, 4$. Chuyển động của một dây là tuần hoàn, nhưng các tỉ số của một cái trống không phải là những phân số đơn giản, nên tai không tìm được chu kỳ chung. Âm $1$ đến từ một dạng dao động không có đường nút. Một cú gõ vào tâm chỉ kích thích các dạng dao động với $m = 0$, vì các dạng còn lại triệt tiêu ở đó.
:::

## Tính các không điểm

::: algorithm alg:psv-bessel-zeros (Các không điểm của một hàm Bessel)
Đầu vào: một số nguyên $m \ge 0$ và một cận $x_{\max}$. Đầu ra: mọi không điểm của $J_m$ trong $(0, x_{\max}]$ theo thứ tự tăng dần.

1. Đi từ $x = 0$ với các bước độ dài $1$ và tính $J_m$ tại mỗi điểm. Gần $0$, dấu của $J_m$ là dương.
2. Trong mỗi bước có sự đổi dấu, chia đôi khoảng cho tới khi độ dài của nó nhỏ hơn $10^{-13} x$, và giữ lại nửa có sự đổi dấu. Thêm điểm giữa vào danh sách.
:::

Một bước độ dài $1$ chứa nhiều nhất một không điểm. Khi $m \ge 1$, các không điểm cách nhau ít nhất $\pi$ (@sec:frob-bessel-zeros). Khi $m = 0$, chuỗi cho $J_0 > 1 - \frac{x^2}{4} \ge 0$ trên $(0, 2]$. Khi $x > 2$, hệ số trong @eq:frob-bessel-normal không vượt quá $1 + \frac{1}{16}$, nên cũng nhờ phép so sánh đó, các không điểm cách nhau hơn $3$.

```go file=examples/N9/eigen/eigen.go region=zeros
// Zeros returns the zeros of the Bessel function J_m in (0, max].
func Zeros(m int, max float64) []float64 {
    var zeros []float64
    for a := 0.0; a < max; a++ {
        l, r := a, math.Min(a+1, max)
        positive := math.Jn(m, l) >= 0
        if (math.Jn(m, r) >= 0) == positive {
            continue
        }
        for r-l > 1e-13*r {
            c := (l + r) / 2
            if (math.Jn(m, c) >= 0) == positive {
                l = c
            } else {
                r = c
            }
        }
        zeros = append(zeros, (l+r)/2)
    }
    return zeros
}
```

::: check chk:psv-disc
1. Ba trị riêng khác nhau thấp nhất của một hình tròn bán kính $2$ là những số nào, và bội của chúng là bao nhiêu?
2. Vì sao cần điều kiện “$R$ bị chặn gần $0$”, và chứng minh dùng nó ở đâu?
3. Khai triển $f = 1$ theo các hàm $J_0(j_{0,k} r)$. Hãy dùng $\big( x J_1(x) \big)' = x J_0(x)$.
4. Một cái trống có âm thấp nhất $100$ Hz được thay bằng một cái trống có bán kính gấp đôi và cùng $c$. Tìm hai âm thấp nhất của nó.
:::
