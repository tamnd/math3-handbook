---
title: Chứng minh
source: content/N5-complex-analysis/10-riemann-mapping/05-rmt-proof.md
source_hash: "cc44ebee"
translator: agent
reviewed_by: ""
---

Cho $U \ne \mathbb{C}$ là một miền đơn liên và $a \in U$. Chứng minh tìm ánh xạ cần tìm trong họ $\mathcal{S}_a$ của @eq:rmt-family: các ánh xạ chỉnh hình đơn ánh $g$ từ $U$ vào $\mathbb{D}$ với $g(a) = 0$. Nó lấy một phần tử có giá trị $|g'(a)|$ lớn nhất và chứng tỏ rằng phần tử đó là toàn ánh. Ý tưởng dùng bài toán cực trị là của Fejér và Riesz.

## Họ này khác rỗng

::: proposition prop:rmt-nonempty (Một ánh xạ đầu tiên)
Họ $\mathcal{S}_a$ khác rỗng.
:::

::: proof
Chọn $b \in \mathbb{C} \setminus U$. Hàm $z - b$ đơn ánh trên $U$ và không có không điểm ở đó. Theo @prop:rmt-square-root nó có một căn bậc hai đơn ánh $h$ trên $U$, và $h(U)$ không giao $-h(U)$. Tập $h(U)$ mở, nên nó chứa một đĩa $D(h(a), \rho)$ với $\rho > 0$. Khi đó $-h(U)$ chứa $D(-h(a), \rho)$, và $h(U)$ tránh đĩa này: $|h(z) + h(a)| \ge \rho$ với mọi $z \in U$. Vậy
$$ g_0(z) = \frac{\rho}{h(z) + h(a)} $$
chỉnh hình và đơn ánh trên $U$ với $|g_0| \le 1$. Nó không là hằng, nên $|g_0| < 1$ theo nguyên lý môđun cực đại. Ánh xạ $\varphi_{g_0(a)} \circ g_0$ thuộc $\mathcal{S}_a$, vì $\varphi_{g_0(a)}$ là một tự đẳng cấu của đĩa đưa $g_0(a)$ về $0$ (@prop:conf-phi).
:::

::: lean prop:rmt-nonempty
:::

## Một đạo hàm lớn nhất

::: proposition prop:rmt-extremal (Ánh xạ cực trị) {lean="none: rests on thm:rmt-injective-limit"}
Cho $M = \sup \{ |g'(a)| : g \in \mathcal{S}_a \}$. Khi đó $0 < M < \infty$, và có $f \in \mathcal{S}_a$ với $|f'(a)| = M$.
:::

::: proof
Theo @prop:rmt-nonempty họ có một phần tử, và đạo hàm của nó tại $a$ khác $0$ (@prop:argp-univalent-derivative), nên $M > 0$. Chọn $r > 0$ với $\bar D(a, r) \subseteq U$. Mỗi $g \in \mathcal{S}_a$ có $|g| < 1$, nên $|g'(a)| \le 1/r$ theo các đánh giá Cauchy (@thm:cif-estimates), và $M \le 1/r$.

Chọn $g_n \in \mathcal{S}_a$ với $|g_n'(a)| \to M$. Họ $\mathcal{S}_a$ bị chặn bởi $1$, nên theo định lý Montel (@thm:rmt-montel) một dãy con hội tụ đều địa phương tới một $f \in H(U)$ nào đó. Theo định lý Weierstrass, $f'(a)$ là giới hạn của các đạo hàm tại $a$ của dãy con, nên $|f'(a)| = M > 0$. Vậy $f$ không là hằng, và $f \in \mathcal{S}_a$ theo @thm:rmt-injective-limit.
:::

## Ánh xạ cực trị là toàn ánh

::: proposition prop:rmt-onto (Ánh xạ cực trị là toàn ánh) {lean="none: needs the square root trick of Koebe with a computation of the derivative; the proof is long"}
Cho $f \in \mathcal{S}_a$ với $|f'(a)| = M$. Khi đó $f(U) = \mathbb{D}$.
:::

::: proof
Giả sử có $c \in \mathbb{D}$ không phải là một giá trị của $f$. Khi đó $c \ne 0$, vì $f(a) = 0$. Hàm $\varphi_c \circ f$ đơn ánh trên $U$, nhận giá trị trong $\mathbb{D}$ và không có không điểm. Theo @prop:rmt-square-root nó có một căn bậc hai đơn ánh $s$, với $s(U) \subseteq \mathbb{D}$ vì $|s|^2 = |\varphi_c \circ f| < 1$. Đặt $w = s(a)$. Khi đó $w^2 = \varphi_c(f(a)) = \varphi_c(0) = -c$, và $g = \varphi_w \circ s$ thuộc $\mathcal{S}_a$.

Ta biểu diễn $f$ qua $g$. Vì $s = \varphi_{-w} \circ g$ và $f = \varphi_{-c} \circ s^2$, ta có $f = Q \circ g$ với
$$ Q(\zeta) = \varphi_{-c} \big( \varphi_{-w}(\zeta)^2 \big) . $$ {#eq:rmt-koebe-q}
Ánh xạ $Q$ đưa $\mathbb{D}$ vào $\mathbb{D}$, và $Q(0) = \varphi_{-c}(w^2) = \varphi_{-c}(-c) = 0$. Nó không đơn ánh, vì phép bình phương nhận cùng một giá trị tại $\pm \zeta \ne 0$, và $\varphi_{-w}$ là toàn ánh. Vậy $Q$ không phải là một phép quay, và bổ đề Schwarz (@thm:conf-schwarz-lemma) cho $|Q'(0)| < 1$. Đạo hàm cũng có thể được tính trực tiếp. Với @eq:conf-phi-derivative và $|w|^2 = |c|$,
$$ Q'(0) = \varphi_{-c}'(-c) \cdot 2 w \cdot \varphi_{-w}'(0) = \frac{2 w (1 - |w|^2)}{1 - |c|^2} = \frac{2 w}{1 + |c|} , \qquad |Q'(0)| = \frac{2 \sqrt{|c|}}{1 + |c|} < 1 . $$ {#eq:rmt-koebe-derivative}
Theo quy tắc dây chuyền $f'(a) = Q'(0) \, g'(a)$, nên $|g'(a)| = |f'(a)| / |Q'(0)| > M$. Điều này mâu thuẫn với định nghĩa của $M$, vì $g \in \mathcal{S}_a$.
:::

Ánh xạ $g$ trong chứng minh là *bước Koebe*: một căn bậc hai kẹp giữa hai tự đẳng cấu của đĩa. Nó làm tăng đạo hàm tại $a$ lên $\frac{1 + |c|}{2 \sqrt{|c|}}$ lần mỗi khi ảnh tránh điểm $c$. @fig:rmt-koebe-step cho thấy bước này với một miền tránh $c = 1/2$.

::: figure fig:rmt-koebe-step {fig=n5-rmt-koebe-step width=1}
Bước Koebe cho $W = \mathbb{D} \setminus [\frac12, 1)$, miền này tránh $c = \frac12$. (a) Miền $W$ và các đường tròn $|z| = 0.2$ và $0.4$. (b) Sau $\varphi_c$ và căn bậc hai với acgumen trong $(0, \pi)$: nửa đĩa trên, với $w = \sqrt{-c} = i/\sqrt 2$. (c) Sau $\varphi_w$: một miền trong $\mathbb{D}$ chứa $0$. Đạo hàm tại $0$ của hợp thành là $\frac{1 + c}{2 \sqrt c} \approx 1.061$.
:::

## Kết thúc chứng minh

::: proof (Chứng minh @thm:rmt-riemann-mapping)
Theo @prop:rmt-extremal có $f \in \mathcal{S}_a$ với $|f'(a)| = M$, và $f$ là toàn ánh theo @prop:rmt-onto. Vậy $f$ là một ánh xạ chỉnh hình song ánh từ $U$ lên $\mathbb{D}$, và $f' \ne 0$ theo @prop:argp-univalent-derivative, nên $f$ là một ánh xạ bảo giác. Viết $f'(a) = M e^{i\theta}$. Khi đó $e^{-i\theta} f$ là một ánh xạ bảo giác lên $\mathbb{D}$ đưa $a$ về $0$ và có đạo hàm $M > 0$ tại $a$. Nó duy nhất theo @thm:rmt-uniqueness.
:::

Chứng minh cho thấy nhiều hơn thế. Ánh xạ Riemann $f$ có giá trị $|g'(a)|$ lớn nhất trong mọi $g \in \mathcal{S}_a$, và nó là phần tử duy nhất của $\mathcal{S}_a$ với $g'(a) = M$. Thực ra nó là cực trị trong mọi ánh xạ chỉnh hình $g$ từ $U$ vào $\mathbb{D}$ với $g(a) = 0$, đơn ánh hay không: $g \circ f^{-1}$ ánh xạ $\mathbb{D}$ vào $\mathbb{D}$ và giữ cố định $0$, nên $|g'(a)| \le f'(a)$ theo bổ đề Schwarz.

Chứng minh chỉ dùng tính đơn liên thông qua căn bậc hai: trong @prop:rmt-nonempty và trong @prop:rmt-onto. Vậy nó chứng minh nhiều hơn điều nó phát biểu. Mọi miền $U \ne \mathbb{C}$ trên đó mỗi hàm chỉnh hình không có không điểm đều có căn bậc hai thì tương đương bảo giác với $\mathbb{D}$. Mục tiếp theo dùng điều này.

::: check chk:rmt-proof
Trong chứng minh của @prop:rmt-onto cho $c = 0.36$. Ánh xạ $g$ làm tăng đạo hàm tại $a$ lên bao nhiêu lần?
:::
