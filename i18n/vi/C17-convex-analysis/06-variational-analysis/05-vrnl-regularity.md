---
title: "Tính chính quy mêtric"
source: content/C17-convex-analysis/06-variational-analysis/05-vrnl-regularity.md
source_hash: "55f47476"
translator: agent
reviewed_by: ""
---

Giải $x^2 = y$ với $x$ gần $1$ và $y$ gần $1$. Nghiệm $\sqrt y$ dịch chuyển khoảng $\frac12 \lvert y' - y \rvert$ khi $y$ chuyển sang $y'$. Trong thực hành, một câu hỏi khác hữu ích hơn: nếu $x^2$ gần $y$, thì $x$ có gần một nghiệm không? Ở đây $\lvert x - \sqrt y \rvert = \lvert x^2 - y \rvert / (x + \sqrt y)$, nên khoảng cách tới tập nghiệm không vượt quá một hằng số nhân với phần dư. Ước lượng này là tính chính quy mêtric. Nó không cần hàm ngược, và nó có nghĩa cả với các ánh xạ đa trị.

Trong mục này $X$ và $Y$ là các không gian Banach. Một ánh xạ đa trị $F \colon X \rightrightarrows Y$ gán cho mỗi $x$ một tập $F(x) \subseteq Y$. Đồ thị của nó là $\operatorname{gra} F = \{ (x, y) : y \in F(x) \}$, và $F^{-1}(y) = \{ x : y \in F(x) \}$. Ta quy ước $\operatorname{dist}(x, \varnothing) = +\infty$.

## Định nghĩa

::: definition def:vrnl-metric-regularity (Tính chính quy mêtric) {lean="none: Mathlib không có tính chính quy mêtric của một ánh xạ đa trị"}
Cho $F \colon X \rightrightarrows Y$ và $(\bar x, \bar y) \in \operatorname{gra} F$. Ánh xạ $F$ chính quy mêtric tại $\bar x$ ứng với $\bar y$ với hằng số $\kappa > 0$ nếu có các lân cận $U$ của $\bar x$ và $V$ của $\bar y$ sao cho
$$ \operatorname{dist}(x, F^{-1}(y)) \le \kappa \operatorname{dist}(y, F(x)) \qquad \text{với mọi } x \in U , \ y \in V . $$ {#eq:vrnl-regular}
Cận dưới đúng của các hằng số này là môđun $\operatorname{reg} F(\bar x \mid \bar y)$.
:::

Tính chất này là **tính chính quy mêtric**. Vế trái của @eq:vrnl-regular là khoảng cách theo chiều ngang, từ $x$ tới tập nghiệm của $y \in F(x')$. Vế phải là phần dư, tức khoảng cách theo chiều dọc từ $y$ tới các giá trị tại $x$ (@fig:vrnl-regularity). Ước lượng này cũng nói rằng $F^{-1}(y) \ne \varnothing$ với $y \in V$ ngay khi $F(x) \ne \varnothing$ với một $x \in U$ nào đó.

Với $F(x) = x^2$ trên $\mathbb{R}$ tại $\bar x = 1$, $\bar y = 1$, lấy $U = V = [1 - \delta, 1 + \delta]$ với $0 < \delta < 1$. Với $x, y \in U$, nghiệm gần nhất của $x'^2 = y$ là $\sqrt y$, và với $y \ne x^2$
$$ \frac{\operatorname{dist}(x, F^{-1}(y))}{\lvert y - x^2 \rvert} = \frac{1}{x + \sqrt y} \le \kappa(\delta) = \frac{1}{(1 - \delta) + \sqrt{1 - \delta}} . $$
Cận này đạt được tại $x = y = 1 - \delta$, nên $\kappa(\delta)$ là hằng số tốt nhất cho các lân cận này. Với $\delta = 0.1$ nó bằng $0.540926$, và khi $\delta \to 0$ nó dần tới $\frac12$. Vậy $\operatorname{reg} F(1 \mid 1) = \frac12 = 1 / F'(1)$. Hàm `SquareKappa` kiểm tra $\kappa(\delta)$ trên một lưới điểm.

```go file=examples/C17/variational/variational.go region=square
for i := 0; i < n; i++ {
    x := 1 - delta + 2*delta*float64(i)/float64(n-1)
    for j := 0; j < n; j++ {
        y := 1 - delta + 2*delta*float64(j)/float64(n-1)
        res := math.Abs(y - x*x)
        if res == 0 {
            continue
        }
        d := math.Min(math.Abs(x-math.Sqrt(y)), math.Abs(x+math.Sqrt(y)))
        grid = math.Max(grid, d/res)
    }
}
exact = 1 / ((1 - delta) + math.Sqrt(1-delta))
```

Tại $\bar x = 0$, $\bar y = 0$, cũng ánh xạ này không chính quy mêtric. Với $y < 0$, tập $F^{-1}(y)$ rỗng, nên vế trái của @eq:vrnl-regular là $+\infty$ trong khi vế phải hữu hạn. Ở đây $F'(0) = 0$ không phải là toàn ánh.

::: figure fig:vrnl-regularity {fig=c17-vrnl-regularity width=0.8}
Đồ thị của $F(x) = x^2$ ở gần $(1, 1)$. Hai trục cắt nhau tại $(0.5, 0.45)$. Với điểm $(x, y)$, phần dư $\lvert y - x^2 \rvert$ là khoảng cách thẳng đứng lên đến đồ thị, còn $\operatorname{dist}(x, F^{-1}(y)) = \lvert x - \sqrt y \rvert$ là khoảng cách nằm ngang sang đồ thị. Tỉ số của khoảng cách nằm ngang và phần dư là $1/(x + \sqrt y)$, gần bằng $\frac12$.
:::

## Định lý của Lyusternik và Graves

::: theorem thm:vrnl-lyusternik-graves (Định lý Lyusternik-Graves) {lean="none: Mathlib có HasStrictFDerivAt.map_nhds_eq_of_surj, định lý này cho ảnh mở nhưng không cho ước lượng khoảng cách"}
Cho $X$ và $Y$ là các không gian Banach, và cho $F \colon X \to Y$ [[strict-derivative|khả vi ngặt]] tại $\bar x$ với đạo hàm $A$ là toàn ánh. Cho $c$ là một hằng số ở phần 2 của @thm:omap-open-mapping đối với $A$. Khi đó $F$ chính quy mêtric tại $\bar x$ ứng với $F(\bar x)$ với mọi hằng số $\kappa > c$. Vậy $\operatorname{reg} F(\bar x \mid F(\bar x)) \le c$.
:::

Đây là **định lý Lyusternik-Graves**. Ý tưởng của chứng minh là phương pháp Newton với đạo hàm giữ cố định. Xuất phát từ $x$, ta hiệu chỉnh bằng một bước $h$ với $A h = y - F(x)$ và $\lVert h \rVert \le c \lVert y - F(x) \rVert$. Tính khả vi ngặt làm cho mỗi phần dư mới không vượt quá $c \varepsilon$ lần phần dư cũ. Các bước lập thành một chuỗi hình học hội tụ, và tổng của nó chặn khoảng cách từ $x$ tới một nghiệm.

::: proof
Cố định $\varepsilon > 0$ với $q = c \varepsilon < 1$, và đặt $\kappa = c / (1 - q)$. Mọi số lớn hơn $c$ đều có dạng này với một $\varepsilon$ nào đó. Theo @eq:bder-strict, có $\delta > 0$ với
$$ \lVert F(u) - F(u') - A (u - u') \rVert \le \varepsilon \lVert u - u' \rVert \qquad \text{với } u, u' \in B(\bar x, \delta) . $$ {#eq:vrnl-strict}
Chọn $\alpha, \beta > 0$ với $\alpha + \kappa \bigl( \beta + (\lVert A \rVert + \varepsilon) \alpha \bigr) < \delta$, và đặt $U = B(\bar x, \alpha)$ và $V = B(F(\bar x), \beta)$.

Cho $x \in U$ và $y \in V$, và đặt $r_0 = \lVert y - F(x) \rVert$. Theo @eq:vrnl-strict với $u = x$ và $u' = \bar x$,
$$ r_0 \le \lVert y - F(\bar x) \rVert + \lVert F(x) - F(\bar x) \rVert < \beta + (\lVert A \rVert + \varepsilon) \alpha . $$
Nếu $r_0 = 0$, thì $x \in F^{-1}(y)$ và ước lượng đúng. Vậy giả sử $r_0 > 0$. Đặt $x_0 = x$. Khi đã có $x_n$, chọn $h_n$ với $A h_n = y - F(x_n)$ và $\lVert h_n \rVert \le c \lVert y - F(x_n) \rVert$, và đặt $x_{n+1} = x_n + h_n$. Ta chứng minh bằng quy nạp rằng
$$ \lVert y - F(x_n) \rVert \le q^n r_0 \quad \text{và} \quad \lVert x_n - x \rVert \le c (1 + q + \cdots + q^{n-1}) r_0 . $$
Với $n = 0$ điều này đúng. Giả sử nó đúng với $n$. Khi đó $\lVert h_n \rVert \le c q^n r_0$, và $\lVert x_{n+1} - x \rVert \le c (1 + \cdots + q^n) r_0 < \kappa r_0$. Vậy $x_n$ và $x_{n+1}$ thuộc $B(\bar x, \delta)$, vì $\alpha + \kappa r_0 < \delta$. Vì $A h_n = y - F(x_n)$,
$$ y - F(x_{n+1}) = - \bigl( F(x_{n+1}) - F(x_n) - A h_n \bigr) , $$
và @eq:vrnl-strict cho $\lVert y - F(x_{n+1}) \rVert \le \varepsilon \lVert h_n \rVert \le q^{n+1} r_0$.

Các bước thỏa mãn $\sum \lVert h_n \rVert \le \kappa r_0$, nên $(x_n)$ là một dãy Cauchy. Vì $X$ đầy đủ, $x_n \to x'$ với $\lVert x' - x \rVert \le \kappa r_0$ và $x' \in B(\bar x, \delta)$. Theo @eq:vrnl-strict, $F$ liên tục trên $B(\bar x, \delta)$, nên $F(x') = \lim F(x_n) = y$. Do đó $\operatorname{dist}(x, F^{-1}(y)) \le \lVert x - x' \rVert \le \kappa \lVert y - F(x) \rVert$. Tính đầy đủ của $Y$ đã được dùng qua @thm:omap-open-mapping.
:::

Tính khả vi tại $\bar x$ là chưa đủ. Cho $F(x) = x + 2 x^2 \sin(1/x)$ với $F(0) = 0$. Khi đó $F'(0) = 1$, nhưng $F'(z) = -1$ tại $z = 1/(2 \pi k)$. Trên $(-\frac12, 0)$ ta có $F < 0$, và trên $(0, \frac12)$ ta có $F > 0$. Cho $x_m$ là một điểm cực đại của $F$ trên $[0, z]$. Vì $F(0) = 0$ và $F$ giảm ở gần $z$, $x_m$ nằm trong $(0, z)$. Với $r > 0$, mọi nghiệm của $F(x') = F(x_m) + r$ ở gần $0$ đều có $x' > z$. Vậy tỉ số trong @eq:vrnl-regular tại $x_m$ và $y = F(x_m) + r$ không nhỏ hơn $(z - x_m)/r$, và đại lượng này không bị chặn khi $r \downarrow 0$. Khi $k \to \infty$, $x_m \to 0$, nên $F$ không chính quy mêtric tại $0$ ứng với $0$. Chứng minh ở trên đã dùng @eq:vrnl-strict tại các cặp điểm ở gần $\bar x$, chứ không chỉ tại $\bar x$.

Lyusternik chứng minh định lý không gian tiếp xúc ở dưới vào năm 1934, và Graves chứng minh ước lượng chính quy vào năm 1950. Có vẻ như Graves không biết kết quả trước đó [@ioffe2016; @graves1950].

## Không gian tiếp xúc và nhân tử

Ta dùng nón tiếp xúc của @def:kkt-tangent-cone trong $X$ với cùng định nghĩa: $h \in T_M(\bar x)$ nếu $x_k = \bar x + t_k h_k \in M$ với các $t_k \downarrow 0$ và $h_k \to h$ nào đó.

::: corollary cor:vrnl-tangent-space (Định lý không gian tiếp xúc của Lyusternik) {lean="none: Mathlib không có nón tiếp xúc của một tập mức ở dạng này"}
Cho $F$ như trong @thm:vrnl-lyusternik-graves với $F(\bar x) = 0$, và đặt $M = F^{-1}(0)$. Khi đó $T_M(\bar x) = \ker A$.
:::

::: proof
Cho $h \in T_M(\bar x)$ với $\bar x + t_k h_k \in M$. Khi đó $0 = F(\bar x + t_k h_k) - F(\bar x) = t_k A h_k + o(t_k)$, nên $A h_k \to 0$ và $A h = 0$. Ngược lại, cho $A h = 0$. Khi đó $F(\bar x + t h) = t A h + o(t) = o(t)$ khi $t \downarrow 0$. Với $t$ nhỏ, điểm $\bar x + t h$ thuộc $U$ và $0$ thuộc $V$, nên @eq:vrnl-regular cho $\operatorname{dist}(\bar x + t h, M) \le \kappa \lVert F(\bar x + t h) \rVert = o(t)$. Chọn $x_t \in M$ với $\lVert x_t - \bar x - t h \rVert \le \operatorname{dist}(\bar x + t h, M) + t^2$. Khi đó $(x_t - \bar x)/t \to h$, nên $h \in T_M(\bar x)$.
:::

Giả thiết $F(\bar x) = 0$ chỉ nói rằng $\bar x \in M$. Nếu đạo hàm không là toàn ánh, hệ quả này không còn đúng. Với $F(x) = x_1^2 + x_2^2$ trên $\mathbb{R}^2$, tập $M$ là $\{ 0 \}$, nên $T_M(0) = \{ 0 \}$, trong khi $\ker F'(0) = \mathbb{R}^2$.

::: theorem thm:vrnl-lagrange (Nhân tử Lagrange trong không gian Banach) {lean="none: việc nối với các quy tắc nhân tử của Mathlib được để lại cho một lượt sau"}
Cho $F$ như trong @cor:vrnl-tangent-space, và cho $f \colon X \to \mathbb{R}$ khả vi Fréchet tại $\bar x$. Nếu $\bar x$ là một điểm cực tiểu địa phương của $f$ trên $M$, thì có đúng một $y^* \in Y^*$ với $f'(\bar x) = y^* \circ A$.
:::

::: proof
Cho $h \in \ker A$. Theo @cor:vrnl-tangent-space, $\bar x + t_k h_k \in M$ với $t_k \downarrow 0$ và $h_k \to h$. Với $k$ lớn, $0 \le f(\bar x + t_k h_k) - f(\bar x) = t_k f'(\bar x) h_k + o(t_k)$, nên $f'(\bar x) h \ge 0$. Thay $h$ bằng $-h$, ta được $f'(\bar x) h = 0$. Với $y \in Y$, đặt $y^*(y) = f'(\bar x) h$ với một $h$ bất kỳ có $A h = y$. Hai $h$ như vậy khác nhau một phần tử của $\ker A$, nên $y^*$ được định nghĩa tốt, và nó tuyến tính. Với $\lVert h \rVert \le c \lVert y \rVert$, ta được $\lvert y^*(y) \rvert \le c \lVert f'(\bar x) \rVert \lVert y \rVert$. Vậy $y^* \in Y^*$ và $y^* \circ A = f'(\bar x)$. Vì $A$ là toàn ánh, $y^*$ là duy nhất.
:::

Phiếm hàm $y^*$ là [[lagrange-multiplier|nhân tử Lagrange]], và quy tắc này nói rằng $f - y^* \circ F$ có đạo hàm $0$ tại $\bar x$. Sau đây là một trường hợp mà $Y^*$ là một không gian độ đo. Cho $X = C[0, 1] \times \mathbb{R}$ với chuẩn $\max(\lVert u \rVert_\infty, \lvert s \rvert)$ và $Y = C[0, 1]$. Đặt
$$ F(u, s)(t) = u(t) - s t , \qquad f(u, s) = \int_0^1 u(t)^2 \, dt - 2 u(1) . $$
Ánh xạ $F$ tuyến tính và bị chặn, nên $A = F$, và $A(y, 0) = y$ chứng tỏ rằng $A$ là toàn ánh với $c = 1$. Trên $M$ ta có $u(t) = s t$ và $f = s^2/3 - 2 s$, nên điểm cực tiểu là $s = 3$, $\bar u(t) = 3 t$. Đạo hàm là $f'(\bar u, 3)(h, \sigma) = 6 \int_0^1 t h(t) \, dt - 2 h(1)$. Theo @thm:rmk-dual, nhân tử là một độ đo có dấu $\nu$ trên $[0, 1]$, và $y^* \circ A = f'(\bar u, 3)$ trở thành
$$ \int_0^1 \bigl( h(t) - \sigma t \bigr) \, d\nu(t) = 6 \int_0^1 t h(t) \, dt - 2 h(1) \qquad \text{với mọi } h, \sigma . $$
Cách chọn $\sigma = 0$ buộc $\nu = 6 t \, dt - 2 \delta_1$, trong đó $\delta_1$ là khối lượng đơn vị đặt tại $1$. Khi đó các số hạng chứa $\sigma$ cũng khớp, vì $\int_0^1 t \, d\nu = 2 - 2 = 0$. Nhân tử này có mật độ dương $6 t$ và khối lượng âm $-2$ tại đầu mút.

Với $F(x) = x_1^2 + x_2^2$ và $f(x) = x_1$, điểm $0$ là điểm cực tiểu của $f$ trên $M = \{ 0 \}$. Một nhân tử sẽ phải thỏa mãn $(1, 0) = y^* F'(0) = 0$, nên không có nhân tử nào. Đạo hàm của $F$ tại $0$ không phải là toàn ánh.

::: check chk:vrnl-regularity
1. Tìm hằng số $\kappa$ tốt nhất của @eq:vrnl-regular cho $F(x) = 2 x$ trên $\mathbb{R}$, với các lân cận bất kỳ.
2. Tìm $\operatorname{reg} F(-1 \mid 1)$ cho $F(x) = x^2$ trên $\mathbb{R}$.
3. Dùng @thm:vrnl-lagrange để tìm nhân tử cho giá trị nhỏ nhất của $x_1 + x_2$ trên đường tròn $x_1^2 + x_2^2 = 2$.
:::
