---
title: "Các mặt của nón"
source: content/C17-convex-analysis/09-conic-duality/05-cdfr-faces.md
source_hash: "cc1ec3a2"
translator: agent
reviewed_by: ""
---

Viết một ma trận của $\mathbb{S}^2$ dưới dạng $\left[\begin{smallmatrix} a & b \\ b & c \end{smallmatrix}\right]$. Khi đó $\mathbb{S}^2_+$ là nón $a, c \ge 0$, $a c \ge b^2$ trong các tọa độ $(a, b, c)$ (@fig:cdfr-faces). Các ma trận $a E_{11}$ với $a \ge 0$ tạo thành một tia trên biên của nón. Nếu tổng của hai ma trận nửa xác định dương nằm trên tia này, thì cả hai có phần tử $0$ tại $(2, 2)$, nên cả hai có hàng thứ hai bằng không, và cả hai nằm trên tia. Tính chất này làm cho tia là một mặt. Ở @sec:cdfr-opening, mọi ma trận chấp nhận được đều nằm trong một mặt như vậy.

::: figure fig:cdfr-faces {fig=c17-cdfr-faces width=0.6}
Nón $\mathbb{S}^2_+$ trong các tọa độ $(a, b, c)$, với mặt $\{ a E_{11} : a \ge 0 \}$, một tia. $E_{22}$ làm lộ mặt này: đó là tập các điểm của nón nằm trên mặt phẳng $c = 0$.
:::

Như ở @sec:cprg-spectrahedra, một mặt của một tập lồi $C$ là một tập lồi $F \subseteq C$ sao cho, khi một điểm của một đoạn mở giữa $y, z \in C$ nằm trong $F$, thì $y, z \in F$. Tập rỗng và $C$ là các mặt. Một mặt $F$ là [[exposed-face|mặt lộ]] nếu $F = C \cap \{ x : \langle a, x \rangle = \beta \}$ với $a$ và $\beta$ nào đó thỏa $\langle a, x \rangle \le \beta$ trên $C$. Với một nón lồi đóng $K$ và một mặt lộ khác rỗng, $0 \in K$ cho $\beta \ge 0$, phép co giãn cho $\langle a, x \rangle \le 0$ trên $K$, và do đó $\beta = 0$. Với $z = -a$, mặt đó là $K \cap z^\perp$ với $z \in K^*$. Một $z$ như vậy là một **vectơ làm lộ mặt** của mặt đó. Mỗi tập $K \cap z^\perp$ với $z \in K^*$ là một mặt: nếu hàm $\langle z, \cdot \rangle \ge 0$ triệt tiêu tại một điểm của một đoạn mở trong $K$, thì nó triệt tiêu tại cả hai đầu mút.

::: lemma lem:cdfr-face-facts (Các quy tắc về mặt) {lean="none: Mathlib có IsFaceOf cho các tập, nhưng không phát biểu các quy tắc này cho nón"}
Cho $C \subseteq E$ lồi.

1. Một mặt của một mặt của $C$ là một mặt của $C$, và giao của các mặt là một mặt.
2. Nếu $F$ là một mặt của $C$, $D \subseteq C$ lồi, và $\operatorname{ri} D$ cắt $F$, thì $D \subseteq F$.
3. Nếu $C = K$ là một nón lồi đóng và $F$ là một mặt khác rỗng, thì $F$ là một nón lồi đóng và $F = K \cap \operatorname{span} F$.
:::

::: proof
1. Cho $G$ là một mặt của $F$, và $F$ là một mặt của $C$. Nếu một điểm của đoạn mở giữa $y, z \in C$ nằm trong $G$, thì nó nằm trong $F$, nên $y, z \in F$, và khi đó $y, z \in G$. Quy tắc về giao suy ra từ định nghĩa.
2. Lấy $x \in \operatorname{ri} D \cap F$ và $d \in D$, $d \ne x$. Với $\varepsilon > 0$ nhỏ, điểm $x' = x - \varepsilon (d - x)$ nằm trong $D$, và $x = \frac{1}{1 + \varepsilon} x' + \frac{\varepsilon}{1 + \varepsilon} d$ là một điểm của đoạn mở giữa $x'$ và $d$. Vậy $d \in F$.
3. Lấy $x \in F$, $x \ne 0$. Với $t > 1$, điểm $x$ nằm trong đoạn mở giữa $0$ và $t x$, và với $0 < t < 1$, nó nằm trong đoạn mở giữa $t x$ và $2 x$. Vậy $t x \in F$ và $0 \in F$, và $F$ là một nón lồi. Lấy $k \in K$ với $k = f_1 - f_2$ và $f_1, f_2 \in F$. Khi đó $\frac12 (k + f_2) = \frac12 f_1 \in F$, nên $k \in F$ khi $k \ne f_2$, và cả khi $k = f_2$. Vậy $F = K \cap \operatorname{span} F$, và tập này đóng.
:::

::: definition def:cdfr-minimal-face (Mặt tối thiểu) {lean="none: Mathlib có IsFaceOf nhưng không có mặt tối thiểu của một tập con"}
Cho $K$ là một nón lồi đóng và $S \subseteq K$ khác rỗng và lồi. Ta gọi giao của mọi mặt của $K$ chứa $S$ là **mặt tối thiểu** $\operatorname{face}(S, K)$.
:::

::: proposition prop:cdfr-minimal-face (Mặt tối thiểu) {lean="none: Mathlib có IsFaceOf nhưng không có mặt tối thiểu của một tập con"}
Cho $S \subseteq K$ khác rỗng và lồi. Khi đó $\operatorname{face}(S, K)$ là một mặt của $K$, và $\operatorname{ri} S \subseteq \operatorname{ri} \operatorname{face}(S, K)$. Một mặt $F$ của $K$ với $S \subseteq F$ bằng $\operatorname{face}(S, K)$ khi và chỉ khi $S$ cắt $\operatorname{ri} F$.
:::

::: proof
Theo phần 1 của @lem:cdfr-face-facts, $\operatorname{face}(S, K)$ là một mặt. Lấy $x \in \operatorname{ri} S$, và gọi $G$ là tập các $y \in K$ có $x - \varepsilon (y - x) \in K$ với một $\varepsilon > 0$ nào đó.

$G$ lồi: với $y_1, y_2 \in G$, lấy $\varepsilon$ nhỏ hơn trong hai số, và để ý rằng $x - \varepsilon (y - x)$ là hàm afin theo $y$. $G$ là một mặt: cho $y, z \in K$ và $w = \lambda y + (1 - \lambda) z \in G$ với $0 < \lambda < 1$ và $q = x - \varepsilon (w - x) \in K$. Với $\mu = 1/(1 + \varepsilon(1 - \lambda))$ ta được $\mu q + (1 - \mu) z = x - \mu \varepsilon \lambda (y - x) \in K$, nên $y \in G$, và tương tự $z \in G$. Ta có $S \subseteq G$, vì $x \in \operatorname{ri} S$. Mỗi mặt $F'$ với $x \in F'$ chứa $G$: với $y \in G$, $y \ne x$, điểm $x$ nằm trong đoạn mở giữa $y$ và $x - \varepsilon (y - x)$. Vậy $G = \operatorname{face}(S, K)$.

Bây giờ ta chứng minh $x \in \operatorname{ri} G$. Với $y \in G$ và $v = y - x$, các điểm $x + t v$ với $0 \le t \le 1$ nằm trong $G$ do tính lồi. Điểm $x - \varepsilon v$ nằm trong $K$, và nó nằm trong $G$, vì $x + \delta \varepsilon v \in G$ khi $\delta \varepsilon \le 1$. Chọn một cơ sở $v_1, \dots, v_k$ của $\operatorname{span}(G - x)$ nằm trong $G - x$. Tập lồi $G - x$ chứa các điểm $\pm \varepsilon_i v_i$, nên nó chứa một hình cầu của $\operatorname{span}(G - x)$ quanh $0$. Vậy $x \in \operatorname{ri} G$.

Với khẳng định cuối, nếu $F = \operatorname{face}(S, K)$, thì $S$ cắt $\operatorname{ri} F$ theo điều vừa chứng minh. Ngược lại, giả sử $S \subseteq F$ cắt $\operatorname{ri} F$. Khi đó $\operatorname{face}(S, K) \subseteq F$, và phần 2 của @lem:cdfr-face-facts với $D = F$ cho $F \subseteq \operatorname{face}(S, K)$.
:::

Với một không gian con $L \subseteq \mathbb{R}^n$, đặt
$$ \mathcal{F}_L = \{ X \succeq 0 : \operatorname{range} X \subseteq L \} . $$

::: theorem thm:cdfr-faces-psd (Các mặt của nón nửa xác định) {lean="none: Mathlib có Matrix.PosSemidef và IsFaceOf, nhưng không có mô tả này của các mặt"}
Ánh xạ $L \mapsto \mathcal{F}_L$ là một song ánh từ tập các không gian con của $\mathbb{R}^n$ lên tập các mặt khác rỗng của $\mathbb{S}^n_+$. Cho $Q$ là một ma trận $n \times k$ có các cột trực chuẩn sinh ra $L$. Khi đó $\mathcal{F}_L = \{ Q W Q^{\mathsf T} : W \in \mathbb{S}^k_+ \}$, phần trong tương đối của nó là tập các $X \succeq 0$ với $\operatorname{range} X = L$, và $\mathcal{F}_L = \mathbb{S}^n_+ \cap Z^\perp$ với mỗi $Z \succeq 0$ có $\ker Z = L$. Vậy mọi mặt của $\mathbb{S}^n_+$ đều là mặt lộ.
:::

::: proof
Với $X, Z \succeq 0$, $\langle Z, X \rangle = 0$ khi và chỉ khi $Z X = 0$ (@prop:cdfr-slackness), tức là $\operatorname{range} X \subseteq \ker Z$. Vậy $\mathcal{F}_L = \mathbb{S}^n_+ \cap Z^\perp$ khi $\ker Z = L$, chẳng hạn với phép chiếu $Z$ lên $L^\perp$. Vậy $\mathcal{F}_L$ là một mặt lộ. Nếu $\operatorname{range} X \subseteq L$, thì $X = Q Q^{\mathsf T} X Q Q^{\mathsf T} = Q W Q^{\mathsf T}$ với $W = Q^{\mathsf T} X Q \succeq 0$. Ánh xạ tuyến tính $W \mapsto Q W Q^{\mathsf T}$ là đơn ánh, nên nó biến $\operatorname{int} \mathbb{S}^k_+$ lên $\operatorname{ri} \mathcal{F}_L$. Và $Q W Q^{\mathsf T}$ có miền giá trị $L$ khi và chỉ khi $W \succ 0$.

Vậy $L$ là miền giá trị của mỗi điểm của $\operatorname{ri} \mathcal{F}_L$, và ánh xạ là đơn ánh. Cho $F$ là một mặt khác rỗng, $X \in \operatorname{ri} F$ và $L = \operatorname{range} X$. Khi đó $X \in F \cap \operatorname{ri} \mathcal{F}_L$, và phần 2 của @lem:cdfr-face-facts cho $\mathcal{F}_L \subseteq F$. Ngoài ra $X \in \operatorname{ri} F \cap \mathcal{F}_L$, và điều này cho $F \subseteq \mathcal{F}_L$. Mặt rỗng là $\mathbb{S}^n_+ \cap \{ \langle 0, X \rangle = 1 \}$.
:::

Vậy mặt tối thiểu của một tập lồi $S \subseteq \mathbb{S}^n_+$ là $\mathcal{F}_L$, trong đó $L$ là miền giá trị của một điểm của $\operatorname{ri} S$. Chẳng hạn $X = \left[\begin{smallmatrix} 2 & 0 & 1 \\ 0 & 0 & 0 \\ 1 & 0 & 1 \end{smallmatrix}\right]$ có hạng $2$ và miền giá trị $L = \operatorname{span}(e_1, e_3)$. Mặt tối thiểu của nó là mặt $\mathcal{F}$ của @sec:cdfr-opening, với vectơ làm lộ mặt $E_{22}$.

::: example ex:cdfr-lorentz-faces (Các mặt của nón Lorentz)
Các mặt của $\mathbb{L}^{n+1} = \{ (u, t) : \lVert u \rVert \le t \}$ với $n \ge 2$ là $\emptyset$, $\{ 0 \}$, các tia qua các điểm $(w, 1)$ với $\lVert w \rVert = 1$, và chính nón đó. Một mặt $F \ne \mathbb{L}^{n+1}$ không cắt phần trong, theo phần 2 của @lem:cdfr-face-facts. Nếu hai điểm biên khác không của $F$ không nằm trên cùng một tia, thì trung điểm của chúng là một điểm trong, theo bất đẳng thức tam giác ngặt. Vậy $F$ nằm trong một tia, và các mặt của tia đó là $\emptyset$, $\{ 0 \}$ và chính tia đó. Vectơ $(-w, 1)$ làm lộ tia: $t - \langle w, u \rangle \ge t - \lVert u \rVert \ge 0$, với dấu bằng chỉ khi $u = t w$. Vectơ $(0, 1)$ làm lộ $\{ 0 \}$.
:::

::: lemma lem:cdfr-proper-face (Mặt thực sự nằm trong một mặt lộ) {lean="none: Mathlib có IsFaceOf nhưng không có bổ đề này"}
Cho $F$ là một mặt khác rỗng của một nón lồi đóng $K$ với $F \ne K$. Khi đó có $z \in K^*$ với $F \subseteq K \cap z^\perp \ne K$.
:::

::: proof
Theo phần 2 của @lem:cdfr-face-facts với $D = K$, $F$ không cắt $\operatorname{ri} K$. Lấy $x \in \operatorname{ri} F$, và làm việc trong $W = \operatorname{span} K$, ở đó $\operatorname{ri} K$ là phần trong của $K$. Theo @thm:cvxs-supporting, có $a \in W$, $a \ne 0$, với $\langle a, k \rangle \le \langle a, x \rangle$ với mọi $k \in K$. Với $k = 0$ và $k = 2 x$, ta được $\langle a, x \rangle = 0$. Vậy $z = -a \in K^*$ và $x \in K \cap z^\perp$, một mặt chứa $F$ theo phần 2 của @lem:cdfr-face-facts. Nếu $K \cap z^\perp = K$, thì $z \perp W$, và $z \in W$ cho $z = 0$.
:::

::: proposition prop:cdfr-faces-exponential (Các mặt của nón mũ) {lean="none: Mathlib có Real.exp nhưng không có nón mũ"}
Cho $K_{\exp}$ là nón mũ của Chương 8. Các mặt của nó là $\emptyset$, $\{ 0 \}$, $K_{\exp}$, các tia $R_s = \{ t (s, 1, e^s) : t \ge 0 \}$ với $s \in \mathbb{R}$, các tia $R_1 = \{ (x, 0, 0) : x \le 0 \}$ và $R_2 = \{ (0, 0, z) : z \ge 0 \}$, và $F_2 = \{ (x, 0, z) : x \le 0 , \ z \ge 0 \}$. Mọi mặt đều là mặt lộ, trừ $R_2$.
:::

::: proof
Nhắc lại rằng $K_{\exp} = \{ (x, y, z) : y > 0 , \ z \ge y e^{x/y} \} \cup F_2$, và nón đối ngẫu cho bởi @eq:cprg-exp-dual. @fig:cdfr-exponential vẽ một lát cắt của nón. Ta tìm $K_{\exp} \cap n^\perp$ với $n = (u, v, w) \in K_{\exp}^*$, $n \ne 0$.

Nếu $u = 0$, thì $v, w \ge 0$, và $\langle n, (x, y, z) \rangle = v y + w z$ với $y, z \ge 0$ trên $K_{\exp}$. Với $v, w > 0$, mặt đó là $R_1$. Với $w = 0$, nó là $F_2$. Với $v = 0$, nó là tập các điểm có $z = 0$, tức là $R_1$, vì $y > 0$ buộc $z > 0$.

Nếu $u < 0$, điều kiện $-u e^{v/u} \le e w$ cho $w > 0$. Đặt $\varphi(s) = u s + v + w e^s$. Hàm này đạt cực tiểu tại $s^* = \log(-u/w)$, và lấy lôgarit cho thấy rằng $\varphi(s^*) = u \log(-u/w) + v - u \ge 0$ chính là điều kiện $n \in K_{\exp}^*$. Với $y > 0$ và $z \ge y e^{x/y}$, ta có $\langle n, (x, y, z) \rangle \ge y \varphi(x/y) \ge 0$, với dấu bằng chỉ khi $z = y e^{x/y}$ và $\varphi(x/y) = 0$. Trên $F_2$, $u x + w z = 0$ chỉ tại $0$. Vậy mặt đó là $R_{s^*}$ nếu $\varphi(s^*) = 0$, và là $\{ 0 \}$ trong trường hợp còn lại. Vectơ $(-1, s - 1, e^{-s})$ cho $s^* = s$ và $\varphi(s^*) = 0$, nên mỗi $R_s$ là mặt lộ.

Vậy các mặt lộ khác rỗng là $K_{\exp}$, $\{ 0 \}$, $R_s$, $R_1$ và $F_2$, và $R_2$ không nằm trong số đó. Bây giờ cho $F$ là một mặt khác rỗng, $F \ne K_{\exp}$. Theo @lem:cdfr-proper-face, $F$ nằm trong một trong các mặt $\{ 0 \}$, $R_s$, $R_1$, $F_2$, và nó là một mặt của mặt đó. Các mặt của một tia là $\emptyset$, $\{ 0 \}$ và chính tia đó, và các mặt của góc phần tư $F_2$ là $\emptyset$, $\{ 0 \}$, $R_1$, $R_2$ và $F_2$. Theo phần 1 của @lem:cdfr-face-facts, tất cả các tập này đều là mặt của $K_{\exp}$.
:::

::: figure fig:cdfr-exponential {fig=c17-cdfr-exponential width=0.6}
Nón mũ, cắt bởi mặt phẳng $y + z = 1$, vẽ trong các tọa độ $(x, y)$ của mặt phẳng đó. Mặt $F_2$ cắt mặt phẳng theo tia đậm $x \le 0$, $y = 0$, và $R_2$ cắt nó tại điểm $0$. Đường cong biên xuất phát từ $0$ và tiếp xúc với đường thẳng $y = 0$ tại đó. Vậy đường thẳng duy nhất tựa lát cắt tại $0$ là $y = 0$, và nó chạm toàn bộ tia. Do đó không mặt phẳng nào qua $0$ chạm nón đúng dọc theo $R_2$. Đường nét đứt chỉ chạm lát cắt tại điểm của một tia $R_s$.
:::

Với một mặt $F$ của $K$, mỗi $s \in K^*$ và $h \in F^\perp$ cho $\langle s + h, f \rangle \ge 0$ với $f \in F$. Vậy $K^* + F^\perp \subseteq F^*$. Với $F \ne \emptyset$, phần 3 của @lem:cdfr-face-facts cho $(K^* + F^\perp)^* = K \cap \operatorname{span} F = F$. Vậy $F^* = \operatorname{cl}(K^* + F^\perp)$, theo @prop:cvxs-bidual-cone.

::: definition def:cdfr-nice (Nón có mọi mặt lộ và nón đẹp) {lean="none: Mathlib có IsFaceOf nhưng không có các nón đẹp"}
Một nón lồi đóng $K$ là **nón có mọi mặt lộ** nếu mỗi mặt của $K$ là mặt lộ. Nó là **nón đẹp** nếu $K^* + F^\perp$ đóng với mỗi mặt $F$ của $K$, tức là nếu $F^* = K^* + F^\perp$ với mỗi mặt khác rỗng $F$.
:::

::: proposition prop:cdfr-psd-nice (Nón nửa xác định là nón đẹp) {lean="none: Mathlib có Matrix.PosSemidef nhưng không có các nón đẹp"}
Với mỗi không gian con $L$ và $Q$ như trong @thm:cdfr-faces-psd, $\mathbb{S}^n_+ + \mathcal{F}_L^\perp = \{ Y \in \mathbb{S}^n : Q^{\mathsf T} Y Q \succeq 0 \} = \mathcal{F}_L^*$. Vậy $\mathbb{S}^n_+$ là nón đẹp.
:::

::: proof
Theo @thm:cdfr-faces-psd, $\operatorname{span} \mathcal{F}_L = \{ Q W Q^{\mathsf T} : W \in \mathbb{S}^k \}$, nên $H \in \mathcal{F}_L^\perp$ khi và chỉ khi $Q^{\mathsf T} H Q = 0$. Do đó $Q^{\mathsf T}(S + H) Q = Q^{\mathsf T} S Q \succeq 0$ với $S \succeq 0$ và $H \in \mathcal{F}_L^\perp$. Ngược lại, giả sử $Q^{\mathsf T} Y Q \succeq 0$, và cho $[Q \ P]$ là một ma trận trực giao. Trong cơ sở này $Y = \left[\begin{smallmatrix} Y_1 & Y_2 \\ Y_2^{\mathsf T} & Y_3 \end{smallmatrix}\right]$ với $Y_1 = Q^{\mathsf T} Y Q \succeq 0$. Khi đó $S = \left[\begin{smallmatrix} Y_1 & 0 \\ 0 & 0 \end{smallmatrix}\right] \succeq 0$, và $H = Y - S$ có khối $0$ tại vị trí của $Y_1$, nên $H \in \mathcal{F}_L^\perp$. Tập $\{ Y : Q^{\mathsf T} Y Q \succeq 0 \}$ đóng.
:::

::: proposition prop:cdfr-nice-exposed (Nón đẹp có mọi mặt lộ) {lean="none: Mathlib có IsFaceOf nhưng không có các nón đẹp"}
Mỗi nón đẹp là một nón có mọi mặt lộ.
:::

::: proof
Mặt rỗng được làm lộ bởi $a = 0$ và $\beta = 1$. Cho $F$ là một mặt khác rỗng, $D = K^* \cap F^\perp$ và $z \in \operatorname{ri} D$. Với $x \in K \cap z^\perp$ và $z' \in D$, điểm $z - \varepsilon (z' - z)$ nằm trong $D$ với $\varepsilon > 0$ nhỏ, nên $0 \le \langle z - \varepsilon(z' - z), x \rangle = -\varepsilon \langle z', x \rangle \le 0$. Vậy $G = K \cap z^\perp = K \cap D^\perp$, một mặt lộ chứa $F$. Giả sử $F \ne G$. Khi đó $F$ là một mặt của nón lồi đóng $G$, và @lem:cdfr-proper-face cho $w \in G^*$ với $F \subseteq w^\perp$ và $\langle w, g \rangle > 0$ với một $g \in G$ nào đó. Vì $K$ là nón đẹp, $w = v + h$ với $v \in K^*$ và $h \in G^\perp$. Với $f \in F$, ta có $\langle v, f \rangle = \langle w, f \rangle - \langle h, f \rangle = 0$, nên $v \in D$, và $v \perp G$. Khi đó $\langle w, g \rangle = \langle v, g \rangle + \langle h, g \rangle = 0$, vô lý. Vậy $F = G$.
:::

Theo @prop:cdfr-faces-exponential, nón mũ không phải là nón có mọi mặt lộ, nên nó không phải là nón đẹp. Chiều ngược lại của @prop:cdfr-nice-exposed đúng trong $\mathbb{R}^3$, nhưng không đúng trong $\mathbb{R}^4$ (@exr:cdfr-roshchina).

::: check chk:cdfr-faces
1. Hãy tìm mặt tối thiểu trong $\mathbb{S}^3_+$ của ma trận có các hàng $(1, 1, 0)$, $(1, 1, 0)$, $(0, 0, 0)$, và một vectơ làm lộ mặt đó.
2. Vectơ $n = (0, 1, 1)$ làm lộ mặt nào của $K_{\exp}$?
3. Vì sao $\mathbb{R}^2_+$ là nón có mọi mặt lộ? Hãy tìm một vectơ làm lộ mặt cho mỗi mặt.
:::
