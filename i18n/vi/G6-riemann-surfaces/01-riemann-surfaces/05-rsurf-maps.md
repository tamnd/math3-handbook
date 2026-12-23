---
title: Ánh xạ chỉnh hình
source: content/G6-riemann-surfaces/01-riemann-surfaces/05-rsurf-maps.md
source_hash: "dd8fb6a0"
translator: agent
reviewed_by: ""
---

Một ánh xạ giữa hai mặt Riemann là chỉnh hình khi nó chỉnh hình trong các bản đồ. Mục này chứng minh rằng gần mỗi điểm, một ánh xạ như vậy trông giống $z \mapsto z^k$, rút ra các hệ quả cho mặt compact, và tìm các tự đẳng cấu của $\mathbb{P}^1$ và của $\mathbb{C}$.

## Ánh xạ chỉnh hình và dạng chuẩn tắc địa phương

::: definition def:rsurf-holomorphic-map (Ánh xạ chỉnh hình)
Cho $X$ và $Y$ là các mặt Riemann. Một ánh xạ liên tục $F \colon X \to Y$ là một **ánh xạ chỉnh hình** nếu $\psi \circ F \circ \varphi^{-1}$ chỉnh hình trên $\varphi(U \cap F^{-1}(U'))$ với mỗi bản đồ $\varphi \colon U \to V$ của $X$ và mỗi bản đồ $\psi \colon U' \to V'$ của $Y$. Một **ánh xạ song chỉnh hình** là một ánh xạ chỉnh hình song ánh có ánh xạ ngược chỉnh hình. Một tự đẳng cấu của $X$ là một ánh xạ song chỉnh hình từ $X$ lên chính nó, và các tự đẳng cấu lập thành một nhóm $\operatorname{Aut}(X)$ với phép hợp thành.
:::

::: lean def:rsurf-holomorphic-map
:::

Cũng như với hàm, chỉ cần kiểm tra một tập bản đồ của $X$ và một tập bản đồ của $Y$. Một hàm chỉnh hình trên $X$ là một ánh xạ chỉnh hình vào $\mathbb{C}$, và hợp thành của các ánh xạ chỉnh hình là chỉnh hình. Các bản đồ của $X$ là các ánh xạ song chỉnh hình lên các tập mở của $\mathbb{C}$. Ánh xạ thương $\pi \colon \mathbb{C} \to \mathbb{C}/\Lambda$ chỉnh hình, và ánh xạ $E$ của @ex:rsurf-cylinder cũng vậy, hơn nữa nó song chỉnh hình.

Một ánh xạ chỉnh hình $F$ là hằng trên một tập mở khác rỗng của $X$ thì là hằng. Thật vậy, cho $q$ là giá trị đó, và cho $A$ là phần trong của $F^{-1}(q)$. Nếu $x$ nằm trong bao đóng của $A$ thì $F(x) = q$ do tính liên tục. Trong các bản đồ tại $x$ và tại $q$, hàm $\psi \circ F \circ \varphi^{-1}$ là hằng trên một phần mở của một đĩa, nên nó là hằng trên cả đĩa theo @thm:cif-identity. Vậy $A$ vừa mở vừa đóng, và nó là $X$ vì $X$ liên thông.

::: theorem thm:rsurf-local-normal-form (Dạng chuẩn tắc địa phương)
Cho $F \colon X \to Y$ là một ánh xạ chỉnh hình khác hằng, và cho $p \in X$. Có một số nguyên $k \ge 1$ duy nhất, một bản đồ $z$ có tâm tại $p$ và một bản đồ $w$ có tâm tại $F(p)$ sao cho trong các bản đồ này $F$ có dạng
$$ w = z^k $$ {#eq:rsurf-normal-form}
Mỗi điểm gần $F(p)$, khác $F(p)$, có đúng $k$ nghịch ảnh gần $p$.
:::

::: proof
Lấy các bản đồ $\varphi$ có tâm tại $p$ và $w$ có tâm tại $F(p)$, và đặt $g = w \circ F \circ \varphi^{-1}$ gần $0$. Khi đó $g(0) = 0$, và theo đoạn văn ở trên, $g$ không là hằng gần $0$. Vậy $g$ có một không điểm cấp $k \ge 1$ nào đó tại $0$. Theo @thm:argp-local-form, $g = h^k$ trên một đĩa quanh $0$, với $h(0) = 0$ và $h'(0) \ne 0$. Vậy $h$ đơn diệp trên một đĩa nhỏ hơn, có ánh xạ ngược chỉnh hình theo @thm:argp-inverse, và $z = h \circ \varphi$ là một bản đồ có tâm tại $p$. Nếu $u = \varphi(x)$ và $z = h(u)$ thì $w(F(x)) = g(u) = h(u)^k = z^k$, tức là @eq:rsurf-normal-form. Một điểm $w_0 \neq 0$ gần $0$ có đúng $k$ nghịch ảnh là các $z$ thỏa $z^k = w_0$, tất cả đều gần $0$. Số đếm này như nhau với mọi bản đồ, nên $k$ là duy nhất.
:::

::: lean thm:rsurf-local-normal-form
:::

@fig:rsurf-local-form vẽ trường hợp $k = 3$.

::: figure fig:rsurf-local-form {fig=g6-rsurf-local-form width=0.9}
Dạng chuẩn tắc địa phương $w = z^3$. (a) Ba hình quạt góc $2 \pi / 3$ trong đĩa $z$, mỗi hình quạt được biến lên toàn bộ đĩa $w$ bỏ đi một tia, và ba nghịch ảnh của điểm $w_0 = 0.5 i$. (b) Đĩa $w$ cùng điểm $w_0$. Một đường tròn nhỏ quanh $0$ trong đĩa $z$ được biến thành một đường tròn quấn ba lần quanh $0$.
:::

Dạng @eq:rsurf-normal-form là **dạng chuẩn tắc địa phương** của $F$ tại $p$, và số nguyên $k$ là *bội* của $F$ tại $p$. Trong các bản đồ, số này là cấp của không điểm của $g$ tại $0$, nên nó bằng $1$ khi và chỉ khi $g'(0) \neq 0$. Chương 2 đếm các điểm mà tại đó $k > 1$. Một ánh xạ chỉnh hình đơn ánh có $k = 1$ tại mọi điểm, nên nó là một song chỉnh hình địa phương, và ánh xạ ngược của nó chỉnh hình trong các bản đồ theo @thm:argp-inverse. Vậy một ánh xạ chỉnh hình song ánh là song chỉnh hình.

## Các hệ quả

::: theorem thm:rsurf-open-mapping (Định lý ánh xạ mở)
Một ánh xạ chỉnh hình khác hằng $F \colon X \to Y$ là ánh xạ mở.
:::

::: proof
Cho $W \subseteq X$ mở và $p \in W$. Trong các bản đồ của @thm:rsurf-local-normal-form, với đĩa $|z| < r$ nằm trong $W$, ảnh của đĩa này là đĩa $|w| < r^k$. Vậy $F(W)$ chứa một lân cận của $F(p)$.
:::

::: lean thm:rsurf-open-mapping
:::

::: proposition prop:rsurf-onto (Ánh xạ từ một mặt compact)
Cho $X$ compact, và cho $F \colon X \to Y$ chỉnh hình và khác hằng. Khi đó $F$ là toàn ánh, và $Y$ compact.
:::

::: proof
Ảnh $F(X)$ là tập mở theo @thm:rsurf-open-mapping. Nó compact, nên nó đóng trong không gian Hausdorff $Y$. Nó khác rỗng và $Y$ liên thông, nên $F(X) = Y$, và $Y$ compact vì là ảnh liên tục của $X$.
:::

::: lean prop:rsurf-onto
:::

Mệnh đề này cho lại @thm:rsurf-compact-constant, vì $\mathbb{C}$ không compact. Nó cũng cho thấy một ánh xạ chỉnh hình khác hằng từ $\mathbb{P}^1$ hay từ một hình xuyến chỉ có thể đi vào một mặt compact.

::: proposition prop:rsurf-meromorphic-maps (Hàm phân hình là ánh xạ vào mặt cầu) {lean="none: phát biểu nói về các ánh xạ vào mặt cầu Riemann, mà Mathlib không xem là một đa tạp phức"}
Cho $X$ là một mặt Riemann. Việc đặt $F(p) = \infty$ tại các cực điểm của $f$ cho một song ánh từ tập các hàm phân hình $f$ trên $X$ lên tập các ánh xạ chỉnh hình $F \colon X \to \mathbb{P}^1$ khác hằng $\infty$.
:::

::: proof
Cho $f$ phân hình với tập cực điểm $P$. Ánh xạ $F$ liên tục, vì $|f(x)| \to \infty$ tại mỗi cực điểm. Ngoài $P$, trong bản đồ $\varphi_0$ của @eq:rsurf-sphere-charts, $F$ chính là $f$. Gần một cực điểm $p$, trong bản đồ $\varphi_1$, nó là $1/f$, một hàm chỉnh hình gần $p$ có giá trị $0$ tại $p$. Vậy $F$ chỉnh hình. Ngược lại, cho $F$ chỉnh hình và khác hằng $\infty$. Theo đoạn văn trước @thm:rsurf-local-normal-form, $F$ không bằng $\infty$ trên tập mở nào, và theo dạng chuẩn tắc địa phương, tập $P = F^{-1}(\infty)$ không có điểm giới hạn. Hàm $f = F$ trên $X \setminus P$ chỉnh hình, và gần $p \in P$ hàm $1/f = \varphi_1 \circ F$ chỉnh hình với một không điểm tại $p$. Vậy $f$ có một cực điểm tại $p$.
:::

Vậy một hàm phân hình trên một mặt compact $X$ nhận mọi giá trị trong $\mathbb{P}^1$ trừ khi nó là hằng, theo @prop:rsurf-onto. Một hàm hữu tỉ $p/q$ là một ánh xạ chỉnh hình $\mathbb{P}^1 \to \mathbb{P}^1$, theo @prop:rsurf-sphere-functions.

## Tự đẳng cấu

::: theorem thm:rsurf-automorphisms (Tự đẳng cấu của các mặt đơn giản nhất) {lean="none: phần 1 cần mặt cầu Riemann như một đa tạp phức, mà Mathlib không có, và Mathlib không mô tả mọi tự đẳng cấu của mặt phẳng và của đĩa"}
1. Các tự đẳng cấu của $\mathbb{P}^1$ là các [[mobius-transformation|ánh xạ Möbius]] $z \mapsto (az + b)/(cz + d)$ với $ad - bc \neq 0$.
2. Các tự đẳng cấu của $\mathbb{C}$ là các ánh xạ $z \mapsto az + b$ với $a \neq 0$.
3. Các tự đẳng cấu của $\mathbb{D}$ là các ánh xạ $e^{i \theta} (z - a)/(1 - \bar{a} z)$ với $a \in \mathbb{D}$ và $\theta \in \mathbb{R}$, và các tự đẳng cấu của $H$ là các ánh xạ $(az + b)/(cz + d)$ với $a, b, c, d$ thực và $ad - bc = 1$.
:::

::: proof
Phần 2. Cho $F$ là một tự đẳng cấu của $\mathbb{C}$, tức một hàm nguyên đơn ánh. Giả sử $\infty$ là một điểm kỳ dị cốt yếu của $F$. Theo @thm:rsurf-open-mapping, tập $F(\{ |z| < 1 \})$ mở và khác rỗng. Theo @thm:laur-casorati-weierstrass, áp dụng cho $F(1/w)$, tập $F(\{ |z| > 1 \})$ trù mật, nên nó giao với $F(\{ |z| < 1 \})$. Điều này mâu thuẫn với tính đơn ánh. Vậy $\infty$ là một cực điểm, vì $F$ khác hằng, và $F$ là một đa thức bậc $m \ge 1$ nào đó theo @thm:laur-entire-polynomial. Nếu $m \ge 2$ thì $F'$ có một không điểm $z_0$, và $F$ có bội ít nhất $2$ tại $z_0$. Khi đó theo @thm:rsurf-local-normal-form, $F$ không đơn ánh gần $z_0$. Vậy $m = 1$. Ngược lại, mỗi ánh xạ $az + b$ với $a \ne 0$ có ánh xạ ngược $(w - b)/a$.

Phần 1. Một ánh xạ Möbius $T$ là một hàm hữu tỉ, nên nó là một ánh xạ chỉnh hình $\mathbb{P}^1 \to \mathbb{P}^1$. Theo @thm:conf-mobius-group, ánh xạ ngược của nó là một ánh xạ Möbius, nên $T$ là một tự đẳng cấu. Cho $F$ là một tự đẳng cấu của $\mathbb{P}^1$, và chọn một ánh xạ Möbius $T$ với $T(F(\infty)) = \infty$, chẳng hạn $T(z) = 1/(z - F(\infty))$ nếu $F(\infty) \neq \infty$. Khi đó $T \circ F$ giữ cố định $\infty$, nên nó biến $\mathbb{C}$ song chỉnh hình lên $\mathbb{C}$. Theo phần 2, $T \circ F(z) = az + b$, và $F = T^{-1} \circ (az + b)$ là một ánh xạ Möbius.

Phần 3. Mỗi mặt $\mathbb{D}$ và $H$ có một bản đồ, nên các tự đẳng cấu của chúng là các ánh xạ song chỉnh hình của N5. Các ánh xạ này đã được tìm ra trong @thm:conf-disc-automorphisms và @prop:conf-half-plane-automorphisms.
:::

Vậy $\operatorname{Aut}(\mathbb{P}^1)$ là nhóm các ma trận phức khả nghịch cấp $2 \times 2$ modulo các ma trận vô hướng, theo @thm:conf-mobius-group. Nhóm này tác động bắc cầu trên các bộ ba điểm phân biệt. Các nhóm $\operatorname{Aut}(\mathbb{D})$ và $\operatorname{Aut}(H)$ liên hợp với nhau qua ánh xạ Cayley $z \mapsto (z - i)/(z + i)$, ánh xạ này biến $H$ song chỉnh hình lên $\mathbb{D}$. Bạn đọc G2 đã gặp chúng như các nhóm đẳng cự bảo toàn định hướng của mặt phẳng hyperbolic. Chương 9 chứng tỏ rằng mỗi mặt Riemann đơn liên là $\mathbb{P}^1$, $\mathbb{C}$ hoặc $\mathbb{D}$, và Chương 10 nghiên cứu các thương của $\mathbb{D}$ theo các nhóm tự đẳng cấu như vậy.

::: check chk:rsurf-maps
1. Tìm các bản đồ trong đó $F(z) = z^2 + z$ có dạng $w = z^2$ gần $p = -\frac{1}{2}$, và tìm $k$ tại mỗi điểm của $\mathbb{C}$.
2. Tìm ánh xạ Möbius biến $0, 1, \infty$ thành $1, \infty, 0$, và kiểm tra rằng nó có cấp $3$ trong $\operatorname{Aut}(\mathbb{P}^1)$.
3. Chứng tỏ rằng $z \mapsto e^z$ là một ánh xạ chỉnh hình $\mathbb{C} \to \mathbb{C} \setminus \{ 0 \}$ có $k = 1$ tại mọi điểm nhưng không đơn ánh.
:::
