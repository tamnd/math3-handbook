---
title: "Các hàm điều hòa dưới trong mặt phẳng"
source: content/N15-several-complex-variables/04-pseudoconvexity/02-plsh-subharmonic.md
source_hash: "7480ee08"
translator: agent
reviewed_by: ""
---

Cho một hàm lồi trên một khoảng và một hàm affine trùng với hàm lồi này tại hai điểm. Khi đó ở giữa hai điểm này, hàm lồi không vượt quá hàm affine. Trong mặt phẳng, các hàm điều hòa thay cho các hàm affine, và các đường tròn thay cho các cặp điểm. Các hàm của chương này thường không liên tục, và chúng có thể nhận giá trị $-\infty$. Một ví dụ là $\log \lvert z \rvert$.

Cho $X$ là một không gian mêtric. Một hàm $v \colon X \to [-\infty, \infty)$ là *nửa liên tục trên* nếu tập $\{ v < c \}$ mở trong $X$ với mỗi $c \in \mathbb{R}$. Điều kiện này cũng có nghĩa là $\limsup_{x \to a} v(x) \le v(a)$ với mỗi $a \in X$. Ta cần hai tính chất của một hàm như vậy trên một không gian compact $X \ne \emptyset$.

Thứ nhất, $v$ đạt giá trị lớn nhất. Thật vậy, các tập mở $\{ v < c \}$ với $c < \sup v$ không thể phủ $X$, vì nếu phủ được thì hữu hạn tập trong số đó đã phủ được $X$.

Thứ hai, $v$ là giới hạn của một dãy giảm các hàm liên tục:
$$ g_k(x) = \max_{y \in X} \bigl( \max(v(y), -k) - k \operatorname{dist}(x, y) \bigr) , \qquad k = 1, 2, \ldots $$ {#eq:plsh-regular}
Mỗi $g_k$ là một supremum của các hàm có hằng số Lipschitz $k$, nên liên tục. Biểu thức giảm theo $k$, và $g_k \ge v$ (lấy $y = x$). Cho $c > v(x)$. Có $\delta > 0$ sao cho $v < c$ trên hình cầu bán kính $\delta$ quanh $x$. Bên ngoài hình cầu này, biểu thức không vượt quá $\max(\max_X v, -k) - k \delta$, và số này nhỏ hơn $c$ với $k$ đủ lớn. Vậy $g_k(x) \le \max(c, -k) = c$ với $k$ đủ lớn, và $g_k(x) \to v(x)$.

Các hàm nửa liên tục trên là các hàm Borel. Trên một đường tròn trong $\mathbb{C}$, các hàm này bị chặn trên, nên *trung bình trên đường tròn*
$$ M_v(a, r) = \frac{1}{2\pi} \int_0^{2\pi} v(a + r e^{i\theta}) \, d\theta $$ {#eq:plsh-mean}
tồn tại và là một số trong $[-\infty, \infty)$.

::: definition def:plsh-subharmonic (Hàm điều hòa dưới) {lean="none: thư viện có hàm nửa liên tục trên và trung bình trên đường tròn, nhưng không có định nghĩa này"}
Cho $U \subseteq \mathbb{C}$ là tập mở. Một hàm $v \colon U \to [-\infty, \infty)$ là *điều hòa dưới* trên $U$ nếu hàm này nửa liên tục trên và với mỗi $a \in U$ có một số $r_a > 0$ sao cho $\overline{D}(a, r_a) \subset U$ và
$$ v(a) \le M_v(a, r) \qquad \text{với } 0 < r \le r_a . $$ {#eq:plsh-sub-mean}
:::

Trong cả chương có hai quy ước. Hàm $v = -\infty$ là điều hòa dưới, trên $U$ hoặc chỉ trên một thành phần của $U$. Tập $U$ không nhất thiết liên thông, và có thể rỗng. Một số sách khác loại trừ hàm $-\infty$, vì vậy bạn hãy so sánh các định nghĩa trước khi dùng một định lý lấy từ những sách đó.

Định nghĩa chỉ đòi hỏi về các đường tròn nhỏ. Vì vậy định nghĩa có tính địa phương: nếu mỗi điểm của $U$ có một lân cận mà trên đó $v$ điều hòa dưới thì $v$ điều hòa dưới trên $U$. Cũng vì lý do này, ta chưa thấy ngay rằng @eq:plsh-sub-mean đúng cho một đường tròn lớn trong $U$. Đó là phần 2 của mệnh đề sau.

Một hàm thực $h$ thuộc lớp $C^2$ là điều hòa nếu $\partial \bar\partial h = \frac14 \bigl( \frac{\partial^2 h}{\partial x^2} + \frac{\partial^2 h}{\partial y^2} \bigr) = 0$. Theo @thm:harm-mean-value, đối với hàm này @eq:plsh-sub-mean xảy ra với dấu đẳng thức.

::: proposition prop:plsh-subharmonic (Sáu tính chất của hàm điều hòa dưới) {lean="none: thư viện không có mệnh đề này"}
Cho $U \subseteq \mathbb{C}$ là tập mở và $v$ là một hàm điều hòa dưới trên $U$.

1. *Nguyên lý cực đại.* Nếu $U$ liên thông và $v$ đạt giá trị lớn nhất tại một điểm của $U$ thì $v$ là hàm hằng. Nếu $U$ bị chặn, $m \in \mathbb{R}$, và $\limsup_{z \to p} v(z) \le m$ với mỗi $p \in \partial U$, thì $v \le m$ trên $U$.
2. *So sánh.* Cho $\overline{D}(a, r) \subset U$, và cho $h$ là một hàm liên tục trên $\overline{D}(a, r)$ và điều hòa trên $D(a, r)$. Nếu $v \le h$ trên đường tròn thì $v \le h$ trên đĩa. Bất đẳng thức $v(a) \le M_v(a, r)$ đúng với mỗi đĩa đóng $\overline{D}(a, r) \subset U$.
3. *Sự tăng của các trung bình.* Cho $D(a, R) \subseteq U$. Khi đó $M_v(a, r)$ tăng theo $r$ với $0 < r < R$, và dần tới $v(a)$ khi $r \to 0$.
4. *Tính khả tích.* Trên mỗi thành phần $C$ của $U$, hoặc $v = -\infty$, hoặc $v$ khả tích trên mỗi tập con compact của $C$. Trong trường hợp thứ hai, $M_v(a, r) > -\infty$ với mỗi đĩa đóng $\overline{D}(a, r) \subset C$ có $r > 0$.
5. *Hàm trơn.* Một hàm thực $v$ thuộc lớp $C^2$ trên $U$ là điều hòa dưới khi và chỉ khi $\partial \bar\partial v \ge 0$ trên $U$.
6. *Hàm đã làm trơn.* Cho $\kappa$ là một hàm làm trơn trên $\mathbb{C} = \mathbb{R}^2$ chỉ phụ thuộc vào $\lvert z \rvert$, và giả sử $v$ khả tích trên mỗi tập con compact của $U$. Với $\varepsilon > 0$, gọi $U_\varepsilon$ là tập mọi $z$ có $\overline{D}(z, \varepsilon) \subset U$. Khi đó hàm
$$ v_\varepsilon(z) = \int_{\lvert \zeta \rvert \le 1} v(z + \varepsilon \zeta) \, \kappa(\zeta) \, d\lambda(\zeta) , \qquad z \in U_\varepsilon , $$ {#eq:plsh-mollified}
là điều hòa dưới và thuộc lớp $C^\infty$ trên $U_\varepsilon$. Tại mỗi điểm $z$, các giá trị $v_\varepsilon(z)$ giảm dần về $v(z)$ khi $\varepsilon$ giảm dần về 0.
:::

Nhắc lại từ @def:lsp-mollifier rằng $\kappa \ge 0$ thuộc lớp $C^\infty$, rằng $\kappa(z) = 0$ với $\lvert z \rvert \ge 1$, và rằng $\int \kappa \, d\lambda = 1$.

::: proof
*Phần 1.* Gọi $m = v(b)$ là giá trị lớn nhất. Với $m = -\infty$ thì không có gì phải chứng minh. Với $m \in \mathbb{R}$, tập $\{ v = m \} = \{ v \ge m \}$ đóng trong $U$. Tập này cũng mở. Thật vậy, cho $v(a) = m$ và $0 < r \le r_a$. Theo @eq:plsh-sub-mean, trung bình của $m - v \ge 0$ trên đường tròn không vượt quá 0. Nếu $m - v$ dương tại một điểm của đường tròn thì theo tính nửa liên tục trên, hàm này không nhỏ hơn một số $\eta > 0$ nào đó trên một cung quanh điểm ấy, và trung bình sẽ dương. Vậy $v = m$ trên mọi đường tròn nhỏ quanh $a$. Vì $U$ liên thông nên $v = m$ trên $U$.

Với khẳng định thứ hai, đặt $v(p) = \limsup_{z \to p} v(z)$ với $p \in \partial U$. Ta được một hàm trên tập compact $\overline{U}$, và hàm này nửa liên tục trên. Hàm này có giá trị lớn nhất. Giả sử giá trị đó lớn hơn $m$. Khi đó $v$ đạt giá trị này tại một điểm $b \in U$, và $v$ là hằng số trên thành phần $C$ của $U$ chứa $b$. Tập $C$ bị chặn nên có một điểm biên $p$, và $p \in \partial U$. Tại đó $v(p) > m$, mâu thuẫn.

*Phần 2.* Đối với hàm $h$, @eq:plsh-sub-mean là một đẳng thức. Vậy $v - h$ điều hòa dưới trên $D(a, r)$. Tại một điểm $p$ của đường tròn, giới hạn trên của hàm này không vượt quá $v(p) - h(p) \le 0$. Theo phần 1, $v - h \le 0$ trên đĩa.

Gọi $g_k$ là các hàm liên tục của @eq:plsh-regular trên đường tròn, ứng với hàm $v$. Theo @thm:harm-dirichlet-disc, sau một phép đổi tỉ lệ, có một hàm $h_k$ liên tục trên $\overline{D}(a, r)$, điều hòa ở bên trong và bằng $g_k$ trên đường tròn. Khi đó $v \le g_k = h_k$ trên đường tròn, nên
$$ v(z) \le h_k(z) \quad \text{với } \lvert z - a \rvert < r , \qquad h_k(a) = \frac{1}{2\pi} \int_0^{2\pi} g_k(a + r e^{i\theta}) \, d\theta . $$ {#eq:plsh-majorant}
Công thức cho $h_k(a)$ là tính chất giá trị trung bình trên các đường tròn bán kính $s < r$, khi $s \to r$. Các hàm $g_1 - g_k \ge 0$ tăng dần đến $g_1 - v$. Theo @thm:mct-monotone, các số $h_k(a)$ dần tới $M_v(a, r)$, cả khi trung bình này là $-\infty$. Với $z = a$, ta được $v(a) \le M_v(a, r)$.

*Phần 3.* Cho $0 < s < r < R$. Lấy tích phân bất đẳng thức trong @eq:plsh-majorant trên đường tròn bán kính $s$. Trung bình của $h_k$ trên đường tròn này là $h_k(a)$. Vậy $M_v(a, s) \le h_k(a)$ với mỗi $k$, và cho $k \to \infty$, ta được $M_v(a, s) \le M_v(a, r)$. Cho $c > v(a)$. Khi đó $v < c$ trên một đĩa quanh $a$, nên $v(a) \le M_v(a, r) \le c$ với $r$ đủ nhỏ.

*Phần 4.* Cho $\overline{D}(b, R) \subset U$ và $v(b) > -\infty$. Nhân $v(b) \le M_v(b, r)$ với $2\pi r$ rồi lấy tích phân trên $0 < r < R$. Trong tọa độ cực (@eq:cvar-polar-plane), kết quả là
$$ \pi R^2 \, v(b) \le \int_{D(b, R)} v \, d\lambda . $$ {#eq:plsh-area-mean}
Trên đĩa này $v$ bị chặn trên, nên $v$ khả tích trên $D(b, R)$. Gọi $E$ là tập các điểm của $C$ có một lân cận mà trên đó $v$ khả tích. Tập này mở. Cho $a \in C$ là một giới hạn của các điểm thuộc $E$, và chọn $R > 0$ với $D(a, 3R) \subseteq C$. Có một điểm của $E$ trong $D(a, R)$, và $v$ khả tích ở gần điểm đó, nên $v(b) > -\infty$ với một $b \in D(a, R)$ nào đó. Khi đó $v$ khả tích trên $D(b, R)$, và $a \in D(b, R)$. Vậy $a \in E$, và $E$ đóng trong $C$. Do đó $E = C$ hoặc $E = \emptyset$. Trong trường hợp thứ hai, $v = -\infty$ trên $C$, vì chỉ một giá trị hữu hạn cũng đã cho ta một điểm của $E$.

Giả sử $E = C$. Theo định lý Tonelli, $M_v(a, s) > -\infty$ với hầu hết $s \in (0, r)$. Các trung bình tăng, nên ta cũng có $M_v(a, r) > -\infty$.

*Phần 5.* Cho $v$ là hàm thuộc lớp $C^2$ và $\overline{D}(a, R) \subset U$. Với $0 < r \le R$, viết $m(r) = M_v(a, r)$. Trong tọa độ cực,
$$ 4 \partial \bar\partial v = \frac{\partial^2 v}{\partial r^2} + \frac1r \frac{\partial v}{\partial r} + \frac{1}{r^2} \frac{\partial^2 v}{\partial \theta^2} . $$
Lấy trung bình theo $\theta$. Số hạng cuối cho ta 0, vì $\frac{\partial v}{\partial \theta}$ có chu kỳ $2\pi$. Ta được $m'' + \frac1r m' = \frac1r (r m')'$, và $r m'(r) \to 0$ khi $r \to 0$. Vậy
$$ r \, m'(r) = 4 \int_0^r s \, M_{\partial \bar\partial v}(a, s) \, ds . $$ {#eq:plsh-derivative}
Nếu $\partial \bar\partial v \ge 0$ thì $m$ tăng, và $v(a) = \lim_{s \to 0} m(s) \le m(r)$. Nếu $\partial \bar\partial v(a) < 0$ thì $\partial \bar\partial v < 0$ ở gần $a$. Vậy $m$ giảm ngặt với $r$ đủ nhỏ, và $v(a) > m(r)$. Khi đó $v$ không điều hòa dưới.

*Phần 6.* Vì $\kappa$ chỉ phụ thuộc vào $\lvert \zeta \rvert$ nên tọa độ cực cho ta
$$ v_\varepsilon(z) = 2\pi \int_0^1 M_v(z, \varepsilon s) \, \kappa(s) \, s \, ds , \qquad 2\pi \int_0^1 \kappa(s) \, s \, ds = 1 . $$
Theo phần 3, các giá trị $M_v(z, \varepsilon s)$ giảm dần về $v(z)$ khi $\varepsilon \to 0$. Theo định lý hội tụ đơn điệu, $v_\varepsilon(z)$ giảm dần về $v(z)$. Với $\omega = z + \varepsilon \zeta$, ta cũng có thể viết
$$ v_\varepsilon(z) = \varepsilon^{-2} \int_U v(\omega) \, \kappa \Bigl( \frac{\omega - z}{\varepsilon} \Bigr) \, d\lambda(\omega) . $$
Trong công thức này, $z$ chỉ có mặt trong thừa số trơn. Với $z$ ở gần một điểm của $U_\varepsilon$, tích phân lấy trên một tập compact cố định, và $v$ khả tích trên tập đó. Vậy ta có thể lấy đạo hàm dưới dấu tích phân bao nhiêu lần tùy ý (@thm:mct-parameter-derivative), và $v_\varepsilon$ thuộc lớp $C^\infty$. Cho $\overline{D}(a, r) \subset U_\varepsilon$. Theo định lý Fubini, $M_{v_\varepsilon}(a, r)$ là tích phân của $M_v(a + \varepsilon \zeta, r) \, \kappa(\zeta) \ge v(a + \varepsilon \zeta) \, \kappa(\zeta)$, nên không nhỏ hơn $v_\varepsilon(a)$.
:::

## Lôgarit của một hàm chỉnh hình

::: example ex:plsh-log (Hàm log |f|)
Cho $f$ là một hàm chỉnh hình trên $U \subseteq \mathbb{C}$, và đặt $\log 0 = -\infty$. Khi đó $\log \lvert f \rvert$ điều hòa dưới. Hàm này nửa liên tục trên, vì $\lvert f \rvert$ liên tục. Tại một không điểm của $f$, bất đẳng thức @eq:plsh-sub-mean là hiển nhiên. Ở gần một điểm có $f(a) \ne 0$ có một hàm chỉnh hình $g$ với $f = e^g$, và $\log \lvert f \rvert = \operatorname{Re} g$ điều hòa.

Lấy $f(z) = z - b$. Với $\lvert a - b \rvert > r$, hàm này điều hòa ở gần $\overline{D}(a, r)$, nên $M_v(a, r) = \log \lvert a - b \rvert$. Với $\lvert a - b \rvert < r$ và $\zeta = a + r e^{i\theta}$, ta có $\lvert \zeta - b \rvert = \bigl\lvert r - (\bar b - \bar a) e^{i\theta} \bigr\rvert$. Đây là môđun của hàm chỉnh hình $r - (\bar b - \bar a) \omega$ tại $\omega = e^{i\theta}$, và hàm này không có không điểm nào với $\lvert \omega \rvert \le 1$. Trung bình của lôgarit của môđun này là giá trị tại $\omega = 0$, tức là $\log r$. Kết hợp lại, ta được
$$ M_v(a, r) = \max(\log \lvert a - b \rvert , \log r) , \qquad v(z) = \log \lvert z - b \rvert . $$ {#eq:plsh-log-mean}
Với $r = \lvert a - b \rvert$ công thức cũng đúng, vì các trung bình tăng theo $r$. Trong @fig:plsh-means bạn thấy hàm này của $r$ ứng với $a = 0$ và $b = \frac12$. Hàm không đổi chừng nào đường tròn chưa bao quanh điểm $b$, và sau đó hàm tăng.
:::

::: figure fig:plsh-means {fig=n15-plsh-means width=0.95 panels=2}
Hàm $v(z) = \log \lvert z - \frac12 \rvert$. Bên trái: các giá trị của hàm trên các đường tròn bán kính 0.3, 0.5 và 0.8 quanh 0, theo góc. Trên đường tròn ở giữa, giá trị tại góc 0 là $-\infty$. Bên phải: trung bình trên đường tròn bán kính $r$. Các điểm lấy từ các tổng trên 4000 góc, còn đường nét liền là công thức @eq:plsh-log-mean.
:::

## Bổ đề Hartogs

Cho $v_1, v_2, \ldots$ là các hàm có $\limsup_k v_k(z) \le c$ với mỗi $z$. Nói chung, từ đó không suy ra được gì về các giá trị lớn nhất trên một tập: điểm xấu có thể di chuyển theo $k$. Với các hàm điều hòa dưới, điểm xấu không ẩn đi được, vì một giá trị lớn tại một điểm kéo theo các trung bình lớn quanh điểm đó.

::: lemma lem:plsh-hartogs (Bổ đề Hartogs) {lean="none: thư viện không có bổ đề này"}
Cho $U \subseteq \mathbb{C}$ là tập mở và $v_1, v_2, \ldots$ là các hàm điều hòa dưới trên $U$. Giả sử với mỗi tập compact $K \subset U$ có một số $M_K$ sao cho $v_k \le M_K$ trên $K$ với mọi $k$. Cho $c \in \mathbb{R}$, và giả sử $\limsup_{k \to \infty} v_k(z) \le c$ với mỗi $z \in U$. Khi đó với mỗi tập compact $K \subset U$ và mỗi $\varepsilon > 0$ có một $k_0$ sao cho $v_k \le c + \varepsilon$ trên $K$ với mọi $k \ge k_0$.
:::

::: proof
Cho $a \in K$ và chọn $r > 0$ với $\overline{D}(a, 2r) \subset U$. Ta chỉ cần tìm một $\delta > 0$ và một $k_a$ sao cho $v_k \le c + \varepsilon$ trên $D(a, \delta)$ với $k \ge k_a$. Thật vậy, hữu hạn đĩa như thế phủ $K$.

Gọi $M$ là một cận trên chung của các hàm $v_k$ trên $\overline{D}(a, 2r)$. Thay $v_k$ bằng $v_k - M$ và thay $c$ bằng $c - M$. Vậy ta có thể giả sử $v_k \le 0$ trên đĩa này. Nếu $c \ge 0$ thì chứng minh đã xong. Cho $c < 0$. Ta cũng có thể giả sử $c + \varepsilon < 0$.

Bổ đề Fatou (@thm:mct-fatou) cho các hàm $-v_k \ge 0$ trên $D(a, r)$ dẫn tới
$$ \liminf_{k \to \infty} \int_{D(a, r)} (-v_k) \, d\lambda \ge \int_{D(a, r)} \liminf_{k \to \infty} (-v_k) \, d\lambda \ge -c \, \pi r^2 . $$
Vậy có một $k_a$ sao cho $\int_{D(a, r)} v_k \, d\lambda \le (c + \frac\varepsilon2) \pi r^2$ với $k \ge k_a$. Cho $0 < \delta \le \frac r2$ và $\lvert z - a \rvert < \delta$. Khi đó $D(a, r) \subseteq D(z, r + \delta)$, và bao đóng của $D(z, r + \delta)$ là tập con của $D(a, 2r)$. Theo @eq:plsh-area-mean và $v_k \le 0$,
$$ \pi (r + \delta)^2 \, v_k(z) \le \int_{D(z, r + \delta)} v_k \, d\lambda \le \int_{D(a, r)} v_k \, d\lambda \le \Bigl( c + \frac\varepsilon2 \Bigr) \pi r^2 . $$ {#eq:plsh-two-discs}
Khi $\delta \to 0$, số $(c + \frac\varepsilon2) \frac{r^2}{(r + \delta)^2}$ dần tới $c + \frac\varepsilon2$. Vậy với một $\delta$ nào đó, số này không vượt quá $c + \varepsilon$, và $v_k(z) \le c + \varepsilon$ với mọi $\lvert z - a \rvert < \delta$ và $k \ge k_a$.
:::

::: example ex:plsh-lemma (Bổ đề không đúng với mọi hàm)
Trên $U = \mathbb{C}$, đặt $v_k(z) = \frac1k \log \lvert z \rvert$. Khi đó $v_k(z) \to 0$ với $z \ne 0$, và $v_k(0) = -\infty$. Bổ đề đúng với $c = 0$: với $\lvert z \rvert \le R$ và $R > 1$, ta có $v_k \le \frac1k \log R$. Sự hội tụ từ phía dưới không đều, và bổ đề cũng không khẳng định rằng sự hội tụ này là đều.

Bây giờ đặt $u_k(z) = \max(0, 1 - k \lvert z - \frac1k \rvert)$. Với mỗi $z$ ta có $u_k(z) \to 0$, nhưng $u_k(\frac1k) = 1$. Các hàm này liên tục và có giá trị trong $[0, 1]$. Các hàm này không điều hòa dưới, vì $u_k(\frac1k)$ lớn hơn mỗi trung bình quanh $\frac1k$.
:::

::: check chk:plsh-subharmonic
1. Hàm $v(z) = -\lvert z \rvert^2$ có điều hòa dưới không? Hàm $v(z) = \lvert \operatorname{Re} z \rvert$ có điều hòa dưới không?
2. Cho $v = 0$ trên $\mathbb{C} \setminus \{0\}$ và $v(0) = 1$. Phần nào của định nghĩa không đúng? Nếu $v(0) = -1$ thì sao?
3. Trong chứng minh của bổ đề, vì sao ta dùng đĩa lớn hơn $D(z, r + \delta)$ mà không dùng $D(z, r)$?
:::
