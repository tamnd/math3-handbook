---
title: "Gần hình cầu đến mức nào"
source: content/G26-convex-geometry/08-isoperimetric/08-isym-stability.md
source_hash: "8f24765c"
translator: agent
reviewed_by: ""
---

Theo @thm:isym-isoperimetric, $\delta(K) = 0$ chỉ xảy ra với các hình cầu. Trong mặt phẳng, bất đẳng thức Bonnesen nói nhiều hơn: một độ hụt nhỏ buộc $R - r$ phải nhỏ. Mục này phát biểu một kết quả loại này trong mọi số chiều, và cho cả các tập không nhất thiết lồi. Ta không chứng minh kết quả này. Chứng minh dùng các công cụ của lý thuyết độ đo hình học, và tập sách này không xây dựng các công cụ đó.

## Độ bất đối xứng

Cho một tập Borel $E \subseteq \mathbb{R}^n$ thỏa $0 < |E| < \infty$. Gọi $B_E$ là hình cầu mở tâm $0$ sao cho $|B_E| = |E|$, trong đó $|\cdot|$ là thể tích. **Độ bất đối xứng Fraenkel** của $E$ là
$$ \alpha(E) = \inf_{x \in \mathbb{R}^n} \frac{|E \,\Delta\, (x + B_E)|}{|B_E|} , $$
trong đó $\Delta$ là hiệu đối xứng. Nó bằng $0$ với một hình cầu, và ta luôn có $\alpha(E) \le 2$. Nó đo khoảng cách từ $E$ tới hình cầu tốt nhất của nó, theo thể tích.

Với các tập như vậy, diện tích mặt được thay bằng chu vi $P(E)$ của Caccioppoli và De Giorgi. Cicalese và Leonardi mô tả chu vi này là một sự tổng quát hóa của diện tích của một biên trơn hoặc biên Lipschitz [@cicaleseleonardi2012, Section 2]. Độ hụt được định nghĩa như trong @def:isym-deficit:
$$ \delta_P(E) = \frac{P(E) - P(B_E)}{P(B_E)} . $$

::: theorem thm:isym-stability (Fusco, Maggi và Pratelli) {lean="none: Mathlib không có chu vi của tập hợp"}
Cho $n \ge 2$. Có một hằng số $C(n) > 0$ sao cho với mọi tập Borel $E \subseteq \mathbb{R}^n$ thỏa $0 < |E| < \infty$, ta có
$$ \delta_P(E) \ge C(n) \, \alpha(E)^2 . $$ {#eq:isym-stability}
:::

Phát biểu này là bất đẳng thức (1) trong [@cicaleseleonardi2012]. Hai tác giả này viết rằng Fusco, Maggi và Pratelli đã đưa ra chứng minh đầy đủ của nó. Bài báo [@fuscomaggipratelli2008] của Fusco, Maggi và Pratelli gọi nó là một dạng sắc định lượng của bất đẳng thức đẳng chu, và nó trả lời một giả thuyết của Hall. Cicalese và Leonardi đưa ra một chứng minh mới. Nếu $P(E) = \infty$, bất đẳng thức đúng với $\infty$ ở vế trái.

Biên của một vật thể lồi có điểm trong là một biên Lipschitz. Theo nhận xét của Cicalese và Leonardi ở trên, khi đó $P(K)$ là diện tích của $\partial K$, nên $\delta_P(K) = \delta(K)$ theo phần 3 của @prop:isym-surface-area. Ta phát biểu sự kiện này và không chứng minh nó ở đây. Nhờ sự kiện đó, @eq:isym-stability chặn độ bất đối xứng của một vật thể lồi bằng độ hụt của nó: $\alpha(K) \le \sqrt{\delta(K)/C(n)}$.

::: example ex:isym-square-asymmetry (Hình vuông đơn vị)
Với hình vuông đơn vị $Q$ có tâm $0$, ta có $\delta(Q) = \frac{4}{2\sqrt\pi} - 1 = 0.1284$. Hình tròn tâm $0$ và diện tích $1$ có bán kính $\frac{1}{\sqrt\pi} = 0.5642$, nên nó vượt ra ngoài hình vuông ở gần trung điểm của các cạnh. Tính diện tích của bốn hình viên phân, ta được $|Q \,\Delta\, B_Q| = 0.1811$, nên $\alpha(Q) \le 0.1811$. Do đó $0.1284 \ge C(2) \alpha(Q)^2$ đúng với mọi $C(2) \le 0.1284 / 0.1811^2 = 3.91$.
:::

Chương 5 phát biểu một kết quả cùng loại cho bất đẳng thức Brunn-Minkowski: @thm:brmk-stability của Figalli, Maggi và Pratelli.

::: check chk:isym-stability

1. Tìm $\delta$ của hình chữ nhật có các cạnh $2$ và $1$.
2. Tại sao $\alpha(E) \le 2$?
3. Cho $K$ là một vật thể lồi trong mặt phẳng có diện tích $\pi$. Dùng @eq:isym-bonnesen để chứng minh rằng $R - r \le \frac1\pi \sqrt{4\pi^2 (2\delta + \delta^2)}$, trong đó $\delta = \delta(K)$.
:::
