---
title: "Lời giải"
source: content/G16-symplectic-geometry/04-lagrangian-submanifolds/solutions.md
source_hash: "d4183706"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lagr-opening
1. Mặt thứ nhất được sinh bởi $(1, 1, 0, 0)$ và $(0, 0, 1, -1)$ theo thứ tự $(q_1, q_2, p_1, p_2)$. Giá trị của $\omega_0$ là $1 - 1 = 0$, nên câu trả lời là có. Trong trường hợp thứ hai giá trị là $1 + 1 = 2$, nên câu trả lời là không.
2. Ma trận với các hàng $(a, b)$ và $(c, d)$ phải đối xứng, nên $b = c$. Khi đó $S = \frac12(aq_1^2 + 2bq_1q_2 + dq_2^2)$.
3. Mức $H_1 = 1$ chứa điểm cân bằng ở trên $q_1 = \pi$, $p_1 = 0$, và hai đường cong cắt nhau tại đó. Vậy ở gần các điểm của $L$ nằm trên điểm cân bằng này, tập $L$ gồm hai mặt cắt nhau dọc theo một đường cong.
:::

::: answer chk:lagr-definition
1. Các vectơ của $T_xL$ và không vectơ nào khác. Không gian $T_xL$ đẳng hướng và có số chiều $n$, nên nó bằng phần bù symplectic của nó.
2. Ánh xạ $(q, p) \mapsto (2c - q, p)$. Nó đổi dấu của $\omega_0$, và các điểm bất động của nó là thớ $q = c$.
3. Đường tròn có số chiều $1 < 2$. Nó đẳng hướng, không là Lagrange và không đối đẳng hướng. Mặt cầu $S^3$ là một siêu mặt, nên nó đối đẳng hướng và không có tính chất nào khác.
4. Các hàm $\pi|z_1|^2$ và $\pi|z_2|^2$, với các giá trị $1$ và $2$.
:::

::: answer chk:lagr-cotangent
1. Ta có $d\alpha = (a - 1)\,dq_1 \wedge dq_2$. Vậy $a = 1$ và $b$ tùy ý, với $S = q_1q_2 + bq_1$.
2. Các phương trình $2q_1q_2 = 0$ và $q_1^2 = 0$ cho $q_1 = 0$. Vậy các điểm chung là tất cả các điểm $(0, q_2, 0, 0)$, một đường thẳng.
3. Nó gồm các cặp của một điểm thuộc $K$ và một đối vectơ bằng không trên hướng của $K$. Các thớ có số chiều $2$, và $N^*K$ có số chiều $3$.
4. Không. Trên một phân thớ đối pháp, $\lambda$ bằng không, nhưng trên đồ thị của $\alpha$ nó cho $s_\alpha^*\lambda = \alpha \ne 0$.
:::

::: answer chk:lagr-weinstein
1. Trong bước 1, cho $T_xL \cap N_x = 0$ và cho khẳng định rằng $N_x$ là Lagrange. Trong bước 2, ở chỗ hạt nhân là $(T_xL)^\omega = T_xL$. Trong bước 3, ở chỗ số hạng đầu và số hạng cuối bằng $0$.
2. Với dấu kia, các số hạng ở giữa trở thành $\alpha(v) - \beta(u)$, là số đối của dạng của mô hình. Hai dạng không trùng nhau dọc theo $L$, và bước 4 không thực hiện được.
3. Trong các tọa độ $(t, p)$ của @eq:lagr-torus-neighborhood nó là ánh xạ đồng nhất. Trong $\mathbb{C}^2$ nó đưa $z_j$ đến $w_j = \sqrt{(1 + p_j)/(a_j + p_j)}\;z_j$, trong đó $a_1 = a$, $a_2 = b$ và $p_j = \pi|z_j|^2 - a_j$.
4. Không. Phân thớ pháp của đường cong đẳng cấu với $T^*S^1$ theo @cor:lagr-normal, nên nó tầm thường. Phân thớ pháp của đường cong giữa của dải Möbius không tầm thường. Ngoài ra, một dạng diện tích cho mặt một định hướng.
:::

::: answer chk:lagr-near-identity
1. @thm:lagr-weinstein cần một $\Delta$ compact. Sau đó tính compact cho thấy các đồ thị của $\psi_k$ nằm trong $U$ với $k$ lớn, và nó cho @lem:lagr-near-diffeo.
2. Cho $m = X + iY$ là trung điểm của $z$ và $e^{i\delta}z$. Khi đó $e^{i\delta}z - z = 2i\tan(\frac\delta2)\,m$. Vậy $Q - q = -2\tan(\frac\delta2)Y$ và $P - p = 2\tan(\frac\delta2)X$. Do đó $\alpha = -2\tan(\frac\delta2)(X\,dX + Y\,dY)$, vi phân của $-\tan(\frac\delta2)(X^2 + Y^2)$.
3. Dạng $\alpha_\psi$ đóng và không có không điểm nào. Một dạng khớp trên một đa tạp đóng có không điểm, tại nơi hàm lớn nhất. Vậy $\alpha_\psi$ không khớp, và $H^1(M) \ne 0$.
4. Có. Cho $\psi_t$ ứng với $t\alpha_\psi$, với trường $X_t$. Như trong chứng minh của @thm:lagr-small-fixed-points, $\partial_t\lambda_t = \psi_t^*(i_{X_t}\omega) + da_t$. Ở đây $\lambda_t = h_t^*(t\alpha_\psi)$ với $h_t = \pi \circ F_t$, và dạng này khớp với mỗi $t$. Vậy $i_{X_t}\omega$ khớp với mỗi $t$, và @lem:hflw-primitive cho một hàm Hamilton trơn theo $t$.
:::

::: answer chk:lagr-self-intersection
1. Nếu ta đảo định hướng của $L$, cả hai cơ sở đổi định hướng, và mỗi dấu giữ nguyên. Nếu ta đảo định hướng của $M$, mỗi dấu đổi, và số đó cũng đổi dấu.
2. Với $n = 1, 3, 5$, vì $\chi(S^n) = 1 + (-1)^n$.
3. Không. Nếu $\varphi_H(L) \cap L = \emptyset$, thì các ánh xạ $\varphi_H^s|_L$ là một phép đẩy lệch không có điểm chung, và $L \cdot L = 0$. Nhưng $L \cdot L = -\chi(S^2) = -2$.
4. Mặt xuyến có $\chi = 0$, nên số đó là $0$. Với cách thứ hai, hãy dời nhân tử thứ nhất đến đường tròn ở độ cao $\frac s2$ và giữ nhân tử thứ hai. Tại $s = 1$ không có điểm chung nào, nên tổng lại là $0$.
:::

::: answer chk:lagr-exact
1. Các đường cong với $\int_0^1 u(q)\,dq = 0$, vì $\lambda = u\,dq$ trên đường cong.
2. Không. Tích phân trên đường tròn thứ $j$ là $-a_j$ nếu đường tròn chạy ngược chiều kim đồng hồ.
3. Diện tích được nhân với $c^2$, nên mỗi thùy có diện tích $\frac23c^2$.
4. Mặt cầu Whitney không được nhúng. Nó có một điểm kép.
:::

::: answer chk:lagr-area-class
1. Diện tích là $-3\pi r^2$, và chỉ số là $-6$.
2. Chỉ số là $0$. Ta có $z(\pi - t) = -z(t)$, nên $z'(\pi - t) = z'(t)$. Hướng của $z'$ tại $t$ và tại $\pi - t$ là như nhau, nên bậc $k$ của nó thỏa mãn $k = -k$.
3. Không. Ở đây $d = 2$ và $a' - a = 1$, không là một bội của $2$. Vậy @prop:lagr-product-tori là đủ. Định lý Chekanov cũng loại trừ điều này, vì các giá trị nhỏ nhất là $1$ và $2$.
4. Hai đĩa có diện tích khác nhau. Nếu $D$ là đĩa đóng nhỏ hơn và $B$ là đĩa mở lớn hơn, thì $\varphi(B) \setminus D$ có diện tích dương, và không có mâu thuẫn nào.
:::

## Bài tập

::: solution exr:lagr-four-planes
Một mặt phẳng là Lagrange nếu $\omega_0(u, w) = 0$ với một cơ sở $u, w$. Mặt phẳng thứ nhất có $\omega_0(\partial_{q_1}, \partial_{p_2}) = 0$, nên câu trả lời là có. Mặt phẳng thứ hai có cơ sở $\partial_{q_1} + \partial_{q_2}$, $\partial_{p_1} + \partial_{p_2}$ với giá trị $2$, nên câu trả lời là không. Mặt phẳng thứ ba là đồ thị của ma trận đối xứng với các hàng $(0, 1)$ và $(1, 0)$, nên câu trả lời là có. Mặt phẳng thứ tư là đồ thị của ma trận với các hàng $(0, -1)$ và $(1, 0)$, vốn không đối xứng. Cơ sở $\partial_{q_1} + \partial_{p_2}$, $\partial_{q_2} - \partial_{p_1}$ có giá trị $-1 - 1 = -2$, nên câu trả lời là không.
:::

::: solution exr:lagr-curves
Mặt có số chiều $2$, nên $n = 1$, và đường cong có số chiều $1 = n$. Hai vectơ $u, w$ của một đường thẳng là các bội $u = av$, $w = bv$, nên $\omega(u, w) = ab\,\omega(v, v) = 0$. Trong một đa tạp có số chiều $2n$ với $n \ge 2$, một đường cong không có số chiều $n$. Vậy nó đẳng hướng nhưng không bao giờ là Lagrange.
:::

::: solution exr:lagr-line-graph
Đồ thị là đường thẳng $p = 2q$, và $S = q^2$. Số $S(c) - S(0) = \int_0^c 2q\,dq = c^2$ là diện tích giữa đồ thị và lát cắt không trên khoảng từ $0$ đến $c$. Đó là một tam giác với các cạnh $c$ và $2c$. Đồ thị chỉ gặp lát cắt không tại $q = 0$, điểm tới hạn của $S$.
:::

::: solution exr:lagr-cylinder-circle
1. Trên $L$ ta có $\lambda = u\,dq$. Dạng này khớp khi và chỉ khi $\int_0^1 u\,dq = 0$. Tích phân là diện tích của phần nằm trên lát cắt không trừ đi diện tích của phần nằm dưới. Vậy nó là $0$ khi và chỉ khi hai diện tích bằng nhau.
2. Cho $S(q) = \int_0^q u$, một hàm với chu kỳ $1$. Cho $\chi$ là một hàm trơn của $p$ với giá compact và $\chi(p) = 1$ với $|p| \le \max|u| + 1$. Đặt $H(q, p) = -\chi(p)S(q)$. Chừng nào $|p| \le \max|u| + 1$, các phương trình là $q' = 0$ và $p' = u(q)$. Vậy điểm $(q, 0)$ dời đến $(q, tu(q))$, và điểm này ở lại trong miền đó với $0 \le t \le 1$. Tại $t = 1$ ta được $L$.
:::

::: solution exr:lagr-local-function
Cho $s \colon U \to L$ là nghịch đảo của $\pi|_L$. Khi đó $s(q) = (q, \alpha_q)$ với một $1$-dạng trơn $\alpha$ trên $U$, và $L = \Gamma_\alpha$. Theo @prop:lagr-graph, áp dụng cho đa tạp $U$, dạng $\alpha$ đóng. Trong một lân cận vi phôi với một hình cầu, nó khớp theo @thm:drc-poincare-lemma, nên $\alpha = dS$ ở đó. Một hàm duy nhất trên toàn bộ $U$ tồn tại khi và chỉ khi lớp $[\alpha] \in H^1(U)$ là $0$. Theo @prop:lagr-tautological điều này có nghĩa là $L$ khớp. Nếu $H^1(U) = 0$, điều này luôn đúng.
:::

::: solution exr:lagr-conormal-point
Với $K = \{ x \}$ không gian $T_xK$ là $0$, nên không có điều kiện nào trên $p$, và $N^*K = T_x^*Q$. Nói chung, thớ của $N^*K$ trên một điểm $q \in K$ là một không gian vectơ có số chiều $n - \dim_q K$, và nó là một tập con đóng của $N^*K$. Nếu $N^*K$ compact, thì mỗi thớ compact, nên số chiều của nó là $0$. Khi đó $\dim K = n$, và $N^*K$ là một bản sao của $K$ trong lát cắt không. Vậy $K$ compact và mở trong $Q$. Các đa tạp con có phân thớ đối pháp compact là hợp của hữu hạn thành phần compact của $Q$.
:::

::: solution exr:lagr-two-circles
Các đường tròn là đường cong trong một mặt, nên chúng là Lagrange, và tích của chúng cũng vậy. Cho $a \ne 2\pi$. Sau một phép quay ta có $C_1 = \{ h = c \}$ với $a = 2\pi(1 - c)$, nên $c \ne 0$. Theo @prop:lagr-equator có một hàm $H$ trên $S^2$ với $\varphi_H(C_1) \cap C_1 = \emptyset$. Lấy $K(u, v) = H(u)$ trên tích. Dòng của nó là $\varphi_H^t \times \mathrm{id}$. Vậy $\varphi_K(C_1 \times C_2) = \varphi_H(C_1) \times C_2$, và tập này không gặp $C_1 \times C_2$. Với $b \ne 2\pi$ hãy dùng nhân tử thứ hai.
:::

::: solution exr:lagr-antidiagonal
Phép kéo lùi của dạng này qua $x \mapsto (x, -x)$ là $a\sigma - b\sigma$, vì ánh xạ xuyên tâm đối đổi dấu của $\sigma$. Vậy phản đường chéo là Lagrange khi và chỉ khi $a = b$. Phép kéo lùi qua $x \mapsto (x, x)$ là $(a + b)\sigma$, không bao giờ là $0$. Với $a = b$ cho $\tau(x, y) = (-y, -x)$. Khi đó $\tau \circ \tau = \mathrm{id}$ và $\tau^*(\operatorname{pr}_1^*\sigma) = -\operatorname{pr}_2^*\sigma$, và điều tương tự đúng khi đổi chỗ hai nhân tử. Vậy $\tau$ đổi dấu của dạng. Các điểm bất động là các cặp với $y = -x$.
:::

::: solution exr:lagr-characteristics
Từ $T_xL \subseteq T_xS$ ta được $(T_xS)^\omega \subseteq (T_xL)^\omega = T_xL$. Đây là khẳng định thứ nhất.

Ở gần $x \in L$ cho $v$ là một trường không có không điểm trên $S$ và sinh ra các đường thẳng $(T_yS)^\omega$. Theo khẳng định thứ nhất, $v$ tiếp xúc với $L$ tại các điểm của $L$. Vậy quỹ đạo của $x$ đối với trường $v|_L$ trên $L$ cũng là một quỹ đạo đối với $v$ trên $S$, và quỹ đạo là duy nhất. Do đó đường đặc trưng đi qua $x$ nằm trong $L$ ở gần $x$. Cho $c \colon I \to S$ là một tham số hóa của toàn bộ đường đặc trưng với $c(0) \in L$. Tập $\{ t : c(t) \in L \}$ mở theo lập luận này, và nó đóng, vì $L$ là một tập con đóng của $S$. Vì $I$ liên thông, tập này là $I$.

Xuyến $T(a, b)$ nằm trong mặt cầu $\pi(|z_1|^2 + |z_2|^2) = a + b$. Các đường đặc trưng của mặt cầu là các đường tròn $t \mapsto e^{it}z$. Vậy xuyến chứa đường tròn $\{ e^{it}z \}$ đi qua mỗi điểm $z$ của nó.
:::

::: solution exr:lagr-displace-compact
Cho $K$ nằm trong hình cầu đóng bán kính $R > 0$ quanh $0$. Chọn một vectơ $a$ với $|a| = 3R$ và một hàm $\beta$ có giá compact và bằng $1$ trên hình cầu bán kính $5R$ (@prop:pou-cutoff). Đặt $H(z) = \beta(z)\,\omega_0(a, z)$. Trên hình cầu bán kính $5R$ ta có $dH = \omega_0(a, \cdot)$, nên $X_H = a$. Với $z \in K$ và $0 \le t \le 1$ điểm $z + ta$ có chuẩn nhiều nhất là $4R$, nên nó ở lại trong hình cầu này. Do đó $\varphi_H(z) = z + a$, và $|z + a| \ge 3R - R = 2R$. Vậy $\varphi_H(z) \notin K$.
:::

::: solution exr:lagr-genus-two
Theo @cor:lagr-euclidean một mặt như vậy có $\chi = 0$, nhưng giống $2$ cho $\chi = 2 - 4 = -2$. Trong phân thớ đối tiếp xúc $T^*\Sigma$ của một mặt $\Sigma$ có giống $2$, lát cắt không là một đa tạp con Lagrange vi phôi với $\Sigma$. Theo @thm:lagr-self-intersection, $L \cdot L = -\chi(\Sigma) = 2$.
:::

::: solution exr:lagr-form-without-zeros
Ánh xạ $T_{t\alpha}$ là một vi phôi symplectic, vì $t\alpha$ đóng. Nó biến lát cắt không thành $\Gamma_{t\alpha}$. Một điểm chung với lát cắt không là một điểm $q$ với $t\alpha_q = 0$, và không có điểm nào như vậy. Trên $T^n$ với $n \ge 1$ lấy $\alpha = dx_1$. Một hàm $S$ trên đa tạp đóng $Q$ có một giá trị lớn nhất, và $dS = 0$ ở đó. Vậy một dạng không có không điểm thì không khớp, và $\Gamma_{dS}$ gặp lát cắt không với mỗi $S$.
:::

::: solution exr:lagr-torus-everywhere
1. Theo @thm:darb-darboux một điểm của tập mở có một lân cận trong tập này vi phôi symplectic với một tập mở $W$ của $\mathbb{R}^4$ với $0 \in W$. Tập $W$ chứa một hình cầu bán kính $r > 0$ quanh $0$. Các điểm của $T(a, a)$ có chuẩn $\sqrt{2a/\pi}$. Với $a$ nhỏ chuẩn này nhỏ hơn $r$, và xuyến nằm trong hình cầu.
2. Lấy $T(a, a)$ với vô hạn giá trị nhỏ của $a$. Hai xuyến trong số đó rời nhau, vì $|z_1|$ khác nhau. Nếu một vi phôi symplectic của $\mathbb{R}^4$ biến $T(a, a)$ thành toàn bộ $T(b, b)$, thì $a = b$ theo @prop:lagr-product-tori.
3. Chỉ mặt xuyến. Nó xuất hiện theo phần 1. Không gian $\mathbb{R}^4$ là một trong các đa tạp đó, và theo @cor:lagr-euclidean không mặt nào khác thuộc loại này xuất hiện ở đó.
:::

::: solution exr:lagr-surgery
1. Xét $F \colon \gamma \times S^1 \to \mathbb{C}^2$, $F(\zeta, x) = \zeta x$. Với $z = \zeta x$ ta có $z_1^2 + z_2^2 = \zeta^2$. Trong một hình quạt có góc nhỏ hơn $\pi$, ánh xạ $\zeta \mapsto \zeta^2$ là đơn ánh, và nghịch đảo của nó liên tục. Vậy $\zeta$ phụ thuộc liên tục vào $z$, và $x = z/\zeta$ cũng vậy. Cho $\dot\zeta$ tiếp xúc với $\gamma$ và $\xi$ tiếp xúc với $S^1$ tại $x$, nên $x \cdot \xi = 0$. Đạo hàm của $F$ nhận giá trị $\dot\zeta x + \zeta\xi$. Nếu giá trị này là $0$, thành phần dọc theo $x$ cho $\dot\zeta = 0$, và khi đó $\xi = 0$. Vậy $F$ là một phép dìm và là một phép đồng phôi lên ảnh của nó, và $\Sigma_\gamma$ là một mặt nhúng. Với $\omega_0(v, w) = \operatorname{Im}\sum_j \bar v_jw_j$ ta được $\omega_0(\dot\zeta x, \zeta\xi) = \operatorname{Im}(\bar{\dot\zeta}\zeta)\,x \cdot \xi = 0$. Vậy $\Sigma_\gamma$ là Lagrange.
2. Cho mặt đó là $\mathbb{R}^2 \cup i\mathbb{R}^2$ trong hình cầu bán kính $2\varepsilon$. Chọn một đường cong trơn $\gamma$ trong góc phần tư thứ nhất đóng bỏ đi $0$, trùng với nửa trục thực dương và nửa trục ảo dương với $|\zeta| \ge \varepsilon$. Hình quạt của nó có góc $\frac\pi2$. Với $|\zeta| \ge \varepsilon$ mặt $\Sigma_\gamma$ là $\mathbb{R}^2 \cup i\mathbb{R}^2$. Vậy ta có thể thay hai đĩa bán kính $\varepsilon$ bằng phần của $\Sigma_\gamma$ trong hình cầu, là một hình trụ. Kết quả không có điểm kép và là Lagrange. Hai đĩa có đặc trưng Euler $2$ và một hình trụ có $0$. Vậy $\chi$ giảm đi $2$.
3. Với $x \ne 0$ viết $w(x, y) = (1 + iy)|x| \cdot \frac{x}{|x|}$. Với $y = \sin t$ và $|x| = \cos t$ nhân tử thứ nhất là điểm $\cos t\,(1 + i\sin t)$ của hình số tám với $|t| < \frac\pi2$. Vậy $\gamma$ là thùy bên phải bỏ đi $0$. Hãy thay hai đầu của đường cong này ở gần $0$ bằng một cung có phần thực dương. Đường cong đóng mới được nhúng và compact trong nửa mặt phẳng $\operatorname{Re}\zeta > 0$, nên hình quạt của nó có góc nhỏ hơn $\pi$. Theo phần 1 nó cho một xuyến Lagrange nhúng. Điều này phù hợp với phần 2, vì $2 - 2 = 0$.
:::

::: solution exr:lagr-rotation-number
Cho $u = \gamma'/|\gamma'|$, một số phức đơn vị. Tiếp tuyến là $u\mathbb{R}$, nên $\rho = u^2$. Bậc của $u^2$ bằng hai lần bậc của $u$, và đây là khẳng định. Vậy chỉ các số chẵn xuất hiện. Tất cả các số chẵn đều xuất hiện. Một đường tròn chạy $k$ lần, $k \ne 0$, có chỉ số quay $k$ và chỉ số Maslov $2k$, còn hình số tám trong @ex:lagr-figure-eight có chỉ số Maslov $0$.
:::

::: solution exr:lagr-klein
1. Ở nơi $u$ không là một cực, $L$ là đồ thị của ánh xạ trơn $(\theta, h) \mapsto (-2\theta, \frac h2)$. Ở gần cực bắc viết $u = (\rho e^{i\theta}, \sqrt{1 - \rho^2})$ với $-1 < \rho < 1$, trong đó thành phần thứ nhất là một điểm của mặt phẳng nằm ngang. Các điểm của $L$ là
$$ F(\rho, \theta) = \bigl( (\rho e^{i\theta}, h) ,\; (re^{-2i\theta}, \tfrac h2) \bigr) , \qquad h = \sqrt{1 - \rho^2} , \quad r = \tfrac12\sqrt{3 + \rho^2} . $$
Các $\rho$ âm không cho điều gì mới, vì $F(-\rho, \theta + \pi) = F(\rho, \theta)$. Với $\rho = 0$ ta được các điểm của bao đóng mà $u$ ở cực. Nếu hai cặp $(\rho, \theta)$ có cùng ảnh, thì $e^{-2i\theta}$ là như nhau, nên $\theta$ là như nhau sai khác $\pi$, và khi đó $\rho$ là như nhau sai khác phép đổi này. Vậy $F$ là đơn ánh trên thương theo $(\rho, \theta) \sim (-\rho, \theta + \pi)$. Đạo hàm theo $\rho$ có thành phần thứ nhất $e^{i\theta} \ne 0$ trong mặt phẳng của $u$, và ở đó đạo hàm theo $\theta$ có $i\rho e^{i\theta}$, trực giao với nó. Đạo hàm theo $\theta$ có thành phần $-2ire^{-2i\theta} \ne 0$ trong mặt phẳng của $v$. Vậy hai đạo hàm độc lập tuyến tính, và $F$ là một phép dìm. Cực nam cũng như vậy với $-h$. Vậy bao đóng $L$ là ảnh của một mặt compact dưới một phép dìm đơn ánh, và đây là một mặt nhúng.
2. Trong các tọa độ $(\theta, h)$ phép kéo lùi của $\sigma \oplus \sigma$ là $d\theta \wedge dh + d(-2\theta) \wedge d(\frac h2) = d\theta \wedge dh - d\theta \wedge dh = 0$. Các điểm mà $u$ là một cực là giới hạn của các điểm như vậy, và dạng này liên tục trên $L$. Vậy nó là $0$ trên toàn bộ $L$.
3. Phần của $L$ với $h \ge 0$ là hình chữ nhật $-1 \le \rho \le 1$, $0 \le \theta \le \pi$ với $(\rho, \pi)$ được dán vào $(-\rho, 0)$. Đây là một dải Möbius, và biên của nó là đường tròn $h = 0$. Phần với $h \le 0$ là một dải thứ hai. Vậy $L$ gồm hai dải Möbius được dán dọc theo biên của chúng. Nó liên thông, đóng và không định hướng được, và $\chi(L) = 0 + 0 - 0 = 0$. Theo @cor:cw-distinct-surfaces nó là chai Klein.
:::

::: solution exr:lagr-pendulum-image
Dời nhiều điểm của $C$ bằng các bước Runge-Kutta nhỏ, và áp dụng chương trình của @sec:lagr-area-class cho các ảnh. Với $4000$ điểm và $1000$ bước, kết quả là diện tích $3.1416$ và chỉ số $2$ khi không có ma sát, và diện tích $1.1557$ và chỉ số $2$ khi có ma sát.

*Chỉ số.* Trong khi chuyển động, ảnh luôn là một đường cong nhúng, và hướng tiếp tuyến của nó thay đổi liên tục theo thời gian. Vậy chỉ số quay vẫn là $1$ và chỉ số vẫn là $2$, dù có ma sát hay không.

*Diện tích.* Dòng của con lắc là Hamilton, nên $\int -\lambda$ giữ giá trị $\pi$. Khi có ma sát, độ phân kỳ của trường là $-\frac1{10}$. Vậy diện tích $A$ bên trong đường cong thỏa mãn $A' = -\frac1{10}A$, và tại thời điểm $10$ nó là $\pi e^{-1} = 1.1557\ldots$
:::

::: solution exr:lagr-lean-symmetric
Đồ thị có số chiều $n$, nên nó là Lagrange khi và chỉ khi $\omega_0$ bằng không trên nó. Đây là @eq:lagr-opening-graph cho một ma trận tổng quát: $u \cdot Aw - Au \cdot w = u \cdot (A - A^{\mathsf T})w$. Biểu thức này bằng không với mọi $u, w$ khi và chỉ khi $A = A^{\mathsf T}$. Trong Lean các vectơ đơn vị $e_j$ và $e_i$ cho các phần tử.

```lean
example (n : ℕ) (A : Matrix (Fin n) (Fin n) ℝ) :
    (∀ u w : Fin n → ℝ, u ⬝ᵥ (A *ᵥ w) - (A *ᵥ u) ⬝ᵥ w = 0) ↔ A.IsSymm := by
  have move : ∀ u w : Fin n → ℝ, (A *ᵥ u) ⬝ᵥ w = u ⬝ᵥ (Aᵀ *ᵥ w) := fun u w => by
    rw [dotProduct_comm, Matrix.dotProduct_mulVec, dotProduct_comm, Matrix.mulVec_transpose]
  constructor
  · intro h
    ext i j
    have := h (Pi.single j 1) (Pi.single i 1)
    simp at this
    simp [Matrix.transpose_apply]
    linarith
  · intro h u w
    rw [move, h.eq, sub_self]
```
:::
