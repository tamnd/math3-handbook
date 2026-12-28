---
title: "Định lý của Conley và Zehnder"
source: content/G16-symplectic-geometry/12-generating-functions-arnold/04-genf-conley-zehnder.md
source_hash: "91a69ae7"
translator: agent
reviewed_by: ""
---

Tác dụng rời rạc là một dạng toàn phương cộng với một hàm bị chặn, trên tích của một xuyến với một không gian vectơ. Mục này chỉ ra rằng một hàm như vậy có các điểm tới hạn vì những lý do tôpô. Conley và Zehnder chứng minh định lý về các điểm bất động vào năm 1983 [@conleyzehnder1983]. Chaperon đưa ra một chứng minh với các hàm trên các không gian hữu hạn chiều [@chaperon1984], và ta đi theo cách này.

Chứng minh có bốn bước. Ở xa, hàm giống dạng toàn phương của nó. Vậy các lớp của xuyến cho các lớp của các tập mức dưới của hàm. Mỗi lớp xuất hiện tại một giá trị tới hạn. Nếu chỉ có hữu hạn điểm tới hạn và ta nhân một lớp với một lớp có bậc dương, thì giá trị này tăng lên.

## Các hàm toàn phương ở xa

::: definition def:genf-at-infinity (Toàn phương ở vô cực) {lean="none: Mathlib has no such class of functions"}
Cho $m \ge 1$, $k \ge 0$ và $X = T^m \times \mathbb{R}^k$ với các điểm $(u, \xi)$. Một hàm trơn $E$ trên $X$ là một **hàm sinh toàn phương ở vô cực** nếu $E(u, \xi) = Q(\xi) + g(u, \xi)$, trong đó $Q$ là một dạng toàn phương không có hạt nhân, còn $g$ và các đạo hàm cấp một của nó bị chặn. Số $r$ các bình phương âm của $Q$ là *chỉ số* của $Q$. Các trường hợp $k = 0$, $r = 0$ và $r = k$ được cho phép.
:::

Theo @prop:genf-critical-fixed, tác dụng rời rạc là một hàm như vậy với $m = 2n$, $k = 2n(N - 1)$ và $r = n(N - 1)$. Sau một phép đổi biến tuyến tính của $\xi$ ta có $Q = |\xi^+|^2 - |\xi^-|^2$ với $\xi^- \in \mathbb{R}^r$. Ta cố định một hằng số $C > 0$ với $|g| \le C$ và $|\nabla g| \le C$, và ta viết $X^b = \{ E < b \}$, $X_Q^b = \{ Q < b \}$ và $X^\infty = X$. Các tập này là mở. @fig:genf-quadratic cho thấy rằng $X^b$ giống $X_Q^b$ nếu $|b|$ lớn. Với $|b|$ nhỏ thì hàm $g$ quyết định. Mọi nhóm đối đồng điều trong mục này và mục tiếp theo có hệ số trong $\mathbb{F}_2$, và ta viết $\alpha\beta$ thay cho $\alpha \smile \beta$.

::: figure fig:genf-quadratic {fig=g16-genf-quadratic width=0.95}
Các đường mức trong mặt phẳng của $\xi$ với $k = 2$. (a) Dạng $Q = \xi_1^2 - \xi_2^2$. (b) Hàm $Q + g$ với hàm bị chặn $g = 1.2\cos 3\xi_1\cos 3\xi_2$. Tập mà trên đó hàm nhỏ hơn $-3$ được tô màu. Nó có hai phần trong cả hai hình.
:::

::: lemma lem:genf-flow (Dòng gradient) {lean="none: Mathlib has no singular cohomology of pairs"}
1. Dòng $\varphi_t$ của $-\nabla E$ tồn tại với mọi thời điểm. Các điểm tới hạn của $E$ lập thành một tập compact.
2. Giả sử $[a, b]$ không chứa giá trị tới hạn nào. Khi đó có một $T \ge 0$ với $\varphi_T(X^b) \subseteq X^a$, và $H^*(X^b, X^a) = 0$.
3. Cho $K$ là tập các điểm tới hạn có giá trị $\gamma$, và cho $P \supseteq K$ là một tập mở. Với mỗi $\varepsilon > 0$ nhỏ có một $T \ge 0$ với $\varphi_T(X^{\gamma + \varepsilon}) \subseteq X^{\gamma - \varepsilon} \cup P$.
:::

::: proof
*Phần 1.* Ta có $|\nabla E| \le 2|\xi| + C$, nên @prop:exu-linear-growth áp dụng được cho phép nâng của trường lên $\mathbb{R}^m \times \mathbb{R}^k$. Ngoài ra $|\nabla E| \ge 2|\xi| - C$. Vậy $|\nabla E| \ge 1$ với $|\xi| \ge R = C + 1$, và mọi điểm tới hạn nằm trong tập compact $|\xi| \le R$.

*Phần 2.* Trên $\{ a \le E \le b \}$ ta có $|\nabla E| \ge \kappa$ với một $\kappa > 0$ nào đó: với $|\xi| \ge R$ thì theo phần 1, và với $|\xi| \le R$ thì vì tập này compact và không có điểm tới hạn. Dọc theo dòng, $\frac{d}{dt}E = -|\nabla E|^2$. Nếu một điểm của $X^b$ ở lại trong $E \ge a$ cho đến thời điểm $T$, thì giá trị của hàm tại điểm đó đã giảm ít nhất $\kappa^2T$. Điều này không thể xảy ra nếu $\kappa^2T > b - a$. Vậy $\varphi_T(X^b) \subseteq X^a$. Các ánh xạ $\varphi_t$ với $0 \le t \le T$ đưa $X^b$ và $X^a$ vào chính chúng. Vậy $\varphi_T$ đồng luân với ánh xạ đồng nhất như một ánh xạ của cặp $(X^b, X^a)$. Nhưng nó đi qua cặp $(X^a, X^a)$, mà đối đồng điều của cặp này bằng $0$.

*Phần 3.* Chọn $\delta > 0$ sao cho $P$ chứa mọi điểm cách $K$ một khoảng nhỏ hơn $2\delta$, và cho $D$ là tập các điểm cách $K$ một khoảng nhỏ hơn $\delta$. Khi đó có $\varepsilon_0 > 0$ và $\kappa > 0$ với $|\nabla E| \ge \kappa$ trên $\{ |E - \gamma| \le \varepsilon_0 \} \setminus D$. Nếu không, một dãy nằm ngoài $D$ với $E \to \gamma$ và $\nabla E \to 0$ sẽ có một giới hạn trong $K$. Cho $\varepsilon \le \varepsilon_0$, $2\varepsilon < \kappa\delta$ và $\kappa^2T > 2\varepsilon$.

Cho $p \in X^{\gamma + \varepsilon}$ với $E(\varphi_T(p)) \ge \gamma - \varepsilon$. Trên toàn bộ đường từ $p$ đến $\varphi_T(p)$ giá trị nằm trong $[\gamma - \varepsilon, \gamma + \varepsilon)$, nên nó giảm nhiều nhất là $2\varepsilon$. Như trong phần 2, đường này không thể ở lại ngoài $D$. Nếu $\varphi_T(p) \notin P$, thì sau điểm cuối cùng của nó trong bao đóng của $D$, đường này có độ dài ít nhất là $\delta$. Ở đó $|\nabla E|^2 \ge \kappa|\nabla E|$, và tích phân của $|\nabla E|$ là độ dài. Vậy $E$ giảm ít nhất $\kappa\delta > 2\varepsilon$, một mâu thuẫn.
:::

## Các lớp từ xuyến

Một lớp $\alpha \in H^*(T^m)$ xác định một lớp trên $X$ qua phép chiếu, và ta dùng cùng một chữ cái. Theo @eq:cup-relative nó nhân được với các lớp trong $H^*(X^b, X^a)$.

::: lemma lem:genf-classes (Các lớp của các tập mức dưới) {lean="none: Mathlib has no singular cohomology of pairs"}
Cho $a < -C$, và cho $b > C$ hoặc $b = \infty$. Có một lớp $w \in H^r(X^b, X^a)$ sao cho $\alpha w \ne 0$ với mỗi $\alpha \ne 0$ trong $H^*(T^m)$.
:::

::: proof
*Dạng $Q$.* Cho $s > 0$. Ta khẳng định rằng có một lớp $v \in H^r(X, X_Q^{-s})$ sao cho $\alpha \mapsto \alpha v$ là một đẳng cấu từ $H^*(T^m)$ tới $H^*(X, X_Q^{-s})$. Nếu $r = 0$ thì $X_Q^{-s}$ rỗng, và $v = 1$ có tính chất này, vì ta có thể co $\xi$ về một điểm. Cho $r \ge 1$. Phép đồng luân $\xi^+ \mapsto (1 - t)\xi^+$ đưa $X_Q^{-s}$ vào chính nó, nên ta có thể thay cặp này bằng $(T^m \times \mathbb{R}^r, T^m \times \{ |\xi^-| > \sqrt s \})$. Thêm một điểm $\infty$ vào $\mathbb{R}^r$. Điều này cho mặt cầu $S^r$ và hình cầu mở $B = \{ |\xi^-| > \sqrt s \} \cup \{ \infty \}$. Bằng cách cắt bỏ $T^m \times \{ \infty \}$ ta có thể thay cặp này bằng $(T^m \times S^r, T^m \times B)$. Phép hạn chế từ $H^*(T^m \times S^r)$ tới $H^*(T^m \times B) = H^*(T^m)$ là toàn ánh, vì phép chiếu lên $T^m$ cho một nghịch đảo phải. Vậy theo dãy của cặp (@thm:coh-cohomology-axioms) nhóm tương đối là hạt nhân của phép hạn chế này. Theo @thm:cup-kunneth mỗi lớp trên $T^m \times S^r$ là $\alpha + \beta\sigma$ với $\alpha, \beta \in H^*(T^m)$ duy nhất, trong đó $\sigma \ne 0$ là lớp của $H^r(S^r)$. Hạn chế của nó là $\alpha$. Vậy hạt nhân gồm các lớp $\beta\sigma$. Cho $v$ là lớp tương đối đi tới $\sigma$.

*Hàm $E$.* Vì $|E - Q| \le C$, ta có
$$ (X_Q^{b - C}, X_Q^{a - C}) \subseteq (X^b, X^a) \subseteq (X, X_Q^{a + C}) . $$ {#eq:genf-sandwich}
Lấy $v$ với $s = -(a + C) > 0$, và cho $w$ là hạn chế của nó xuống $(X^b, X^a)$. Chỉ cần chỉ ra rằng phép hạn chế từ cặp thứ ba xuống cặp thứ nhất là một đẳng cấu. Khi đó $\alpha v \ne 0$ cho $\alpha w \ne 0$. Phép bao hàm $X_Q^{b - C} \subseteq X$ là một tương đương đồng luân, vì $b - C > 0$ và ta có thể co $\xi$ về một điểm trong cả hai tập. Phép bao hàm $X_Q^{a - C} \subseteq X_Q^{a + C}$ cũng vậy. Ở đây ta dời $\xi$ đến $\lambda\xi$ với $\lambda$ đi từ $1$ đến $\sqrt{(a - C)/(a + C)}$, và điều này đưa tập lớn hơn vào trong tập nhỏ hơn. Vậy khẳng định suy ra từ các dãy của hai cặp và @prop:exc-five-lemma.
:::

## Các giá trị tới hạn của các lớp

Chọn các số $a < -C$ và $b_0 > C$ sao cho mọi giá trị tới hạn nằm trong $(a, b_0)$. Với $v \ne 0$ trong $H^*(X^{b_0}, X^a)$ cho
$$ c(v) = \inf\{ b \in [a, b_0] : \text{hạn chế của } v \text{ xuống } (X^b, X^a) \text{ khác } 0 \} . $$ {#eq:genf-minmax}
Nếu hạn chế xuống $(X^b, X^a)$ khác $0$ thì nó cũng khác $0$ với các $b$ lớn hơn. Vậy $c(v)$ là mức mà tại đó lớp xuất hiện. @fig:genf-classes cho một ví dụ.

::: figure fig:genf-classes {fig=g16-genf-classes width=0.98}
Hàm $E(u, \xi) = \cos 2\pi u - \xi^2$ trên $S^1 \times \mathbb{R}$, với $r = 1$. Hướng nằm ngang là $u$, và cạnh trái của mỗi hình được dán với cạnh phải. Tập $X^b$ được tô màu. Các chấm là các điểm tới hạn. (a) Với $b = -1.5$ tập này có hai phần. (b) Sau giá trị tới hạn $-1$ của điểm yên ngựa có một đường từ phần dưới đến phần trên, và lớp $w$ xuất hiện. (c) Sau giá trị $1$ của điểm cực đại, lỗ cuối cùng được lấp kín, và $\alpha w$ xuất hiện với lớp $\alpha$ của đường tròn.
:::

::: lemma lem:genf-lusternik (Các tích đi lên) {lean="none: Mathlib has no singular cohomology of pairs"}
Cho $v \ne 0$ trong $H^*(X^{b_0}, X^a)$.

1. Số $c(v)$ là một giá trị tới hạn của $E$.
2. Cho $\alpha \in H^q(T^m)$ với $q \ge 1$ và $\alpha v \ne 0$. Nếu $E$ có hữu hạn điểm tới hạn có giá trị $c(v)$, thì $c(\alpha v) > c(v)$.
:::

::: proof
Ta dùng dãy khớp của một bộ ba $A \subseteq B \subseteq Y$ trong đối đồng điều,
$$ H^*(Y, B) \to H^*(Y, A) \to H^*(B, A) . $$ {#eq:genf-triple}
Nó đến từ dãy khớp của các phức đối xích của ba cặp, như trong @thm:exc-long-exact.

*Phần 1.* Giả sử $\gamma = c(v)$ không phải là một giá trị tới hạn. Các giá trị tới hạn lập thành một tập compact. Vậy có một $\varepsilon > 0$ sao cho không có giá trị tới hạn nào trong $[\gamma - \varepsilon, \gamma + \varepsilon]$. Cho $a_1 = \max(a, \gamma - \varepsilon)$ và $b_1 = \min(b_0, \gamma + \varepsilon)$. Theo @lem:genf-flow, $H^*(X^{b_1}, X^{a_1}) = 0$. Vậy theo @eq:genf-triple phép hạn chế các lớp từ $(X^{b_1}, X^a)$ xuống $(X^{a_1}, X^a)$ là đơn ánh. Hạn chế của $v$ xuống cặp thứ nhất khác $0$, nên hạn chế của nó xuống cặp thứ hai khác $0$. Nếu $a_1 = a$ thì điều này không thể xảy ra. Nếu $a_1 < \gamma$ thì nó mâu thuẫn với định nghĩa của $\gamma$. Một trong hai trường hợp này xảy ra.

*Phần 2.* Cho $\gamma = c(v)$, và cho $P$ là một hợp của các hình cầu mở rời nhau quanh các điểm tới hạn có giá trị $\gamma$. Theo @lem:genf-flow có $\varepsilon > 0$ và $T$ với $\varphi_T(X^{\gamma + \varepsilon}) \subseteq X^{\gamma - \varepsilon} \cup P$, và ta có thể lấy $\varepsilon$ nhỏ đến mức $a \le \gamma - \varepsilon$ và $\gamma + \varepsilon \le b_0$. Cho
$$ Y = X^{\gamma + \varepsilon} , \qquad B = X^{\gamma - \varepsilon} , \qquad A = X^a , \qquad W = (P \cap Y) \cup B . $$
Theo định nghĩa của $\gamma$, hạn chế của $v$ xuống $(B, A)$ bằng $0$. Vậy theo @eq:genf-triple hạn chế của $v$ xuống $(Y, A)$ đến từ một lớp $\tilde v \in H^*(Y, B)$. Hạn chế của $\alpha$ xuống $P$ bằng $0$, vì $\alpha$ có bậc dương và $P$ gồm các hình cầu. Vậy hạn chế của $\alpha$ xuống $Y$ đến từ một lớp $\tilde\alpha \in H^q(Y, P \cap Y)$. Các tập này là mở, nên @eq:cup-relative cho một tích $\tilde\alpha\tilde v \in H^*(Y, W)$, và nó đi tới hạn chế của $\alpha v$ xuống $(Y, A)$. Do đó $\alpha v$ bằng $0$ trên cặp $(W, A)$. Ánh xạ $\varphi_T$ từ cặp $(Y, A)$ tới chính nó đồng luân với ánh xạ đồng nhất, và ảnh của nó nằm trong $(W, A)$. Vậy hạn chế của $\alpha v$ xuống $(Y, A)$ cũng bằng $0$. Điều này nói rằng $c(\alpha v) \ge \gamma + \varepsilon$.
:::

::: theorem thm:genf-cuplength (Điểm tới hạn và độ dài cup) {lean="none: Mathlib has no singular cohomology of pairs"}
Cho $E$ là một hàm sinh toàn phương ở vô cực trên $T^m \times \mathbb{R}^k$. Khi đó $E$ có ít nhất $m + 1$ điểm tới hạn. Nếu nó có hữu hạn điểm tới hạn, thì nó có ít nhất $m + 1$ giá trị tới hạn khác nhau.
:::

::: proof
Giả sử $E$ có hữu hạn điểm tới hạn. Xuyến $T^m$ là tích của $m$ đường tròn. Cho $\alpha_i \in H^1(T^m)$ là kéo lùi của lớp $\ne 0$ của đường tròn mang số $i$. Theo @thm:cup-kunneth tích $\alpha_1 \cdots \alpha_m$ khác $0$. Lấy $w$ từ @lem:genf-classes cho $a$ và $b_0$, và cho $v_0 = w$ và $v_i = \alpha_iv_{i - 1}$. Vì $\alpha_i \cdots \alpha_1 \ne 0$, không $v_i$ nào bằng $0$. Theo @lem:genf-lusternik $c(v_0) < c(v_1) < \dots < c(v_m)$, và đây là $m + 1$ giá trị tới hạn.
:::

::: remark rem:genf-compact (Các đa tạp đóng)
Cho $M$ là một đa tạp đóng liên thông với một mêtric Riemann, và cho $f$ là một hàm trơn trên $M$. Các chứng minh vẫn dùng được cho $X = M$ với $k = 0$. Với $a < \min f$ và $b_0 > \max f$ ta có $X^a = \emptyset$ và $w = 1$. Vậy $f$ có ít nhất $\operatorname{cl}(M; \mathbb{F}_2) + 1$ điểm tới hạn. Mỗi hàm trên $T^2$ có một điểm cực đại, một điểm cực tiểu và ít nhất một điểm tới hạn nữa. Đây là điều mà Chương 4 và @sec:genf-opening đã hứa.
:::

## Các điểm bất động của các ánh xạ Hamilton của xuyến

::: theorem thm:genf-arnold-torus (Conley và Zehnder) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Mỗi vi phôi Hamilton của $T^{2n}$ có ít nhất $2n + 1$ điểm bất động co rút được.
:::

::: proof
Cho $\varphi = \varphi_H$ và $N \ge N_0$ như trong @lem:genf-small-steps. Theo @prop:genf-critical-fixed các điểm bất động co rút được của $\varphi$ tương ứng một đối một với các điểm tới hạn của tác dụng rời rạc $\mathcal{A}$ trên $X_N \cong T^{2n} \times \mathbb{R}^{2n(N - 1)}$, và $\mathcal{A}$ là một hàm sinh toàn phương ở vô cực. Theo @thm:genf-cuplength nó có ít nhất $2n + 1$ điểm tới hạn.
:::

Điều này trả lời câu hỏi của @sec:hflw-opening: mỗi dòng Hamilton trên $T^2$ có ít nhất ba điểm bất động tại thời điểm $1$. Số $N$ phụ thuộc vào độ lớn của $H$, nhưng cận thì không.

Ta đã dùng xuyến ở đâu? Không gian phủ $\mathbb{R}^{2n}$ của nó có các tọa độ toàn cục $x$ và $y$. Vậy mỗi bước nhỏ được mô tả bằng một hàm $V$, và các tích $\langle y_j, x_{j + 1} - x_j \rangle$ nối các bước với nhau. Hầu hết các đa tạp khác không có các tọa độ như vậy.

::: check chk:genf-conley-zehnder
1. Tìm $w$, $c(w)$ và $c(\alpha w)$ với $E(u, \xi) = \cos 2\pi u + \xi^2$ trên $S^1 \times \mathbb{R}$.
2. Chứng minh của @lem:genf-lusternik hỏng ở chỗ nào nếu $E$ là hằng?
3. Hàm $E(u, \xi) = \xi$ trên $S^1 \times \mathbb{R}$ không có điểm tới hạn. Nó vi phạm giả thiết nào của @thm:genf-cuplength?
:::
