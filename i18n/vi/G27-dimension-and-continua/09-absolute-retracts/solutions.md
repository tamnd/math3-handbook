---
title: "Lời giải"
source: content/G27-dimension-and-continua/09-absolute-retracts/solutions.md
source_hash: "3b6b3b0d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anrs-opening
1. Không. Ảnh của một ánh xạ trên $[-1, 1]$ liên thông, và nó sẽ chứa $-1$ và $1$, nhưng $\{ -1, 1 \}$ không liên thông. Có. Cho $U = [-1, 0) \cup (0, 1]$ và $F(x) = x / |x|$.
2. Mở rộng $g$ thành một ánh xạ $G \colon X \to \mathbb{R}$ theo @thm:ury-tietze-unbounded, và đặt $F(x) = (\cos 2 \pi G(x), \sin 2 \pi G(x))$.
3. Mở rộng tọa độ thứ nhất với giá trị trong $[0, 1]$ và tọa độ thứ hai với giá trị trong $[-1, 2]$. Mỗi đoạn đóng đều dùng được, nhờ phép đổi biến afin.
:::

::: answer chk:anrs-definitions
1. Có. Ánh xạ $t \mapsto t / (1 - t)$ là một phép đồng phôi từ $[0, 1)$ lên $[0, \infty)$, nên theo lập luận của @ex:anrs-two-retractions, chỉ cần $[0, \infty)$ là một AE. Một ánh xạ $f \colon A \to [0, \infty)$ mở rộng thành $G \colon X \to \mathbb{R}$ theo @thm:ury-tietze-unbounded, và $\max(G, 0)$ mở rộng $f$ với giá trị trong $[0, \infty)$. Tập $[0, 1)$ không đóng trong $\mathbb{R}$, nên điều này không mâu thuẫn với sự kiện của G5.
2. Cho $Y' = \{ p, q \}$ là một tập đóng trong $X$ và cho $\delta = d(p, q) / 2$. Các quả cầu mở $B(p, \delta)$ và $B(q, \delta)$ rời nhau. Hợp $U$ của chúng là một tập mở, và ánh xạ bằng $p$ trên quả cầu thứ nhất và bằng $q$ trên quả cầu thứ hai thì liên tục, vì nó là hằng trên mỗi tập trong hai tập mở rời nhau. Nó là một phép co rút của $U$ lên $Y'$. Với $X = [0, 1]$ và $Y' = \{ 0, 1 \}$ thì không có phép co rút nào, vì $[0, 1]$ liên thông còn $Y'$ không liên thông.
3. Tập $Y'$ là tập các điểm $x$ với $r(x) = x$, và trong một không gian Hausdorff tập này đóng (@prop:htpy-retract-closed). Vậy chỉ các bản sao đóng mới có thể là co rút, và định nghĩa chỉ đòi hỏi điều kiện cho các bản sao ấy.
:::

::: answer chk:anrs-dugundji
1. Các giá trị nằm trong $\operatorname{conv} \{ -1, 1 \} = [-1, 1]$. Trong trường hợp này $a_x$ là $0$ hoặc $1$, nên $F(y)$ là một tổ hợp lồi của $-1$ và $1$.
2. Với $A = \emptyset$, bao lồi $\operatorname{conv} f(A)$ rỗng, và không có ánh xạ nào từ một $X$ khác rỗng nhận giá trị trong đó. Chứng minh cũng cần các điểm $a_x \in A$.
3. Một tập đóng không nhất thiết chứa một điểm gần nhất. Với $X = \mathbb{R}^2 \setminus \{ (0, 0) \}$, tập $A = \{ (t, 0) : t > 0 \} \cap X$ đóng trong $X$, và điểm $(-1, 0)$ có khoảng cách $1$ tới $A$ nhưng không có điểm nào của $A$ cách nó đúng $1$.
:::

::: answer chk:anrs-ar-ae
1. Bây giờ $j(x)(z) = d(x, z) - d(q, z)$. Vậy $j(p) = (0 - 1, \, 1 - 0) = (-1, 1)$ và $j(q) = (0, 0)$. Khoảng cách giữa chúng vẫn bằng $1$.
2. Không. Lấy $X = [0, 1]$, $A = \{ 0, 1 \}$ và $f(0) = 0$, $f(1) = 1$. Một phép mở rộng $F \colon [0, 1] \to K$ có ảnh liên thông trong $\mathbb{R}$ chứa $0$ và $1$. Một tập con liên thông của $\mathbb{R}$ là một khoảng, nên ảnh chứa $3/4$. Nhưng $3/4 \notin K$. Vậy $f$ không có phép mở rộng nào, và $K$ không phải là một AE, nên không phải là một AR.
3. Định nghĩa của một ANE chỉ đòi hỏi một tập mở $U$ với $A \subseteq U$ và một ánh xạ trên $U$ mở rộng $f$. Với $A = \emptyset$, tập $U = \emptyset$ và ánh xạ rỗng thỏa điều này.
:::

::: answer chk:anrs-examples
1. Nó là một tập mở của AR $\mathbb{R}^2$, nên nó là một ANR (@prop:anrs-permanence). Nó không phải là một AR. Ánh xạ $x \mapsto \tfrac32 x / |x|$ là một phép co rút của hình vành khăn lên đường tròn $|x| = 3/2$. Nếu hình vành khăn là một AR thì đường tròn này là một AR theo phần 2 của @prop:anrs-permanence, trái với ví dụ mẫu thứ nhất của @sec:anrs-examples.
2. Ánh xạ $r_k$ đẩy các điểm của đơn hình mở của $\tau_k$ vào biên của nó. Điều này cần $\sigma_k \subseteq P_{k - 1}$, nên các đơn hình lớn hơn chứa $\tau_k$ phải đã bị bỏ đi trước đó. Thứ tự chiều giảm dần bảo đảm điều đó.
3. Có. Đường tròn là một ANR, nên tích $S^1 \times S^1$ là một ANR (@prop:anrs-permanence, phần 3).
:::

::: answer chk:anrs-borsuk
1. Cho $F \colon X \to Y$ mở rộng $f$ và cho $h \colon A \times I \to Y$ là một đồng luân từ $f$ tới $f'$. @thm:anrs-homotopy-extension cho một $H$ với $H(\cdot, 0) = F$ và $H = h$ trên $A \times I$. Khi đó $H(\cdot, 1)$ mở rộng $f'$.
2. Ánh xạ $G$ chỉ được xác định trên $U$. Với $x \notin N$, các điểm $(x, s)$ với $s > 0$ không nhất thiết nằm trong $U$, nhưng $(x, 0)$ nằm trong $Z \subseteq U$.
3. Mỗi $\varepsilon \le 2$ đều dùng được. Nếu $|f(t) - g(t)| < 2$ thì hai điểm này không xuyên tâm đối, nên đoạn thẳng nối chúng không đi qua $0$, và $H(t, s) = \frac{(1 - s) f(t) + s g(t)}{|(1 - s) f(t) + s g(t)|}$ là một đồng luân. Đây là @exr:anrs-close-sphere với $n = 1$.
:::

::: answer chk:anrs-domination
1. Có. Chứng minh cần $\tilde\psi(t) \in B_C(z, \eta)$, và nó nhận được $\lVert \tilde\psi(t) - z \rVert < \delta$. Mỗi $\delta \le \eta$ đều cho điều này. Thừa số $\frac12$ chỉ để dư chỗ.
2. Không gian $\mathbb{R}$ là một AR theo phần 1 của @thm:anrs-polyhedra, và ánh xạ $x \mapsto x + 1$ không có điểm bất động.
3. Mệnh đề không áp dụng được. Không gian cái lược không phải là một ANR (@sec:anrs-examples), nên nó không phải là một AR, và mệnh đề không nói gì về các ánh xạ của nó.
:::

::: answer chk:anrs-earring
1. Ánh xạ $\rho_n \circ \ell_S$ chạy $\gamma_k$ trên $J_k$ với các $k \in S$ có $k \le n$, và là hằng ở những chỗ khác. Theo @lem:fgrp-reparametrize, lớp của nó là tích của các $a_k$ này theo thứ tự tăng dần của $k$. Chẳng hạn, với tập các số lẻ và $n = 4$, lớp này là $a_1 a_3$.
2. Nó chuyển động trên $J_2 = [\tfrac12, \tfrac34]$, và trên đó nó chạy một lần quanh $C_2$. Theo @lem:fgrp-reparametrize, lớp của nó là lớp của $\gamma_2$.
3. Có. Mỗi $C_n \setminus \{ 0 \}$ mở trong $W \setminus \{ 0 \}$, vì phần bù của nó trong không gian này là tập đóng gồm các đường tròn khác bỏ đi $0$. Vậy $W \setminus \{ 0 \}$ là hợp rời của các cung mở $C_n \setminus \{ 0 \}$, và mỗi cung đồng phôi với $\mathbb{R}$. Vậy $W \setminus \{ 0 \}$ đồng phôi với tập gồm các đường thẳng $\{ n \} \times \mathbb{R}$, $n \ge 1$, trong $\mathbb{R}^2$. Ánh xạ $(x, y) \mapsto (n, y)$ trên dải $|x - n| < \tfrac13$ là một phép co rút của hợp các dải mở này lên tập đó, nên tập đó là một ANR theo @prop:anrs-permanence.
:::

::: answer chk:anrs-next
1. Đoạn $[0, 1]$. Nó là một AR theo @thm:anrs-polyhedra, và khi bỏ điểm $\tfrac12$ đi thì phần còn lại không liên thông. Khi bỏ một điểm bất kỳ của $Q$ đi thì phần còn lại vẫn liên thông. Cho $q \in Q$ và $x, y \in Q \setminus \{ q \}$. Không gian $Q$ lồi trong $\mathbb{R}^{\mathbb{N}}$, và các đoạn thẳng trong nó là các đường đi. Nếu $q$ không nằm trên đoạn thẳng $[x, y]$ thì đoạn thẳng này nối $x$ với $y$. Trái lại, lấy $z \in Q$ không nằm trên đường thẳng qua $x$ và $y$. Đường thẳng đó chỉ gặp đường thẳng qua $x, z$ tại $x$ và chỉ gặp đường thẳng qua $z, y$ tại $y$, nên đường đi dọc $[x, z]$ rồi $[z, y]$ không đi qua $q$.
2. Một không gian khả mêtric compact $Y$ thỏa tiên đề đếm được thứ hai, nên nó nhúng được vào $Q$ (@cor:metz-separable). Ảnh compact, do đó đóng, và định nghĩa của một AR cho một phép co rút của $Q$ lên ảnh này.
:::

## Bài tập

::: solution exr:anrs-cells
Các tập $[0, 1]^n$ và $\mathbb{R}^n$ khác rỗng và lồi trong không gian định chuẩn $\mathbb{R}^n$, nên chúng là các AR theo phần 1 của @thm:anrs-polyhedra. Một không gian đồng phôi với một AR là một AR (@sec:anrs-definitions).
:::

::: solution exr:anrs-spheres
Tập $\mathbb{R}^{n + 1} \setminus \{ 0 \}$ mở trong AR $\mathbb{R}^{n + 1}$, và $x \mapsto x / |x|$ là một phép co rút của tập này lên $S^n$. Vậy $S^n$ là một ANR theo phần 1 của @prop:anrs-permanence. Mặt cầu $S^n$ là một tập đóng của không gian khả mêtric $D^{n + 1}$, và theo phần 1 của @cor:exc-brouwer nó không phải là một co rút của $D^{n + 1}$. Vậy $S^n$ không phải là một AR.
:::

::: solution exr:anrs-finite-sets
Cho $Y$ hữu hạn. Mêtric của nó là rời rạc, nên một ánh xạ vào $Y$ liên tục khi các thớ của nó mở. Cho $A \subseteq X$ là một tập đóng và $f \colon A \to Y$ là một ánh xạ. Nếu $A = \emptyset$ thì lấy $U = \emptyset$. Trái lại, các thớ $A_y = f^{-1}(y)$ với $y \in f(A)$ là hữu hạn tập đóng khác rỗng rời nhau của $X$. Cho $U_y$ là tập các điểm $x$ với $d(x, A_y) < d(x, A \setminus A_y)$, và cho $U_y = X$ nếu $A = A_y$. Mỗi $U_y$ mở và chứa $A_y$, vì $A \setminus A_y$ đóng. Nếu $x \in U_y \cap U_z$ với $y \ne z$ trong $f(A)$ thì $d(x, A_y) < d(x, A_z) < d(x, A_y)$, vì $A_z \subseteq A \setminus A_y$ và $A_y \subseteq A \setminus A_z$. Vậy các tập $U_y$ rời nhau, và ánh xạ bằng $y$ trên $U_y$ mở rộng $f$ lên tập mở $U = \bigcup_{y \in f(A)} U_y$. Vậy $Y$ là một ANE, do đó là một ANR.

Một không gian một điểm là một AR (@ex:anrs-two-retractions). Không gian rỗng không phải là một AR. Nếu $Y$ có hai điểm $p \ne q$, cho $f(0) = p$ và $f(1) = q$ trên $A = \{ 0, 1 \} \subseteq [0, 1]$. Một phép mở rộng sẽ có ảnh liên thông gồm hai điểm trong một không gian rời rạc, và điều này không thể xảy ra. Vậy $Y$ không phải là một AE, do đó không phải là một AR.
:::

::: solution exr:anrs-close-sphere
Cho $h(t, s) = (1 - s) f(t) + s g(t)$. Nếu $h(t, s) = 0$ thì $(1 - s) f(t) = - s g(t)$, và lấy chuẩn hai vế ta được $1 - s = s$. Vậy $s = \tfrac12$ và $f(t) = - g(t)$, và khi đó $|f(t) - g(t)| = 2$. Vậy $h$ không bao giờ nhận giá trị $0$, và $H = h / |h|$ là một đồng luân trong $S^n$ từ $f$ tới $g$.
:::

::: solution exr:anrs-contractible
Cho $Y$ là một AR. Nó khác rỗng, nên ta cố định một $y_0 \in Y$. Theo @thm:anrs-ar-ae, ta có thể coi $Y$ là một tập đóng của một tập lồi $C$ trong một không gian định chuẩn. Khi đó có một phép co rút $r \colon C \to Y$. Ánh xạ $H(y, s) = r((1 - s) y + s y_0)$ là một đồng luân từ $\mathrm{id}_Y$ tới ánh xạ hằng $y_0$.
:::

::: solution exr:anrs-contractible-anr
Cho $Y$ là một ANR co rút được, và cho $K \colon Y \times I \to Y$ là một đồng luân từ $\mathrm{id}_Y$ tới một ánh xạ hằng $c$. Ta chỉ ra rằng $Y$ là một AE. Cho $A \subseteq X$ là một tập đóng và cho $f \colon A \to Y$ là một ánh xạ. Khi đó $h(a, s) = K(f(a), 1 - s)$ là một đồng luân từ ánh xạ hằng $c$ tới $f$. Ánh xạ hằng $X \to Y$ với giá trị $c$ mở rộng ánh xạ đầu $h(\cdot, 0)$ của đồng luân này. Theo @thm:anrs-homotopy-extension, có một $H \colon X \times I \to Y$ với $H = h$ trên $A \times I$, và $H(\cdot, 1)$ mở rộng $f$. Vậy $Y$ là một AE, và theo @thm:anrs-ar-ae nó là một AR.
:::

::: solution exr:anrs-cantor-cone
Nón $CK$ co rút được theo @prop:htpy-cone-contractible. Nó compact và khả mêtric, chẳng hạn khi ta coi nó là tập các điểm $((1 - t) k, t)$ trong $\mathbb{R}^2$, theo lập luận của phần 4 của @thm:anrs-polyhedra. Cho $q \colon K \times I \to CK$ là ánh xạ thương. Trên $K \times [0, 1)$, nó là một phép đồng phôi lên tập mở $CK \setminus \{ o \}$, vì ở đó nó là một song ánh biến tập mở thành tập mở.

Cố định $k \in K$ và cho $U = q(K \times (\tfrac14, \tfrac34))$. Đây là một tập mở chứa $x = q(k, \tfrac12)$. Một đường đi trong $U$ là ảnh qua $q$ của một đường đi trong $K \times (\tfrac14, \tfrac34)$, và tọa độ thứ nhất của nó là một đường đi trong $K$. Tập Cantor không có đường đi nào khác hằng, vì các tập con liên thông của nó là các điểm. Vậy hai điểm của $U$ có tọa độ thứ nhất khác nhau không được nối bởi một đường đi nào trong $U$.

Cho $V \subseteq U$ là một lân cận của $x$. Nó chứa một điểm $q(k', \tfrac12)$ với $k' \ne k$, vì $k$ không phải là một điểm cô lập của $K$. Một đồng luân trong $U$ từ phép bao hàm của $V$ tới một ánh xạ hằng sẽ cho một đường đi trong $U$ từ $x$ tới $q(k', \tfrac12)$. Vậy $CK$ không co rút được địa phương, và theo @prop:anrs-locally-contractible nó không phải là một ANR.
:::

::: solution exr:anrs-nonconvex
Nếu $F \colon D^2 \to S^1$ mở rộng ánh xạ đồng nhất thì $F$ là một phép co rút của $D^2$ lên $S^1$, và @cor:fgrp-no-retraction loại trừ điều này. Nếu $F \colon D^2 \to \mathbb{R}^2$ mở rộng ánh xạ đồng nhất và không nhận giá trị $0$ thì $F / |F|$ là một phép co rút như vậy. Vậy mỗi phép mở rộng đều nhận giá trị $0$, mà $0$ không thuộc $f(A) = S^1$. Phép mở rộng Dugundji nhận giá trị trong $\operatorname{conv} S^1 = D^2$, đúng như phải thế.
:::

::: solution exr:anrs-sine
Cho $S = G \cup J$ như trong @prop:mcon-sine-curve, và giả sử $S$ là một ANR. Theo @prop:anrs-locally-contractible với $U = S$, điểm $(0, 0)$ có một lân cận $V$ cùng một đồng luân trong $S$ từ phép bao hàm của $V$ tới một ánh xạ hằng $p$. Tập $V$ chứa $(0, 0) \in J$ và các điểm $(x, \sin(1/x))$ của $G$ với $x$ nhỏ, vì $(1 / (k \pi), 0) \to (0, 0)$. Đồng luân này cho các đường đi trong $S$ từ cả hai điểm tới $p$, do đó cho một đường đi trong $S$ từ một điểm của $J$ tới một điểm của $G$. @prop:mcon-sine-curve nói rằng không có đường đi như vậy.
:::

::: solution exr:anrs-graphs
Cho $X$ là một đồ thị tôpô hữu hạn với tập đỉnh $X^0$ và tập cạnh $E$. Chia mỗi cạnh thành ba cạnh. Cụ thể, cho $S$ gồm $X^0$ cùng với hai điểm mới $p_e$ và $q_e$ cho mỗi cạnh $e$. Nếu $e$ đi từ $v$ tới $w$, cho $\{ v, p_e \}$, $\{ p_e, q_e \}$ và $\{ q_e, w \}$ là các đơn hình của $K$. Cùng với các tập một điểm, ta được một phức đơn hình hữu hạn $K$ trên $S$, kể cả khi $v = w$ hoặc khi hai cạnh có cùng các đầu mút. Cho $h_e \colon I_e \to |K|$ chạy tuyến tính từ $v$ tới $p_e$ trên $[0, \tfrac13]$, từ $p_e$ tới $q_e$ trên $[\tfrac13, \tfrac23]$ và từ $q_e$ tới $w$ trên $[\tfrac23, 1]$. Các ánh xạ $h_e$ và phép bao hàm của $X^0$ tương thích với phép dán, nên chúng cho một ánh xạ liên tục $h \colon X \to |K|$. Nó là một song ánh: nó ánh xạ $X^0$ lên các đỉnh trong $X^0$, và ánh xạ một đối một các điểm trong của $I_e$ lên $p_e$, $q_e$ và các điểm trong của ba đoạn thẳng của $e$. Không gian $X$ compact, vì nó là thương của hợp rời của hữu hạn điểm và hữu hạn đoạn, và $|K| \subseteq \mathbb{R}^S$ là Hausdorff. Vậy $h$ là một phép đồng phôi (@thm:tcpt-homeomorphism), $X$ là một đa diện hữu hạn, và theo phần 3 của @thm:anrs-polyhedra, $X$ là một ANR.

Một cây hữu hạn co rút được (@lem:htpy-tree), nên theo @exr:anrs-contractible-anr nó là một AR. Nếu một đồ thị tôpô hữu hạn liên thông không phải là một cây thì có một cạnh nào đó nằm ngoài một cây tối đại, và nhóm cơ bản của đồ thị là nhóm tự do có hạng ít nhất $1$ (@thm:svk-graph-free). Vậy đồ thị không co rút được (@cor:fgrp-contractible), và theo @exr:anrs-contractible nó không phải là một AR.
:::

::: solution exr:anrs-path-components
Cho $Y$ là một ANR, cho $y \in U$ với $U$ mở, và cho $P$ là tập các điểm của $U$ được nối với $y$ bởi một đường đi trong $U$. Với $p \in P$, @prop:anrs-locally-contractible cho một lân cận $V_p \subseteq U$ của $p$ và một đồng luân trong $U$ từ phép bao hàm của $V_p$ tới một ánh xạ hằng $c$. Mỗi $v \in V_p$ được nối với $c$ trong $U$, và $p$ cũng vậy, nên $V_p \subseteq P$. Do đó $P$ là một lân cận mở liên thông đường của $y$ trong $U$, và $Y$ liên thông đường địa phương.

Với $U = Y$, điều này chỉ ra rằng các thành phần liên thông đường của $Y$ là mở. Chúng rời nhau và phủ $Y$. Nếu $Y$ compact thì hữu hạn thành phần trong số chúng phủ $Y$, nên chỉ có hữu hạn thành phần. Mỗi thành phần là mở, nên theo phần 1 của @prop:anrs-permanence nó là một ANR.
:::

::: solution exr:anrs-earring-words
Các phép kiểm tra đều qua và không in ra gì. Một vòng lặp ngắn trên `CommutatorLoopImage(n)` với `String` cho các từ này. Với $n = 2, 3, 4$, chúng là $a_1 a_2 a_1^{-1} a_2^{-1}$, $a_1 a_2 a_1^{-1} a_3 a_2^{-1} a_3^{-1}$ và $a_1 a_2 a_1^{-1} a_3 a_2^{-1} a_4 a_3^{-1} a_4^{-1}$.

Ta chứng minh bằng quy nạp theo $n \ge 2$ rằng dạng rút gọn $w_n$ của $[a_1, a_2] \cdots [a_{n - 1}, a_n]$ là
$$ w_n = a_1 a_2 a_1^{-1} \, (a_3 a_2^{-1}) (a_4 a_3^{-1}) \cdots (a_n a_{n - 1}^{-1}) \, a_n^{-1} , $$
một từ có độ dài $3 + 2(n - 2) + 1 = 2n$. Với $n = 2$, đây là $[a_1, a_2]$. Hai chữ cái kề nhau bất kỳ có chỉ số khác nhau, nên $w_n$ là từ rút gọn. Bây giờ $w_{n + 1}$ là dạng rút gọn của $w_n a_n a_{n + 1} a_n^{-1} a_{n + 1}^{-1}$. Chữ cái cuối $a_n^{-1}$ của $w_n$ khử $a_n$, và chữ cái đứng trước nó là $a_{n - 1}^{-1}$, có chỉ số khác $n + 1$. Vậy không còn gì bị khử nữa, và $w_{n + 1}$ là $w_n$ với chữ cái cuối được thay bằng $a_{n + 1} a_n^{-1} a_{n + 1}^{-1}$. Đây là công thức với $n + 1$.
:::

::: solution exr:anrs-circle-power
Không gian $T = (S^1)^{\mathbb{N}}$ compact theo @thm:tych-tychonoff, và khả mêtric vì nó là một tích đếm được của các không gian khả mêtric. Cho $e$ là điểm có mọi tọa độ bằng $(1, 0)$, và cho $V$ là một lân cận của $e$. Nó chứa một tập mở cơ sở chỉ hạn chế các tọa độ $k < m$ với một $m$ nào đó. Vậy $V$ chứa đường tròn $T_m$ gồm các điểm có tọa độ $m$ tự do và mọi tọa độ khác bằng $(1, 0)$. Giả sử $H \colon V \times I \to T$ là một đồng luân từ phép bao hàm tới một ánh xạ hằng. Với phép chiếu $p_m$ lên tọa độ $m$, ánh xạ $(z, s) \mapsto p_m(H(z, s))$ trên $T_m \times I$ là một đồng luân từ một phép đồng phôi $T_m \to S^1$ tới một ánh xạ hằng. Vậy ánh xạ đồng nhất của $S^1$ đồng luân không, và theo @prop:htpy-nullhomotopic-extends nó mở rộng thành một phép co rút $D^2 \to S^1$, trái với @cor:fgrp-no-retraction. Vậy $T$ không co rút được địa phương tại $e$, và nó không phải là một ANR. Hãy so sánh với phần 3 của @prop:anrs-permanence: tích hữu hạn của các ANR là một ANR.
:::

::: solution exr:anrs-homology
Với $Y = \emptyset$, mọi nhóm đều bằng $0$. Trái lại, @thm:anrs-domination cho một phức hữu hạn $K$ và các ánh xạ $\varphi \colon Y \to |K|$, $\psi \colon |K| \to Y$ với $\psi \circ \varphi \simeq \mathrm{id}_Y$. Theo @lem:shom-functor và @thm:shom-homotopy-invariance, $\psi_* \circ \varphi_* = \mathrm{id}$ trên $H_q(Y)$, nên $\psi_* \colon H_q(|K|) \to H_q(Y)$ là toàn ánh. Sắp thứ tự các đỉnh của $K$. Theo @thm:shom-simplicial-singular, $H_q(|K|)$ là đồng điều của các xích đơn hình, và các nhóm xích này là nhóm abel tự do hạng hữu hạn. Một nhóm con của một nhóm abel hữu hạn sinh là hữu hạn sinh, và một nhóm thương của nó cũng vậy. Vậy $H_q(|K|)$ và ảnh $H_q(Y)$ của nó là hữu hạn sinh.
:::

::: solution exr:anrs-locally-convex
Cho $(X, d)$, $A$ và $f \colon A \to E$ như trong @thm:anrs-dugundji, với một không gian lồi địa phương $E$. Nếu $A = X$ thì lấy $F = f$. Trái lại, giữ nguyên các quả cầu $B_x$, phân hoạch đơn vị $(\varphi_x)_{x \in X \setminus A}$ và các điểm $a_x$ của chứng minh của @thm:anrs-dugundji. Chúng chỉ phụ thuộc vào $X$ và $A$. Đặt $F(y) = f(y)$ với $y \in A$ và $F(y) = \sum_{x \notin A} \varphi_x(y) \, f(a_x)$ với $y \notin A$. Với mỗi $y \notin A$, chỉ có hữu hạn số hạng khác không, nên tổng này là một tổng hữu hạn trong $E$.

*Các giá trị.* Một tập lồi chứa mỗi tổ hợp lồi của hữu hạn điểm của nó, bằng quy nạp theo số điểm. Với $y \notin A$, các hệ số $\varphi_x(y)$ đều $\ge 0$ và có tổng bằng $1$. Vậy $F(y)$ là một tổ hợp lồi của các điểm của $f(A)$, và $F(X) \subseteq \operatorname{conv} f(A)$.

*Tính liên tục trên $X \setminus A$.* Cho $y_0 \notin A$. Điểm này có một lân cận mở $N \subseteq X \setminus A$ mà trên đó chỉ có hữu hạn hàm $\varphi_{x_1}, \dots, \varphi_{x_k}$ khác không. Trên $N$ ta có $F = \sum_{i = 1}^k \varphi_{x_i} \, f(a_{x_i})$. Ánh xạ $y \mapsto \varphi_{x_i}(y) \, f(a_{x_i})$ là ánh xạ $y \mapsto (\varphi_{x_i}(y), f(a_{x_i}))$ vào $\mathbb{R} \times E$, tiếp theo là phép nhân với vô hướng, nên nó liên tục. Phép cộng $E \times E \to E$ liên tục, nên bằng quy nạp theo $k$, tổng hữu hạn này liên tục trên $N$. Tập $N$ mở trong $X$, vì $X \setminus A$ mở. Vậy $F$ liên tục tại $y_0$.

*Tính liên tục trên $A$.* Cho $a \in A$, và cho $O$ là một lân cận của $F(a) = f(a)$ trong $E$. Chọn một lân cận lồi $O' \subseteq O$ của $f(a)$. Vì $f$ liên tục tại $a$, có một $\delta > 0$ sao cho $f(b) \in O'$ với mọi $b \in A$ có $d(b, a) < \delta$. Cho $y \in X$ với $d(y, a) < \delta / 6$. Nếu $y \in A$ thì $F(y) = f(y) \in O'$, vì $d(y, a) < \delta$. Nếu $y \notin A$, cho $x$ là một điểm với $\varphi_x(y) > 0$. Đánh giá trong chứng minh của @thm:anrs-dugundji chỉ dùng mêtric của $X$, và nó cho $d(a_x, a) < 6 d(y, a) < \delta$, nên $f(a_x) \in O'$. Do đó $F(y)$ là một tổ hợp lồi của hữu hạn điểm của tập lồi $O'$, và $F(y) \in O'$. Vậy $F$ ánh xạ quả cầu $B(a, \delta / 6)$ vào $O$, và $F$ liên tục tại $a$.

Vậy $F$ là một ánh xạ, $F = f$ trên $A$ và $F(X) \subseteq \operatorname{conv} f(A)$. Chứng minh không dùng giả thiết $E$ là Hausdorff. Dugundji chứng minh định lý ở dạng này [@dugundji1951, Theorem 4.1].
:::

::: solution exr:anrs-lean
```lean
import Mathlib

example (p : Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1) :
    ∃ r : C(Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1,
      Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1),
      (∀ x, r x = p) ∧ r p = p :=
  ⟨ContinuousMap.const _ p, fun _ => rfl, rfl⟩
```

Ánh xạ hằng `ContinuousMap.const _ p` ánh xạ mỗi điểm thành `p`, nên cả hai điều kiện đều đúng nhờ `rfl`. Chúng tôi chưa chạy chứng minh này.
:::
