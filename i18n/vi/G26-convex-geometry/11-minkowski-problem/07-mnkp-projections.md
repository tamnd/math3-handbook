---
title: "Vật thể hình chiếu và định lý Alexandrov"
source: content/G26-convex-geometry/11-minkowski-problem/07-mnkp-projections.md
source_hash: "d22c13c0"
translator: agent
reviewed_by: ""
---

## Vật thể hình chiếu

Đặt một vật thể lồi $K$ dưới ánh sáng của một ngọn đèn ở xa theo hướng $u$. Bóng của nó trên một bức tường vuông góc với $u$ là một ảnh tịnh tiến của $K | u^\perp$. Theo @eq:mnkp-shadow, diện tích của bóng là
$$ |K | u^\perp|_{n-1} = \frac12 \int_{S^{n-1}} |\langle u, v \rangle| \, dS_K(v) = \frac12 \, C S_K(u) , $$
một nửa biến đổi cosin của $S_K$. Diện tích của tất cả các bóng tạo nên một vật thể.

::: proposition prop:mnkp-projection-body (Vật thể hình chiếu) {lean="none: Mathlib không có độ đo diện tích mặt và không có zonoid"}
Cho $n \ge 2$ và cho $K$ là một vật thể lồi trong $\mathbb{R}^n$.

1. Có đúng một vật thể lồi $\Pi K$ thỏa mãn $h_{\Pi K}(x) = \frac12 \int |\langle x, v \rangle| \, dS_K(v)$ với mọi $x$. Vậy $h_{\Pi K}(u) = |K | u^\perp|_{n-1}$ với các vectơ đơn vị $u$.
2. Vật thể $\Pi K$ là một zonoid có tâm $0$, và độ đo của nó trong @eq:mnkp-zonoid là $\frac12 (S_K)_e$.
3. Ta có $\Pi(K + x) = \Pi K$, $\Pi(\lambda K) = \lambda^{n-1} \Pi K$ với $\lambda \ge 0$, và $\Pi(gK) = g \Pi K$ với mỗi ánh xạ trực giao $g$.
4. Vật thể $\Pi K$ có điểm trong khi và chỉ khi $K$ có điểm trong.
:::

Ta gọi $\Pi K$ là **vật thể hình chiếu** của $K$.

::: proof
Hàm $x \mapsto \frac12 \int |\langle x, v \rangle| \, dS_K(v)$ thuần nhất dương, và nó dưới cộng tính vì $|\langle x + y, v \rangle| \le |\langle x, v \rangle| + |\langle y, v \rangle|$. Theo @thm:cbod-support, nó là hàm tựa của đúng một vật thể lồi. Vì $|\langle x, v \rangle|$ chẵn theo $v$, hàm này là $C\rho$ với $\rho = \frac12 (S_K)_e$, và @thm:mnkp-zonoid với $c = 0$ cho phần 2. Phần 3 suy ra từ phần 4 của @prop:mnkp-area-measure; chẳng hạn $\int |\langle x, v \rangle| \, dS_{gK}(v) = \int |\langle x, g v \rangle| \, dS_K(v) = \int |\langle g^{-1} x, v \rangle| \, dS_K(v)$, và $h_{\Pi K}(g^{-1} x) = h_{g \Pi K}(x)$. Nếu $K$ có điểm trong, thì $h_{\Pi K} > 0$ trên mặt cầu, như trong chứng minh phần 5 của @prop:mnkp-area-measure. Một hàm liên tục dương trên mặt cầu có giá trị nhỏ nhất $r$ dương, và khi đó $rB \subseteq \Pi K$. Nếu $K$ không có điểm trong, thì $S_K$ tập trung trên một $v^\perp$ nào đó theo phần 7 của @prop:mnkp-area-measure, nên $h_{\Pi K}(v) = h_{\Pi K}(-v) = 0$ và $\Pi K \subseteq v^\perp$.
:::

::: example ex:mnkp-projection-bodies (Ba vật thể hình chiếu)
*Hình lập phương.* Hình lập phương $C = [0, 1]^3$ có $S_C = \sum_i (\delta_{e_i} + \delta_{-e_i})$, nên $h_{\Pi C}(x) = |x_1| + |x_2| + |x_3|$ và $\Pi C = [-1, 1]^3$. Quả vậy, mỗi bóng của hình lập phương đơn vị theo một trục tọa độ là một hình vuông đơn vị, và $h_{\Pi C}(e_1) = 1$.

*Khối bát diện đều.* Độ đo của $O = \operatorname{conv}\{\pm e_i\}$ có khối lượng $\frac{\sqrt3}{2}$ tại mỗi pháp tuyến trong tám pháp tuyến $\varepsilon / \sqrt3$. Vậy
$$ h_{\Pi O}(x) = \frac12 \sum_{\varepsilon} \frac{\sqrt3}{2} \cdot \frac{|\langle x, \varepsilon \rangle|}{\sqrt3} = \sum_{\varepsilon_1 = 1} \Big| \Big\langle x, \frac{\varepsilon}{2} \Big\rangle \Big| , $$
và $\Pi O = \sum_{\varepsilon_1 = 1} [-\varepsilon/2, \varepsilon/2]$ là một zonotope sinh bởi bốn đoạn thẳng, một khối mười hai mặt hình thoi. Mỗi bộ ba trong bốn vectơ $\varepsilon$ này cho $|\det| = 4$, nên $\operatorname{vol}(\Pi O) = 4 \cdot 4 = 16$ theo @thm:mixv-zonotope.

*Tứ diện đều.* Cho $T$ có các đỉnh $w_1 = (1, 1, 1)$, $w_2 = (1, -1, -1)$, $w_3 = (-1, 1, -1)$ và $w_4 = (-1, -1, 1)$. Các cạnh của nó có độ dài $2\sqrt2$, các mặt tối đa có diện tích $2\sqrt3$, và thể tích của nó là $\frac83$. Mặt tối đa đối diện với $w_i$ có pháp tuyến ngoài $-w_i / \sqrt3$. Vậy $h_{\Pi T}(x) = \sum_i |\langle x, w_i \rangle|$ và $\Pi T = \sum_i [-w_i, w_i] = 2 \Pi O$, với thể tích $128$. @fig:mnkp-projection vẽ ba vật thể này bên trong các vật thể hình chiếu của chúng.
:::

::: figure fig:mnkp-projection {fig=g26-mnkp-projection width=0.95}
(a) Hình lập phương $C = [0, 1]^3$ và vật thể hình chiếu $[-1, 1]^3$ của nó. (b) Khối bát diện đều $O$ và vật thể hình chiếu của nó, khối mười hai mặt hình thoi $\sum_{\varepsilon_1 = 1} [-\varepsilon/2, \varepsilon/2]$. (c) Tứ diện đều $T$; vật thể hình chiếu của nó là $2 \Pi O$, và (c) được vẽ với tỉ lệ bằng một nửa tỉ lệ của (b).
:::

## Định lý hình chiếu của Alexandrov

::: theorem thm:mnkp-alexandrov (Định lý hình chiếu của Alexandrov) {lean="none: Mathlib không có độ đo diện tích mặt"}
Cho $n \ge 2$, và cho $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^n$ có điểm trong và có tâm đối xứng. Nếu $|K | u^\perp|_{n-1} = |L | u^\perp|_{n-1}$ với mọi vectơ đơn vị $u$, thì $L$ là một ảnh tịnh tiến của $K$.
:::

Ta gọi kết quả này là **định lý hình chiếu của Alexandrov**.

::: proof
Tịnh tiến $K$ và $L$ sao cho tâm của chúng nằm tại $0$; việc này không làm thay đổi diện tích các bóng, cũng không làm thay đổi các độ đo (@prop:mnkp-area-measure). Khi đó $S_K$ và $S_L$ chẵn theo @cor:mnkp-symmetry. Giả thiết nói rằng $C S_K = C S_L$ trên mặt cầu, nên @thm:mnkp-cosine cho $S_K = S_L$. Theo @thm:mnkp-uniqueness, $L$ là một ảnh tịnh tiến của $K$.
:::

Cùng chứng minh này cho nhiều hơn: với các vật thể có điểm trong, $\Pi K = \Pi L$ khi và chỉ khi $S_K$ và $S_L$ có cùng phần chẵn. Không có tính đối xứng thì định lý sai, và dễ tìm được các ví dụ.

- Trong mặt phẳng, bóng của $K$ trên đường thẳng $u^\perp$ có độ dài bằng bề rộng của $K$ theo hướng vuông góc với $u$. Vậy hai vật thể có cùng bề rộng không đổi, một tam giác Reuleaux và một hình tròn, có các bóng như nhau (@fig:mnkp-shadow). Một tam giác $T$ và hình lục giác $\frac12 (T - T)$ cũng có cùng các bề rộng, nên có cùng các bóng.
- Trong không gian, tứ diện đều của @ex:mnkp-projection-bodies có $(S_T)_e = \sqrt3 \sum_\varepsilon \delta_{\varepsilon / \sqrt3} = 2 S_O = S_{\sqrt2 O}$. Vậy $T$ và $\sqrt2 \, O$ có cùng vật thể hình chiếu, nhưng $\operatorname{vol}(T) = \frac83$ còn $\operatorname{vol}(\sqrt2 O) = \frac{8\sqrt2}{3}$.
- Với các vật thể dẹt, định lý sai ngay cả khi có tính đối xứng: một hình vuông cạnh $\sqrt\pi$ và một hình tròn bán kính $1$ trong mặt phẳng $x_3 = 0$ của $\mathbb{R}^3$ có cùng độ đo, nên các bóng của chúng có cùng diện tích.

::: figure fig:mnkp-shadow {fig=g26-mnkp-shadow width=0.85}
Một tam giác Reuleaux và một hình tròn có cùng bề rộng $w$. Theo mỗi hướng, bóng của chúng trên một đường thẳng có độ dài $w$, nên các bóng không phân biệt được hai vật thể. Định lý Alexandrov cần một tâm đối xứng, và tam giác Reuleaux không có tâm đối xứng nào.
:::

## Thể tích của vật thể hình chiếu

Theo @exr:mnkp-ellipsoids, $\operatorname{vol}(\Pi(AK)) = |\det A|^{n-1} \operatorname{vol}(\Pi K)$ với mỗi ánh xạ tuyến tính khả nghịch $A$. Vậy tỉ số $\operatorname{vol}(\Pi K) / \operatorname{vol}(K)^{n-1}$ không đổi qua các ánh xạ afin. Trong $\mathbb{R}^3$, nó bằng $8$ với hình lập phương, $16 / (4/3)^2 = 9$ với khối bát diện đều và $128 / (8/3)^2 = 18$ với khối tứ diện. Mỗi bóng của hình cầu là một hình cầu có số chiều $n - 1$, nên $\Pi B = \kappa_{n-1} B$, và tỉ số của hình cầu là $\kappa_{n-1}^n \kappa_n^{2-n}$, bằng $3\pi^2/4 \approx 7.4022$ trong $\mathbb{R}^3$. Petty nêu giả thuyết rằng trong mọi vật thể có điểm trong, các ellipsoid cho tỉ số nhỏ nhất [@petty1972], theo tường thuật của [@openai2026petty, Section 1]. Trong mặt phẳng, $\Pi K$ là $K - K$ sau một phép quay một phần tư vòng (@exr:mnkp-plane-projection), và tỉ số là $\operatorname{area}(K - K) / \operatorname{area}(K)$. Theo bất đẳng thức Brunn-Minkowski, tỉ số này không nhỏ hơn $4$, và dấu bằng xảy ra khi và chỉ khi vật thể đối xứng (@thm:brmk-compact, @thm:brmk-equality). Vậy giả thuyết này là một câu hỏi cho $n \ge 3$. Một bản thảo của OpenAI ngày 24 tháng 9 năm 2026 tuyên bố có chứng minh cho mọi số chiều $n \ge 4$ [@openai2026petty]. Mục 1 của bản thảo này cho biết rằng một bản thảo của Chen, Feng, Li, Xi và Xu ngày 7 tháng 8 năm 2026 tuyên bố đã giải được trường hợp $n = 3$. Chúng tôi chưa kiểm tra chứng minh nào trong hai chứng minh này. Kho mã của bản thảo còn nêu một chứng minh hình thức trong Lean, và chúng tôi chưa chạy nó. Trong cuốn sách này, phát biểu trên vẫn là một giả thuyết.

::: check chk:mnkp-projections

1. Tìm $\Pi K$ cho hộp $[0, a] \times [0, b] \times [0, c]$.
2. Cho $K$ là hình tròn bán kính $1$ trong mặt phẳng $x_3 = 0$ của $\mathbb{R}^3$. Tìm $h_{\Pi K}$ và mô tả $\Pi K$.
3. Vì sao vật thể hình chiếu của mọi vật thể đều là một vật thể đối xứng tâm?
:::
