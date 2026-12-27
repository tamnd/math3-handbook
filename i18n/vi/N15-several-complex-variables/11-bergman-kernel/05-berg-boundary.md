---
title: "Độ tăng ở biên"
source: content/N15-several-complex-variables/11-bergman-kernel/05-berg-boundary.md
source_hash: "9c50eda5"
translator: agent
reviewed_by: ""
---

Trên hình cầu $B_2$, cho $z$ là một điểm với $\lvert z \rvert = 1 - d$. Theo @eq:berg-ball,
$$ d^3 \, K_{B_2}(z, z) = \frac{2}{\pi^2 (2 - d)^3} \to \frac{1}{4 \pi^2} = 0.02533 \qquad (d \to 0) . $$ {#eq:berg-ball-growth}
Với $d = 0.1$ và $d = 0.01$, vế trái là $0.02954$ và $0.02571$. Trong mục này, ta tìm một giới hạn như vậy cho mỗi miền giả lồi bị chặn tại một điểm biên giả lồi mạnh.

Cho $\rho$ là một hàm xác định của $\partial\Omega$ ở gần $p$ với $\lvert d\rho(p) \rvert = 1$, theo độ dài thông thường của gradient thực. Dạng Levi $L_\rho(p; w)$ trên các vectơ tiếp xúc phức $w$ có $n - 1$ trị riêng thực $\lambda_1, \ldots, \lambda_{n-1}$ trong một cơ sở trực chuẩn. Theo @lem:plsh-change, các trị riêng này không phụ thuộc vào cách chọn $\rho$. Đối với hình cầu đơn vị, hàm $\rho = \frac12 (\lvert z \rvert^2 - 1)$ cho ta $\lambda_j = \frac12$.

::: theorem thm:berg-boundary (Nhân tại một điểm giả lồi mạnh) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subset \mathbb{C}^n$ là một tập mở giả lồi bị chặn. Giả sử $\partial\Omega$ thuộc lớp $C^2$ ở gần điểm $p \in \partial\Omega$, và $p$ là một điểm giả lồi mạnh. Gọi $\nu$ là pháp tuyến đơn vị ngoài tại $p$ và $\lambda_1, \ldots, \lambda_{n-1}$ là các trị riêng nói trên. Khi đó
$$ \lim_{d \to 0^+} d^{\, n+1} \, K_\Omega(p - d\nu, \, p - d\nu) = \frac{n!}{4 \pi^n} \prod_{j=1}^{n-1} \lambda_j . $$ {#eq:berg-boundary}
Với $n = 1$, tích này rỗng, và giới hạn là $\frac{1}{4\pi}$.
:::

Kế hoạch của chứng minh như sau. Trước hết, ta tính nhân của các ảnh afin của hình cầu tiếp xúc với mặt phẳng tiếp xúc của chúng tại $0$ và có các trị riêng cho trước. Sau đó ta chỉ ra rằng chỉ phần của $\Omega$ ở gần $p$ là quan trọng. Ở đó, một phép đổi tọa độ đặt $\Omega$ vào giữa hai miền mẫu, một miền ở trong và một miền ở ngoài (@fig:berg-compare). Theo tính đơn điệu, nhân của $\Omega$ nằm giữa hai nhân của các miền mẫu.

::: figure fig:berg-compare {fig=n15-berg-compare width=0.6}
Biên của $\Omega$ ở gần $p$ (đường đậm), trong mặt phẳng của $\operatorname{Re} w_n$ và một hướng thực của $w_1$. Miền mẫu ngoài chứa phần của $\Omega$ ở gần $p$, và ở gần $p$ miền mẫu trong (màu xám) là tập con của $\Omega$.
:::

::: lemma lem:berg-model (Các miền mẫu) {lean="none: thư viện không có bổ đề này"}
Cho $a_1, \ldots, a_{n-1}, \mu > 0$ và $q(w) = \operatorname{Re} w_n + \sum_{j<n} a_j \lvert w_j \rvert^2 + \mu \lvert w_n \rvert^2$ trên $\mathbb{C}^n$. Tập $E = \{ q < 0 \}$ là ảnh của một hình cầu qua một ánh xạ afin, và
$$ K_E(w, w) = \frac{n!}{4 \pi^n} \, \frac{a_1 \cdots a_{n-1}}{(-q(w))^{n+1}} . $$ {#eq:berg-model}
:::

::: proof
Đặt $\zeta_j = 2 \sqrt{\mu a_j} \, w_j$ với $j < n$ và $\zeta_n = 2 \mu w_n + 1$. Khi đó $\lvert \zeta \rvert^2 = 1 + 4 \mu \, q(w)$. Vậy ánh xạ afin này đưa $E$ lên $B_n$, và $1 - \lvert \zeta \rvert^2 = 4 \mu (-q)$. Bình phương giá trị tuyệt đối của định thức của ánh xạ này là $4^n \mu^{n+1} a_1 \cdots a_{n-1}$. Bây giờ ta dùng @thm:berg-transform và @eq:berg-ball.
:::

Số $\mu$ không xuất hiện trong kết quả. Đây là lý do vì sao giới hạn trong @eq:berg-boundary chỉ chứa các trị riêng theo các hướng tiếp xúc phức.

::: lemma lem:berg-local (Địa phương hóa) {lean="none: thư viện không có bổ đề này"}
Cho $\Omega$ và $p$ như trong @thm:berg-boundary, và cho $U$ là một lân cận mở của $p$. Khi đó
$$ \frac{K_{\Omega \cap U}(z, z)}{K_\Omega(z, z)} \to 1 \qquad \text{khi } z \to p , \ z \in \Omega . $$ {#eq:berg-local}
:::

::: proof
Thương này không nhỏ hơn 1, theo phần 5 của @thm:berg-kernel. Ta cần một cận trên.

*Một hàm đỉnh.* Theo @lem:plsh-strong, với chứng minh có tính địa phương, tồn tại một hàm xác định $\rho$ ở gần $p$ có dạng Levi tại $p$ xác định dương trên $\mathbb{C}^n$. Gọi $P$ là đa thức chỉnh hình bậc không quá 2 trong công thức Taylor tại $p$, với $\rho(z) = \operatorname{Re} P(z) + L_\rho(p; z - p) + o(\lvert z - p \rvert^2)$, như trong @eq:plsh-second-order. Vậy tồn tại $c, r > 0$ sao cho hình cầu đóng với tâm $p$ và bán kính $r$ là tập con của $U$ và của miền xác định của $\rho$, và trên hình cầu đó ta có
$$ \operatorname{Re} P(z) \le \rho(z) - c \lvert z - p \rvert^2 . $$
Hàm $h = e^P$ có $h(p) = 1$. Với $z \in \Omega$ thỏa mãn $\lvert z - p \rvert \le r$, ta có $\lvert h(z) \rvert < 1$. Nếu thêm nữa $\lvert z - p \rvert \ge \frac r2$ thì $\lvert h(z) \rvert \le \eta = e^{-c r^2 / 4} < 1$.

*Một phương trình.* Cho $\chi$ là một hàm trơn với giá trị trong $[0, 1]$ và giá compact trong $\{ \lvert \zeta - p \rvert < r \}$, và $\chi = 1$ với $\lvert \zeta - p \rvert \le \frac r2$. Cho $z \in \Omega$ với $\lvert z - p \rvert < \frac r4$, và cho $f \in A^2(\Omega \cap U)$ với $\lVert f \rVert \le 1$ và $\lvert f(z) \rvert^2 = K_{\Omega \cap U}(z, z)$. Cho $k \in \mathbb{N}$. Dạng $\alpha = h^k f \, \bar\partial\chi$, được kéo dài bằng 0, trơn trên $\Omega$ với $\bar\partial\alpha = 0$. Dạng này bằng 0 ở ngoài vỏ cầu $\frac r2 \le \lvert \zeta - p \rvert \le r$. Trên vỏ cầu đó, $\lvert h \rvert \le \eta$ và $\lvert \zeta - z \rvert \ge \frac r4$.

Theo phần 3 của @thm:dbar-smooth với $\varphi(\zeta) = 2n \log \lvert \zeta - z \rvert$, tồn tại $u \in C^\infty(\Omega)$ sao cho $\bar\partial u = \alpha$ và
$$ \int_\Omega \frac{\lvert u(\zeta) \rvert^2 \, d\lambda(\zeta)}{\lvert \zeta - z \rvert^{2n} (1 + \lvert \zeta \rvert^2)^2} \le \int_\Omega \frac{\lvert \alpha(\zeta) \rvert^2}{\lvert \zeta - z \rvert^{2n}} \, d\lambda(\zeta) \le \Bigl( \frac4r \Bigr)^{2n} \eta^{2k} \, \sup \lvert \bar\partial\chi \rvert^2 . $$
Vế trái hữu hạn, nên $u(z) = 0$ theo @lem:dbar-vanish. Vì $\Omega$ bị chặn nên $\lVert u \rVert \le C \eta^k$ với $C$ không phụ thuộc vào $z$, $f$ và $k$.

*Kết thúc.* Hàm $F = \chi h^k f - u$ chỉnh hình trên $\Omega$, với $F(z) = h(z)^k f(z)$ và $\lVert F \rVert \le 1 + C \eta^k$. Vậy
$$ K_\Omega(z, z) \ge \frac{\lvert h(z) \rvert^{2k}}{(1 + C \eta^k)^2} \, K_{\Omega \cap U}(z, z) . $$
Cho $z \to p$ với $k$ cố định. Khi đó $h(z) \to 1$, và giá trị giới hạn lớn nhất của thương trong @eq:berg-local không vượt quá $(1 + C \eta^k)^2$. Điều này đúng với mọi $k$, nên giá trị giới hạn lớn nhất đó không vượt quá 1.
:::

::: proof (Chứng minh @thm:berg-boundary)
*Tọa độ.* Một phép tịnh tiến và một ánh xạ unita không làm thay đổi nhân, các khoảng cách và các $\lambda_j$. Vậy ta có thể giả sử $p = 0$, $\nu$ là hướng của trục $\operatorname{Re} z_n$ dương, và dạng Levi trên không gian tiếp xúc phức $\{ z_n = 0 \}$ là $\sum_{j<n} \lambda_j \lvert z_j \rvert^2$. Viết $z' = (z_1, \ldots, z_{n-1})$. Theo @eq:plsh-second-order, tồn tại một đa thức chỉnh hình thuần nhất $Q$ bậc 2 sao cho
$$ \rho(z) = \operatorname{Re} \bigl( z_n + Q(z) \bigr) + L_\rho(0; z) + o(\lvert z \rvert^2) . $$ {#eq:berg-normal-form}
Cho $0 < \varepsilon < \min_j \lambda_j$, hoặc $\varepsilon = 1$ nếu $n = 1$. Các số hạng của $L_\rho(0; z)$ có một thừa số $z_n$ hoặc $\bar z_n$ không vượt quá một hằng số nhân với $\lvert z' \rvert \lvert z_n \rvert$. Vậy tồn tại một số $C$, phụ thuộc vào $\varepsilon$, sao cho
$$ \Bigl\lvert L_\rho(0; z) - \sum_{j<n} \lambda_j \lvert z_j \rvert^2 \Bigr\rvert \le \frac\varepsilon2 \lvert z' \rvert^2 + C \lvert z_n \rvert^2 . $$

*Một số hạng với $\lvert z_n \rvert^2$.* Đặt $M = C + 2$. Ở gần $0$, hàm $\rho + 2 M \rho^2$ có cùng dấu với $\rho$. Vì $\rho^2 = (\operatorname{Re} z_n)^2 + o(\lvert z \rvert^2)$ và $2 (\operatorname{Re} z_n)^2 = \operatorname{Re} z_n^2 + \lvert z_n \rvert^2$, hàm này là
$$ \rho + 2 M \rho^2 = \operatorname{Re} \bigl( z_n + Q(z) + M z_n^2 \bigr) + L_\rho(0; z) + M \lvert z_n \rvert^2 + o(\lvert z \rvert^2) . $$
Đặt $w' = z'$ và $w_n = z_n + Q(z) + M z_n^2$. Theo @thm:hsev-inverse, đây là một ánh xạ song chỉnh hình $w = \Phi(z)$ từ một lân cận $U$ của $0$ lên một lân cận $V$ của $0$, và $\det \Phi'(0) = 1$. Vì $w = z + O(\lvert z \rvert^2)$, ta có thể viết $w$ thay cho $z$ trong các số hạng cấp hai. Với $U$ nhỏ, sai số $o(\lvert w \rvert^2)$ không vượt quá $\frac\varepsilon2 \lvert w' \rvert^2 + \lvert w_n \rvert^2$. Vậy trên $V$, hàm $\rho + 2M\rho^2$ nằm giữa hai hàm
$$ q_\pm(w) = \operatorname{Re} w_n + \sum_{j<n} (\lambda_j \pm \varepsilon) \lvert w_j \rvert^2 + \bigl( M \pm (C + 1) \bigr) \lvert w_n \rvert^2 . $$
Cả hai hệ số của $\lvert w_n \rvert^2$ đều dương. Với $E_\pm = \{ q_\pm < 0 \}$, điều này có nghĩa là $E_+ \cap V \subseteq \Phi(\Omega \cap U) \subseteq E_-$.

*So sánh.* Đặt $z = -d\nu = (0, -d)$ và $w = \Phi(z)$. Khi đó $w' = 0$ và $w_n = -d + O(d^2)$, nên $-q_\pm(w) = d + O(d^2)$. Theo tính đơn điệu và @lem:berg-model,
$$ K_{\Phi(\Omega \cap U)}(w, w) \ge K_{E_-}(w, w) = \frac{n!}{4\pi^n} \, \frac{\prod_j (\lambda_j - \varepsilon)}{(d + O(d^2))^{n+1}} . $$
Mặt khác, $K_{\Phi(\Omega \cap U)}(w, w) \le K_{E_+ \cap V}(w, w)$. Miền $E_+$ là ảnh của một hình cầu qua một ánh xạ afin, nên @lem:berg-local áp dụng được cho miền này tại điểm biên $0$. Vậy ta có thể thay $E_+ \cap V$ bằng $E_+$.

Theo @thm:berg-transform, $K_{\Omega \cap U}(z, z) = \lvert \det \Phi'(z) \rvert^2 \, K_{\Phi(\Omega \cap U)}(w, w)$, và thừa số thứ nhất dần tới 1. Theo @lem:berg-local, ta có thể thay $K_{\Omega \cap U}$ bằng $K_\Omega$. Vậy mọi giá trị giới hạn của $d^{n+1} K_\Omega(z, z)$ khi $d \to 0$ đều nằm giữa $\frac{n!}{4\pi^n} \prod_j (\lambda_j - \varepsilon)$ và $\frac{n!}{4\pi^n} \prod_j (\lambda_j + \varepsilon)$. Cho $\varepsilon \to 0$.
:::

::: example ex:berg-boundary-ellipsoid (Hai loại điểm biên)
Cho $E = \{ \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \}$. Tại $(0, 1)$, hàm $\rho = \frac14 (\lvert z \rvert^2 + \lvert w \rvert^4 - 1)$ có gradient với độ dài 1, và dạng Levi trên hướng tiếp xúc phức $(1, 0)$ là $\lambda = \frac14$. Vậy $d^3 K_E \to \frac{1}{8\pi^2} = 0.01267$. Công thức @eq:berg-ellipsoid cho ta $0.01618$ với $d = 0.1$ và $0.01270$ với $d = 0.001$.

Tại $(1, 0)$, dạng Levi bằng 0 trên hướng tiếp xúc phức $(0, 1)$. Định lý không áp dụng được ở đó. Với $z = 1 - d$ và $w = 0$, ta có $s^2 = 2d - d^2$ trong @eq:berg-ellipsoid, và
$$ K_E = \frac{3}{2 \pi^2 s^5} \sim \frac{3}{2\pi^2 \, (2d)^{5/2}} . $$
Nhân chỉ tăng như $d^{-5/2}$, và $d^3 K_E \to 0$. @fig:berg-limit cho thấy ba đường cong.
:::

::: figure fig:berg-limit {fig=n15-berg-limit width=0.75}
Tích $d^3 K$ theo khoảng cách $d$ đến biên: đối với hình cầu $B_2$, và đối với ellipsoid $E$ ở gần các điểm $(0, 1)$ và $(1, 0)$. Các chấm là các giới hạn khi $d \to 0$.
:::

## Biên trơn

::: theorem thm:berg-fefferman (Fefferman) {lean="none: phát biểu không kèm chứng minh"}
Cho $\Omega \subset \mathbb{C}^n$ là một miền giả lồi mạnh với biên thuộc lớp $C^\infty$, và cho $\rho$ là một hàm thuộc lớp $C^\infty$ trên một lân cận của $\overline\Omega$ với $\Omega = \{ \rho < 0 \}$ và $d\rho \ne 0$ trên $\partial\Omega$.

1. Tồn tại các hàm $a, b \in C^\infty(\overline\Omega)$ sao cho $K_\Omega(z, z) = a(z) \, \lvert \rho(z) \rvert^{-n-1} + b(z) \log \lvert \rho(z) \rvert$ với $z \in \Omega$.
2. Cho $\Omega'$ là một miền thứ hai thuộc loại này. Khi đó mỗi ánh xạ song chỉnh hình $F \colon \Omega \to \Omega'$ thác triển được thành một vi phôi $C^\infty$ từ $\overline\Omega$ lên $\overline{\Omega'}$.
:::

Cả hai phần đều có trong [@fefferman1974], và ta không chứng minh chúng. Các giá trị của $a$ trên $\partial\Omega$ được cho bởi @thm:berg-boundary.

Bell và Ligocka [@bellligocka1980] tìm ra một con đường ngắn hơn đến phần 2. Con đường này dùng một tính chất của phép chiếu: $P_\Omega$ ánh xạ $C^\infty(\overline\Omega)$ vào chính nó. Đối với một miền giả lồi mạnh với biên thuộc lớp $C^\infty$, tính chất này suy ra từ lý thuyết của Kohn về bài toán $\bar\partial$-Neumann [@kohn1963; @kohn1964].

Tính chất này có một hệ quả mà ta chứng minh được. Cố định $w \in \Omega$, và cho $\beta \ge 0$ là một hàm trơn của $\lvert \zeta - w \rvert$ với giá trong một hình cầu nhỏ quanh $w$ và $\int \beta \, d\lambda = 1$. Với $z \in \Omega$, ta lấy trung bình của hàm phản chỉnh hình $\zeta \mapsto K_\Omega(z, \zeta)$ trên mỗi đường tròn $\theta \mapsto w + e^{i\theta}(\zeta - w)$. Trung bình này là $K_\Omega(z, w)$, nên
$$ P_\Omega \beta (z) = \int_\Omega K_\Omega(z, \zeta) \, \beta(\zeta) \, d\lambda(\zeta) = K_\Omega(z, w) . $$ {#eq:berg-bump}
Do đó $K_\Omega(\cdot, w) = P_\Omega \beta$ trơn cho đến tận biên. Kerzman đã chứng minh điều này cho các miền giả lồi mạnh [@kerzman1971]. Theo quy tắc biến đổi, một ánh xạ song chỉnh hình khi đó liên hệ hai hàm trơn cho đến tận biên. Chứng minh của Bell và Ligocka bắt đầu từ đây.

::: check chk:berg-boundary
1. Tính giới hạn @eq:berg-boundary đối với hình cầu bán kính $R$ trong $\mathbb{C}^2$, từ định lý và từ công thức của nhân.
2. Vì sao chứng minh cần @lem:berg-local đối với miền mẫu trong $E_+$, nhưng không cần đối với miền mẫu ngoài $E_-$?
3. Giới hạn của $d^2 K(z, z)$ tại hai đường tròn biên của hình vành khăn $r < \lvert z \rvert < 1$ là gì?
:::
