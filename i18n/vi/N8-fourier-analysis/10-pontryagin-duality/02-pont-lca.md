---
title: "Nhóm abel compact địa phương"
source: content/N8-fourier-analysis/10-pontryagin-duality/02-pont-lca.md
source_hash: "baa00824"
translator: agent
reviewed_by: ""
---

Một [[topological-group|nhóm tôpô]] là một nhóm với một tôpô mà đối với nó các phép toán của nhóm liên tục (@def:spq-topological-group). Để lấy tích phân ta cần nhiều hàm có giá compact, nên ta đòi hỏi không gian [[locally-compact|compact địa phương]].

::: definition def:pont-lca (Nhóm LCA)
Một **nhóm abel compact địa phương**, hay nhóm LCA, là một nhóm tôpô abel có tôpô Hausdorff và compact địa phương.
:::

::: lean def:pont-lca
:::

Ta viết $G$ theo lối cộng, với phần tử trung hòa $0$. Tịnh tiến của một hàm $f$ trên $G$ bởi $h \in G$ là $\tau_h f(x) = f(x - h)$.

Ta gọi **nhóm đường tròn** $\mathbb{T}$ là nhóm $\mathbb{R}/2\pi\mathbb{Z}$ với tôpô thương. Ánh xạ $\theta \mapsto e^{i\theta}$ đồng nhất nó với nhóm các số phức có môđun $1$ với phép nhân, tức là nhóm đường tròn của A3 và N6. Với các điểm của $\mathbb{T}$ ta cộng các góc. Với các giá trị của một sóng ta dùng số phức, nên một ánh xạ vào $\mathbb{T}$ là một hàm có các giá trị môđun $1$.

::: example ex:pont-groups (Các ví dụ)
1. Các nhóm $\mathbb{R}^n$, $\mathbb{T}$ và $\mathbb{Z}$ là nhóm LCA. Mọi nhóm abel với tôpô rời rạc cũng vậy, chẳng hạn một nhóm hữu hạn.
2. Nếu $G$ và $H$ là nhóm LCA, thì $G \times H$ cũng vậy. Một ví dụ là hình xuyến $\mathbb{T}^m$.
3. Mọi tích của các nhóm abel compact, chẳng hạn $\mathbb{T}^{\mathbb{N}}$, là một nhóm abel compact theo định lý Tychonoff (@thm:tych-tychonoff).
4. Các nhóm $\mathbb{R}^{\mathbb{N}}$ và $\mathbb{Q}$ với tôpô thông thường của chúng không compact địa phương. Với tôpô rời rạc $\mathbb{Q}$ là một nhóm LCA.
5. Với mỗi số nguyên tố $p$, lý thuyết số dùng trường $\mathbb{Q}_p$ các số $p$-adic. Nhóm cộng của nó là một nhóm LCA. Không có gì ở đây phụ thuộc vào nó.
:::

@fig:pont-groups cho thấy bốn nhóm của Mục 10.1.

::: figure fig:pont-groups {fig=n8-pont-groups width=0.95}
Các nhóm $\mathbb{R}$ và $\mathbb{Z}$ (bên trái) và $\mathbb{T}$ và $\mathbb{Z}/8\mathbb{Z}$ (bên phải), với một lân cận của $0$ tô màu nhấn. Trong $\mathbb{R}$ và $\mathbb{T}$ nó gồm các điểm có khoảng cách nhỏ hơn $\frac12$. Trong các nhóm rời rạc điểm $0$ là mở.
:::

## Độ đo Haar

Theo @thm:rmk-haar mọi nhóm LCA $G$ có một [[haar-measure|độ đo Haar]] $\mu$, tức là một độ đo Radon $\mu \ne 0$ với $\mu(h + E) = \mu(E)$. Mọi độ đo Haar khác là $c\mu$ với $c > 0$. N6 phát biểu định lý này không chứng minh [@haar1933; @weil1940], và chúng tôi cũng vậy. Trong các ví dụ của ta độ đo này là tường minh. Ta lấy độ đo Lebesgue trên $\mathbb{R}^n$, độ đo $\frac{d\theta}{2\pi}$ trên $\mathbb{T}$, và độ đo đếm trên một nhóm rời rạc trừ khi nói khác đi. Ta viết $dx$ cho một độ đo Haar cố định của $G$ và $L^p(G)$ cho các không gian $L^p$ phức của nó.

Từ đó có ba điều.

- Một tập mở khác rỗng $U$ có $\mu(U) > 0$. Nếu không thì mỗi tập compact, được phủ bởi hữu hạn tịnh tiến của $U$, có độ đo $0$, và $\mu = 0$ theo tính chính quy. Vậy hai hàm liên tục trùng nhau hầu khắp nơi thì bằng nhau.
- Độ đo bất biến qua $x \mapsto -x$. Thật vậy, $E \mapsto \mu(-E)$ là một độ đo Haar, nên nó là $c\mu$. Nếu $K$ là một lân cận compact của $0$, thì $E = K \cup (-K)$ có $0 < \mu(E) = \mu(-E) = c\mu(E) < \infty$, và $c = 1$.
- Nếu một điểm có độ đo dương, thì $G$ rời rạc. Khi đó mọi điểm có cùng khối lượng, nên một tập compact, vốn có độ đo hữu hạn, là hữu hạn. Vậy một lân cận nào đó của $0$ là một không gian Hausdorff hữu hạn, và $\{0\}$ là mở.

Ta viết $C_c(G)$ cho tập các hàm phức $f + ig$ với $f, g$ liên tục có giá compact. Chúng trù mật trong $L^1(G)$ theo @thm:rmk-cc-dense.

::: lemma lem:pont-translation (Phép tịnh tiến liên tục) {lean="none: Mathlib has no continuity of translation in L1 of a locally compact group"}
1. Cho $f \in C_c(G)$ và $\varepsilon > 0$. Có một lân cận $U$ của $0$ với $|f(x - h) - f(x)| < \varepsilon$ với mọi $x \in G$ và $h \in U$.
2. Cho $f \in L^1(G)$. Khi đó $h \mapsto \tau_h f$ là một ánh xạ liên tục từ $G$ đến $L^1(G)$, và $\lVert \tau_h f \rVert_1 = \lVert f \rVert_1$.
:::

::: proof
1. Cho $A = \operatorname{supp} f$ và cho $W$ là một lân cận compact của $0$. Với $h \in W$ hiệu này bằng không trừ khi $x$ thuộc tập compact $A' = A \cup (A + W)$. Tập các cặp $(x, h)$ với $|f(x - h) - f(x)| < \varepsilon$ là mở và chứa $A' \times \{0\}$. Theo bổ đề ống (@thm:tcpt-tube) nó chứa $A' \times U$ với một lân cận $U \subseteq W$ nào đó của $0$.
2. Các chuẩn bằng nhau vì độ đo bất biến. Nếu $f \in C_c(G)$, phần 1 cho $\lVert \tau_h f - f \rVert_1 \le \varepsilon \mu(A')$ với $h \in U$. Với một $f$ tổng quát có $g \in C_c(G)$ sao cho $\lVert f - g \rVert_1 < \varepsilon$, và khi đó $\lVert \tau_h f - f \rVert_1 \le 2\varepsilon + \lVert \tau_h g - g \rVert_1$. Tính liên tục tại một $h_0$ bất kỳ suy ra từ $\lVert \tau_h f - \tau_{h_0} f \rVert_1 = \lVert \tau_{h - h_0} f - f \rVert_1$.
:::

## Tích chập

Trên $\mathbb{R}^n$ tích chập của hai hàm khả tích được định nghĩa nhờ định lý Fubini (@thm:fub-fubini). Định lý đó cần các độ đo σ-hữu hạn, và điều này sai chẳng hạn trên $\mathbb{R}$ với tôpô rời rạc. Vậy ta bắt đầu với $C_c(G)$, ở đó tích phân là giới hạn của các tổng hữu hạn, và mở rộng nhờ tính trù mật.

::: lemma lem:pont-sums (Tích chập là giới hạn của các tổng) {lean="none: Mathlib has no approximation of a convolution by sums on a locally compact group"}
Cho $f, g \in C_c(G)$. Khi đó $(f * g)(x) = \int_G f(x - y) g(y) \, dy$ xác định một hàm $f * g \in C_c(G)$. Với mỗi $\varepsilon > 0$ và mỗi lân cận $V$ của $0$ có các điểm $y_1, \dots, y_m$ và các hàm $h_1, \dots, h_m \in C_c(G)$ với $h_j \ge 0$, $\operatorname{supp} h_j \subseteq y_j + V$ và $\sum_j h_j = 1$ trên $\operatorname{supp} g$, sao cho
$$ \Big\lVert f * g - \sum_{j=1}^m c_j \, \tau_{y_j} f \Big\rVert_1 \le \varepsilon , \qquad c_j = \int_G g h_j \, dy . $$ {#eq:pont-sums}
:::

::: proof
Cho $A$ và $B$ là giá của $f$ và $g$, và cho $\delta > 0$. Lấy $U$ từ phần 1 của @lem:pont-translation cho $f$ và $\delta$. Khi đó $|f(x - h - y) - f(x - y)| < \delta$ với $h \in U$, nên $f * g$ liên tục. Nó bằng không ngoài tập compact $A + B$. Cho $W$ là một lân cận compact của $0$ nằm trong $U \cap V$. Hữu hạn phần trong của các tập $y + W$, $y \in B$, phủ $B$, và @prop:rmk-partition-unity cho các hàm $h_j$ có tổng $1$ trên $B$ và giá nằm trong $y_j + W$. Với $y \in y_j + W$ ta có $|f(x - y) - f(x - y_j)| < \delta$. Do đó
$$ \Big| (f * g)(x) - \sum_j c_j f(x - y_j) \Big| \le \sum_j \int_G |f(x - y) - f(x - y_j)| \, |g(y)| \, h_j(y) \, dy \le \delta \lVert g \rVert_1 $$
với mọi $x$. Cả hai hàm ở vế trái bằng không ngoài $A + B$, vì $y_j \in B$. Vậy chuẩn trong @eq:pont-sums nhiều nhất là $\delta \lVert g \rVert_1 \, \mu(A + B)$, và ta chọn $\delta$ nhỏ.
:::

::: proposition prop:pont-l1-algebra (Đại số $L^1(G)$) {lean="none: Mathlib has no convolution algebra L1 of a locally compact group"}
1. Với $f, g \in C_c(G)$ ta có $f * g = g * f$ và $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$. Tích này mở rộng theo đúng một cách thành một tích liên tục trên $L^1(G)$, và khi đó $L^1(G)$ là một [[banach-algebra|đại số Banach]] giao hoán.
2. Nếu $f \in L^1(G)$ và $g \in C_c(G)$, thì $f * g$ là hàm liên tục $x \mapsto \int_G f(y) g(x - y) \, dy$.
3. Đại số $L^1(G)$ có đơn vị khi và chỉ khi $G$ rời rạc.
:::

::: proof
1. Phép đổi biến $y \mapsto x - y$ cho $f * g = g * f$. Trong @eq:pont-sums ta có $\sum_j |c_j| \le \int |g| \sum_j h_j = \lVert g \rVert_1$, nên $\lVert f * g \rVert_1 \le \varepsilon + \lVert g \rVert_1 \lVert f \rVert_1$ với mọi $\varepsilon$. Một ánh xạ song tuyến tính bị chặn trên không gian con trù mật $C_c(G)$ mở rộng được lên $L^1(G)$, và cận trên cùng tính giao hoán được giữ khi qua giới hạn. Cho $f, g, k \in C_c(G)$. Chứng minh của @lem:pont-sums cho các điểm $z_l$ và các số $d_l$ dùng được cho cả $(f * g) * k$ lẫn $g * k$. Vì $f * \tau_z g = \tau_z (f * g)$, cả $(f * g) * k$ và $f * (g * k)$ là giới hạn của các tổng $\sum_l d_l \tau_{z_l} (f * g)$. Vậy tích có tính kết hợp.
2. Cho $f_n \in C_c(G)$ với $f_n \to f$ trong $L^1(G)$. Các hàm $f_n * g$ hội tụ trong $L^1(G)$ đến $f * g$. Chúng hội tụ đều đến tích phân trong khẳng định, với sai số nhiều nhất là $\lVert f_n - f \rVert_1 \sup |g|$. Vậy hai giới hạn trùng nhau.
3. Nếu $G$ rời rạc với khối lượng $m$ tại mỗi điểm, thì hàm bằng $\frac1m$ tại $0$ và $0$ ở những chỗ khác là một đơn vị. Bây giờ giả sử $G$ không rời rạc và $u$ là một đơn vị. Các điểm có độ đo $0$, nên theo tính chính quy có một tập mở $V \ni 0$ với $\int_V |u| < 1$. Theo @thm:rmk-urysohn-lch có một hàm liên tục $g$ với $g(0) = 1$, $0 \le g \le 1$ và giá compact nằm trong $V \cap (-V)$. Theo phần 2, $u * g = g$ khắp nơi, nhưng $|(u * g)(0)| = \big| \int u(y) g(-y) \, dy \big| \le \int_V |u| < 1$, mâu thuẫn.
:::

Khi $G$ có một cơ sở đếm được, định lý Fubini áp dụng được, và $f * g$ được cho bởi tích phân với hầu hết mọi $x$, như trong N6. Trên $\mathbb{T}$ độ đo $\frac{d\theta}{2\pi}$ cho tích chập của Chương 1. Trên $\mathbb{Z}/N\mathbb{Z}$ với độ đo đếm $f * g$ là một tổng, nên nó bằng $N$ lần tích chập của @def:fagr-convolution, vốn là một trung bình.

::: check chk:pont-lca
1. Trong các nhóm $\mathbb{Z}$, $\mathbb{T}^2$, $\mathbb{R} \times \mathbb{Z}/2\mathbb{Z}$, những nhóm nào compact, và những nhóm nào rời rạc?
2. Đơn vị của $L^1(\mathbb{Z}/N\mathbb{Z})$ là gì khi mỗi điểm có khối lượng $\frac1N$?
3. Tính $f * f$ trên $\mathbb{R}$ với $f = 1$ trên $[0, 1]$ và $0$ ở những chỗ khác.
:::
