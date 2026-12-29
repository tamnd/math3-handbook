---
title: "Khi nào ảnh của một nón là tập đóng?"
source: content/C17-convex-analysis/09-conic-duality/04-cdfr-closed.md
source_hash: "621150cf"
translator: agent
reviewed_by: ""
---

Đặt $L = \mathbb{L}^3$ và $A x = (x_3 - x_1, x_2)$, như trong @ex:csep-image-not-closed. Ảnh $A(L)$ là nửa mặt phẳng mở $u > 0$ cùng với gốc tọa độ, và nó không đóng (@fig:cdfr-closed). Hạt nhân của $A$ là đường thẳng qua $(1, 0, 1)$, và nó cắt $L$ theo một tia nằm trên biên của $L$. Các điểm của $L$ ở xa dọc theo tia này có ảnh gần đường thẳng $u = 0$, nhưng ngoài gốc tọa độ, không điểm nào có ảnh nằm trên đường thẳng đó. Mục này chứng minh rằng chỉ một tia như vậy mới có thể gây ra trục trặc, và liên hệ tính đóng của một nón đi kèm với khe đối ngẫu.

::: figure fig:cdfr-closed {fig=c17-cdfr-closed width=0.85}
Trái: nón Lorentz $L$ với tia $\ker A \cap L$ trên biên của nó, và các điểm $x(s) = (s, 1, \sqrt{s^2 + 1})$ của $L$, có ảnh dần tới $(0, 1)$ khi $s$ tăng. Phải: ảnh $A(L)$, nửa mặt phẳng mở $u > 0$ cùng với gốc tọa độ. Trục nét đứt $u = 0$ nằm trong bao đóng của $A(L)$, và chỉ điểm $0$ của trục nằm trong $A(L)$.
:::

::: proposition prop:cdfr-closed-image (Một ảnh đóng) {lean="none: Mathlib có PointedCone.map nhưng không có tiêu chuẩn về tính đóng của ảnh của các nón"}
Cho $K \subseteq E$ là một nón lồi đóng và $A \colon E \to F$ tuyến tính. Nếu $N = \ker A \cap K$ là một không gian con tuyến tính, thì $A(K)$ đóng.
:::

::: proof
Với $k \in K$ và $n \in N$, ta có $k + n = 2 \big( \frac12 k + \frac12 n \big) \in K$, nên $K + N = K$. Gọi $P$ là phép chiếu trực giao lên $N^\perp$, và đặt $K' = K \cap N^\perp$, một nón lồi đóng. Với $k \in K$, ta có $k - P k \in N$, và $N$ là một không gian con, nên $P k = k - (k - P k) \in K + N = K$. Do đó $P k \in K'$, và $A P k = A k$. Vậy $A(K) = A(K')$. Ngoài ra $\ker A \cap K' = N \cap N^\perp = \{ 0 \}$. Theo @cor:csep-closed-image, $A(K')$ đóng.
:::

Nón $K$ có thể chứa các đường thẳng, như $K = \mathbb{R} \times \mathbb{R}_+$ với $A x = x_2$, khi đó $N = \mathbb{R} \times \{ 0 \}$. Chiều ngược lại không còn đúng: với $K = \mathbb{R}^2_+$ và $A x = x_1$, tập $N = \{ 0 \} \times \mathbb{R}_+$ không phải là không gian con, nhưng $A(K) = \mathbb{R}_+$ đóng.

Bây giờ ta liên hệ tính đóng với đối ngẫu. Đặt
$$ M = \{ (A x, \langle c, x \rangle + s) : x \in K , \ s \ge 0 \} \subseteq F \times \mathbb{R} , $$ {#eq:cdfr-value-cone}
là ảnh của $K \times \mathbb{R}_+$ qua ánh xạ $(x, s) \mapsto (A x, \langle c, x \rangle + s)$. Một điểm $(b, t)$ nằm trong $M$ khi và chỉ khi có một điểm chấp nhận được $x$ của (P) với $\langle c, x \rangle \le t$.

::: lemma lem:cdfr-value-closure (Bao đóng của nón giá trị) {lean="none: Mathlib không có các quy hoạch nón"}
Một điểm $(b, t)$ nằm trong $\operatorname{cl} M$ khi và chỉ khi $b \in \operatorname{cl} A(K)$ và $t \ge d$.
:::

::: proof
Toán tử liên hợp của $T(x, s) = (A x, \langle c, x \rangle + s)$ là $T^*(y, \sigma) = (A^* y + \sigma c, \sigma)$, và $(K \times \mathbb{R}_+)^* = K^* \times \mathbb{R}_+$. Theo @thm:csep-farkas, $(b, t) \in \operatorname{cl} M$ khi và chỉ khi $\langle b, y \rangle + \sigma t \ge 0$ với mọi $(y, \sigma)$ có $\sigma \ge 0$ và $A^* y + \sigma c \in K^*$. Với $\sigma = 0$, điều này nói rằng $b \in \operatorname{cl} A(K)$, lại theo @thm:csep-farkas. Với $\sigma > 0$, ta có thể chia để có $\sigma = 1$ và đặt $y = -y'$. Khi đó điều kiện nói rằng $t \ge \langle b, y' \rangle$ với mỗi $y'$ có $c - A^* y' \in K^*$, tức là $t \ge d$.
:::

::: theorem thm:cdfr-closed-gap (Tính đóng và khe đối ngẫu) {lean="none: Mathlib không có các quy hoạch nón"}
Giả sử (P) chấp nhận được hoặc vô nghiệm yếu. Khi đó các điều sau tương đương.

1. $p = d$, và (P) có nghiệm khi $p$ hữu hạn.
2. Mỗi điểm của $\operatorname{cl} M$ có dạng $(b, t)$ đều nằm trong $M$.

Cụ thể, nếu $d$ hữu hạn, thì 1 và 2 nói rằng $(b, d) \in M$. Nếu $d = +\infty$, thì 1 và 2 đều đúng. Nếu $d = -\infty$, thì chúng nói rằng $\{ b \} \times \mathbb{R} \subseteq M$.
:::

::: proof
Đặt $R = \{ t : (b, t) \in \operatorname{cl} M \}$ và $S = \{ t : (b, t) \in M \}$. Theo giả thiết và nhận xét sau @def:cdfr-weak-infeasibility, $b \in \operatorname{cl} A(K)$. Vậy @lem:cdfr-value-closure cho $R = \{ t \in \mathbb{R} : t \ge d \}$, và 2 nói rằng $R \subseteq S$. Ta luôn có $S \subseteq R$. Nếu $d = +\infty$, thì $R = \emptyset$, nên 2 đúng, và $p \ge d$ cho $p = d = +\infty$, nên 1 đúng. Nếu $d$ hữu hạn, thì $R = [d, \infty)$. Khi đó 2 nói rằng $d \in S$: có một $x$ chấp nhận được với $\langle c, x \rangle \le d \le p$, nên $x$ là nghiệm của (P) và $p = d$. Ngược lại, 1 cho một nghiệm $x$ với $\langle c, x \rangle = d$, nên $d \in S$ và $R \subseteq S$. Nếu $d = -\infty$, thì $R = \mathbb{R}$, và $R \subseteq S$ nói rằng với mỗi $t$ có một $x$ chấp nhận được với $\langle c, x \rangle \le t$, tức là $p = -\infty$.
:::

Giả thiết về (P) là cần thiết. Với cặp (S, S) của ví dụ 2 trong chứng minh của @prop:cdfr-kinds, không điểm $(b, t)$ nào nằm trong $\operatorname{cl} M$, nên 2 đúng, nhưng $p = +\infty$ và $d = -\infty$. Trong ví dụ mở đầu, $d = 0$, còn $S = [1, \infty)$. Vậy $(b, 0)$ nằm trong $\operatorname{cl} M$ nhưng không nằm trong $M$.

::: corollary cor:cdfr-polyhedral (Không có khe đối ngẫu với các nón đa diện) {lean="none: Mathlib không có các quy hoạch nón"}
Cho $K$ là một nón đa diện, và giả sử (P) chấp nhận được. Khi đó $p = d$, và (P) có nghiệm khi $p$ hữu hạn.
:::

::: proof
Theo @lem:lpsx-cone-generated, $K = \{ G z : z \ge 0 \}$ với một ma trận $G$ nào đó. Khi đó $M$ được sinh bởi các vectơ $(A g_i, \langle c, g_i \rangle)$, với $g_i$ là các cột của $G$, và bởi $(0, 1)$, nên $M$ đóng theo @prop:cvxs-cone-closed. Bây giờ áp dụng @thm:cdfr-closed-gap.
:::

Với $K$ đa diện, ảnh $A(K)$ cũng đóng, nên không hệ đa diện nào vô nghiệm yếu. Nếu (D) chấp nhận được, ta viết nó như trong chứng minh của @thm:cdfr-conic-duality thành một quy hoạch dạng (P) trên nón đa diện $K^* \times F$. Hệ quả áp dụng cho quy hoạch này cho một nghiệm của (D) khi $d$ hữu hạn. Cùng với @prop:cdfr-kinds, đây là định lý đối ngẫu của quy hoạch tuyến tính.

::: check chk:cdfr-closed
1. Với $K = \mathbb{R}^2_+$ và $A x = x_1 - x_2$, hãy tìm $\ker A \cap K$ và $A(K)$. @prop:cdfr-closed-image có áp dụng được không?
2. Với @ex:cdfr-not-attained, hãy tìm các tập $R$ và $S$ trong chứng minh của @thm:cdfr-closed-gap cho cặp được viết với (D) làm phía gốc.
3. Vì sao $\ker A \cap \mathbb{S}^n_+ = \{ 0 \}$ khi có $y$ với $A^* y \succ 0$?
:::
