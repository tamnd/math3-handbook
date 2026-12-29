---
title: "Lời giải"
source: content/C17-convex-analysis/09-conic-duality/solutions.md
source_hash: "e2999128"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cdfr-opening
1. $-y_1 A_1 = y_1 (E_{12} + E_{21} + E_{33})$ và $-y_2 A_2 = y_2 E_{22}$. Cộng thêm $C = E_{33}$, ta được các phần tử $y_1$ tại $(1, 2)$ và $(2, 1)$, $y_2$ tại $(2, 2)$ và $1 + y_1$ tại $(3, 3)$, đó là $M(y)$.
2. $M(0, 5) = \operatorname{diag}(0, 5, 1)$, nên $\langle M(y), E_{33} \rangle = 1$. Ngoài ra $\langle C, X \rangle = 1$ và $\langle b, y \rangle = 0$, nên hiệu cũng bằng $1$.
3. Cả hai ma trận đều có $X_{22} = 0$, $X_{12} = 0$ và $X_{33} = 1$, nên cả hai ràng buộc đều đúng. Cả hai đều nửa xác định dương: ma trận thứ nhất là ma trận đường chéo với các phần tử $1, 0, 1$, và ma trận thứ hai là $v v^{\mathsf T}$ với $v = e_1 + e_3$. Cả hai đều có hàng thứ hai bằng không, nên cả hai đều nằm trong $\mathcal{F}$.
:::

::: answer chk:cdfr-duality
1. $\operatorname{ri} \mathbb{R}^n_+ = \operatorname{int} \mathbb{R}^n_+$ là tập các vectơ có mọi tọa độ dương. Phần 1 đòi hỏi một $x > 0$ với $A x = b$. Với các quy hoạch tuyến tính, không cần điều kiện này (@thm:lpsx-duality).
2. $y = (\frac{1}{100}, 100)$, vì $y_1 y_2 = 1$.
3. Mỗi $X$ chấp nhận được của (P) có $X_{22} = 0$, nên nó suy biến và không nằm trong $\operatorname{int} \mathbb{S}^3_+ = \operatorname{ri} \mathbb{S}^3_+$. Mỗi $M(y)$ chấp nhận được của (D) có phần tử $0$ tại $(1, 1)$, nên nó cũng suy biến.
:::

::: answer chk:cdfr-infeasible
1. Các giá trị riêng là $(3 \pm \sqrt{13})/2$. Điểm gần nhất của $\mathbb{S}^2_+$ bỏ đi giá trị riêng âm, nên khoảng cách là $(\sqrt{13} - 3)/2 \approx 0.303$.
2. $y = 1$: khi đó $A^* y = (1, 1) \in \mathbb{R}^2_+$ và $\langle b, y \rangle = -1 < 0$. Chặn là $\operatorname{dist}(V, K) \ge 1/\sqrt 2$, và chặn này là chính xác: điểm của $V$ gần $0$ nhất là $(-\frac12, -\frac12)$.
3. Mọi $y = (y_1, 0)$ với $y_1 \le 0$, vì mỗi điểm đó có giá trị $\langle b, y \rangle = 0 = d$.
:::

::: answer chk:cdfr-closed
1. $\ker A \cap K = \{ (t, t) : t \ge 0 \}$ không phải là một không gian con, nên mệnh đề không áp dụng được. Tuy vậy $A(K) = \mathbb{R}$ đóng, như mọi ảnh đa diện.
2. Viết (D) dưới dạng quy hoạch (P$'$) trong chứng minh của @thm:cdfr-conic-duality, sao cho giá trị của nó là $p' = -d = 0$ và giá trị đối ngẫu của nó là $-p = 0$. Điểm $0$ không đạt được, nên $S = (0, \infty)$, còn $R = [0, \infty)$.
3. Nếu $X \succeq 0$ và $A X = 0$, thì $\langle A^* y, X \rangle = \langle y, A X \rangle = 0$. Theo phần 3 của @prop:cdfr-slackness, $A^* y \, X = 0$, và $A^* y$ khả nghịch, nên $X = 0$.
:::

::: answer chk:cdfr-faces
1. Ma trận là $v v^{\mathsf T}$ với $v = e_1 + e_2$, nên miền giá trị của nó là $L = \operatorname{span}(v)$, và mặt tối thiểu là tia $\{ t v v^{\mathsf T} : t \ge 0 \}$. Phép chiếu lên $L^\perp$, $Z = I - \frac12 v v^{\mathsf T}$, làm lộ mặt này, và $(e_1 - e_2)(e_1 - e_2)^{\mathsf T} + E_{33}$ cũng vậy.
2. Ở đây $u = 0$ và $v, w > 0$, nên mặt đó là $R_1$.
3. Các mặt là $\emptyset$, $\{ 0 \}$, hai nửa trục và $\mathbb{R}^2_+$. Các vectơ làm lộ mặt là $a = 0$ với $\beta = 1$ cho $\emptyset$, $(1, 1)$ cho $\{ 0 \}$, $(0, 1)$ cho nửa trục $x_2 = 0$, $(1, 0)$ cho nửa trục $x_1 = 0$, và $0$ cho $\mathbb{R}^2_+$.
:::

::: answer chk:cdfr-reduction
1. $y = 1$ và $z = E_{11}$, nên $F_1 = \{ X \succeq 0 : X e_1 = 0 \} = \{ t E_{22} : t \ge 0 \}$. Tập nghiệm đúng bằng $F_1$, và $E_{22} \in \operatorname{ri} F_1$, nên $F_1$ là mặt tối thiểu.
2. $y = (1, 1, 1, 1, -2, 0, -2)$, với các ràng buộc theo thứ tự $X_{11}, X_{22}, X_{33}, X_{44}, X_{12}, X_{23}, X_{34}$. Khi đó $\langle b, y \rangle = 4 - 2 \cdot 1 - 2 \cdot 1 = 0$.
3. $\langle z_2, X \rangle = \langle y_2, A X \rangle = \langle b, y_2 \rangle = 0$ đúng với mọi nghiệm, chỉ nhờ các ràng buộc. Tính dương chỉ cần trên $F_1$, và trên đó nó đúng.
:::

::: answer chk:cdfr-ramana
1. Với $i = 1$, ma trận khối là $\left[\begin{smallmatrix} 0 & W_1 \\ W_1^{\mathsf T} & \beta_1 I \end{smallmatrix}\right]$. Khối đường chéo $0$ của nó buộc các hàng của $W_1$ bằng $0$.
2. Lấy $w_1 = (0, -1)$, $U_1 = E_{22}$, $W_1 = 0$, $\beta_1 = 0$, và $w_i = 0$, $U_i = 0$, $W_i = 0$, $\beta_i = 0$ với $i = 2, 3$. Vậy $S_3 = E_{22}$. Lấy $y = (-1, 0)$. Khi đó $C - A^* y = M(-1, 0) = -(E_{12} + E_{21})$. Đặt $U_4 = 0$ và $W_4 = -E_{21}$, ma trận có hàng khác không duy nhất là hàng $2$, sao cho $W_4^{\mathsf T} e_1 = W_4^{\mathsf T} e_3 = 0$. Khi đó $W_4 + W_4^{\mathsf T} = -(E_{12} + E_{21})$, và theo @eq:cprg-schur, ma trận khối với $S_3 = E_{22}$ là nửa xác định dương khi $\beta_4 \ge 1$, vì $W_4 W_4^{\mathsf T} = E_{22}$.
3. Các số $\beta_i$ là biến, và các ma trận đơn vị là dữ liệu cố định cỡ $n$. Dữ liệu của (D$_R$) là các bản sao của dữ liệu đã cho và của các hằng số $0$ và $1$.
:::

::: answer chk:cdfr-errors
1. $(2, 4, 16, 256)$. Ở hệ nhị phân, $256 = 2^8$ có $9$ chữ số, và $9 > 2^3 = 8$.
2. $\varepsilon^{1/2} = \frac14$ và $\varepsilon^{1/4} = \frac12$, nên $X_\varepsilon$ có các hàng $(\frac{1}{16}, \frac18, 0)$, $(\frac18, 1, \frac14)$ và $(0, \frac14, \frac14)$. Khi đó $\det X_\varepsilon = \frac12 \cdot \frac{1}{64} = \frac{1}{128}$.
3. Số mũ $2^{-1} = \frac12$: khoảng cách nhiều nhất bằng một hằng số nhân với căn bậc hai của phần dư.
:::

## Bài tập

::: solution exr:cdfr-dual-sdp
1. $C = E_{12} + E_{21}$, $A_1 = E_{11}$, $A_2 = E_{22}$ và $b = (1, 1)$. Vậy (D) là $d = \sup \{ y_1 + y_2 : C - y_1 E_{11} - y_2 E_{22} \succeq 0 \}$.
2. Ma trận $C - y_1 E_{11} - y_2 E_{22}$ có các hàng $(-y_1, 1)$ và $(1, -y_2)$. Nó nửa xác định dương khi và chỉ khi $-y_1 \ge 0$, $-y_2 \ge 0$ và $y_1 y_2 \ge 1$. Với $u = -y_1$ và $v = -y_2$, ta có $u + v \ge 2 \sqrt{u v} \ge 2$, nên $y_1 + y_2 \le -2$, với dấu bằng tại $y = (-1, -1)$. Vậy $d = -2$.
3. $X = I$ chấp nhận được và xác định dương. Với $y = (-2, -2)$, ma trận có các hàng $(2, 1)$ và $(1, 2)$, nên nó xác định dương. Vậy @thm:cdfr-conic-duality cho $p = d = -2$, với nghiệm ở cả hai phía.
:::

::: solution exr:cdfr-slackness-check
1. $S = C - A^* y = E_{11} + E_{12} + E_{21} + E_{22}$, ma trận có mọi phần tử bằng $1$. Mỗi hàng của $X$ có tổng $0$, nên $X S = 0$.
2. $X = (1, -1)(1, -1)^{\mathsf T}$ nửa xác định dương với $X_{11} = X_{22} = 1$, và $S \succeq 0$. Vì $\langle X, S \rangle = \operatorname{tr}(X S) = 0$, @prop:cdfr-slackness cho biết $X$ và $y$ là tối ưu. Thật vậy, $2 X_{12} = -2 = y_1 + y_2$.
3. Mỗi nghiệm $X'$ có $\langle C, X' \rangle = -2 = \langle b, y \rangle$, nên $\langle X', S \rangle = 0$ và $X' S = 0$ theo phần 3 của @prop:cdfr-slackness. Vậy $X' (1, 1) = 0$, $X' = t (1, -1)(1, -1)^{\mathsf T}$, và $X'_{11} = 1$ cho $t = 1$.
:::

::: solution exr:cdfr-four-systems
1. Không có nghiệm xác định dương, vì $X_{11} = 0$. Hệ chấp nhận được, chẳng hạn với $E_{22}$.
2. Vô nghiệm: $X_{11}, X_{22} \ge 0$ có tổng bằng $1$ cho $X_{11} X_{22} \le \frac14 < 1 = X_{12}^2$. Viết ràng buộc thứ hai với $A_2 = \frac12 (E_{12} + E_{21})$ và lấy $y = (1, -2)$. Khi đó $A^* y = I - E_{12} - E_{21}$ có các hàng $(1, -1)$ và $(-1, 1)$, nên nó nửa xác định dương, và $\langle b, y \rangle = 1 - 2 = -1 < 0$.
3. Ma trận có các hàng $(1, 1)$ và $(1, 2)$ có định thức $1$, nên nó xác định dương.
4. $X = I$.
:::

::: solution exr:cdfr-face-psd3
1. $L = \operatorname{range} X = \operatorname{span}(v)$ với $v = (1, 1, 0)$. Theo @thm:cdfr-faces-psd, mặt đó là $\{ t v v^{\mathsf T} : t \ge 0 \}$, có số chiều $1$.
2. $Z = (e_1 - e_2)(e_1 - e_2)^{\mathsf T} + E_{33}$ nửa xác định dương với $\operatorname{range} Z = L^\perp$. Với $Y \succeq 0$, $\langle Y, Z \rangle = 0$ khi và chỉ khi $Y Z = 0$, tức là $\operatorname{range} Y \subseteq \ker Z = L$.
3. Không. $\operatorname{range}(X + E_{33}) = \operatorname{span}(v, e_3)$ không nằm trong $L$, nên $X + E_{33} \notin \mathcal{F}_L$.
:::

::: solution exr:cdfr-zero-diagonal
1. $A_1 = E_{11} + E_{22}$, $A_2 = E_{33}$ và $b = (1, 0)$. Lấy $y = (0, 1)$: khi đó $z = E_{33} \succeq 0$ và $\langle b, y \rangle = 0$. Mặt đó là $\{ X \succeq 0 : X_{33} = 0 \} = \mathcal{F}_L$ với $L = \operatorname{span}(e_1, e_2)$.
2. Trên mặt đó, $X = \operatorname{diag}(W, 0)$ với $W \in \mathbb{S}^2_+$, và hệ trở thành $W_{11} + W_{22} = 1$. Hệ này có nghiệm $W = \frac12 I \succ 0$. Không nghiệm nào xác định dương, vì $X_{33} = 0$. Vậy bậc kỳ dị bằng $1$.
:::

::: solution exr:cdfr-neither-attained
1. Các ma trận có các hàng $(\varepsilon, 1)$ và $(1, 1/\varepsilon)$ chấp nhận được với giá trị $\varepsilon$, nên giá trị là $0$. Một nghiệm sẽ có $X_{11} = 0$, điều này buộc $X_{12} = 0 \ne 1$. Với $C = E_{11}$ và $A_1 = \frac12 (E_{12} + E_{21})$, quy hoạch đối ngẫu tìm $\sup \{ y : C - y A_1 \succeq 0 \}$. Ma trận $C - y A_1$ có các hàng $(1, -y/2)$ và $(-y/2, 0)$, nó nửa xác định dương chỉ khi $y = 0$. Vậy giá trị đối ngẫu là $0$, đạt được tại $y = 0$.
2. Lấy $E = \mathbb{S}^2 \times \mathbb{S}^2$, tổng của hai hàm mục tiêu và cả hai tập ràng buộc. Vì $(K_1 \times K_2)^* = K_1^* \times K_2^*$, quy hoạch đối ngẫu là tích của hai quy hoạch đối ngẫu, và cả hai giá trị đều là tổng. Vậy $p = 0 + 0$ và $d = 0 + 0$. Một nghiệm của (P) mới sẽ cho một nghiệm của quy hoạch trong phần 1. Một nghiệm của (D) mới sẽ cho một nghiệm của quy hoạch đối ngẫu trong @ex:cdfr-not-attained. Không nghiệm nào như vậy tồn tại.
:::

::: solution exr:cdfr-opening-a
1. Bây giờ $C = a E_{33}$, với $A_1$, $A_2$ và $b$ như trong @sec:cdfr-opening. Như ở đó, mỗi $X$ chấp nhận được có $X_{22} = 0$, $X_{12} = 0$ và $X_{33} = 1$, nên giá trị của nó là $a$, và $E_{33}$ chấp nhận được. Vậy $p = a$.
2. Phần tử $(1, 1)$ của ma trận đối ngẫu bằng $0$, nên $y_1 = 0$, và ma trận là $\operatorname{diag}(0, y_2, a)$. Với $a \ge 0$, các điểm chấp nhận được là các $(0, y_2)$ với $y_2 \ge 0$, và $d = \sup(-y_1) = 0$.
3. Với $a < 0$, cùng lập luận đó cho thấy không có $y$ nào chấp nhận được. Lấy $y = (-a, k)$ với $k > 0$. Ma trận có các hàng $(0, -a, 0)$, $(-a, k, 0)$ và $(0, 0, 0)$. Cộng thêm $(a^2 / k) E_{11}$, ta được một ma trận nửa xác định dương, vì khối $2 \times 2$ đầu của nó có định thức $0$. Vậy khoảng cách đến $\mathbb{S}^3_+$ nhiều nhất là $a^2 / k$, và nó dần đến $0$. Theo @def:cdfr-weak-infeasibility, (D) vô nghiệm yếu.
:::

::: solution exr:cdfr-lorentz-kinds
Đặt $x_1 = r$, $x_2 = t$ và $x_3 = r + s$. Điểm đó nằm trong $\mathbb{L}^3$ khi và chỉ khi $r^2 + t^2 \le (r + s)^2$ và $r + s \ge 0$.

1. $s > 0$: với $r$ lớn, $t^2 < 2 r s + s^2$, nên điểm đó nằm trong $\operatorname{int} K$.
2. $s = 0$: khi đó buộc phải có $x_2 = 0$, nên $t = 0$. Với $b = 0$, các nghiệm $(r, 0, r)$ với $r \ge 0$ nằm trên biên.
3. $s = 0$ và $t \ne 0$: không có nghiệm, nhưng $(\delta, t) \in A(K)$ với mọi $\delta > 0$. Vậy $b \in \operatorname{cl} A(K)$, và hệ vô nghiệm yếu.
4. $s < 0$: mỗi $x \in K$ có $x_3 \ge \lvert x_1 \rvert$, nên $x_3 - x_1 \ge 0$. Với $y = (1, 0)$, $A^* y = (-1, 0, 1) \in \mathbb{L}^3 = K^*$ và $\langle b, y \rangle = s < 0$. Vậy hệ vô nghiệm mạnh.

Vậy $A(K) = \{ (s, t) : s > 0 \} \cup \{ 0 \}$.
:::

::: solution exr:cdfr-sum-not-closed
1. $K_1 + K_2$ là tập các $(x_1 + s, x_2, x_3 - s)$ với $x \in \mathbb{L}^3$ và $s \ge 0$. Nếu $(a, 1, -a)$ là một điểm như vậy, thì $x_2 = 1$ và $x_1 + x_3 = 0$. Nhưng $x_3 \ge (x_1^2 + 1)^{1/2} > \lvert x_1 \rvert$, nên $x_1 + x_3 > 0$. Với $r$ lớn, lấy $x = (-r, 1, (r^2 + 1)^{1/2})$ và $s = a + r$. Tổng là $(a, 1, -a + \delta_r)$ với $\delta_r = (r^2 + 1)^{1/2} - r \to 0$.
2. $A(x, s) = x + s (1, 0, -1)$. Khi đó $A(x, s) = 0$ nghĩa là $x = (-s, 0, s)$, điểm này nằm trong $\mathbb{L}^3$ với mọi $s \ge 0$. Vậy $\ker A \cap K$ là tia của $(-1, 0, 1, 1)$, và nó không phải là một không gian con. Giả thiết của @prop:cdfr-closed-image không được thỏa mãn, và điều đó là tất yếu.
:::

::: solution exr:cdfr-polyhedral-nice
1. Áp dụng @thm:csep-farkas cho $G^{\mathsf T}$ và nón $\mathbb{R}^k_+$: một vectơ $w$ nằm trong $\operatorname{cl} G^{\mathsf T}(\mathbb{R}^k_+)$ khi và chỉ khi $\langle w, x \rangle \ge 0$ với mọi $x$ có $G x \ge 0$. Theo @prop:cvxs-cone-closed, nón này đóng, nên $K^* = G^{\mathsf T}(\mathbb{R}^k_+)$. Nếu $w_1, \dots, w_r$ sinh ra $F^\perp$, thì $K^* + F^\perp$ là ảnh của $\mathbb{R}^{k + 2r}_+$ qua ma trận $[G^{\mathsf T}, W, -W]$, và ảnh này đóng theo @prop:cvxs-cone-closed.
2. Nếu $J$ rỗng, thì $F_J = K$, và không cần bước nào. Với mỗi $j \in J$, quy hoạch tuyến tính $\max \{ g_j^{\mathsf T} x : A x = b , \ G x \ge 0 \}$ có giá trị $0$. Khi đó quy hoạch đối ngẫu của nó, $\min \{ b^{\mathsf T} y : A^{\mathsf T} y - G^{\mathsf T} \lambda = g_j , \ \lambda \ge 0 \}$, có một nghiệm $y^{(j)}, \lambda^{(j)}$ với $b^{\mathsf T} y^{(j)} = 0$ (@thm:lpsx-duality). Đặt $y = \sum_{j \in J} y^{(j)}$ và $\lambda = \sum_{j \in J} \lambda^{(j)}$. Khi đó $z = A^{\mathsf T} y = \sum_{j \in J} g_j + G^{\mathsf T} \lambda$ nằm trong $K^*$, và $\langle b, y \rangle = 0$. Với $x \in K$, $\langle z, x \rangle \ge \sum_{j \in J} g_j^{\mathsf T} x \ge 0$, nên $K \cap z^\perp \subseteq F_J$. Tập $K \cap z^\perp$ là một mặt chứa mọi nghiệm, nên nó chứa $F_{\min}$.

Ngược lại, với mỗi $i \notin J$, có một nghiệm với $g_i^{\mathsf T} x > 0$. Trung bình $\bar x$ của các nghiệm này là một nghiệm với $g_i^{\mathsf T} \bar x > 0$ với mọi $i \notin J$. Cho $w \in F_J$. Với $\varepsilon > 0$ nhỏ, $\bar x - \varepsilon w \in K$. Bây giờ $\bar x \in F_{\min}$ là trung điểm của $2 (\bar x - \varepsilon w)$ và $2 \varepsilon w$, hai điểm này nằm trong $K$, nên cả hai nằm trong $F_{\min}$, và $w \in F_{\min}$. Vậy $F_J \subseteq F_{\min} \subseteq K \cap z^\perp \subseteq F_J$. Nếu $F_J = K$, thì theo @prop:cdfr-minimal-face, tập nghiệm giao với $\operatorname{ri} K$, và không cần bước nào. Nếu không, $z \notin K^\perp$, và một bước đến được $F_{\min}$.
:::

::: solution exr:cdfr-correlation
1. Với $A_1 = E_{11}$, $A_2 = E_{22}$, $A_3 = E_{33}$, $A_4 = \frac12 (E_{12} + E_{21})$ và $b = (1, 1, 1, 1)$, lấy $y = (1, 1, 0, -2)$. Khi đó $A^* y = E_{11} + E_{22} - E_{12} - E_{21}$ và $\langle b, y \rangle = 0$.
2. Mặt đó là $\mathcal{F}_L$ với $L = (e_1 - e_2)^\perp = \operatorname{span}(u, e_3)$, $u = e_1 + e_2$. Viết $X = W_{11} u u^{\mathsf T} + W_{12} (u e_3^{\mathsf T} + e_3 u^{\mathsf T}) + W_{22} E_{33}$ với $W \in \mathbb{S}^2_+$. Khi đó $X_{11} = X_{22} = X_{12} = W_{11}$ và $X_{33} = W_{22}$. Vậy hệ rút gọn là $W_{11} = W_{22} = 1$, và $W = I$ là một điểm ngặt.
3. Các nghiệm là các ma trận có các hàng $(1, 1, w)$, $(1, 1, w)$ và $(w, w, 1)$ với $\lvert w \rvert \le 1$.
:::

::: solution exr:cdfr-compute
1. Với $n = 5$, $A_1 = E_{11}$, $A_{k+1} = E_{k+1, k+1} - E_{k 5} - E_{5 k}$ với $k = 1, 2, 3$, và $b = 0$. `TestChain` chạy `Reduce` và tìm được bốn bước với $y_i = e_i$ và $z_i = A_i$. Các mặt là $F_i = \{ X \succeq 0 : X e_1 = \dots = X e_i = 0 \}$, và mặt cuối cùng là $F_4 = \{ t E_{55} : t \ge 0 \}$.
2. $z_1 = E_{11} \succeq 0$. Trên $F_1$, viết $X = V W V^{\mathsf T}$ với $V = [e_2, \dots, e_5]$. Khi đó $V^{\mathsf T} z_2 V$ chỉ có một phần tử khác không là $1$ ở góc ứng với $e_2$, vì các phần tử của $z_2$ trên hàng và cột $1$ bị loại đi. Vậy $z_2$ nửa xác định dương trên $F_1$, và khác $0$ trên đó. Cả hai đều có $\langle b, y_i \rangle = 0$ vì $b = 0$.
3. $X_{11} = 0$ làm hàng đầu tiên bằng không, nên $X_{15} = 0$ và $X_{22} = 2 X_{15} = 0$. Khi đó hàng thứ hai bằng không, và cứ thế cho đến $X_{44} = 0$. Chỉ $X_{55}$ có thể khác không.
:::

::: solution exr:cdfr-birkhoff
1. Miền giá trị của $Y_P$ được sinh bởi $(1, x)$, và $W^{\mathsf T} (1, x) = T x - e = 0$. Nếu $\sum_i \alpha_i (\text{tổng hàng } i) + \sum_j \beta_j (\text{tổng cột } j) = 0$, thì hệ số của phần tử $(i, j)$ cho $\alpha_i + \beta_j = 0$ với mọi $i, j$. Vậy các hàng của $T$ có một quan hệ, và $\operatorname{rank} T = 2n - 1$. Cột $-e$ của $W^{\mathsf T} = [-e, T]$ nằm trong miền giá trị của $T$, vì $T \operatorname{vec} I = e$. Vậy $\dim L = 1 + n^2 - (2n - 1) = (n - 1)^2 + 1$.
2. Cho $(t, x) \in L$, và gọi $X$ là ma trận của $x$, có các tổng hàng và tổng cột bằng $t$. Gọi $J$ là ma trận có mọi phần tử bằng $1$, và lấy $s > 0$ đủ lớn để $X + s J \ge 0$ và $t + n s > 0$. Theo định lý Birkhoff-von Neumann, $(X + s J)/(t + n s)$ là một tổ hợp lồi của các ma trận hoán vị, nên $(t + n s, x + s \operatorname{vec} J)$ nằm trong không gian sinh. Tổng của $n$ ma trận dịch vòng là $J$, nên $(n, \operatorname{vec} J)$ cũng nằm trong không gian sinh. Khi đó $(t, x)$ là vectơ thứ nhất trừ đi $s$ lần vectơ thứ hai.
3. Trung bình $\bar Y$ của mọi $Y_P$ nằm trong phần trong tương đối của bao lồi của chúng. Theo @prop:cdfr-minimal-face, mặt tối thiểu là mặt tối thiểu của $\bar Y$, tức là $\mathcal{F}_L$ với $L = \operatorname{range} \bar Y$, không gian sinh bởi các vectơ $(1, \operatorname{vec} P)$. Ma trận $W W^{\mathsf T}$ nửa xác định dương với miền giá trị $\operatorname{range} W = L^\perp$, nên nó làm lộ $\mathcal{F}_L$, như trong @exr:cdfr-face-psd3.
:::

::: solution exr:cdfr-lorentz-degree
Gợi ý. Nếu không có nghiệm trong $\operatorname{int} K$, một bước cho một mặt thực sự $F_1 = K \cap z^\perp$, mà theo @ex:cdfr-lorentz-faces là $\{ 0 \}$ hoặc một tia. Nếu $F_1$ là một tia và có một nghiệm khác $0$, thì nghiệm đó nằm trong $\operatorname{ri} F_1$. Nếu $0$ là nghiệm duy nhất, thì $b = 0$ và $\ker A \cap K = \{ 0 \}$. Khi đó $\operatorname{range} A^*$ giao với $\operatorname{int} K^*$: nếu không, hãy tách không gian con khỏi nón mở, và được $x \ne 0$ với $A x = 0$ và $x \in K^{**} = K$. Một vectơ $z = A^* y \in \operatorname{int} K^*$ có $K \cap z^\perp = \{ 0 \}$ và $\langle b, y \rangle = 0$, nên một bước là đủ.
:::

::: solution exr:cdfr-roshchina
Gợi ý.

1. Mỗi điểm của $F$ là một bội của $(1, 2 q + c)$ với $q \in \operatorname{conv}(\gamma_3 \cup \gamma_4)$. Tọa độ cuối của nó bằng $\frac12$, vì $\gamma_3$ và $\gamma_4$ có tọa độ thứ ba bằng $0$. Vậy $\langle u, (1, 2 q + c) \rangle = 1 - 2 \cdot \frac12 = 0$.
2. Theo phần 3 của @lem:cdfr-face-facts, $K \cap \operatorname{span} F = F$. Vậy $(K^* + F^\perp)^* = K \cap \operatorname{span} F = F$, và @prop:cvxs-bidual-cone cho $\operatorname{cl}(K^* + F^\perp) = F^*$. Khi đó $\langle w, (1, 2 \gamma_3(t) + c) \rangle = 2 - 2 \cos t \ge 0$ và $\langle w, (1, 2 \gamma_4(t) + c) \rangle = 2 \sin t \ge 0$.
3. Giả sử $w = h + \lambda u$ với $h \in K^*$. Điểm $(1, 2 \gamma_1(t) + c)$ nằm trong $K$, và tại điểm đó $h$ nhận giá trị $4 (1 - \lambda)(1 - \cos t) - 2 \sin t$. Với $0 < t$ nhỏ, giá trị này âm, vì ở đó $1 - \cos t \le t^2 / 2$ và $\sin t \ge \frac{2}{\pi} t$. Điều này mâu thuẫn với $h \in K^*$.
:::

::: solution exr:cdfr-chain
Gợi ý. Đặt $L_k = \operatorname{span}(e_k, \dots, e_n)$, sao cho $F_{k-1} = \mathcal{F}_{L_k}$ trong @exr:cdfr-compute. Bằng quy nạp, hãy chứng minh rằng mỗi bước từ $\mathcal{F}_{L_k}$ kết thúc tại $\mathcal{F}_{L_k}$ hoặc $\mathcal{F}_{L_{k+1}}$. Đặt $V = [e_k, \dots, e_n]$ và $z = A^* y$ với $V^{\mathsf T} z V \succeq 0$. Phần tử ở góc ứng với $e_n$ của $V^{\mathsf T} z V$ bằng $0$, nên hàng cuối của nó bằng $0$. Hàng này chứa các số $-y_{j+1}$ với $k \le j \le n - 2$, nên $V^{\mathsf T} z V = y_k E_{kk}$ theo các chỉ số của $V$. Vậy mỗi bước bỏ đi nhiều nhất một chỉ số, và cần $n - 1$ bước để đến $\mathcal{F}_{L_n}$.
:::

::: solution exr:cdfr-sturm-chain
Gợi ý. Đặt $a_1 = \varepsilon$ và $a_{k+1} = (a_k / d)^{1/2}$, sao cho $a_{d+1} \ge \varepsilon^{2^{-d}} / d$. Cho $X_\varepsilon$ có đường chéo $(a_1, \dots, a_d, 1)$, các phần tử $X_{k n} = X_{n k} = a_{k+1}/2$ với $k = 1, \dots, d$, và $0$ ở chỗ khác. Mọi ràng buộc trừ $X_{11} = 0$ đều đúng, và $X_\varepsilon - \varepsilon E_{11} \in V$. Phần bù Schur của phần tử góc $1$ xác định dương, vì $\sum_{k=1}^{d} a_{k+1}^2 / (4 a_k) = \frac14 < 1$. Mọi nghiệm đều có phần tử $0$ tại $(d, n)$ và $(n, d)$, nên $\operatorname{dist}(X_\varepsilon, \mathcal{S}) \ge a_{d+1} / \sqrt 2$. Với $d = 2$, đây là @ex:cdfr-sturm-exponent, nếu không kể các hằng số và thứ tự của các chỉ số.
:::

::: solution exr:cdfr-chordal
Gợi ý. Với chiều "chỉ khi", cho $v_1, \dots, v_k$ với $k \ge 4$ là một chu trình không có dây cung. Cho đường chéo bằng $1$, phần tử $1$ trên các cạnh $v_i v_{i+1}$ với $i < k$, phần tử $-1$ trên $v_k v_1$, và $0$ trên mọi cạnh khác. Các ma trận con được cho đầy đủ là nửa xác định dương. Trong một ma trận hoàn thiện $X = U^{\mathsf T} U$, các cột đơn vị $u_{v_i}$ có tích trong bằng $1$ thì bằng nhau, nên $u_{v_1} = u_{v_k}$, điều này mâu thuẫn với $\langle u_{v_k}, u_{v_1} \rangle = -1$. Với chiều "khi", dùng sự kiện sau: một đồ thị dây cung không đầy đủ có một cạnh còn thiếu mà khi thêm vào, đồ thị vẫn là đồ thị dây cung và cạnh đó nằm trong đúng một clique cực đại. Điền phần tử này bằng $x = b^{\mathsf T} M^{+} c$ trong ma trận khối có các hàng $(a, b^{\mathsf T}, x)$, $(b, M, c)$ và $(x, c^{\mathsf T}, e)$, và dùng quy nạp theo số cạnh còn thiếu.
:::

::: solution exr:cdfr-lean-duality
```lean
import Mathlib

open Matrix

variable {m n : Type*} [Fintype m] [Fintype n]

theorem cdfr_gap (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) : (c - Aᵀ *ᵥ y) ⬝ᵥ x = c ⬝ᵥ x - b ⬝ᵥ y := by
  rw [sub_dotProduct, mulVec_transpose, ← dotProduct_mulVec, hx, dotProduct_comm y b]

theorem cdfr_weak_duality (K : Set (n → ℝ)) (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ)
    (y : m → ℝ) (hx : A *ᵥ x = b) (hxK : x ∈ K) (hy : ∀ z ∈ K, 0 ≤ (c - Aᵀ *ᵥ y) ⬝ᵥ z) :
    b ⬝ᵥ y ≤ c ⬝ᵥ x := by
  have h := hy x hxK
  rw [cdfr_gap A b c x y hx] at h
  linarith

theorem cdfr_slackness (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) (heq : c ⬝ᵥ x = b ⬝ᵥ y) : (c - Aᵀ *ᵥ y) ⬝ᵥ x = 0 := by
  rw [cdfr_gap A b c x y hx, heq, sub_self]
```
:::
