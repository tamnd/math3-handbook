---
title: "Tích phân và chu kỳ"
source: content/G6-riemann-surfaces/03-forms-on-surfaces/05-sdf-integration.md
source_hash: "8049dbd6"
translator: agent
reviewed_by: ""
---

Trên một mặt, một vi phân chỉnh hình là một dạng đóng. Vì vậy các tích phân của nó dọc các vòng kín, tức là các chu kỳ, chỉ phụ thuộc vào lớp đồng điều của các vòng.

## Dạng đóng và nguyên hàm địa phương

Ở đây một đường đi $\gamma \colon [a, b] \to X$ là trơn từng khúc, trừ khi ta nói nó chỉ liên tục. Tích phân của một $1$-dạng $\omega$ dọc $\gamma$ là $\int_\gamma \omega = \int_a^b \omega_{\gamma(t)} (\gamma'(t)) \, dt$. Trong một bản đồ, nó là tích phân $\int f \, dz + g \, d\bar{z}$ dọc một đường đi trong $\mathbb{C}$. Nếu $\omega = dF$ với một hàm trơn $F$ thì $\int_\gamma dF = F(\gamma(b)) - F(\gamma(a))$. Với một miền compact $D \subseteq X$ có biên trơn, @thm:stk-stokes cho
$$ \int_{\partial D} \omega = \int_D d\omega , $$ {#eq:sdf-stokes}
khi áp dụng cho phần thực và phần ảo. Biên $\partial D$ mang định hướng biên, với $D$ nằm bên trái. Nếu $d\omega = 0$ trên $D$ thì tích phân trên $\partial D$ bằng $0$.

::: theorem thm:sdf-closed (Vi phân chỉnh hình là dạng đóng) {lean="none: Mathlib không có dạng vi phân trên đa tạp và không có đạo hàm ngoài của các dạng đó"}
Cho $\omega$ là một $1$-dạng kiểu $(1, 0)$ trên một mặt Riemann. Khi đó $d\omega = 0$ khi và chỉ khi $\omega$ là một vi phân chỉnh hình. Trong trường hợp đó, mỗi điểm có một lân cận trên đó $\omega = dF$ với một hàm chỉnh hình $F$.
:::

::: proof
Trong một bản đồ, $\omega = f \, dz$, và theo Mục 3.2 ta có $d\omega = \bar{\partial} \omega = \frac{\partial f}{\partial \bar{z}} \, d\bar{z} \wedge dz$. Dạng này bằng $0$ khi và chỉ khi $\partial f/\partial \bar{z} = 0$, tức là khi và chỉ khi $f$ chỉnh hình. Một hàm $f$ chỉnh hình có một nguyên hàm $F$ trên một đĩa trong bản đồ (@cor:cint-primitive-star), và ở đó $dF = f \, dz$.
:::

Tổng quát hơn, theo @thm:drc-poincare-lemma áp dụng cho phần thực và phần ảo, mỗi $1$-dạng đóng $\omega$ trên $X$ bằng $dF$ với một hàm trơn $F$ trên mỗi tập mở được một bản đồ biến thành một đĩa. Hai nguyên hàm trên một tập liên thông sai khác nhau một hằng số. Một nguyên hàm trên toàn bộ $X$ không nhất thiết tồn tại: trên $\mathbb{C} \setminus \{ 0 \}$, dạng $dz/z$ có tích phân $2 \pi i$ dọc đường tròn đơn vị.

## Chu kỳ

Nhờ các nguyên hàm địa phương, một dạng đóng $\omega$ có tích phân dọc một đường đi $\gamma$ chỉ liên tục. Chia $[a, b]$ tại $a = t_0 < \dots < t_n = b$ sao cho $\gamma([t_{j-1}, t_j])$ nằm trong một đĩa bản đồ $U_j$, trên đó $\omega = dF_j$, và đặt
$$ \int_\gamma \omega = \sum_{j=1}^{n} \big( F_j(\gamma(t_j)) - F_j(\gamma(t_{j-1})) \big) . $$ {#eq:sdf-continuous-path}
Tổng này không phụ thuộc vào các đĩa. Nếu $\gamma([t_{j-1}, t_j])$ nằm trong hai đĩa thì hai nguyên hàm sai khác nhau một hằng số trên tập liên thông này. Một phép chia mịn hơn không làm thay đổi tổng. Với một đường đi trơn từng khúc, tổng này chính là tích phân ở trên.

::: lemma lem:sdf-homotopy (Tính bất biến đồng luân) {lean="none: Mathlib không có dạng vi phân trên đa tạp và không có tích phân đường dọc các đường trong một đa tạp"}
Cho $\omega$ là một $1$-dạng đóng trên $X$. Nếu hai đường đi liên tục $\gamma_0$ và $\gamma_1$ có cùng các đầu mút và đồng luân với nhau với các đầu mút cố định thì $\int_{\gamma_0} \omega = \int_{\gamma_1} \omega$.
:::

::: proof
Cho $H \colon [0, 1]^2 \to X$ là một phép đồng luân. Theo bổ đề số Lebesgue (@thm:cpt-lebesgue-number), ta cắt hình vuông thành $N^2$ hình vuông bằng nhau, mỗi hình được $H$ biến vào một đĩa bản đồ. Trên mỗi hình vuông nhỏ, lấy một nguyên hàm. Khi đó tích phân của $\omega$ dọc ảnh của biên hình vuông nhỏ là một tổng các hiệu giá trị tại bốn góc, các hiệu này triệt tiêu lẫn nhau, nên tích phân bằng $0$. Cộng các đẳng thức này trên mọi hình vuông nhỏ. Một cạnh trong xuất hiện hai lần, theo hai hướng ngược nhau, và bị triệt tiêu. Phần còn lại là tích phân dọc ảnh của biên $[0, 1]^2$. Hai cạnh mà trên đó $H$ là hằng đóng góp $0$, và hai cạnh còn lại đóng góp $\int_{\gamma_0} \omega - \int_{\gamma_1} \omega$.
:::

::: theorem thm:sdf-period-map (Ánh xạ chu kỳ của một dạng đóng) {lean="none: phát biểu lấy tích phân các dạng đóng trên đồng điều thứ nhất của mặt, và Mathlib không có dạng vi phân hay tích phân đường trên đa tạp"}
Cho $X$ là một mặt Riemann và $\omega$ là một $1$-dạng đóng trên $X$. Có đúng một đồng cấu
$$ \operatorname{per}_\omega \colon H_1(X, \mathbb{Z}) \to \mathbb{C} \quad \text{với} \quad \operatorname{per}_\omega([\gamma]) = \int_\gamma \omega $$ {#eq:sdf-period-map}
với mỗi đường đi kín $\gamma$. Đồng cấu này bằng $0$ khi và chỉ khi $\omega = dF$ với một hàm trơn $F$ trên $X$. Nếu $\omega$ là một vi phân chỉnh hình thì một hàm $F$ như vậy là chỉnh hình.
:::

::: proof
Cố định $x_0 \in X$. Theo @lem:sdf-homotopy, $[\gamma] \mapsto \int_\gamma \omega$ là một ánh xạ $\pi_1(X, x_0) \to \mathbb{C}$ được định nghĩa tốt. Nó là một đồng cấu, vì tích phân dọc tích của các đường đi là tổng các tích phân. Nhóm $\mathbb{C}$ giao hoán, nên các hoán tử đi đến $0$. Theo @thm:shom-hurewicz, ánh xạ này phân tích qua $H_1(X, \mathbb{Z}) = H_1(X)$ theo đúng một cách. Một đường đi kín $\gamma$ với một điểm gốc khác $x_1$ đồng điều với $\delta \gamma \delta^{-1}$ với một đường đi $\delta$ từ $x_0$ đến $x_1$, và hai tích phân bằng nhau.

Nếu $\omega = dF$ thì mọi tích phân dọc các đường đi kín đều bằng $0$. Ngược lại, giả sử mọi tích phân này đều bằng $0$. Khi đó $F(x) = \int_{x_0}^x \omega$ không phụ thuộc vào đường đi. Gần mỗi điểm, $F$ sai khác một nguyên hàm địa phương một hằng số, nên $F$ trơn và $dF = \omega$. Nếu $\omega$ có kiểu $(1, 0)$ thì $\bar{\partial} F = 0$, và theo @prop:sdf-holomorphic-dbar thì $F$ chỉnh hình.
:::

::: definition def:sdf-period (Chu kỳ) {lean="none: định nghĩa dùng ánh xạ chu kỳ của các dạng đóng, vốn cần tích phân đường trên đa tạp mà Mathlib không có"}
Cho $\omega$ là một $1$-dạng đóng trên $X$ và $c \in H_1(X, \mathbb{Z})$. Số $\operatorname{per}_\omega(c)$ là **chu kỳ của 1-dạng đóng** $\omega$ dọc $c$, ký hiệu là $\int_c \omega$.
:::

Hai dạng $\omega$ và $\omega + dF$ có cùng các chu kỳ. Theo @thm:drc-de-rham, các chu kỳ xác định lớp của $\omega$ trong đối đồng điều de Rham với hệ số phức, và mỗi đồng cấu $H_1(X, \mathbb{Z}) \to \mathbb{C}$ là ánh xạ chu kỳ của một dạng đóng. Trên một mặt compact, nếu mọi chu kỳ của $\omega \in \Omega(X)$ đều bằng $0$ thì $\omega = dF$ với $F$ chỉnh hình trên $X$, nên $F$ là hằng số (@thm:rsurf-compact-constant) và $\omega = 0$.

::: example ex:sdf-torus-periods (Các chu kỳ của $dz$ trên một xuyến)
Cho $X = \mathbb{C}/\Lambda$. Một đường đi kín $\gamma$ tại $[0]$ nâng lên thành một đường đi $\tilde{\gamma}$ trong $\mathbb{C}$ từ $0$ đến một $\lambda \in \Lambda$ nào đó, và $\int_\gamma dz = \int_{\tilde{\gamma}} dz = \lambda$. Mỗi $\lambda$ đều xuất hiện. Vậy tập các chu kỳ của $dz$ là lưới $\Lambda$, và ta có thể khôi phục xuyến từ vi phân chỉnh hình của nó. Ánh xạ chu kỳ là một đẳng cấu $H_1(X, \mathbb{Z}) \to \Lambda$, nên hai vòng có cùng $\lambda$ thì đồng điều với nhau (@fig:sdf-cycles).
:::

::: figure fig:sdf-cycles {fig=g6-sdf-cycles width=0.9}
Hai vòng $\gamma$ và $\gamma'$ trên $\mathbb{C}/\Lambda$, vẽ (a) trong một hình bình hành của $\Lambda$ và (b) trên xuyến. Mỗi vòng nâng lên thành một đường đi có hiệu giữa hai đầu là $\omega_1$, nên $\int_\gamma dz = \int_{\gamma'} dz = \omega_1$. Cùng nhau chúng bao miền tô đậm, trên đó $dz$ đóng.
:::

## Một chu kỳ tính bằng trung bình cộng-nhân

Cho $e_1 > e_2 > e_3$ là các số thực, và cho $X$ là mặt compact $y^2 = (x - e_1)(x - e_2)(x - e_3)$, có giống $1$. Các điểm nằm trên $[e_1, \infty]$ tạo thành một vòng kín đi qua $(e_1, 0)$ và $\infty$. Trên hai nửa của vòng, $y$ có dấu ngược nhau và $x$ chạy theo hai hướng ngược nhau, nên hai nửa cho cùng một tích phân. Sai khác một dấu, chu kỳ bằng hai lần tích phân của $dx/y$ từ $e_1$ đến $\infty$ với $y > 0$. Đổi biến $x = e_1 + t^2$, nên $dx = 2t \, dt$. Tích phân trở thành một tích phân mà Gauss đã tính bằng [[arithmetic-geometric-mean|trung bình cộng-nhân]] $M$ (@def:ell-agm, @thm:ell-agm-period):
$$ \int_{e_1}^\infty \frac{dx}{\sqrt{(x - e_1)(x - e_2)(x - e_3)}} = \int_0^\infty \frac{2 \, dt}{\sqrt{(t^2 + e_1 - e_2)(t^2 + e_1 - e_3)}} = \frac{\pi}{M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})} . $$ {#eq:sdf-agm-period}

Với $y^2 = x^3 - x$, các nghiệm là $1, 0, -1$, và tích phân bằng $\pi/M(\sqrt{2}, 1)$. Ba bước từ $(a_0, b_0) = (\sqrt{2}, 1)$ cho $a_3 = 1.1981402348$ và $b_3 = 1.1981402347$. Vậy $M(\sqrt{2}, 1) = 1.19814023 \ldots$, tích phân bằng $2.62205755 \ldots$, và chu kỳ thực là $\varpi_1 = 5.24411510 \ldots$ (@fig:sdf-agm).

::: figure fig:sdf-agm {fig=g6-sdf-agm width=0.95}
(a) Các điểm thực của $y^2 = x^3 - x$. Nhánh nằm trên $x \geq 1$ khép lại tại $\infty$, và tích phân của $dx/y$ dọc nhánh này là chu kỳ thực. (b) Các trung bình $a_n$ và $b_n$ xuất phát từ $a_0 = \sqrt{2}$ và $b_0 = 1$. (c) Khoảng cách $a_n - b_n$ trên thang logarit. Số chữ số đúng tăng khoảng gấp đôi sau mỗi bước.
:::

::: algorithm alg:sdf-agm (Chu kỳ của một đa thức bậc ba có ba nghiệm thực) {lean="none: Mathlib không có trung bình cộng-nhân và không có liên hệ giữa nó với các tích phân eliptic"}
Đầu vào: các số thực $e_1 > e_2 > e_3$ và một sai số cho phép $\varepsilon > 0$.

1. Đặt $a = \sqrt{e_1 - e_3}$ và $b = \sqrt{e_1 - e_2}$.
2. Khi $a - b > \varepsilon a$, thay $(a, b)$ bởi $\big( (a + b)/2, \sqrt{ab} \big)$.
3. Xuất chu kỳ thực $2\pi/a$ của $dx/y$ trên $y^2 = (x - e_1)(x - e_2)(x - e_3)$.
4. Lặp lại các bước 1 và 2 với $b = \sqrt{e_2 - e_3}$. Xuất chu kỳ thuần ảo $2 \pi i/a$, ứng với vòng nằm trên $[e_2, e_1]$ (@exr:sdf-imaginary-period).
:::

```go file=examples/G6/periods/periods.go region=agm
// AGM returns the arithmetic-geometric mean of a >= b > 0.
func AGM(a, b float64) float64 {
    for i := 0; i < 64 && a-b > 1e-15*a; i++ {
        a, b = (a+b)/2, math.Sqrt(a*b)
    }
    return (a + b) / 2
}

// RealPeriod returns twice the integral of dx/y from e1 to infinity on
// y^2 = (x - e1)(x - e2)(x - e3) with e1 > e2 > e3.
func RealPeriod(e1, e2, e3 float64) float64 {
    return 2 * math.Pi / AGM(math.Sqrt(e1-e3), math.Sqrt(e1-e2))
}
```

Với $x^3 - x$ ta có $e_1 - e_2 = e_2 - e_3$, nên hai chu kỳ là $\varpi_1$ và $i \varpi_1$.

## Vòng quanh từng cặp điểm rẽ nhánh

Trên $y^2 = h(x)$, một vòng trong mặt phẳng $x$ đi quanh hai nghiệm của $h$ và tránh mọi nghiệm thì đổi dấu $y$ hai lần. Vậy nó nâng lên thành một vòng kín trên mặt (@fig:sdf-hyperelliptic-cycles). Tích phân của $x^j \, dx/y$ dọc vòng nâng được tính bằng một công thức cầu phương bám theo $y$ dọc vòng, như Mục 1.6 đã làm.

::: figure fig:sdf-hyperelliptic-cycles {fig=g6-sdf-hyperelliptic-cycles width=0.7}
Bốn vòng $c_1, \dots, c_4$ trong mặt phẳng $x$, mỗi vòng đi quanh hai nghiệm liên tiếp của $x^5 - 1$. Phép quay $x \mapsto e^{2 \pi i/5} x$ đưa mỗi vòng sang vòng kế tiếp, và nhân chu kỳ của $dx/y$ với $e^{2 \pi i/5}$, sai khác dấu do cách chọn vòng nâng.
:::

::: algorithm alg:sdf-loop-integral (Tích phân dọc một đa giác kín) {lean="none: chứng minh rằng phương pháp đúng cần các cận sai số cho phép cầu phương và cho việc theo một nhánh của căn bậc hai, mà Mathlib không có"}
Đầu vào: một đa thức $h$ và một hàm $f(x, y)$; các đỉnh $c_0, \dots, c_{m - 1}$ của một đa giác kín tránh các nghiệm của $h$ và các cực điểm của $f$; một giá trị $y_0$ với $y_0^2 = h(c_0)$; một số $N$ phần.

1. Đặt $S = 0$ và $y = y_0$. Lấy các cạnh $[c_i, c_{i + 1}]$ theo thứ tự, với $c_m = c_0$, và chia mỗi cạnh thành $N$ phần bằng nhau.
2. Trên mỗi phần, lấy $8$ nút $x_k$ và các trọng số của quy tắc Gauss-Legendre. Tại mỗi nút, theo thứ tự, thay $y$ bởi căn bậc hai của $h(x_k)$ gần $y$ hơn. Nếu $y$ gần như cách đều hai căn, dừng lại: $N$ quá nhỏ. Nếu không, cộng tích của trọng số với $f(x_k, y)$ vào $S$.
3. Bám theo $y$ đến cuối cạnh.
4. Xuất $S$ và giá trị cuối cùng của $y$. Nếu giá trị đó là $y_0$ thì vòng nâng là kín và $S$ xấp xỉ $\int f(x, y) \, dx$ dọc vòng đó.
:::

Hàm `Loop` trong `examples/G6/periods/periods.go` thực hiện thuật toán này. Với $h = 1$ và $y_0 = 1$, đây là tích phân của một vi phân $f(z) \, dz$ trên $\mathbb{C}$. Với $dz/z$ và một hình vuông quanh $0$, hàm cho $2 \pi i$ chính xác đến $12$ chữ số thập phân. Trên $y^2 = x^5 - 1$, vòng quanh $1$ và $\zeta = e^{2 \pi i/5}$ cho một chu kỳ của $dx/y$ có giá trị tuyệt đối $2.9476974865$. Số này bằng $2 |1 - \zeta| \int_0^1 dx/\sqrt{1 - x^5}$, kết quả thu được khi co vòng về các đoạn thẳng từ $0$ đến $1$ và đến $\zeta$.

::: check chk:sdf-integration
1. Chứng minh rằng $d\bar{z}$ trên $\mathbb{C}/\Lambda$ đóng, và tìm các chu kỳ của nó.
2. Cho $f$ là một hàm chỉnh hình không có không điểm trên $X$. Chứng minh rằng các chu kỳ của $df/f$ là các bội nguyên của $2 \pi i$.
3. Tìm $\int_2^\infty dx/\sqrt{(x - 2)(x - 1)(x + 2)}$ dưới dạng một giá trị của $1/M$, với hai bước lặp của trung bình.
:::
