---
title: Lời giải
source: content/C23-mathematical-biology/02-competing-species/solutions.md
source_hash: "8ba463e7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lvco-opening
1. $a = 1 \cdot 100/200 = 0.5$, $b = 3 \cdot 200/100 = 6$ và $\rho = 1/2$. Vì $a < 1 < b$, loài thứ nhất thắng.
2. $du/ds = x'/(K_1 r_1) = u(1 - u - \alpha_{12} K_2 v/K_1) = u(1 - u - av)$, và $dv/ds = y'/(K_2 r_1) = (r_2/r_1) v (1 - v - \alpha_{21} K_1 u/K_2) = \rho v(1 - v - bu)$.
3. $(0, 0)$, $(K_1, 0)$, $(0, K_2)$ và $\big( K_1 (1 - a)/(1 - ab), K_2 (1 - b)/(1 - ab) \big)$.
:::

::: answer chk:lvco-two-competitors
1. $1 - ab = 0.875$, nên $E = (0.75, 0.5)/0.875 = (6/7, 4/7)$. Khi đó $\operatorname{tr} J = -2$ và $\det J = \rho x^* y^* (1 - ab) = 6/7$, nên các trị riêng là $-1 \pm \sqrt{1/7}$, tức là $-0.622$ và $-1.378$. Đây là trường hợp 3.
2. Tại $E$, các phần tử trên đường chéo của $J$ là $1 - 2x^* - a y^* = -x^*$ và $\rho(1 - 2y^* - b x^*) = -\rho y^*$. Với $a, b < 1$, vết âm và $\det J = \rho x^* y^* (1 - ab) > 0$, nên cả hai trị riêng đều có phần thực âm.
3. Theo phép đối xứng $(x, y) \mapsto (y, x)$, nghiệm nằm lại trên đường chéo, nơi $x' = x(1 - 3x)$. Nó dần tới điểm yên ngựa $E = (1/3, 1/3)$.
:::

::: answer chk:lvco-planar-monotone
1. $\partial x'/\partial y = x > 0$ và $\partial y'/\partial x = y/2 > 0$, nên hệ là hệ hợp tác.
2. Không. Theo Bước 2 của chứng minh @thm:lvco-planar-monotone, vận tốc nằm lại trong $Q_1$, nên $x' \ge 0$ với mọi $t \ge 0$.
3. Một nghiệm tuần hoàn tồn tại với mọi $t$ và bị chặn, nên theo phần 1 nó có giới hạn. Một hàm tuần hoàn có giới hạn thì là hằng.
:::

::: answer chk:lvco-exclusion
1. Không. Không gian cột có số chiều nhiều nhất là $2$ trong $\mathbb{R}^4$, nên hầu hết mọi $\mathbf{m}$ nằm ngoài nó, và @thm:lvco-exclusion cho $\min_i x_i \to 0$.
2. Các mức hòa vốn là $0.2$ và $0.3$, nên loài 1 thắng. Cận của @thm:lvco-one-resource giảm với tốc độ $1 \cdot (0.3 - 0.2) = 0.1$.
3. $x_3 = x_1 x_2 e^{t/2} x_3(0)/(x_1(0) x_2(0))$ tăng không bị chặn, nên ba cỡ không bị chặn.
:::

::: answer chk:lvco-averages
1. Theo @prop:lvco-averages, các trung bình dần tới $-A^{-1} \mathbf{r}$, có tọa độ thứ ba là $-1$. Nhưng mỗi trung bình của $x_3$ đều $\ge 0.1$.
2. Bây giờ $\mathbf{r} = (1, 1)$ nằm trong ảnh của $A$. Mọi điểm của đoạn thẳng $x + y = 1$, $x, y > 0$, đều là một điểm cân bằng trong, và $A$ vẫn suy biến.
3. Chứng minh so sánh $V$ tại $\varphi_\eta$ của các điểm gần $\mathbf{p}$ với $V(\varphi_\eta(\mathbf{p}))$. Điều này cần $\varphi_\eta(\mathbf{q}) \to \varphi_\eta(\mathbf{p})$ khi $\mathbf{q} \to \mathbf{p}$.
:::

::: answer chk:lvco-lyapunov
1. Mỗi số hạng là $1/3 - (2/3) \ln 1.5 = 0.063023$, nên $V(1, 1) = 0.1260$.
2. $D = \operatorname{diag}(1.6, 0.5)$ và $DA + A^{\mathsf T}D = \begin{pmatrix} -3.2 & -1.6 \\ -1.6 & -2 \end{pmatrix}$. Đường chéo âm và định thức là $6.4 - 2.56 = 3.84 > 0$.
3. Với $K > d/\sigma = 0.5$.
:::

::: answer chk:lvco-rosenzweig-macarthur
1. $\hat x = 1/2$. Trường hợp 1 với $K \le 0.5$, trường hợp 2 với $0.5 < K \le 2$, và trường hợp 3 với $K > 2$.
2. $\psi F_1 = \frac{(1 + x) y^\gamma}{x} \cdot \frac{x}{1 + x} (g(x) - my) = y^\gamma (g(x) - my)$.
3. Bước (v) cần một hộp quanh $(K, 0)$ trong đó $y' > 0$, nên $K - \varepsilon > \hat x$. Với $\hat x > K$, vật săn mồi giảm ở gần $(K, 0)$, và theo phần 1 của @thm:lvco-rosenzweig, điểm $(K, 0)$ là giới hạn.
:::

::: answer chk:lvco-may-leonard
1. $\alpha + \beta = 1.5 < 2$, nên phần 1 áp dụng được. Giới hạn là $\mathbf{x}^* = (0.4, 0.4, 0.4)$.
2. $\alpha + \beta = 2$ và $\alpha \ne \beta$, và điểm xuất phát nằm ngoài đường chéo, nên phần 2 áp dụng được. Điểm xuất phát có $S = 1$ và $P/S^3 = 1/32$, nên tập giới hạn là đường cong $S = 1$, $P = 1/32$.
3. $\alpha + \beta = 2.3 > 2$ và $\beta < 1 < \alpha$. Hệ số là $0.9/0.6 = 1.5$.
:::

## Bài tập

::: solution exr:lvco-nullcline-case
1. Trường hợp 1: các điểm xuất phát dương dần tới $(1, 0)$.
2. Trường hợp 2: chúng dần tới $(0, 1)$.
3. Trường hợp 3: chúng dần tới $E = (2/3, 2/3)$.
4. Trường hợp 4: $E = (0.5, 0.25)$ là một điểm yên ngựa, và một điểm xuất phát nằm ngoài đường cong ổn định của nó dần tới $(1, 0)$ hoặc tới $(0, 1)$.
:::

::: solution exr:lvco-inner-node
1. $E = (2/3, 2/3)$, $\operatorname{tr} J = -(x^* + \rho y^*) = -8/3$ và $\det J = \rho x^* y^* (1 - ab) = 1$. Các trị riêng là $(-8/3 \pm \sqrt{28/9})/2$, tức là $-0.4514$ và $-2.2153$.
2. $(x^* + \rho y^*)^2 - 4 \rho x^* y^* (1 - ab) = (x^* - \rho y^*)^2 + 4 \rho ab x^* y^*$. Số này dương, nên các trị riêng là thực, phân biệt và âm.
:::

::: solution exr:lvco-break-even
1. Các mức là $0.5/3 = 1/6$ và $0.5/2 = 1/4$. Loài 1 thắng, và cận của loài 2 giảm với tốc độ $2(1/4 - 1/6) = 1/6$.
2. Bây giờ $\Sigma' = q(1 - \Sigma) - \mu x_1 \le q(1 - \Sigma)$, nên $x_1$ bị chặn. Loài 1 thắng khi $(0.5 + \mu)/3 < 1/4$, tức là $0 < \mu < 0.25$. Với $\mu > 0.25$, loài 2 thắng.
:::

::: solution exr:lvco-hump
1. $g'(x) = (K - 1 - 2x)/K$. Với $K > 1$, nghiệm $(K - 1)/2$ nằm trong $(0, K)$, và $g((K - 1)/2) = \frac{K + 1}{2K} \cdot \frac{K + 1}{2}$. Với $K \le 1$, $g' < 0$ trên $(0, K]$.
2. Độ cao là $36/40 = 0.9$. Ở đây $\hat x = 1$ và $\hat y = g(1)/2 = 0.8$.
3. $(K - 1)/2 = 1$ cho $K = 3$.
:::

::: solution exr:lvco-a-equals-one
1. $x'/x - y'/(\rho y) = (1 - x - y) - (1 - y - bx) = (b - 1)x$.
2. Theo Bước 2 của chứng minh @thm:lvco-two-competitors, nghiệm dần tới một điểm cân bằng $\mathbf{p}$, và theo Bước 3, nó không phải là $(0, 0)$. Ở đây $E = (0, 1)$. Nếu $\mathbf{p} = (0, 1)$ thì $\ln x - \frac{1}{\rho} \ln y \to -\infty$, nhưng theo phần 1 nó tăng. Vậy $\mathbf{p} = (1, 0)$.
3. Bước 3 loại $(0, 0)$ và, vì $b < 1$, cũng loại $(1, 0)$. Vậy $\mathbf{p} = (0, 1)$.
:::

::: solution exr:lvco-diagonal-separatrix
1. Với $a = b$ và $\rho = 1$, ánh xạ $(x, y) \mapsto (y, x)$ biến nghiệm thành nghiệm. Một điểm xuất phát trên đường thẳng và ảnh của nó là cùng một điểm, nên theo tính duy nhất, nghiệm nằm lại trên đường thẳng. Ở đó $x' = x(1 - (1 + a)x)$, và $x \to 1/(1 + a)$.
2. $x'/x - y'/y = (1 - x - ay) - (1 - y - ax) = (a - 1)(x - y)$. Nếu $x > y$ thì $x/y$ tăng, nên giới hạn không phải là $E$ và không phải là $(0, 1)$. Theo Bước 2 và 3 của chứng minh @thm:lvco-two-competitors, nó là $(1, 0)$.
3. Theo phần 2 và ảnh đối xứng của nó, chỉ những điểm xuất phát trên đường thẳng mới dần tới $E$.
:::

::: solution exr:lvco-cooperative-bounded
1. $\partial x'/\partial y = 0.5 x > 0$ và $\partial y'/\partial x = 0.5 y > 0$. Các điểm cân bằng là $(0, 0)$, $(1, 0)$, $(0, 1)$ và $(2, 2)$.
2. Tại $x = M$ và $0 \le y \le M$, $x' \le M(1 - M/2) \le 0$, và điều tương tự đúng với $y$. Lập luận của Bước 1 trong chứng minh @thm:lvco-two-competitors giữ nghiệm trong hình vuông.
3. Lấy $M \ge \max(2, x(0), y(0))$. Nghiệm bị chặn, nên nó dần tới một điểm cân bằng. Gần $(0, 0)$, $(1, 0)$ và $(0, 1)$, loài vắng mặt tăng với tốc độ $\ge 1/2$, nên các điểm này không phải là giới hạn.
:::

::: solution exr:lvco-saturating-uptake
1. Các số hạng hấp thụ triệt tiêu nhau trong tổng, nên $\Sigma' = q(1 - \Sigma)$ và $\Sigma \to 1$.
2. Giới hạn $\mathbf{p} = (\bar R, \bar x_1, \bar x_2)$ là một điểm cân bằng với $\bar R + \bar x_1 + \bar x_2 = 1$. Nếu $\bar x_1 = \bar x_2 = 0$ thì $\bar R = 1$ và $x_1'/x_1 \to b_1 h(1) - q > 0$, vì $h$ tăng và $\lambda_1 < 1$. Khi đó $x_1$ không thể dần tới $0$. Nếu $\bar x_2 > 0$ thì $b_2 h(\bar R) = q$, nên $\bar R = \lambda_2$, và $x_1'/x_1 \to b_1 h(\lambda_2) - q > 0$, nên $\bar x_1 > 0$ và cũng có $\bar R = \lambda_1$, điều này sai. Vậy $\bar x_2 = 0$, $\bar x_1 > 0$, $\bar R = \lambda_1$ và $\bar x_1 = 1 - \lambda_1$.
3. $\lambda_1 = 1/4$ và $\lambda_2 = 1/2$, nên giới hạn là $(0.25, 0.75, 0)$.
:::

::: solution exr:lvco-fishing
1. $x' = x(1 - E - y)$ và $y' = y(x - 1 - E)$, nên $H' = (x - 1 - E)(1 - E - y) + (y - 1 + E)(x - 1 - E) = 0$. Các tập mức của $H$ trong góc phần tư mở là compact, nên mỗi nghiệm nằm lại trong một tập con compact của góc phần tư mở.
2. Ở đây $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ khả nghịch, và các trung bình dần tới $-A^{-1}\mathbf{r} = (1 + E, 1 - E)$.
3. Khi không đánh bắt, cả hai trung bình đều là $1$. Việc đánh bắt làm trung bình của con mồi tăng thêm $E$ và làm trung bình của vật săn mồi giảm đi $E$.
:::

::: solution exr:lvco-period-five
1. Hàm `Cycle` cho chu kỳ $15.409107$, và cỡ con mồi chạy từ $0.0465416$ tới $4.46662$.
2. Với $K = 4$, chu kỳ là $13.078099$, và cỡ con mồi chạy từ $0.152942$ tới $3.13969$. Với $K = 5$, cỡ con mồi nhỏ nhất nhỏ hơn khoảng $3.3$ lần.
:::

::: solution exr:lvco-food-chain
1. Từ $x_3' = 0$ ta có $x_2^* = d_3$. Khi đó $x_1^* = 1 - d_3$ và $x_3^* = 1 - d_2 - d_3 > 0$.
2. $A + A^{\mathsf T} = \operatorname{diag}(-2, 0, 0)$, nên @eq:lvco-vdot cho $\dot V = -(x_1 - x_1^*)^2$.
3. Trên $Z = \{x_1 = x_1^*\}$, một nghiệm bất biến có $x_1' = 0$, nên $x_2 = d_3$. Khi đó $x_2' = 0$, nên $x_3 = x_3^*$. Tập con bất biến lớn nhất của $Z$ là $\{\mathbf{x}^*\}$. Với các số đã cho, $\mathbf{x}^* = (0.7, 0.3, 0.5)$.
:::

::: solution exr:lvco-best-weights
1. Chia điều kiện $4 \rho w_1 w_2 > (a w_1 + \rho b w_2)^2$ cho $w_2^2$: $a^2 r^2 - 2\rho(2 - ab) r + \rho^2 b^2 < 0$. Các nghiệm là $\rho (2 - ab \mp 2s)/a^2 = \rho (1 \mp s)^2/a^2$, vì $s^2 = 1 - ab$.
2. Tích của hai đầu mút là $\rho^2 (1 - s^2)^2/a^4 = \rho^2 b^2/a^2$.
3. $s = \sqrt{0.75}$, và khoảng là $0.0717968 < r < 13.9282$.
:::

::: solution exr:lvco-refuge
1. Tại $x = c$, $x' = c > 0$, và $y = 0$ bất biến. $E = (c + d, (c + d)/d)$.
2. $u' = u + c - uy$. Vậy $\dot V = \frac{u - d}{u}(u + c - uy) + (y - \hat y)(u - d) = (u - d) \big( 1 + c/u - \hat y \big)$. Với $1 - \hat y = -c/d$, biểu thức này là $(u - d)(c/u - c/d) = -c(u - d)^2/(ud)$.
3. $V$ dần tới $\infty$ tại biên của tập, nên các tập $V \le k$ là compact. Trên $Z = \{u = d\}$, một nghiệm bất biến có $u' = 0$, tức là $y = \hat y$. Vậy @thm:lyap-lasalle cho giới hạn $E$. Với $c = 0$, $\dot V = 0$, nên các quỹ đạo nằm trên các đường mức của $V$, và các đường mức ấy là đóng.
:::

::: solution exr:lvco-equal-competitors
1. Gọi $I$ là tập các loài có mặt, có $k$ phần tử. Khi đó $x_i = 1/(1 + a(k - 1))$ với $i \in I$ và $x_j = 0$ với các $j$ khác.
2. $A = -(1 - a)I - a \mathbf{1}\mathbf{1}^{\mathsf T}$ có các trị riêng $-(1 - a)$ và $-(1 - a + an)$, cả hai đều âm. Với $D = I$, phần 2 của @thm:lvco-global-stability áp dụng được.
3. $1 - ak/(1 + a(k - 1)) = (1 - a)/(1 + a(k - 1)) > 0$, nên loài vắng mặt có thể xâm nhập.
:::

::: solution exr:lvco-cooperation-bound
1. $E = \big( (1 + a)/(1 - ab), (1 + b)/(1 - ab) \big)$, và $x^* - a y^* = 1$. Tại $x = \sigma x^*$ và $y \le \sigma y^*$, $1 - x + ay \le 1 - \sigma \le 0$, và tương tự với $y$. Mỗi điểm xuất phát nằm trong một hộp như vậy.
2. Các phương trình $x = 1 + ay$, $y = 1 + bx$ cho $x(1 - ab) = 1 + a$, và phương trình này không có nghiệm dương. Một nghiệm chỉ tồn tại tới một thời điểm hữu hạn thì không bị chặn. Nếu một nghiệm dương tồn tại với mọi $t \ge 0$ và bị chặn, thì @cor:lvco-planar-convergence sẽ cho một điểm cân bằng làm giới hạn của nó. Tại $(0, 0)$, $(1, 0)$ và $(0, 1)$, loài vắng mặt tăng, nên không điểm nào trong số đó là giới hạn.
:::

::: solution exr:lvco-waiting-times
1. Loài đang đến cần thời gian $L_k/(1 - \beta)$. Trong thời gian ấy, loài mà nghiệm đã rời giảm tới $\ln x = -c - (\alpha - 1) T_k = -(c + \lambda L_k)$, và nó là loài đang đến của lượt ghé tiếp theo.
2. Với $\lambda > 1$, $L_k \to \infty$, nên $T_{k + 1}/T_k = \lambda + c/L_k \to \lambda$. Ngoài ra $\alpha - 1 > 1 - \beta$ khi và chỉ khi $\alpha + \beta > 2$.
3. $\lambda = 2$, và các tỉ số trong bảng tăng tới $1.96$.
:::

::: solution exr:lvco-cyclic-averages
1. $\tau_k = T_1 (\lambda^k - 1)/(\lambda - 1)$. Cho tới $\tau_{3j}$, nghiệm ở tại $\mathbf{e}_3$ trong thời gian $T_1(\lambda^2 + \lambda^5 + \dots + \lambda^{3j - 1})$, và tỉ lệ của thời gian này trong $\tau_{3j}$ dần tới $\lambda^2(\lambda - 1)/(\lambda^3 - 1) = \lambda^2/(1 + \lambda + \lambda^2)$. Tương tự, $\mathbf{e}_2$ và $\mathbf{e}_1$ nhận các tỉ lệ $\lambda/(1 + \lambda + \lambda^2)$ và $1/(1 + \lambda + \lambda^2)$. Vậy $\mathbf{z}(\tau_{3j}) \to (1, \lambda, \lambda^2)/(1 + \lambda + \lambda^2)$.
2. Phép dịch vòng cho $(\lambda^2, 1, \lambda)/(1 + \lambda + \lambda^2)$ và $(\lambda, \lambda^2, 1)/(1 + \lambda + \lambda^2)$. Với $\lambda > 1$, ba điểm này khác nhau.
3. $(1, 2, 4)/7$, $(4, 1, 2)/7$ và $(2, 4, 1)/7$.
:::

::: solution exr:lvco-lean-identity
Theo chứng minh của @lem:lvco-cyclic-identity, dọc theo các nghiệm ta có $P' = P(3 - (1 + \alpha + \beta)S)$ và $S' = S - S^2 + (2 - \alpha - \beta)Q$. Vì $(P/S^3)' = (P'S - 3PS')/S^4$, đẳng thức cho @eq:lvco-cyclic-identity. Cả hai vế đều là đa thức, nên tactic `ring` chứng minh được nó.

Tệp đã được kiểm tra với Mathlib; nó chỉ dùng các tiên đề `propext`, `Classical.choice` và `Quot.sound`.

```lean
import Mathlib

/-- The polynomial identity behind the ratio `P / S ^ 3` of the May-Leonard system.
Here `f₁, f₂, f₃` are the right sides of the three equations, the left side is
`P' S - 3 P S'`, and the right side is `P (1 - (α + β) / 2)` times the sum of squares. -/
theorem may_leonard_identity (a b c α β : ℝ) :
    ((a * (1 - a - α * b - β * c)) * b * c + a * (b * (1 - b - α * c - β * a)) * c
        + a * b * (c * (1 - c - α * a - β * b))) * (a + b + c)
      - 3 * (a * b * c) * (a * (1 - a - α * b - β * c) + b * (1 - b - α * c - β * a)
        + c * (1 - c - α * a - β * b))
      = a * b * c * (1 - (α + β) / 2) * ((a - b) ^ 2 + (b - c) ^ 2 + (c - a) ^ 2) := by
  ring
```
:::
