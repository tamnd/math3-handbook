---
title: "Vị trí tổng quát phát huy tác dụng"
source: content/G9-differential-topology/02-transversality/05-trnv-complement.md
source_hash: "307580e7"
translator: agent
reviewed_by: ""
---

Một đường cong trong không gian có thể đi vòng qua một sợi chỉ, nhưng không thể đi vòng qua một bức tường. Một màng căng trên một vòng có thể tránh một điểm, nhưng không thể tránh một sợi chỉ. Mục này chứng minh những điều như vậy cho các đa tạp con. Sau đó, khi có đủ chỗ, mục này loại bỏ các điểm kép của một mặt.

## Phần bù

::: proposition prop:trnv-complement (Phần bù của đa tạp con) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $M$ là một đa tạp liên thông không có biên, cho $Z \subseteq M$ là một đa tạp con có đối chiều $k$ và là một tập con đóng, và cho $x_0 \in M \setminus Z$. Đa tạp con $Z$ có thể có vô số thành phần.

1. Nếu $k \geq 2$ thì $M \setminus Z$ liên thông, và phép bao hàm cho một đồng cấu toàn ánh $\pi_1(M \setminus Z, x_0) \to \pi_1(M, x_0)$.
2. Nếu $k \geq 3$ thì đồng cấu này là một đẳng cấu.
:::

::: proof
*Đường đi.* Cho $k \geq 2$, và cho $a \colon [0, 1] \to M$ là một đường đi giữa hai điểm của $M \setminus Z$. Đường đi $a_1(t) = a(h(3t - 1))$ đồng luân đường với $a$, và nó là hằng ở gần $0$ và ở gần $1$, nên nó trơn ở đó. Theo @thm:trnv-whitney-approximation với $A = \{0, 1\}$, có một đường đi trơn $a_2$ đồng luân đường với $a_1$. Tại các điểm của $C = \{0, 1\}$, ánh xạ $a_2$ và ánh xạ biên của nó không gặp $Z$. Vậy @thm:trnv-extension cho một đường đi $a_3 \pitchfork Z$ đồng luân đường với $a_2$. Vì $1 < k$, đường đi $a_3$ không gặp $Z$.

Một đa tạp liên thông là liên thông đường. Vậy hai điểm bất kỳ của $M \setminus Z$ được nối bởi một đường đi trong $M$, và do đó bởi một đường đi trong $M \setminus Z$. Với một vòng tại $x_0$, kết quả trên nói rằng lớp của nó đến từ $\pi_1(M \setminus Z, x_0)$. Khẳng định 1 được chứng minh.

*Đĩa.* Cho $k \geq 3$, và cho $a$ là một vòng trong $M \setminus Z$ tại $x_0$ và tầm thường trong $\pi_1(M, x_0)$. Theo bước đầu tiên, áp dụng trong đa tạp $M \setminus Z$, ta có thể giả sử $a$ trơn và là hằng ở gần $0$ và $1$. Khi đó $\varphi(e^{2\pi i t}) = a(t)$ là một ánh xạ trơn $\varphi \colon S^1 \to M \setminus Z$. Vì $a$ tầm thường, $\varphi$ mở rộng được thành một ánh xạ liên tục $u \colon D^2 \to M$ (@prop:htpy-nullhomotopic-extends). Ánh xạ
$$ u_1(x) = \begin{cases} u(2x) & \text{nếu } |x| \leq 1/2, \\ \varphi(x/|x|) & \text{nếu } |x| \geq 1/2 \end{cases} $$
liên tục trên $D^2$ và trơn khi $|x| > 1/2$. Theo @thm:trnv-whitney-approximation với $A = \{ |x| \geq 3/4 \}$, có một ánh xạ trơn $u_2 \colon D^2 \to M$ bằng $\varphi$ trên $S^1$. Trên $C = S^1$, các ánh xạ $u_2$ và $\partial u_2$ không gặp $Z$. Vậy @thm:trnv-extension cho một ánh xạ $u_3 \pitchfork Z$ với $u_3 = \varphi$ trên $S^1$. Vì $2 < k$, ánh xạ $u_3$ không gặp $Z$. Vậy $\varphi$ mở rộng được thành một ánh xạ $D^2 \to M \setminus Z$. Vòng $a$ là ảnh qua $u_3$ của vòng $t \mapsto e^{2\pi i t}$ trong $D^2$, và vòng này tầm thường. Vậy $a$ tầm thường trong $\pi_1(M \setminus Z, x_0)$.
:::

Cả hai cận đều chặt. Mặt cầu $S^{n-1}$ trong $\mathbb{R}^n$ có đối chiều $1$ và phần bù của nó không liên thông. Với khẳng định 2, cho $Z$ là một đường tròn trong $S^3 = \mathbb{R}^3 \cup \{\infty\}$, có đối chiều $2$. Phần bù của nó trong $\mathbb{R}^3$ có nhóm cơ bản $\mathbb{Z}$ (@prop:svk-circle-complement). Không gian này là $S^3 \setminus Z$ bỏ đi điểm $\infty$. Một điểm có đối chiều $3$, nên theo khẳng định 2 nhóm cơ bản của $S^3 \setminus Z$ cũng là $\mathbb{Z}$. Nhưng $\pi_1(S^3)$ tầm thường (@prop:fgrp-sphere).

## Điểm kép của đường cong

Cho $f \colon S^1 \to \mathbb{R}^n$ là một ánh xạ trơn. Một điểm kép là một cặp $x \neq y$ với $f(x) = f(y)$. Dùng một ánh xạ tuyến tính nhỏ $L \colon \mathbb{R}^2 \to \mathbb{R}^n$, ta đổi $f$ thành $f_L(x) = f(x) + Lx$, với $x \in S^1 \subset \mathbb{R}^2$. Các cặp $(x, y)$ với $x \neq y$ tạo thành một đa tạp hai chiều. Trên đa tạp này, xét $d(x, y, L) = f(x) - f(y) + L(x - y)$. Với $x \neq y$ cố định, ánh xạ $L \mapsto L(x - y)$ là toàn ánh lên $\mathbb{R}^n$. Vậy $d$ là một phép ngập, và theo @prop:pou-parametric, ánh xạ $d(\cdot, \cdot, L)$ có giá trị chính quy $\mathbf{0}$ với hầu hết mọi $L$. Với $n \geq 3$, điều này có nghĩa là ánh xạ đó không nhận giá trị $\mathbf{0}$, vì $2 < n$. Vậy $f_L$ đơn ánh, và hai cung gặp nhau trong $\mathbb{R}^3$ có thể được tách ra bằng một thay đổi nhỏ, như trong @fig:trnv-double-point. Với $n = 2$, các điểm kép là các cặp cô lập, và một thay đổi nhỏ không loại bỏ được chúng. Ví dụ, hình số tám $(\sin t, \sin 2t)$ đi qua $\mathbf{0}$ tại $t = 0$ và tại $t = \pi$, với các vận tốc $(1, 2)$ và $(-1, 2)$. Vậy $(x, y) \mapsto f(x) - f(y)$ có đạo hàm khả nghịch ở đó. Theo định lý hàm ẩn, $f_L$ có một điểm kép ở gần đó với mọi $L$ đủ nhỏ.

::: figure fig:trnv-double-point {fig=g9-trnv-double-point width=0.95}
Hai hình trong $\mathbb{R}^3$. (a) Hai mảnh của một mặt cắt nhau dọc theo một đường cong. Một thay đổi nhỏ làm đường cong này di chuyển nhưng không loại bỏ nó, vì $2 + 2 > 3$. (b) Hai cung của một đường cong gặp nhau tại một điểm. Một thay đổi nhỏ của một cung, vẽ bằng nét đứt, tách chúng ra, vì $1 + 1 < 3$.
:::

Các cặp điểm của một đa tạp có số chiều $s$ tạo thành một đa tạp có số chiều $2s$. Với các mặt trong $\mathbb{R}^3$, các điểm kép tạo thành các đường cong, và khi số chiều của đích là $4$, chúng là các điểm cô lập. Từ số chiều $5$ trở lên, chúng biến mất.

## Các mặt trở thành mặt nhúng

::: proposition prop:trnv-discs (Các mặt khi đích có số chiều từ 5 trở lên) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $S$ là một mặt compact có biên hoặc không có biên, cho $N$ là một đa tạp không có biên có số chiều $n \geq 5$, và cho $f \colon S \to N$ là một ánh xạ liên tục. Giả sử $f$ là một phép dìm đơn ánh trơn trên một lân cận mở $V$ của $\partial S$. Cho $\delta > 0$. Khi đó $f$ đồng luân với một phép nhúng trơn $g$, qua một đồng luân là hằng trên một lân cận của $\partial S$ và luôn cách $f$ không quá $\delta$.

Cho thêm $Z_1, \dots, Z_r$ là các đa tạp con của $N$ có đối chiều ít nhất là $3$, và giả sử $f(V \setminus \partial S)$ không gặp chúng. Khi đó ta có thể chọn $g$ sao cho $g(S \setminus \partial S)$ cũng không gặp chúng.
:::

Chương 9 cần phần thứ hai. Ở đó $S$ là một đĩa có biên nằm trên các đa tạp con cho trước, và phần còn lại của đĩa phải tránh các đa tạp con đó.

::: proof
*Kế hoạch.* Ta đẩy $f$ bằng một họ có thể di chuyển hai điểm khác nhau một cách độc lập và quay mặt phẳng tiếp xúc tại mỗi điểm. Các vectơ tiếp xúc đơn vị của $S$ tạo thành một tập ba chiều, còn các cặp điểm tạo thành một tập bốn chiều. Cả hai số này nhỏ hơn $5$.

*Chuẩn bị.* Áp dụng @thm:trnv-whitney-approximation với tập $A$ là một lân cận đóng của $\partial S$ trong $V$ và với $\delta/2$, ta được một đồng luân thứ nhất làm cho $f$ trơn. Ta thu nhỏ $V$ để $f$ không đổi trên đó. Cho $\gamma \colon S \to [0, 1]$ là một hàm trơn, bằng $0$ trên một lân cận của $\partial S$ và bằng $1$ trên $S \setminus V$. Cho $j \colon S \to \mathbb{R}^q$ là một phép dìm đơn ánh. Ánh xạ của @eq:pou-compact-embedding là một ánh xạ như vậy, kể cả với một mặt có biên. Các tham số là các ánh xạ affine $\sigma(\mathbf{u}) = \mathbf{a} + L\mathbf{u}$ từ $\mathbb{R}^q$ vào $\mathbb{R}^K$ với $|\sigma(j(x))| < 1$ trên $S$. Chúng tạo thành một tập mở $\Pi$ của một không gian vectơ. Với $\rho$ và $\eta$ như trong @eq:trnv-family, ứng với ánh xạ $f$ mới và $\delta/2$, đặt
$$ f_\sigma(x) = \rho\bigl( f(x) + \eta(x) \gamma(x)^2 \sigma(j(x)) \bigr) . $$ {#eq:trnv-affine-family}
Đặt $S' = \{ x \in S : \gamma(x) > 0 \}$, một tập mở không chứa điểm biên. Với $x \notin S'$ ta có $x \in V$, $f_\sigma(x) = f(x)$ và $d(f_\sigma)_x = df_x$, vì $\gamma^2$ có đạo hàm $0$ tại $x$.

*Phép dìm.* Gọi $T$ là đa tạp gồm các cặp $(x, v)$ với $x \in S'$, $v \in T_xS$ và $|v| = 1$, trong đó độ dài của $v$ là độ dài của $dj_x(v)$. Đa tạp này có số chiều $3$. Xét ánh xạ $T \times \Pi \to TN$ đưa $(x, v, \sigma)$ tới $d(f_\sigma)_x(v)$. Giả sử vectơ này bằng $0$ tại một $(x, v, \sigma)$ nào đó, và đặt $y = f_\sigma(x)$. Cộng thêm vào $\sigma$ một ánh xạ affine $\tau$ với $\tau(j(x)) = \mathbf{0}$ và phần tuyến tính $\Lambda$. Khi đó $f_\sigma(x)$ không đổi, và điểm mà tại đó ta lấy $d\rho$ vẫn giữ nguyên. Số hạng chứa đạo hàm của $\eta \gamma^2$ có nhân tử $\tau(j(x)) = \mathbf{0}$. Vậy $d(f_\sigma)_x(v)$ thay đổi một lượng $\eta(x) \gamma(x)^2 \, d\rho( \Lambda \, dj_x(v) )$. Vì $dj_x(v) \neq \mathbf{0}$ và $d\rho$ là toàn ánh lên $T_yN$, các lượng thay đổi này lấp đầy $T_yN$. Vậy ảnh của vi phân chứa mọi vectơ dọc theo thớ $T_yN$ của $TN$. Cùng với không gian tiếp xúc của lát cắt không, chúng sinh ra không gian tiếp xúc của $TN$. Do đó ánh xạ này hoành với lát cắt không, và lát cắt không có đối chiều $n$ trong $TN$. Theo @prop:pou-parametric, với hầu hết mọi $\sigma$, ánh xạ $T \to TN$ hoành với lát cắt không. Vì $3 < n$, ánh xạ này không gặp lát cắt không. Vậy $f_\sigma$ là một phép dìm trên $S'$, và trên phần còn lại của $S$ nó là phép dìm vì $f$ là phép dìm ở đó.

*Tính đơn ánh.* Gọi $Q$ là tập các cặp $(x, y)$ gồm hai điểm khác nhau của $S$ với $x \in S'$. Phần $Q_1$ của nó với $y \notin \partial S$ là một đa tạp bốn chiều, và phần $Q_2$ với $y \in \partial S$ là một đa tạp ba chiều. Ta chứng tỏ $(x, y, \sigma) \mapsto (f_\sigma(x), f_\sigma(y))$ hoành với đường chéo $\Delta$ của $N \times N$ trên $Q_1 \times \Pi$ và trên $Q_2 \times \Pi$. Cho $f_\sigma(x) = f_\sigma(y) = w$. Vì $j(x) \neq j(y)$, có một ánh xạ affine $\tau$ với $\tau(j(y)) = \mathbf{0}$ và với giá trị cho trước tùy ý tại $j(x)$. Một thay đổi của $\sigma$ bằng các ánh xạ như vậy giữ nguyên $f_\sigma(y)$, và nó di chuyển $f_\sigma(x)$ theo mọi hướng của $T_wN$. Vậy ảnh của vi phân chứa $T_wN \times \{\mathbf{0}\}$, và không gian này cùng với $T\Delta$ sinh ra $T_wN \times T_wN$. Đối chiều của $\Delta$ là $n > 4$. Vậy với hầu hết mọi $\sigma$, không có cặp nào trong $Q$ với $f_\sigma(x) = f_\sigma(y)$. Với hai điểm nằm ngoài $S'$, ta có $f_\sigma = f$ và cả hai điểm nằm trong $V$, nơi $f$ đơn ánh.

*Kết thúc.* Trên $S' \times \Pi$, ánh xạ $(x, \sigma) \mapsto f_\sigma(x)$ là một phép ngập. Vậy với hầu hết mọi $\sigma$, $f_\sigma$ hoành với mỗi $Z_i$ trên $S'$, và nó không gặp $Z_i$ vì $2 < 3$. Các điểm của $S \setminus S'$ không nằm trên $\partial S$ thuộc $V \setminus \partial S$, và ở đó $f$ không gặp $Z_i$. Chọn một $\sigma$ tốt cho mọi điều kiện, và đặt $g = f_\sigma$. Vì $S$ compact, phép dìm đơn ánh $g$ là một phép đồng phôi lên ảnh của nó, nên nó là một phép nhúng. G4 phát biểu điều này cho các đa tạp không có biên (@thm:sie-proper-embedding), và chứng minh ở đây cũng như vậy. Đồng luân cần tìm gồm đồng luân ở bước chuẩn bị, tiếp theo là $f_{h(t)\sigma}$. Mỗi phần di chuyển các điểm một khoảng nhỏ hơn $\delta/2$.
:::

Chứng minh này dùng được cho một $S$ compact có số chiều $s$ bất kỳ, nếu $n \geq 2s + 1$ và đối chiều của mỗi $Z_i$ lớn hơn $s$. Với $n = 4$, nó vẫn cho một phép dìm của một mặt với các điểm kép cô lập, rồi dừng ở đó. Chương 9 loại bỏ các điểm kép theo từng cặp, dưới các giả thiết mạnh.

::: check chk:trnv-complement
1. Cho $L$ là một đường thẳng trong $\mathbb{R}^n$. Với những $n$ nào thì $\mathbb{R}^n \setminus L$ liên thông? Với những $n$ nào thì nó đơn liên?
2. Chứng minh của @prop:trnv-complement dùng giả thiết $Z$ đóng ở chỗ nào?
3. Trong chứng minh của @prop:trnv-discs, vì sao các phép tịnh tiến $\sigma = \mathbf{a}$ không đủ để tách hai điểm?
:::
