---
title: "Các giá trị hầu khắp nơi"
source: content/N13-harmonic-analysis/04-singular-integrals/07-hcz-truncations.md
source_hash: "a56bfbb4"
translator: agent
reviewed_by: ""
---

Với $f \in L^p$ toán tử $T$ của @thm:hcz-main là một giới hạn trong $L^p$. Ta muốn có giới hạn tại hầu khắp mọi điểm, và để làm điều này ta cần một cận cho mọi tích phân bị cắt cùng một lúc. Cho $T$ là một toán tử Calderón-Zygmund với nhân $K$. Với $f \in L^p(\mathbb{R}^n)$, $1 \le p < \infty$, và mỗi $x$ cho
$$ T_\varepsilon f(x) = \int_{|x - y| > \varepsilon} K(x, y) f(y) \, dy , \qquad T^* f(x) = \sup_{\varepsilon > 0} |T_\varepsilon f(x)| . $$ {#eq:hcz-maximal-truncation}
Tích phân hội tụ tuyệt đối, như trong Mục 4.4. Với $x$ cố định nó liên tục phải theo $\varepsilon$, nên cận trên đúng lấy trên các $\varepsilon$ hữu tỉ vẫn là giá trị đó, và $T^* f$ là một hàm Borel.

::: pitfall
Trong mục này $T^*$ là tích phân bị cắt cực đại. Nó không phải là toán tử liên hợp của $T$. Nó không tuyến tính, nhưng nó dưới tuyến tính.
:::

Với biến đổi Hilbert, Chương 3 chứng minh bất đẳng thức Cotlar $H^* f \le C (M(Hf) + Mf)$ (@thm:hht-cotlar). Ở đó nó suy ra từ một dạng với lũy thừa $\frac12$, và ở đây ta cho phép mỗi lũy thừa $r < 1$. Với lũy thừa, bất đẳng thức còn có ích cả khi $f \in L^1$, lúc đó $M(Tf)$ có thể bằng vô hạn ở mọi nơi.

::: theorem thm:hcz-cotlar (Bất đẳng thức Cotlar) {lean="none: new; the Carleson project proves a form of it, but Mathlib does not"}
Cho $T$ là một toán tử Calderón-Zygmund với các hằng số $A$ và $\delta$.

1. Cho $0 < r < 1$. Có một hằng số $C$ chỉ phụ thuộc vào $n$, $\delta$ và $r$ sao cho với $f \in L^p(\mathbb{R}^n)$, $1 \le p < \infty$, và mọi $x$
$$ T^* f(x) \le C \Big( \big( M(|Tf|^r)(x) \big)^{1/r} + A \, Mf(x) \Big) . $$ {#eq:hcz-cotlar}
2. Có một hằng số $C$ chỉ phụ thuộc vào $n$ và $\delta$ với
$$ \lVert T^* f \rVert_p \le C A \max(p, p') \lVert f \rVert_p \quad (1 < p < \infty) , \qquad |\{T^* f > \alpha\}| \le \frac{C A}{\alpha} \lVert f \rVert_1 . $$ {#eq:hcz-maximal-bounds}
:::

Ý tưởng là so sánh $T_\varepsilon f(x)$ với $Tf$ tại các điểm $w$ gần $x$. Cho $f_2$ là phần của $f$ nằm ngoài $B_\varepsilon(x)$. Khi đó $T_\varepsilon f(x)$ là tích phân cho $Tf_2$ tại điểm $x$, và nhờ tính trơn của $K$ nó gần như là $Tf_2(w)$. Phần của $f$ ở gần $x$ được kiểm soát bằng trung bình của nó.

::: proof
*Phần 1.* Cho $f_1 = f$ trên $\{|x - y| \le \varepsilon\}$, $f_1 = 0$ ở nơi khác, và $f_2 = f - f_1$. Cho $B = B_{\varepsilon/2}(x)$. Theo @prop:hcz-kernel-formula hầu khắp $w \in B$ thỏa mãn $Tf_2(w) = \int K(w, y) f_2(y) \, dy$. Với $|x - y| > \varepsilon$ ta có $|x - y| > 2|x - w|$, nên điều kiện 3 của @def:hcz-kernel cho
$$ |T_\varepsilon f(x) - Tf_2(w)| \le A \Big( \frac\varepsilon2 \Big)^\delta \int_{|x - y| > \varepsilon} \frac{|f(y)|}{|x - y|^{n + \delta}} \, dy \le \frac{2^n \omega_n}{2^\delta - 1} \, A \, Mf(x) . $$
Ở bước cuối ta cắt miền thành các lớp vỏ $2^k \varepsilon < |x - y| \le 2^{k+1} \varepsilon$. Trên một lớp vỏ như vậy tích phân không quá $(2^k \varepsilon)^{-n-\delta} \, \omega_n (2^{k+1} \varepsilon)^n \, Mf(x)$. Hàm $f_1$ thuộc $L^1 \cap L^p$, và cả hai thác triển của $T$ trùng nhau ở đó, như ta đã thấy sau @thm:hcz-weak. Vì $Tf_2 = Tf - Tf_1$, với hầu khắp $w \in B$ ta được
$$ |T_\varepsilon f(x)| \le |Tf(w)| + |Tf_1(w)| + C A \, Mf(x) . $$
Lấy lũy thừa $r$, vốn dưới cộng tính với $r < 1$, và lấy trung bình trên $w \in B$. Số hạng thứ nhất cho không quá $M(|Tf|^r)(x)$. Số hạng thứ hai bị chặn bởi @prop:hmx-kolmogorov và cận yếu cho $f_1 \in L^1$:
$$ \frac{1}{|B|} \int_B |Tf_1|^r \, dw \le \frac{1}{1 - r} \Big( \frac{C A}{|B|} \lVert f_1 \rVert_1 \Big)^r \le \frac{1}{1 - r} \big( 2^n C A \, Mf(x) \big)^r . $$
Bây giờ lấy lũy thừa $\frac1r$. Hằng số không phụ thuộc vào $\varepsilon$.

*Phần 2.* Cho $r = \frac12$ và $h = |Tf|^{1/2}$. Với $p > 1$ bất đẳng thức cực đại trên $L^{2p}$ (@ex:hip-maximal) có một hằng số chỉ phụ thuộc vào $n$, vì $2p \ge 2$. Vậy $\lVert (Mh)^2 \rVert_p = \lVert Mh \rVert_{2p}^2 \le C_n \lVert h \rVert_{2p}^2 = C_n \lVert Tf \rVert_p$. Cùng với @eq:hcz-weak-lp và $\lVert Mf \rVert_p \le C_n p' \lVert f \rVert_p$ điều này cho cận thứ nhất.

Cho $p = 1$ và $N = C A \lVert f \rVert_1$, nên $|\{h > t\}| \le N t^{-2}$ theo cận yếu. Vì $h \le h 1_{\{h > t\}} + t$, @thm:ldiff-maximal-inequality cho
$$ |\{Mh > 2t\}| \le \frac{3^n}{t} \int_{\{h > t\}} h \, dx = \frac{3^n}{t} \Big( t \, |\{h > t\}| + \int_t^\infty |\{h > s\}| \, ds \Big) \le \frac{2 \cdot 3^n N}{t^2} . $$
Vậy $(Mh)^2$ thỏa mãn một cận yếu với hằng số $8 \cdot 3^n N$, và $Mf$ cũng vậy với $3^n \lVert f \rVert_1$. Bây giờ @eq:hcz-cotlar cho cận thứ hai.
:::

Với $1 < p < \infty$, bất đẳng thức Hölder đưa @eq:hcz-cotlar với $r = \frac12$ về $T^* f \le C (M(Tf) + A \, Mf)$, dạng của Chương 3.

::: corollary cor:hcz-pointwise (Tích phân kỳ dị hầu khắp nơi) {lean="none: new; Mathlib has no singular integrals"}
Cho $K(x - y)$ là một nhân Calderón-Zygmund, cho $K$ thỏa mãn @eq:hcz-cancel, và giả sử $\int_{\varepsilon < |x| < 1} K \, dx$ có giới hạn khi $\varepsilon \to 0$. Cho $f \in L^p(\mathbb{R}^n)$ với $1 \le p < \infty$. Khi đó $T_\varepsilon f(x) \to Tf(x)$ với hầu khắp $x$.
:::

::: proof
Theo @thm:hcz-main $T$ là một toán tử Calderón-Zygmund, và các tích phân bị cắt của hai mục là như nhau. Cho $\Lambda f(x)$ là giới hạn trên của $|T_\varepsilon f(x) - Tf(x)|$ khi $\varepsilon \to 0$. Với $h \in C^1(\mathbb{R}^n)$ có giá compact, $\Lambda h = 0$ hầu khắp nơi theo phần 3 của @thm:hcz-main. Vậy $\Lambda f \le T^*(f - h) + |T(f - h)|$ hầu khắp nơi. Theo @eq:hcz-maximal-bounds, @eq:hcz-main và bất đẳng thức Markov
$$ |\{\Lambda f > 2\alpha\}| \le \Big( \frac{C}{\alpha} \lVert f - h \rVert_p \Big)^p , $$
ở đó $C$ không phụ thuộc vào $h$. Các $h$ như vậy trù mật trong $L^p$, nên $\{\Lambda f > 2\alpha\}$ là một tập có độ đo không với mỗi $\alpha > 0$.
:::

Vậy với một phép biến đổi Riesz, giới hạn trong @eq:hcz-riesz-transform tồn tại với hầu khắp $x$, cả khi $f \in L^1$. Với $n = 1$ đây là @cor:hht-pointwise. Một toán tử Calderón-Zygmund không phải là một tích chập cũng có các cận @eq:hcz-maximal-bounds, nhưng các tích phân bị cắt của nó không nhất thiết hội tụ.

::: check chk:hcz-truncations
1. Các toán tử $T_\varepsilon$ và $T^*$ là gì với toán tử đồng nhất $T = I$?
2. Bước nào của chứng minh phần 1 hỏng với $r = 1$ và $f \in L^1$?
3. Dưới các giả thiết của @cor:hcz-pointwise chứng minh rằng $|Tf| \le T^* f$ hầu khắp nơi.
:::
