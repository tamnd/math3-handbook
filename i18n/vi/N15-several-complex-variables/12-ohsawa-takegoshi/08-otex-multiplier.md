---
title: "Iđêan nhân tử"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/08-otex-multiplier.md
source_hash: "261b3e65"
translator: agent
reviewed_by: ""
---

Khi nào $e^{-\varphi}$ khả tích ở gần một điểm? Nếu hàm này không khả tích thì những hàm chỉnh hình $f$ nào làm cho $\lvert f \rvert^2 e^{-\varphi}$ khả tích? Các hàm $f$ này lập thành một iđêan, và iđêan đó đo kỳ dị của $\varphi$ bằng ngôn ngữ của Chương 9.

::: definition def:otex-multiplier (Bó iđêan nhân tử) {lean="none: thư viện không có định nghĩa này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và $\varphi \in \operatorname{PSH}(\Omega)$. Với $x \in \Omega$, gọi $\mathcal{I}(\varphi)_x$ là tập tất cả các mầm $f \in \mathcal{O}_x$ sao cho $\lvert f \rvert^2 e^{-\varphi}$ khả tích ở gần $x$. Bó $\mathcal{I}(\varphi) \subseteq \mathcal{O}$ có các thớ này là **bó iđêan nhân tử** của $\varphi$.
:::

Từ $\lvert f + g \rvert^2 \le 2 \lvert f \rvert^2 + 2 \lvert g \rvert^2$, ta thấy $\mathcal{I}(\varphi)_x$ là một iđêan. Với $\varphi = c \log \lvert z \rvert$ trên $\Delta$, iđêan tại 0 được sinh ra bởi $z^k$ với $k = \lfloor c/2 \rfloor$, theo các tích phân của @ex:otex-phi-m. Tên gọi này bắt nguồn từ bài báo của Nadel [@nadel1990], trong đó định lý sau được chứng minh.

::: theorem thm:otex-nadel (Tính mạch lạc) {lean="none: thư viện không có định lý này"}
Bó $\mathcal{I}(\varphi)$ là mạch lạc. Nếu $\varphi$ không đồng nhất bằng $-\infty$ trên một hình cầu $B$ có $\overline{B} \subset \Omega$ thì các hàm thuộc $A^2(B, \varphi)$ sinh ra $\mathcal{I}(\varphi)_x$ với mỗi $x \in B$.
:::

::: proof
Nếu $\varphi = -\infty$ trên một thành phần của $\Omega$ thì $\mathcal{I}(\varphi) = 0$ trên thành phần đó. Vậy cho $B$ là một hình cầu như trong định lý.

*Các hàm toàn cục sinh ra iđêan.* Cho $x \in B$, và gọi $\mathcal{J}_x \subseteq \mathcal{I}(\varphi)_x$ là iđêan sinh bởi các mầm của tất cả các hàm $F \in A^2(B, \varphi)$. Cho $f \in \mathcal{I}(\varphi)_x$ và $k \ge 0$. Lấy $\chi \in C^\infty_c(B)$ bằng 1 ở gần $x$ và có giá là tập con của một hình cầu nhỏ, trên đó $f$ xác định và $\int \lvert f \rvert^2 e^{-\varphi} \, d\lambda < \infty$. Dạng $\bar\partial(\chi f) = f \, \bar\partial \chi$ trơn và bằng 0 ở gần $x$. Vậy
$$ \int_B \lvert f \, \bar\partial \chi \rvert^2 e^{-\varphi_k} \, d\lambda < \infty , \qquad \varphi_k(z) = \varphi(z) + 2 (n + k) \log \lvert z - x \rvert . $$
Theo phần 3 của @thm:dbar-smooth, có $u \in C^\infty(B)$ thỏa mãn $\bar\partial u = f \, \bar\partial \chi$ và $\int_B \lvert u \rvert^2 e^{-\varphi_k} \, d\lambda < \infty$, vì $B$ bị chặn. Đặt $F = \chi f - u$. Đây là một hàm chỉnh hình thuộc $A^2(B, \varphi)$. Hàm $u$ chỉnh hình ở gần $x$, và $\varphi$ bị chặn trên ở đó. Vậy @lem:lvpb-jet nói rằng mầm của $u$ tại $x$ thuộc $\mathfrak{m}_x^{k+1}$. Do đó $f \in \mathcal{J}_x + \mathfrak{m}_x^{k+1}$ với mỗi $k$. Vành $\mathcal{O}_x$ là vành Noether (@thm:wprp-noetherian), và phần 2 của @cor:acmp-embeds cho ta $f \in \mathcal{J}_x$.

*Hữu hạn hàm ở gần một điểm.* Theo @cor:wprp-families, mỗi $a \in B$ có một đa đĩa $P \subseteq B$ và hữu hạn hàm $G_1, \ldots, G_p \in A^2(B, \varphi)$ sao cho mỗi $F \in A^2(B, \varphi)$ đều có dạng $\sum c_j G_j$ trên $P$ với $c_j \in \mathcal{O}(P)$. Vậy các mầm của $G_1, \ldots, G_p$ sinh ra $\mathcal{I}(\varphi)_x$ với mọi $x \in P$, và $\mathcal{I}(\varphi)$ có kiểu hữu hạn. Theo phần 1 của @cor:ochr-calculus, bó này là mạch lạc.
:::

Vậy tập các điểm mà ở gần đó $e^{-\varphi}$ không khả tích, tức giá của $\mathcal{O} / \mathcal{I}(\varphi)$, là tập giải tích. Định lý thác triển so sánh các iđêan của một hàm và của hạn chế của hàm đó.

::: corollary cor:otex-restriction (Hạn chế) {lean="none: thư viện không có hệ quả này"}
Cho $\varphi \in \operatorname{PSH}(\Omega)$ và $x = (x', 0) \in \Omega$, và đặt $\varphi'(z') = \varphi(z', 0)$. Khi đó mỗi mầm thuộc $\mathcal{I}(\varphi')_{x'}$ là hạn chế của một mầm thuộc $\mathcal{I}(\varphi)_x$ lên $\{ z_n = 0 \}$.
:::

::: proof
Cho $f \in \mathcal{I}(\varphi')_{x'}$. Trên một hình cầu nhỏ $B$ quanh $x$, hàm $f$ xác định trên mặt cắt, và tích phân $I$ của @thm:otex-extension là hữu hạn. Hàm thác triển $F \in A^2(B, \varphi)$ có mầm thuộc $\mathcal{I}(\varphi)_x$.
:::

Vậy phép hạn chế làm cho iđêan nhỏ đi hoặc giữ nguyên iđêan. Với $\varphi = 2 \log \lvert z_1 - z_2 \rvert$ trên $\mathbb{C}^2$ và mặt cắt $z_2 = 0$, các iđêan tại 0 là $(z_1 - z_2)$ và $(z_1)$. Với $\varphi = \log \lvert z_1 - z_2^2 \rvert$ và mặt cắt $z_1 = 0$, iđêan tại 0 là toàn bộ $\mathcal{O}$, nhưng trên mặt cắt iđêan là $(z_2)$.

## Tính khả tích và số Lelong

::: proposition prop:otex-skoda (Hai cận) {lean="none: thư viện không có mệnh đề này"}
Cho $\varphi$ là một hàm đa điều hòa dưới ở gần $x \in \mathbb{C}^n$, và không đồng nhất bằng $-\infty$ ở gần $x$.

1. Nếu $\nu(\varphi, x) \ge 2n$ thì $e^{-\varphi}$ không khả tích ở gần $x$.
2. Nếu $\nu(\varphi, x) < 2$ thì $e^{-\varphi}$ khả tích ở gần $x$, nên $\mathcal{I}(\varphi)_x = \mathcal{O}_x$.
:::

Hai cận này là của Skoda [@skoda1972a, Mệnh đề 7.1]. Phần 1 suy ra từ @lem:otex-lelong: ở gần $x$, ta có $e^{-\varphi} \ge c \lvert z - x \rvert^{-2n}$ với $c > 0$. Đối với phần 2, ta cần hai bổ đề. Ta lấy $x = 0$, viết $M(r)$ cho trung bình của $\varphi$ trên mặt cầu $\lvert z \rvert = r$, và viết $M_w(r)$ cho trung bình trên đường tròn gồm tất cả các điểm $r e^{i \theta} w$, trong đó $\lvert w \rvert = 1$. Mặt cầu đơn vị có độ đo bất biến $\sigma$ với khối lượng toàn phần 1. Vì $\sigma$ bất biến dưới phép biến đổi $w \mapsto e^{i \theta} w$ nên ta có
$$ M(r) = \int_{\lvert w \rvert = 1} M_w(r) \, d\sigma(w) . $$ {#eq:otex-circles}
Các hàm $M_w$ tăng theo $r$. Chúng là các hàm lồi theo $\log r$ hoặc là hằng số $-\infty$: với $\varphi$ trơn, đây là @eq:plsh-derivative, và trong trường hợp tổng quát ta dùng các hàm đã làm trơn. Vậy $M$ có cùng các tính chất này, và $M$ hữu hạn, vì $\varphi$ khả tích ở gần 0.

::: lemma lem:otex-means (Trung bình và đường thẳng) {lean="none: thư viện không có bổ đề này"}
1. Ta có $\lim_{r \to 0} M(r) / \log r = \nu(\varphi, 0)$.
2. Có một đường thẳng phức $L$ đi qua 0 sao cho $\varphi$ không đồng nhất bằng $-\infty$ trên $L$ ở gần 0 và $\nu(\varphi|_L, 0) \le \nu(\varphi, 0)$.
:::

::: proof
*Phần 1.* Gọi $S(r)$ là giá trị lớn nhất trên $\lvert z \rvert \le r$. Vì $M \le S$ và $\log r < 0$ nên giới hạn dưới của $M(r) / \log r$ không nhỏ hơn $\nu = \nu(\varphi, 0)$. Đối với chiều kia, cho $\lvert z \rvert \le r$. Hàm $\varphi - S(4r)$ không vượt quá 0 trên $B(0, 4r)$, và $B(0, 2r) \subseteq B(z, 3r) \subseteq B(0, 4r)$. Trung bình trên một hình cầu không nhỏ hơn giá trị tại tâm. Với $q = (2/3)^{2n}$, ta có
$$ \varphi(z) - S(4r) \le \frac{1}{\lambda(B(0, 3r))} \int_{B(0, 2r)} \bigl( \varphi - S(4r) \bigr) \, d\lambda \le q \, \bigl( M(2r) - S(4r) \bigr) , $$
vì $M$ tăng. Lấy giá trị lớn nhất theo $z$, ta được $q M(2r) \ge S(r) - (1 - q) S(4r)$. Ta chia cho $\log r < 0$. Vế phải dần đến $\nu - (1 - q) \nu = q \nu$, nên giới hạn trên của $M(r) / \log r$ không vượt quá $\nu$.

*Phần 2.* Cố định một số $r_0$ nhỏ. Với $r < r_0$, đặt
$$ Q_w(r) = \frac{M_w(r_0) - M_w(r)}{\log r_0 - \log r} \ge 0 . $$
Vì $M(r_0)$ hữu hạn nên thương này có nghĩa với hầu hết mọi $w$. Theo tính lồi, $Q_w(r)$ giảm dần về một giới hạn $\nu_w$ khi $r \to 0$, và $\nu_w$ là số Lelong của $\varphi$ trên đường thẳng $\mathbb{C} w$, theo phần 1 với $n = 1$. Tích phân của $Q_w(r)$ trên mặt cầu là thương tương tự đối với $M$, và thương đó dần đến $\nu$ theo phần 1. Theo định lý hội tụ bị trội, $\int \nu_w \, d\sigma(w) = \nu$. Vậy $\nu_w \le \nu$ với một $w$ nào đó.
:::

::: lemma lem:otex-one (Một biến) {lean="none: thư viện không có bổ đề này"}
Cho $n = 1$ và $\nu(\varphi, 0) < 2$. Khi đó $e^{-\varphi}$ khả tích ở gần 0.
:::

::: proof
*Khối lượng nhỏ.* Cho $\nu(\varphi, 0) < a < 2$. Theo @lem:otex-means và tính lồi, có các số nhỏ $r_1 < r_2$ sao cho
$$ \frac{M(r_2) - M(r_1)}{\log r_2 - \log r_1} < a . $$
Gọi $v = \varphi_\varepsilon$ là một hàm đã làm trơn. Khi $\varepsilon \to 0$, các trung bình của $v$ trên hai đường tròn dần đến $M(r_1)$ và $M(r_2)$. Vậy bất đẳng thức đúng cho $v$ nếu $\varepsilon < \varepsilon_0$. Đặt $D = D(0, r_1)$, và gọi $\mu$ là độ đo $\frac{2}{\pi} \, \partial\bar\partial v \, d\lambda$ trên $D$. Gọi $m(r)$ là trung bình của $v$ trên đường tròn bán kính $r$. Theo @eq:plsh-derivative,
$$ r \, m'(r) = \mu(D(0, r)) \qquad \text{với } r \le r_1 . $$ {#eq:otex-mass}
Vế trái là hệ số góc của $m$ khi coi $m$ là hàm của $\log r$, và hệ số góc này tăng. Vậy $\mu(D) < a$.

*Một công thức.* Gọi $w$ là hàm liên tục trên $\overline{D}$, điều hòa ở bên trong và bằng $v$ trên đường tròn. Ta khẳng định rằng với $b \in D$
$$ v(b) = w(b) - \int_D \log \Bigl\lvert \frac{r_1^2 - \bar b z}{r_1 (z - b)} \Bigr\rvert \, d\mu(z) . $$ {#eq:otex-riesz}
Với $b = 0$, ta chia @eq:otex-mass cho $r$ rồi lấy tích phân từ 0 đến $r_1$. Vì $m(0) = v(0)$ và $m(r_1) = w(0)$ nên định lý Tonelli cho ta $w(0) - v(0) = \int_D \log(r_1 / \lvert z \rvert) \, d\mu$. Với các $b$ khác, ta áp dụng công thức này cho $v \circ T$, trong đó $T$ là một ánh xạ song chỉnh hình từ $D$ lên chính nó thỏa mãn $T(0) = b$. Ở đây hàm $w \circ T$ ứng với $v \circ T$, và $\partial\bar\partial (v \circ T) = \lvert T' \rvert^2 \, (\partial\bar\partial v) \circ T$. Vậy $T$ chuyển độ đo của $v \circ T$ thành $\mu$.

*Một cận dưới cho w.* Gọi $C_1$ là một cận trên của mọi $\varphi_\varepsilon$ trên $\overline{D}$ với $\varepsilon < \varepsilon_0$. Hàm điều hòa $C_1 - w \ge 0$ có giá trị $C_1 - m(r_1) \le C_1 - M(r_1)$ tại 0. Theo bất đẳng thức Harnack (@thm:harm-harnack), hàm này không vượt quá $3 (C_1 - M(r_1))$ trên $\lvert b \rvert \le r_1 / 2$. Vậy $w \ge -C_2$ trên tập đó, với $C_2$ không phụ thuộc vào $\varepsilon$.

*Bất đẳng thức Jensen.* Cho $\lvert b \rvert \le r_1/2$ và $A = \mu(D)$. Nếu $A > 0$ thì $\mu / A$ là một độ đo xác suất. Theo @eq:otex-riesz và $\lvert r_1^2 - \bar b z \rvert \le 2 r_1^2$,
$$ e^{-v(b)} \le e^{C_2} \exp \int_D A \log \frac{2 r_1}{\lvert z - b \rvert} \, \frac{d\mu(z)}{A} \le e^{C_2} \int_D \Bigl( \frac{2 r_1}{\lvert z - b \rvert} \Bigr)^{a} \, \frac{d\mu(z)}{A} . $$
Trong bước cuối cùng, ta đã dùng $A < a$ và $\lvert z - b \rvert < 2 r_1$. Ta lấy tích phân theo $b$. Với mỗi $z$, đĩa $\lvert b \rvert \le r_1/2$ là tập con của $D(z, 2 r_1)$, và tọa độ cực quanh $z$ cho ta
$$ \int_{\lvert b \rvert \le r_1/2} e^{-\varphi_\varepsilon} \, d\lambda \le e^{C_2} \, (2 r_1)^a \, 2\pi \int_0^{2 r_1} \varrho^{1 - a} \, d\varrho = e^{C_2} \, \frac{8 \pi r_1^2}{2 - a} . $$
Với $A = 0$, đánh giá này cũng đúng, vì $e^{-v} \le e^{C_2}$. Khi $\varepsilon \to 0$, các hàm $e^{-\varphi_\varepsilon}$ tăng dần đến $e^{-\varphi}$, và @thm:mct-monotone cho ta cùng một cận đối với $\varphi$.
:::

::: proof prop:otex-skoda (phần 2)
Theo @lem:otex-means, có một đường thẳng $L$ đi qua 0 thỏa mãn $\nu(\varphi|_L, 0) < 2$. Sau một phép đổi tọa độ unita, $L$ là trục $z_1$. Theo @lem:otex-one, có một hình cầu nhỏ $B$ quanh 0 sao cho $e^{-\varphi}$ khả tích trên $B \cap L$. Như trong chứng minh của @cor:otex-point, nhưng bắt đầu với hàm 1 trên $B \cap L$, ta thác triển $n - 1$ lần. Ta được $F \in A^2(B, \varphi)$ thỏa mãn $F(0) = 1$. Vậy $e^{-\varphi}$ khả tích ở gần 0.
:::

Giữa 2 và $2n$, số Lelong không quyết định được tính khả tích.

::: example ex:otex-cusp (Điểm lùi)
Cho $\varphi = c \log \lvert f \rvert$ với $f = z^2 - w^3$ và $c > 0$. Ở đây $\nu(\varphi, 0) = 2c$. Đặt $\delta_s(z, w) = (s^3 z, s^2 w)$ với $0 < s < 1$. Khi đó $f \circ \delta_s = s^6 f$, và $\delta_s$ nhân các thể tích với $s^{10}$. Song đĩa $\Delta^2$, không kể gốc tọa độ, là hợp của các lớp vỏ $W_k = \delta_{2^{-k}}(W_0)$ với $W_0 = \Delta^2 \setminus \delta_{1/2}(\Delta^2)$. Vậy
$$ \int_{W_k} \lvert f \rvert^{-c} \, d\lambda = 2^{-k (10 - 6c)} \int_{W_0} \lvert f \rvert^{-c} \, d\lambda . $$ {#eq:otex-cusp}
Đạo hàm của $f$ khác 0 trên $\overline{W_0}$, nên ở gần một không điểm ta có thể lấy $f$ làm một tọa độ. Tích phân trên $W_0$ hữu hạn khi và chỉ khi $c < 2$. Tổng theo $k$ hữu hạn khi và chỉ khi $c < \frac53$. Do đó $\mathcal{I}(\varphi)_0 = \mathcal{O}_0$ khi và chỉ khi $c < \frac53$. Với $\frac53 \le c < 2$, thừa số $\lvert z \rvert^2$ hoặc $\lvert w \rvert^2$ đổi số $10$ trong số mũ thành $16$ hoặc $14$, và iđêan tại 0 là $\mathfrak{m}_0$. Nhiều sách dùng $\lvert f \rvert^{-2c}$, và khi đó con số này là $\frac56$. Các tích phân được vẽ trong @fig:otex-cusp.
:::

::: figure fig:otex-cusp {fig=n15-otex-cusp width=0.8}
Tích phân của $\lvert z^2 - w^3 \rvert^{-c}$ trên song đĩa bỏ đi tập $\delta_s(\Delta^2)$, $s = 2^{-k}$, chia cho tích phân trên $W_0$, theo số lớp vỏ $k$. Với $c = 1$, tích phân này bị chặn; với $c = \frac53$, tích phân tăng tuyến tính; và với $c = 1.8$, tích phân tăng theo hàm mũ.
:::

Trong ví dụ này, tập tất cả các $c > 0$ thỏa mãn $1 \in \mathcal{I}(c \log \lvert f \rvert)_0$ là tập mở. Demailly hỏi: với mỗi hàm đa điều hòa dưới $\psi$ và mỗi mầm $g$ tại $x$, tập tất cả các $c > 0$ thỏa mãn $g \in \mathcal{I}(c \psi)_x$ có mở hay không? Guan và Zhou đã chứng minh *tính mở mạnh* này [@guanzhou2015a]: với mỗi tập mở $\Omega$ và $\varphi \in \operatorname{PSH}(\Omega)$, ta có
$$ \mathcal{I}(\varphi) = \bigcup_{\varepsilon > 0} \mathcal{I}((1 + \varepsilon) \varphi) . $$ {#eq:otex-openness}
Hiep đã tìm ra một chứng minh ngắn từ định lý thác triển, bằng quy nạp theo $n$ [@hiep2014]. Trường hợp $n = 1$ được xét trong @exr:otex-openness.

::: check chk:otex-multiplier
1. Tìm $\mathcal{I}(\varphi)_0$ với $\varphi = 4 \log \lvert z_1 \rvert$ trên $\mathbb{C}^2$.
2. Nêu một hàm $\varphi$ trên $\mathbb{C}^2$ có $\nu(\varphi, 0) = 2$ sao cho $e^{-\varphi}$ khả tích ở gần 0, và một hàm như vậy sao cho $e^{-\varphi}$ không khả tích ở gần 0.
3. Chứng minh của @thm:otex-nadel dùng trọng $2(n + k) \log \lvert z - x \rvert$ ở đâu?
:::
