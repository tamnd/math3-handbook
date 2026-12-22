---
title: "Tích para"
source: content/N13-harmonic-analysis/07-bmo/07-hbm-paraproduct.md
source_hash: "8a727244"
translator: agent
reviewed_by: ""
---

Một hàm $b \in \mathrm{BMO}$ không nhất thiết bị chặn, nên $f \mapsto b f$ không nhất thiết ánh xạ $L^2$ vào $L^2$. Ta cắt $b$ và $f$ thành các mảnh Littlewood-Paley của Chương 5. Chỉ phần mà ở đó $b$ có tần số thấp hơn $f$ gây ra điều này. Mọi phần còn lại có một cận theo $\lVert b \rVert_{\mathrm{BMO}}$.

Với $b \in \mathrm{BMO}(\mathbb{R}^n)$ ta định nghĩa $\Delta_j b = b * \psi_{2^{-j}}$ như trong @eq:hlp-pieces. Tích phân hội tụ theo @eq:hbm-growth. Vì $\int \psi \, dx = 0$, các mảnh của một hằng số bằng $0$, nên $\Delta_j b$ chỉ phụ thuộc vào lớp của $b$. Cho $Q$ là hình lập phương có tâm $x$ và cạnh $2^{-j}$. Ta có $|\psi_{2^{-j}}(w)| \le C 2^{jn}$ và $|\psi_{2^{-j}}(w)| \le C 2^{-j} |w|^{-n-1}$. Cận thứ nhất trên $Q$, và cận thứ hai cùng với @lem:hbm-tail ở ngoài $Q$, cho
$$ |\Delta_j b(x)| = \Big| \int \psi_{2^{-j}}(x - y) \, (b(y) - b_Q) \, dy \Big| \le C \, \lVert b \rVert_{\mathrm{BMO}} . $$ {#eq:hbm-piece-bound}
Vậy mỗi mảnh bị chặn. Bổ đề sau là @thm:hbm-bmo-carleson cho các tỉ lệ $t = 2^{-j}$.

::: lemma lem:hbm-discrete-carleson (Các mảnh và độ đo Carleson) {lean="none: new; Mathlib has neither BMO nor Littlewood-Paley pieces"}
Với $b \in \mathrm{BMO}(\mathbb{R}^n)$ gọi $\mu_b$ là độ đo trên nửa không gian có mật độ $|\Delta_j b(x)|^2$ trên mỗi mặt phẳng $t = 2^{-j}$ và tập trung trên các mặt phẳng này. Vậy $\int F \, d\mu_b = \sum_{j \in \mathbb{Z}} \int F(x, 2^{-j}) \, |\Delta_j b(x)|^2 \, dx$ với $F \ge 0$. Khi đó $\mu_b$ là một độ đo Carleson với hằng số $C \lVert b \rVert_{\mathrm{BMO}}^2$, ở đó $C$ chỉ phụ thuộc vào $n$.
:::

::: proof
Cho $B = B_r(x_0)$, và cho $Q$, $f_1$ và $f_2$ như trong chứng minh của @thm:hbm-bmo-carleson. Khi đó $\Delta_j b = \Delta_j f_1 + \Delta_j f_2$. Theo @eq:hlp-l2 và @cor:hbm-lp-norms phần của $f_1$ không quá $\lVert f_1 \rVert_2^2 \le C |B| \, \lVert b \rVert_{\mathrm{BMO}}^2$. Với $x \in B$ và $z \notin Q$ ta có $|x - z| \ge \frac12 |z - x_0|$. Vậy cận thứ hai của $\psi_{2^{-j}}$ và @lem:hbm-tail cho $|\Delta_j f_2(x)| \le C 2^{-j} r^{-1} \lVert b \rVert_{\mathrm{BMO}}$. Lều trên $B$ chỉ chứa các điểm có $2^{-j} \le r$, và
$$ \sum_{2^{-j} \le r} \int_B |\Delta_j f_2|^2 \, dx \le C^2 |B| \, \lVert b \rVert_{\mathrm{BMO}}^2 \sum_{2^{-j} \le r} \frac{2^{-2j}}{r^2} \le \frac{4 C^2}{3} \, |B| \, \lVert b \rVert_{\mathrm{BMO}}^2 . $$
:::

::: definition def:hbm-paraproduct (Tích para) {lean="none: Mathlib has no paraproducts"}
Cho $b \in \mathrm{BMO}(\mathbb{R}^n)$. **Tích para** với $b$ là toán tử
$$ \Pi_b f = \sum_{j \in \mathbb{Z}} \Delta_j b \cdot \Delta_{<j-2} f \qquad (f \in L^2(\mathbb{R}^n)) . $$ {#eq:hbm-paraproduct}
:::

::: theorem thm:hbm-paraproduct (Cận của tích para) {lean="none: new; Mathlib has no paraproducts"}
Cho $b \in \mathrm{BMO}(\mathbb{R}^n)$ và $f \in L^2(\mathbb{R}^n)$. Tổng trong @eq:hbm-paraproduct hội tụ trong $L^2$, theo mọi thứ tự. Có $C$ chỉ phụ thuộc vào $n$ sao cho
$$ \lVert \Pi_b f \rVert_2 \le C \, \lVert b \rVert_{\mathrm{BMO}} \lVert f \rVert_2 . $$ {#eq:hbm-paraproduct-bound}
:::

Ý tưởng có hai nửa. Mỗi số hạng có các tần số trong một hình vành khăn, nên các số hạng gần như trực giao. Tổng các bình phương của chuẩn của chúng là một tích phân theo độ đo Carleson $\mu_b$.

::: proof
Cho $h_j = \Delta_j b \cdot \Delta_{<j-2} f$. Theo @eq:hbm-piece-bound $h_j \in L^2$.

*Tần số.* Ta chứng minh rằng $\hat h_j(\xi) = 0$ với hầu hết mọi $\xi$ ngoài hình vành khăn $G_j = \{ 2^{j-2} \le |\xi| \le 2^{j+2} \}$. Trước hết cho $b \in L^2$ và cho $f$ là một hàm Schwartz. Biến đổi của $\Delta_j b$ nằm trong $2^{j-1} \le |\xi| \le 2^{j+1}$ và biến đổi của $\Delta_{<j-2} f$ nằm trong $|\xi| \le 2^{j-2}$. Theo @prop:plch-product $\hat h_j$ là tích chập của hai biến đổi đó. Vậy nó nằm trong $2^{j-1} - 2^{j-2} \le |\xi| \le 2^{j+1} + 2^{j-2}$, một miền ở bên trong $G_j$.

Bây giờ cho $b \in \mathrm{BMO}$, và cho $b_R = b \, 1_{B_R(0)}$. Hàm này thuộc $L^2$ theo @cor:hbm-lp-norms. Theo hội tụ bị trội $\Delta_j b_R \to \Delta_j b$ tại mỗi điểm khi $R \to \infty$. Ta cũng có $|\Delta_j b_R(x)| \le \int |\psi_{2^{-j}}(x - y)| \, |b(y)| \, dy \le C_{j, b} \, (1 + |x|)^{n+1}$, vì $(1 + |x - y|)^{-n-1} \le (1 + |x|)^{n+1} (1 + |y|)^{-n-1}$. Hàm $\Delta_{<j-2} f$ là một hàm Schwartz. Vậy các tích hội tụ trong $L^2$, và khẳng định đúng với giới hạn. Với $f \in L^2$ lấy các hàm Schwartz $f_i \to f$ trong $L^2$ (@prop:ftr-schwartz-dense). Vì $\Delta_j b$ bị chặn, các tích lại hội tụ trong $L^2$.

*Các số hạng gần như trực giao.* Một điểm $\xi \ne 0$ nằm trong nhiều nhất $5$ hình vành khăn $G_j$. Với một tập hữu hạn $J$ các chỉ số, định lý Plancherel và bất đẳng thức Cauchy-Schwarz cho
$$ \Big\lVert \sum_{j \in J} h_j \Big\rVert_2^2 = \int \Big| \sum_{j \in J} \hat h_j \Big|^2 d\xi \le 5 \sum_{j \in J} \lVert h_j \rVert_2^2 . $$ {#eq:hbm-almost-orthogonal}

*Độ đo Carleson.* Cho $F(y, t) = \Delta_{<j-2} f(y)$ với $t = 2^{-j}$, và $F = 0$ với các $t$ khác. Khi đó $\sum_j \lVert h_j \rVert_2^2 = \int |F|^2 \, d\mu_b$. Ta có $\Delta_{<j-2} f = f * \Phi_{8t}$ với $t = 2^{-j}$, và $|\Phi| \le c P_1$. Với $|y - x| < t$ ta có $|y - x| < 8t$, nên $|F(y, t)| \le 2^{n+1} c \, Mf(x)$ theo @eq:hmx-cone-maximal. Do đó $NF \le C Mf$. Cùng với @thm:hbm-carleson và @lem:hbm-discrete-carleson
$$ \sum_j \lVert h_j \rVert_2^2 \le C \, \lVert b \rVert_{\mathrm{BMO}}^2 \int (Mf)^2 \, dx \le C' \, \lVert b \rVert_{\mathrm{BMO}}^2 \lVert f \rVert_2^2 . $$
Chuỗi ở vế trái hội tụ. Vậy theo @eq:hbm-almost-orthogonal các tổng riêng của $\sum_j h_j$ là một dãy Cauchy theo mọi thứ tự, và giới hạn thỏa mãn @eq:hbm-paraproduct-bound.
:::

## Một tích chia thành ba phần

Ta nhân hai phân tích $b = \sum_j \Delta_j b$ và $f = \sum_k \Delta_k f$. Các cặp $(j, k)$ với $k \le j - 3$ cho $\Pi_b f$, các cặp với $j \le k - 3$ cho $\Pi_f b$, và các cặp khác nằm gần đường chéo (@fig:hbm-paraproduct).

::: figure fig:hbm-paraproduct {fig=n13-hbm-paraproduct width=0.95}
Trái: các cặp $(j, k)$ của ba phần. Nhạt: $\Pi_b f$. Đậm: $\Pi_f b$. Ở giữa chúng: phần chéo $R(b, f)$. Phải: các tần số mà hai số hạng có thể có với $n = 2$ và $j = 0$. Hình vành khăn thuộc về $\Delta_0 b \cdot \Delta_{<-2} f$ và nằm cách xa $0$. Hình tròn thuộc về $\Delta_0 b \cdot \Delta_0 f$.
:::

::: proposition prop:hbm-product (Ba phần của một tích) {lean="none: new; Mathlib has no paraproducts"}
Cho $R(b, f) = \sum_{|j - k| \le 2} \Delta_j b \cdot \Delta_k f$.

1. Với $b \in \mathrm{BMO}(\mathbb{R}^n)$ và $f \in L^2(\mathbb{R}^n)$ tổng cho $R(b, f)$ hội tụ trong $L^2$, và $\lVert R(b, f) \rVert_2 \le C \lVert b \rVert_{\mathrm{BMO}} \lVert f \rVert_2$ với $C$ chỉ phụ thuộc vào $n$.
2. Nếu $b$ và $f$ là các hàm Schwartz, thì $b f = \Pi_b f + \Pi_f b + R(b, f)$.
:::

::: proof
*Phần 1.* Cố định $i$ với $|i| \le 2$, và cho $J$ là một tập hữu hạn các chỉ số. Các tần số của $\Delta_j b \cdot \Delta_{j+i} f$ nằm trong $|\xi| \le 2^{j+1} + 2^{j+3} \le 2^{j+4}$, theo lập luận của chứng minh trước. Ở đó ký hiệu của $\Delta_{<j+5}$ là $1$. Vậy với $g \in L^2$ tích phân của $\Delta_j b \cdot \Delta_{j+i} f \cdot g$ không thay đổi nếu ta thay $g$ bởi $\Delta_{<j+5} g$, và
$$ \Big| \int \sum_{j \in J} \Delta_j b \cdot \Delta_{j+i} f \cdot g \, dx \Big| \le \Big( \sum_{j \in J} \lVert \Delta_{j+i} f \rVert_2^2 \Big)^{1/2} \Big( \sum_j \lVert \Delta_j b \cdot \Delta_{<j+5} g \rVert_2^2 \Big)^{1/2} . $$
Như trước, thừa số cuối không quá $C \lVert b \rVert_{\mathrm{BMO}} \lVert g \rVert_2$. Chỉ hằng số trong @eq:hmx-cone-maximal thay đổi, vì bây giờ $|y - x| < 2^{-j} = 16 \cdot 2^{-4-j}$. Vậy chuẩn của tổng trên $J$ không quá $C \lVert b \rVert_{\mathrm{BMO}} (\sum_{j \in J} \lVert \Delta_{j+i} f \rVert_2^2)^{1/2}$. Theo @eq:hlp-l2 điều này cho sự hội tụ và cận.

*Phần 2.* Vì $\int \psi \, dx = 0$, ta có $|\Delta_j b(x)| = \big| \int \psi_{2^{-j}}(y) (b(x - y) - b(x)) \, dy \big| \le C 2^{-j} \sup |\nabla b|$. Ta cũng có $|\Delta_j b| \le \lVert \psi_{2^{-j}} \rVert_\infty \lVert b \rVert_1 = C 2^{jn}$. Vậy $\sum_j \sup |\Delta_j b| < \infty$. Tương tự, $\lVert \Delta_k f \rVert_2$ không quá $C 2^{-k} \lVert \nabla f \rVert_2$ và không quá $\lVert \psi_{2^{-k}} \rVert_2 \lVert f \rVert_1 = C 2^{kn/2}$, nên $\sum_k \lVert \Delta_k f \rVert_2 < \infty$. Theo @prop:hlp-decomposition các tổng của các mảnh là $b$ và $f$. Vậy tổng kép của mọi $\Delta_j b \cdot \Delta_k f$ hội tụ tuyệt đối trong $L^2$ tới $bf$, và ta có thể gộp các cặp $(j, k)$ thành ba nhóm.
:::

Vậy chỉ phần $\Pi_f b$ cần $b$ bị chặn. Với $f \in L^2$ và $b$ bị chặn ta định nghĩa nó bằng cùng tổng $\sum_k \Delta_k f \cdot \Delta_{<k-2} b$. Lập luận với $b \, 1_{B_R(0)}$ lại cho thấy rằng các số hạng có tần số trong các hình vành khăn $G_k$. Vì $|\Delta_{<k-2} b| \le C \lVert b \rVert_\infty$, @eq:hbm-almost-orthogonal và @eq:hlp-l2 cho sự hội tụ trong $L^2$ và cận $\lVert \Pi_f b \rVert_2 \le C \lVert b \rVert_\infty \lVert f \rVert_2$.

Với $f = 1$ ta có $\Delta_{<j-2} f = 1$. Vậy về hình thức $\Pi_b 1 = \sum_j \Delta_j b$, và đây là $b$ sai khác một hằng số. Vì lý do này người ta trừ các tích para với $T1$ và $T'1$ khỏi $T$ trong chứng minh của định lý T1 của @rem:hcz-t1.

::: check chk:hbm-paraproduct
1. Giả thiết nào về $\psi$ làm cho $\Delta_j b$ không phụ thuộc vào hằng số trong $b$?
2. Các số hạng của $R(b, f)$ không gần như trực giao theo nghĩa của @eq:hbm-almost-orthogonal. Vì sao?
3. Cho $n = 1$, $f \in L^2$ và $b = \operatorname{sgn}$. Có phải $\Pi_b f \in L^2$ không? Có phải $\Pi_f b \in L^2$ không?
:::
