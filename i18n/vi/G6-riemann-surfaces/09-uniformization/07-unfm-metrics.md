---
title: "Mêtric bảo giác và độ cong"
source: content/G6-riemann-surfaces/09-uniformization/07-unfm-metrics.md
source_hash: "80b7ed4b"
translator: agent
reviewed_by: ""
---

Mỗi mô hình có một cách đo độ dài tự nhiên, và các thương thừa hưởng cách đo đó. Vậy mỗi mặt Riemann có một hình học với độ cong hằng. Cuối mục, hình học này cho ta định lý Picard về các hàm nguyên.

## Mêtric bảo giác

::: definition def:unfm-conformal-metric (Mêtric bảo giác)
Một **mêtric bảo giác** $m$ trên một mặt Riemann $X$ gán cho mỗi bản đồ $z$ một hàm trơn $\lambda_z > 0$ trên miền xác định của $z$, sao cho trên phần giao của hai bản đồ
$$ \lambda_z = \lambda_{w} \left| \frac{dw}{dz} \right| . $$ {#eq:unfm-metric-change}
Ta viết $m = \lambda_z \, |dz|$. *Độ dài* của một đường đi trơn từng khúc $\gamma$ là $\int_\gamma \lambda_z \, |dz|$, và *diện tích* của một tập $A$ là $\int_A \lambda_z^2 \, dx \, dy$.
:::

::: lean def:unfm-conformal-metric
:::

Theo @eq:unfm-metric-change và công thức đổi biến, với định thức Jacobi là $|dw/dz|^2$, độ dài và diện tích không phụ thuộc vào các bản đồ. Một mêtric bảo giác chính là một mêtric Riemann $\lambda_z^2 (dx^2 + dy^2)$ mà với nó mỗi bản đồ bảo toàn góc.

Một ánh xạ song chỉnh hình địa phương $F \colon Y \to X$ kéo lùi $m = \lambda_w |dw|$ thành mêtric $F^* m = (\lambda_w \circ F) \left| \frac{dF}{dz} \right| |dz|$ trên $Y$. Một ánh xạ song chỉnh hình $F \colon X \to X$ là một *phép đẳng cự* của $m$ nếu $F^* m = m$.

::: definition def:unfm-curvature (Độ cong)
*Độ cong* của mêtric bảo giác $m = \lambda |dz|$ là hàm
$$ K = - \frac{\Delta \log \lambda}{\lambda^2} , \qquad \Delta = \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} . $$ {#eq:unfm-curvature}
:::

::: lean def:unfm-curvature
:::

Độ cong như nhau trong mọi bản đồ, và $F^* m$ có độ cong $K \circ F$. Thật vậy, với một ánh xạ song chỉnh hình địa phương $F$, đặt $\mu = (\lambda \circ F) |F'|$. Hàm $\log |F'|$ điều hòa, và $\Delta (u \circ F) = |F'|^2 (\Delta u) \circ F$ với mỗi hàm trơn $u$. Vậy $\Delta \log \mu = |F'|^2 (\Delta \log \lambda) \circ F$, và ta chia cho $\mu^2 = |F'|^2 \, \lambda^2 \circ F$. Với một phép đổi bản đồ, đây là khẳng định thứ nhất.

## Các mêtric của các mô hình

::: proposition prop:unfm-hyperbolic-metric (Mêtric hyperbolic) {lean="none: Mathlib có khoảng cách hyperbolic trên nửa mặt phẳng trên nhưng không có độ cong của một mêtric bảo giác"}
Đặt $m_{\mathbb{D}} = \frac{2 |dz|}{1 - |z|^2}$ trên $\mathbb{D}$ và $m_H = \frac{|dz|}{\operatorname{Im} z}$ trên $H$.

1. Ánh xạ $C(z) = \frac{z - i}{z + i}$ từ $H$ vào $\mathbb{D}$ thỏa mãn $C^* m_{\mathbb{D}} = m_H$. Cả hai mêtric đều có độ cong $-1$.
2. Các tự đẳng cấu của $\mathbb{D}$ và $H$ là các phép đẳng cự của các mêtric này. Với mỗi ánh xạ chỉnh hình $f \colon \mathbb{D} \to \mathbb{D}$ và mỗi đường đi $\gamma$, độ dài của $f \circ \gamma$ không lớn hơn độ dài của $\gamma$.
3. Độ dài nhỏ nhất của một đường đi từ $z$ tới $w$ trong $\mathbb{D}$ là khoảng cách hyperbolic $d(z, w)$ của @def:conf-hyperbolic-distance. Khoảng cách tương ứng trên $H$ là
$$ \cosh d(z, w) = 1 + \frac{|z - w|^2}{2 \operatorname{Im} z \operatorname{Im} w} . $$ {#eq:unfm-cosh}
:::

::: proof
1. Ta có $C'(z) = \frac{2i}{(z + i)^2}$ và $|z + i|^2 - |z - i|^2 = 4 \operatorname{Im} z$. Vậy
$$ \frac{2 |C'(z)|}{1 - |C(z)|^2} = \frac{4}{|z + i|^2 - |z - i|^2} = \frac{1}{\operatorname{Im} z} . $$
Với $m_H$ ta được $\Delta \log \lambda = - \frac{\partial^2}{\partial y^2} \log y = \frac{1}{y^2} = \lambda^2$, nên $K = -1$. Phép kéo lùi không làm thay đổi điều này.
2. Theo bổ đề Schwarz-Pick (@thm:conf-schwarz-pick), $\frac{2 |f'|}{1 - |f|^2} \leq \frac{2}{1 - |z|^2}$. Lấy tích phân dọc theo $\gamma$. Với một tự đẳng cấu thì dấu bằng xảy ra. Theo phần 1, điều tương tự đúng với $H$.
3. Theo phần 2 và @cor:conf-hyperbolic-contraction, một tự đẳng cấu không làm thay đổi vế nào. Vậy ta có thể lấy $z = 0$ và $w = r \geq 0$. Dọc theo một đường đi từ $0$ tới $r$ ta có $|dz| \geq |d|z||$, nên độ dài của nó ít nhất là $\int_0^r \frac{2 \, dt}{1 - t^2} = \log \frac{1 + r}{1 - r} = d(0, r)$. Đoạn thẳng có đúng độ dài này. Với $z, w \in H$, một phép tính cho $\rho = \left| \frac{C(z) - C(w)}{1 - \overline{C(w)} C(z)} \right| = \left| \frac{z - w}{z - \bar{w}} \right|$, và $d = 2 \operatorname{artanh} \rho$ có nghĩa là $\cosh d = \frac{1 + \rho^2}{1 - \rho^2}$. Bây giờ dùng $|z - \bar{w}|^2 - |z - w|^2 = 4 \operatorname{Im} z \operatorname{Im} w$.
:::

Chứng minh cũng cho thấy những đường đi nào ngắn nhất: các đoạn của các đường kính của $\mathbb{D}$ và ảnh của chúng qua các tự đẳng cấu. Các đường kính trọn vẹn và ảnh của chúng, là các đường kính hoặc các cung trực giao với đường tròn đơn vị, là các *đường trắc địa* của $\mathbb{D}$ (@fig:unfm-geodesics).

::: figure fig:unfm-geodesics {fig=g6-unfm-geodesics width=0.9}
Các đường trắc địa. (a) Trong $\mathbb{D}$, chúng là các đường kính và các cung gặp đường tròn đơn vị theo góc vuông. Các đường cong liền nét đi qua một điểm $a$, còn đường nét đứt không gặp đường kính đi qua $a$. (b) Trong $H$, chúng là các nửa đường tròn có tâm trên trục thực và các nửa đường thẳng đứng.
:::

::: algorithm alg:unfm-hyperbolic-distance (Khoảng cách hyperbolic)
Đầu vào: các điểm $z$ và $w$ của $H$. Đầu ra: $d(z, w)$.
1. Tính $\rho = |z - w| / |z - \bar{w}|$.
2. Trả về $2 \operatorname{artanh} \rho$.
:::

::: lean alg:unfm-hyperbolic-distance
:::

```go file=examples/G6/uniformize/uniformize.go region=distance
// Distance returns the hyperbolic distance of two points of the upper
// half-plane.
func Distance(z, w complex128) float64 {
    rho := cmplx.Abs(z-w) / cmplx.Abs(z-cmplx.Conj(w))
    return 2 * math.Atanh(rho)
}
```

Chẳng hạn, $d(i, 2i) = \log 2$. Với $i$ và $3 + i$, công thức @eq:unfm-cosh cho $\cosh d = 1 + \frac{9}{2} = \frac{11}{2}$ và $d = 2.3895$. Các phép kiểm thử kiểm tra cả hai giá trị này, và kiểm tra rằng thuật toán khớp với @eq:unfm-cosh. Chúng cũng so sánh hai điểm của $\mathbb{D}$ với ảnh của chúng qua $f(z) = z^2$, như trong @fig:unfm-pick.

::: figure fig:unfm-pick {fig=g6-unfm-pick width=0.95}
Bổ đề Schwarz-Pick với $f(z) = z^2$. (a) Các điểm $z = 0.2 + 0.3i$ và $w = -0.5 + 0.4i$ và đường trắc địa giữa chúng, với $d(z, w) = 1.744$. (b) Các ảnh, với $d(f(z), f(w)) = 1.130$. Đường cong liền nét là đường trắc địa giữa các ảnh. Đường cong nét đứt là ảnh của đường trắc địa ở (a). Độ dài của nó cũng không lớn hơn $1.744$.
:::

::: proposition prop:unfm-area (Diện tích hyperbolic) {lean="none: Mathlib có khoảng cách hyperbolic trên nửa mặt phẳng trên nhưng không có độ đo diện tích hyperbolic"}
Các phần tử diện tích của $m_{\mathbb{D}}$ và $m_H$ là
$$ \frac{4 \, dx \, dy}{(1 - x^2 - y^2)^2} \quad \text{và} \quad \frac{dx \, dy}{y^2} . $$ {#eq:unfm-area}
Các tự đẳng cấu của $\mathbb{D}$ và của $H$ bảo toàn diện tích của mỗi tập. Một đĩa có bán kính hyperbolic $R$ có diện tích $2 \pi (\cosh R - 1)$.
:::

::: proof
Các công thức đầu chính là định nghĩa $\lambda^2 \, dx \, dy$. Các phép đẳng cự bảo toàn diện tích. Vậy trong $\mathbb{D}$, ta có thể lấy tâm của đĩa là $0$. Khi đó đĩa là $\{ |z| < r \}$ với $R = \log \frac{1 + r}{1 - r}$, và diện tích của nó là
$$ \int_0^r \frac{4 \cdot 2 \pi t \, dt}{(1 - t^2)^2} = 4 \pi \Big( \frac{1}{1 - r^2} - 1 \Big) = \frac{4 \pi r^2}{1 - r^2} = 2 \pi \Big( \frac{1 + r^2}{1 - r^2} - 1 \Big) = 2 \pi (\cosh R - 1) . $$
:::

Trong mặt phẳng, diện tích là $\pi R^2$. Diện tích hyperbolic lớn hơn, và nó tăng như $\pi e^R$.

## Một mêtric trên mỗi mặt

::: theorem thm:unfm-curvature-metric (Các mêtric có độ cong hằng) {lean="none: chứng minh dùng định lý đơn trị hóa và độ cong của mêtric hyperbolic, mà Mathlib không có"}
Cho $X$ là một mặt Riemann và $\pi \colon M \to X$ là phủ của nó bởi một mô hình.

1. Mặt $X$ có một mêtric bảo giác với độ cong hằng $K$, trong đó $K = 1$ nếu $M = \mathbb{P}^1$, $K = 0$ nếu $M = \mathbb{C}$, và $K = -1$ nếu $M = \mathbb{D}$.
2. Nếu $X$ hyperbolic thì có đúng một mêtric bảo giác $m$ trên $X$ với $\pi^* m = m_{\mathbb{D}}$. Mêtric này không phụ thuộc vào cách chọn $\pi$, và mỗi tự đẳng cấu của $X$ là một phép đẳng cự của nó.
:::

::: proof
1. Trên $M$, lấy mêtric $m_M$ cho bởi $\frac{2 |dz|}{1 + |z|^2}$ trên $\mathbb{P}^1$, $|dz|$ trên $\mathbb{C}$, và $m_{\mathbb{D}}$ trên $\mathbb{D}$. Mêtric thứ nhất cũng là một mêtric tại $\infty$: với $w = 1/z$ ta có $|dz| = |dw|/|w|^2$, và công thức trở thành $\frac{2 |dw|}{1 + |w|^2}$. Từ $\Delta \log(1 + x^2 + y^2) = \frac{4}{(1 + x^2 + y^2)^2}$ ta được $K = 1$. Trong trường hợp thứ hai, $K = 0$. Trường hợp thứ ba là @prop:unfm-hyperbolic-metric. Nhóm $\Gamma$ gồm các phép đẳng cự của $m_M$: trên $\mathbb{P}^1$ nó tầm thường, trên $\mathbb{C}$ nó gồm các phép tịnh tiến, và trên $\mathbb{D}$ mọi tự đẳng cấu đều là phép đẳng cự.

   Trên một lá $V$ nằm trên một tập liên thông được phủ đều $U$, đặt $m = ((\pi|_V)^{-1})^* m_M$. Một lá khác nằm trên $U$ là $gV$ với $g \in \Gamma$, và nó cho cùng một mêtric, vì $g^* m_M = m_M$. Vậy $m$ được định nghĩa tốt trên $X$, với $\pi^* m = m_M$, và nó có độ cong của $m_M$.
2. Điều kiện $\pi^* m = m_{\mathbb{D}}$ xác định $m$ trên mỗi $U$. Một ánh xạ phủ khác là $\pi \circ g$ với $g \in \operatorname{Aut}(\mathbb{D})$, và $(\pi \circ g)^* m = g^* m_{\mathbb{D}} = m_{\mathbb{D}}$. Nếu $F$ là một tự đẳng cấu của $X$ thì $F \circ \pi$ là một ánh xạ phủ khác, nên $\pi^* (F^* m) = (F \circ \pi)^* m = m_{\mathbb{D}}$, và $F^* m = m$.
:::

Mêtric ở phần 2 là *mêtric hyperbolic* của $X$. Vậy một mặt compact có giống $g \geq 2$ có một mêtric bảo giác với $K = -1$. Mục 10.5 tính diện tích của nó từ một đa giác và được $2 \pi (2g - 2)$, một đại lượng chỉ phụ thuộc vào $g$.

## Định lý Picard

::: theorem thm:unfm-picard (Định lý Picard nhỏ) {lean="none: Mathlib không có định lý Picard nhỏ, và chứng minh trong sách dùng định lý đơn trị hóa"}
Cho $f \colon \mathbb{C} \to \mathbb{C}$ là một hàm nguyên, và cho $a \neq b$ là hai số mà $f$ không nhận. Khi đó $f$ là hằng.
:::

::: proof
Ánh xạ $z \mapsto \frac{z - a}{b - a}$ đưa $a$ tới $0$ và $b$ tới $1$. Vậy ta có thể giả sử $a = 0$ và $b = 1$. Khi đó $f$ là một ánh xạ chỉnh hình từ $\mathbb{C}$ vào $X = \mathbb{C} \setminus \{ 0, 1 \}$. Theo @prop:unfm-list, có một ánh xạ phủ chỉnh hình $\pi \colon \mathbb{D} \to X$. Vì $\mathbb{C}$ đơn liên nên $f$ có một phép nâng liên tục $\tilde{f} \colon \mathbb{C} \to \mathbb{D}$ với $\pi \circ \tilde{f} = f$ (@cor:covr-simply-connected-lift). Theo @lem:unfm-cover, phép nâng này chỉnh hình. Nó là một hàm nguyên bị chặn, nên là hằng (@thm:cif-liouville), và do đó $f = \pi \circ \tilde{f}$ cũng là hằng.
:::

Hàm $e^z$ bỏ qua đúng một giá trị $0$, nên cần hai giá trị. Chứng minh chỉ dùng điều kiện $X$ hyperbolic: mọi ánh xạ chỉnh hình từ $\mathbb{C}$ vào một mặt Riemann hyperbolic đều là hằng. Chẳng hạn, không có các hàm nguyên khác hằng $x(t)$, $y(t)$ nào thỏa mãn $y^2 = x^5 - 1$. @fig:unfm-picard vẽ phủ của $\mathbb{C} \setminus \{ 0, 1 \}$.

::: figure fig:unfm-picard {fig=g6-unfm-picard width=0.95}
Phủ của $\mathbb{C} \setminus \{ 0, 1 \}$ bởi đĩa. (a) Các tam giác trắc địa có các đỉnh trên đường tròn đơn vị. Mỗi tam giác tô đậm được ánh xạ lên nửa mặt phẳng trên, và mỗi tam giác trắng lên nửa mặt phẳng dưới. Chỉ các tam giác lớn hơn được vẽ. (b) Mặt phẳng bỏ đi $0$ và $1$. Ba cạnh của một tam giác đi tới ba khoảng của trục thực. Các nhãn tại các đỉnh của tam giác ở giữa là các giới hạn của ánh xạ tại đó.
:::

::: check chk:unfm-metrics
1. Tìm độ cong của mêtric $\frac{4 |dz|}{1 - |z|^2}$ trên $\mathbb{D}$.
2. Tính $d(i, 1 + 2i)$ trong $H$.
3. Cho $f$ và $g$ là các hàm nguyên với $e^f + e^g = 1$. Chứng minh rằng cả hai đều là hằng.
:::
