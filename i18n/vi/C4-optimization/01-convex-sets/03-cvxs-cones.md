---
title: Nón
source: content/C4-optimization/01-convex-sets/03-cvxs-cones.md
source_hash: "290eaae2"
translator: agent
reviewed_by: ""
---

Tập các khẩu phần trong @eq:cvxs-diet không đóng với phép co giãn: một nửa của một khẩu phần tốt là không đủ. Nhưng tập mọi lượng không âm $(x, y) \ge 0$ thì đóng với phép co giãn, và tập mọi tổng không âm của các cột của một ma trận cũng vậy. Những tập như vậy là các nón, và chúng mang chứng minh tính tối ưu ở phần mở đầu của chương, vốn là một tổng không âm của các ràng buộc.

::: definition def:cvxs-convex-cone (Nón lồi)
Một tập khác rỗng $K \subseteq \mathbb{R}^n$ là một nón khi $x \in K$ và $t \ge 0$ cho $tx \in K$. Một **nón lồi** là một nón đồng thời là một tập lồi. Một **tổ hợp nón** của $x_1, \dots, x_k$ là một điểm $\lambda_1 x_1 + \dots + \lambda_k x_k$ với mọi $\lambda_i \ge 0$.
:::

::: lean def:cvxs-convex-cone
:::

Một nón chứa $0$, vì $0 = 0 \cdot x$. Một nón $K$ lồi khi và chỉ khi $x, y \in K$ cho $x + y \in K$. Thật vậy, nếu $K$ lồi, thì $x + y = 2 (\frac12 x + \frac12 y) \in K$. Ngược lại, nếu $K$ đóng với phép cộng, thì $(1 - t) x + t y$ là tổng của các điểm $(1 - t) x$ và $t y$ của $K$. Vậy một nón lồi chứa mọi tổ hợp nón của các điểm của nó, và, như với bao, tập mọi tổ hợp nón của các điểm của $S$ là nón lồi nhỏ nhất chứa $S$. Ta viết nó là $\operatorname{cone} S$.

Hai nón đầu được vẽ trong @fig:cvxs-cones, bên cạnh một nón hữu hạn sinh.

1. Góc tọa độ không âm $\mathbb{R}^n_+ = \{ x : x \ge 0 \}$.
2. Nón bậc hai $\mathcal{Q}_n$ của @eq:cvxs-soc.
3. Nón $\mathbb{S}^n_+$ các ma trận nửa xác định dương: nếu $X$ và $Y$ nửa xác định dương và $t \ge 0$, thì $tX$ và $X + Y$ cũng vậy.

::: figure fig:cvxs-cones {fig=c4-cvxs-cones width=0.95}
Ba nón lồi trong $\mathbb{R}^3$. (a) Góc tọa độ không âm, gần đỉnh của nó. Các hình (b) và (c) được cắt ở độ cao 1. (b) Nón bậc hai $\mathcal{Q}_2$, có mặt trên là hình tròn đơn vị. (c) Nón sinh bởi bốn vectơ $(\pm 1, 0, 1)$ và $(0, \pm 1, 1)$, có mặt trên là một hình vuông. Các phần tử sinh nằm trên biên của nón (b), nên nón (c) nằm bên trong nó.
:::

## Nón hữu hạn sinh

Cho $a_1, \dots, a_k \in \mathbb{R}^m$ là các cột của một ma trận $A$ cỡ $m \times k$. Nón mà chúng sinh ra là
$$ \operatorname{cone} \{ a_1, \dots, a_k \} = \{ A x : x \in \mathbb{R}^k , \ x \ge 0 \} . $$ {#eq:cvxs-finite-cone}
Ví dụ: các cột $(1, 0)$, $(1, 1)$ và $(0, 1)$ sinh ra góc phần tư $\mathbb{R}^2_+$, và không cần cột $(1, 1)$. Các cột $(1, 0)$ và $(-1, 0)$ sinh ra cả trục $x$, một đường thẳng, cũng là một nón lồi.

Phiên bản cho nón của định lý Carathéodory nói rằng các phần tử sinh độc lập là đủ.

::: lemma lem:cvxs-caratheodory-cone (Định lý Carathéodory cho nón) {lean="none: Mathlib không có dạng nón của định lý Carathéodory"}
Mọi điểm của $\operatorname{cone} \{ a_1, \dots, a_k \}$ là một tổ hợp nón của một tập con độc lập tuyến tính của $\{ a_1, \dots, a_k \}$. Nói riêng, cần không quá $m$ phần tử sinh.
:::

::: proof
Cho $b = \sum_{i \in I} \lambda_i a_i$ với mọi $\lambda_i > 0$, và chọn một tổ hợp như vậy với tập $I$ nhỏ nhất. Giả sử các vectơ $a_i$, $i \in I$, phụ thuộc tuyến tính: $\sum_{i \in I} \mu_i a_i = 0$ với các $\mu_i$ không đồng thời bằng 0. Thay $\mu$ bởi $-\mu$ nếu cần, để có một $\mu_i$ dương. Đặt $t = \min \{ \lambda_i / \mu_i : \mu_i > 0 \}$. Khi đó $b = \sum_{i \in I} (\lambda_i - t \mu_i) a_i$, mọi trọng số mới đều không âm, và ít nhất một trong chúng bằng 0. Bỏ nó đi cho một tổ hợp ngắn hơn, trái với cách chọn $I$. Vậy các $a_i$ với $i \in I$ độc lập tuyến tính. Nếu $b = 0$, tập rỗng thỏa mãn.
:::

Chứng minh này là chứng minh của @thm:cvxs-caratheodory bỏ đi điều kiện các trọng số có tổng bằng 1. Bổ đề cho một tính chất mà chứng minh bổ đề Farkas ở @sec:cvxs-farkas cần đến.

::: proposition prop:cvxs-cone-closed (Nón hữu hạn sinh là đóng) {lean="none: Mathlib không có chứng minh rằng một nón sinh hữu hạn là đóng"}
Với mọi ma trận $A$ cỡ $m \times k$, nón $\{ Ax : x \ge 0 \}$ là đóng.
:::

::: proof
Trước hết cho các cột của $A$ độc lập tuyến tính. Khi đó $A^{\mathsf T} A$ khả nghịch, và $x = (A^{\mathsf T} A)^{-1} A^{\mathsf T} (Ax)$ với mọi $x$. Cho $A x_j \to y$ với $x_j \ge 0$. Khi đó $x_j = (A^{\mathsf T} A)^{-1} A^{\mathsf T} (A x_j)$ dần đến $x = (A^{\mathsf T} A)^{-1} A^{\mathsf T} y$. Giới hạn $x$ là $\ge 0$, và $Ax = \lim A x_j = y$, nên $y$ thuộc nón.

Trong trường hợp tổng quát, theo @lem:cvxs-caratheodory-cone nón là hợp của các nón sinh bởi các tập cột độc lập tuyến tính. Có hữu hạn tập như vậy, mỗi nón này đóng theo phần đầu, và một hợp hữu hạn các tập đóng là đóng.
:::

Mệnh đề không đúng với các nón sinh bởi vô hạn vectơ. Các vectơ $(1, j)$ với $j = 1, 2, 3, \dots$ sinh ra một nón chứa các điểm $(\frac1j, 1)$ nhưng không chứa giới hạn $(0, 1)$ của chúng.

## Nón đối ngẫu

Ở phần mở đầu của chương, các nhân tử $(1, 1, 0)$ biến ba nhu cầu thành một cận cho giá. Các vectơ có tích trong không âm với mọi điểm của một nón giữ cùng vai trò đó đối với các nón.

::: definition def:cvxs-dual-cone (Nón đối ngẫu)
**Nón đối ngẫu** của một tập $K \subseteq \mathbb{R}^n$ là
$$ K^* = \{ y \in \mathbb{R}^n : \langle y, x \rangle \ge 0 \text{ với mọi } x \in K \} . $$ {#eq:cvxs-dual-cone}
:::

::: lean def:cvxs-dual-cone
:::

Với mỗi $x$, tập các $y$ có $\langle y, x \rangle \ge 0$ là một nửa không gian đóng qua 0, hoặc là cả $\mathbb{R}^n$ khi $x = 0$. Vậy $K^*$ là một giao của các nửa không gian đóng qua 0, và nó là một nón lồi đóng với mọi tập $K$, kể cả khi $K$ không lồi. Nếu $K \subseteq L$, thì $L^* \subseteq K^*$: một tập lớn hơn cho nhiều điều kiện hơn. Với một nón hữu hạn sinh, chỉ cần kiểm tra các phần tử sinh:
$$ \big( \operatorname{cone} \{ a_1, \dots, a_k \} \big)^* = \{ y : \langle a_i, y \rangle \ge 0 \text{ với } i = 1, \dots, k \} = \{ y : A^{\mathsf T} y \ge 0 \} , $$ {#eq:cvxs-dual-finite}
vì $\langle y, \sum_i \lambda_i a_i \rangle = \sum_i \lambda_i \langle y, a_i \rangle$. Trong mặt phẳng, đối ngẫu của một nón giữa hai tia là nón giữa hai tia vuông góc với chúng, như @fig:cvxs-dual-cone cho thấy. Nón càng hẹp, đối ngẫu của nó càng rộng.

::: figure fig:cvxs-dual-cone {fig=c4-cvxs-dual-cone width=0.6}
Nón $K$ sinh bởi $(2, 1)$ và $(1, 2)$, và nón đối ngẫu $K^*$ của nó, sinh bởi $(2, -1)$ và $(-1, 2)$. Mỗi cạnh của $K^*$ vuông góc với một cạnh của $K$, như các góc vuông tại 0 cho thấy. Ở đây $K$ nằm bên trong $K^*$.
:::

Một số nón là đối ngẫu của chính chúng. Một nón có $K^* = K$ là một **nón tự đối ngẫu**.

::: proposition prop:cvxs-self-dual (Ba nón tự đối ngẫu) {lean="none: các phần về nón nửa xác định và nón bậc hai cần nhiều công sức mà Mathlib chưa có"}
Góc tọa độ $\mathbb{R}^n_+$, nón bậc hai $\mathcal{Q}_n$ và nón $\mathbb{S}^n_+$ là tự đối ngẫu. Với $\mathbb{S}^n_+$, tích trong của $\mathbb{S}^n$ là $\langle X, Y \rangle = \operatorname{tr}(XY) = \sum_{i,j} x_{ij} y_{ij}$.
:::

::: proof
Góc tọa độ. Nếu $y \ge 0$ và $x \ge 0$, thì $\langle y, x \rangle = \sum_i y_i x_i \ge 0$, nên $\mathbb{R}^n_+ \subseteq (\mathbb{R}^n_+)^*$. Nếu $y \in (\mathbb{R}^n_+)^*$, thì $y_i = \langle y, e_i \rangle \ge 0$ với mỗi $i$.

Nón bậc hai. Cho $\lVert y \rVert \le s$ và $\lVert x \rVert \le t$. Theo bất đẳng thức Cauchy-Schwarz
$$ \langle (y, s), (x, t) \rangle = \langle y, x \rangle + st \ge -\lVert y \rVert \, \lVert x \rVert + st \ge 0 , $$
nên $\mathcal{Q}_n \subseteq \mathcal{Q}_n^*$. Ngược lại cho $(y, s) \in \mathcal{Q}_n^*$. Điểm $(0, 1)$ thuộc $\mathcal{Q}_n$, nên $s \ge 0$, điều này giải quyết trường hợp $y = 0$. Nếu $y \ne 0$, điểm $(-y, \lVert y \rVert)$ thuộc $\mathcal{Q}_n$, và $\langle (y, s), (-y, \lVert y \rVert) \rangle = -\lVert y \rVert^2 + s \lVert y \rVert \ge 0$ cho $s \ge \lVert y \rVert$.

Nón nửa xác định. Với một vectơ $v$, ma trận $v v^{\mathsf T}$ nửa xác định dương, và $\operatorname{tr}(X v v^{\mathsf T}) = v^{\mathsf T} X v$. Nếu $Y \in (\mathbb{S}^n_+)^*$, thì $v^{\mathsf T} Y v = \operatorname{tr}(v v^{\mathsf T} Y) \ge 0$ với mọi $v$, nên $Y$ nửa xác định dương. Ngược lại cho $X, Y \in \mathbb{S}^n_+$. Theo định lý phổ (@thm:spectral-real), $Y = \sum_i \mu_i v_i v_i^{\mathsf T}$ với các trị riêng $\mu_i \ge 0$ và các vectơ riêng trực chuẩn $v_i$. Khi đó $\operatorname{tr}(XY) = \sum_i \mu_i v_i^{\mathsf T} X v_i \ge 0$.
:::

Không phải nón nào cũng tự đối ngẫu. Nón sinh bởi $(1, 0)$ và $(1, 1)$ có đối ngẫu sinh bởi $(0, 1)$ và $(1, -1)$, lớn hơn nó. Đối ngẫu của một đường thẳng qua 0 là siêu phẳng qua 0 vuông góc với nó, và đối ngẫu của một không gian con $V$ là phần bù trực giao $V^\perp$ của nó.

Đối ngẫu của đối ngẫu là chính nón đó khi nón đóng và lồi. Chứng minh cần sự tách của @sec:cvxs-separation, và nó được trình bày ở đó thành @prop:cvxs-bidual-cone.

::: check chk:cvxs-cones
1. Tập nào sau đây là nón lồi: $\{ (x, y) : y \ge |x| \}$, $\{ (x, y) : xy \ge 0 \}$, $\{ (x, y) : x \ge 0 , \ y = 0 \}$?
2. Tìm nón đối ngẫu của nón sinh bởi $(1, 3)$ và $(3, 1)$.
3. Viết $(3, 1, 3)$ thành một tổ hợp nón của các vectơ độc lập tuyến tính trong số $(1, 0, 1)$, $(0, 1, 1)$, $(1, 1, 2)$ và $(2, 0, 1)$.
:::
