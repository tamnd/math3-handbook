---
title: "Dãy Fejér và ánh xạ trung bình hóa"
source: content/C17-convex-analysis/05-monotone-operators/07-mxmn-fejer.md
source_hash: "76dab3ce"
translator: agent
reviewed_by: ""
---

Chiếu một điểm lên một hình tròn, rồi lên một nửa mặt phẳng, rồi lại lên hình tròn, và cứ tiếp tục như vậy. Nếu hai tập có điểm chung, thì mỗi phép chiếu không đưa điểm ra xa thêm khỏi bất kỳ điểm chung $z$ nào. Vậy khoảng cách tới $z$ không bao giờ tăng. Dãy có hội tụ không? Mục này trả lời câu hỏi cho một lớp rộng các ánh xạ, và @sec:mxmn-splitting dùng câu trả lời cho từng phương pháp tách.

## Các dãy đơn điệu Fejér

::: definition def:mxmn-fejer (Dãy đơn điệu Fejér) {lean="none: Mathlib không có các dãy đơn điệu Fejér"}
Cho $S \subseteq H$ khác rỗng. Một dãy $(x_k)$ trong $H$ là một **dãy đơn điệu Fejér** đối với $S$ khi $\lVert x_{k + 1} - z \rVert \le \lVert x_k - z \rVert$ với mọi $z \in S$ và mọi $k \ge 0$.
:::

Một dãy như vậy bị chặn, và $\lVert x_k - z \rVert$ hội tụ với mỗi $z \in S$, vì một dãy không tăng gồm các số không âm thì hội tụ. Như vậy chưa đủ để dãy hội tụ. Trên đường tròn bán kính $1$ quanh $0$ trong $\mathbb{R}^2$, quay một điểm một góc cố định ở mỗi bước. Dãy này đơn điệu Fejér đối với $\{ 0 \}$, và nó không hội tụ. Điều kiện còn thiếu liên quan tới các điểm tụ.

::: lemma lem:mxmn-opial (Bổ đề Opial) {lean="none: Mathlib không có các dãy đơn điệu Fejér"}
Cho $S \subseteq H$ khác rỗng, và cho $(x_k)$ thỏa mãn hai điều kiện.

1. Với mỗi $z \in S$, dãy $\lVert x_k - z \rVert$ hội tụ.
2. Mọi điểm tụ yếu của $(x_k)$ đều nằm trong $S$.

Khi đó $(x_k)$ hội tụ yếu tới một điểm của $S$.
:::

::: proof
Theo (1) với một $z \in S$, dãy bị chặn. Theo @thm:wtop-reflexive-ball, mọi dãy con đều có một dãy con hội tụ yếu, nên dãy có điểm tụ yếu. Cho $y$ và $y'$ là hai điểm tụ yếu, với $x_{k_j} \rightharpoonup y$ và $x_{m_j} \rightharpoonup y'$. Cả hai nằm trong $S$ theo (2). Bây giờ
$$ \lVert x_k - y \rVert^2 - \lVert x_k - y' \rVert^2 = 2 \langle x_k, y' - y \rangle + \lVert y \rVert^2 - \lVert y' \rVert^2 . $$
Theo (1), vế trái hội tụ, nên $\langle x_k, y' - y \rangle$ hội tụ tới một $\ell$ nào đó. Dọc theo hai dãy con, $\langle y, y' - y \rangle = \ell = \langle y', y' - y \rangle$. Trừ hai vế: $\lVert y' - y \rVert^2 = 0$. Vậy chỉ có một điểm tụ yếu $y$.

Giả sử $x_k \not\rightharpoonup y$. Khi đó có $v \in H$, $\varepsilon > 0$ và một dãy con với $\lvert \langle x_{k_j} - y, v \rangle \rvert \ge \varepsilon$. Dãy con này bị chặn, nên nó có một dãy con hội tụ yếu, và giới hạn của dãy đó là một điểm tụ yếu khác $y$. Đây là một mâu thuẫn.
:::

Chứng minh dùng hai tính chất của $H$. Các dãy bị chặn có các dãy con hội tụ yếu. Hiệu $\lVert x - y \rVert^2 - \lVert x - y' \rVert^2$ là một hàm afin liên tục của $x$, nên nó hội tụ dọc theo các dãy hội tụ yếu. Không thể bỏ điều kiện (2). Trong $\mathbb{R}^2$, cho $S = \{ (1, 0), (-1, 0) \}$ và cho $x_k$ là $(0, 1)$ với $k$ chẵn và $(0, -1)$ với $k$ lẻ. Mọi khoảng cách tới các điểm của $S$ bằng $\sqrt 2$, và dãy không hội tụ.

## Các ánh xạ trung bình hóa

Một ánh xạ $N \colon H \to H$ là [[nonexpansive-map|không giãn]] khi nó là $1$-Lipschitz. Các [[fixed-point|điểm bất động]] của nó tạo thành $\operatorname{Fix} N = \{ x : N x = x \}$.

::: definition def:mxmn-averaged (Toán tử trung bình hóa) {lean="none: Mathlib không có toán tử trung bình hóa"}
Cho $\alpha \in (0, 1)$. Một ánh xạ $T \colon H \to H$ là một **toán tử trung bình hóa**, nói chính xác hơn là $\alpha$-trung bình hóa, khi $T = (1 - \alpha) I + \alpha N$ với một ánh xạ không giãn $N \colon H \to H$ nào đó.
:::

Theo @eq:mxmn-firm, $T$ không giãn chặt khi và chỉ khi $2T - I$ không giãn, tức là khi $T$ là $\frac12$-trung bình hóa. Vậy mọi giải thức $J_{\lambda A}$ của một toán tử đơn điệu cực đại $A$ đều là $\frac12$-trung bình hóa, và mọi phép chiếu $P_C = J_{N_C}$ cũng vậy.

::: lemma lem:mxmn-averaged (Một tiêu chuẩn cho ánh xạ trung bình hóa) {lean="none: Mathlib không có toán tử trung bình hóa"}
Cho $\alpha \in (0, 1)$. Một ánh xạ $T \colon H \to H$ là $\alpha$-trung bình hóa khi và chỉ khi, với mọi $x, y \in H$,
$$ \lVert T x - T y \rVert^2 + \frac{1 - \alpha}{\alpha} \lVert (I - T) x - (I - T) y \rVert^2 \le \lVert x - y \rVert^2 . $$ {#eq:mxmn-averaged}
:::

::: proof
Đặt $N = I - (I - T)/\alpha$, sao cho $T = (1 - \alpha) I + \alpha N$. Cho $d = x - y$ và $e = (I - T) x - (I - T) y$. Khi đó $T x - T y = d - e$ và $N x - N y = d - e/\alpha$. Khai triển cả hai vế,
$$ \lVert d - e \rVert^2 + \frac{1 - \alpha}{\alpha} \lVert e \rVert^2 - \lVert d \rVert^2 = - 2 \langle d, e \rangle + \frac{\lVert e \rVert^2}{\alpha} = \alpha \bigl( \lVert N x - N y \rVert^2 - \lVert d \rVert^2 \bigr) . $$
Vậy @eq:mxmn-averaged đúng với mọi $x, y$ khi và chỉ khi $N$ không giãn.
:::

::: proposition prop:mxmn-composition (Hợp thành của các ánh xạ trung bình hóa) {lean="none: Mathlib không có toán tử trung bình hóa"}
Cho $T_1$ là $\alpha_1$-trung bình hóa và $T_2$ là $\alpha_2$-trung bình hóa. Khi đó $T_1 T_2$ là $\alpha$-trung bình hóa với
$$ \alpha = \frac{\alpha_1 + \alpha_2 - 2 \alpha_1 \alpha_2}{1 - \alpha_1 \alpha_2} . $$
Nói riêng, hợp thành của hai phép chiếu lên các tập lồi đóng là $\frac23$-trung bình hóa.
:::

::: proof
Đặt $\kappa_i = \alpha_i/(1 - \alpha_i)$ và $\kappa = \alpha/(1 - \alpha)$. Một phép tính cho $1 - \alpha = (1 - \alpha_1)(1 - \alpha_2)/(1 - \alpha_1 \alpha_2)$, và từ đó $\kappa = \kappa_1 + \kappa_2$. Cố định $x, y$, đặt $u = T_2 x$ và $v = T_2 y$, và cho $e_2 = (I - T_2) x - (I - T_2) y$ và $e_1 = (I - T_1) u - (I - T_1) v$. Theo @lem:mxmn-averaged cho $T_2$ và cho $T_1$,
$$ \lVert x - y \rVert^2 - \lVert T_1 u - T_1 v \rVert^2 \ge \frac{\lVert e_2 \rVert^2}{\kappa_2} + \frac{\lVert e_1 \rVert^2}{\kappa_1} . $$
Ngoài ra $(I - T_1 T_2) x - (I - T_1 T_2) y = e_1 + e_2$. Theo bất đẳng thức Cauchy-Schwarz trong $\mathbb{R}^2$,
$$ \lVert e_1 + e_2 \rVert^2 \le \bigl( \lVert e_1 \rVert + \lVert e_2 \rVert \bigr)^2 \le (\kappa_1 + \kappa_2) \Bigl( \frac{\lVert e_1 \rVert^2}{\kappa_1} + \frac{\lVert e_2 \rVert^2}{\kappa_2} \Bigr) . $$
Vậy $\lVert T_1 T_2 x - T_1 T_2 y \rVert^2 + \lVert e_1 + e_2 \rVert^2 / \kappa \le \lVert x - y \rVert^2$. Vì $1/\kappa = (1 - \alpha)/\alpha$, @lem:mxmn-averaged kết thúc chứng minh. Với $\alpha_1 = \alpha_2 = \frac12$, công thức cho $\frac12 / \frac34 = \frac23$.
:::

::: lemma lem:mxmn-demiclosed (Các điểm bất động của một ánh xạ không giãn) {lean="none: Mathlib không có nguyên lý nửa đóng"}
Cho $N \colon H \to H$ không giãn.

1. $\operatorname{Fix} N$ đóng và lồi.
2. Nếu $x_k \rightharpoonup x$ và $x_k - N x_k \to 0$, thì $x \in \operatorname{Fix} N$.
:::

::: proof
(1) Với $x \in \operatorname{Fix} N$ và $y \in H$, $\lVert x - N y \rVert \le \lVert x - y \rVert$. Khai triển cả hai bình phương: $2 \langle x, y - N y \rangle \le \lVert y \rVert^2 - \lVert N y \rVert^2$. Ngược lại, nếu $x$ thỏa mãn bất đẳng thức này với $y = x$, thì $\lVert x - N x \rVert^2 \le 0$. Vậy $\operatorname{Fix} N$ là giao theo $y$ của các tập lồi đóng $\{ x : 2 \langle x, y - N y \rangle \le \lVert y \rVert^2 - \lVert N y \rVert^2 \}$.

(2) Đặt $r_k = \lVert x_k - N x_k \rVert$ và $s_k = \lVert x_k - x \rVert$, trong đó dãy thứ hai bị chặn theo @prop:wtop-bounded. Khi đó $\lVert x_k - N x \rVert \le r_k + \lVert N x_k - N x \rVert \le r_k + s_k$. Ngoài ra $\lVert x_k - N x \rVert^2 = s_k^2 + 2 \langle x_k - x, x - N x \rangle + \lVert x - N x \rVert^2$. Vậy
$$ \lVert x - N x \rVert^2 \le r_k^2 + 2 r_k s_k - 2 \langle x_k - x, x - N x \rangle , $$
và vế phải dần tới $0$.
:::

## Phép lặp Krasnosel'skiĭ-Mann

Với một ánh xạ $\alpha$-trung bình hóa $T = (1 - \alpha) I + \alpha N$, **phép lặp Krasnosel'skiĭ-Mann** là $x_{k + 1} = T x_k = x_k + \alpha (N x_k - x_k)$. Lưu ý rằng $\operatorname{Fix} T = \operatorname{Fix} N$.

::: theorem thm:mxmn-krasnoselskii-mann (Định lý Krasnosel'skiĭ-Mann) {lean="none: Mathlib không có toán tử trung bình hóa"}
Cho $T \colon H \to H$ là $\alpha$-trung bình hóa với $\operatorname{Fix} T \ne \emptyset$, cho $x_0 \in H$, và cho $x_{k + 1} = T x_k$. Đặt $d = \operatorname{dist}(x_0, \operatorname{Fix} T)$.

1. $(x_k)$ đơn điệu Fejér đối với $\operatorname{Fix} T$.
2. $\sum_{k \ge 0} \lVert x_k - T x_k \rVert^2 \le \frac{\alpha}{1 - \alpha} d^2$.
3. $\lVert x_k - T x_k \rVert$ không tăng, nên $(k + 1) \lVert x_k - T x_k \rVert^2 \le \frac{\alpha}{1 - \alpha} d^2$.
4. $(x_k)$ hội tụ yếu tới một điểm của $\operatorname{Fix} T$.
:::

::: proof
(1, 2) Cho $z \in \operatorname{Fix} T$. @eq:mxmn-averaged với $x = x_k$ và $y = z$ cho
$$ \lVert x_{k + 1} - z \rVert^2 + \frac{1 - \alpha}{\alpha} \lVert x_k - T x_k \rVert^2 \le \lVert x_k - z \rVert^2 . $$
Vậy dãy đơn điệu Fejér. Cộng theo $k = 0, \dots, n$, ta được $\frac{1 - \alpha}{\alpha} \sum_{k \le n} \lVert x_k - T x_k \rVert^2 \le \lVert x_0 - z \rVert^2$. Lấy infimum theo $z$ và cho $n \to \infty$.

(3) $\lVert x_{k + 1} - T x_{k + 1} \rVert = \lVert T x_k - T x_{k + 1} \rVert \le \lVert x_k - x_{k + 1} \rVert = \lVert x_k - T x_k \rVert$. Vậy các số hạng của tổng trong (2) không tăng, và mỗi số hạng trong $k + 1$ số hạng đầu không nhỏ hơn $\lVert x_k - T x_k \rVert^2$.

(4) Theo (2), $x_k - N x_k = (x_k - T x_k)/\alpha \to 0$. Cho $x$ là một điểm tụ yếu. @lem:mxmn-demiclosed cho $x \in \operatorname{Fix} N = \operatorname{Fix} T$. Cùng với (1), ta áp dụng được @lem:mxmn-opial.
:::

Không thể bỏ điều kiện $\alpha < 1$. Phép quay $N$ một góc $90°$ trong $\mathbb{R}^2$ là không giãn với $\operatorname{Fix} N = \{ 0 \}$, và $x_{k + 1} = N x_k$ trở lại $x_0$ sau bốn bước. Với $\alpha = \frac12$, ánh xạ $T = \frac12 (I + N)$ nhân độ dài với $\lvert (1 + i)/2 \rvert = 1/\sqrt 2$. Vậy $x_k \to 0$, với $\lVert x_k - T x_k \rVert = 2^{-(k + 1)/2} \lVert x_0 \rVert$. Cận trong (3) là $(k + 1)^{-1/2} \lVert x_0 \rVert$. Cận này lớn hơn, đúng như phải thế.

::: example ex:mxmn-alternating (Phép chiếu luân phiên)
Cho $D$ là hình tròn đơn vị đóng quanh $0$ trong $\mathbb{R}^2$, và cho $E = \{ x : x_1 + x_2 \ge 1.2 \}$. Điểm $(0.6, 0.6)$ có chuẩn $0.849 < 1$, nên $D \cap E \ne \emptyset$. Theo @prop:mxmn-composition, $T = P_D P_E$ là $\frac23$-trung bình hóa. Các điểm bất động của nó là các điểm của $D \cap E$. Thật vậy, cho $T x = x$, $y = P_E x$ và $z \in D \cap E$. Áp dụng @eq:mxmn-averaged cho hai phép chiếu $\frac12$-trung bình hóa, ta được $\lVert y - z \rVert^2 + \lVert x - y \rVert^2 \le \lVert x - z \rVert^2$ và $\lVert x - z \rVert^2 + \lVert y - x \rVert^2 \le \lVert y - z \rVert^2$. Cộng lại, ta được $x = y$, nên $x \in E$, và $x = P_D x \in D$. @thm:mxmn-krasnoselskii-mann chứng tỏ rằng các điểm lặp hội tụ tới một điểm của $D \cap E$, ở đây là theo chuẩn vì số chiều hữu hạn. @fig:mxmn-fejer cho thấy các điểm lặp đầu tiên.
:::

::: figure fig:mxmn-fejer {fig=c17-mxmn-fejer width=0.7}
Phép chiếu luân phiên giữa hình tròn đơn vị $D$ và nửa mặt phẳng $E = \{ x_1 + x_2 \ge 1.2 \}$, với $x_{k + 1} = P_D P_E x_k$ và $x_0 = (1.6, -1.2)$. Các đường tròn nét đứt quanh điểm $z = (0.6, 0.6)$ của $D \cap E$ đi qua các điểm lặp $x_0, x_1, x_2$, và bán kính của chúng giảm dần.
:::

::: check chk:mxmn-fejer
1. Ánh xạ đồng nhất có là $\alpha$-trung bình hóa không? Với những $\alpha$ nào thì $T = -I$ là trung bình hóa?
2. Tính $\alpha$ trong @prop:mxmn-composition với $\alpha_1 = \alpha_2 = \frac23$.
3. Cho $T x = \frac12 x$ trên $\mathbb{R}$. Kiểm tra @eq:mxmn-averaged với $\alpha = \frac14$.
:::
