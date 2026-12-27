---
title: "Gần một vị trí cân bằng"
source: content/C8-classical-mechanics/04-small-oscillations/01-sosc-opening.md
source_hash: "10a9f6a0"
translator: agent
reviewed_by: ""
---

Ở điểm thấp nhất một con lắc có thể đứng yên, và một cú đẩy nhỏ cho một chuyển động nhỏ. Ở điểm cao nhất nó cũng có thể đứng yên, nhưng cú đẩy nhỏ nhất cũng làm nó đổ. Mục này nói những vị trí cân bằng nào thuộc loại thứ nhất.

## Một hệ có thể đứng yên ở đâu

Cho $(Q, L)$ là một hệ cơ học tự nhiên với $L = T - U$. Ma trận $(g_{ij}(q))$ của động năng xác định dương, nên theo @prop:lagm-second-order-field các chuyển động là các đường cong tích phân của một trường vectơ trơn $Z$ trên $TQ$. Một điểm $p \in Q$ là một vị trí cân bằng của hệ nếu đường cong hằng $\gamma(t) = p$ là một chuyển động. Khi đó trạng thái của hệ là điểm $(p, 0)$ của $TQ$, với vị trí $p$ và vận tốc $0$.

::: proposition prop:sosc-equilibria (Các vị trí cân bằng của một hệ tự nhiên) {lean="none: math3-lean chứng minh điều này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Điểm $p \in Q$ là một vị trí cân bằng của $L = T - U$ khi và chỉ khi $p$ là một điểm tới hạn của $U$, tức là $dU(p) = 0$. Các không điểm của trường $Z$ là các điểm $(p, 0)$ với $dU(p) = 0$.
:::

Bạn chứng minh điều này trong @exr:sosc-equilibria. Con lắc kép của @ex:lagm-double-pendulum có $U = -2\cos\theta_1 - \cos\theta_2$. Các điểm tới hạn có $\sin\theta_1 = \sin\theta_2 = 0$. Vậy có bốn vị trí cân bằng trên hình xuyến, với mỗi thanh hướng xuống hoặc hướng lên.

## Một cực tiểu là ổn định

Tính ổn định là một tính chất của trạng thái, nên nó nói về cả vị trí lẫn vận tốc. Vị trí cân bằng $p$ là ổn định nếu $(p, 0)$ là một điểm cân bằng ổn định của $Z$ (@def:lyap-stable) trong một bản đồ tự nhiên. Tức là, một điểm xuất phát gần $p$ với vận tốc nhỏ cho một chuyển động ở lại gần $p$ với các vận tốc nhỏ, với mọi $t \ge 0$. Mọi bản đồ cho cùng một câu trả lời, vì một phép đổi bản đồ liên tục theo cả hai chiều.

::: theorem thm:sosc-lagrange-dirichlet (Lagrange và Dirichlet) {lean="none: math3-lean chứng minh điều này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Nếu thế năng $U$ của một hệ cơ học tự nhiên có một cực tiểu địa phương ngặt tại $p$, thì $p$ là một vị trí cân bằng ổn định.
:::

Đây là **định lý Lagrange-Dirichlet**. Ý tưởng là năng lượng là một [[lyapunov-function|hàm Lyapunov]] (@def:lyap-function). Lấy
$$ V(q, v) = E(q, v) - U(p) = T(q, v) + \bigl( U(q) - U(p) \bigr) $$ {#eq:sosc-lyapunov}
với $q$ gần $p$. Cả hai số hạng đều dương hoặc bằng không. Chúng chỉ cùng bằng không tại $(p, 0)$, vì cực tiểu là ngặt. Năng lượng không đổi dọc theo mỗi chuyển động, nên $\dot{V} = 0$. Bạn viết chứng minh trong @exr:sosc-lagrange-dirichlet. @fig:sosc-well cho thấy lý do trong trường hợp một bậc tự do: một chuyển động có năng lượng nhỏ bị giữ trong giếng.

::: figure fig:sosc-well {fig=c8-sosc-well width=0.95}
Hệ $q'' = -U'(q)$ với $U = \frac12q^2 - \frac13q^3$. (a) Thế năng có một cực tiểu ngặt tại $0$ và một cực đại tại $1$ với độ cao $\frac16$. (b) Các đường mức của $E = \frac12v^2 + U$ với $E = 0.02$, $0.07$ và $0.13$ chứa các đường cong kín quanh $(0, 0)$ (nét liền). Đường mức $\frac16$ (nét đứt) đi qua $(1, 0)$. Mọi chuyển động có $E > \frac16$ đều thoát ra.
:::

Ma trận Hesse của $U$ cho một phép thử nhanh. Nếu ma trận các đạo hàm bậc hai của $U$ tại điểm tới hạn $p$ xác định dương, thì $U$ có một cực tiểu địa phương ngặt ở đó (@thm:second-derivative-test-rn), và $p$ ổn định. Với con lắc kép có cả hai thanh hướng xuống, ma trận này là ma trận chéo với các phần tử $2$ và $1$. Vậy vị trí cân bằng này ổn định.

## Một cực đại là không ổn định

::: proposition prop:sosc-maximum-unstable (Tính không ổn định tại một cực đại) {lean="none: math3-lean chứng minh điều này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Cho $p$ là một điểm tới hạn của $U$ mà ma trận các đạo hàm bậc hai trong một bản đồ xác định âm. Khi đó $p$ là một vị trí cân bằng không ổn định.
:::

::: proof
Lấy một bản đồ với $q(p) = 0$, và cho $U_0$ là ma trận các đạo hàm bậc hai của $U$ tại $0$. Ta dùng định lý Chetaev (@thm:lyap-chetaev) với hàm
$$ V(q, v) = \sum_i q^i p_i , \qquad p_i = \frac{\partial L}{\partial v^i} = \sum_j g_{ij}(q)v^j . $$
Dọc theo một chuyển động $p_i' = \partial L/\partial q^i$, nên
$$ \dot{V} = \sum_i v^i p_i + \sum_i q^i\frac{\partial L}{\partial q^i} = 2T(q, v) + \tfrac12\sum_{i,j,k} q^i\frac{\partial g_{jk}}{\partial q^i}v^j v^k - \sum_i q^i\frac{\partial U}{\partial q^i} . $$
Gần $0$ có các hằng số $c, C > 0$ với $2T \ge c\lVert v\rVert^2$, và số hạng thứ hai ít nhất bằng $-C\lVert q\rVert\lVert v\rVert^2$. Số hạng thứ ba là $-q \cdot U_0q$ cộng với một sai số là $o(\lVert q\rVert^2)$. Vì $-U_0$ xác định dương, nó ít nhất bằng $c'\lVert q\rVert^2$ gần $0$ với một $c' > 0$ nào đó. Vậy có một hình cầu $B_r$ quanh $(0, 0)$, với bao đóng nằm trong miền xác định của bản đồ, sao cho $\dot{V} > 0$ trên $B_r$ trừ tại tâm.

Cho $G$ là tập các điểm của $B_r$ với $V > 0$. Nó mở. Với $s > 0$ nhỏ và $x \ne 0$ bất kỳ, điểm $(sx, sx)$ nằm trong $G$, vì $V(sx, sx) = s^2\sum g_{ij}(sx)x^i x^j > 0$. Vậy mỗi hình cầu quanh $(0, 0)$ đều cắt $G$. Trên $G$ cả $V$ và $\dot{V}$ đều dương, và tại các điểm biên của $G$ trong $B_r$ ta có $V = 0$ do tính liên tục. Vậy $(0, 0)$ không ổn định.
:::

Con lắc kép với cả hai thanh hướng lên là không ổn định theo mệnh đề này. Tại hai vị trí cân bằng còn lại của nó, ma trận Hesse có một phần tử dương và một phần tử âm, và không kết quả nào áp dụng được. Mục 4.3 trở lại với chúng.

::: pitfall pit:sosc-converse (Điều mà định lý không nói)
Cực tiểu phải là ngặt. Với $Q = \mathbb{R}$, $L = \frac12v^2$ và $U = 0$, mọi điểm đều là cực tiểu địa phương. Nhưng các chuyển động là $q = a + bt$, và với $b \ne 0$ chúng rời mọi lân cận bị chặn. Vậy không điểm nào ổn định.

Mệnh đề đảo là sai. Cho $U(q) = e^{-1/q^2}\cos(1/q)$ với $q \ne 0$ và $U(0) = 0$. Hàm này trơn, và nó nhận các giá trị âm ở gần $0$ tùy ý, nên $0$ không là một cực tiểu địa phương. Tuy vậy $0$ vẫn ổn định. Tại các điểm $\pm a$ với $a = 1/(2\pi k)$, $k \ge 1$, thế năng có giá trị $h = e^{-1/a^2}$, và $\lvert U\rvert \le h$ ở giữa chúng. Một chuyển động xuất phát ở giữa chúng với năng lượng nhỏ hơn $h$ không bao giờ đến $\pm a$, và $\frac12v^2 = E - U(q) < 2h$. Khi $k$ tăng, cả $a$ và $h$ đều tiến đến $0$.
:::

::: check chk:sosc-opening
1. Tìm các vị trí cân bằng của $L = \frac12v^2 - \frac14(q^2 - 1)^2$ trên $\mathbb{R}$, và quyết định tính ổn định của mỗi vị trí.
2. Một quả bóng nằm yên trên một cái bàn nằm ngang. Thế năng của nó có một cực tiểu ở đó. Vị trí cân bằng này có ổn định theo nghĩa của @def:lyap-stable không?
3. Trong chứng minh của @prop:sosc-maximum-unstable, tính $V$ và $\dot{V}$ cho con lắc $L = \frac12v^2 - \cos q$ tại điểm cao nhất $q = 0$ của nó.
:::
