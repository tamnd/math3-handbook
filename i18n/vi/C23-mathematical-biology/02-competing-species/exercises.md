---
title: Bài tập
source: content/C23-mathematical-biology/02-competing-species/exercises.md
source_hash: "ab6f467b"
translator: agent
reviewed_by: ""
---

::: exercise exr:lvco-nullcline-case {level=1}
Với mỗi cặp số dưới đây, vẽ các đường thẳng $x + ay = 1$ và $y + bx = 1$ trong góc phần tư đóng. Cho biết trường hợp nào của @thm:lvco-two-competitors áp dụng được, và các nghiệm xuất phát từ các điểm dương đi về đâu.

1. $(a, b) = (0.5, 2)$.
2. $(a, b) = (3, 0.25)$.
3. $(a, b) = (0.5, 0.5)$.
4. $(a, b) = (2, 1.5)$.
:::

::: exercise exr:lvco-inner-node {level=1}
Lấy @eq:lvco-competition với $a = b = 0.5$ và $\rho = 3$.

1. Tìm $E$, vết và định thức của $J$ tại $E$, và hai trị riêng.
2. Với mọi $a, b < 1$ và $\rho > 0$, chứng minh rằng $(\operatorname{tr} J)^2 - 4 \det J = (x^* - \rho y^*)^2 + 4 \rho a b x^* y^*$. Suy ra rằng $E$ là một điểm nút và không bao giờ là một điểm tiêu.
:::

::: exercise exr:lvco-break-even {level=1}
Lấy bình nuôi cấy liên tục của @ex:lvco-chemostat với $q = 0.5$, $b_1 = 3$ và $b_2 = 2$.

1. Tìm hai mức hòa vốn, loài thắng, và tốc độ giảm của loài thua.
2. Giả sử loài 1 còn chết thêm với tốc độ $\mu > 0$, tức là $m_1 = 0.5 + \mu$. Với những $\mu$ nào thì loài 1 vẫn thắng?
:::

::: exercise exr:lvco-hump {level=1}
Lấy đường đẳng khuynh không của con mồi $y = g(x)/m$ của @eq:lvco-rm-factored.

1. Với $K > 1$, chứng minh rằng giá trị lớn nhất của nó trên $[0, K]$ là $(K + 1)^2/(4Km)$, đạt tại $x = (K - 1)/2$. Với $K \le 1$, chứng minh rằng nó giảm trên $[0, K]$.
2. Với $m = 2$, $d = 1$ và $K = 5$, tìm độ cao của đỉnh và điểm $E$.
3. Với $m = 2$ và $d = 1$, với những $K$ nào thì đỉnh nằm tại $x = \hat x$?
:::

::: exercise exr:lvco-a-equals-one {level=2}
Lấy @eq:lvco-competition với $a = 1$, một trường hợp biên mà @thm:lvco-two-competitors bỏ qua.

1. Chứng minh rằng $\frac{d}{dt} \big( \ln x - \frac{1}{\rho} \ln y \big) = (b - 1) x$.
2. Cho $b > 1$. Chứng minh rằng mọi điểm xuất phát dương đều dần tới $(1, 0)$.
3. Cho $b < 1$. Chứng minh rằng mọi điểm xuất phát dương đều dần tới $(0, 1)$.
:::

::: exercise exr:lvco-diagonal-separatrix {level=2}
Lấy @eq:lvco-competition với $a = b > 1$ và $\rho = 1$.

1. Chứng minh rằng đường thẳng $y = x$ là bất biến, và các nghiệm trên đó trong góc phần tư mở dần tới $E$.
2. Chứng minh rằng $\frac{d}{dt} \ln(x/y) = (a - 1)(x - y)$. Suy ra rằng một điểm xuất phát với $x > y > 0$ dần tới $(1, 0)$.
3. Suy ra rằng đường cong ổn định của $E$ trong phần 4 của @thm:lvco-two-competitors là nửa đường thẳng mở $y = x > 0$.
:::

::: exercise exr:lvco-cooperative-bounded {level=2}
Lấy $x' = x(1 - x + 0.5 y)$ và $y' = y(1 - y + 0.5 x)$.

1. Chứng minh rằng hệ là hệ hợp tác trên góc phần tư mở, và tìm các điểm cân bằng của nó.
2. Chứng minh rằng hình vuông $[0, M]^2$ bất biến dương với mỗi $M \ge 2$.
3. Từ @cor:lvco-planar-convergence, suy ra rằng mọi điểm xuất phát dương đều dần tới $(2, 2)$.
:::

::: exercise exr:lvco-saturating-uptake {level=2}
Hai loài trong một bình nuôi cấy liên tục hấp thụ tài nguyên với tốc độ $h(R) = R/(1 + R)$:
$$ R' = q(1 - R) - \sum_{i = 1}^{2} b_i h(R) x_i , \qquad x_i' = x_i \big( b_i h(R) - q \big) . $$
Cho $b_i > q$, và gọi $\lambda_i = q/(b_i - q)$ là mức hòa vốn của loài $i$. Cho $\lambda_1 < \lambda_2 < 1$.

1. Chứng minh rằng $\Sigma = R + x_1 + x_2$ dần tới $1$.
2. Cho một nghiệm có điểm xuất phát dương, và giả sử nó hội tụ. Chứng minh rằng giới hạn của nó là $(\lambda_1, 1 - \lambda_1, 0)$.
3. Tính giới hạn với $q = 1$, $b_1 = 5$ và $b_2 = 3$.
:::

::: exercise exr:lvco-fishing {level=2}
Một vật săn mồi và con mồi của nó bị đánh bắt với cùng một cường độ $E$, với $0 < E < 1$:
$$ x' = x(1 - y) - E x , \qquad y' = y(x - 1) - E y . $$

1. Chứng minh rằng $H = x - (1 + E) \ln x + y - (1 - E) \ln y$ không đổi dọc theo các nghiệm, và suy ra rằng mọi nghiệm dương đều nằm giữa hai cận dương.
2. Dùng @prop:lvco-averages để tìm các trung bình theo thời gian của $x$ và $y$.
3. So sánh với $E = 0$. Xét về trung bình, loài nào được lợi từ việc đánh bắt?
:::

::: exercise exr:lvco-period-five {level=2 compute=true}
Lấy @eq:lvco-rm với $m = 2$, $d = 1$ và $K = 5$, như trong @ex:lvco-enrichment.

1. Tính quỹ đạo tuần hoàn bằng hàm `Cycle` trong phần ví dụ, hoặc bằng chương trình Runge-Kutta của riêng bạn. Tìm chu kỳ của nó và cỡ con mồi nhỏ nhất và lớn nhất trên nó.
2. Làm lại với $K = 4$, và so sánh hai cỡ con mồi nhỏ nhất.
:::

::: exercise exr:lvco-food-chain {level=2}
Lấy chuỗi thức ăn $x_1' = x_1(1 - x_1 - x_2)$, $x_2' = x_2(-d_2 + x_1 - x_3)$, $x_3' = x_3(-d_3 + x_2)$ với $d_2, d_3 > 0$ và $d_2 + d_3 < 1$.

1. Tìm điểm cân bằng trong, ký hiệu $\mathbf{x}^*$.
2. Với mọi trọng số bằng $1$, chứng minh rằng $\dot V = -(x_1 - x_1^*)^2$ với hàm $V$ của @eq:lvco-volterra-function.
3. Dùng phần 1 của @thm:lvco-global-stability để chứng minh rằng mọi điểm xuất phát dương đều dần tới $\mathbf{x}^*$. Tính $\mathbf{x}^*$ với $d_2 = 0.2$ và $d_3 = 0.3$.
:::

::: exercise exr:lvco-best-weights {level=3}
Lấy hai loài cạnh tranh với $ab < 1$, như trong @ex:lvco-weights, và đặt $r = w_1/w_2$.

1. Chứng minh rằng $DA + A^{\mathsf T}D$ xác định âm khi và chỉ khi $\rho (1 - s)^2/a^2 < r < \rho (1 + s)^2/a^2$, với $s = \sqrt{1 - ab}$.
2. Chứng minh rằng tỉ số $\rho b/a$ của @ex:lvco-weights là trung bình nhân của hai đầu mút.
3. Tính khoảng này với $a = b = 0.5$ và $\rho = 1$.
:::

::: exercise exr:lvco-refuge {level=3}
Một nơi ẩn náu che giấu $c > 0$ con mồi khỏi vật săn mồi. Trên tập $x > c$, $y > 0$, lấy
$$ x' = x - (x - c) y , \qquad y' = y (x - c - d) $$
với $d > 0$.

1. Chứng minh rằng tập $x > c$, $y > 0$ bất biến dương, và tìm điểm cân bằng $E = (\hat x, \hat y)$ trong nó.
2. Đặt $u = x - c$ và $V = u - d \ln u + y - \hat y \ln y$. Chứng minh rằng $\dot V = -c(u - d)^2/(u d)$.
3. Suy ra rằng mọi nghiệm trong tập ấy đều dần tới $E$. Với $c = 0$, các quỹ đạo là đóng: hãy so sánh.
:::

::: exercise exr:lvco-equal-competitors {level=3}
Lấy $n \ge 2$ loài cạnh tranh ngang nhau $x_i' = x_i \big( 1 - x_i - a \sum_{j \ne i} x_j \big)$ với $0 < a < 1$.

1. Chứng minh rằng hệ có $2^n$ điểm cân bằng trong góc tọa độ đóng, mỗi điểm ứng với một tập các loài có mặt, và tìm chúng.
2. Chứng minh rằng $A$ xác định âm, và suy ra rằng điểm cân bằng trong hút mọi điểm xuất phát dương.
3. Tại một điểm cân bằng có $k < n$ loài có mặt, tìm tốc độ tăng trưởng $x_j'/x_j$ của một loài vắng mặt $j$.
:::

::: exercise exr:lvco-cooperation-bound {level=3}
Lấy $x' = x(1 - x + a y)$ và $y' = y(1 - y + b x)$ với $a, b > 0$.

1. Cho $ab < 1$. Tìm điểm cân bằng trong, ký hiệu $E$, và chứng minh rằng hộp $[0, \sigma x^*] \times [0, \sigma y^*]$ bất biến dương với mỗi $\sigma \ge 1$. Suy ra rằng mọi nghiệm đều bị chặn.
2. Cho $ab \ge 1$. Chứng minh rằng mọi nghiệm dương đều không bị chặn.
:::

::: exercise exr:lvco-waiting-times {level=3}
Sau đây là một mô hình đơn giản của các lượt ghé trong @sec:lvco-may-leonard, với $\beta < 1 < \alpha$ và $\lambda = (\alpha - 1)/(1 - \beta)$. Ở lượt ghé $k$, nghiệm ở gần một $\mathbf{e}_i$ nào đó. Loài đang đến, có chỉ số $i + 1$, bắt đầu tại $\ln x = -L_k$ và tăng với tốc độ $1 - \beta$, cho tới khi $\ln x = 0$. Điều này kết thúc lượt ghé, và lượt ghé tiếp theo ở gần $\mathbf{e}_{i + 1}$. Trong lúc đó, loài mà nghiệm đã rời, có chỉ số $i + 2$, bắt đầu tại $\ln x = -c$ với $c > 0$ cố định, và giảm với tốc độ $\alpha - 1$. Nó là loài đang đến của lượt ghé $k + 1$. Các chuyến đi giữa các điểm yên ngựa không tốn thời gian.

1. Chứng minh rằng lượt ghé kéo dài $T_k = L_k/(1 - \beta)$, và $L_{k + 1} = c + \lambda L_k$.
2. Cho $\lambda > 1$. Chứng minh rằng $T_{k + 1}/T_k \to \lambda$, và $\lambda > 1$ khi và chỉ khi $\alpha + \beta > 2$.
3. So sánh $\lambda$ với các tỉ số trong bảng của @sec:lvco-may-leonard.
:::

::: exercise exr:lvco-cyclic-averages {level=3}
Giữ mô hình của @exr:lvco-waiting-times với $\lambda > 1$, và giả sử $T_k$ đúng bằng $T_1 \lambda^{k - 1}$. Cho nghiệm bằng $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3, \mathbf{e}_1, \dots$ trong các lượt ghé $1, 2, 3, 4, \dots$, và gọi $\mathbf{z}(t)$ là trung bình theo thời gian của nó trên $[0, t]$.

1. Gọi $\tau_k$ là thời điểm kết thúc lượt ghé $k$. Tìm giới hạn của $\mathbf{z}(\tau_{3j})$ khi $j \to \infty$.
2. Tìm các giới hạn của $\mathbf{z}(\tau_{3j + 1})$ và $\mathbf{z}(\tau_{3j + 2})$, và suy ra rằng $\mathbf{z}(t)$ không có giới hạn.
3. Tính ba giới hạn với $\lambda = 2$.
:::

::: exercise exr:lvco-lean-identity {level=2 lean=true}
Chứng minh trong Lean, với Mathlib, đẳng thức đa thức đứng sau @lem:lvco-cyclic-identity. Viết $f_i = x_i (1 - x_i - \alpha x_{i+1} - \beta x_{i+2})$, $S' = f_1 + f_2 + f_3$ và $P' = f_1 x_2 x_3 + x_1 f_2 x_3 + x_1 x_2 f_3$. Chứng minh rằng $P' S - 3 P S' = P \big( 1 - \frac{\alpha + \beta}{2} \big) \sum_{i < j} (x_i - x_j)^2$ với mọi số thực, và giải thích vì sao điều này cho @eq:lvco-cyclic-identity.
:::

## Cùng thảo luận

- Gause thấy một loài *Paramecium* thay thế loài kia trong một ống nghiệm. Bạn cần thấy gì trong một cái hồ trước khi nói về sự loại trừ cạnh tranh ở đó?
- Nghịch lý làm giàu nói rằng thêm thức ăn cho con mồi có thể làm cho hệ kém ổn định hơn. Dựa vào @thm:lvco-rosenzweig, bạn có khuyên một trại nuôi cá thêm chất dinh dưỡng không?
- Trong vòng tròn của ba loài cạnh tranh, mỗi loài giảm tới $e^{-58}$ rồi trở lại. Điều này nói gì về việc dùng một mô hình với các cỡ là số thực khi số con vật nhỏ?
