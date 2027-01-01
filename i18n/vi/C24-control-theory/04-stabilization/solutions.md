---
title: Lời giải
source: content/C24-control-theory/04-stabilization/solutions.md
source_hash: "2bbe8cf6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stbz-opening
1. Ở đây $(s + 2)^4 = s^4 + 8 s^3 + 24 s^2 + 32 s + 16$. Với $\lambda^2 = 9.81$ điều này cho $k_1 = 16 / 9.81 = 1600/981 \approx 1.6310$, $k_2 = 3200/981 \approx 3.2620$, $k_3 = 24 + k_1 + 9.81 = 3476761/98100 \approx 35.4410$ và $k_4 = 8 + k_2 = 11048/981 \approx 11.2620$.
2. Với $k_1 = k_2 = 0$, @eq:stbz-cart-poly trở thành $s^4 + k_4 s^3 + (k_3 - \lambda^2) s^2$. Đa thức này có nghiệm kép $0$, nên $A + bK$ không phải là Hurwitz.
:::

::: answer chk:stbz-ackermann
1. Bằng tay, $s^2 - k_2 s - k_1 = s^2 + 2 s + 2$ cho $K = (-2, -2)$. Theo công thức, $\mathcal{C}(A, b)$ có các hàng $(0, 1)$ và $(1, 0)$, nên $e_2^{\mathsf T} \mathcal{C}(A, b)^{-1} = (1, 0)$. Ngoài ra $p(A) = A^2 + 2A + 2I$ có các hàng $(2, 2)$ và $(0, 2)$, nên $K = -(2, 2)$.
2. $3 + 2K = -5$, nên $K = -4$.
3. Chứng minh chỉ dùng dạng điều khiển được và định lý Cayley-Hamilton. Cả hai đều không dùng đến các nghiệm của $p$, nên các nghiệm này có thể nằm ở bất kỳ đâu và có thể lặp lại.
:::

::: answer chk:stbz-pole-placement
1. $F = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$ dùng được: $I + F$ có các hàng $(1, 0)$ và $(1, 1)$, nên $[e_1, (I + F) e_1]$ có các cột $(1, 0)$ và $(1, 1)$ và định thức $1$.
2. Nghiệm $-1$ không điều khiển được và không thay đổi. Các đa thức đó là các đa thức có $p(-1) = 0$, tức là $(s + 1)(s - c)$ với $c$ thực.
3. Ma trận $A + BK$ thực, nên đa thức đặc trưng của nó có hệ số thực.
:::

::: answer chk:stbz-stabilizable
1. Không. Các trị riêng là $0$ và $1$, và tại $\lambda = 1$ ma trận $[\lambda I - A, b]$ có các hàng $(1, -1, 1)$ và $(0, 0, 0)$, nên hạng của nó là $1 < 2$.
2. $K = -(6 / T^2, 4 / T) = -(\tfrac32, 2)$, và $\det(sI - A - bK) = s^2 + 2 s + \tfrac32$.
3. Ở đây $x_1' = x_1 + c e^{-t}$ cho $x_1(t) = (x_1^0 + c/2) e^t - (c/2) e^{-t}$, nên $c = -2 x_1^0$. Khi đó $x_1(t) = x_1^0 e^{-t}$ và $u(t) = -2 x_1(t)$, còn $x_2(t) = x_2^0 e^{-t} \to 0$ với mọi điều khiển. Vậy luật điều khiển $u = Kx$ với $K = (-2, 0)$ cho điều khiển này với mọi điểm xuất phát.
:::

::: answer chk:stbz-observer
1. $A - LC$ có các hàng $(-l_1, 1)$ và $(-l_2, 0)$ và đa thức $s^2 + l_1 s + l_2 = (s + 3)^2$, nên $L = (6, 9)$.
2. Sai số ước lượng $e = x - \hat x$ là nghiệm của $e' = (A - LC) e$ với $e(0) = 0$, nên $e = 0$ theo tính duy nhất. Khi đó $\hat x = x$ và $u = K \hat x = K x$.
3. Nếu $Cx(t) = 0$ với mọi $t$ và $z(0) = 0$, thì $z = 0$ là nghiệm của $z' = GCx + Fz$, và bộ điều khiển cho $u = Hz + JCx = 0$. Vậy chuyển động tự do $x$ là một phần của một nghiệm của vòng kín. Từ một $z(0)$ khác, bộ điều khiển sẽ tác động, và $x$ sẽ thay đổi.
:::

::: answer chk:stbz-static
1. $G(x) = -\tfrac12 x^2 - \tfrac14 x^4$, nên $E = \tfrac12 v^2 + \tfrac12 x^2 + \tfrac14 x^4$.
2. Với một đa thức bậc ba $s^3 + a_1 s^2 + a_2 s + a_3$ các điều kiện là $a_1, a_2, a_3 > 0$ và $a_1 a_2 > a_3$. Ở đây $a_3 = -j > 0$ và $2 > -j$, nên $S = (-2, 0)$.
3. Nếu không, $v' = g(0) \ne 0$ tại gốc tọa độ, nên gốc tọa độ không phải là một điểm cân bằng.
:::

::: answer chk:stbz-nonlinear
1. Phần tuyến tính là $\theta'' = \theta - u$, nên $\theta'' + k_2 \theta' + (k_1 - 1) \theta = 0$. Đa thức $s^2 + k_2 s + k_1 - 1 = (s + 2)^2$ cho $u = 5 \theta + 4 \theta'$.
2. Phần tuyến tính là $A = 1$, $B = 0$. Tại $\lambda = 1$ ma trận $[\lambda - A, B] = [0, 0]$ có hạng $0 < 1$, nên phần 2 của @thm:stbz-linearization áp dụng được.
3. Bây giờ $x' = -3x - z + d$ và $z' = x - r$, nên $x^* = r$ và $z^* = d - 3r$. Ma trận có các hàng $(-3, -1)$ và $(1, 0)$ có đa thức $s^2 + 3 s + 1$, là đa thức Hurwitz.
:::

::: answer chk:stbz-lmi
1. $F = A + BK$ có các hàng $(0, 1)$ và $(-1, -2)$. Đặt $P = \begin{bmatrix} p & q \\ q & r \end{bmatrix}$. Các phần tử của $FP + PF^{\mathsf T} = -I$ cho $2q = -1$, $r - p - 2q = 0$ và $-2q - 4r = -1$. Vậy $P = \begin{bmatrix} \tfrac32 & -\tfrac12 \\ -\tfrac12 & \tfrac12 \end{bmatrix}$ và $Y = KP = (-\tfrac12, -\tfrac12)$.
2. Có. Đa thức $s^2 - k_2 s - k_1$ là Hurwitz khi và chỉ khi $k_1 < 0$ và $k_2 < 0$, và góc phần tư này lồi.
3. Ma trận của bất đẳng thức là afin theo $\beta_M$. Một ma trận trên đoạn thẳng là một tổ hợp lồi của hai ma trận ở hai đầu, và một tổ hợp lồi của các ma trận xác định âm là xác định âm.
:::

## Bài tập

::: solution exr:stbz-double-gains
$s^2 - k_2 s - k_1 = s^2 + 2 s + 2$ cho $K = (-2, -2)$. Khi đó $x_1'' + 2 x_1' + 2 x_1 = 0$ với $x_1(0) = 1$ và $x_1'(0) = 0$, nên $x_1 = e^{-t} (\cos t + \sin t)$, $x_2 = -2 e^{-t} \sin t$ và $u = x_2' = -2 e^{-t} (\cos t - \sin t)$.

Ở đây $u' = 4 e^{-t} \cos t \ge 0$ trên $[0, \pi/2]$, nên $u$ tăng từ $u(0) = -2$ tới $u(\pi/2) = 2 e^{-\pi/2}$, và $|u| \le 2$ ở đó. Với $t \ge \pi/2$ ta có $|u| \le 2 \sqrt 2 \, e^{-\pi/2} < 0.6$. Vậy giá trị lớn nhất của $|u|$ là $2$, tại $t = 0$.
:::

::: solution exr:stbz-observer-double
$s^2 + l_1 s + l_2 = s^2 + 4 s + 8$ cho $L = (4, 8)$. Sai số ước lượng là nghiệm của $e_1' = -4 e_1 + e_2$ và $e_2' = -8 e_1$, nên $e_1'' + 4 e_1' + 8 e_1 = 0$ với $e_1(0) = 1$ và $e_1'(0) = -4$. Do đó $e_1 = e^{-2t} (\cos 2t - \sin 2t)$ và $e_2 = e_1' + 4 e_1 = -4 e^{-2t} \sin 2t$.
:::

::: solution exr:stbz-which-stabilizable
Tại $\lambda = 2$, $[\lambda I - A, b_1]$ có các hàng $(1, 0, 0, 1)$, $(0, 0, 0, 0)$ và $(0, 0, 3, 1)$, có hạng $2$. Vậy $(A, b_1)$ không ổn định hóa được theo @thm:stbz-stabilizable. Với $b_2$ hạng bằng $3$ tại $\lambda = 1$ và $\lambda = 2$, và điều kiện hạng chỉ không thỏa mãn tại $\lambda = -1$. Vậy $(A, b_2)$ ổn định hóa được, và nghiệm $-1$ cố định.

Lấy $K = (k_1, k_2, 0)$. Khối trên có đa thức $s^2 - (3 + k_1 + k_2) s + 2 + 2 k_1 + k_2$. Để có $(s + 1)(s + 2)$ ta cần $k_1 + k_2 = -6$ và $2 k_1 + k_2 = 0$, nên $K = (6, -12, 0)$. Khi đó $\det(sI - A - b_2 K) = (s + 1)^2 (s + 2)$.
:::

::: solution exr:stbz-free-mode
Với mỗi điều khiển, $x_1(t) = x_1(0) e^t$, nên $|x(t)| \ge |x_1(0)| e^t \to \infty$. Điều khiển không có mặt trong phương trình của $x_1$. Nếu $x_1(0) = 0$, thì $x_1 = 0$, và $u = 0$ cho $x_2(t) = x_2(0) e^{-t} \to 0$. Vậy điều khiển đưa được một điểm xuất phát về $0$ khi và chỉ khi $x_1(0) = 0$.
:::

::: solution exr:stbz-ackermann-three
Các cột của $\mathcal{C}(A, b)$ là $e_3$, $(0, 1, 1)$ và $(1, 2, 1)$. Hàng $w$ với $w \, \mathcal{C}(A, b) = e_3^{\mathsf T}$ là $w = (1, 0, 0)$. Với $N = A - I$ ta có $N^3 = 0$, nên $(A + I)^3 = (2I + N)^3 = 8I + 12 N + 6 N^2$, với các hàng $(8, 12, 6)$, $(0, 8, 12)$ và $(0, 0, 8)$. Vậy $K = -w (A + I)^3 = (-8, -12, -6)$.

Kiểm tra: $A + bK$ có hàng cuối $(-8, -12, -5)$, và
$$ \det(sI - A - bK) = (s - 1) \big( (s - 1)(s + 5) + 12 \big) + 8 = (s - 1)(s^2 + 4 s + 7) + 8 , $$
và đây là $s^3 + 3 s^2 + 3 s + 1 = (s + 1)^3$.
:::

::: solution exr:stbz-many-gains
Ở đây $A + BK = K$, và $\det(sI - K) = s^2 - (\operatorname{tr} K) s + \det K$. Viết $K = \begin{bmatrix} a & b \\ c & -2 - a \end{bmatrix}$. Khi đó $\det K = 1$ có nghĩa là $(a + 1)^2 + bc = 0$. Đây là một mặt trong không gian của ba số $a$, $b$, $c$, nên có vô số độ lợi.

Cả hai ma trận đều có $a = -1$ và $bc = 0$. Ma trận $-I$ chỉ đồng dạng với chính nó, và ma trận thứ hai khác $-I$. Vậy hai vòng kín không đồng dạng, mặc dù chúng có cùng đa thức.
:::

::: solution exr:stbz-fixed-eigenvalues
Ta có
$$ [\lambda I - A - BK, B] = [\lambda I - A, B] \begin{bmatrix} I & 0 \\ -K & I \end{bmatrix} , $$
và thừa số bên phải khả nghịch. Vậy hai hạng bằng nhau. Theo câu thứ nhất của @thm:ctrb-hautus, các trị riêng không điều khiển được là các $\lambda$ tại đó hạng này nhỏ hơn $n$. Vậy chúng như nhau với cả hai cặp.
:::

::: solution exr:stbz-double-root
@thm:stbz-ackermann đúng với mỗi đa thức monic thực $p$, nên $\det(sI - F) = p$ với $F = A + bK$. Theo @exr:stbz-fixed-eigenvalues cặp $(F, b)$ điều khiển được, nên $F$ đồng dạng với ma trận đồng hành $A_c$ của $p$ theo @thm:ctrb-companion. Xóa cột đầu và hàng cuối của $\mu I - A_c$. Phần còn lại là ma trận tam giác với $-1$ trên đường chéo, nên $\operatorname{rank}(\mu I - A_c) = n - 1$. Không gian riêng của $\mu$ có số chiều $1$, nhưng $\mu$ là một nghiệm kép. Vậy $F$ không chéo hóa được.
:::

::: solution exr:stbz-heated-room
Vòng kín là $x' = (-\tfrac12 + 2 k_1) x + 2 k_2 z + d$ và $z' = x - r$. Đa thức của nó là $s^2 - (-\tfrac12 + 2 k_1) s - 2 k_2$. Để có $(s + 1)^2$ ta cần $k_1 = -\tfrac34$ và $k_2 = -\tfrac12$.

Tại điểm cân bằng $x^* = r$. Khi đó $-\tfrac12 r + 2 u^* + d = 0$ cho $u^* = \tfrac14 r - \tfrac12 d$, và $u^* = k_1 r + k_2 z^*$ cho $z^* = d - 2r$. Vì vòng kín là Hurwitz, nghiệm tiến tới điểm cân bằng này với mỗi $d$.
:::

::: solution exr:stbz-wrong-start
Sai số ước lượng $e = x - \hat x$ là nghiệm của $e' = (A - LC) e$ với $e(0) = (-1, 0)$. Theo cùng cách như trong @exr:stbz-observer-double, $e_1 = (2t - 1) e^{-2t}$ và $e_2 = 4 t e^{-2t}$. Điều khiển là $u = K \hat x = Kx - Ke$, nên
$$ x_1'' + 2 x_1' + x_1 = e_1 + 2 e_2 = (10 t - 1) e^{-2t} , \qquad x_1(0) = x_1'(0) = 0 . $$
Hàm thử $(\alpha t + \beta) e^{-2t}$ cho $\alpha = 10$ và $\beta = 19$, và các giá trị ban đầu xác định phần còn lại:
$$ x_1(t) = (10 t + 19) e^{-2t} + (9 t - 19) e^{-t} . $$
Điều khiển dùng $\hat x$, chứ không dùng $x$, và $u(0) = K \hat x(0) = -1 \ne 0$. Vậy chiếc xe chuyển động cho tới khi sai số ước lượng tắt dần. Một phép tính cho giá trị lớn nhất của $x_1$ vào khoảng $0.593$ m.
:::

::: solution exr:stbz-broom-force
Theo @eq:stbz-cart-poly và $(s + a)^4 = s^4 + 4a s^3 + 6a^2 s^2 + 4a^3 s + a^4$ ta được $k_1 = a^4 / \lambda^2$, $k_2 = 4 a^3 / \lambda^2$, $k_3 = 6 a^2 + \lambda^2 + a^4 / \lambda^2$ và $k_4 = 4a + 4a^3 / \lambda^2$. Một phép tính bằng các bước Runge-Kutta có độ dài bước $2 \cdot 10^{-4}$ trên $[0, 12]$ cho giá trị lớn nhất của $|u|$ tại $t = 0$ trong mọi trường hợp, nên nó bằng $u(0) = 0.1 \, k_3$:

| $a$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- |
| $\max \lvert u \rvert$ | $1.5912$ | $3.5441$ | $7.2067$ | $13.1906$ | $22.3520$ |

Với $a$ lớn, giá trị này tăng như $0.1 \, a^4 / \lambda^2$. Khoảng cách lớn nhất của chiếc xe tới $0$ giảm, từ $0.994$ m với $a = 1$ xuống $0.186$ m với $a = 5$.
:::

::: solution exr:stbz-cubic-input
$\partial f / \partial x = 2x$ và $\partial f / \partial u = 3u^2$ triệt tiêu tại gốc tọa độ, nên $A = 0$ và $B = 0$. Trị riêng $0$ có phần thực $0$, và @thm:stbz-linearization không cho biết gì.

Cho $k$ thuộc lớp $C^1$ với $k(0) = 0$. Khi đó có $\rho \in (0, 1]$ và $c \ge 1$ với $|k(x)| \le c |x|$ khi $|x| \le \rho$. Vậy $x' = x^2 + k(x)^3 \ge x^2 - c^3 |x|^3 > 0$ khi $0 < |x| < \delta$, với $\delta = \min(\rho, c^{-3})$. Cho một nghiệm xuất phát tại $x_0 \in (0, \delta/2)$. Trên $[x_0, \delta/2]$ hàm $x^2 - c^3 x^3$ có một giá trị nhỏ nhất $m > 0$, nên $x(t) \ge x_0 + m t$ chừng nào $x(t) \le \delta/2$. Vậy nghiệm tới được $\delta/2$ với mỗi $x_0 > 0$, và gốc tọa độ không ổn định.

Luật điều khiển $u = -(x^2 + x^3)^{1/3}$ liên tục, và nó cho $x' = -x^3$. Với $V = x^2$, $\dot V = -2 x^4 < 0$ khi $x \ne 0$, nên gốc tọa độ ổn định tiệm cận theo @thm:lyap-asymptotic. Luật điều khiển này không thuộc lớp $C^1$ tại $0$, vì $k(x) / x$ không bị chặn ở đó.
:::

::: solution exr:stbz-mean-gain
Lấy $A = 0$, $B = I$, $K_1 = \begin{bmatrix} -1 & 4 \\ 0 & -1 \end{bmatrix}$ và $K_2 = \begin{bmatrix} -1 & 0 \\ 4 & -1 \end{bmatrix}$. Cả hai đều là ma trận tam giác với trị riêng kép $-1$. Trung bình của chúng có các hàng $(-1, 2)$ và $(2, -1)$ và các trị riêng $1$ và $-3$.

Với một đầu vào và $n = 2$, tập các độ lợi làm ổn định là lồi. Với một cặp điều khiển được, nó là giao của hai nửa mặt phẳng mở (@sec:stbz-lmi). Nếu $b = 0$, nó rỗng hoặc là toàn bộ mặt phẳng. Trong trường hợp còn lại, dùng các tọa độ của @thm:ctrb-decomposition. Khối điều khiển được của vòng kín là số $a_{11} + b_1 \tilde k_1$, và nghiệm còn lại $a_{22}$ cố định. Vậy tập này là một nửa mặt phẳng nếu $a_{22} < 0$, và rỗng nếu không.
:::

::: solution exr:stbz-discrete
1. Ở đây $x_k = F^k x_0$ với $F = A + bK$. Nếu $F$ có một trị riêng $\mu$ với $|\mu| \ge 1$ và một vectơ riêng $v$, thì $F^k v = \mu^k v$ không tiến tới $0$. Vậy $F^k \operatorname{Re} v$ hoặc $F^k \operatorname{Im} v$ không tiến tới $0$. Nếu mọi $|\mu| < 1$, viết $F = S J S^{-1}$ ở dạng Jordan. Các phần tử của $J^k$ là $\binom{k}{j} \mu^{k-j}$, và chúng tiến tới $0$. Một $K$ có mọi trị riêng nằm trong đĩa tồn tại theo @thm:stbz-pole-placement; chứng minh của định lý này hoàn toàn là đại số.
2. Khi đó $\chi_F(s) = s^n$, nên $F^n = 0$ theo định lý Cayley-Hamilton, và $x_n = F^n x_0 = 0$.
3. $\mathcal{C}(A, b)$ có các cột $(\tfrac12, 1)$ và $(\tfrac32, 1)$, với định thức $-1$, và $e_2^{\mathsf T} \mathcal{C}(A, b)^{-1} = (1, -\tfrac12)$. Với $p(A) = A^2$, có các hàng $(1, 2)$ và $(0, 1)$, ta được $K = -(1, \tfrac32)$. Khi đó $A + bK$ có các hàng $(\tfrac12, \tfrac14)$ và $(-1, -\tfrac12)$, và bình phương của nó bằng $0$.
:::

::: solution exr:stbz-varying-gain
Ma trận $A + B G(t)$ đo được và bị chặn trên các khoảng bị chặn, nên theo @prop:fbck-linear mỗi điểm xuất phát có đúng một nghiệm trên $[0, \infty)$. Vì $B = \begin{bmatrix} B_1 \\ 0 \end{bmatrix}$, khối dưới của vòng kín là $x_2' = A_{22} x_2$, bất kể $G$ là gì.

Cho $\lambda = \sigma + i \omega$ với $\sigma \ge 0$ và $A_{22} v = \lambda v$, $v = v_r + i v_i \ne 0$, với $v$ thực nếu $\omega = 0$. Xuất phát tại $x(0) = (0, v_r)$ nếu $v_r \ne 0$. Khi đó $x_2(t) = \operatorname{Re}(e^{\lambda t} v) = e^{\sigma t} (\cos(\omega t) \, v_r - \sin(\omega t) \, v_i)$. Nếu $\omega = 0$, $|x_2(t)| = e^{\sigma t} |v| \ge |v|$. Nếu $\omega \ne 0$, thì $v_r$ và $v_i$ độc lập tuyến tính, vì một $\lambda$ không thực thì không có vectơ riêng thực. Khi đó hàm liên tục $\theta \mapsto |\cos \theta \, v_r - \sin \theta \, v_i|$ dương trên $[0, 2\pi]$, nên nó có một giá trị nhỏ nhất $m > 0$, và $|x_2(t)| \ge m$. Vậy $x(t) \not\to 0$.
:::

::: solution exr:stbz-reduced-observer
1. Chọn $N \in \mathbb{R}^{(n-p) \times n}$ sao cho $T = \begin{bmatrix} C \\ N \end{bmatrix}$ khả nghịch, và đặt $(y, w) = Tx$. Khi đó $Cx = y$, và các khối của $TAT^{-1}$ và $TB$ cho hai phương trình.
2. Cho $A_{22} v = \lambda v$ và $A_{12} v = 0$ với $v \ne 0$. Khi đó $(0, v)$ là một vectơ riêng của $TAT^{-1}$ với đầu ra $0$. Theo @prop:obsv-hautus điều này mâu thuẫn với tính quan sát được của $(CT^{-1}, TAT^{-1})$, là tính chất đúng vì $T$ chỉ đổi tọa độ. Vậy $(A_{12}, A_{22})$ quan sát được, và $M$ tồn tại theo @prop:stbz-observer.
3. Đặt $\varepsilon = w - \hat w$ và dùng $z = \hat w - M y = w - \varepsilon - M y$. Khi đó
$$ \varepsilon' = (A_{22} - M A_{12}) \varepsilon + \big( A_{21} - M A_{11} + (A_{22} - M A_{12}) M - F \big) y . $$
Vậy $F = A_{21} - M A_{11} + (A_{22} - M A_{12}) M$ cho $\varepsilon' = (A_{22} - M A_{12}) \varepsilon$, và $\varepsilon \to 0$.
4. Ở đây $y = x_1$, $w = x_2$, $A_{11} = A_{21} = A_{22} = 0$, $A_{12} = 1$, $B_1 = 0$ và $B_2 = 1$. Với $M = m > 0$ bộ quan sát là $z' = -m z - m^2 y + u$ và $\hat x_2 = z + m y$, và $\varepsilon' = -m \varepsilon$.
:::

::: solution exr:stbz-lean-double
Ở đây $A + bK$ có các hàng $(0, 1)$ và $(k_1, k_2)$, nên $\det(sI - A - bK) = s (s - k_2) - k_1 = s^2 - k_2 s - k_1$. Phép chứng minh trước hết tính ma trận $A + bK$ theo từng phần tử. Sau đó nó khai triển định thức của $sI - (A + bK)$ theo quy tắc cho các ma trận $2 \times 2$. Lean với Mathlib chấp nhận chứng minh này.

```lean
import Mathlib

open Matrix Polynomial

/-- The double integrator `x₁' = x₂`, `x₂' = u` with the law `u = k₁ x₁ + k₂ x₂`:
the closed loop `A + b K` has the characteristic polynomial `X² - k₂ X - k₁`. -/
theorem double_integrator_charpoly (k₁ k₂ : ℝ) :
    ((!![0, 1; 0, 0] : Matrix (Fin 2) (Fin 2) ℝ)
      + (!![0; 1] : Matrix (Fin 2) (Fin 1) ℝ) * !![k₁, k₂]).charpoly
      = X ^ 2 - C k₂ * X - C k₁ := by
  have h : (!![0, 1; 0, 0] : Matrix (Fin 2) (Fin 2) ℝ)
      + (!![0; 1] : Matrix (Fin 2) (Fin 1) ℝ) * !![k₁, k₂] = !![0, 1; k₁, k₂] := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp
  rw [h, Matrix.charpoly, Matrix.det_fin_two]
  simp
  ring
```
:::
