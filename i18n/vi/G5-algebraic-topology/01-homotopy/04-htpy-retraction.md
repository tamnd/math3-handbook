---
title: Phép co rút và phép co rút biến dạng
source: content/G5-algebraic-topology/01-homotopy/04-htpy-retraction.md
source_hash: "98dff996"
translator: agent
reviewed_by: ""
---

Trong mỗi ví dụ của @sec:htpy-equivalence, một không gian co lại về một không gian con, và các điểm của không gian con không di chuyển. Mục này đặt tên cho tình huống đó và dùng nó cho xuyến bị thủng, không gian cái lược và đồ thị theta.

## Các phép co rút

::: definition def:htpy-retraction (Phép co rút lên một không gian con)
Cho $A \subseteq X$. Một **phép co rút lên một không gian con** $A$ là một ánh xạ $r \colon X \to A$ với $r(a) = a$ với mọi $a \in A$. Khi có một phép co rút như vậy, $A$ là một co rút của $X$.
:::

::: lean def:htpy-retraction
:::

Với phép bao hàm $i \colon A \to X$, điều kiện nói rằng $r i = \mathrm{id}_A$. Mỗi điểm của $X$ là một co rút của $X$, qua ánh xạ hằng. Mặt cầu $S^{n-1}$ là một co rút của $\mathbb{R}^n \setminus \{ 0 \}$, qua $x \mapsto x / |x|$. Mỗi đoạn đóng $[a, b]$ là một co rút của $\mathbb{R}$, qua ánh xạ gửi $x < a$ thành $a$ và $x > b$ thành $b$. Khoảng $[0, 1)$ không phải là một co rút của $\mathbb{R}$, theo mệnh đề tiếp theo.

::: proposition prop:htpy-retract-closed (Các co rút là đóng)
Một co rút của một không gian Hausdorff là đóng.
:::

::: lean prop:htpy-retract-closed
:::

Chứng minh là @exr:htpy-retract-closed: co rút $A$ là tập các điểm $x$ với $r(x) = x$. Một câu hỏi khó hơn là $S^1$ có phải là một co rút của đĩa $D^2$ không. Chương 2 chứng tỏ rằng không, và do đó ánh xạ đồng nhất của $S^1$ không mở rộng được lên $D^2$, và nó không đồng luân không (@prop:htpy-nullhomotopic-extends).

::: definition def:htpy-deformation-retraction (Phép co rút biến dạng)
Cho $A \subseteq X$. Một **phép co rút biến dạng** của $X$ lên $A$ là một đồng luân $H \colon X \times I \to X$ với $H_0 = \mathrm{id}_X$, $H_1(X) \subseteq A$, và $H(a, t) = a$ với mọi $a \in A$ và mọi $t$. Khi có một phép co rút biến dạng như vậy, $A$ là một co rút biến dạng của $X$.
:::

::: lean def:htpy-deformation-retraction
:::

Các điểm của $A$ giữ cố định trong suốt đồng luân, không chỉ ở cuối. Một số sách gọi đây là một phép co rút biến dạng mạnh và dùng tên ngắn hơn cho một đồng luân chỉ giữ $A$ cố định tại $t = 1$.

::: lemma lem:htpy-deformation-equivalence (Các co rút biến dạng có cùng kiểu đồng luân)
Nếu $H$ là một phép co rút biến dạng của $X$ lên $A$, thì $r = H_1$ là một phép co rút lên $A$, và phép bao hàm $i \colon A \to X$ là một tương đương đồng luân với nghịch đảo đồng luân $r$.
:::

::: proof
$H_1$ ánh xạ $X$ vào $A$ và giữ cố định mỗi điểm của $A$, nên nó là một phép co rút và $r i = \mathrm{id}_A$. Đồng luân $H$ đi từ $\mathrm{id}_X$ đến $i r$.
:::

::: lean lem:htpy-deformation-equivalence
:::

Các chứng minh của @prop:htpy-punctured-space và @ex:htpy-mobius dựng các phép co rút biến dạng: của $\mathbb{R}^n \setminus \{ 0 \}$ lên $S^{n-1}$ và của dải Möbius lên đường tròn lõi của nó. Với không gian cái lược $P$ của @sec:htpy-equivalence, cho $H((x, y), t) = (x, (1 - 2t) y)$ với $t \le \tfrac12$, đẩy mỗi răng xuống đáy, và $H((x, y), t) = ((2 - 2t) x, 0)$ với $t \ge \tfrac12$, di chuyển đáy về $(0, 0)$. Cả hai công thức đều nằm trong $P$, trùng nhau tại $t = \tfrac12$ và giữ cố định $(0, 0)$. Vậy theo bổ đề dán, $H$ là một phép co rút biến dạng của $P$ lên $(0, 0)$, và $P$ co rút được.

## Xuyến bị thủng

::: example ex:htpy-punctured-torus (Xuyến và chai Klein bỏ đi một điểm)
Lấy hình vuông $Q = [-1, 1]^2$ với từ $a b a^{-1} b^{-1}$, và bỏ đi điểm $p$ của xuyến đến từ tâm $0$. Cho $\| x \| = \max(|x_1|, |x_2|)$, để biên của $Q$ là tập $\| x \| = 1$. Đồng luân
$$ J(x, t) = (1 - t) x + t \frac{x}{\| x \|} $$
đẩy mỗi điểm của $Q \setminus \{ 0 \}$ ra ngoài dọc theo tia của nó lên biên, và giữ cố định mỗi điểm biên với mọi $t$ (@fig:htpy-punctured-torus). Từ chỉ dán các điểm biên, nên $J$ tôn trọng phép dán.

Để áp dụng @cor:htpy-quotient-homotopy, ta cần một ánh xạ thương lên $T^2 \setminus \{ p \}$. Cho $q \colon Q \to T^2$ là ánh xạ thương. Tập $U = Q \setminus \{ 0 \} = q^{-1}(T^2 \setminus \{ p \})$ là mở trong $Q$ và là một hợp của các tập $q^{-1}(y)$. Vậy thu hẹp của $q$ trên $U$ là một ánh xạ thương lên $q(U)$: nếu $V \subseteq q(U)$ và $q^{-1}(V)$ mở trong $U$, thì $q^{-1}(V)$ mở trong $Q$, nên $V$ mở. Do đó $J$ cho một phép co rút biến dạng của $T^2 \setminus \{ p \}$ lên ảnh của biên $\partial Q$.

Tập $\partial Q$ là đóng trong $Q$ và là một hợp của các tập $q^{-1}(y)$, nên cùng lập luận với các tập đóng chứng tỏ rằng $q$ thu hẹp trên $\partial Q$ là một ánh xạ thương lên $q(\partial Q)$. Cho ánh xạ từ $\partial Q$ lên $S^1 \vee S^1$ gửi cả hai cạnh $a$ đi một vòng quanh đường tròn thứ nhất và cả hai cạnh $b$ đi một vòng quanh đường tròn thứ hai. Nó dán đúng những điểm mà $q$ dán, vì từ dán bốn góc thành một điểm. Vậy nó cho một song ánh liên tục $q(\partial Q) \to S^1 \vee S^1$ (@thm:spq-quotient-universal), từ một không gian compact vào một không gian Hausdorff, và đây là một phép đồng phôi theo @thm:tcpt-homeomorphism. Vậy $T^2 \setminus \{ p \} \simeq S^1 \vee S^1$. Hình vuông của chai Klein, với từ $a b a b^{-1}$, cũng dán bốn góc của nó thành một điểm. Vậy cùng chứng minh đó cho thấy chai Klein bỏ đi một điểm có kiểu đồng luân của $S^1 \vee S^1$.
:::

::: figure fig:htpy-punctured-torus {fig=g5-htpy-punctured-torus width=0.9}
(a) Hình vuông của xuyến với tâm bị bỏ đi. Lỗ được vẽ phóng to. Các mũi tên đẩy mỗi điểm ra ngoài dọc theo tia của nó lên biên. (b) Biên với từ $a b a^{-1} b^{-1}$. Cả bốn góc được dán thành một điểm, nên hai cạnh $a$ và hai cạnh $b$ tạo thành hai đường tròn có một điểm chung, hình số tám $S^1 \vee S^1$.
:::

Vậy xuyến bỏ đi một điểm và chai Klein bỏ đi một điểm có cùng kiểu đồng luân, dù hai mặt này khác nhau. Với mặt phẳng xạ ảnh, hình vuông $abab$ có hai lớp góc, và ảnh của biên là một đường tròn duy nhất (@exr:htpy-projective-minus-point).

## Lại không gian cái lược

Một không gian co rút được có một phép co rút biến dạng lên một số điểm của nó, nhưng có thể không lên mọi điểm.

::: proposition prop:htpy-comb-no-retraction (Không gian cái lược và điểm (0, 1)) {lean="none: thư viện này chưa phát biểu kết quả này"}
Không gian cái lược $P$ không có phép co rút biến dạng nào lên điểm $(0, 1)$.
:::

::: proof
Giả sử $H$ là một phép như vậy, và cho $c = (0, 1)$. Cho $U$ là tập các điểm của $P$ có tọa độ thứ hai lớn hơn $\tfrac12$ (@fig:htpy-comb). Nó mở trong $P$ và chứa $c$. Vì $H(c, t) = c$ với mọi $t$, tập mở $H^{-1}(U)$ của $P \times I$ chứa $\{ c \} \times I$. Đoạn $I$ compact, nên theo bổ đề ống (@thm:tcpt-tube) có một tập mở $W$ của $P$ với $c \in W$ và $H(W \times I) \subseteq U$. Tập $W$ chứa một điểm $x_n = (1/n, 1)$ với một $n$ nào đó, vì $x_n \to c$. Khi đó $t \mapsto H(x_n, t)$ là một đường đi trong $U$ từ $x_n$ đến $H_1(x_n) = c$.

Nhưng tập $S = \{ 1/n \} \times (\tfrac12, 1]$, phần trên của răng đi qua $x_n$, vừa mở vừa đóng trong $U$. Nó đóng trong $U$, vì là tập các điểm của $U$ có tọa độ thứ nhất bằng $1/n$. Nó mở trong $U$, vì là tập các điểm của $U$ có tọa độ thứ nhất nằm hẳn giữa $1/(n + 1)$ và $1/(n - 1)$, trong đó $1/0$ nghĩa là $2$. Tập $S$ chứa $x_n$ và không chứa $c$. Vậy không đường đi nào trong $U$ nối $x_n$ với $c$, vì ảnh của một đường đi là liên thông.
:::

::: figure fig:htpy-comb {fig=g5-htpy-comb width=0.75}
Không gian cái lược, với các răng tại $x = 0$ và $x = 1/n$ với $n = 1, \dots, 12$. Dải tô bóng là tập mở $U$ gồm các điểm với $y > 1/2$. Mỗi phần trên của răng tại $x = 1/n$ vừa mở vừa đóng trong $U$. Các điểm $x_n = (1/n, 1)$ tiến gần đến $(0, 1)$, nhưng một đồng luân giữ $(0, 1)$ cố định sẽ phải di chuyển chúng bên trong $U$ về $(0, 1)$, điều mà không đường đi nào trong $U$ làm được.
:::

Vậy không gian cái lược co rút được và có một phép co rút biến dạng lên $(0, 0)$, nhưng không lên $(0, 1)$. Gần $(0, 1)$, không gian không liên thông đường địa phương, và đây là nguyên nhân. Với các phức tế bào của Phần II, điều này không thể xảy ra: @sec:htpy-extension phát biểu rằng chúng có tính chất mở rộng đồng luân, và khi đó một phức co rút được có một phép co rút biến dạng lên mỗi đỉnh của nó (@prop:htpy-hep-retract).

## Đồ thị theta

Đồ thị theta $\Theta$ có hai đỉnh $p$ và $q$ và ba cạnh $a$, $b$, $c$ từ $p$ đến $q$. Là một không gian, nó là thương của ba bản sao của $I$, trong đó ba điểm $0$ đi đến $p$ và ba điểm $1$ đi đến $q$.

::: proposition prop:htpy-theta (Đồ thị theta và hình số tám) {lean="none: thư viện này chưa có đồ thị xem như các không gian"}
Đồ thị theta và hình số tám có cùng kiểu đồng luân.
:::

Ánh xạ $\varphi \colon \Theta \to S^1 \vee S^1$ co cạnh $c$ thành một điểm là một tương đương đồng luân. @sec:htpy-extension chứng minh điều này, và cùng với nó là @prop:htpy-theta, bằng một tính chất của cặp $(\Theta, c)$.

::: check chk:htpy-retraction
1. Tập $\{ 0, 1 \}$ có phải là một co rút của $[0, 1]$ không? Nó có phải là một co rút của $\mathbb{R} \setminus \{ \tfrac12 \}$ không?
2. Hãy viết một phép co rút biến dạng của hình trụ $S^1 \times I$ lên đường tròn $S^1 \times \{ 0 \}$.
3. Hãy viết một phép co rút biến dạng của chữ $T = [-1, 1] \times \{ 1 \} \cup \{ 0 \} \times [0, 1]$ lên thân của nó $\{ 0 \} \times [0, 1]$.
:::
