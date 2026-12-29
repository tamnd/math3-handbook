---
title: "Vô nghiệm mạnh và vô nghiệm yếu"
source: content/C17-convex-analysis/09-conic-duality/03-cdfr-infeasible.md
source_hash: "94ba46c5"
translator: agent
reviewed_by: ""
---

Ma trận
$$ \begin{bmatrix} 0 & 1 \\ 1 & y \end{bmatrix} $$
không bao giờ nửa xác định dương, vì nó có một số không trên đường chéo và một phần tử khác không trong cùng hàng. Nhưng các trị riêng của nó là $\big( y \pm \sqrt{y^2 + 4} \big)/2$, và trị riêng âm bằng $-2/\big( y + \sqrt{y^2 + 4} \big)$. Trị riêng này dần tới $0$ khi $y \to \infty$. Vậy khoảng cách từ ma trận tới $\mathbb{S}^2_+$ dần tới $0$, và đường thẳng gồm các ma trận này đến gần nón bao nhiêu cũng được mà không cắt nón (@fig:cdfr-weak). Không chứng chỉ nào chứng minh được rằng một quy hoạch không có điểm chấp nhận được, nếu một thay đổi nhỏ của dữ liệu tạo ra một điểm như vậy. Mục này tách hai trường hợp đó.

::: figure fig:cdfr-weak {fig=c17-cdfr-weak width=0.6}
Mặt phẳng của các ma trận $\left[\begin{smallmatrix} a & 1 \\ 1 & c \end{smallmatrix}\right]$. Nón $\mathbb{S}^2_+$ cắt mặt phẳng này theo miền tô màu $a c \ge 1$, $a > 0$. Đường thẳng $a = 0$ gồm các ma trận của đoạn mở đầu, với $c = y$, không cắt miền đó, nhưng khoảng cách từ nó tới miền dần tới $0$.
:::

::: theorem thm:cdfr-alternative (Bổ đề Farkas cho nón) {lean="none: Mathlib có ProperCone.hyperplane_separation' nhưng không có dạng với bao đóng của ảnh"}
Cho $K \subseteq E$ là một nón lồi đóng, $A \colon E \to F$ tuyến tính và $b \in F$. Xét các hệ
$$ \text{(I)} \ \ A x = b , \ x \in K ; \qquad \text{(II)} \ \ A^* y \in K^* , \ \langle b, y \rangle < 0 . $$

1. Nhiều nhất một trong hai hệ (I) và (II) có nghiệm.
2. (II) không có nghiệm khi và chỉ khi $b \in \operatorname{cl} A(K)$.
3. Nếu $A(K)$ đóng, thì đúng một trong hai hệ (I) và (II) có nghiệm.
:::

::: proof
1. Nếu $x$ là nghiệm của (I) và $A^* y \in K^*$, thì $\langle b, y \rangle = \langle x, A^* y \rangle \ge 0$.
2. Theo @thm:csep-farkas, $b \in \operatorname{cl} A(K)$ khi và chỉ khi $\langle b, y \rangle \ge 0$ với mỗi $y$ có $A^* y \in K^*$. Điều này nói rằng (II) không có nghiệm.
3. Nếu $A(K)$ đóng và (II) không có nghiệm, thì $b \in A(K)$ theo phần 2, nên (I) có nghiệm. Cùng với phần 1, ta được đúng một hệ có nghiệm.
:::

Tính đóng chỉ được dùng ở phần 3. @ex:csep-image-not-closed cho một nón Lorentz và một ánh xạ với $b \in \operatorname{cl} A(K) \setminus A(K)$, và khi đó không hệ nào có nghiệm.

::: lemma lem:cdfr-distance (Khoảng cách và bao đóng) {lean="none: Mathlib không có phát biểu về khoảng cách từ một không gian con afin tới một nón"}
Cho $V = \{ x : A x = b \}$ khác rỗng. Khi đó $\inf \{ \lVert v - k \rVert : v \in V , \ k \in K \} = 0$ khi và chỉ khi $b \in \operatorname{cl} A(K)$.
:::

::: proof
Nếu $v_j - k_j \to 0$ với $v_j \in V$ và $k_j \in K$, thì $A k_j = b - A(v_j - k_j) \to b$. Ngược lại, giả sử $A k_j \to b$ với $k_j \in K$. Ánh xạ $A$ là một song ánh từ $(\ker A)^\perp$ lên $\operatorname{range} A$. Gọi $A^+$ là ánh xạ ngược của nó, một ánh xạ tuyến tính với $\lVert A^+ u \rVert \le \gamma \lVert u \rVert$ cho một $\gamma$ nào đó. Vì $V \ne \emptyset$, ta có $b \in \operatorname{range} A$. Khi đó $v_j = k_j + A^+ (b - A k_j)$ nằm trong $V$, và $\lVert v_j - k_j \rVert \le \gamma \lVert b - A k_j \rVert \to 0$.
:::

Ta viết $\operatorname{dist}(V, K)$ cho infimum này, với quy ước $\operatorname{dist}(\emptyset, K) = +\infty$.

::: definition def:cdfr-weak-infeasibility (Vô nghiệm yếu và vô nghiệm mạnh) {lean="none: Mathlib không có các quy hoạch nón"}
Giả sử hệ (I) không có nghiệm. Ta nói hệ đó **vô nghiệm yếu** nếu $\operatorname{dist}(V, K) = 0$, và *vô nghiệm mạnh* nếu $\operatorname{dist}(V, K) > 0$, trong đó $V = \{ x : A x = b \}$ có thể rỗng. Quy hoạch (P) được gọi cùng tên với hệ (I) của nó. Quy hoạch (D) vô nghiệm yếu hay vô nghiệm mạnh khi $(c + \operatorname{range} A^*) \cap K^* = \emptyset$ và $\operatorname{dist}(c + \operatorname{range} A^*, K^*)$ tương ứng bằng $0$ hay dương.
:::

Nếu $V = \emptyset$, thì $b \notin \operatorname{range} A$, và $\operatorname{range} A$ là một tập đóng chứa $A(K)$. Cùng với @lem:cdfr-distance, ta được: (I) vô nghiệm mạnh khi và chỉ khi $b \notin \operatorname{cl} A(K)$, và vô nghiệm yếu khi và chỉ khi $b \in \operatorname{cl} A(K) \setminus A(K)$. Vậy tính vô nghiệm yếu cần một ảnh không đóng.

::: corollary cor:cdfr-certificate (Chứng chỉ của tính vô nghiệm mạnh) {lean="none: Mathlib không có các quy hoạch nón"}
1. Hệ (I) vô nghiệm mạnh khi và chỉ khi (II) có một nghiệm $y$. Khi đó $A^* y \ne 0$ hoặc $V = \emptyset$, và $\operatorname{dist}(V, K) \ge -\langle b, y \rangle / \lVert A^* y \rVert$ khi $A^* y \ne 0$.
2. Quy hoạch (D) vô nghiệm mạnh khi và chỉ khi có $x \in K$ với $A x = 0$ và $\langle c, x \rangle < 0$.
:::

::: proof
1. Sự tương đương suy ra từ phần 2 của @thm:cdfr-alternative và nhận xét ở trên. Cho $y$ là một nghiệm của (II). Nếu $v \in V$, thì $\langle v, A^* y \rangle = \langle b, y \rangle < 0$, nên $A^* y \ne 0$. Với $v \in V$ và $k \in K$, ta có $\langle v - k, A^* y \rangle = \langle b, y \rangle - \langle k, A^* y \rangle \le \langle b, y \rangle$. Theo bất đẳng thức Cauchy-Schwarz, $\lVert v - k \rVert \, \lVert A^* y \rVert \ge -\langle b, y \rangle$.
2. Đặt $N = \ker A = (\operatorname{range} A^*)^\perp$, và gọi $P_N \colon E \to N$ là phép chiếu trực giao. Khi đó $c + \operatorname{range} A^* = \{ s : P_N s = P_N c \}$. Vậy (D) là hệ (I) cho nón $K^*$, ánh xạ $P_N$ và điểm $P_N c$. Toán tử liên hợp của $P_N$ là phép nhúng $N$ vào $E$, và $K^{**} = K$. Vậy hệ (II) ứng với hệ này đòi hỏi một $x \in N \cap K$ với $\langle P_N c, x \rangle = \langle c, x \rangle < 0$. Phần 1 cho kết luận.
:::

::: example ex:cdfr-weak (Một hệ vô nghiệm yếu)
Các ma trận của đoạn mở đầu là $C - y A_1$ với $C = E_{12} + E_{21}$ và $A_1 = -E_{22}$, nên đây là ràng buộc của (D). Ta đã thấy ràng buộc này không có nghiệm và có khoảng cách $0$, nên nó vô nghiệm yếu. Phần 2 của @cor:cdfr-certificate cũng cho kết quả đó: một chứng chỉ phải là một $X \succeq 0$ với $X_{22} = 0$ và $2 X_{12} < 0$, nhưng $X_{22} = 0$ buộc $X_{12} = 0$.
:::

Quy hoạch (P) thuộc một trong bốn loại. Nó thuộc loại F nếu nó có điểm chấp nhận được và $p$ hữu hạn, và loại U nếu nó có điểm chấp nhận được và $p = -\infty$. Nó thuộc loại W nếu nó vô nghiệm yếu, và loại S nếu nó vô nghiệm mạnh. Quy hoạch (D) có cùng bốn loại, với U ứng với $d = +\infty$.

::: proposition prop:cdfr-kinds (Các loại của một cặp) {lean="none: Mathlib không có các quy hoạch nón"}
Trong $16$ cặp loại của (P) và (D), năm cặp (F, U), (U, F), (U, U), (S, F) và (F, S) không bao giờ xảy ra. Mỗi cặp trong $11$ cặp còn lại xảy ra với một nón lồi đóng nào đó.
:::

::: proof
Nếu cả hai phía chấp nhận được, thì $p \ge d$ theo đối ngẫu yếu, nên $p$ và $d$ hữu hạn. Điều này loại trừ (F, U), (U, F) và (U, U). Giả sử (P) vô nghiệm mạnh, với một nghiệm $y'$ của (II), và giả sử $y_0$ chấp nhận được cho (D). Khi đó $c - A^*(y_0 - t y') = (c - A^* y_0) + t A^* y' \in K^*$ với $t \ge 0$, và $\langle b, y_0 - t y' \rangle \to +\infty$. Vậy (D) thuộc loại U, và điều này loại trừ (S, F). Tương tự, một điểm $x'$ như ở phần 2 của @cor:cdfr-certificate và một điểm chấp nhận được $x_0$ cho các điểm chấp nhận được $x_0 + t x'$ có giá trị dần tới $-\infty$. Điều này loại trừ (F, S).

Với $11$ cặp còn lại, ta đưa ra các ví dụ. Trước hết lấy $K = \mathbb{R}_+$ và $E = F = \mathbb{R}$.

1. $A = 1$, $b = 1$, $c = 1$ cho (F, F), với $p = d = 1$.
2. $A = 0$, $b = 1$: khi đó $V = \emptyset$. Với $c = -1$, (D) đòi hỏi $-1 \ge 0$, nên nó vô nghiệm mạnh, và cặp là (S, S). Với $c = 1$, mỗi $y$ đều chấp nhận được, và cặp là (S, U).
3. $A = 0$, $b = 0$, $c = -1$ cho (U, S).

Bây giờ lấy $K = \mathbb{L}^3 = \{ x \in \mathbb{R}^3 : x_3 \ge (x_1^2 + x_2^2)^{1/2} \}$, một nón tự đối ngẫu.

4. Đặt $A x = (x_3 - x_1, x_2)$ và $b = (0, 1)$. Theo @ex:csep-image-not-closed, $b \in \operatorname{cl} A(K) \setminus A(K)$, nên (P) vô nghiệm yếu. Ở đây $c - A^* y = c + (y_1, -y_2, -y_1)$. Với $c = 0$, vectơ này nằm trong $K$ chỉ khi $y_1 \le 0$ và $y_1^2 \ge y_1^2 + y_2^2$, nên $y_2 = 0$ và $d = 0$: cặp là (W, F). Với $c = e_3$, điều kiện là $1 - 2 y_1 \ge y_2^2$, và cho $y_1 \to -\infty$ ta được $d = +\infty$: cặp là (W, U).
5. Đặt $F = \mathbb{R}$, $A x = -x_2 - x_3$ và $c = e_1$. Khi đó $c - A^* y = (1, y, y)$, và vectơ này không bao giờ nằm trong $K$. Khoảng cách từ nó tới điểm $(1, y, (1 + y^2)^{1/2})$ của $K$ dần tới $0$, nên (D) vô nghiệm yếu. Với $b = 0$, một $x$ chấp nhận được có $x_3 = -x_2$, nên $x_3 \ge (x_1^2 + x_3^2)^{1/2}$ buộc $x_1 = 0$, và $p = 0$: cặp là (F, W). Với $b = -1$, các điểm với $x_2 = 1 - x_3$ và $2 x_3 - 1 \ge x_1^2$ đều chấp nhận được, nên $p = -\infty$: cặp là (U, W).
6. Từ hai cặp trên các nón $K_1$ và $K_2$, lấy $K_1 \times K_2$, $A = A_1 \times A_2$, $b = (b_1, b_2)$ và $c = (c_1, c_2)$. Bình phương khoảng cách từ $V_1 \times V_2$ tới $K_1 \times K_2$ bằng tổng bình phương của hai khoảng cách. Vậy loại của tích là S nếu một thừa số thuộc loại S; nếu không, là W nếu một thừa số thuộc loại W; nếu không nữa, là U nếu một thừa số thuộc loại U; và là F trong trường hợp còn lại. Với (D) cũng vậy. Tích của (W, F) với (F, W), của (W, F) với (U, S), và của (F, W) với (S, U) lần lượt cho (W, W), (W, S) và (S, W).
:::

Bảng sau tóm tắt kết quả. Các hàng là các loại của (P), các cột là các loại của (D), và mỗi số chỉ một ví dụ trong chứng minh.

| (P), (D) | F | U | W | S |
|---|---|---|---|---|
| F | 1 | không | 5 | không |
| U | không | không | 5 | 3 |
| W | 4 | 4 | 6 | 6 |
| S | không | 2 | 6 | 2 |

::: check chk:cdfr-infeasible
1. Tính khoảng cách từ $\left[\begin{smallmatrix} 0 & 1 \\ 1 & 3 \end{smallmatrix}\right]$ tới $\mathbb{S}^2_+$ theo chuẩn $\lVert X \rVert = \langle X, X \rangle^{1/2}$.
2. Hãy tìm một nghiệm của (II) cho hệ $x \in \mathbb{R}^2_+$, $x_1 + x_2 = -1$, và cận của @cor:cdfr-certificate.
3. Trong ví dụ 4 với $c = 0$, những $y$ nào là nghiệm của (D)?
:::
