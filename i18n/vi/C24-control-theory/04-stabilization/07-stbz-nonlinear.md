---
title: Hệ phi tuyến gần một điểm, và các sai số hằng
source: content/C24-control-theory/04-stabilization/07-stbz-nonlinear.md
source_hash: "110febcd"
translator: agent
reviewed_by: ""
---

Cây chổi của Mục 4.1 chỉ tuân theo một mô hình tuyến tính với các góc nhỏ. Lấy con lắc trên chiếc xe của Mục 5.1, trong hệ đơn vị có $g / \ell = 1$. Góc $\theta$ so với vị trí thẳng đứng hướng lên thỏa $\theta'' = \sin \theta - u \cos \theta$, trong đó $u$ là gia tốc của chiếc xe. Gần $\theta = 0$ phần tuyến tính là $\theta'' = \theta - u$. Với trạng thái $x = (\theta, \theta')$ đây là $x' = Ax + Bu$ với
$$ A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ -1 \end{bmatrix} . $$
Với $K = (k_1, k_2)$ ta được $\det(sI - A - BK) = s^2 + k_2 s + k_1 - 1$. Các độ lợi $k_1 = 2$ và $k_2 = 2$ cho $(s + 1)^2$. Luật điều khiển $u = 2 \theta + 2 \theta'$ có giữ được cả con lắc thật ở vị trí thẳng đứng hay không? Mục này trả lời là có, gần $\theta = 0$. Sau đó mục này khử một sai số hằng bằng một mẹo thứ hai, tích phân của sai số.

## Phần tuyến tính quyết định, trong phần lớn các trường hợp

Cho $U \subseteq \mathbb{R}^n \times \mathbb{R}^m$ là một tập mở chứa $(0, 0)$. Cho $f \colon U \to \mathbb{R}^n$ thuộc lớp $C^1$ với $f(0, 0) = 0$, và cho $A = D_x f(0, 0)$ và $B = D_u f(0, 0)$ là các đạo hàm riêng của nó, như trong @def:fbck-linearization. Một luật điều khiển $u = k(x)$ với một hàm $k$ thuộc lớp $C^1$ gần $0$ và có $k(0) = 0$ cho vòng kín
$$ x' = F(x) , \qquad F(x) = f(x, k(x)) . $$ {#eq:stbz-nonlinear-loop}
Hàm $F$ thuộc lớp $C^1$ gần $0$, $F(0) = 0$, và theo quy tắc dây chuyền
$$ DF(0) = A + B \, Dk(0) . $$ {#eq:stbz-nonlinear-jacobian}
Tính ổn định của gốc tọa độ được hiểu như trong @def:lyap-stable và @def:lyap-asymptotic. Trước hết ta cần một kết quả về tính không ổn định.

::: lemma lem:stbz-unstable (Một trị riêng có phần thực dương) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $F$ thuộc lớp $C^1$ trên một tập mở $W \ni 0$ với $F(0) = 0$, và cho $M = DF(0)$ có một trị riêng $\lambda_1$ với $\operatorname{Re} \lambda_1 > 0$. Các trị riêng khác có thể nằm ở bất kỳ đâu. Khi đó gốc tọa độ không ổn định đối với $x' = F(x)$.
:::

Mệnh đề về một điểm đẩy trong N4 (@exr:lyap-source) cần mọi trị riêng nằm trong $\operatorname{Re} s > 0$. Ở đây chỉ một trị riêng nằm ở đó, nên ta tự dựng hàm cho định lý Chetaev.

::: proof
*Một dạng toàn phương.* Cho $\lambda_1, \dots, \lambda_n$ là các trị riêng của $M$. Chỉ có hữu hạn số $(\lambda_i + \lambda_j)/2$, nên có một $\gamma$ với $0 < \gamma < \operatorname{Re} \lambda_1$ và $\lambda_i + \lambda_j \ne 2 \gamma$ với mọi $i$ và $j$. Đặt $N = M - \gamma I$, với các trị riêng $\lambda_i - \gamma$. Các ma trận $N^{\mathsf T}$ và $N$ có cùng các trị riêng, và không có hai trị riêng nào trong số đó có tổng bằng $0$. Theo @cor:tp-sylvester phương trình
$$ N^{\mathsf T} P + P N = I $$ {#eq:stbz-unstable-p}
có đúng một nghiệm $P$. Chuyển vị của nó và liên hợp phức của nó cũng là nghiệm của @eq:stbz-unstable-p, nên $P$ thực và đối xứng.

*Một giá trị dương.* Cho $v \ne 0$ là một vectơ riêng phức, $N v = \mu v$ với $\mu = \lambda_1 - \gamma$, nên $\operatorname{Re} \mu > 0$. Vì $N$ thực, $v^* N^{\mathsf T} = \bar \mu v^*$. Nhân @eq:stbz-unstable-p với $v^*$ ở bên trái và với $v$ ở bên phải:
$$ (\bar \mu + \mu) \, v^* P v = v^* v > 0 , $$
nên $v^* P v > 0$. Viết $v = a + ib$ với $a$ và $b$ thực. Vì $P$ thực và đối xứng, $v^* P v = a^{\mathsf T} P a + b^{\mathsf T} P b$. Vậy $w^{\mathsf T} P w > 0$ với $w = a$ hoặc $w = b$, và khi đó cũng với mỗi $tw$ có $t \ne 0$.

*Đạo hàm.* Đặt $V(x) = x^{\mathsf T} P x$ và viết $F(x) = Mx + \rho(x)$. Theo định nghĩa của đạo hàm, với $\varepsilon = 1/(4 \lVert P \rVert)$ có một $r > 0$ với $\overline{B}_r \subseteq W$ và $|\rho(x)| \le \varepsilon |x|$ trên $B_r$. Vì $M = N + \gamma I$ và $P$ là nghiệm của @eq:stbz-unstable-p,
$$ \begin{aligned} \dot V(x) &= 2 x^{\mathsf T} P (Mx + \rho(x)) = |x|^2 + 2 \gamma V(x) + 2 x^{\mathsf T} P \rho(x) \\ &\ge |x|^2 + 2 \gamma V(x) - 2 \lVert P \rVert \varepsilon |x|^2 = \tfrac12 |x|^2 + 2 \gamma V(x) \end{aligned} $$
trên $B_r$.

*Định lý Chetaev.* Cho $G = \{ x \in B_r : V(x) > 0 \}$, một tập mở. Ta kiểm tra ba điều kiện của @thm:lyap-chetaev. Thứ nhất, mỗi hình cầu tâm $0$ chứa một điểm $tw$ của $G$. Thứ hai, trên $G$ ta có $V > 0$ và $x \ne 0$, nên $\dot V \ge \frac12 |x|^2 > 0$. Thứ ba, cho $y \in B_r$ là một điểm biên của $G$. Nó là giới hạn của các điểm có $V > 0$, nên $V(y) \ge 0$. Nó không nằm trong tập mở $G$, nên $V(y) \le 0$. Do đó $V(y) = 0$. Định lý Chetaev cho thấy $0$ không ổn định.
:::

::: theorem thm:stbz-linearization (Ổn định hóa bằng phần tuyến tính) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $f$, $A$ và $B$ như ở trên.

1. Nếu $A + BK$ là một ma trận Hurwitz, thì luật điều khiển $u = Kx$ làm gốc tọa độ ổn định tiệm cận đối với $x' = f(x, Kx)$.
2. Nếu $\operatorname{rank}_{\mathbb{C}} [\lambda I - A, B] < n$ với một $\lambda$ nào đó có $\operatorname{Re} \lambda > 0$, thì với mỗi hàm $k$ thuộc lớp $C^1$ gần $0$ có $k(0) = 0$, gốc tọa độ không ổn định đối với $x' = f(x, k(x))$.
:::

::: proof
Phần 1. Tập các $x$ có $(x, Kx) \in U$ là tập mở và chứa $0$. Trên tập này $F(x) = f(x, Kx)$ thuộc lớp $C^1$, $F(0) = 0$, và $DF(0) = A + BK$ theo @eq:stbz-nonlinear-jacobian. Đây là một ma trận Hurwitz, nên @cor:lyap-linearization cho tính ổn định tiệm cận.

Phần 2. Theo câu cuối của @thm:ctrb-hautus có một hàng phức $q \ne 0$ với $qA = \lambda q$ và $qB = 0$. Cho $k$ thuộc lớp $C^1$ gần $0$ với $k(0) = 0$. Theo @eq:stbz-nonlinear-jacobian
$$ q \, DF(0) = qA + qB \, Dk(0) = \lambda q . $$
Vậy $\lambda$ là một trị riêng của $DF(0) = A + B \, Dk(0)$, với mỗi $k$ như vậy. Phần thực của nó dương, và @lem:stbz-unstable cho thấy gốc tọa độ không ổn định.
:::

Với con lắc, $A + BK$ với $K = (2, 2)$ là Hurwitz, nên phần 1 áp dụng được: luật điều khiển $u = 2 \theta + 2 \theta'$ làm vị trí thẳng đứng hướng lên ổn định tiệm cận. Mục 5.6 đưa con lắc tới gần vị trí này, rồi luật điều khiển này tiếp quản.

## Khi phần tuyến tính không nói gì

Hai phần của định lý để lại một khoảng trống: $(A, B)$ chỉ có thể không ổn định hóa được tại các trị riêng có $\operatorname{Re} \lambda = 0$. Khi đó phần tuyến tính không quyết định được. Lấy $n = m = 1$ và hai hệ có cùng phần tuyến tính $A = 0$, $B = 0$. Ở đây $[\lambda - A, B] = [\lambda, 0]$ có hạng $0$ chỉ tại $\lambda = 0$.

- Với $x' = x^3 + u^2$ không luật điều khiển nào giúp được. Dù điều khiển là gì, $x' \ge x^3$. Cho một nghiệm xuất phát tại $x_0 > 0$. Chừng nào $x(t) \ge x_0$ ta có $x' \ge x_0^3 > 0$, nên $x$ tăng và $x(t) \ge x_0 + x_0^3 t$. Vậy mọi nghiệm từ mọi $x_0 > 0$ đều rời khỏi mỗi khoảng bị chặn, hoặc không còn tồn tại nữa. Gốc tọa độ không ổn định với mỗi luật điều khiển.
- Với $x' = -x^3 + u^2$ luật điều khiển $u = 0$ dùng được. Khi đó $x' = -x^3$, và $V = x^2$ có $\dot V = -2 x^4 < 0$ với $x \ne 0$. Theo @thm:lyap-asymptotic gốc tọa độ ổn định tiệm cận.

Vậy @thm:stbz-linearization không mở rộng được tới $\operatorname{Re} \lambda = 0$ theo chiều nào cả.

## Một sai số hằng

Bây giờ cho một hệ tuyến tính chịu một nhiễu tác động hằng. Lấy nhiệt độ $x$ của một căn phòng, đo từ nhiệt độ bên ngoài, với công suất sưởi $u$ và một lượng nhiệt mất đi hoặc nhận thêm không đổi $d$:
$$ x' = -x + u + d . $$
Ta muốn $x(t) \to r$ với một giá trị đặt hằng $r$, và ta không biết $d$. Luật điều khiển tỉ lệ $u = -k(x - r)$ với $k > 0$ cho điểm cân bằng $x^* = (kr + d)/(1 + k)$. Điểm này khác $r$ trừ khi $d = r$, và một $k$ lớn hơn chỉ làm sai số nhỏ đi. Cách chữa là [[integral-control|điều khiển tích phân]] của Mục 1.5: ta thêm tích phân $z$ của sai số $y - r$ vào trạng thái.

Cho $x' = Ax + Bu + d$ và $y = Cx$ với $C \in \mathbb{R}^{p \times n}$, với $d \in \mathbb{R}^n$ và $r \in \mathbb{R}^p$ hằng, và đặt
$$ z' = y - r . $$ {#eq:stbz-integrator}
Khi đó trạng thái $(x, z)$ có số chiều $n + p$ thỏa $(x, z)' = \bar A (x, z) + \bar B u + (d, -r)$, trong đó
$$ \bar A = \begin{bmatrix} A & 0 \\ C & 0 \end{bmatrix} , \qquad \bar B = \begin{bmatrix} B \\ 0 \end{bmatrix} . $$ {#eq:stbz-augmented}
Một phản hồi $u = K_1 x + K_2 z$ của trạng thái này là **tác động tích phân**.

::: theorem thm:stbz-integral-action (Tác động tích phân) {lean="none: chưa có kế hoạch gắn với Lean"}
1. Cặp $(\bar A, \bar B)$ ổn định hóa được khi và chỉ khi $(A, B)$ ổn định hóa được và
$$ \operatorname{rank} \begin{bmatrix} A & B \\ C & 0 \end{bmatrix} = n + p . $$ {#eq:stbz-integral-rank}
2. Cho $\bar A + \bar B K$ là một ma trận Hurwitz, với $K = [K_1, K_2]$. Khi đó với mọi $d$ và $r$ hằng và mỗi điểm xuất phát, vòng kín với $u = K_1 x + K_2 z$ có $x(t) \to x^*$ và $z(t) \to z^*$ với một $x^*$ và một $z^*$ nào đó, và $y(t) \to r$.
:::

Ma trận trong @eq:stbz-integral-rank có $n + p$ hàng và $n + m$ cột. Vậy điều kiện này cần $p \le m$: số đầu ra mà ta giữ được tại các giá trị đặt không thể nhiều hơn số đầu vào.

::: proof
Phần 1. Ta dùng tiêu chuẩn (b) của @thm:stbz-stabilizable. Với $\lambda \in \mathbb{C}$,
$$ [\lambda I - \bar A, \bar B] = \begin{bmatrix} \lambda I - A & 0 & B \\ -C & \lambda I & 0 \end{bmatrix} . $$
Cho $\lambda \ne 0$. Cộng $\lambda^{-1}$ lần cột khối ở giữa, nhân bên phải với $C$, vào cột khối thứ nhất. Phép này biến $-C$ thành $0$ và không làm thay đổi hạng. Khi đó hạng bằng $p + \operatorname{rank} [\lambda I - A, B]$. Vậy với $\lambda \ne 0$ tiêu chuẩn cho $(\bar A, \bar B)$ thỏa mãn khi và chỉ khi tiêu chuẩn cho $(A, B)$ thỏa mãn.

Cho $\lambda = 0$. Cột khối ở giữa bằng $0$, và hạng là hạng của ma trận có các cột khối $(-A, -C)$ và $(B, 0)$. Đổi dấu cột khối thứ nhất không làm thay đổi hạng, nên tiêu chuẩn tại $0$ là @eq:stbz-integral-rank. Điều kiện này làm cho $n$ hàng đầu độc lập, nên $[-A, B]$ có hạng $n$: nó chứa tiêu chuẩn cho $(A, B)$ tại $\lambda = 0$. Cả hai chiều của phần 1 suy ra từ đó.

Phần 2. Đặt $\bar F = \bar A + \bar B K$ và $w = (d, -r)$. Vòng kín là $X' = \bar F X + w$ với $X = (x, z)$. Ma trận $\bar F$ là Hurwitz, nên $0$ không phải là trị riêng và $X^* = -\bar F^{-1} w$ tồn tại. Hiệu $Y = X - X^*$ là nghiệm của $Y' = \bar F Y$, nên $Y(t) = e^{t \bar F} Y(0) \to 0$ theo @cor:jor-stability. Do đó $X(t) \to X^* = (x^*, z^*)$, và
$$ z'(t) = \text{(} p \text{ hàng cuối của } \bar F Y(t)) \to 0 . $$
Nhưng $z' = Cx - r$ theo @eq:stbz-integrator, nên $y(t) - r = z'(t) \to 0$.
:::

::: example ex:stbz-room
Với căn phòng, $n = m = p = 1$, $A = -1$, $B = 1$ và $C = 1$. Ma trận của @eq:stbz-integral-rank có các hàng $(-1, 1)$ và $(1, 0)$ và định thức $-1$, nên hạng của nó là $2$. Luật điều khiển $u = -x - z$ cho
$$ x' = -2x - z + d , \qquad z' = x - r . $$
Ma trận của hệ này có các hàng $(-2, -1)$ và $(1, 0)$ và đa thức đặc trưng $s^2 + 2s + 1$. Điểm cân bằng là $x^* = r$ và $z^* = d - 2r$, với công suất sưởi $u^* = r - d$. Luật điều khiển tìm ra công suất cân bằng với lượng nhiệt mất đi chưa biết.
:::

Gói Go kiểm tra luật điều khiển này với $d = 0$, $1$ và $-2$, với $r = 0.5$.

```go file=examples/C24/stabilize/stabilize.go region=room
// Room runs the room example of Section 4.7: x' = -x + u + d with the law
// u = -x - z and z' = x - r, from x = z = 0, with steps of length dt up to
// the time T. It returns x(T) and z(T).
func Room(d, r, T, dt float64) (x, z float64) {
    f := func(s, _ []float64) []float64 {
        u := -s[0] - s[1]
        return []float64{-s[0] + u + d, s[0] - r}
    }
    s := []float64{0, 0}
    for t := 0.0; t < T; t += dt {
        s = simulate.RK4Step(f, s, nil, dt)
    }
    return s[0], s[1]
}
```

## Khi thiếu một giả thiết

Cho $A$ có các hàng $(0, 1)$ và $(-1, -1)$, cho $B = (0, 1)$ và $C = (0, 1)$, nên đầu ra là tốc độ $x_2$. Cặp $(A, B)$ điều khiển được. Ma trận của @eq:stbz-integral-rank có các hàng $(0, 1, 0)$, $(-1, -1, 1)$ và $(0, 1, 0)$. Hàng đầu và hàng cuối của nó bằng nhau, nên hạng của nó là $2 < 3$. Lý do thấy được ngay trong các phương trình: tại một điểm cân bằng, hàng thứ nhất của $0 = Ax + Bu + d$ nói rằng $x_2 = -d_1$. Vậy đầu ra $y = x_2$ chỉ có thể dừng ở giá trị $-d_1$, bất kể $u$ làm gì, và không luật điều khiển nào đưa được $y$ tới một $r$ khác. Trong trạng thái $(x, z)$, hiệu $z - x_1$ có đạo hàm $-r - d_1$, mà không điều khiển nào thay đổi được.

::: check chk:stbz-nonlinear
1. Với $\theta'' = \sin \theta - u \cos \theta$, tìm luật điều khiển $u = k_1 \theta + k_2 \theta'$ sao cho phần tuyến tính của vòng kín có nghiệm kép $-2$.
2. Dùng @thm:stbz-linearization để chỉ ra rằng không luật điều khiển $u = k(x)$ nào, với $k$ thuộc lớp $C^1$ và $k(0) = 0$, làm gốc tọa độ ổn định đối với $x' = x + u^2$.
3. Với căn phòng, lấy $u = -2x - z$. Tìm $x^*$ và $z^*$, và kiểm tra rằng vòng kín là Hurwitz.
:::
