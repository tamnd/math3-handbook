---
title: "Khoảng cách"
source: content/G26-convex-geometry/09-john-ellipsoid/04-jhne-distance.md
source_hash: "3c65d7b3"
translator: agent
reviewed_by: ""
---

## Một vật thể giữa hai hình cầu

Định lý John nói rằng một vật thể ở vị trí $\mathcal{E}_K = B$ không lớn hơn $B$ quá nhiều.

::: theorem thm:jhne-bounds (Một vật thể giữa hai hình cầu) {lean="none: Mathlib không có ellipsoid John"}
Cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi với $\mathcal{E}_K = B$. Khi đó $K \subseteq nB$. Nếu $K = -K$, thì $K \subseteq \sqrt{n} B$. Cả hai cận đều đạt được: bởi đơn hình đều bao quanh $B$ và bởi hình lập phương $[-1, 1]^n$.
:::

::: proof
Theo @thm:jhne-john, có các điểm tiếp xúc $u_i$ với các trọng số $c_i$ lập thành một phân tích, và theo @lem:jhne-contact, mỗi $x \in K$ thỏa $\langle x, u_i \rangle \le 1$. Lấy $x \in K$ và đặt $r = |x|$, khi đó $-r \le \langle x, u_i \rangle \le 1$. Dùng $\sum_i c_i = n$, $\sum_i c_i u_i = 0$ và $\sum_i c_i \langle x, u_i \rangle^2 = r^2$, ta được
$$ 0 \le \sum_i c_i (1 - \langle x, u_i \rangle)(r + \langle x, u_i \rangle) = rn + (1 - r) \Big\langle x, \sum_i c_i u_i \Big\rangle - r^2 = rn - r^2 . $$
Vậy $r \le n$. Nếu $K = -K$, thì $-x \in K$, nên $|\langle x, u_i \rangle| \le 1$, và $r^2 = \sum_i c_i \langle x, u_i \rangle^2 \le \sum_i c_i = n$.

Đơn hình đều $P$ của Mục 9.3 có $\mathcal{E}_P = B$, và các đỉnh $-nu_j$ của nó cách $0$ một khoảng $n$. Hình lập phương có $\mathcal{E}_K = B$, và đỉnh $(1, \dots, 1)$ của nó cách $0$ một khoảng $\sqrt{n}$.
:::

Theo @eq:jhne-affine, định lý đúng dưới dạng afin cho mỗi vật thể lồi $K$ có điểm trong: nếu $\mathcal{E}_K = AB + b$, thì $K \subseteq b + nAB$, và $K \subseteq \sqrt{n} \mathcal{E}_K$ nếu $K = -K$. @fig:jhne-nested cho thấy hình vuông, nơi cận thứ hai đạt được.

::: figure fig:jhne-nested {fig=g26-jhne-nested width=0.6}
Hình vuông $K = [-1, 1]^2$ nằm giữa hình elip John $B$ của nó và hình tròn $\sqrt{2} B$. Đường tròn trong chạm bốn cạnh, và đường tròn ngoài đi qua bốn đỉnh.
:::

## Khoảng cách Banach-Mazur

Hình cầu đơn vị của một chuẩn trên $\mathbb{R}^n$ là một vật thể lồi $K = -K$ có điểm trong, và mỗi vật thể như vậy là hình cầu đơn vị của chuẩn $\|x\|_K = \min\{ t \ge 0 : x \in tK \}$. Hai chuẩn là đẳng cự khi có một ánh xạ tuyến tính mang hình cầu đơn vị này lên hình cầu đơn vị kia. Số tiếp theo đo hai chuẩn cách xa sự đẳng cự đến mức nào.

::: definition def:jhne-banach-mazur (Khoảng cách Banach-Mazur) {lean="none: Mathlib không có khoảng cách Banach-Mazur"}
Cho $K = -K$ và $L = -L$ là các vật thể lồi trong $\mathbb{R}^n$ có điểm trong. **Khoảng cách Banach-Mazur** của chúng là
$$ d(K, L) = \inf \{ \lambda \ge 1 : L \subseteq TK \subseteq \lambda L \text{ với một ánh xạ tuyến tính khả nghịch } T \} . $$
:::

Tập các $\lambda$ như vậy khác rỗng. Chọn $r, s > 0$ và $R, S$ với $rB \subseteq K \subseteq RB$ và $sB \subseteq L \subseteq SB$. Khi đó $T = (S/r) I$ cho $L \subseteq SB \subseteq TK \subseteq (SR/r) B \subseteq (SR/(rs)) L$.

::: proposition prop:jhne-banach-mazur (Các quy tắc cho khoảng cách) {lean="none: Mathlib không có khoảng cách Banach-Mazur"}
Cho $K$, $L$ và $M$ như trong @def:jhne-banach-mazur.

1. Cận dưới đúng đạt được tại một ánh xạ $T$ nào đó.
2. $d(K, L) = d(L, K)$ và $d(K, M) \le d(K, L) \, d(L, M)$.
3. $d(K, L) = 1$ khi và chỉ khi $L = TK$ với một ánh xạ tuyến tính khả nghịch $T$.
4. $d(K, B) \le \sqrt{n}$ và $d(K, L) \le n$.
:::

::: proof
Phần 1. Cho $(\lambda_k)$ là một dãy giảm có giới hạn $d = d(K, L)$, và cho $L \subseteq T_k K \subseteq \lambda_k L$, với $r, R, s, S$ như trên. Khi đó $T_k(rB) \subseteq \lambda_k L \subseteq \lambda_1 SB$ cho $|T_k x| \le (\lambda_1 S/r)|x|$, và $T_k^{-1}(sB) \subseteq K \subseteq RB$ cho $|T_k^{-1} x| \le (R/s)|x|$. Vậy các phần tử của $T_k$ và của $T_k^{-1}$ bị chặn, và theo @thm:bolzano-weierstrass-rn có một dãy con với $T_k \to T$ và $T_k^{-1} \to T'$. Khi đó $TT' = I$, nên $T$ khả nghịch với $T^{-1} = T'$. Với $x \in K$, ta có $T_k x / \lambda_k \in L$ và $L$ đóng, nên $Tx/d \in L$. Với $y \in L$, ta có $T_k^{-1} y \in K$ và $K$ đóng, nên $T^{-1} y \in K$. Do đó $L \subseteq TK \subseteq dL$.

Phần 2. Nếu $L \subseteq TK \subseteq \lambda L$, thì $K \subseteq \lambda T^{-1} L \subseteq \lambda K$, nên $d(L, K) \le d(K, L)$, và do tính đối xứng, dấu bằng xảy ra. Nếu thêm nữa $M \subseteq T'L \subseteq \mu M$, thì $M \subseteq T'L \subseteq T'TK \subseteq \lambda T'L \subseteq \lambda \mu M$.

Phần 3. Theo phần 1, $d = 1$ cho $L \subseteq TK \subseteq L$, nên $L = TK$. Chiều ngược lại là hiển nhiên.

Phần 4. Vì $K = -K$, ta có $\mathcal{E}_K = AB$ với tâm $0$. Theo @eq:jhne-affine, vật thể $A^{-1}K$ có ellipsoid John là $B$, nên $B \subseteq A^{-1}K \subseteq \sqrt{n} B$ theo @thm:jhne-bounds. Điều này cho $d(K, B) \le \sqrt{n}$, và phần 2 cho $d(K, L) \le d(K, B) \, d(B, L) \le n$.
:::

Phần 2 và phần 3 nói rằng $\log d$ là một khoảng cách giữa các lớp chuẩn đẳng cự. Ví dụ, trong mặt phẳng, hình cầu đơn vị $K = [-1, 1]^2$ của $\|x\|_\infty$ và hình cầu đơn vị $L = \{ |x_1| + |x_2| \le 1 \}$ của $\|x\|_1$ có $d(K, L) = 1$. Thật vậy, ánh xạ $T(x_1, x_2) = (x_1 + x_2, x_1 - x_2)$ mang các đỉnh $(\pm 1, 0)$, $(0, \pm 1)$ của $L$ đến các đỉnh của $K$, nên $TL = K$. Theo phần 4, khoảng cách từ mỗi chuẩn này đến chuẩn Euclid không quá $\sqrt{n}$, và trong mặt phẳng nó bằng $\sqrt{2}$ (@exr:jhne-square-disc).

::: check chk:jhne-distance

1. Cho $K = [-1, 1] \times [-2, 2]$. Tìm $\mathcal{E}_K$ và số $\lambda$ nhỏ nhất với $K \subseteq \lambda \mathcal{E}_K$.
2. Cho $K$ là lục giác đều bao quanh $B$. Các đỉnh của nó cách $0$ bao xa? So sánh với @thm:jhne-bounds.
3. $d(K, TK)$ bằng bao nhiêu với một ánh xạ tuyến tính khả nghịch $T$?
:::
