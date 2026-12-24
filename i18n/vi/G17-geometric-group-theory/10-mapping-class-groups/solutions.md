---
title: "Lời giải"
source: content/G17-geometric-group-theory/10-mapping-class-groups/solutions.md
source_hash: "ace5aa01"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mcgs-opening
1. Ta có $T^{-1}(\theta, t) = (\theta - t, t)$. Trên đường đi từ đường tròn ngoài đến đường tròn trong, $t$ giảm từ $1$ xuống $0$, nên góc tăng. Ai đi về phía tâm và quay theo hướng góc tăng thì rẽ phải. Vậy $T^{-1}$ rẽ phải, dù bạn đến từ phía nào.
2. Góc trên đoạn thẳng tăng từ $\theta$ đến $\theta + 3$. Vậy số nguyên đó là $3$.
:::

::: answer chk:mcgs-curves
1. Ở đây $\binom pq = \binom32$. Với $a = \binom10$, ta được $|3 \cdot 0 - 2 \cdot 1| = 2$ giao điểm, và với $b = \binom01$, ta được $|3 \cdot 1 - 2 \cdot 0| = 3$.
2. Không có. Một đường cong cắt mặt cầu thành hai đĩa. Một trong hai đĩa chứa nhiều nhất một trong ba điểm đánh dấu.
:::

::: answer chk:mcgs-definition
1. Ánh xạ $-1$ đảo ngược hướng của mỗi đường cong. Nó tác động lên $H_1(\mathbb{T})$ như $-1$, còn ánh xạ đồng nhất tác động như $1$. Tác động lên các đường cong không có hướng không thấy sự khác nhau này.
2. Hai loại. Các mảnh có giống $1$ và $3$, hoặc $2$ và $2$. Theo phần 3 của @prop:mcgs-change, các giống quyết định loại. Một mảnh có giống $0$ sẽ là một đĩa.
:::

::: answer chk:mcgs-twists
1. Ta có $T_a^3(b) = 3a + b$ và $T_a^{-1}(b) = b - a$. Theo @eq:mcgs-algebraic, chúng cắt $b$ ít nhất $3$ lần và ít nhất một lần. Công thức cho $|3| \cdot 1^2 = 3$ và $|-1| \cdot 1^2 = 1$.
2. Ta có $i(T_a^2(b), b) = 2 \cdot 3^2 = 18$.
:::

::: answer chk:mcgs-generators
1. @thm:mcgs-birman cần đặc trưng Euler âm, và $2 - 2g - n = 0$ với $(1, 0)$. Ta không mất gì, vì @thm:mcgs-torus cho trực tiếp nhóm với $(1, 1)$.
2. Hai đường cong cắt nhau hai lần, với các dấu bằng nhau. Giữa hai giao điểm, $b$ đi sang phải $1$ và đi lên $\frac12$. Một cung của $a$ đóng mảnh này lại, đi lên hoặc đi xuống. Vậy $c$ có hệ số góc $\frac11$ hoặc $\frac01$. Trong cả hai trường hợp, nó cắt $a$ đúng một lần và cắt $b$ đúng một lần.
:::

::: answer chk:mcgs-lantern
1. Cho $L$ nằm trong $S_2$. Phần còn lại có đặc trưng Euler $-2 - (-2) = 0$. Nếu mọi $d_j$ đều không tầm thường, thì không mảnh nào của phần còn lại là một đĩa, nên nó gồm hai hình vành khăn. Mỗi hình vành khăn nối hai trong các đường tròn của $L$. Nếu một hình vành khăn nối $d_2$ với $d_3$, thì đường cong $y$ tách $S_2$. Tương tự, $z$ hoặc $x$ tách mặt trong hai trường hợp kia. Vậy bảy phép xoắn này không phải tất cả đều liên hợp với nhau.
2. Một nhóm con có chỉ số $2$ là chuẩn tắc. Nhóm thương có cấp $2$, nên nó là abel, và ánh xạ đến nó không tầm thường. Điều này mâu thuẫn với @thm:mcgs-perfect.
:::

::: answer chk:mcgs-homology
1. Cho $c = b_1 - b_2$ là lớp của $c_1$. Khi đó $a_1 \cdot c = -1$, $a_2 \cdot c = 1$ và $b_1 \cdot c = b_2 \cdot c = 0$. Vậy $a_1 \mapsto a_1 - b_1 + b_2$ và $a_2 \mapsto a_2 + b_1 - b_2$, và trong cơ sở $a_1, b_1, a_2, b_2$, ma trận là
$$ \begin{pmatrix} 1 & 0 & 0 & 0 \\ -1 & 1 & 1 & 0 \\ 0 & 0 & 1 & 0 \\ 1 & 0 & -1 & 1 \end{pmatrix} . $$
2. Công thức @eq:mcgs-transvection chỉ chứa lớp của đường cong. Các phép xoắn chỉ bằng nhau nếu $a$ và $b$ đẳng luân với nhau, theo @cor:mcgs-twist-facts.
:::

::: answer chk:mcgs-graphs
1. Có sáu đỉnh. Mỗi hai điểm trong ba điểm được nối bằng một lớp các cung, và điều này cho $3$ đỉnh. Tại mỗi điểm có một lớp các vòng, tách hai điểm kia, và điều này cho thêm $3$ đỉnh.
2. Cho $\pi$ là giao điểm. Mỗi cách chọn cho một đường đi $(a, c, b)$ với một cung kỳ lân $c = [\alpha, \pi]_a \cup [\pi, \beta]_b$. Vậy bốn cách chọn cho bốn cách đi từ một đầu mút của $a$ đến $\pi$ rồi đến một đầu mút của $b$.
:::

::: answer chk:mcgs-classification
1. Vết là $6 > 2$, nên lớp này là giả Anosov. Hệ số giãn là $\frac12(6 + \sqrt{32}) = 3 + 2\sqrt2 = 5.828$.
2. Nó là khả quy, vì nó bảo toàn $a$ và $b$. Nó không tuần hoàn nếu $a$ và $b$ không đẳng luân với nhau, vì khi đó $T_a^kT_b^k = 1$ chỉ với $k = 0$, như trong chứng minh của @prop:mcgs-not-hyperbolic. Nếu chúng đẳng luân với nhau, thì lớp này là $T_a^2$, và nó cũng có cấp vô hạn.
:::

## Bài tập

::: solution exr:mcgs-slopes
Theo @prop:mcgs-torus-curves, các số là $|1 \cdot 4 - 2 \cdot 3| = 2$, $|2 \cdot 3 - 5 \cdot (-1)| = 11$ và $|5 \cdot 5 - 8 \cdot 3| = 1$.
:::

::: solution exr:mcgs-diagonal-twist
Lớp là $c = a + b$. Từ $a \cdot b = -1$ và $b \cdot a = 1$, ta được $a \cdot c = -1$ và $b \cdot c = 1$. Vậy @eq:mcgs-transvection cho $T_c(a) = a - c = -b$ và $T_c(b) = b + c = a + 2b$. Các cột của ma trận là những ảnh này:
$$ T_c = \begin{pmatrix} 0 & 1 \\ -1 & 2 \end{pmatrix} . $$
Theo cách kia, $T_c = T_aT_bT_a^{-1}$ theo @eq:mcgs-conjugation, và
$$ \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix}\begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}\begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ -1 & 2 \end{pmatrix} . $$
:::

::: solution exr:mcgs-finite-order
Các vết là $1$, $3$ và $-2$. Theo @prop:mcgs-torus-classes, ma trận thứ nhất có cấp $6$. Ma trận thứ hai có cấp vô hạn, vì $|t| > 2$. Ma trận thứ ba là $-T_a^{-1}$. Nó khác $\pm 1$, nên nó cũng có cấp vô hạn.
:::

::: solution exr:mcgs-regions
Các giao điểm và các cung giữa chúng tạo thành một đồ thị trên $S_2$. Đồ thị này có $n$ đỉnh và $2n$ cạnh, vì tại mỗi đỉnh có bốn đầu cạnh gặp nhau. Các miền là các đĩa, nên $n - 2n + F = -2$, và số miền là $F = n - 2$.

Tại mỗi góc của một miền, một cạnh trên $a$ gặp một cạnh trên $b$. Vậy các cạnh xen kẽ nhau, và số cạnh là chẵn. Một miền có hai cạnh sẽ là một đa giác hai đỉnh, nhưng các đường cong căng với nhau. Vậy mỗi đĩa có ít nhất $4$ cạnh.

Vì $F \geq 1$, ta có $n \geq 3$. Mỗi cạnh của đồ thị là cạnh của một miền hai lần, nên mọi đĩa cùng nhau có $4n$ cạnh. Với $n = 4$, có hai đĩa, và chúng có tất cả $16$ cạnh. (Thực ra $n = 3$ không xảy ra.) Tổng quát, tổng của các số cạnh trừ $4$ là $4n - 4(n - 2) = 8$.
:::

::: solution exr:mcgs-conjugation
Đặt $r(\theta, t) = (-\theta, t)$; đây là phép phản xạ của hình vành khăn. Khi đó
$$ rTr^{-1}(\theta, t) = rT(-\theta, t) = r(-\theta + t, t) = (\theta - t, t) = T^{-1}(\theta, t) . $$
Cho $\varphi$ là phép đồng phôi trong định nghĩa của $T_a$. Ánh xạ $f\varphi$ đảo ngược định hướng, nên $\psi = f\varphi r$ bảo toàn định hướng. Nó biến đường tròn giữa thành $f(a)$. Vậy ta có thể dùng $\psi$ trong định nghĩa của $T_{f(a)}$. Trên hình vành khăn, ta có
$$ fT_af^{-1} = f\varphi T\varphi^{-1}f^{-1} = \psi r^{-1}Tr\psi^{-1} = \psi T^{-1}\psi^{-1} , $$
vì $r^{-1} = r$. Ở bên ngoài, cả hai vế là ánh xạ đồng nhất. Đây là $T_{f(a)}^{-1}$.

Trên mặt xuyến, lấy $f = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, ánh xạ này bảo toàn $a$. Khi đó
$$ fT_af^{-1} = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} = \begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix} = T_a^{-1} . $$
:::

::: solution exr:mcgs-conjugate-twists
Hệ thức bện @eq:mcgs-braid-relation cho $(T_aT_b)T_a = T_bT_aT_b = T_b(T_aT_b)$. Vậy $T_b = (T_aT_b)T_a(T_aT_b)^{-1}$.

Cho $a$ và $a'$ là hai đường cong không tách bất kỳ trên $S_g$. Theo @lem:mcgs-connected, có các đường cong $a = v_0, v_1, \dots, v_m = a'$ với $i(v_j, v_{j+1}) = 1$. Các phép xoắn dọc theo hai đường cong kề nhau liên hợp với nhau, nên $T_a$ và $T_{a'}$ liên hợp với nhau. Chứng minh của bổ đề cắt các mặt và nối các điểm bằng các cung, nhưng nó không dùng @prop:mcgs-change.
:::

::: solution exr:mcgs-orders
Ma trận $1$ có cấp $1$ và $-1$ có cấp $2$. Cho $M \neq \pm 1$ có vết $t$. Theo @prop:mcgs-torus-classes, cấp là $3$, $4$ hoặc $6$ nếu $|t| < 2$, và là vô hạn nếu $|t| = 2$. Nếu $|t| > 2$, thì ma trận $M^k$ có trị riêng $\pm\lambda^k \neq \pm 1$ với $k \geq 1$, nên cấp cũng là vô hạn.

Với @eq:mcgs-torus-twists, ta tính được $T_aT_b = \begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}$ có vết $1$ và $T_aT_bT_a = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ có vết $0$. Điều này cho mọi cấp:

| Cấp | Phần tử |
| --- | --- |
| $1$ | $(T_aT_b)^6$ |
| $2$ | $(T_aT_bT_a)^2 = -1$ |
| $3$ | $(T_aT_b)^2$ |
| $4$ | $T_aT_bT_a$ |
| $6$ | $T_aT_b$ |
:::

::: solution exr:mcgs-pants
*Kế hoạch.* Ta đưa ảnh của một cung trở về cung đó bằng các phép xoắn dọc theo $d_0$ và $d_1$. Sau đó ta cắt dọc theo cung này và được một hình vành khăn.

*Ba phép xoắn sinh ra nhóm.* Cho $f$ cố định mỗi điểm của $\partial R$, và cho $e$ là một cung từ $d_0$ đến $d_1$. Cung $f(e)$ có cùng các đầu mút. Theo gợi ý, có một phép đẳng luân từ $f(e)$ đến $e$ mà trong đó các đầu mút trượt dọc theo các đường tròn. Mở rộng nó thành một họ liên tục các phép đồng phôi $H_s$ của $R$ với $H_0 = \mathrm{id}$ và $H_1(f(e)) = e$, quay các đường tròn $d_0, d_1$ và cố định $d_2$. Cuối cùng, mỗi đường tròn đã quay một số nguyên vòng, nên $H_1$ cố định $\partial R$. Trong các hình vành khăn mỏng tại $d_0$ và $d_1$, ta có thể quay ngược các phép quay này. Vậy $H_1$ đẳng luân, với biên cố định, với một tích $T_{d_0}^pT_{d_1}^q$.

Do đó $h = T_{d_0}^pT_{d_1}^qf$ biến $e$ thành một cung đẳng luân với $e$ với các đầu mút cố định. Thay đổi $h$ bằng một phép đẳng luân sao cho nó cố định mỗi điểm của $e$. Nếu ta cắt $R$ dọc theo $e$, ta được một hình vành khăn. Một trong các đường tròn biên của nó là $d_2$. Ánh xạ $h$ bảo toàn định hướng, nên nó không đổi chỗ hai phía của $e$, và nó cho một phép đồng phôi cố định biên của hình vành khăn này. Theo @prop:mcgs-annulus, phép đồng phôi này là một lũy thừa của phép xoắn, tức là $T_{d_2}^k$. Vậy $f = T_{d_0}^{-p}T_{d_1}^{-q}T_{d_2}^k$.

*Chúng độc lập.* Ba phép xoắn chỉ tác động trong các hình vành khăn rời nhau, nên chúng giao hoán. Cho $T_{d_0}^pT_{d_1}^qT_{d_2}^r = 1$. Dán một đĩa vào $d_2$. Khi đó $R$ trở thành một hình vành khăn. Phép xoắn $T_{d_2}$ trở thành $1$, và cả $T_{d_0}$ lẫn $T_{d_1}$ trở thành phép xoắn trái $T$ sinh ra $\operatorname{Mod}(A) \cong \mathbb{Z}$. Vậy $p + q = 0$. Tương tự, $p + r = 0$ và $q + r = 0$. Tổng của hai phương trình đầu trừ đi phương trình thứ ba là $2p = 0$, và do đó $p = q = r = 0$.
:::

::: solution exr:mcgs-free
Cho $X_a$ là tập các lớp đẳng luân $c$ với $i(c, b) > i(c, a)$, và $X_b$ là tập các lớp với $i(c, a) > i(c, b)$. Hai tập này rời nhau. Chúng khác rỗng: $i(a, b) = n > 0 = i(a, a)$ chứng tỏ $a \in X_a$, và tương tự $b \in X_b$.

Cho $c \in X_b$ và $k \neq 0$. Vì $T_a^k(a) = a$, ta có $i(T_a^k(c), a) = i(c, a)$. Theo @eq:mcgs-twist-formula, ta có
$$ i(T_a^k(c), b) \geq |k|\, n\, i(a, c) - i(b, c) \geq 2\, i(a, c) - i(b, c) > i(a, c) = i(T_a^k(c), a) . $$
Vậy $T_a^k(X_b) \subseteq X_a$. Đổi vai trò của $a$ và $b$, ta được $T_b^k(X_a) \subseteq X_b$. Theo @lem:hypg-ping-pong, các phép xoắn $T_a$ và $T_b$ là một cơ sở của một nhóm tự do.
:::

::: solution exr:mcgs-centre
*Kế hoạch.* Một phần tử của tâm bảo toàn mỗi đường cong. Vậy nó bảo toàn các mảnh của một phân tích thành các chiếc quần, và nó là một tích của các phép xoắn. Các đường cong cắt ngang phân tích này chứng tỏ rằng mọi số mũ đều bằng $0$.

*Nó bảo toàn mỗi đường cong.* Cho $f$ thuộc tâm, và cho $c$ là một đường cong cốt yếu. Theo @eq:mcgs-conjugation, $T_{f(c)} = fT_cf^{-1} = T_c$. Vậy $f(c)$ đẳng luân với $c$, theo @cor:mcgs-twist-facts.

*Một phân tích.* Lấy $2g - 2 \geq 4$ chiếc quần $R_0, \dots, R_{2g-3}$, với các chỉ số modulo $2g - 2$. Dán $R_j$ dọc theo một đường tròn với $R_{j+1}$, dọc theo một đường tròn với $R_{j-1}$, và dọc theo một đường tròn với $R_{j+g-1}$, sao cho kết quả có định hướng. Kết quả là mặt đóng và liên thông với đặc trưng Euler $-(2g - 2)$, nên nó là $S_g$. Cho $u_1, \dots, u_{3g-3}$ là các đường cong mà dọc theo chúng ta đã dán. Hai chiếc quần khác nhau không có cùng một tập ba đường cong, vì $g \geq 3$. Không đường cong $u_j$ nào tầm thường, và không có hai đường cong nào trong chúng đẳng luân với nhau. Nếu không, một số mảnh sẽ cùng nhau tạo thành một đĩa hoặc một hình vành khăn, nhưng đặc trưng Euler của một hợp như vậy là âm.

*Ta có thể di chuyển $f$ sao cho nó ánh xạ mỗi $u_j$ lên chính nó.* Ta làm điều này với lần lượt từng đường cong. Giả sử các đường cong đứng trước $u_j$ đã xong. Chúng rời với $u_j$ và với $f(u_j)$. Đẩy $f(u_j)$ qua các đa giác hai đỉnh cho đến khi nó rời với $u_j$. Một đa giác hai đỉnh không chứa đường cong $u_l$ nào khác, vì $u_l$ không tầm thường. Khi đó $f(u_j)$ và $u_j$ là biên của một hình vành khăn theo phần 2 của @thm:mcgs-homotopy-isotopy. Nó không chứa $u_l$ nào, vì $u_l$ không đẳng luân với $u_j$. Vậy ta có thể di chuyển $f(u_j)$ đến $u_j$ bên trong hình vành khăn này.

*Các số mũ.* Bây giờ $f$ biến mỗi $R_l$ thành một mảnh có cùng ba đường cong, nên $f(R_l) = R_l$. Ánh xạ này bảo toàn định hướng của $R_l$, nên nó bảo toàn hướng của các đường tròn biên. Do đó ta cũng có thể đạt được rằng $f$ cố định mỗi điểm của mỗi $u_j$. Theo @exr:mcgs-pants, trên mỗi $R_l$, $f$ là một tích của các phép xoắn dọc theo các đường tròn biên. Gộp lại, $f = T_{u_1}^{k_1} \cdots T_{u_{3g-3}}^{k_{3g-3}}$.

Cố định $j$. Cắt $S_g$ dọc theo mọi $u_l$ với $l \neq j$. Trong mảnh chứa $u_j$, đường cong này là cốt yếu. Theo @lem:mcgs-partner, trong mảnh này có một đường cong $v$ căng với $u_j$ và cắt nó. Đường cong này rời với các $u_l$ khác. Vậy $v = f(v) = T_{u_j}^{k_j}(v)$, và
$$ 0 = i(T_{u_j}^{k_j}(v), v) = |k_j|\, i(u_j, v)^2 . $$
Do đó $k_j = 0$ với mỗi $j$, và $f = 1$.
:::

::: solution exr:mcgs-braids
*Kế hoạch.* Điểm cuối của một chuyển động của các điểm là một lớp ánh xạ. Ta chứng tỏ rằng ánh xạ này được định nghĩa tốt, là toàn ánh và đơn ánh.

*Ánh xạ.* Cho $\gamma$ là một vòng $P_t$ với $P_0 = P_1 = P$, và cho $h_t$ thuộc về nó như trong điều đã cho. Khi đó $h_1(P) = P$. Gọi $\Psi(\gamma)$ là lớp của $h_1$ trong $\operatorname{Mod}(D)$.

Lớp này không phụ thuộc vào cách chọn $h_t$. Nếu $h_t'$ là một họ khác, thì $h_t^{-1}h_t'$ biến $P$ thành $P$ với mỗi $t$. Đây là một phép đẳng luân từ $\mathrm{id}$ đến $h_1^{-1}h_1'$ qua các ánh xạ như trong @def:mcgs-group. Lớp này cũng không phụ thuộc vào cách chọn $\gamma$ trong lớp đồng luân của nó. Với một phép đồng luân $\gamma_s$ của các vòng, điều đã cho cung cấp các ánh xạ $h_{t,s}$, và $h_{1,s}$ là một phép đẳng luân bảo toàn $P$.

*Các tích.* Cho $\gamma\gamma'$ là vòng chạy trước hết qua $\gamma$ rồi qua $\gamma'$. Các ánh xạ $h_t$, theo sau là $h'_th_1$, thuộc về nó, vì $h'_th_1(P) = h'_t(P) = P'_t$. Vậy $\Psi(\gamma\gamma') = \Psi(\gamma')\Psi(\gamma)$. Thứ tự bị đảo ngược, vì ta đọc tích của các ánh xạ từ phải sang trái và tích của các vòng từ trái sang phải. Vậy $\gamma \mapsto \Psi(\gamma)^{-1}$ là một đồng cấu $B_n \to \operatorname{Mod}(D)$.

*Toàn ánh.* Cho $f$ đại diện cho một lớp trong $\operatorname{Mod}(D)$. Nếu ta quên $P$, thì @lem:mcgs-alexander cho một phép đẳng luân $h_t$ từ $\mathrm{id}$ đến $f$ cố định biên. Khi đó $P_t = h_t(P)$ là một vòng, và $\Psi$ biến nó thành $f$.

*Đơn ánh.* Cho $\Psi(\gamma) = 1$. Khi đó có một phép đẳng luân từ $h_1$ đến $\mathrm{id}$ bảo toàn $P$. Nếu ta đi trước hết qua $h_t$ rồi qua phép đẳng luân này, thì các điểm đi theo $\gamma$ rồi đứng yên. Vậy ta có thể giả sử rằng $h_1 = \mathrm{id}$. Với $0 \leq s < 1$, đặt
$$ h_{t,s}(x) = (1 - s)\, h_t\!\left( \frac{x}{1 - s} \right) \ \text{ nếu } |x| \leq 1 - s , \qquad h_{t,s}(x) = x \ \text{ nếu } |x| \geq 1 - s , $$
và $h_{t,1} = \mathrm{id}$. Họ này liên tục theo $(t, s, x)$, cả tại $s = 1$, vì $|h_{t,s}(x) - x| \leq 2(1 - s)$. Mỗi $h_{t,s}$ là một phép đồng phôi, và $h_{0,s} = h_{1,s} = \mathrm{id}$. Vậy $t \mapsto h_{t,s}(P)$ là một vòng gồm các tập $n$ điểm với mỗi $s$. Với $s = 0$, nó là $\gamma$, và với $s = 1$, nó là hằng. Do đó $\gamma = 1$ trong $B_n$.
:::

::: solution exr:mcgs-humphries
*Kế hoạch.* Ta tính trong nhóm cơ bản của một mặt có giống $3$ và một lỗ. Nếu $h(b_i) = b_{i+2}$, thì $T_{b_{i+2}} = hT_{b_i}h^{-1}$ theo @eq:mcgs-conjugation. Vậy phép xoắn dọc theo $b_{i+2}$ là một tích của các phép xoắn dọc theo $b_i$, $b_{i+1}$ và các đường cong $a_j, c_j$. Với $i = 1, 2, \dots, g - 2$, ta được mọi phép xoắn dọc theo $b_3, \dots, b_g$.

*Mô hình.* Các đường cong $a_i, b_i, c_i, a_{i+1}, b_{i+1}, c_{i+1}, a_{i+2}, b_{i+2}$ nằm trong một phần $H \subseteq S_g$ có giống $3$ và một đường tròn biên. Ta viết $1, 2, 3$ cho các chỉ số $i, i + 1, i + 2$. Ta chọn điểm gốc trên $\partial H$, và các vòng $a_j, b_j$ là một cơ sở của nhóm tự do $\pi_1(H)$, sao cho biên là tích của các hoán tử $a_jb_ja_j^{-1}b_j^{-1}$ với $j = 1, 2, 3$. Trong từ này có đoạn $c_j = b_j^{-1}a_{j+1}b_{j+1}a_{j+1}^{-1}$. Vậy vòng $c_j$ chạy dọc theo một đoạn của biên và là vòng đơn. Cùng với $b_j$ và $b_{j+1}$, nó là biên của một chiếc quần, như trong @fig:mcgs-chain. Như trong @alg:mcgs-twist, các phép xoắn trái thay đổi các chữ cái sau đây, và mọi chữ cái khác không đổi:

| Phép xoắn | Các ảnh |
| --- | --- |
| $T_{a_j}$ | $b_j \mapsto b_ja_j$ |
| $T_{b_j}$ | $a_j \mapsto a_jb_j^{-1}$ |
| $T_{c_j}$ | $a_j \mapsto a_jc_j$, $\ b_j \mapsto c_j^{-1}b_jc_j$, $\ a_{j+1} \mapsto c_j^{-1}a_{j+1}$ |

Mọi ánh xạ này bảo toàn từ của biên.

*Tích.* Bắt đầu với $b_1$. Ta viết các đường cong dưới dạng các từ cyclic, theo hướng thuận tiện nhất.

| Phép xoắn | Ảnh | Phép xoắn | Ảnh |
| --- | --- | --- | --- |
| $a_1$ | $a_1b_1$ | $c_1$ | $a_1b_1^{-1}a_2b_2a_2^{-1}a_3$ |
| $c_1$ | $a_1a_2b_2a_2^{-1}$ | $a_2$ | $a_1b_1^{-1}a_2b_2a_3$ |
| $a_2$ | $a_1a_2b_2$ | $a_1$ | $b_1^{-1}a_2b_2a_3$ |
| $b_2$ | $a_1a_2$ | $c_1$ | $a_2a_3$ |
| $c_2$ | $a_1a_2b_2^{-1}a_3b_3a_3^{-1}$ | $b_2$ | $a_2b_2^{-1}a_3$ |
| $a_3$ | $a_1a_2b_2^{-1}a_3b_3$ | $a_2$ | $b_2^{-1}a_3$ |
| $a_2$ | $a_1b_2^{-1}a_3b_3$ | $c_2$ | $a_3^{-1}b_3$ |
| $c_2$ | $a_1a_3$ | $a_3$ | $b_3$ |

Đọc nửa trái trước, từ trên xuống dưới, rồi đến nửa phải. Vậy tích
$$ h = T_{a_3}T_{c_2}T_{a_2}T_{b_2}T_{c_1}T_{a_1}T_{a_2}T_{c_1} \cdot T_{c_2}T_{a_2}T_{a_3}T_{c_2}T_{b_2}T_{a_2}T_{c_1}T_{a_1} $$
biến $b_1$ thành một đường cong đồng luân với $b_3$, sai khác hướng. Theo @thm:mcgs-homotopy-isotopy, nó đẳng luân với $b_3$. Trong các đường cong $b_j$, chỉ có $b_2$ xuất hiện trong $h$, như đã khẳng định.

Đường cong ở giữa $a_1a_3$ đi quanh lỗ thứ nhất và lỗ thứ ba. Nó giải thích cách chọn $h$: nửa sau của đường đi là nửa đầu, được phản xạ và chạy ngược lại. Kiểm thử `TestHumphries` trong `examples/G17/mapping_class` lặp lại phép tính này, và nó kiểm tra rằng $hT_{b_1} = T_{b_3}h$ trên mọi chữ cái.
:::

::: solution exr:mcgs-growth
Các từ trở nên quá dài, nên ta chỉ giữ lớp $pa + qb$. Theo @prop:mcgs-torus-curves, đường cong có $|q|$ giao điểm với $a$. Phép xoắn $T_a$ cộng $q$ vào $p$, và $T_b$ trừ $p$ khỏi $q$.

```go file=examples/G17/mapping_class/growth.go region=growth
// Growth starts with the curve a, applies random twists, and returns the number of digits of the
// intersection number with a after each 100 steps. The curve has the class p*a + q*b.
func Growth(seed int64, steps int) []int {
    rng := rand.New(rand.NewSource(seed))
    p, q := big.NewInt(1), big.NewInt(0)
    var digits []int
    for i := 1; i <= steps; i++ {
        switch rng.Intn(4) {
        case 0:
            p.Add(p, q) // the twist about a
        case 1:
            p.Sub(p, q)
        case 2:
            q.Sub(q, p) // the twist about b
        case 3:
            q.Add(q, p)
        }
        if i%100 == 0 {
            digits = append(digits, len(new(big.Int).Abs(q).String()))
        }
    }
    return digits
}
```

Kết quả với hạt giống (seed) $1$ là:

| Số bước | $100$ | $200$ | $300$ | $400$ | $500$ | $600$ | $700$ | $800$ | $900$ | $1000$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số chữ số của $i(\cdot, a)$ | $6$ | $10$ | $12$ | $13$ | $19$ | $24$ | $29$ | $33$ | $36$ | $41$ |

Số chữ số tăng gần như tỉ lệ với số bước, với khoảng $4$ chữ số cho $100$ bước. Vậy số giao tăng theo hàm mũ, với hệ số khoảng $1.1$ mỗi bước. Thí nghiệm này không phải là một chứng minh. Với các hạt giống $2$ và $3$, cuối cùng bạn được $53$ và $40$ chữ số.
:::

::: solution exr:mcgs-lean
Mọi thành phần đều là số nguyên cụ thể, nên Lean có thể quyết định cả hai phương trình bằng tính toán. Định lý cuối cùng nói rằng không lũy thừa nhỏ hơn nào thỏa mãn.

```lean
def Ta : Matrix (Fin 2) (Fin 2) ℤ := !![1, 1; 0, 1]
def Tb : Matrix (Fin 2) (Fin 2) ℤ := !![1, 0; -1, 1]

theorem braid : Ta * Tb * Ta = Tb * Ta * Tb := by decide

theorem order_six : (Ta * Tb) ^ 6 = 1 := by decide

theorem order_six_least : ∀ k ∈ Finset.Icc 1 5, (Ta * Tb) ^ k ≠ 1 := by decide
```
:::
