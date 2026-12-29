---
title: "Phép rút gọn mặt"
source: content/C17-convex-analysis/09-conic-duality/06-cdfr-reduction.md
source_hash: "b3a4c03a"
translator: agent
reviewed_by: ""
---

Ở @sec:cdfr-opening, ràng buộc $X_{22} = 0$ của (P) là $\langle A_2, X \rangle = 0$ với $-A_2 = E_{22} \succeq 0$. Ma trận $E_{22}$ là một tổ hợp của các ma trận ràng buộc, nó nằm trong nón đối ngẫu, và tích vô hướng của nó với mỗi $X$ chấp nhận được luôn bằng $0$. Vậy nó làm lộ một mặt chứa mọi điểm chấp nhận được. Mục này chứng minh rằng một vectơ như vậy tồn tại mỗi khi không có điểm chấp nhận được nào nằm trong $\operatorname{ri} K$.

::: theorem thm:cdfr-facial-reduction (Định lý Borwein-Wolkowicz) {lean="none: Mathlib không có các quy hoạch nón và không có phần trong tương đối của một nón"}
Cho $K \subseteq E$ là một nón lồi đóng, và giả sử hệ $A x = b$, $x \in K$ có nghiệm. Khi đó đúng một trong hai điều sau xảy ra.

1. Hệ có một nghiệm trong $\operatorname{ri} K$.
2. Có $y \in F$ với $z = A^* y \in K^*$, $z \notin K^\perp$ và $\langle b, y \rangle = 0$.

Trong trường hợp 2, mọi nghiệm nằm trong mặt $K \cap z^\perp$, và $K \cap z^\perp \ne K$.
:::

::: proof
Với mỗi nghiệm $x$, ta có $\langle z, x \rangle = \langle y, A x \rangle = \langle b, y \rangle = 0$, nên các nghiệm nằm trong mặt $K \cap z^\perp$. Vì $z \notin K^\perp$, có một điểm của $K$ không nằm trong $z^\perp$. Nếu có một nghiệm nằm trong $\operatorname{ri} K$, thì phần 2 của @lem:cdfr-face-facts với $D = K$ sẽ cho $K \subseteq z^\perp$. Vậy 1 và 2 không thể cùng xảy ra.

Giả sử không có nghiệm nào nằm trong $\operatorname{ri} K$, cho $x_0$ là một nghiệm, và cố định $f \in \operatorname{ri} K$. Với $x' \in K$ và $t > 0$, điểm $x' + t f$ nằm trong $\operatorname{ri} K$, theo nguyên lý đoạn thẳng (@lem:cvxs-segment) trong $\operatorname{span} K$. Xét quy hoạch
$$ \inf \{ -t : A x' + t A f = b , \ (x', t) \in K \times \mathbb{R} \} . $$
Một điểm chấp nhận được với $t > 0$ sẽ cho nghiệm $x' + t f \in \operatorname{ri} K$. Vậy $t \le 0$ trên tập chấp nhận được, và $(x_0, 0)$ cho thấy giá trị bằng $0$. Điểm $(x_0 + f, -1)$ chấp nhận được và nằm trong $\operatorname{ri}(K \times \mathbb{R}) = \operatorname{ri} K \times \mathbb{R}$. Theo phần 1 của @thm:cdfr-conic-duality, quy hoạch đối ngẫu có một nghiệm $w$ với $\langle b, w \rangle = 0$. Toán tử liên hợp của $(x', t) \mapsto A x' + t A f$ là $w \mapsto (A^* w, \langle f, A^* w \rangle)$, và nón đối ngẫu của $K \times \mathbb{R}$ là $K^* \times \{ 0 \}$. Vậy tính chấp nhận được của $w$ nói rằng $-A^* w \in K^*$ và $-1 - \langle f, A^* w \rangle = 0$. Khi đó $y = -w$ cho $z = A^* y \in K^*$, $\langle f, z \rangle = 1$, nên $z \notin K^\perp$, và $\langle b, y \rangle = 0$.
:::

Một $z$ như vậy là một vectơ làm lộ mặt của hệ. Bây giờ ta lặp lại. Đặt $F_0 = K$. Nếu hệ không có nghiệm trong $\operatorname{ri} F_i$, ta áp dụng @thm:cdfr-facial-reduction cho nón $F_i$, nón này đóng theo @lem:cdfr-face-facts. Định lý cho $y_{i+1}$ với $z_{i+1} = A^* y_{i+1} \in F_i^*$, $z_{i+1} \notin F_i^\perp$ và $\langle b, y_{i+1} \rangle = 0$, và ta đặt $F_{i+1} = F_i \cap z_{i+1}^\perp$. Đây là **phép rút gọn mặt**. Mỗi $F_i$ là một mặt của $K$, theo phần 1 của @lem:cdfr-face-facts. Mỗi $F_{i+1}$ là một mặt của $F_i$ khác $F_i$, nên nó có số chiều nhỏ hơn, theo phần 3 của @lem:cdfr-face-facts. Mọi nghiệm đều nằm trong mỗi $F_i$.

Vậy quá trình dừng lại tại một mặt $F_k$ chứa mọi nghiệm và có một nghiệm trong phần trong tương đối của nó. Theo @prop:cdfr-minimal-face, $F_k$ là mặt tối thiểu $F_{\min}$ của tập chấp nhận được. Các mặt $F_0 \supsetneq F_1 \supsetneq \dots \supsetneq F_k$ tạo thành một xích (@fig:cdfr-reduction), nên $k$ nhỏ hơn số mặt nhiều nhất của một xích các mặt khác rỗng của $K$. Với $\mathbb{S}^n_+$, @thm:cdfr-faces-psd biến một xích các mặt thành một xích các không gian con của $\mathbb{R}^n$, và xích này có nhiều nhất $n + 1$ phần tử. Vậy $k \le n$, và $k \le n - 1$ nếu $F_{\min} \ne \{ 0 \}$, vì khi đó xích kết thúc tại một không gian con có số chiều ít nhất là $1$. Với một nón đa diện, chỉ một bước là đủ (@exr:cdfr-polyhedral-nice).

::: corollary cor:cdfr-reduced-dual (Quy hoạch đối ngẫu rút gọn) {lean="none: Mathlib không có các quy hoạch nón"}
Giả sử (P) chấp nhận được, cho $F_{\min}$ là mặt tối thiểu của tập chấp nhận được của nó, và đặt
$$ d_F = \sup \{ \langle b, y \rangle : c - A^* y \in F_{\min}^* \} . $$
Khi đó $d \le d_F = p$. Nếu $p$ hữu hạn, thì supremum $d_F$ đạt được. Nếu $p = -\infty$, thì không có $y$ nào với $c - A^* y \in F_{\min}^*$.
:::

::: proof
Quy hoạch (P) với $F_{\min}$ thay cho $K$ có cùng tập chấp nhận được và có giá trị $p$. Tập chấp nhận được của nó cắt $\operatorname{ri} F_{\min}$ theo @prop:cdfr-minimal-face, và $F_{\min}$ là một nón lồi đóng. Phần 1 của @thm:cdfr-conic-duality cho các khẳng định về $d_F$. Vì $F_{\min} \subseteq K$, ta có $K^* \subseteq F_{\min}^*$, nên $d \le d_F$.
:::

::: definition def:cdfr-singularity-degree (Bậc kỳ dị) {lean="none: Mathlib không có các quy hoạch nón"}
Giả sử hệ $A x = b$, $x \in K$ có nghiệm. Số bước rút gọn mặt $k$ nhỏ nhất, xét trên mọi cách chọn các vectơ $y_1, \dots, y_k$, mà sau đó $F_k$ có một nghiệm trong phần trong tương đối của nó, được gọi là **bậc kỳ dị** của hệ.
:::

Bậc kỳ dị bằng $0$ khi và chỉ khi hệ có một nghiệm trong $\operatorname{ri} K$. Drusvyatskiy và Wolkowicz dùng cùng định nghĩa này [@drusvyatskiywolkowicz2017, Definition 4.2.1].

::: example ex:cdfr-opening-reduced (Ví dụ mở đầu trong một bước)
Với (P) của @sec:cdfr-opening, lấy $y = (0, -1)$. Khi đó $z = A^* y = -A_2 = E_{22} \succeq 0$ và $\langle b, y \rangle = 0$. Vậy $F_1 = \mathbb{S}^3_+ \cap E_{22}^\perp = \mathcal{F}$. Tập chấp nhận được là tập các ma trận $\left[\begin{smallmatrix} a & 0 & e \\ 0 & 0 & 0 \\ e & 0 & 1 \end{smallmatrix}\right]$ với $a \ge e^2$, và $a = 1$, $e = 0$ cho một điểm của $\operatorname{ri} \mathcal{F}$. Vậy một bước đã đạt tới $F_{\min} = \mathcal{F}$, và bậc kỳ dị bằng $1$. Theo @prop:cdfr-psd-nice với $Q = [e_1 \ e_3]$, $\mathcal{F}^*$ là tập các $S$ có ma trận con trên các hàng và cột $1$ và $3$ nửa xác định dương. Với $M(y)$, ma trận con này là $\operatorname{diag}(0, 1 + y_1)$. Vậy $d_F = \sup \{ -y_1 : y_1 \ge -1 \} = 1 = p$, đạt được tại $y = (-1, 0)$.
:::

::: example ex:cdfr-two-steps (Hai bước)
Trong $\mathbb{S}^3$, lấy các ràng buộc $X_{11} = 0$ và $X_{33} - 2 X_{12} = 0$, với $A_1 = E_{11}$, $A_2 = E_{33} - E_{12} - E_{21}$ và $b = 0$. Ràng buộc thứ nhất cho $X_{12} = X_{13} = 0$, rồi $X_{33} = 0$ và $X_{23} = 0$. Vậy các nghiệm là các ma trận $t E_{22}$ với $t \ge 0$. Bước thứ nhất dùng $y_1 = (1, 0)$ và $z_1 = E_{11}$, nên $F_1 = \{ X \succeq 0 : X e_1 = 0 \}$. Trong $F_1$, mọi nghiệm đều có $X_{33} = 0$, nên không nghiệm nào nằm trong $\operatorname{ri} F_1$. Bước thứ hai dùng $y_2 = (0, 1)$ và $z_2 = A_2$. Ma trận con của $z_2$ trên các hàng và cột $2$ và $3$ là $\operatorname{diag}(0, 1) \succeq 0$, nên $z_2 \in F_1^*$ theo @prop:cdfr-psd-nice, và $\langle z_2, E_{33} \rangle = 1$. Khi đó $F_2 = \{ t E_{22} : t \ge 0 \}$, và $E_{22}$ nằm trong phần trong tương đối của nó. Một bước là không đủ: $z = y_1 E_{11} + y_2 A_2 \succeq 0$ có phần tử $0$ tại $(2, 2)$, nên $y_2 = 0$, và $z = y_1 E_{11}$ chỉ cho $F_1$. Vậy bậc kỳ dị bằng $2$.
:::

Phép rút gọn mặt áp dụng được cho bài toán hoàn thiện ma trận. Cho trước một số phần tử của một ma trận, ta tìm $X \succeq 0$ có các phần tử đó. Các ràng buộc là $X_{ij} = a_{ij}$ với các cặp đã cho, nên $\operatorname{range} A^*$ là tập các ma trận đối xứng bằng không ngoài các cặp đã cho.

::: example ex:cdfr-completion (Hoàn thiện trên một đường đi)
Cho các phần tử trên đường chéo của $X \in \mathbb{S}^4$ bằng $1$, và cho $X_{12} = 1$, $X_{23} = \frac12$ và $X_{34} = 1$. Ma trận
$$ Z = (e_1 - e_2)(e_1 - e_2)^{\mathsf T} + (e_3 - e_4)(e_3 - e_4)^{\mathsf T} $$
bằng không ngoài các cặp đã cho, nên nó nằm trong $\operatorname{range} A^*$. Nó nửa xác định dương, và tích vô hướng của nó với mỗi ma trận hoàn thiện là $X_{11} + X_{22} - 2 X_{12} + X_{33} + X_{44} - 2 X_{34} = 0$. Vậy $Z$ là một vectơ làm lộ mặt, và mỗi ma trận hoàn thiện có miền giá trị nằm trong $\ker Z = \operatorname{span}(u, v)$ với $u = e_1 + e_2$ và $v = e_3 + e_4$. Khi đó $X = \alpha u u^{\mathsf T} + \gamma (u v^{\mathsf T} + v u^{\mathsf T}) + \beta v v^{\mathsf T}$, và các phần tử đã cho buộc $\alpha = \beta = 1$ và $\gamma = \frac12$. Vậy ma trận hoàn thiện duy nhất là
$$ X = \begin{bmatrix} 1 & 1 & \frac12 & \frac12 \\ 1 & 1 & \frac12 & \frac12 \\ \frac12 & \frac12 & 1 & 1 \\ \frac12 & \frac12 & 1 & 1 \end{bmatrix} , $$
và miền giá trị của nó là $\ker Z$. Nó nằm trong phần trong tương đối của mặt, nên bậc kỳ dị bằng $1$. Phần tử $X_{12} = 1 = (X_{11} X_{22})^{1/2}$ buộc hai cột đầu bằng nhau, và $Z$ ghi lại điều này.
:::

::: figure fig:cdfr-reduction {fig=c17-cdfr-reduction width=0.6}
Một xích các mặt $K \supsetneq F_1 \supsetneq F_2$. Vectơ làm lộ mặt $z_1 \in K^*$ cắt ra mặt tối đa $F_1$, và $z_2 \in F_1^*$ cắt ra cạnh $F_2$ của $F_1$. Tập chấp nhận được, vẽ đậm, nằm trong $F_2$ và cắt phần trong tương đối của nó.
:::

::: check chk:cdfr-reduction
1. Với hệ $X_{11} = 0$ trong $\mathbb{S}^2$, hãy tìm $y$, vectơ làm lộ mặt và mặt $F_1$. Mặt $F_1$ có phải là mặt tối thiểu không?
2. Trong @ex:cdfr-completion, hãy viết $Z = A^* y$ theo các ma trận ràng buộc $E_{ii}$ và $\frac12 (E_{ij} + E_{ji})$, và kiểm tra rằng $\langle b, y \rangle = 0$.
3. Vì sao $\langle z_2, X \rangle = 0$ với mỗi nghiệm $X$ trong @ex:cdfr-two-steps, dù $z_2$ không nửa xác định dương?
:::
