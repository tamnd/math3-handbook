---
title: Khi không có luật điều khiển liên tục nào
source: content/C24-control-theory/05-lyapunov-control/07-lyct-brockett.md
source_hash: "74eb43d5"
translator: agent
reviewed_by: ""
---

Một xe một bánh trên mặt phẳng có vị trí $(x, y)$ và hướng $\theta$. Nó có thể lăn về phía trước với tốc độ $u_1$ và quay với tốc độ góc $u_2$:
$$ x' = u_1 \cos \theta , \qquad y' = u_1 \sin \theta , \qquad \theta' = u_2 . $$ {#eq:lyct-unicycle}
Nó không thể trượt ngang. Dù vậy nó vẫn có thể tới mỗi trạng thái. Để đi từ $(0, 0, 0)$ tới $(0, d, 0)$, hãy quay một góc $\pi / 2$, lăn một quãng đường $d$, rồi quay lại một góc $-\pi / 2$. Có một luật điều khiển $u = k(x, y, \theta)$ đưa nó về gốc tọa độ từ mỗi điểm xuất phát ở gần hay không? Mục này chỉ ra rằng không có luật điều khiển Lipschitz địa phương nào làm được điều đó.

## Định lý Brockett

Với một tập $A$ viết $F(A) = \{ F(x) : x \in A \}$, và cho $B_r$ là hình cầu mở bán kính $r$ tâm $0$.

Chứng minh của định lý dưới đây dùng định lý điểm bất động Brouwer, @thm:cmap-brouwer. Định lý này nói rằng mỗi ánh xạ liên tục từ hình cầu đơn vị đóng $\bar B$ của $\mathbb{R}^n$ vào chính nó có một điểm bất động. Chứng minh của nó với $n \ge 2$ nằm trong cuốn G5 về tôpô đại số. Cho $S = \{ y : |y| = 1 \}$ là mặt cầu đơn vị. Ta cần ba kết quả về các ánh xạ vào $S$.

::: lemma lem:lyct-no-retraction (Thác triển các ánh xạ của mặt cầu) {lean="none: chưa có kế hoạch gắn với Lean"}
1. Không có ánh xạ liên tục $R \colon \bar B \to S$ nào có $R(y) = y$ với mọi $y \in S$.
2. Cho $h \colon S \times [0, 1] \to S$ liên tục, và cho $h_0 = h(\cdot, 0)$ là thu hẹp trên $S$ của một ánh xạ liên tục $\bar B \to S$. Khi đó $h_1 = h(\cdot, 1)$ cũng là một thu hẹp như vậy.
3. Ánh xạ $y \mapsto -y$ của $S$ không phải là thu hẹp của một ánh xạ liên tục $\bar B \to S$.
:::

::: proof
*Phần 1.* Giả sử $R$ tồn tại. Ánh xạ $y \mapsto -R(y)$ đưa $\bar B$ vào $S \subseteq \bar B$, nên nó có một điểm bất động $y$ theo @thm:cmap-brouwer. Khi đó $y = -R(y) \in S$, nên $R(y) = y$ và $y = -y$. Do đó $y = 0$, điểm này không thuộc $S$.

*Phần 2.* Cho $g_0 \colon \bar B \to S$ liên tục với $g_0 = h_0$ trên $S$. Đặt $g(y) = g_0(2y)$ khi $|y| \le \frac12$, và $g(y) = h(y / |y|, 2|y| - 1)$ khi $\frac12 \le |y| \le 1$. Với $|y| = \frac12$ cả hai công thức cho $g_0(2y) = h_0(2y)$, nên $g$ liên tục trên $\bar B$. Với $|y| = 1$ nó cho $h_1(y)$.

*Phần 3.* Nếu $y \mapsto -y$ là thu hẹp của một ánh xạ liên tục $g \colon \bar B \to S$, thì $R = -g$ sẽ mâu thuẫn với phần 1.
:::

::: theorem thm:lyct-brockett (Điều kiện Brockett) {lean="none: Mathlib chỉ có định lý Brouwer trong các trường hợp đặc biệt; chưa có kế hoạch gắn với Lean"}
Cho $W \subseteq \mathbb{R}^n$ mở với $0 \in W$, cho $F \colon W \to \mathbb{R}^n$ Lipschitz địa phương với $F(0) = 0$, và cho gốc tọa độ ổn định tiệm cận đối với $x' = F(x)$. Khi đó có một $r_0 > 0$ sao cho với mỗi $r \in (0, r_0]$ tập $F(B_r)$ chứa một hình cầu $B_\rho$ với $\rho > 0$.
:::

Nói bằng lời: gần một điểm cân bằng ổn định tiệm cận, trường nhận mọi giá trị nhỏ. Điều kiện này được gọi là **điều kiện Brockett**. Với một hệ $x' = f(x, u)$ và một luật điều khiển $u = k(x)$, trường vòng kín là $F(x) = f(x, k(x))$. Vậy khi $k$ Lipschitz địa phương với $k(0) = 0$, một luật điều khiển làm ổn định chỉ có thể tồn tại nếu $f$ ánh xạ mỗi lân cận của $(0, 0)$ lên một lân cận của $0$.

Chứng minh có bốn bước. Đầu tiên chọn $r_0$ sao cho các nghiệm xuất phát từ $\bar B_{r_0}$ nằm trong $W$ và dần tới $0$. Khi đó $F$ không có không điểm nào trên mỗi mặt cầu $S_r$, và luồng cho một phép đồng luân không có không điểm từ $F$ tới một bội âm của $x$ trên $S_r$. Nếu $F$ bỏ sót một giá trị nhỏ $p$ trên $\bar B_r$, thì $F - p$, chuẩn hóa về độ dài $1$, cùng với phép đồng luân này sẽ thác triển $y \mapsto -y$ từ $S$ lên $\bar B$. Phần 3 của @lem:lyct-no-retraction nói rằng không có thác triển như vậy.

::: proof
*Chọn $r_0$.* Lấy $r_1 > 0$ với $\bar B_{r_1} \subseteq W$. Theo tính ổn định và tính hút (@def:lyap-asymptotic) có một $r_0 > 0$ sao cho mỗi nghiệm xuất phát từ $\bar B_{r_0}$ tồn tại với mọi $t \ge 0$, nằm trong $B_{r_1}$ và dần tới $0$. Cố định $r \in (0, r_0]$, cho $S_r$ là mặt cầu $|x| = r$, và cho $\varphi_t$ là luồng, như trong @def:exu-flow.

*Không có điểm cân bằng và không có điểm tuần hoàn trên $S_r$.* Cho $x \in S_r$ và $\tau > 0$. Nếu $\varphi_\tau(x) = x$, thì $\varphi_{j\tau}(x) = x$ với mọi $j$, và $\varphi_{j\tau}(x) \to 0$, nên $x = 0$, điều này sai. Tương tự, $F(x) \ne 0$, vì nếu không thì $\varphi_t(x) = x$ với mọi $t$.

*Một thời điểm $T$.* Theo tính ổn định có một $\delta > 0$ sao cho các nghiệm xuất phát từ $B_\delta$ nằm trong $B_{r/2}$. Mỗi $x \in S_r$ có một thời điểm $t_x$ với $|\varphi_{t_x}(x)| < \delta$. Theo @prop:dep-flow-continuous điều này cũng đúng với mọi điểm của một lân cận mở của $x$. Hữu hạn lân cận như vậy phủ tập compact $S_r$. Cho $T$ là thời điểm lớn nhất trong các thời điểm của chúng. Khi đó $|\varphi_T(x)| < r / 2$ với mọi $x \in S_r$.

*Một phép đồng luân tới $-x$.* Với $x \in S_r$ và $\tau \in [0, 2T]$ đặt
$$ H(x, \tau) = \begin{cases} F(x) & \tau = 0 , \\ \big( \varphi_\tau(x) - x \big) / \tau & 0 < \tau \le T , \\ \big( (2 - \tau / T) \varphi_T(x) - x \big) / T & T \le \tau \le 2T . \end{cases} $$
Hai công thức trùng nhau tại $\tau = T$. Ánh xạ $H$ liên tục với $\tau > 0$ theo @prop:dep-flow-continuous. Tại $\tau = 0$ viết $(\varphi_\tau(x) - x) / \tau = \frac1\tau \int_0^\tau F(\varphi_s(x)) \, ds$. Luồng liên tục đều trên tập compact $[0, T] \times S_r$, và $F$ liên tục đều trên $\bar B_{r_1}$. Vậy giá trị trung bình này dần tới $F(x)$ khi $\tau \to 0$, đều theo $x$, và $H$ liên tục. Nó không có không điểm nào. Với $\tau = 0$ và $0 < \tau \le T$ điều này đã được chỉ ra ở trên. Với $T \le \tau \le 2T$ thừa số $2 - \tau / T$ nằm trong $[0, 1]$, nên số hạng thứ nhất có độ dài nhỏ hơn $r / 2 < |x|$. Tại $\tau = 2T$ ta được $H(x, 2T) = -x / T$.

*Brouwer.* Số $m = \min \{ |F(x)| : x \in S_r \}$ dương. Cho $|p| < m$, và giả sử $F(x) \ne p$ với mọi $x \in \bar B_r$. Viết $N(v) = v / |v|$ với $v \ne 0$. Khi đó $g(y) = N(F(ry) - p)$ là một ánh xạ liên tục $\bar B \to S$. Với $y \in S$ và $\sigma \in [0, 2]$ đặt
$$ h(y, \sigma) = \begin{cases} N\big( F(ry) - (1 - \sigma) p \big) & 0 \le \sigma \le 1 , \\ N\big( H(ry, 2T(\sigma - 1)) \big) & 1 \le \sigma \le 2 . \end{cases} $$
Vectơ thứ nhất khác $0$, vì $|F(ry)| \ge m > |p|$, và $H$ không có không điểm nào. Tại $\sigma = 1$ cả hai công thức cho $N(F(ry))$. Vậy $h$ liên tục, và sau phép đổi tham số $\sigma = 2s$ nó là một ánh xạ $S \times [0, 1] \to S$. Tại $\sigma = 0$ nó bằng $g$ trên $S$, và tại $\sigma = 2$ nó bằng $N(-ry / T) = -y$. Theo phần 2 của @lem:lyct-no-retraction ánh xạ $y \mapsto -y$ của $S$ là thu hẹp của một ánh xạ liên tục $\bar B \to S$. Điều này mâu thuẫn với phần 3. Vậy $F(x) = p$ với một $x \in \bar B_r$ nào đó.

*Hình cầu.* Ta đã chứng minh rằng $F(\bar B_r) \supseteq B_{m(r)}$ với mỗi $r \in (0, r_0]$, với $m(r) > 0$. Với hình cầu mở, $F(B_r) \supseteq F(\bar B_{r/2}) \supseteq B_\rho$ với $\rho = m(r/2)$.
:::

Với $n = 1$ không cần tôpô. Trường không có không điểm nào trên $0 < |x| \le r_0$. Nếu $F(x) > 0$ với một $x \in (0, r_0]$ nào đó, thì $F > 0$ trên $(0, r_0]$ theo định lý giá trị trung gian, và nghiệm xuất phát từ $r_0 / 2$ đi ra xa $0$. Vậy $F < 0$ trên $(0, r_0]$ và, tương tự, $F > 0$ trên $[-r_0, 0)$. Khi đó định lý giá trị trung gian cho $F([-r, r]) \supseteq [F(r), F(-r)]$, một khoảng chứa $0$ ở bên trong.

Định lý được Brockett phát biểu năm 1983 [@brockett1983]. Sontag trình bày nó cho dữ liệu thuộc lớp $C^1$ trong [@sontag1998, Theorem 22, p. 253], và ông chứng minh nó bằng một phép đồng luân, như ở trên, và bậc của một ánh xạ [@sontag1998, Section 5.9, pp. 254-255]. Điều kiện này là cần nhưng không đủ. Với $x_1' = u$, $x_2' = x_2$ ánh xạ $f(x, u) = (u, x_2)$ đưa mỗi lân cận của $(0, 0)$ lên một lân cận của $0$. Nhưng $x_2' = x_2$ không chịu tác động của điều khiển, và không luật điều khiển nào làm gốc tọa độ ổn định.

## Các hệ không có trường trôi

::: corollary cor:lyct-driftless (Các hệ không có trường trôi) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $g_1, \dots, g_m \colon \mathbb{R}^n \to \mathbb{R}^n$ Lipschitz địa phương với $m < n$, và cho $g_1(0), \dots, g_m(0)$ độc lập tuyến tính. Với hệ
$$ x' = u_1 g_1(x) + \dots + u_m g_m(x) = G(x) u $$ {#eq:lyct-driftless}
không có luật điều khiển Lipschitz địa phương $k \colon \mathbb{R}^n \to \mathbb{R}^m$ nào với $k(0) = 0$ làm gốc tọa độ ổn định tiệm cận.
:::

::: proof
Giả sử $k$ là một luật điều khiển như vậy. Khi đó $F(x) = G(x) k(x)$ Lipschitz địa phương, vì tổng và tích của các hàm Lipschitz địa phương là Lipschitz địa phương, và $F(0) = 0$. Vì $m < n$ nên có một vectơ $e \ne 0$ trực giao với $g_1(0), \dots, g_m(0)$. Cho $\Pi$ là phép chiếu trực giao lên không gian sinh bởi $g_1(0), \dots, g_m(0)$. Định thức Gram $\det \big( \Pi g_i(x) \cdot \Pi g_j(x) \big)_{i, j \le m}$ là một hàm liên tục của $x$, và tại $x = 0$ nó là định thức Gram của các vectơ độc lập, nên khác $0$. Vậy có một $r_2 > 0$ sao cho $\Pi g_1(x), \dots, \Pi g_m(x)$ độc lập tuyến tính khi $|x| < r_2$.

Cho $|x| < r_2$ và $F(x) = \varepsilon e$ với một số thực $\varepsilon$. Áp dụng $\Pi$: $\sum_i k_i(x) \, \Pi g_i(x) = \varepsilon \Pi e = 0$. Vậy $k(x) = 0$, và khi đó $\varepsilon e = F(x) = 0$, nên $\varepsilon = 0$. Do đó với $r \le r_2$ tập $F(B_r)$ không chứa điểm $\varepsilon e$ nào với $\varepsilon \ne 0$, và nó không phải là một lân cận của $0$. Điều này mâu thuẫn với @thm:lyct-brockett.
:::

::: example ex:lyct-unicycle (Xe một bánh)
Với @eq:lyct-unicycle các trường là $g_1 = (\cos \theta, \sin \theta, 0)$ và $g_2 = (0, 0, 1)$. Tại gốc tọa độ chúng là $(1, 0, 0)$ và $(0, 0, 1)$, hai vectơ độc lập, và $m = 2 < 3$. Vậy không có luật điều khiển Lipschitz địa phương $k$ nào với $k(0) = 0$ làm gốc tọa độ ổn định tiệm cận, mặc dù xe một bánh có thể tới mỗi trạng thái. Vectơ $e = (0, 1, 0)$ của chứng minh là chuyển động ngang. Tại các trạng thái với $|\theta| \le \theta_0 < \pi / 2$ vận tốc $(x', y') = u_1 (\cos \theta, \sin \theta)$ nằm trong hai hình quạt $|y'| \le |x'| \tan \theta_0$. Vậy nó không bao giờ bằng $(0, \varepsilon)$ với $\varepsilon \ne 0$. @fig:lyct-brockett cho thấy điều này.
:::

::: figure fig:lyct-brockett {fig=c24-lyct-brockett width=0.6}
Các vận tốc $(x', y')$ của xe một bánh tại các trạng thái với $|\theta| \le 0.3$ và các điều khiển với $|u_1| \le 1$. Chúng lấp đầy hai hình quạt quanh trục $x'$. Với mọi $\varepsilon \ne 0$, vận tốc ngang $(0, \varepsilon)$ không nằm trong số đó, nên trường vòng kín của một luật điều khiển không nhận mọi giá trị nhỏ.
:::

Lối thoát là từ bỏ các luật điều khiển chỉ phụ thuộc vào trạng thái. Một luật điều khiển phụ thuộc vào thời gian có thể làm ổn định xe một bánh. Chương 11 dựng các luật điều khiển như vậy trong Mục 11.7, với dạng tuần hoàn của @thm:lyct-global.

::: check chk:lyct-brockett
1. Với $n = 1$ và $F(x) = -x^3$, tìm $F(B_r)$.
2. Kiểm tra rằng $x_1' = u_1$, $x_2' = u_2$, $x_3' = x_1 u_2 - x_2 u_1$ thỏa các giả thiết của @cor:lyct-driftless, và tìm vectơ $e$.
3. Với $F(x_1, x_2) = (x_2, -x_1)$, chỉ ra rằng $F(B_r) = B_r$, trong khi gốc tọa độ không ổn định tiệm cận. Điều này nói gì về mệnh đề đảo của @thm:lyct-brockett?
:::
