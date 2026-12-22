---
title: Các ví dụ đầu tiên
source: content/G6-riemann-surfaces/01-riemann-surfaces/03-rsurf-first-examples.md
source_hash: "09ed561c"
translator: agent
reviewed_by: ""
---

Mục này dựng những mặt Riemann đầu tiên từ các đối tượng của N5: các tập mở của mặt phẳng, mặt cầu, các hình xuyến và đồ thị của các hàm. Trong mỗi trường hợp ta chỉ ra một tập bản đồ và kiểm tra rằng các ánh xạ chuyển của nó chỉnh hình.

## Tập mở và đồ thị

Cho $X$ là một mặt Riemann và $W \subseteq X$ là một tập mở liên thông. Các bản đồ của $X$, thu hẹp lên giao của miền xác định với $W$, tạo thành một tập bản đồ chỉnh hình trên $W$. Với tập bản đồ này, $W$ là một mặt Riemann, vì không gian con $W$ Hausdorff và có cơ sở đếm được. Nói riêng, mỗi miền của $\mathbb{C}$ là một mặt Riemann với một bản đồ duy nhất là phép bao hàm. Hai ví dụ là đĩa đơn vị $\mathbb{D} = \{ |z| < 1 \}$ và nửa mặt phẳng trên $H = \{ \operatorname{Im} z > 0 \}$.

Cho $f$ chỉnh hình trên một miền $D \subseteq \mathbb{C}$. Đồ thị $G = \{ (z, f(z)) : z \in D \} \subseteq \mathbb{C}^2$ của nó có một bản đồ là phép chiếu $(z, w) \mapsto z$, một phép đồng phôi lên $D$ với ánh xạ ngược $z \mapsto (z, f(z))$. Mặt $X = \{ w^2 = z \}$ của Mục 1.1 thuộc loại này, với vai trò của $z$ và $w$ đổi chỗ: nó là đồ thị của $z = w^2$ trên mặt phẳng $w$. Mục 1.6 chứng tỏ rằng một đường cong phẳng trơn gần mỗi điểm của nó là một đồ thị như vậy.

## Mặt cầu Riemann

N5 đã biến mặt phẳng mở rộng $\mathbb{C} \cup \{ \infty \}$ thành một không gian mêtric compact, [[riemann-sphere|mặt cầu Riemann]] (@def:hol-riemann-sphere, @prop:hol-sphere-compact). Một lân cận của $\infty$ là phần ngoài của một đĩa cùng với $\infty$, và $w = 1/z$ biến nó thành một đĩa quanh $0$.

::: example ex:rsurf-sphere (Mặt cầu Riemann)
Cho $\mathbb{P}^1 = \mathbb{C} \cup \{ \infty \}$, với các bản đồ
$$ \varphi_0 \colon \mathbb{C} \to \mathbb{C}, \ \varphi_0(z) = z , \qquad \varphi_1 \colon \mathbb{P}^1 \setminus \{ 0 \} \to \mathbb{C}, \ \varphi_1(z) = 1/z , \ \varphi_1(\infty) = 0 . $$ {#eq:rsurf-sphere-charts}
Cả hai là phép đồng phôi lên $\mathbb{C}$, và ánh xạ chuyển $\varphi_1 \circ \varphi_0^{-1}(z) = 1/z$ trên $\mathbb{C} \setminus \{ 0 \}$ là chỉnh hình. Không gian này là một không gian mêtric compact, nên nó Hausdorff và có cơ sở đếm được, và nó liên thông. Vậy $\mathbb{P}^1$ là một mặt Riemann compact.
:::

Mặt cầu cũng có cấu trúc trơn của G4, cho bởi hai phép chiếu nổi. Theo @prop:smf-stereographic-transition, ánh xạ chuyển của chúng là $\mathbf{u} \mapsto \mathbf{u}/\lVert \mathbf{u} \rVert^2$, viết theo ký hiệu phức là $z \mapsto 1/\bar{z}$. Nó trơn nhưng không chỉnh hình. Phép chiếu $\varphi_N$ từ cực bắc là bản đồ $\varphi_0$, theo công thức của N5 (@def:hol-stereographic), và phép chiếu từ cực nam là $\overline{\varphi_1}$. Vậy các bản đồ phức là $\varphi_N$ và liên hợp của $\varphi_S$, và cấu trúc trơn là như nhau. @fig:rsurf-sphere-charts vẽ hai bản đồ.

::: figure fig:rsurf-sphere-charts {fig=g6-rsurf-sphere-charts width=0.9}
Mặt cầu Riemann với hai bản đồ của nó. (a) Bản đồ $z$ phủ mặt cầu bỏ đi cực bắc $\infty$, và bản đồ $w$ phủ mặt cầu bỏ đi cực nam $0$. (b) Ánh xạ chuyển $w = 1/z$ biến đường tròn $|z| = 2$ thành đường tròn $|w| = \frac{1}{2}$, đảo chiều của nó, và biến đường tròn đơn vị thành chính nó như một tập hợp.
:::

## Hình xuyến

Cho $\Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$ là một lưới (@def:ell-lattice), và cho $\pi \colon \mathbb{C} \to \mathbb{C}/\Lambda$ là ánh xạ thương lên [[complex-torus|xuyến phức]] của @def:ell-torus. Cho $2 \varepsilon$ là độ dài của một vectơ khác không ngắn nhất của $\Lambda$.

::: example ex:rsurf-torus (Xuyến phức)
Với $a \in \mathbb{C}$, không có hai điểm nào của đĩa $D(a, \varepsilon)$ sai khác nhau một vectơ của $\Lambda$, vì khoảng cách giữa chúng nhỏ hơn $2 \varepsilon$. Vậy $\pi$ đơn ánh trên $D(a, \varepsilon)$. Ánh xạ này liên tục, và nó mở: nếu $D(z, r) \subseteq V$ và $d([w], [z]) < r$ thì $w - \omega \in D(z, r)$ với một $\omega \in \Lambda$ nào đó, nên $[w] \in \pi(V)$. Vậy $\pi$ biến $D(a, \varepsilon)$ đồng phôi lên một tập mở $U_a$, và ánh xạ ngược $\varphi_a \colon U_a \to D(a, \varepsilon)$ của nó là một bản đồ phức.

Cho $z \in \varphi_a(U_a \cap U_b)$. Khi đó $\varphi_b \circ \varphi_a^{-1}(z) = z + \omega(z)$ với $\omega(z) \in \Lambda$ duy nhất thỏa $z + \omega(z) \in D(b, \varepsilon)$. Hàm $\omega(z) = \varphi_b(\varphi_a^{-1}(z)) - z$ liên tục và lấy giá trị trong tập rời rạc $\Lambda$, nên nó hằng địa phương. Vậy mỗi ánh xạ chuyển là một phép tịnh tiến trên mỗi thành phần của miền xác định, và nó chỉnh hình. Hình xuyến là một không gian mêtric compact, ảnh của một hình bình hành đóng, và nó liên thông. Vậy $\mathbb{C}/\Lambda$ là một mặt Riemann compact.
:::

Cùng các đĩa đó cho thấy $\pi$ là một ánh xạ phủ (@def:covr-covering). Tập $\pi^{-1}(U_a)$ là hợp của các đĩa $D(a + \omega, \varepsilon)$ với $\omega \in \Lambda$. Các đĩa này rời nhau, vì tâm của chúng cách nhau ít nhất $2 \varepsilon$, và $\pi$ biến mỗi đĩa đồng phôi lên $U_a$. Trong các bản đồ $\varphi_a$, ánh xạ $\pi$ là ánh xạ đồng nhất của $D(a, \varepsilon)$. @fig:rsurf-torus vẽ hình bình hành và hình xuyến.

::: figure fig:rsurf-torus {fig=g6-rsurf-torus width=0.9}
(a) Lưới của $\omega_1 = 1$ và $\omega_2 = 0.3 + 0.9 i$, với một hình bình hành cơ bản và một đĩa bản đồ $D(a, \varepsilon)$ có bán kính bằng nửa vectơ lưới ngắn nhất. (b) Hình xuyến, trong đó các cạnh của hình bình hành được dán từng cặp. Hai cạnh đánh dấu một vạch trở thành một đường tròn, và hai cạnh đánh dấu hai vạch trở thành một đường tròn khác.
:::

Cùng cách dựng đó với nhóm $\mathbb{Z}$ các phép tịnh tiến $z \mapsto z + n$ cho hình trụ $\mathbb{C}/\mathbb{Z}$, với các bản đồ cho bởi các đĩa bán kính $\frac{1}{2}$.

::: example ex:rsurf-cylinder (Hình trụ là mặt phẳng thủng)
Ánh xạ $E([z]) = e^{2 \pi i z}$ được xác định tốt trên $\mathbb{C}/\mathbb{Z}$, vì $e^{2 \pi i (z + n)} = e^{2 \pi i z}$. Nó là một song ánh lên $\mathbb{C} \setminus \{ 0 \}$, vì $e^{2 \pi i z} = e^{2 \pi i w}$ khi và chỉ khi $z - w \in \mathbb{Z}$, và $\exp$ là toàn ánh lên $\mathbb{C} \setminus \{ 0 \}$. Trong mỗi bản đồ của hình trụ, $E$ là hàm $z \mapsto e^{2 \pi i z}$, chỉnh hình với đạo hàm $2 \pi i e^{2 \pi i z} \neq 0$. Ánh xạ ngược của $E$ được cho địa phương bởi $\frac{1}{2 \pi i}$ nhân với một nhánh của $\log$, cũng là một hàm chỉnh hình.
:::

Vậy hình trụ và mặt phẳng thủng là cùng một mặt Riemann, theo nghĩa của các ánh xạ song chỉnh hình ở Mục 1.5. Hình trụ không compact, và mặt phẳng thủng cũng vậy.

::: check chk:rsurf-first-examples
1. Viết ánh xạ chuyển giữa bản đồ $\varphi_1$ của $\mathbb{P}^1$ và bản đồ $\psi(z) = 1/(z - 1)$ trên $\mathbb{P}^1 \setminus \{ 1 \}$, với $\psi(\infty) = 0$.
2. Với $\Lambda = \mathbb{Z} + \mathbb{Z} i$, tìm $\varepsilon$, và tìm ánh xạ chuyển $\varphi_b \circ \varphi_a^{-1}$ với $a = 0$ và $b = 0.9$ gần $z = 0.45$ và gần $z = -0.45 + 0.2 i$, nếu nó xác định ở đó.
3. Chứng tỏ rằng $\mathbb{C}/\mathbb{Z}$ không compact.
:::
