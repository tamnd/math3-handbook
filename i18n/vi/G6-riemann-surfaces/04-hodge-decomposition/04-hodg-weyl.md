---
title: "Bổ đề Weyl"
source: content/G6-riemann-surfaces/04-hodge-decomposition/04-hodg-weyl.md
source_hash: "6498c334"
translator: agent
reviewed_by: ""
---

Một phần tử $\xi$ của $L^2(X)$ không có giá trị, nhưng nó có một phép ghép cặp $\langle \xi, \varphi \rangle$ với mỗi $\varphi \in A^1_c(X)$. Nếu $\varphi$ là một dạng bướu gần một điểm thì phép ghép cặp là một trung bình có trọng số của $\xi$ gần điểm này. Ta chỉ ra rằng với $\xi \in \mathcal{H}(X)$, các trung bình này tạo thành một vi phân điều hòa, và vi phân này chính là $\xi$.

::: theorem thm:hodg-weyl (Bổ đề Weyl) {lean="none: Mathlib không có bổ đề Weyl rằng một hàm điều hòa yếu là trơn"}
Cho $X$ là một mặt Riemann, $U \subseteq X$ là tập mở, và $\xi \in L^2(X)$ thỏa

$$ \langle \xi, df \rangle = 0 \quad \text{và} \quad \langle \xi, \star df \rangle = 0 \qquad \text{với mọi } f \in C^\infty_c(U) . $$ {#eq:hodg-weak}

Khi đó $\xi$ là một vi phân điều hòa $\omega$ trên $U$. Nếu $U = X$ thì $\| \omega \| < \infty$ và $\omega = \xi$ trong $L^2(X)$.
:::

Đây là **bổ đề Weyl** cho các vi phân. Các phương trình @eq:hodg-weak có nghĩa mà không cần đến đạo hàm của $\xi$. Theo @prop:hodg-orthogonal, chúng là dạng yếu của $d \star \xi = 0$ và $d \xi = 0$. Kết luận là $\xi$ trơn.

## Trung bình trong một bản đồ

Cho $z = x + iy$ là một bản đồ tại một điểm của $U$, ánh xạ một tập mở $D \subseteq U$ lên đĩa $|z| < R$. Ta viết các điểm của $D$ như các số phức, $w = u + iv$ cho tâm của một phép lấy trung bình, và $dA$ cho phần tử diện tích $dx \, dy$. Cho $\rho \colon \mathbb{C} \to [0, \infty)$ là một hàm trơn và xuyên tâm, tức là một hàm của $|z|$, với $\rho(z) = 0$ khi $|z| \ge 1$ và $\int \rho \, dA = 1$. Một bội của một hàm bậc thang trơn theo $|z|^2$ là một hàm như vậy (@lem:pou-step). Với $\varepsilon > 0$, đặt $\rho_\varepsilon(z) = \varepsilon^{-2} \rho(z / \varepsilon)$. Hàm này bằng $0$ khi $|z| \ge \varepsilon$, và tích phân của nó bằng $1$.

Với $|w| < R - \varepsilon$, hàm $z \mapsto \rho_\varepsilon(z - w)$ có giá compact trong $D$. Đặt

$$ P_\varepsilon(w) = \langle \xi, \, \rho_\varepsilon(z - w) \, dx \rangle , \qquad Q_\varepsilon(w) = \langle \xi, \, \rho_\varepsilon(z - w) \, dy \rangle . $$ {#eq:hodg-averages}

Nếu $\xi$ là một dạng trơn $P \, dx + Q \, dy$ trên $D$ thì $P_\varepsilon(w) = \int \rho_\varepsilon(z - w) P(z) \, dA(z)$, tức là trung bình của $P$ trên một đĩa bán kính $\varepsilon$ với trọng số $\rho_\varepsilon$. @fig:hodg-mollify cho thấy những trung bình như vậy.

::: figure fig:hodg-mollify {fig=g6-hodg-mollify width=0.95}
Trung bình với một trọng số xuyên tâm, vẽ dọc theo một đường thẳng. (a) Các trọng số $\rho_\varepsilon$ với $\varepsilon = 0.5$, $0.7$ và $1$. (b) Các trung bình của một hàm gồ ghề (nét đứt) với $\varepsilon = 0.25$ (màu xanh lam) và $0.6$ (màu cam). Chúng trơn, và chúng thay đổi theo $\varepsilon$. (c) Các trung bình của hàm điều hòa $\operatorname{Re}(z^3 - z)$ với cùng hai bán kính đó nằm ngay trên chính hàm này, theo định lý giá trị trung bình.
:::

Ta dùng một sự kiện về chuẩn. Cho $\varphi_n$ và $\varphi$ là các dạng trơn có giá nằm trong cùng một tập compact $K \subseteq D$, và cho các hệ số của $\varphi_n$ hội tụ đều về các hệ số của $\varphi$. Khi đó $\| \varphi_n - \varphi \|^2$ không vượt quá diện tích của $K$ trong bản đồ nhân với $\sup (|a_n - a|^2 + |b_n - b|^2)$, trong đó $a_n, b_n$ và $a, b$ là các hệ số. Vậy $\varphi_n \to \varphi$ theo chuẩn, và theo bất đẳng thức Cauchy-Schwarz thì $\langle \xi, \varphi_n \rangle \to \langle \xi, \varphi \rangle$. Sự kiện này được dùng theo hai cách:

- *Đạo hàm.* Theo công thức Taylor với đạo hàm cấp hai bị chặn, các tỉ sai phân theo $u$ và $v$ của $\rho_\varepsilon(z - w)$ hội tụ đều theo $z$ về các đạo hàm riêng của nó. Với $w$ gần $w_0$, mọi giá đều nằm trong cùng một tập con compact của $D$. Vậy có thể lấy đạo hàm $P_\varepsilon$ và $Q_\varepsilon$ bên trong phép ghép cặp. Có thể lặp lại việc này, nên chúng trơn. Vì $\partial_u \rho_\varepsilon(z - w) = - (\partial_x \rho_\varepsilon)(z - w)$ nên, chẳng hạn, $\partial_u P_\varepsilon(w) = - \langle \xi, (\partial_x \rho_\varepsilon)(z - w) \, dx \rangle$.
- *Tích phân.* Cho $c(w)$ là một hàm liên tục có giá compact trong $|w| < R - \varepsilon$. Các tổng Riemann theo $w$ của $\int c(w) \rho_\varepsilon(z - w) \, dA(w)$ hội tụ đều theo $z$. Vậy có thể đưa một hàm thực $c$ vào bên trong phép ghép cặp: $\int c(w) P_\varepsilon(w) \, dA(w) = \langle \xi, \int c(w) \rho_\varepsilon(z - w) \, dA(w) \, dx \rangle$. Một hàm phức $c$ khi ra khỏi vị trí thứ hai sẽ trở thành $\bar c$.

## Chứng minh

::: proof
*Bước 1: $P_\varepsilon$ và $Q_\varepsilon$ là điều hòa.* Cố định $w$ và lấy $f(z) = \rho_\varepsilon(z - w)$, một hàm thuộc $C^\infty_c(D)$. Khi đó $df = f_x \, dx + f_y \, dy$ và $\star df = - f_y \, dx + f_x \, dy$. Theo quy tắc lấy đạo hàm, @eq:hodg-weak trở thành
$$ 0 = \langle \xi, df \rangle = - (\partial_u P_\varepsilon + \partial_v Q_\varepsilon)(w) , \qquad 0 = \langle \xi, \star df \rangle = (\partial_v P_\varepsilon - \partial_u Q_\varepsilon)(w) . $$ {#eq:hodg-averaged-equations}
Theo @eq:hodg-harmonic-chart, dạng $P_\varepsilon \, du + Q_\varepsilon \, dv$ là một vi phân điều hòa trên $|w| < R - \varepsilon$. Đặc biệt, $P_\varepsilon$ và $Q_\varepsilon$ là các hàm điều hòa.

*Bước 2: chúng không phụ thuộc vào $\varepsilon$.* Cho $h$ điều hòa trên $|z| < r$ và $|w| < r - \delta$. Trong tọa độ cực quanh $w$, trọng số $\rho_\delta$ là hằng trên các đường tròn, và theo @thm:harm-mean-value, trung bình của $h$ trên mỗi đường tròn bằng $h(w)$. Vậy
$$ \int \rho_\delta(z - w) \, h(z) \, dA(z) = h(w) . $$ {#eq:hodg-reproduce}
Cho $\varepsilon, \delta > 0$ và $|w| < R - \varepsilon - \delta$. Áp dụng điều này cho $h = P_\varepsilon$ và dùng quy tắc tích phân:
$$ P_\varepsilon(w) = \int \rho_\delta(z' - w) \, P_\varepsilon(z') \, dA(z') = \Big\langle \xi, \int \rho_\delta(z' - w) \, \rho_\varepsilon(z - z') \, dA(z') \; dx \Big\rangle . $$
Phép đổi biến $z' \mapsto z + w - z'$ cho thấy tích phân bên trong không đổi khi đổi chỗ $\varepsilon$ và $\delta$. Vậy $P_\varepsilon(w) = P_\delta(w)$, và tương tự $Q_\varepsilon(w) = Q_\delta(w)$.

Với $|w| < R$, gọi $P(w)$ và $Q(w)$ là các giá trị chung với mọi $\varepsilon < (R - |w|)/2$. Với $r < R$, ta có $P = P_\varepsilon$ và $Q = Q_\varepsilon$ trên $|w| < r$ với mỗi $\varepsilon < (R - r)/2$. Vậy theo Bước 1, $\omega = P \, dx + Q \, dy$ là một vi phân điều hòa trên $D$.

*Bước 3: $\xi$ là $\omega$ trên $D$.* Cho $\varphi = a \, dx + b \, dy$ là một dạng trơn có giá nằm trong $|z| \le r < R$, và cho $\varepsilon < (R - r)/2$. Theo quy tắc tích phân,
$$ \int_D \omega \wedge \star \bar\varphi = \int (P_\varepsilon \bar a + Q_\varepsilon \bar b) \, dA = \langle \xi, \varphi_\varepsilon \rangle , \quad \varphi_\varepsilon(z) = \int \rho_\varepsilon(z - w) \big( a(w) \, dx + b(w) \, dy \big) \, dA(w) . $$
Các hệ số của $\varphi_\varepsilon$ là các trung bình của $a$ và $b$ trên các đĩa bán kính $\varepsilon$. Khi $\varepsilon \to 0$, chúng hội tụ đều về $a$ và $b$, vốn liên tục đều, và mọi giá đều nằm trong $|z| \le (R + r)/2$. Vậy $\langle \xi, \varphi_\varepsilon \rangle \to \langle \xi, \varphi \rangle$. Vế trái không phụ thuộc vào $\varepsilon$, nên $\langle \xi, \varphi \rangle = \int_D \omega \wedge \star \bar\varphi$.

*Bước 4: từ các đĩa đến $U$.* Các đĩa $D$ phủ $U$. Theo Bước 3, $\xi$ trơn trên mỗi đĩa, nên theo nhận xét sau @lem:hodg-embed, nó là một dạng trơn $\omega$ trên $U$, và $\omega$ điều hòa trên mỗi đĩa.

*Bước 5: chuẩn.* Cho $U = X$, và cho $\chi \colon X \to [0, 1]$ là một hàm trơn có giá compact. Khi đó $\chi^2 \omega \in A^1_c(X)$ và
$$ \| \chi \omega \|^2 = \int_X \omega \wedge \star \overline{\chi^2 \omega} = \langle \xi, \chi^2 \omega \rangle \le \| \xi \| \, \| \chi^2 \omega \| \le \| \xi \| \, \| \chi \omega \| . $$
Vậy $\| \chi \omega \| \le \| \xi \|$ với mọi $\chi$. Với mỗi $\chi'$ trong @eq:hodg-norm, có một $\chi$ với $\chi = 1$ trên giá của $\chi'$, nên $\int \chi' \, \omega \wedge \star \bar\omega \le \| \chi \omega \|^2 \le \| \xi \|^2$, và $\| \omega \| < \infty$. Theo @lem:hodg-embed, $\omega$ là một phần tử của $L^2(X)$ có cùng các phép ghép cặp như $\xi$, nên nó bằng $\xi$. Bước này chỉ dùng việc $\xi$ trơn trên $X$, nên nó đúng cho mọi $\xi$ như vậy.
:::

Vậy $\mathcal{H}(X)$ là không gian các vi phân điều hòa có chuẩn hữu hạn. Trên một mặt compact, nó là không gian của mọi vi phân điều hòa.

## Hai phần còn lại

Các hình chiếu của một dạng trơn lên $E$ và $E^\star$ cũng trơn. Để chứng minh điều này, ta giải phương trình $\Delta u = \kappa$ trong một bản đồ, trong đó $\Delta u = u_{xx} + u_{yy}$.

::: lemma lem:hodg-poisson (Thế vị lôgarit) {lean="none: Mathlib không có định lý về toán tử Laplace của thế vị lôgarit, cũng không có đồng nhất thức Green trong mặt phẳng"}
Cho $\kappa \colon \mathbb{C} \to \mathbb{C}$ là một hàm trơn có giá compact. Khi đó

$$ u(z) = \frac{1}{2 \pi} \int_{\mathbb{C}} \log |w| \; \kappa(z + w) \, dA(w) $$ {#eq:hodg-log-potential}

là một hàm trơn trên $\mathbb{C}$ thỏa $\Delta u = \kappa$.
:::

::: proof
Trong tọa độ cực $w = s e^{i \theta}$ và $dA = s \, ds \, d\theta$, nên
$$ u(z) = \frac{1}{2 \pi} \int_0^{2 \pi} \int_0^{\infty} (s \log s) \, \kappa(z + s e^{i \theta}) \, ds \, d\theta . $$
Hàm $s \log s$ liên tục trên $[0, \infty)$ với giá trị $0$ tại $0$, và với $z$ trong một tập bị chặn, biểu thức dưới dấu tích phân bằng $0$ với mọi $s$ đủ lớn. Vậy ta có thể lấy đạo hàm dưới dấu tích phân bao nhiêu lần tùy ý (@lem:li-differentiate-under), và $\Delta u$ là cùng tích phân đó với $\Delta \kappa$ thay cho $\kappa$. Cố định $z$, và đặt $m(s) = \frac{1}{2 \pi} \int_0^{2 \pi} \kappa(z + s e^{i \theta}) \, d\theta$. Trong tọa độ cực, $\Delta = \partial_s^2 + \frac{1}{s} \partial_s + \frac{1}{s^2} \partial_\theta^2$, và số hạng cuối có trung bình $0$ theo $\theta$. Vậy trung bình của $\Delta \kappa$ trên đường tròn bằng $m'' + m'/s = (s m')'/s$, và
$$ \Delta u(z) = \int_0^\infty \log s \; (s m'(s))' \, ds = \Big[ s \log s \; m'(s) \Big]_0^\infty - \int_0^\infty m'(s) \, ds = 0 + m(0) = \kappa(z) . $$
Ở đây $m$ bằng $0$ với $s$ lớn, và $m'$ bị chặn gần $0$.
:::

::: proposition prop:hodg-smooth-parts (Các phần của một dạng trơn) {lean="none: chứng minh cần bổ đề Weyl và các dạng bình phương khả tích trên một mặt, mà Mathlib không có"}
Cho $\xi \in L^2(X)$ có các phần $e \in E$, $e^\star \in E^\star$ và $h \in \mathcal{H}(X)$. Nếu $\xi$ là một dạng trơn $\omega$ trên một tập mở $U$ thì $e$ và $e^\star$ trơn trên $U$. Trên đó ta có $de = 0$, $d \star e^\star = 0$, $d \star e = d \star \omega$ và $d e^\star = d\omega$.
:::

::: proof
Cho $D \subseteq U$ là một đĩa bản đồ và $D' \subseteq D$ là một đĩa đồng tâm nhỏ hơn với $\overline{D'} \subseteq D$. Lấy $\psi \in C^\infty_c(D)$ với $\psi = 1$ trên $D'$, và viết $d \star \omega = \kappa \, dx \wedge dy$ trên $D$. Theo @lem:hodg-poisson, có một hàm trơn $u$ trên $D$ với $\Delta u = \psi \kappa$, nên $d \star du = d \star \omega$ trên $D'$. Dạng $\psi \, du$ thuộc $A^1_c(X)$. Ta áp dụng @thm:hodg-weyl cho $e - \psi \, du$ trên $D'$. Cho $f \in C^\infty_c(D')$. Vì $e^\star$ và $h$ trực giao với $df$ nên @eq:hodg-by-parts cho
$$ \langle e, df \rangle = \langle \xi, df \rangle = - \int \bar f \, d \star \omega = - \int \bar f \, d \star du = \langle \psi \, du, df \rangle . $$
Ngoài ra $\langle e, \star df \rangle = 0$, và $\langle \psi \, du, \star df \rangle = - \int \bar f \, d(du) = 0$. Vậy $e - \psi \, du$ là một vi phân điều hòa trên $D'$, và $e$ trơn trên $D'$ với $de = 0$ và $d \star e = d \star du = d \star \omega$.

Toán tử sao biến $\xi$ thành $\star \xi$, mà phần trong $E$ của nó là $\star e^\star$. Vậy $\star e^\star$ trơn trên $U$ với $d \star e^\star = 0$ và $d \star \star e^\star = d \star \star \omega$, tức là $d e^\star = d\omega$.
:::

::: check chk:hodg-weyl
1. Trong Bước 1, điều gì xảy ra với $P_\varepsilon$ và $Q_\varepsilon$ nếu chỉ có phương trình thứ nhất của @eq:hodg-weak đúng?
2. Bước 2 dùng việc $\rho$ xuyên tâm ở đâu?
3. Hãy kiểm tra @lem:hodg-poisson tại một điểm: cho $\kappa$ chỉ phụ thuộc vào $|z|$. Hãy biểu diễn $u(0)$ bằng một tích phân theo $s$. Dấu của $u(0)$ là gì nếu $\kappa \ge 0$ có giá nằm trong $|z| < 1$ và không đồng nhất bằng $0$?
:::
