---
title: "Nón pháp tuyến khi không có tính lồi"
source: content/C17-convex-analysis/06-variational-analysis/03-vrnl-normals.md
source_hash: "8985860d"
translator: agent
reviewed_by: ""
---

Cho $C \subseteq \mathbb{R}^2$ là hợp của hai trục tọa độ. Những vectơ nào là pháp tuyến của $C$ tại $0$? Một pháp tuyến $v$ phải thỏa mãn $\langle v, u \rangle \le o(\lVert u \rVert)$ với $u \in C$. Các điểm $(\pm t, 0)$ và $(0, \pm t)$ buộc $v = 0$. Nhưng tại một điểm $(t, 0)$ với $t \ne 0$, tập này trùng với một đường thẳng ở gần điểm đó, và các pháp tuyến của nó là các vectơ thẳng đứng. Các giới hạn của chúng khi $t \to 0$ tạo thành cả một trục. Vậy tại $0$ có hai nón tự nhiên: nón $\{ 0 \}$ đến từ chính điểm đó, và hợp của hai trục đến từ các điểm gần đó.

Trong mục này, cũng như trong @sec:vrnl-extremal và @sec:vrnl-coderivative, ta làm việc trong $\mathbb{R}^n$ với chuẩn Euclid. Một tập $C$ đóng địa phương tại $x \in C$ nếu $C \cap \overline{B}(x, r)$ đóng với một $r > 0$ nào đó.

## Hai nón

::: definition def:vrnl-frechet-normal-cone (Nón pháp tuyến Fréchet) {lean="none: Mathlib không có nón pháp tuyến Fréchet của một tập"}
Cho $C \subseteq \mathbb{R}^n$ và $x \in C$. **Nón pháp tuyến Fréchet** của $C$ tại $x$ là
$$ \hat N_C(x) = \Big\{ v \in \mathbb{R}^n : \limsup_{u \to x, \ u \in C \setminus \{ x \}} \frac{\langle v, u - x \rangle}{\lVert u - x \rVert} \le 0 \Big\} . $$
:::

Giới hạn trên $s(v)$ trong định nghĩa là một hàm dưới tuyến tính của $v$ với $\lvert s(v) - s(w) \rvert \le \lVert v - w \rVert$, nên $\hat N_C(x)$ là một nón lồi đóng. Nếu $x$ là một điểm cô lập của $C$, thì $\hat N_C(x) = \mathbb{R}^n$.

::: definition def:vrnl-limiting-normal-cone (Nón pháp tuyến giới hạn) {lean="none: Mathlib không có nón pháp tuyến giới hạn của một tập"}
Cho $C \subseteq \mathbb{R}^n$ đóng địa phương tại $x \in C$. **Nón pháp tuyến giới hạn** $N_C(x)$ là tập các giới hạn $v = \lim_k v_k$ với $v_k \in \hat N_C(x_k)$, $x_k \in C$ và $x_k \to x$.
:::

Các dãy hằng cho $\hat N_C(x) \subseteq N_C(x)$. Với một tập lồi đóng, ta sẽ chứng minh ở dưới rằng cả hai nón đều là [[normal-cone|nón pháp tuyến]] của @def:kkt-normal-cone, nên ký hiệu $N_C$ giữ nguyên ý nghĩa của nó. Các chứng minh của @sec:vrnl-extremal lấy cực tiểu trên $C \cap \overline{B}(x, r)$, và cần tập này compact. Đó là lý do $C$ được giả thiết đóng địa phương.

## Dưới gradient từ pháp tuyến

Với $f \colon \mathbb{R}^n \to (-\infty, +\infty]$, trên đồ thị $\operatorname{epi} f$ đóng khi và chỉ khi $f$ [[lower-semicontinuous-function|nửa liên tục dưới]] (@prop:lcvf-closure).

::: definition def:vrnl-limiting-subdifferential (Dưới vi phân Fréchet và dưới vi phân giới hạn) {lean="none: Mathlib không có dưới vi phân giới hạn"}
Cho $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ và $x \in \operatorname{dom} f$. **Dưới vi phân Fréchet** của $f$ tại $x$, tức tập các dưới gradient Fréchet của nó, là
$$ \hat\partial f(x) = \Big\{ v : \liminf_{u \to x, \ u \ne x} \frac{f(u) - f(x) - \langle v, u - x \rangle}{\lVert u - x \rVert} \ge 0 \Big\} . $$
Nếu $f$ nửa liên tục dưới trên một lân cận của $x$, thì **dưới vi phân giới hạn** của $f$ tại $x$ là
$$ \partial_L f(x) = \{ v : (v, -1) \in N_{\operatorname{epi} f}(x, f(x)) \} . $$
:::

Vậy $v \in \hat\partial f(x)$ khi và chỉ khi $f(u) \ge f(x) + \langle v, u - x \rangle - o(\lVert u - x \rVert)$, như trong @sec:vrnl-opening. Cả hai tập chỉ phụ thuộc vào $f$ ở gần $x$. Vậy các kết quả dưới đây cho một hàm $f$ nửa liên tục dưới cũng đúng khi $f$ chỉ nửa liên tục dưới ở gần $x$. Bổ đề sau nối hai định nghĩa với nhau.

::: lemma lem:vrnl-epigraph-normals (Pháp tuyến Fréchet của một trên đồ thị) {lean="none: Mathlib không có nón pháp tuyến Fréchet của một tập"}
Cho $f \colon \mathbb{R}^n \to (-\infty, +\infty]$, $E = \operatorname{epi} f$ và $x \in \operatorname{dom} f$.

1. Nếu $(v, -\lambda) \in \hat N_E(x, r)$ với $(x, r) \in E$, thì $\lambda \ge 0$, và $\lambda = 0$ khi $r > f(x)$.
2. $v \in \hat\partial f(x)$ khi và chỉ khi $(v, -1) \in \hat N_E(x, f(x))$.
:::

::: proof
1. Với $s > 0$, điểm $(x, r + s)$ thuộc $E$, nên $-\lambda s \le o(s)$ và $\lambda \ge 0$. Nếu $r > f(x)$, thì $(x, r - s) \in E$ với $s > 0$ nhỏ, nên $\lambda s \le o(s)$ và $\lambda \le 0$.

2. Cho $v \in \hat\partial f(x)$, và cho $(u_k, r_k) \to (x, f(x))$ trong $E$ với $(u_k, r_k) \ne (x, f(x))$. Khi đó $r_k \ge f(u_k) \ge f(x) + \langle v, u_k - x \rangle - \varepsilon_k \lVert u_k - x \rVert$ với $\varepsilon_k \to 0$. Vậy
$$ \langle v, u_k - x \rangle - (r_k - f(x)) \le \varepsilon_k \lVert u_k - x \rVert \le \varepsilon_k \lVert (u_k - x, r_k - f(x)) \rVert , $$
và $(v, -1) \in \hat N_E(x, f(x))$. Ngược lại, cho $v \notin \hat\partial f(x)$. Khi đó có $\varepsilon > 0$ và $u_k \to x$ với $u_k \ne x$ sao cho $f(u_k) < r_k$, trong đó $r_k = f(x) + \langle v, u_k - x \rangle - \varepsilon \lVert u_k - x \rVert$. Các điểm $(u_k, r_k)$ thuộc $E$ và dần tới $(x, f(x))$. Với chúng, $\langle v, u_k - x \rangle - (r_k - f(x)) = \varepsilon \lVert u_k - x \rVert$, còn $\lVert (u_k - x, r_k - f(x)) \rVert \le (1 + \lVert v \rVert + \varepsilon) \lVert u_k - x \rVert$. Tỉ số luôn không nhỏ hơn $\varepsilon / (1 + \lVert v \rVert + \varepsilon) > 0$, nên $(v, -1) \notin \hat N_E(x, f(x))$.
:::

::: proposition prop:vrnl-limiting-subgradients (Dưới gradient giới hạn) {lean="none: Mathlib không có dưới vi phân giới hạn"}
Cho $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ nửa liên tục dưới và $x \in \operatorname{dom} f$.

1. $\partial_L f(x)$ là tập các giới hạn của $v_k \in \hat\partial f(x_k)$ với $x_k \to x$ và $f(x_k) \to f(x)$.
2. Nếu $x_k \to x$, $f(x_k) \to f(x)$, $v_k \in \partial_L f(x_k)$ và $v_k \to v$, thì $v \in \partial_L f(x)$. Với $C$ đóng địa phương tại $x$, $N_C(x)$ là một nón đóng, và nếu $v_k \in N_C(x_k)$ với $x_k \to x$ trong $C$ và $v_k \to v$, thì $v \in N_C(x)$.
3. Với một tập đóng $C$ và $x \in C$, $\hat\partial \iota_C(x) = \hat N_C(x)$ và $\partial_L \iota_C(x) = N_C(x)$.
4. Nếu $x$ là một điểm cực tiểu địa phương của $f$, thì $0 \in \hat\partial f(x) \subseteq \partial_L f(x)$.
5. Nếu $C$ đóng và lồi, thì $\hat N_C(x) = N_C(x)$ là nón pháp tuyến của @def:kkt-normal-cone. Nếu $f$ còn lồi và chính thường, thì $\hat\partial f(x) = \partial_L f(x) = \partial f(x)$.
6. Nếu $f$ hữu hạn và Lipschitz với hằng số $L$ ở gần $x$, thì $\lVert v \rVert \le L$ với mỗi $v \in \partial_L f(x)$.
:::

::: proof
Đặt $E = \operatorname{epi} f$, một tập đóng.

1. Nếu $v_k \in \hat\partial f(x_k)$ với $x_k \to x$ và $f(x_k) \to f(x)$, thì $(v_k, -1) \in \hat N_E(x_k, f(x_k))$ theo @lem:vrnl-epigraph-normals, nên $(v, -1) \in N_E(x, f(x))$. Ngược lại, cho $(v, -1) = \lim (v_k, -\lambda_k)$ với $(v_k, -\lambda_k) \in \hat N_E(x_k, r_k)$ và $(x_k, r_k) \to (x, f(x))$ trong $E$. Với $k$ lớn, $\lambda_k > 0$, nên phần 1 của bổ đề cho $r_k = f(x_k)$. Tính chất nón và phần 2 của bổ đề cho $v_k / \lambda_k \in \hat\partial f(x_k)$, và $v_k / \lambda_k \to v$, $f(x_k) = r_k \to f(x)$.

2. Theo phần 1, chọn $y_k$ và $w_k \in \hat\partial f(y_k)$ với $\lVert y_k - x_k \rVert$, $\lvert f(y_k) - f(x_k) \rvert$ và $\lVert w_k - v_k \rVert$ nhỏ hơn $1/k$. Khi đó $y_k \to x$, $f(y_k) \to f(x)$ và $w_k \to v$, nên $v \in \partial_L f(x)$ theo phần 1. Cách chọn đường chéo này cũng dùng được cho $N_C$, và với $x_k = x$ nó chứng tỏ rằng $N_C(x)$ đóng. Tập này là một nón, vì mỗi $\hat N_C(x_k)$ là một nón.

3. Với $u \notin C$, tỉ số của @def:vrnl-limiting-subdifferential cho $\iota_C$ là $+\infty$, và với $u \in C$ nó là $-\langle v, u - x \rangle / \lVert u - x \rVert$. Vậy $\hat\partial \iota_C(x) = \hat N_C(x)$. Theo phần 1, $\partial_L \iota_C(x)$ là tập các giới hạn của $v_k \in \hat N_C(x_k)$ với $x_k \to x$ và $\iota_C(x_k) \to 0$, tức là với $x_k \in C$. Đó là $N_C(x)$.

4. Gần $x$, $f(u) - f(x) \ge 0 = \langle 0, u - x \rangle$, nên $0 \in \hat\partial f(x)$. Các dãy hằng cho $\hat\partial f(x) \subseteq \partial_L f(x)$.

5. Cho $K$ là nón pháp tuyến của @def:kkt-normal-cone. Nếu $v \in K$, thì $\langle v, u - x \rangle \le 0$ trên $C$, nên $v \in \hat N_C(x)$. Cho $v \in \hat N_C(x)$ và $u \in C \setminus \{ x \}$. Các điểm $x + t (u - x)$ với $t \in (0, 1]$ thuộc $C$, và tỉ số của chúng trong @def:vrnl-frechet-normal-cone là $\langle v, u - x \rangle / \lVert u - x \rVert$ với mọi $t$. Vậy $\langle v, u - x \rangle \le 0$, và $v \in K$. Nếu $v = \lim v_k$ với $v_k \in K(x_k)$ và $x_k \to x$, thì $\langle v, u - x \rangle = \lim \langle v_k, u - x_k \rangle \le 0$ với $u \in C$. Vậy $N_C(x) \subseteq K \subseteq \hat N_C(x) \subseteq N_C(x)$. Với $f$ lồi, tập $E$ đóng và lồi, và $(v, -1) \in K_E(x, f(x))$ nghĩa là $\langle v, u - x \rangle - (r - f(x)) \le 0$ với mọi $(u, r) \in E$, tức là $v \in \partial f(x)$. Bây giờ @lem:vrnl-epigraph-normals và đẳng thức giữa các nón của $E$ cho điều cần chứng minh.

6. Cho $y$ gần $x$, sao cho $f$ là $L$-Lipschitz trên một hình cầu quanh $y$, và cho $v \in \hat\partial f(y)$ với $v \ne 0$. Đặt $u = y + t v / \lVert v \rVert$. Với mỗi $\varepsilon > 0$ và $t > 0$ nhỏ, định nghĩa cho $f(u) - f(y) - t \lVert v \rVert \ge -\varepsilon t$, và $f(u) - f(y) \le L t$. Vậy $\lVert v \rVert \le L + \varepsilon$ với mỗi $\varepsilon$, tức là $\lVert v \rVert \le L$. Phần 1 chuyển cận này sang $\partial_L f(x)$.
:::

Các pháp tuyến $(v, -\lambda)$ của trên đồ thị với $\lambda > 0$ cho các dưới gradient. Các pháp tuyến nằm ngang $(v, 0)$ thì không. Chúng xuất hiện như giới hạn của $(v_k, -\lambda_k)$ với $\lambda_k \to 0$, và cả từ các điểm $(x_k, r_k)$ ở phía trên đồ thị, nơi mọi pháp tuyến Fréchet đều nằm ngang. Với $f(x) = -\sqrt{\lvert x \rvert}$ trên $\mathbb{R}$, các pháp tuyến tại $(t, f(t))$ có hướng của $(f'(t), -1)$, và các hướng này dần tới $(\mp 1, 0)$ khi $t \to 0^\pm$. Vậy $N_{\operatorname{epi} f}(0, 0) = \mathbb{R} \times \{ 0 \}$ và $\partial_L f(0) = \varnothing$. Một hàm $f$ là $L$-Lipschitz ở gần $x$ không có pháp tuyến nằm ngang $(v, 0) \ne 0$ nào tại $(x, f(x))$. Các điểm ở phía trên đồ thị là điểm trong của trên đồ thị. Tại một điểm $(y, f(y))$ của đồ thị, các điểm $(y + t w, f(y) + L t \lVert w \rVert)$ của trên đồ thị buộc một pháp tuyến Fréchet $(v, 0)$ có $\langle v, w \rangle \le 0$ với mọi $w$, nên $v = 0$. Với các pháp tuyến $(v_k, -\lambda_k)$ có $\lambda_k > 0$, phần 6 cho $\lVert v_k \rVert \le L \lambda_k$, nên $\lambda_k \to 0$ buộc $v_k \to 0$.

::: lemma lem:vrnl-smooth-sum (Cộng thêm một hàm trơn) {lean="none: Mathlib không có dưới vi phân giới hạn"}
Cho $h \colon \mathbb{R}^n \to (-\infty, +\infty]$, $y \in \operatorname{dom} h$, và cho $\psi \colon \mathbb{R}^n \to \mathbb{R}$ khả vi tại $y$. Khi đó $\hat\partial (\psi + h)(y) = \nabla \psi(y) + \hat\partial h(y)$. Nếu $\psi$ thuộc lớp $C^1$ ở gần $y$ và $h$ nửa liên tục dưới, thì $\partial_L (\psi + h)(y) = \nabla \psi(y) + \partial_L h(y)$.
:::

::: proof
Vì $\psi(u) = \psi(y) + \langle \nabla \psi(y), u - y \rangle + o(\lVert u - y \rVert)$, tỉ số cho $\psi + h$ và $v$ khác tỉ số cho $h$ và $v - \nabla \psi(y)$ một số hạng dần tới $0$. Điều này cho khẳng định thứ nhất. Với khẳng định thứ hai, $\psi$ liên tục, nên $(\psi + h)(y_k) \to (\psi + h)(y)$ khi và chỉ khi $h(y_k) \to h(y)$. Ngoài ra $\nabla \psi(y_k) \to \nabla \psi(y)$, và phần 1 của @prop:vrnl-limiting-subgradients cho khẳng định đó.
:::

## Các ví dụ trong mặt phẳng

Các nón pháp tuyến có tính địa phương, nên tại một điểm mà gần đó $C$ là một nửa mặt phẳng hoặc một đường thẳng, cả hai nón đều là nón của nửa mặt phẳng hoặc của đường thẳng ấy.

Hợp của hai trục tại $0$: ta đã thấy $\hat N_C(0) = \{ 0 \}$. Tại $(t, 0)$ với $t \ne 0$, nón là $\{ 0 \} \times \mathbb{R}$, và tại $(0, t)$ nó là $\mathbb{R} \times \{ 0 \}$. Vậy $N_C(0) = C$, một nón không lồi.

Góc lõm $C = \mathbb{R}^2 \setminus (0, \infty)^2$ tại $0$ (@fig:vrnl-normals). Tập này chứa bốn tia $\mathbb{R}_+ (\pm 1, 0)$ và $\mathbb{R}_+ (0, \pm 1)$, nên một pháp tuyến Fréchet $v$ có $\pm v_1 \le 0$ và $\pm v_2 \le 0$, và $\hat N_C(0) = \{ 0 \}$. Tại $(t, 0)$ với $t > 0$, ở gần đó tập là nửa mặt phẳng $x_2 \le 0$, với nón $\mathbb{R}_+ (0, 1)$. Tại $(0, t)$ với $t > 0$, nón là $\mathbb{R}_+ (1, 0)$. Các điểm trong của $C$ cho $\{ 0 \}$. Vậy $N_C(0) = \mathbb{R}_+ (1, 0) \cup \mathbb{R}_+ (0, 1)$.

::: figure fig:vrnl-normals {fig=c17-vrnl-normals width=0.8}
Góc lõm $C = \mathbb{R}^2 \setminus (0, \infty)^2$ (tô màu). Hai mũi tên tại $0$ là các pháp tuyến giới hạn $(1, 0)$ và $(0, 1)$, tức các giới hạn của những pháp tuyến tại các điểm biên ở bên phải và ở phía trên. Góc phần tư mở nằm giữa chúng không chứa pháp tuyến nào, và nón pháp tuyến Fréchet tại $0$ là $\{ 0 \}$.
:::

Tập $C = \{ x : x_2 \ge -\lvert x_1 \rvert \}$ tại $0$. Nó chứa các hướng $(\pm 1, 0)$, $(0, 1)$ và $(1, -1)$, nên $\hat N_C(0) = \{ 0 \}$. Gần $(t, -t)$ với $t > 0$, nó là nửa mặt phẳng $x_1 + x_2 \ge 0$, với nón $\mathbb{R}_+ (-1, -1)$. Gần $(t, t)$ với $t < 0$, nó là $x_1 - x_2 \le 0$, với nón $\mathbb{R}_+ (1, -1)$. Vậy $N_C(0) = \mathbb{R}_+ (-1, -1) \cup \mathbb{R}_+ (1, -1)$. Tập này là trên đồ thị của $-\lvert x \rvert$, và @exr:vrnl-minus-abs đọc ra $\partial_L (-\lvert \cdot \rvert)(0)$ từ đó.

Đồ thị $G$ của $\lvert x \rvert$ tại $0$. Tập này có hai hướng $(1, 1)$ và $(-1, 1)$ tại $0$, nên $\hat N_G(0) = \{ v : v_2 \le -\lvert v_1 \rvert \}$. Gần $(t, t)$ với $t > 0$, nó là một đường thẳng với các pháp tuyến $\mathbb{R} (1, -1)$, và gần $(t, -t)$ với $t < 0$ các pháp tuyến là $\mathbb{R} (1, 1)$. Vậy
$$ N_G(0) = \{ v : v_2 \le -\lvert v_1 \rvert \} \cup \mathbb{R} (1, -1) \cup \mathbb{R} (1, 1) . $$

Phần 1 của @prop:vrnl-limiting-subgradients cần điều kiện $f(x_k) \to f(x)$. Cho $f(x) = 0$ với $x \le 0$ và $f(x) = 1 - x$ với $x > 0$, một hàm nửa liên tục dưới. Các độ dốc $-1 \in \hat\partial f(1/k)$ có $1/k \to 0$, nhưng $f(1/k) \to 1 \ne f(0)$. Các dưới gradient Fréchet tại $0$ lập thành $[0, \infty)$, và tại $x < 0$ chúng là $\{ 0 \}$, nên $\partial_L f(0) = [0, \infty)$. Độ dốc $-1$ thuộc về một phần ở xa của đồ thị, và $(-1, -1)$ không là pháp tuyến của $\operatorname{epi} f$ tại $(0, 0)$.

::: check chk:vrnl-normals
1. Tìm $\hat N_C(0)$ và $N_C(0)$ với góc phần tư đóng $C = [0, \infty)^2$, và so sánh với @def:kkt-normal-cone.
2. Cho $f(x) = \sqrt{\lvert x \rvert}$ trên $\mathbb{R}$. Chứng tỏ rằng $\hat\partial f(0) = \mathbb{R}$.
3. Vì sao $(-1, -1)$ không thuộc $N_{\operatorname{epi} f}(0, 0)$ với hàm $f$ của ví dụ cuối cùng?
:::
