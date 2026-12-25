---
title: "Giá trị trung bình"
source: content/N9-partial-differential-equations/03-laplace-equation/02-plp-mean-values.md
source_hash: "b6501eee"
translator: agent
reviewed_by: ""
---

## Định lý divergence trong $\mathbb{R}^n$

Cho $V$ là một tập mở bị chặn trong $\mathbb{R}^n$ có biên trơn, và cho $\nu$ là pháp tuyến đơn vị hướng ra ngoài của nó. Cho $F$ là một trường vectơ lớp $C^1$ trên một tập mở chứa bao đóng $\bar V$. Khi đó
$$ \int_V \operatorname{div} F \, dx = \int_{\partial V} F \cdot \nu \, dS . $$ {#eq:plp-divergence}
Ở đây $dS$ là độ đo mặt của biên, một tập có số chiều $n - 1$. Đây là [[divergence-theorem|định lý divergence]]. N2 phát biểu nó cho các khối trong $\mathbb{R}^3$ ở @thm:gauss-general, và nói rằng nó đúng trong $\mathbb{R}^n$. Ta dùng dạng tổng quát mà không chứng minh. Cuốn sách này dùng nó từ đây trở đi, và các chứng minh của chương này chỉ dùng nó cho các hình cầu. Với $F = \nabla u$ ta có $\operatorname{div} F = \Delta u$ và $F \cdot \nu = \partial_\nu u$, tức là đạo hàm theo hướng pháp tuyến.

Trên mặt cầu $\partial B(x, r)$, độ đo $dS$ bằng $r^{n-1}$ nhân với độ đo $\sigma$ của mặt cầu đơn vị $S^{n-1}$ (@def:cvar-surface-measure). Với $f$ liên tục,
$$ \int_{\partial B(x, r)} f \, dS = r^{n-1} \int_{S^{n-1}} f(x + r\xi) \, d\sigma(\xi) . $$ {#eq:plp-sphere-scaling}
Với $f = 1$, diện tích bằng $n \omega_n r^{n-1}$.

## Trung bình trên mặt cầu

::: definition def:plp-spherical-mean (Trung bình cầu)
Cho $u$ liên tục trên mặt cầu $\partial B(x, r)$ với $r > 0$. **Trung bình cầu** của $u$ trên mặt cầu đó là
$$ M_u(x, r) = \frac{1}{n \omega_n} \int_{S^{n-1}} u(x + r\xi) \, d\sigma(\xi) = \frac{1}{n \omega_n r^{n-1}} \int_{\partial B(x, r)} u \, dS . $$ {#eq:plp-spherical-mean}
Nếu $u$ xác định tại $x$, ta đặt $M_u(x, 0) = u(x)$.
:::

::: lean def:plp-spherical-mean
:::

Nếu $u$ liên tục trên $\bar B(x, R)$ thì $M_u(x, r)$ là một hàm liên tục của $r \in [0, R]$. Thật vậy, $u$ liên tục đều trên hình cầu compact này. Vậy khi $r$ thay đổi ít hơn một số $\delta$ nào đó, $u(x + r\xi)$ thay đổi ít hơn $\varepsilon$, đồng thời với mọi $\xi$.

::: lemma lem:plp-mean-derivative (Đạo hàm của trung bình) {lean="none: Mathlib has no derivative of the spherical mean in the radius and no Gauss divergence theorem on a ball"}
Cho $u$ lớp $C^2$ trên một tập mở chứa $\bar B(x, R)$. Với $0 < r < R$,
$$ \frac{\partial}{\partial r} M_u(x, r) = \frac{1}{n \omega_n r^{n-1}} \int_{B(x, r)} \Delta u \, dy . $$ {#eq:plp-mean-derivative}
:::

::: proof
Đạo hàm của $u(x + r\xi)$ theo $r$ là $\nabla u(x + r\xi) \cdot \xi$. Đạo hàm này liên tục trên tập compact $[0, R] \times S^{n-1}$, nên bị chặn bởi một hằng số. Độ đo $\sigma$ hữu hạn. Vậy @thm:mct-parameter-derivative cho phép lấy đạo hàm dưới dấu tích phân, và
$$ \frac{\partial}{\partial r} M_u(x, r) = \frac{1}{n \omega_n} \int_{S^{n-1}} \nabla u(x + r\xi) \cdot \xi \, d\sigma(\xi) = \frac{1}{n \omega_n r^{n-1}} \int_{\partial B(x, r)} \nabla u \cdot \nu \, dS , $$
vì $\nu = \xi$ tại điểm $x + r\xi$. Định lý divergence @eq:plp-divergence cho hình cầu và $F = \nabla u$ cho ta khẳng định.
:::

::: theorem thm:plp-mean-value (Tính chất giá trị trung bình) {lean="none: thư viện này chỉ có trung bình trên đường tròn trong mặt phẳng, chưa có trường hợp `ℝⁿ` và chiều đảo"}
Cho $u$ lớp $C^2$ trên tập mở $U \subseteq \mathbb{R}^n$.

1. Nếu $u$ điều hòa trên $U$ thì với mỗi hình cầu đóng $\bar B(x, r) \subseteq U$
$$ u(x) = M_u(x, r) = \frac{1}{\omega_n r^n} \int_{B(x, r)} u \, dy . $$ {#eq:plp-mean-value}
2. Nếu $u(x) = M_u(x, r)$ với mỗi hình cầu đóng $\bar B(x, r) \subseteq U$ thì $u$ điều hòa trên $U$.

Công thức @eq:plp-mean-value cũng đúng nếu $u$ liên tục trên $\bar B(x, r)$ và điều hòa trên $B(x, r)$.
:::

::: proof
*Phần 1.* Hình cầu đóng là compact, nên có một hình cầu lớn hơn $\bar B(x, R)$ với $R > r$ nằm trong $U$. Theo @lem:plp-mean-derivative, đạo hàm của $s \mapsto M_u(x, s)$ bằng $0$ trên $(0, R)$. Vậy trung bình là hằng trên khoảng đó. Khi $s \to 0$, trung bình dần tới $u(x)$, và do đó $M_u(x, s) = u(x)$ với $0 < s < R$. Với hình cầu, tọa độ cực quanh $x$ (@thm:cvar-polar) cho
$$ \int_{B(x, r)} u \, dy = \int_0^r n \omega_n s^{n-1} M_u(x, s) \, ds = u(x) \int_0^r n \omega_n s^{n-1} \, ds = \omega_n r^n u(x) . $$ {#eq:plp-ball-from-spheres}

*Khẳng định cuối.* Với $0 < s < r$, phần 1 áp dụng cho tập mở $B(x, r)$ cho $M_u(x, s) = u(x)$. Cho $s \to r$. Trung bình liên tục theo $s \in [0, r]$, nên $M_u(x, r) = u(x)$. Khi đó @eq:plp-ball-from-spheres đúng như trước.

*Phần 2.* Giả sử $\Delta u(x) > 0$ tại một điểm $x \in U$ nào đó. Do tính liên tục, $\Delta u > 0$ trên một hình cầu $B(x, R)$ với $\bar B(x, R) \subseteq U$. Theo @lem:plp-mean-derivative, trung bình $M_u(x, r)$ tăng ngặt khi $0 < r < R$. Nhưng theo giả thiết nó có giá trị hằng $u(x)$. Đây là một mâu thuẫn. Nếu $\Delta u(x) < 0$, ta dùng $-u$.
:::

Trong mặt phẳng, công thức thứ nhất là @thm:harm-mean-value. @fig:plp-mean-value cho thấy một ví dụ.

::: figure fig:plp-mean-value {fig=n9-plp-mean-value width=0.95}
Hàm điều hòa $u = e^x \cos y$. (a) Các đường mức, và đường tròn tâm $(0.3, 0.4)$ bán kính $1$. (b) Các giá trị của $u$ dọc theo đường tròn, theo góc. Trung bình của chúng là giá trị $1.2433$ tại tâm.
:::

Hàm $|x|^2$ không điều hòa, và trung bình của nó trên $\partial B(x, r)$ bằng $|x|^2 + r^2$. Hiệu $r^2$ khớp với @lem:plp-mean-derivative, vì $\Delta |x|^2 = 2n$ và $\int_0^r \frac{2n \omega_n s^n}{n \omega_n s^{n-1}} \, ds = r^2$.

::: example ex:plp-shell (Định lý Newton về vỏ cầu)
Cho $a \in \mathbb{R}^3$, $a \ne 0$, và cho $u(x) = \frac{1}{|x - a|}$. Trung bình của $u$ trên mặt cầu $|x| = r$ bằng bao nhiêu? Theo @prop:plp-radial, $u$ điều hòa ngoài điểm $a$. Với $r < |a|$, hình cầu không chứa $a$, nên trung bình bằng $u(0) = \frac{1}{|a|}$.

Với $r > |a|$ có một điểm kỳ dị bên trong, và ta tính trực tiếp. Quay các trục sao cho $a$ nằm trên trục thứ ba. Với $x = r\xi$, đặt $t = \xi_3$, khi đó $|x - a|^2 = r^2 + |a|^2 - 2r|a|t$. Trong tọa độ cầu (@thm:spherical-integral), $t = \cos \theta$ và trung bình của một hàm của $t$ bằng $\frac12 \int_{-1}^1 \dots \, dt$. Vậy
$$ M_u(0, r) = \frac12 \int_{-1}^1 \frac{dt}{\sqrt{r^2 + |a|^2 - 2r|a|t}} = \frac{(r + |a|) - \big| r - |a| \big|}{2r|a|} = \frac{1}{\max(r, |a|)} . $$ {#eq:plp-newton}
Tích phân cũng hội tụ khi $r = |a|$, và công thức vẫn đúng.

Trung bình đối xứng theo hai vai trò. Vậy @eq:plp-newton cũng là thế tại điểm $a$ của một vỏ cầu bán kính $r$ có tổng khối lượng $1$, phân bố đều. Ở bên ngoài, vỏ cầu tác dụng như thể khối lượng của nó tập trung ở tâm. Ở bên trong, thế là hằng, nên vỏ cầu không gây ra lực nào (@fig:plp-shell). Newton đã chứng minh điều này cho các lực bằng hình học [@newton1687].
:::

::: figure fig:plp-shell {fig=n9-plp-shell width=0.7}
Trung bình của $1/|x - a|$ trên mặt cầu $|x| = r$ trong $\mathbb{R}^3$, với $a = (0, 0.6, 0.8)$, nên $|a| = 1$. Trung bình bằng $1$ khi $r \le 1$ và bằng $1/r$ sau đó. Các chấm là các trung bình mà công thức tích của @alg:plp-means tính được.
:::

## Chiều ngược lại cho hàm liên tục

Phần 2 của định lý giả thiết rằng $u$ có các đạo hàm cấp hai. Bây giờ ta bỏ giả thiết này.

::: theorem thm:plp-converse (Đảo của tính chất giá trị trung bình) {lean="none: Mathlib has no converse of the mean value property in R^n"}
Cho $u$ liên tục trên $U$, và cho $u(x) = M_u(x, r)$ với mỗi hình cầu đóng $\bar B(x, r) \subseteq U$. Khi đó $u$ có các đạo hàm liên tục mọi cấp trên $U$, và $u$ điều hòa.
:::

::: proof
Kế hoạch có ba bước. Làm trơn $u$ bằng một hàm làm trơn xuyên tâm. Chứng tỏ rằng việc này không làm thay đổi $u$. Sau đó dùng phần 2 của @thm:plp-mean-value.

*Bước 1.* Cho $\varphi$ là một [[mollifier|hàm làm trơn]] trên $\mathbb{R}^n$ chỉ phụ thuộc vào $|x|$, chẳng hạn ví dụ chuẩn sau @def:lsp-mollifier. Viết $\varphi_\varepsilon(x) = \varepsilon^{-n} \varphi(x/\varepsilon) = \psi_\varepsilon(|x|)$. Hàm này triệt tiêu khi $|x| \ge \varepsilon$. Cho $x_0 \in U$, và chọn $\varepsilon > 0$ với $\bar B(x_0, 3\varepsilon) \subseteq U$. Đặt $g = u$ trên $\bar B(x_0, 3\varepsilon)$ và $g = 0$ ở những chỗ khác. Khi đó $g$ khả tích trên $\mathbb{R}^n$. Vậy $g * \varphi_\varepsilon$ có các đạo hàm liên tục mọi cấp, như đoạn văn sau @prop:lsp-mollify trong @sec:lsp-convolution chỉ ra.

*Bước 2.* Cho $|x - x_0| < \varepsilon$. Khi đó $\bar B(x, \varepsilon) \subseteq \bar B(x_0, 3\varepsilon)$. Tọa độ cực quanh $x$ và giả thiết cho
$$ (g * \varphi_\varepsilon)(x) = \int_{B(x, \varepsilon)} u(y) \varphi_\varepsilon(x - y) \, dy = \int_0^\varepsilon \psi_\varepsilon(s) \, n \omega_n s^{n-1} M_u(x, s) \, ds = u(x) . $$ {#eq:plp-mollified}
Ở bước cuối, $M_u(x, s) = u(x)$ và $\int_0^\varepsilon \psi_\varepsilon(s) n \omega_n s^{n-1} \, ds = \int \varphi_\varepsilon = 1$.

*Bước 3.* Vậy $u = g * \varphi_\varepsilon$ trên $B(x_0, \varepsilon)$, và $u$ có các đạo hàm liên tục mọi cấp ở đó. Điểm $x_0$ là tùy ý. Đặc biệt $u$ thuộc lớp $C^2$, và phần 2 của @thm:plp-mean-value cho thấy $u$ điều hòa.
:::

::: corollary cor:plp-smooth (Hàm điều hòa là trơn) {lean="none: thư viện này chỉ có trường hợp mặt phẳng, chưa có trường hợp `ℝⁿ`"}
Một hàm điều hòa trên $U$ có các đạo hàm liên tục mọi cấp trên $U$, và mỗi đạo hàm riêng của nó lại là một hàm điều hòa.
:::

::: proof
Theo phần 1 của @thm:plp-mean-value, một hàm điều hòa thỏa mãn giả thiết của @thm:plp-converse. Các đạo hàm riêng giao hoán với nhau (@thm:schwarz), nên $\Delta (D^\alpha u) = D^\alpha (\Delta u) = 0$.
:::

Với phương trình sóng, điều này sai: hàm $u(x, t) = F(x - ct)$ không trơn hơn $F$.

## Trung bình trên máy tính

Một trung bình trên mặt cầu trong $\mathbb{R}^3$ là một tích phân theo độ cao $t = \xi_3$ và theo góc $\phi$ quanh trục.

::: algorithm alg:plp-means (Trung bình trên mặt cầu bằng một công thức tích)
Đầu vào: một hàm $u$, một tâm $c \in \mathbb{R}^3$, một bán kính $r$ và một số $m \ge 1$. Đầu ra: một giá trị xấp xỉ của $M_u(c, r)$.

1. Tính $m$ nút $t_i$ và các trọng số $w_i$ của công thức Gauss-Legendre trên $[-1, 1]$, với $\sum w_i = 2$.
2. Với mỗi $t_i$, cộng các giá trị của $u$ tại $2m$ điểm có độ cao $t_i$ và các góc $\phi_j = \pi j/m$, $0 \le j < 2m$.
3. Nhân mỗi tổng với $w_i$, cộng lại, rồi chia cho $4m$.
:::

```go file=examples/N9/laplace/laplace.go region=mean
// Mean returns the mean of u over the sphere with center c and radius r,
// by a product rule with m heights and 2m angles.
func Mean(u func(Point) float64, c Point, r float64, m int) float64 {
    heights, weights := gauss(m)
    sum := 0.0
    for i, t := range heights {
        s := math.Sqrt(1 - t*t)
        for j := range 2 * m {
            a := math.Pi * float64(j) / float64(m)
            x := Point{c[0] + r*s*math.Cos(a), c[1] + r*s*math.Sin(a), c[2] + r*t}
            sum += weights[i] * u(x)
        }
    }
    return sum / float64(4*m) // the weights have the sum 2
}
```

Công thức này chính xác cho các đa thức bậc không quá $2m - 1$, sai khác sai số làm tròn. Tổng trên $2m$ góc cách đều tích phân chính xác $\cos^i \phi \sin^j \phi$ khi $i + j < 2m$. Nếu $i$ hoặc $j$ lẻ thì tổng bằng $0$. Trong trường hợp còn lại, ta được một đa thức theo $t$ bậc không quá $2m - 1$, và công thức Gauss với $m$ nút chính xác cho đa thức đó. Một phép thử tính trung bình của $20$ đa thức điều hòa bậc không quá $7$ với $m = 5$. Các trung bình này sai khác giá trị tại tâm ít hơn $10^{-12}$.

Với $u = 1/|x - a|$, $a = (0, 0.6, 0.8)$, nên $|a| = 1$, và $m = 8$, chương trình cho $1.0000008$ tại $r = \frac12$ và $0.5000004$ tại $r = 2$. Theo @eq:plp-newton, các trung bình chính xác là $1$ và $\frac12$.

::: check chk:plp-mean-values
1. Tìm trung bình của $x_1^2$ trên mặt cầu $|x| = r$ trong $\mathbb{R}^n$ mà không dùng tích phân. Từ đó suy ra trung bình của $3x_1^2 - x_2$ bằng bao nhiêu?
2. Cho $u$ điều hòa trên $\mathbb{R}^2 \setminus \{0\}$. Đẳng thức $u(x) = M_u(x, r)$ có nhất thiết đúng khi $r > |x|$ không?
3. Chứng minh của @thm:plp-converse dùng giả thiết hàm làm trơn là xuyên tâm ở đâu?
:::
