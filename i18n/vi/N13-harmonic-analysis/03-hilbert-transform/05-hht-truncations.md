---
title: "Các phép cắt và giá trị tại một điểm"
source: content/N13-harmonic-analysis/03-hilbert-transform/05-hht-truncations.md
source_hash: "4019f14c"
translator: agent
reviewed_by: ""
---

Cho tới lúc này $Hf$ là một giới hạn theo chuẩn hoặc theo độ đo. Với hầu khắp $x$, $Hf(x)$ có phải cũng là giới hạn của các tích phân không? Ta bỏ đi phần của tích phân với $|x - y| \le \varepsilon$. Với khối $f = 1_{[0,1]}$, phần này bằng $0$ do tính đối xứng nếu khoảng cách từ $x$ tới $0$ và $1$ lớn hơn $\varepsilon$, và ta được đúng $Hf(x)$. Với $|x| < \varepsilon < \frac12$ ta được $\frac1\pi \log \frac{\varepsilon}{1 - x}$, nên cực điểm tại $0$ trở thành một đoạn gần như phẳng (@fig:hht-truncation).

::: definition def:hht-truncation (Tích phân kỳ dị bị cắt)
Cho $K$ là một hàm đo được trên $\mathbb{R}^n \setminus \{0\}$ với $|K(x)| \le A |x|^{-n}$, cho $\varepsilon > 0$, và cho $f \in L^p(\mathbb{R}^n)$ với $1 \le p < \infty$. **Tích phân kỳ dị bị cắt** của $f$ với nhân $K$ là
$$ T_\varepsilon f(x) = \int_{|x - y| > \varepsilon} K(x - y) f(y) \, dy \qquad (x \in \mathbb{R}^n) . $$ {#eq:hht-truncation}
Với $K(x) = \frac{1}{\pi x}$ trên đường thẳng ta viết $H_\varepsilon f$. **Biến đổi Hilbert cực đại** của $f$ là $H^* f(x) = \sup_{\varepsilon > 0} |H_\varepsilon f(x)|$.
:::

::: lean def:hht-truncation
:::

Hàm $|x|^{-n} 1_{\{|x| > \varepsilon\}}$ thuộc $L^{p'}$ với mỗi $p' > 1$, kể cả với $p' = \infty$. Vậy theo bất đẳng thức Hölder tích phân hội tụ tuyệt đối với mọi $x$. Nó là một hàm liên tục của $x$, vì phép tịnh tiến liên tục trong $L^p$ (@prop:lsp-translation). Vậy $H^* f$ là một cận trên đúng của các hàm liên tục, và các tập $\{ H^* f > \alpha \}$ là tập mở. Phép cắt của @prop:plch-principal-value còn bỏ đi cả phần $|x - y| \ge \frac1\varepsilon$.

::: figure fig:hht-truncation {fig=n13-hht-truncation width=0.8}
Các biến đổi bị cắt $H_\varepsilon f$ của khối $f = 1_{[0,1]}$ gần bước nhảy của nó tại $0$, với $\varepsilon = 0.2, 0.05, 0.01$. Mỗi hàm bằng $Hf$ (nét mảnh) tại những điểm có $|x| > \varepsilon$. Tại $x = 0$ các giá trị là $\frac1\pi \log \varepsilon = -0.512, -0.954, -1.466$.
:::

## Bất đẳng thức Cotlar

Một cận cho mỗi $H_\varepsilon$ là không đủ cho cận trên đúng theo mọi $\varepsilon$. Bất đẳng thức Cotlar kiểm soát cận trên đúng này bằng hàm cực đại $M$ của N6 (các khoảng có tâm), áp dụng cho $f$ và cho $Hf$.

::: theorem thm:hht-cotlar (Bất đẳng thức Cotlar) {lean="none: Mathlib has no Hilbert transform"}
Cho $f \in L^p(\mathbb{R})$ với $1 \le p < \infty$. Khi đó với mọi $x \in \mathbb{R}$
$$ H^* f(x) \le 3 \, \big( M(|Hf|^{1/2})(x) \big)^2 + 220 \, Mf(x) . $$ {#eq:hht-cotlar}
Nói riêng, $H^* f \le C ( M(Hf) + Mf )$ với $C = 220$.
:::

Ta so sánh $H_\varepsilon f(x)$ với biến đổi của phần xa của $f$ tại các điểm $z$ gần $x$. Phần xa có biến đổi trơn gần $x$, nên hiệu nhỏ. Với phần gần ta dùng cận yếu. Nó kiểm soát trung bình của căn bậc hai.

::: proof
Cố định $x$ và $\varepsilon$, và giả sử $Mf(x) < \infty$. Cho $f_1 = f$ trên $[x - \varepsilon, x + \varepsilon]$ và $f_1 = 0$ ở những chỗ khác, và đặt $f_2 = f - f_1$. Khi đó $f_1 \in L^1 \cap L^p$ với $\lVert f_1 \rVert_1 \le 2 \varepsilon Mf(x)$, và
$$ H_\varepsilon f(x) = \frac1\pi \int \frac{f_2(y)}{x - y} \, dy . $$

*Phần xa.* Đặt $J = (x - \frac\varepsilon2, x + \frac\varepsilon2)$. Với hầu khắp $z \in J$ giá trị $H f_2(z)$ là tích phân này với $z$ thay cho $x$, theo @lem:hht-away và phần 2 của @thm:hht-kolmogorov. Với $|x - y| > \varepsilon$ ta có $|z - y| \ge \frac12 |x - y|$, nên
$$ \Big| \frac{1}{x - y} - \frac{1}{z - y} \Big| = \frac{|z - x|}{|x - y| \, |z - y|} \le \frac{\varepsilon}{|x - y|^2} . $$
Hàm $\psi(y) = \min(\frac1\varepsilon, \frac{\varepsilon}{y^2})$ giảm theo $|y|$, và $\int \psi = 4$. Vậy @thm:hmx-majorant cho
$$ |H_\varepsilon f(x) - H f_2(z)| \le \frac1\pi \int \psi(x - y) |f(y)| \, dy \le \frac4\pi Mf(x) . $$

*Trung bình trên $J$.* Vì $H f_2 = Hf - H f_1$, với hầu khắp $z \in J$
$$ |H_\varepsilon f(x)|^{1/2} \le |Hf(z)|^{1/2} + |H f_1(z)|^{1/2} + \big( \tfrac4\pi Mf(x) \big)^{1/2} . $$
Ta lấy trung bình theo $z \in J$. Số hạng thứ nhất cho nhiều nhất là $M(|Hf|^{1/2})(x)$. Với số hạng thứ hai ta dùng @prop:hmx-kolmogorov với các số mũ $1$ và $\frac12$ trên tập $J$ có độ đo $\varepsilon$, và @eq:hht-weak:
$$ \frac1\varepsilon \int_J |H f_1|^{1/2} \, dz \le \frac1\varepsilon \cdot 2 \varepsilon^{1/2} \big( 9 \lVert f_1 \rVert_1 \big)^{1/2} \le 2 \big( 18 \, Mf(x) \big)^{1/2} . $$
Bây giờ $(a + b + c)^2 \le 3 (a^2 + b^2 + c^2)$ cho @eq:hht-cotlar, vì $3 \big( 72 + \frac4\pi \big) < 220$. Khẳng định cuối suy ra từ $(M(|g|^{1/2}))^2 \le Mg$, là bất đẳng thức Cauchy-Schwarz cho các trung bình.
:::

::: corollary cor:hht-pointwise (Các cận cực đại và giá trị tại một điểm) {lean="none: Mathlib has no Hilbert transform"}
1. Với $1 < p < \infty$ có $C_p$ sao cho $\lVert H^* f \rVert_p \le C_p \lVert f \rVert_p$ với mọi $f \in L^p(\mathbb{R})$. Có $C_1$ sao cho $|\{ H^* f > \alpha \}| \le \frac{C_1}{\alpha} \lVert f \rVert_1$ với mọi $f \in L^1(\mathbb{R})$ và mọi $\alpha > 0$.
2. Với $f \in L^p(\mathbb{R})$ và $1 \le p < \infty$
$$ Hf(x) = \lim_{\varepsilon \to 0} \frac1\pi \int_{|x - y| > \varepsilon} \frac{f(y)}{x - y} \, dy \qquad \text{với hầu khắp } x . $$ {#eq:hht-pointwise}
Với $p > 1$ ta còn có $\lVert H_\varepsilon f - Hf \rVert_p \to 0$.
:::

::: proof
*Phần 1.* Với $p > 1$ ta dùng @prop:ldiff-maximal-lp cho $f$ và cho $Hf$, và dùng @thm:hht-riesz. Cho $p = 1$, và đặt $h = |Hf|^{1/2}$ và $G = 9 \lVert f \rVert_1$. Khi đó $|\{ h > t \}| \le G t^{-2}$ với $t > 0$. Với $\beta > 0$ cho $h_\beta = h$ tại những điểm có $h > \frac\beta2$ và $h_\beta = 0$ ở những chỗ khác. Theo @eq:hmx-power
$$ \int h_\beta \, dx = \tfrac\beta2 \, |\{ h > \tfrac\beta2 \}| + \int_{\beta/2}^\infty |\{ h > t \}| \, dt \le \frac{4G}{\beta} . $$
Vì $h \le \frac\beta2 + h_\beta$, điều kiện $Mh > \beta$ kéo theo $M h_\beta > \frac\beta2$. Theo @thm:ldiff-maximal-inequality, $|\{ Mh > \beta \}| \le \frac{6}{\beta} \cdot \frac{4G}{\beta}$. Vậy $(Mh)^2$ thỏa mãn một cận yếu với hằng số $24 G$, và $Mf$ thỏa mãn một cận yếu với $3 \lVert f \rVert_1$. Theo @eq:hht-cotlar, $H^* f$ cũng thỏa mãn một cận yếu.

*Phần 2.* Cho $s$ khả vi liên tục với giá compact. Khi đó $H_\varepsilon s(x) \to Hs(x)$ với hầu khắp $x$, theo @prop:plch-principal-value, vì với $\varepsilon$ nhỏ phép cắt thứ hai không có tác dụng gì tại $x$. Các hàm như vậy trù mật trong $L^p$ theo @prop:lsp-mollify và @thm:lsp-dense. Với $f \in L^p$ đặt $\Lambda f(x) = \limsup_{\varepsilon \to 0} |H_\varepsilon f(x) - Hf(x)|$. Khi đó
$$ \Lambda f = \Lambda (f - s) \le H^*(f - s) + |H(f - s)| \qquad \text{hầu khắp nơi.} $$
Theo phần 1 và bất đẳng thức Markov, hoặc theo @eq:hht-weak, tập mà trên đó vế phải lớn hơn $\alpha$ có độ đo không quá $C \alpha^{-p} \lVert f - s \rVert_p^p$. Ta có thể làm cho số này nhỏ tùy ý. Vậy $\Lambda f = 0$ hầu khắp nơi. Với $p > 1$ các hàm $|H_\varepsilon f - Hf|$ có hàm trội $H^* f + |Hf|$ trong $L^p$, và sự hội tụ bị trội cho khẳng định cuối.
:::

::: pitfall
Ở đây ký hiệu $H^*$ không chỉ toán tử liên hợp của $H$. Theo @eq:hht-transpose toán tử liên hợp là $-H$.
:::

::: check chk:hht-truncations
1. Tìm $H_\varepsilon 1_{[0,1]}(\frac12)$ với mỗi $\varepsilon > 0$.
2. Chứng minh của @thm:hht-cotlar dùng cận yếu ở đâu, và vì sao không dùng cận trên $L^p$?
3. Cho $f$ là hàm của @eq:hht-not-integrable. Hai dạng của @thm:hht-cotlar nói gì về $H^* f$?
:::
