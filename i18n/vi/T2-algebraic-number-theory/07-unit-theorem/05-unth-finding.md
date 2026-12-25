---
title: "Tìm các phần tử khả nghịch"
source: content/T2-algebraic-number-theory/07-unit-theorem/05-unth-finding.md
source_hash: "27c7bdcf"
translator: agent
reviewed_by: ""
---

Ta tìm các phần tử khả nghịch như thế nào, và làm sao ta biết rằng chúng là cơ bản? Đây là hai bài toán khác nhau. Một phép tìm kiếm giải bài toán thứ nhất, và một cận dưới cho các phần tử khả nghịch giải bài toán thứ hai.

## Các phần tử khả nghịch từ hai iđêan bằng nhau

Chứng minh của @lem:unth-one-large chứa một phương pháp làm được bằng tay. Gom các phần tử có chuẩn nhỏ, phân tích các iđêan mà chúng sinh ra, và tìm hai tích của các phần tử này sinh ra cùng một iđêan. Thương của hai tích là một phần tử khả nghịch.

::: example ex:unth-cube-root-5 (Một phần tử khả nghịch của $\mathbb{Q}(\sqrt[3]5)$)
Cho $\theta = \sqrt[3]5 = 1.709\ldots$. Với $x, y, z$ hữu tỉ, chuẩn trong $\mathbb{Q}(\sqrt[3]m)$ là
$$ \operatorname{N}(x + y\theta + z\theta^2) = x^3 + my^3 + m^2z^3 - 3mxyz . $$ {#eq:unth-pure-norm}
Vậy $\operatorname{N}(\theta - 1) = 4$ và $\operatorname{N}(3 - \theta^2) = 27 - 25 = 2$. Theo Chương 2, vành $\mathcal{O}_K$ là $\mathbb{Z}[\theta]$ (@prop:nrmd-pure-cubic). Modulo $2$ ta có $x^3 - 5 = (x - 1)(x^2 + x + 1)$, nên có hai iđêan nguyên tố trên $2$: $\mathfrak{p}$ có chuẩn $2$ với $\theta \equiv 1$, và $\mathfrak{q}$ có chuẩn $4$ (@thm:ramk-kummer-dedekind). Iđêan $(3 - \theta^2)$ có chuẩn $2$ là $\mathfrak{p}$. Iđêan $(\theta - 1)$ có chuẩn $4$ là $\mathfrak{p}^2$ hoặc $\mathfrak{q}$, và $\theta - 1 \in \mathfrak{p}$, nên nó là $\mathfrak{p}^2$. Do đó
$$ \varepsilon = \frac{\theta - 1}{(3 - \theta^2)^2} = 41 + 24\theta + 14\theta^2 = 122.975\ldots $$
là một phần tử khả nghịch.
:::

Hai phần tử có chuẩn $4$ và $2$ đã cho một phần tử khả nghịch có các hệ số lớn hơn nhiều. Điều này là điển hình: các phần tử khả nghịch có thể lớn khi các phần tử có chuẩn nhỏ là nhỏ.

$\varepsilon$ có cơ bản không? Cho $\varepsilon_1 > 1$ là phần tử khả nghịch cơ bản. Khi đó $\varepsilon = \varepsilon_1^k$ với $k \geq 1$. Nếu ta biết một số $A$ với $\varepsilon_1 > A$ thì $A^k < \varepsilon$, và chỉ còn hữu hạn $k$ để kiểm tra.

## Một cận dưới cho một phần tử khả nghịch bậc ba

Cho $K$ là một trường bậc ba có một phép nhúng thực. Ta xem $K$ là một trường con của $\mathbb{R}$. Ký số là $(1, 1)$, nên $r = 1$ và $d_K < 0$. Nếu một phần tử khả nghịch $u > 1$ là nhỏ thì các liên hợp của nó cũng nhỏ, và biệt thức của $\mathbb{Z}[u]$ là nhỏ. Nhưng biệt thức này là một bội của $d_K$.

::: lemma lem:unth-artin (Cận Artin) {lean="none: cận Artin cho biệt thức qua một phần tử khả nghịch là một ước lượng thực dài mà Mathlib không có"}
Cho $K \subset \mathbb{R}$ là một trường bậc ba với $d_K < 0$, và cho $u > 1$ là một phần tử khả nghịch của $K$. Khi đó
$$ \lvert d_K\rvert < 4u^3 + 24 . $$
:::

Để chứng minh, viết hai liên hợp kia của $u$ là $x^{-1}e^{\pm i\varphi}$ với $x = \sqrt u$. Khi đó biệt thức của $\mathbb{Z}[u]$ là một hàm của $x$ và $\varphi$, và giá trị lớn nhất theo $\varphi$ cho cận này. @exr:unth-artin yêu cầu các bước. Ta đặt
$$ A_K = \Bigl( \frac{\lvert d_K\rvert - 24}4 \Bigr)^{1/3} $$ {#eq:unth-artin-bound}
với $\lvert d_K\rvert > 24$. Bổ đề nói rằng mọi phần tử khả nghịch $u > 1$ lớn hơn $A_K$. Nếu $u$ là một lũy thừa $\varepsilon_1^k$ của phần tử khả nghịch cơ bản với $k \geq 2$ thì
$$ u > A_K^k \geq A_K^2, \qquad \varepsilon_1 = u^{1/k} \leq \sqrt u . $$ {#eq:unth-artin-power}
Bước tới $A_K^2$ cần $A_K \geq 1$, tức là $\lvert d_K\rvert \geq 28$. Vậy một phần tử khả nghịch $u$ với $1 < u \leq A_K^2$ là cơ bản.

::: example ex:unth-pure-cubics (Ba trường bậc ba thuần túy)
1. Cho $K = \mathbb{Q}(\sqrt[3]2)$. Ở đây $d_K = -108$ (@ex:nrmd-cube-root-10), nên $A_K = 21^{1/3} = 2.758\ldots$ và $A_K^2 = 7.61\ldots$. Phần tử khả nghịch $1 + \sqrt[3]2 + \sqrt[3]4 = 3.847\ldots$ nhỏ hơn $A_K^2$. Vậy nó là phần tử khả nghịch cơ bản, và $R_K = \log 3.847\ldots = 1.347\ldots$.
2. Cho $K = \mathbb{Q}(\sqrt[3]7)$. Theo @prop:nrmd-pure-cubic, $d_K = -27 \cdot 49 = -1323$, vì $7 \not\equiv \pm1 \pmod 9$. Vậy $A_K = (1299/4)^{1/3} = 6.87\ldots$ và $A_K^2 = 47.24\ldots$. Phần tử khả nghịch $4 + 2\sqrt[3]7 + \sqrt[3]{49} = 11.485\ldots$ là nghịch đảo của $2 - \sqrt[3]7$, và nó nhỏ hơn $A_K^2$. Vậy nó là phần tử khả nghịch cơ bản, và $R_K = 2.441\ldots$.
3. Cho $K = \mathbb{Q}(\sqrt[3]5)$, với $d_K = -675$ và $A_K = 5.45\ldots$. Với $\varepsilon = 122.97\ldots$ của @ex:unth-cube-root-5, cận này vẫn để lại việc phải làm: $A_K^2 < \varepsilon < A_K^3 = 162.75$. Vậy $\varepsilon$ là $\varepsilon_1$ hoặc $\varepsilon_1^2$ với phần tử khả nghịch cơ bản $\varepsilon_1$. Modulo $11$, số $\theta$ có thể là $3$, vì $3^3 = 27 \equiv 5$. Vậy có một đồng cấu vành $\mathbb{Z}[\theta] \to \mathbb{Z}/11\mathbb{Z}$ với $\theta \mapsto 3$. Nó đưa $\varepsilon$ tới $41 + 72 + 126 \equiv 8$. Các bình phương modulo $11$ là $0, 1, 3, 4, 5, 9$, nên $\varepsilon$ không phải là bình phương. Do đó $\varepsilon$ là cơ bản, và $R_K = 4.811\ldots$.
:::

@fig:unth-cubic cho thấy các phần tử khả nghịch của trường thứ nhất tại cả hai phép nhúng.

::: figure fig:unth-cubic {fig=t2-unth-cubic width=0.85}
Các lũy thừa $\varepsilon^k$ của phần tử khả nghịch cơ bản của $\mathbb{Q}(\sqrt[3]2)$. Bên trái là $\log\varepsilon^k$ tại phép nhúng thực. Bên phải là các điểm $\sigma_2(\varepsilon^k)$ trong mặt phẳng phức với $k = -2, \dots, 2$. Điểm gần $0$ nhất ứng với $k = 2$. Chúng quay quanh $0$ và đi xa khỏi nó khi $\varepsilon^k$ nhỏ dần, vì $\lvert\sigma_2(\varepsilon^k)\rvert^2 = \varepsilon^{-k}$.
:::

Cận này không nói gì với $\lvert d_K\rvert \leq 24$. Có một trường hợp như vậy mà ta dùng: nghiệm $a = 1.324\ldots$ của $x^3 - x - 1$ là một phần tử khả nghịch trong trường có $d_K = -23$. @exr:unth-minus-23 chứng tỏ rằng $a$ là cơ bản. Vậy ở đó $R_K = \log a = 0.281\ldots$.

## Một phép tìm kiếm

Với các trường $\mathbb{Q}(\sqrt[3]m)$, bây giờ ta có một phương pháp đầy đủ. Cho $\theta = \sqrt[3]m$, và viết một phần tử của $\mathcal{O}_K$ trong cơ sở nguyên $1, \theta, \omega$ của @prop:nrmd-pure-cubic là $\alpha = x + y\theta + c\omega$. Với một phần tử khả nghịch $u > 1$, các liên hợp phức có giá trị tuyệt đối $u^{-1/2} < 1$. Điều này chỉ để lại một ít cặp $(x, y)$ cho mỗi $c$. Vết của $\alpha\theta$ là $Tc$ với một số nguyên dương $T$, vì $1 \cdot \theta$ và $\theta \cdot \theta$ có vết $0$. Với một phần tử khả nghịch $u > 1$, nó lệch số thực $u\theta$ ít hơn $2\theta$. Vậy
$$ \frac{\theta(u - 2)}T < c < \frac{\theta(u + 2)}T . $$ {#eq:unth-column}
Phép tìm kiếm đi qua $c = 1, 2, 3, \dots$ và dừng ở phần tử khả nghịch $u > 1$ đầu tiên mà nó tìm được. Cận Artin chứng minh rằng phần tử khả nghịch này là cơ bản. Trước hết, $\lvert d_K\rvert \geq 108$ với mọi trường này. Thật vậy, $\lvert d_K\rvert$ là $27h^2k^2$ hoặc $3h^2k^2$ với $m = hk^2$. Với $hk \leq 5$, số $m$ là $2, 3, 4, 5, 9$ hoặc $25$, và không số nào trong đó là $\pm1$ modulo $9$. Vậy phần tử khả nghịch cơ bản là $\varepsilon_1 > 21^{1/3} > 2.7$, và hệ số $c$ của nó dương. Nếu $u = \varepsilon_1^k$ với $k \geq 2$ thì $u > 7$ và $\varepsilon_1 \leq \sqrt u$. Với $u > 7$ ta có $\sqrt u + 2 < u - 2$. Theo @eq:unth-column, khi đó hệ số của $\varepsilon_1$ nhỏ hơn hệ số của $u$, nên phép tìm kiếm đã phải dừng ở $\varepsilon_1$.

::: algorithm alg:unth-cubic (Phần tử khả nghịch cơ bản của một trường bậc ba thuần túy) {lean="none: thuật toán xác nhận phần tử khả nghịch bằng cận Artin, mà Mathlib không có"}
Đầu vào: một số nguyên $m \geq 2$ không có ước lập phương. Đầu ra: phần tử khả nghịch cơ bản $\varepsilon_1 > 1$ của $\mathbb{Q}(\sqrt[3]m)$. Chương trình dùng các số dấu phẩy động để chọn các ứng viên, và kiểm tra mỗi chuẩn bằng các số nguyên.

```go file=examples/T2/units/units.go region=cubic
// Fundamental returns the fundamental unit of the field of t, the cube root
// of the cube-free number m > 1. The third basis element is
// (p + q*t + t^2/k)/s.
func Fundamental(m int64) Elem {
    _, k := split(m)
    p, q, s := int64(0), int64(0), int64(1)
    if m%9 == 1 {
        p, q, s = k, k, 3
    } else if m%9 == 8 {
        p, q, s = k, -k, 3
    }
    t, d := math.Cbrt(float64(m)), k*s
    for c := int64(1); ; c++ {
        // The conjugate is X + Y*t*w + Z*t^2*w^2 with a cube root of unity w.
        z := float64(c) / float64(d)
        y0 := z*t - float64(c*q)/float64(s) // near this y the imaginary part is 0
        for y := math.Ceil(y0 - 1.2/t); y <= y0+1.2/t; y++ {
            Y := y + float64(c*q)/float64(s)
            x0 := (Y*t+z*t*t)/2 - float64(c*p)/float64(s)
            for x := math.Ceil(x0 - 1); x <= x0+1; x++ {
                X := x + float64(c*p)/float64(s)
                re, im := X-(Y*t+z*t*t)/2, (Y-z*t)*t*math.Sqrt(3)/2
                u := X + Y*t + z*t*t
                if u <= 1 || (re*re+im*im)*u > 4 { // the exact value is 1
                    continue
                }
                e := Elem{int64(x)*d + c*k*p, int64(y)*d + c*k*q, c, d}
                if e.IsUnit(m) {
                    return e
                }
            }
        }
    }
}
```
:::

Phép tìm kiếm kết thúc, vì các phần tử khả nghịch tồn tại theo @thm:unth-dirichlet. Nó có thể chậm, vì số bước tăng theo $\varepsilon_1$ chứ không theo số chữ số của nó. Với $m = 23$ nó sẽ cần $267901370$ bước, và với $m = 29$ khoảng $10^{16}$ bước (@exr:unth-pure-table). Các phương pháp cho các trường lớn kết hợp nhiều hệ thức giữa các iđêan, như trong ví dụ của ta với $\sqrt[3]5$. Chúng tìm nhóm lớp và các phần tử khả nghịch cùng một lúc [@cohen1993].

::: check chk:unth-finding
1. Trong $\mathbb{Z}[\sqrt{10}]$, tính chuẩn của $4 + \sqrt{10}$ và $2 + \sqrt{10}$. Bạn có thể tạo ra một phần tử khả nghịch từ chúng không?
2. Chứng tỏ rằng $\sqrt[3]9 - 2$ cho phần tử khả nghịch cơ bản của $\mathbb{Q}(\sqrt[3]3)$. Ở đây $d_K = -243$.
3. Cho $K$ là một trường bậc ba với $d_K = -200$ và cho $u = 13.5$, đã làm tròn, là một phần tử khả nghịch. Theo @lem:unth-artin, những lũy thừa $u = \varepsilon_1^k$ nào là có thể?
:::
