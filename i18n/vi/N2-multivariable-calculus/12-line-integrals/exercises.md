---
title: Bài tập
source: content/N2-multivariable-calculus/12-line-integrals/exercises.md
source_hash: "8242070a"
translator: agent
reviewed_by: ""
---

::: exercise exr:li-scalar-practice {level=1}
Tính các tích phân đường theo độ dài cung.

1. $\int_{\boldsymbol{\gamma}} (x + y) \, ds$, trong đó $\boldsymbol{\gamma}$ là đoạn thẳng từ $(1, 0)$ đến $(0, 1)$.
2. $\int_{\boldsymbol{\gamma}} z \, ds$, trong đó $\boldsymbol{\gamma}(t) = (\cos t, \sin t, t)$ với $0 \le t \le 2\pi$. Đây là khối lượng của một sợi dây nằm dọc theo đường xoắn ốc, có khối lượng riêng $z$.
3. $\int_{\boldsymbol{\gamma}} x \, ds$, trong đó $\boldsymbol{\gamma}$ là đồ thị của $y = x^2$ từ $(0, 0)$ đến $(1, 1)$.
:::

::: exercise exr:li-vector-practice {level=1}
Tính $\int_{\boldsymbol{\gamma}} x^2 \, dx + xy \, dy$ từ $(0, 0)$ đến $(1, 1)$ dọc theo ba đường cong dưới đây. Trường $(x^2, xy)$ có bảo toàn không?

1. Đoạn thẳng $(t, t)$, $0 \le t \le 1$.
2. Parabol $(t, t^2)$, $0 \le t \le 1$.
3. Đường đi dọc theo trục $x$ đến $(1, 0)$, rồi đi thẳng lên $(1, 1)$.
:::

::: exercise exr:li-work-helix {level=1}
Tính công của lực $\mathbf{F}(x, y, z) = (-y, x, z)$ dọc theo đường xoắn ốc $(\cos t, \sin t, t)$ với $0 \le t \le 2\pi$. Sau đó tính công dọc theo chính đường xoắn ốc này, nhưng chạy từ $t = 2\pi$ ngược về $t = 0$.
:::

::: exercise exr:li-closed-practice {level=1}
Xác định những trường nào là trường đóng trên $\mathbb{R}^2$. Với mỗi trường đóng, hãy tìm một hàm thế.

1. $(2x + y, \, x + 2y)$.
2. $(y^2, \, 2xy + 1)$.
3. $(xy, \, xy)$.
4. $(e^x \cos y, \, -e^x \sin y)$.
:::

::: exercise exr:li-potential-space {level=2}
Cho $\mathbf{F}(x, y, z) = (2xz + y, \, x, \, x^2 + 1)$.

1. Chứng minh rằng $\mathbf{F}$ là trường đóng trên $\mathbb{R}^3$, và tìm một hàm thế bằng cách lấy tích phân theo từng tọa độ một.
2. Tìm lại hàm thế bằng @eq:li-poincare với $\mathbf{c} = \mathbf{0}$.
3. Tính công của $\mathbf{F}$ dọc theo đường cong $(t, 2t^2, 3t^3)$, $0 \le t \le 1$.
:::

::: exercise exr:li-central-work {level=2}
Cho $\mathbf{F}(\mathbf{x}) = \mathbf{x} / \lVert \mathbf{x} \rVert^3$ trên $\mathbb{R}^3 \setminus \{\mathbf{0}\}$. Đây là lực đẩy giữa hai điện tích cùng dấu, trong một hệ đơn vị thích hợp.

1. Tìm một hàm thế bằng @prop:li-central.
2. Tính công của $\mathbf{F}$ dọc theo một đường cong từ $(1, 0, 0)$ đến $(0, 3, 4)$ không đi qua gốc tọa độ.
3. Một điện tích di chuyển từ khoảng cách 1 đến khoảng cách $R$ tính từ gốc tọa độ. Tìm công, và giới hạn của nó khi $R \to \infty$.
:::

::: exercise exr:li-ellipse-circulation {level=2}
Cho $\boldsymbol{\gamma}(t) = (a\cos t, b\sin t)$, $0 \le t \le 2\pi$, với $a, b > 0$, chạy một vòng quanh elip.

1. Tính $\oint_{\boldsymbol{\gamma}} x \, dy$ và $\oint_{\boldsymbol{\gamma}} -y \, dx$.
2. Tính $\frac12 \oint_{\boldsymbol{\gamma}} x \, dy - y \, dx$ và so sánh với diện tích của elip.
3. $\oint_{\boldsymbol{\gamma}} x \, dx$ bằng bao nhiêu? Giải thích kết quả bằng @thm:gradient-theorem.
:::

::: exercise exr:li-estimate {level=2}
1. Cho $\mathbf{F}(x, y) = (\sin(xy), \, \cos(x + y))$ và cho $C$ là đường tròn đơn vị. Dùng @prop:li-rules để chứng minh rằng $\big| \oint_C \mathbf{F} \cdot d\mathbf{r} \big| \le 2\sqrt2\,\pi$.
2. Cho ví dụ một trường và một đường cong mà với chúng cận $ML$ của @prop:li-rules xảy ra dấu bằng.
3. Cho $\boldsymbol{\gamma}_n$ là đường tròn bán kính $1/n$ tâm $\mathbf{p}$, và cho $\mathbf{F}$ liên tục gần $\mathbf{p}$. Chứng minh rằng $\oint_{\boldsymbol{\gamma}_n} \mathbf{F} \cdot d\mathbf{r} \to 0$ khi $n \to \infty$. Vì sao điều này không còn đúng với trường góc và $\mathbf{p} = \mathbf{0}$?
:::

::: exercise exr:li-wire-helix {level=2}
Cho $\mathbf{B}$ là trường của @rem:li-wire.

1. Tính tích phân đường của $\mathbf{B}$ dọc theo đường xoắn ốc $(\cos t, \sin t, t)$, $0 \le t \le 4\pi$.
2. Cho $V$ là $\mathbb{R}^3$ bỏ đi nửa mặt phẳng $\{(x, 0, z) : x \le 0\}$. Chứng minh rằng $\mathbf{B}$ bảo toàn trên $V$, với góc $\theta(x, y)$ của @prop:li-angle-potential là một hàm thế.
3. Đường xoắn ốc ở phần 1 bắt đầu tại $(1, 0, 0)$ và kết thúc tại $(1, 0, 4\pi)$, và $\theta$ có giá trị 0 tại cả hai điểm. Vì sao điều này không mâu thuẫn với @thm:gradient-theorem?
:::

::: exercise exr:li-compute {level=2 compute=true}
Dùng hàm `Polyline` của `examples/N2/lineint`, hàm tính @eq:li-polyline, và hàm `Winding`, hàm áp dụng cách tính đó cho trường góc $\mathbf{A}_{\mathbf{p}}$ rồi chia cho $2\pi$.

1. Với trường quay $(-y, x)$ và đa giác đóng đi qua $m$ điểm cách đều trên đường tròn đơn vị, hãy tính giá trị ước lượng với $m = 10, 100, 1000$. Chứng minh rằng giá trị đúng của tổng là $m \sin(2\pi/m)$, và sai số xấp xỉ $-(2\pi)^3 / (6m^2)$.
2. Lấy 2000 điểm trên đường ốc sên (limaçon) của @fig:li-winding-number và tính các số vòng quấn quanh $\mathbf{p}_1 = (0.25, 0)$, $\mathbf{p}_2 = (1, 0)$ và $\mathbf{p}_3 = (-0.6, 0)$.
3. Đường ốc sên đi qua gốc tọa độ. Chương trình trả về gì nếu trung điểm của một dây cung trùng đúng với điểm $\mathbf{p}$? @pit:li-winding-on-curve nói gì về điều này?
:::

::: exercise exr:li-flow-no-cycle {level=3}
Cho $U \subseteq \mathbb{R}^n$ là tập mở, cho $f \colon U \to \mathbb{R}$ thuộc lớp $C^1$, và cho $\boldsymbol{\gamma} \colon I \to U$ là một đường dòng của $\nabla f$ trên một khoảng mở $I$.

1. Chứng minh rằng $\frac{d}{dt} f(\boldsymbol{\gamma}(t)) = \lVert \nabla f(\boldsymbol{\gamma}(t)) \rVert^2$. Vậy $f$ tăng dọc theo mỗi đường dòng của gradient của nó.
2. Giả sử $\boldsymbol{\gamma}(a) = \boldsymbol{\gamma}(b)$ với hai điểm $a < b$ của $I$. Chứng minh rằng $\boldsymbol{\gamma}$ là hằng trên $[a, b]$.
3. Trường quay có các đường dòng đóng, đó là các đường tròn tâm tại gốc tọa độ. Phần 2 cho biết điều gì về trường này?
:::

::: exercise exr:li-winding-constant {level=3}
Cho $\boldsymbol{\gamma}$ là một đường cong đóng trơn từng khúc trong $\mathbb{R}^2$ với vết $K$ và độ dài $L$.

1. Chứng minh rằng $\lVert \mathbf{u} / \lVert \mathbf{u} \rVert^2 - \mathbf{v} / \lVert \mathbf{v} \rVert^2 \rVert = \lVert \mathbf{u} - \mathbf{v} \rVert / (\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert)$ với mọi $\mathbf{u}, \mathbf{v} \in \mathbb{R}^2$ khác không, và suy ra cùng cận đó cho $\lVert \mathbf{A}(\mathbf{u}) - \mathbf{A}(\mathbf{v}) \rVert$.
2. Cho $\mathbf{p}_0 \notin K$ và cho $d > 0$ là khoảng cách từ $\mathbf{p}_0$ đến $K$. Chứng minh rằng $|w(\boldsymbol{\gamma}, \mathbf{p}) - w(\boldsymbol{\gamma}, \mathbf{p}_0)| \le L \lVert \mathbf{p} - \mathbf{p}_0 \rVert / (\pi d^2)$ khi $\lVert \mathbf{p} - \mathbf{p}_0 \rVert < d/2$.
3. Suy ra rằng $w(\boldsymbol{\gamma}, \mathbf{p})$ như nhau với mọi điểm $\mathbf{p}$ của một tập liên thông đường không giao với $K$.
4. Cho $K$ nằm trong hình tròn $B(\mathbf{0}, \rho)$. Chứng minh rằng $w(\boldsymbol{\gamma}, \mathbf{p}) = 0$ với mỗi điểm $\mathbf{p}$ nối được với một điểm bên ngoài hình tròn bằng một đường đi nằm ngoài $K$.
:::

::: exercise exr:li-dog-leash {level=3}
Một người đi bộ quanh một cái cây theo đường cong đóng $\boldsymbol{\delta} \colon [a, b] \to \mathbb{R}^2$, và con chó của người đó đi theo đường cong đóng $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^2$. Cái cây ở gốc tọa độ, và sợi dây dắt chó ngắn hơn khoảng cách từ người đến cây:
$$ \lVert \boldsymbol{\gamma}(t) - \boldsymbol{\delta}(t) \rVert < \lVert \boldsymbol{\delta}(t) \rVert \quad \text{với mọi } t . $$
Cả hai đường cong đều trơn từng khúc với cùng một phân hoạch. Chứng minh rằng $w(\boldsymbol{\gamma}, \mathbf{0}) = w(\boldsymbol{\delta}, \mathbf{0})$: con chó đi quanh cây đúng bằng số vòng của người.
:::

::: exercise exr:li-punctured-plane {level=3}
Cho $\mathbf{F}$ là một trường đóng trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, và đặt $c = \frac{1}{2\pi} \oint_C \mathbf{F} \cdot d\mathbf{r}$, trong đó $C$ là đường tròn đơn vị chạy ngược chiều kim đồng hồ. Chứng minh rằng $\mathbf{F} - c\mathbf{A}$ bảo toàn trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$. Vậy, sai khác một gradient, mỗi trường đóng trên mặt phẳng bỏ đi một điểm là một bội của trường góc.
:::

::: exercise exr:li-gradient-lean {level=3 lean=true}
Trong Mathlib, `fderiv ℝ f x` là đạo hàm toàn phần của $f$ tại $x$ dưới dạng một ánh xạ tuyến tính, `deriv γ t` là vận tốc của một đường cong, và `integral_eq_sub_of_hasDerivAt` là định lý cơ bản thứ hai của giải tích. Hãy chứng minh @thm:gradient-theorem trong Lean cho một đường cong thuộc lớp $C^1$ trong mặt phẳng:
```lean
theorem gradient_theorem (f : ℝ × ℝ → ℝ) (γ : ℝ → ℝ × ℝ) (hf : ContDiff ℝ 1 f)
    (hγ : ContDiff ℝ 1 γ) (a b : ℝ) :
    ∫ t in a..b, fderiv ℝ f (γ t) (deriv γ t) = f (γ b) - f (γ a)
```
Hàm dưới dấu tích phân `fderiv ℝ f (γ t) (deriv γ t)` chính là $\nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$.
:::

::: lean exr:li-gradient-lean
:::

::: exercise exr:li-fta {level=4 source=gauss1799}
Bài tập này chứng minh định lý cơ bản của đại số bằng số vòng quấn. Gauss đưa ra chứng minh đầu tiên của định lý này, một chứng minh được chấp nhận trong một thời gian dài, trong luận án tiến sĩ năm 1799 của ông [@gauss1799]. Ông theo dõi hai đường cong trong mặt phẳng mà trên đó phần thực và phần ảo của đa thức bằng 0, và chứng minh rằng chúng phải cắt nhau. Chứng minh dưới đây dùng cùng ý tưởng về một đường cong đi vòng quanh một điểm, bằng ngôn ngữ của chương này.

Đồng nhất $\mathbb{C}$ với $\mathbb{R}^2$. Cho $p(z) = z^n + a_{n-1} z^{n-1} + \dots + a_1 z + a_0$ với các hệ số phức và $n \ge 1$, và giả sử $p(z) \ne 0$ với mọi $z$. Với $\rho \ge 0$, đặt $\boldsymbol{\gamma}_\rho(t) = p(\rho e^{it})$, $0 \le t \le 2\pi$, một đường cong đóng thuộc lớp $C^1$ không đi qua $\mathbf{0}$.

1. Chứng minh rằng $w(\boldsymbol{\gamma}_0, \mathbf{0}) = 0$.
2. Chứng minh rằng $\rho \mapsto w(\boldsymbol{\gamma}_\rho, \mathbf{0})$ liên tục trên $[0, \infty)$, và do đó nó là hằng.
3. Cho $\rho > 1 + |a_0| + \dots + |a_{n-1}|$ và $\boldsymbol{\delta}(t) = \rho^n e^{int}$. Chứng minh rằng $|p(\rho e^{it}) - \rho^n e^{int}| < \rho^n$, và dùng @exr:li-dog-leash để chứng minh rằng $w(\boldsymbol{\gamma}_\rho, \mathbf{0}) = n$.
4. Kết luận rằng $p$ có một nghiệm.
:::

## Cùng trao đổi

- Trong @ex:li-two-paths, hai đường đi có cùng hai đầu mút cho hai tích phân đường khác nhau, nhưng với một trường gradient thì mọi đường đi đều cho cùng một giá trị. Hãy trao đổi về một ví dụ vật lý cho mỗi loại, chẳng hạn leo lên một ngọn đồi và đẩy một cái thùng trên một sàn nhà nhám.
- Một trường có thể là trường đóng trên một tập mà vẫn không bảo toàn trên tập đó. Hãy thảo luận với một người bạn xem tính chất nào của tập gây ra điều này, và vì sao một hình vành khăn và một mặt phẳng bỏ đi một điểm có tính chất đó còn một hình sao thì không.
- Số vòng quấn là một tích phân, nhưng nó luôn là một số nguyên. Hãy tìm một đại lượng hằng ngày được định nghĩa bằng một tổng hay một giới hạn nhưng chỉ nhận các giá trị nguyên, và so sánh.
- Hãy giảng định lý gradient cho một người đã biết định lý cơ bản của giải tích, với hình ảnh một người leo núi trên bản đồ có các đường đồng mức, như trong @fig:li-gradient-contours.
- Một dự án nhỏ: vẽ tay một đường cong đóng trên máy tính bảng hoặc bằng chuột, lưu các điểm lại, và tính số vòng quấn của nó quanh vài điểm bằng `Winding`. Ghi số vòng quấn bên cạnh mỗi điểm, như trong @fig:li-winding-number.
