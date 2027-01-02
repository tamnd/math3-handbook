---
title: Một vật săn mồi có thể no
source: content/C23-mathematical-biology/02-competing-species/07-lvco-rosenzweig-macarthur.md
source_hash: "fbd7d49e"
translator: agent
reviewed_by: ""
---

Trong @cor:lvco-predator-capacity, một vật săn mồi ăn con mồi với tốc độ tỉ lệ với con mồi, không có giới hạn. Một vật săn mồi thật cần thời gian để bắt và ăn mỗi con mồi, nên tốc độ ăn của nó chững lại khi con mồi nhiều. Điều này thay đổi gì? Với một mô hình, câu trả lời là đầy đủ, và thêm thức ăn cho con mồi có thể phá hủy sự cân bằng.

## Mô hình

Tốc độ mà một vật săn mồi ăn con mồi, như một hàm của mật độ con mồi, là **đáp ứng chức năng** của vật săn mồi [@holling1959]. Ta lấy đáp ứng tăng như $x$ khi $x$ nhỏ và tiến dần tới mức $1$:
$$ h(x) = \frac{x}{1 + x} . $$
Nó tăng, với $h(0) = 0$, $h'(x) = 1/(1 + x)^2$ và $h(x) < 1$.

::: definition def:lvco-rosenzweig-macarthur (Mô hình Rosenzweig-MacArthur) {lean="none: một định nghĩa của mô hình, không có mệnh đề nào để kiểm tra"}
Cho $K > 0$ và $m > d > 0$. **Mô hình Rosenzweig-MacArthur** là
$$ x' = x \Big( 1 - \frac{x}{K} \Big) - \frac{m x y}{1 + x} , \qquad y' = y \Big( \frac{m x}{1 + x} - d \Big) $$ {#eq:lvco-rm}
trên góc phần tư đóng $x, y \ge 0$. Ở đây $x$ là con mồi, với sức chứa $K$, và $y$ là vật săn mồi, với tốc độ ăn lớn nhất $m$ và tốc độ chết $d$.
:::

Mô hình được viết theo đơn vị đã đổi thang đo: con mồi tăng với tốc độ $1$ khi nó hiếm, và mật độ con mồi tại đó một vật săn mồi ăn với một nửa tốc độ lớn nhất của nó là $1$. Với $g(x) = (1 - x/K)(1 + x)$, các phương trình trở thành
$$ x' = h(x) \big( g(x) - m y \big) , \qquad y' = y \big( m h(x) - d \big) . $$ {#eq:lvco-rm-factored}
Vậy đường đẳng khuynh không của con mồi trong góc phần tư mở là parabol $y = g(x)/m$, có đỉnh tại $x = (K - 1)/2$ và có không điểm tại $x = K$. Đường đẳng khuynh không của vật săn mồi là đường thẳng đứng $x = \hat x$, trong đó $m h(\hat x) = d$:
$$ \hat x = \frac{d}{m - d} , \qquad \hat y = \frac{g(\hat x)}{m} . $$
Điều kiện $m > d$ làm cho $\hat x$ dương. Nếu $\hat x < K$, thì $E = (\hat x, \hat y)$ là điểm cân bằng duy nhất trong góc phần tư mở. Các điểm cân bằng khác là $(0, 0)$ và $(K, 0)$.

## Ma trận Jacobi tại E

Cho $\hat x < K$. Tại $E$ ta có $g(\hat x) = m \hat y$ và $m h(\hat x) = d$, nên các đạo hàm của @eq:lvco-rm-factored cho
$$ J = \begin{pmatrix} h(\hat x) g'(\hat x) & -d \\ \nu & 0 \end{pmatrix} , \qquad \nu = m h'(\hat x) \hat y > 0 . $$ {#eq:lvco-rm-jacobian}
Vì $g'(x) = (K - 1 - 2x)/K$, vết và định thức là
$$ \operatorname{tr} J = \frac{\hat x (K - 1 - 2\hat x)}{K (1 + \hat x)} , \qquad \det J = d \nu > 0 . $$
Vậy dấu của vết quyết định. $E$ hút các nghiệm ở gần nếu $\hat x > (K - 1)/2$, ở bên phải đỉnh, và nó đẩy chúng ra xa nếu $\hat x < (K - 1)/2$, ở bên trái đỉnh. Tại đỉnh, các trị riêng là $\pm i \sqrt{d\nu}$, và phần tuyến tính không quyết định được gì.

## Định lý

::: theorem thm:lvco-rosenzweig (Ba chế độ của mô hình Rosenzweig-MacArthur) {lean="none: Mathlib chưa có định lý Poincaré-Bendixson và chưa có tiêu chuẩn Dulac"}
Cho $K > 0$, $m > d > 0$ và $\hat x = d/(m - d)$ trong @eq:lvco-rm. Mọi nghiệm với $x(0), y(0) \ge 0$ đều tồn tại với mọi $t \ge 0$ và bị chặn.

1. Nếu $\hat x \ge K$, mọi nghiệm với $x(0) > 0$ và $y(0) \ge 0$ đều dần tới $(K, 0)$: vật săn mồi chết hết.
2. Nếu $(K - 1)/2 \le \hat x < K$, thì $E$ ổn định, và mọi nghiệm xuất phát từ góc phần tư mở đều dần tới $E$.
3. Nếu $\hat x < (K - 1)/2$, thì $E$ đẩy các nghiệm ở gần ra xa, góc phần tư mở chứa một quỹ đạo tuần hoàn, và tập giới hạn $\omega$ của mọi điểm của góc phần tư mở khác $E$ đều là một quỹ đạo tuần hoàn.
:::

Kế hoạch của chứng minh có bốn bước.

1. Các nghiệm bị chặn, và các trục là bất biến.
2. Với $\hat x \ge K$, một hàm Lyapunov và nguyên lý LaSalle cho giới hạn $(K, 0)$.
3. Với $\hat x < K$, không tập giới hạn nào của một nghiệm dương gặp các trục (@lem:lvco-rm-boundary).
4. Với $\hat x$ ở bên phải đỉnh hoặc tại đỉnh, một hàm Dulac loại trừ các chu trình, và tính ổn định của $E$ (@lem:lvco-weak-focus tại đỉnh) loại trừ các quỹ đạo rời $E$ rồi trở về $E$. Với $\hat x$ ở bên trái đỉnh, $E$ đẩy các nghiệm ở gần ra xa, và định lý Poincaré-Bendixson chỉ để lại các chu trình.

::: lemma lem:lvco-rm-boundary (Các tập giới hạn tránh các trục) {lean="none: Mathlib có tập giới hạn, nhưng chưa có mệnh đề nào về hệ này"}
Cho $\hat x < K$, và cho $\mathbf{p}$ nằm trong góc phần tư mở. Khi đó $\omega(\mathbf{p})$ không chứa điểm nào của các trục.
:::

::: proof
Nghiệm xuất phát từ $\mathbf{p}$ bị chặn theo Bước 1 của định lý, được chứng minh ở dưới. Vậy theo @lem:lyap-limit-set, tập $\omega(\mathbf{p})$ compact và bất biến, và nghiệm của mỗi điểm của nó tồn tại với mọi $t \in \mathbb{R}$ và ở lại trong $\omega(\mathbf{p})$. Các trục là bất biến. Trên trục $y$, $y' = -dy$, và trên trục $x$, $x' = x(1 - x/K)$.

(i) Một điểm $(0, y_0)$ với $y_0 > 0$ không thuộc $\omega(\mathbf{p})$: nghiệm $y_0 e^{-dt}$ của nó không bị chặn khi $t \to -\infty$.

(ii) Một điểm $(x_0, 0)$ với $x_0 > K$ không thuộc $\omega(\mathbf{p})$: nghiệm logistic của nó tăng không bị chặn khi $t$ giảm, và nó không tồn tại với mọi $t \le 0$.

(iii) Giả sử $(0, 0) \in \omega(\mathbf{p})$. Chọn $\varepsilon > 0$ với $\varepsilon < \hat x$ và $\varepsilon (1/K + m) < 1$. Trong hộp $B = [0, \varepsilon]^2$, bỏ đi các trục, ta có $x' > 0$ và $y' < 0$, vì $m h(x) < d$ với $x < \hat x$. Nghiệm xuất phát từ $\mathbf{p}$ không ở lại trong $B$ từ một thời điểm nào đó trở đi, vì ở đó $x' \ge c x$ với $c = 1 - \varepsilon(1/K + m) > 0$, nên $x$ sẽ tăng không bị chặn. Vậy nó ở ngoài $B$ tại những thời điểm muộn tùy ý, và nó đến gần $(0, 0)$ tại các thời điểm $t_k \to \infty$. Gọi $s_k$ là thời điểm cuối cùng trước $t_k$ mà tại đó nghiệm không nằm trong phần trong của $B$. Khi đó $s_k \to \infty$, nghiệm nằm trên biên của $B$ tại thời điểm $s_k$, và nó ở lại trong $B$ từ $s_k$ tới $t_k$. Trong $B$, cỡ $x$ tăng, nên $x(s_k) \le x(t_k) \to 0$. Nghiệm chỉ có thể đi vào $B$ qua cạnh trên $y = \varepsilon$, vì trên cạnh $x = \varepsilon$ trường hướng ra ngoài $B$ và các trục là bất biến. Vậy các điểm $(x(s_k), \varepsilon)$ dần tới $(0, \varepsilon)$, điểm này thuộc $\omega(\mathbf{p})$, trái với (i).

(iv) Một điểm $(x_0, 0)$ với $0 < x_0 < K$ không thuộc $\omega(\mathbf{p})$: nghiệm logistic của nó dần tới $(0, 0)$ khi $t \to -\infty$, và $\omega(\mathbf{p})$ đóng và bất biến, nên nó sẽ chứa $(0, 0)$, trái với (iii).

(v) Giả sử $(K, 0) \in \omega(\mathbf{p})$. Chọn $\varepsilon > 0$ với $K - \varepsilon > \hat x$, và chọn $\eta > 0$. Trong hộp $B = [K - \varepsilon, K + \varepsilon] \times [0, \eta]$, bỏ đi trục, ta có $y' > 0$, vì $m h(x) > d$ với $x > \hat x$. Nếu nghiệm ở lại trong $B$ từ một thời điểm nào đó trở đi, $y$ sẽ tăng tới một giới hạn dương, và không điểm nào có $y = 0$ có thể thuộc $\omega(\mathbf{p})$. Vậy, như ở (iii), có các thời điểm $t_k \to \infty$ với $\varphi_{t_k}(\mathbf{p}) \to (K, 0)$ và các thời điểm đi vào $s_k < t_k$ với $s_k \to \infty$, sao cho nghiệm ở lại trong $B$ từ $s_k$ tới $t_k$. Vì $y$ tăng trong $B$, nên $y(s_k) \le y(t_k) \to 0$. Nghiệm không thể đi vào qua cạnh trên, nơi $y' > 0$, nên nó đi vào qua một cạnh bên, tại $(K \pm \varepsilon, y(s_k))$. Một dãy con của các điểm này dần tới $(K + \varepsilon, 0)$ hoặc tới $(K - \varepsilon, 0)$, và khi đó điểm ấy thuộc $\omega(\mathbf{p})$, trái với (ii) hoặc (iv).

Năm loại điểm này phủ hết hai trục.
:::

Tại đỉnh, phần tuyến tính là một phép quay, và ta cần thêm một bổ đề. Nó dùng hàm Dulac
$$ \psi(x, y) = \frac{(1 + x) \, y^{\gamma}}{x} , \qquad \gamma = \frac{4\hat x - K + 1}{K (m - d)} - 1 , $$ {#eq:lvco-dulac}
trên góc phần tư mở. Ta viết $\mathbf{F}$ cho trường của @eq:lvco-rm. Khi đó $\psi F_1 = y^\gamma (g(x) - my)$ và $\psi F_2 = y^{\gamma + 1} (m - d)(1 - \hat x / x)$, và một phép tính ngắn cho
$$ \operatorname{div}(\psi \mathbf{F}) = \frac{y^{\gamma}}{K x} \Big( -2 (x - \hat x)^2 - \hat x (2 \hat x + 1 - K) \Big) . $$ {#eq:lvco-dulac-div}
Nếu $\hat x \ge (K - 1)/2$, biểu thức trong ngoặc $\le 0$, và nó chỉ có thể bằng $0$ trên đường thẳng $x = \hat x$. Vậy $\psi$ là một hàm Dulac trên góc phần tư mở theo nghĩa của @def:phpl-dulac.

::: lemma lem:lvco-weak-focus (Điểm cân bằng tại đỉnh là ổn định) {lean="none: Mathlib chưa có định lý Green ở dạng này và chưa có ánh xạ trở về"}
Cho $\hat x = (K - 1)/2$ với $K > 1$. Khi đó $E$ là một điểm cân bằng ổn định của @eq:lvco-rm.
:::

::: proof
Đặt $u = x - \hat x$ và $v = y - \hat y$. Tại đỉnh $\operatorname{tr} J = 0$, nên theo @eq:lvco-rm-jacobian và định lý Taylor
$$ u' = -d v + q_1(u, v) , \qquad v' = \nu u + q_2(u, v) , $$
với $\lvert q_1 \rvert, \lvert q_2 \rvert \le L (u^2 + v^2)$ gần $(0, 0)$. Định nghĩa $\varrho \ge 0$ và một góc $\theta$ bởi $\sqrt{\nu} \, u = \varrho \cos \theta$ và $\sqrt{d} \, v = \varrho \sin \theta$. Một phép tính cho
$$ \varrho \varrho' = \nu u q_1 + d v q_2 , \qquad \varrho^2 \theta' = \sqrt{\nu d} \big( \varrho^2 + u q_2 - v q_1 \big) . $$
Vậy có $\kappa > 0$ và $\varrho_1 > 0$ với $\lvert \varrho' \rvert \le \kappa \varrho^2$ và $\theta' \ge \sqrt{\nu d}/2$ khi $\varrho \le \varrho_1$.

Bước 1. Các quỹ đạo gần $E$ quay trở lại. Đặt $T = 4\pi / \sqrt{\nu d}$, và cho $\varrho(0) = \varrho_0$ với $2 \varrho_0 \le \varrho_1$ và $\kappa \varrho_0 T \le 1/3$. Từ $\lvert (1/\varrho)' \rvert \le \kappa$ ta được $\frac34 \varrho_0 \le \varrho(t) \le \frac32 \varrho_0$ với $0 \le t \le T$. Trong khoảng thời gian ấy, $\theta$ tăng ít nhất $2\pi$. Vậy nghiệm xuất phát từ một điểm $\mathbf{p}$ của nửa đường thẳng $\Sigma = \{ x = \hat x, \ y > \hat y \}$, nơi $\theta = \pi/2$, lại gặp $\Sigma$. Gọi $\mathbf{p}_1$ là điểm trở về đầu tiên của nó, và $C$ là đường cong đóng gồm cung từ $\mathbf{p}$ tới $\mathbf{p}_1$ và đoạn thẳng của $\Sigma$ giữa hai điểm ấy. Cung quay một vòng quanh $E$ ngược chiều kim đồng hồ, vì $\theta' > 0$, và $C$ là một đường cong đóng đơn trong hình vành khăn $\frac34 \varrho_0 \le \varrho \le \frac32 \varrho_0$. Gọi $R$ là phần trong của nó. Tập $\varrho < \frac34 \varrho_0$ liên thông và không gặp $C$, và $C$ quấn một vòng quanh tâm $E$ của tập ấy, nên tập này nằm trong $R$. Tập $\varrho > \frac32 \varrho_0$ liên thông, không bị chặn và không gặp $C$, nên nó nằm ở phần ngoài, và $R$ nằm trong tập $\varrho \le \frac32 \varrho_0$.

Bước 2. Điểm trở về gần $E$ hơn. Trên $\Sigma$, $x' = h(\hat x)(g(\hat x) - my) < 0$, nên dòng cắt $\Sigma$ từ phải sang trái. Giả sử $\mathbf{p}_1$ nằm phía trên $\mathbf{p}$. Khi đó $R$ nằm ở bên phải đoạn thẳng, nên pháp tuyến hướng ra ngoài trên đoạn thẳng là $(-1, 0)$. Trên cung, $\mathbf{F}$ tiếp xúc với $C$. Theo @prop:green-flux-form cho trường $\psi \mathbf{F}$, trường này thuộc lớp $C^1$ trên góc phần tư mở,
$$ \iint_R \operatorname{div}(\psi \mathbf{F}) \, dA = \int_{\text{đoạn thẳng}} \psi \cdot (-x') \, dy > 0 . $$
Nhưng vế trái âm theo @eq:lvco-dulac-div, vì hàm dưới dấu tích phân $\le 0$ và chỉ bằng $0$ trên một đường thẳng. Điều này sai. Nếu $\mathbf{p}_1 = \mathbf{p}$ thì quỹ đạo là tuần hoàn và nằm trong góc phần tư mở, điều mà @thm:phpl-dulac loại trừ. Vậy $\mathbf{p}_1$ nằm phía dưới $\mathbf{p}$.

Bước 3. Tính ổn định. Bây giờ $R$ nằm ở bên trái đoạn thẳng, nơi dòng đi vào $R$. Không quỹ đạo nào cắt cung, vì cung là một phần của một quỹ đạo. Vậy $\overline{R}$ bất biến dương. Cho $\varepsilon > 0$, và chọn $\varrho_0$ như trên với $\frac32 \varrho_0 < \varepsilon$ theo biến $\varrho$. Mọi nghiệm xuất phát trong tập $\varrho < \frac34 \varrho_0$ đều ở lại trong $\overline{R}$, nên nó giữ $\varrho \le \frac32 \varrho_0 < \varepsilon$. Vì mỗi đại lượng trong $\varrho$ và khoảng cách Euclid tới $E$ không vượt quá một hằng số nhân với đại lượng kia, nên $E$ ổn định.
:::

::: proof {of=thm:lvco-rosenzweig}
Bước 1. Các cận. Các trục là bất biến, nên góc phần tư đóng bất biến. Vì $x' \le x(1 - x/K)$, ta được $x(t) \le \max(x(0), K)$. Tổng $z = x + y$ thỏa mãn
$$ z' = x \Big( 1 - \frac{x}{K} \Big) - d y = x \Big( 1 + d - \frac{x}{K} \Big) - d z \le \frac{K (1 + d)^2}{4} - d z , $$
nên $z(t) \le \max \big( z(0), K(1 + d)^2/(4d) \big)$. Một nghiệm ở lại trong một tập compact thì tồn tại với mọi $t \ge 0$ theo @thm:exu-blowup.

Bước 2. Trường hợp 1, $\hat x \ge K$. Trên $(0, \infty) \times \mathbb{R}$, đặt
$$ V(x, y) = \int_K^x \frac{h(s) - h(K)}{h(s)} \, ds + y . $$
Theo @eq:lvco-rm-factored,
$$ \dot V = \big( h(x) - h(K) \big) \big( g(x) - my \big) + y \big( m h(x) - d \big) = \big( h(x) - h(K) \big) g(x) + y \big( m h(K) - d \big) . $$
Hàm $h$ tăng và $g$ có dấu của $K - x$, nên số hạng thứ nhất $\le 0$ và chỉ bằng $0$ tại $x = K$. Ngoài ra $m h(K) \le m h(\hat x) = d$. Vậy $\dot V \le 0$ với $y \ge 0$. Tích phân dần tới $\infty$ khi $x \to 0$, vì $h(s) \le s$, và khi $x \to \infty$, vì hàm dưới dấu tích phân dần tới $1 - h(K) > 0$. Vậy với $x(0) > 0$ và $y(0) \ge 0$, tập các điểm có $y \ge 0$ và $V \le V(x(0), y(0))$ compact và bất biến dương. Tại nơi $\dot V = 0$ ta có $x = K$. Trên một nghiệm ở lại trên đường thẳng $x = K$ ta có $0 = x' = -m h(K) y$, nên $y = 0$. Theo @thm:lyap-lasalle, nghiệm dần tới $(K, 0)$.

Bước 3. Cho $\hat x < K$, và cho $\mathbf{p}$ nằm trong góc phần tư mở. Theo @lem:lvco-rm-boundary, $\omega(\mathbf{p})$ nằm trong góc phần tư mở, nơi $E$ là điểm cân bằng duy nhất.

Bước 4. Trường hợp 2, $(K - 1)/2 \le \hat x < K$. Trước hết, $E$ ổn định: nếu $\hat x > (K - 1)/2$, cả hai trị riêng của $J$ có phần thực âm, và @thm:lzn-attracting áp dụng được; nếu $\hat x = (K - 1)/2$, @lem:lvco-weak-focus áp dụng được. Nghiệm xuất phát từ $\mathbf{p}$ nằm trong một tập compact có ba điểm cân bằng, nên theo @cor:pbt-general chỉ còn ba khả năng. Một quỹ đạo tuần hoàn trong góc phần tư mở bị loại trừ theo @thm:phpl-dulac với hàm Dulac @eq:lvco-dulac; góc phần tư mở lồi, nên nó chứa phần trong của mỗi đường cong đóng đơn nằm trong nó. Ở khả năng thứ ba, $\omega(\mathbf{p})$ sẽ chứa một quỹ đạo $\Gamma$ khác $E$ có tập giới hạn $\alpha$ là $E$. Lấy $\mathbf{q} \in \Gamma$, và $\delta > 0$ sao cho các nghiệm xuất phát cách $E$ không quá $\delta$ luôn cách $E$ không quá $\lvert \mathbf{q} - E \rvert / 2$. Một điểm $\varphi_{-s}(\mathbf{q})$ nào đó với $s > 0$ cách $E$ không quá $\delta$, và nghiệm của nó đạt tới $\mathbf{q}$ tại thời điểm $s$, điều này sai. Vậy $\omega(\mathbf{p}) = \{ E \}$.

Bước 5. Trường hợp 3, $\hat x < (K - 1)/2$. Bây giờ $\operatorname{tr} J > 0$ và $\det J > 0$, nên cả hai trị riêng của $J$ có phần thực dương. Cho $\mathbf{p} \ne E$ nằm trong góc phần tư mở, và giả sử $E \in \omega(\mathbf{p})$. Với $\delta$, $C$ và $\mu$ lấy từ @prop:lzn-repelling, như trong chứng minh @thm:pbt-trapping, ta được $\lvert \mathbf{p} - E \rvert \le C e^{-\mu t_k} \delta \to 0$ với các thời điểm $t_k \to \infty$, nên $\mathbf{p} = E$, điều này sai. Cùng với Bước 3, $\omega(\mathbf{p})$ không chứa điểm cân bằng nào. Nghiệm nằm trong một tập compact, nên $\omega(\mathbf{p})$ là một quỹ đạo tuần hoàn theo @thm:pbt-poincare-bendixson. Nó nằm trong góc phần tư mở.
:::

Giả thiết $m > d$ không phải là một hạn chế: nếu $m \le d$, thì $m h(x) < d$ với mọi $x$. Vì $x(t) \le X = \max(x(0), K)$, ta được $y'/y \le m h(X) - d < 0$, và vật săn mồi chết hết với mọi điểm xuất phát.

::: example ex:lvco-enrichment (Ba sức chứa)
Lấy $m = 2$ và $d = 1$, để $\hat x = 1$ với mọi $K$. Các số này là số tự đặt ra. Chương trình theo dõi nghiệm xuất phát từ $(0.5, 0.5)$ bằng phương pháp Runge-Kutta cấp bốn với bước $0.01$.

| $K$ | trường hợp | $\hat y$ | trị riêng của $J$ | khoảng cách tới giới hạn tại $t = 100$, $1000$, $10000$ |
| --- | --- | --- | --- | --- |
| $1$ | 1, biên | $0$ | $-1$, $0$ | $0.02427$, $0.002764$, $0.000282$ |
| $2$ | 2 | $0.5$ | $-0.125 \pm 0.484123 i$ | $1.594 \cdot 10^{-6}$, $6.3 \cdot 10^{-15}$, $6.3 \cdot 10^{-15}$ |
| $3$ | 2, đỉnh | $0.666667$ | $\pm 0.57735 i$ | $0.2747$, $0.08478$, $0.0342$ |
| $5$ | 3 | $0.8$ | $0.1 \pm 0.6245 i$ | không có: một chu trình |

Với $K = 1$, giới hạn là $(1, 0)$, và bảng cho ma trận Jacobi tại đó. Với $K = 2$ và $K = 3$, giới hạn là $E$. Tại hai giá trị biên, sự tiến tới giới hạn chậm: từ $t = 1000$ đến $t = 10000$, khoảng cách giảm theo hệ số $9.8$ với $K = 1$ và $2.5$ với $K = 3$, trong khi với $K = 2$ nó chạm tới mức sai số làm tròn. Với $K = 5$, nghiệm dần tới một chu trình, mà @exr:lvco-period-five tính. @fig:lvco-enrichment cho thấy các trường hợp $K = 2$ và $K = 5$.

```go file=examples/C23/competition/predator.go region=breakeven
// BreakEven returns the prey level xh = d/(m - d) at which the predator neither grows nor
// declines, the predator level yh = (1 - xh/K)(1 + xh)/m of the inner equilibrium, and
// the trace of the Jacobian matrix there.
func BreakEven(k, m, d float64) (xh, yh, trace float64) {
    xh = d / (m - d)
    yh = (1 - xh/k) * (1 + xh) / m
    trace = xh * (k - 1 - 2*xh) / (k * (1 + xh))
    return xh, yh, trace
}
```
:::

::: figure fig:lvco-enrichment {fig=c23-lvco-enrichment width=0.9 panels=2}
Các đường đẳng khuynh không của @eq:lvco-rm với $m = 2$ và $d = 1$. Parabol là đường đẳng khuynh không của con mồi $y = g(x)/m$, và đường thẳng đứng là đường đẳng khuynh không của vật săn mồi $x = \hat x = 1$. (a) $K = 2$: đường thẳng nằm bên phải đỉnh tại $0.5$, và nghiệm xuất phát từ $(0.5, 0.5)$ xoắn ốc vào $E$. (b) $K = 5$: đường thẳng nằm bên trái đỉnh tại $2$, và các nghiệm xuất phát từ $(0.5, 0.5)$ và từ một điểm gần $E$ dần tới cùng một chu trình.
:::

## Nghịch lý làm giàu

Giả sử ta cho con mồi ăn tốt hơn, để sức chứa $K$ của nó tăng, và không có gì khác thay đổi. Khi đó $\hat x$ giữ nguyên và đỉnh $(K - 1)/2$ dịch sang phải. Với $K \le \hat x$, vật săn mồi không thể sống. Với $\hat x < K \le 2\hat x + 1$, vật săn mồi và con mồi ổn định tại $E$. Với $K > 2\hat x + 1$, chúng dao động theo chu trình, và chu trình đến gần các trục hơn khi $K$ tăng: cỡ con mồi nhỏ nhất trên chu trình là $0.152942$ với $K = 4$ và $0.0465416$ với $K = 5$ (@exr:lvco-period-five). Trong một quần thể thật, một cỡ nhỏ như vậy rất có thể kết thúc bằng sự tuyệt chủng do ngẫu nhiên (@sec:popu-birth-death). Hiệu ứng này là **nghịch lý làm giàu**. Phần tóm tắt của Rosenzweig nói như sau: "increasing the supply of limiting nutrients or energy tends to destroy the steady state" (việc tăng nguồn cung các chất dinh dưỡng hay năng lượng đang là yếu tố giới hạn có xu hướng phá hủy trạng thái dừng) [@rosenzweig1971].

Tại $K = 2\hat x + 1$, các trị riêng của $J$ cắt trục ảo. Đây là bối cảnh của rẽ nhánh Hopf trong N10 (@thm:bif-hopf), nhưng ta không kiểm tra các giả thiết của nó ở đây, và @thm:lvco-rosenzweig không cần đến chúng.

::: remark rem:lvco-cheng (Một chu trình, chỉ phát biểu)
Trong trường hợp 3 của @thm:lvco-rosenzweig, quỹ đạo tuần hoàn là duy nhất. Ta phát biểu kết quả này của Cheng và không chứng minh nó ở đây [@cheng1981]. Phần tóm tắt của bài báo viết: "The uniqueness of a limit cycle for a predator-prey system is proved" (tính duy nhất của chu trình giới hạn cho một hệ vật săn mồi và con mồi được chứng minh). Trong phần tóm tắt, hệ có một con mồi tăng trưởng theo luật logistic và một vật săn mồi có đáp ứng dạng Michaelis-Menten, đó là dạng của $h$. Ta chỉ mới xem phần tóm tắt, nên ta không đưa ra các giả thiết chính xác của bài báo.
:::

::: pitfall pit:lvco-dulac-left (Hàm Dulac ở bên trái đỉnh)
Hàm Dulac cần $\hat x \ge (K - 1)/2$. Với $K = 5$, $m = 2$ và $d = 1$, biểu thức trong ngoặc của @eq:lvco-dulac-div tại $x = \hat x = 1$ là $-\hat x(2\hat x + 1 - K) = 2 > 0$, còn ở xa đường thẳng $x = 1$ nó âm. Vậy $\operatorname{div}(\psi \mathbf{F})$ nhận cả hai dấu, và chu trình của @ex:lvco-enrichment cho thấy không có hàm Dulac nào ở đó. Các giả thiết khác vẫn thỏa: mô hình vẫn như cũ, và chỉ có vị trí của $\hat x$ so với đỉnh thay đổi.
:::

::: check chk:lvco-rosenzweig-macarthur
1. Với $m = 3$ và $d = 1$, tính $\hat x$, và tìm các giá trị của $K$ cho mỗi trường hợp trong ba trường hợp của @thm:lvco-rosenzweig.
2. Kiểm tra rằng $\psi F_1 = y^\gamma (g(x) - my)$ với hàm $\psi$ của @eq:lvco-dulac.
3. Vì sao @lem:lvco-rm-boundary cần $\hat x < K$? Bước nào không còn đúng khi $\hat x > K$?
:::
