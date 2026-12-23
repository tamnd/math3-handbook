---
title: Trường hướng và đường đẳng tà
source: content/N4-ordinary-differential-equations/01-first-order/02-foe-isoclines.md
source_hash: "6e2fbbf4"
translator: agent
reviewed_by: ""
---

[[direction-field|Trường hướng]] của $y' = f(t, y)$ vẽ tại mỗi điểm $(t, y)$ một đoạn thẳng ngắn có hệ số góc $f(t, y)$. Một nghiệm là một đường cong tiếp xúc với đoạn thẳng tại mỗi điểm của nó. Một chương trình vẽ trường trên một lưới điểm. Khi vẽ bằng tay, một cách tốt hơn là vẽ các đường cong mà trên đó hệ số góc không đổi.

::: definition def:foe-isocline (Đường đẳng tà)
Cho $f$ là một hàm trên một tập mở $U$ của mặt phẳng, và cho $c$ là một số thực. **Đường đẳng tà** có hệ số góc $c$ của phương trình $y' = f(t, y)$ là tập
$$ \{ (t, y) \in U : f(t, y) = c \} . $$
Đường đẳng tà có hệ số góc $0$ là [đường đẳng khuynh không]{.idx}.
:::

::: lean def:foe-isocline
:::

Trên một đường đẳng tà, mọi đoạn thẳng của trường đều song song, nên ta vẽ đường đẳng tà và vài đoạn song song trên nó. Một nghiệm cắt đường đẳng tà có hệ số góc $c$ với hệ số góc $c$. Tại một điểm của đường đẳng khuynh không, một nghiệm có tiếp tuyến nằm ngang. Ở mỗi phía của đường đẳng khuynh không, dấu của $f$ không đổi khi $f$ liên tục và phía đó liên thông, nên các nghiệm đi lên ở một phía và đi xuống ở phía kia.

::: example ex:foe-circles (Các đường đẳng tà là đường tròn)
Với $y' = t^2 + y^2$, đường đẳng tà có hệ số góc $c > 0$ là đường tròn bán kính $\sqrt{c}$ quanh gốc tọa độ, và đường đẳng khuynh không chỉ là gốc tọa độ. @fig:foe-isoclines cho thấy bốn đường tròn cùng các đoạn thẳng của chúng. Các hệ số góc dương trừ tại gốc tọa độ, nên mỗi nghiệm tăng. Gần gốc tọa độ một nghiệm thoải, và ở xa nó dốc. Nghiệm đi qua gốc tọa độ là hàm lẻ, vì trường không đổi dưới $(t, y) \mapsto (-t, -y)$. Nó rời khỏi hình ở cả hai đầu. Chương 3 chỉ ra rằng nó chỉ tồn tại trên một khoảng bị chặn.
:::

::: figure fig:foe-isoclines {fig=n4-foe-isoclines width=0.5}
Các đường đẳng tà $t^2 + y^2 = c$ của $y' = t^2 + y^2$ với $c = \tfrac14, 1, \tfrac94, 4$ (các đường tròn nét đứt), với các đoạn thẳng có hệ số góc $c$ trên mỗi đường. Nghiệm đi qua $(0, 0)$ thoải tại gốc tọa độ và trở nên dốc khi nó cắt các đường tròn lớn hơn.
:::

## Hàng rào

Các đường đẳng tà gợi ý nơi các nghiệm đi tới, và một phép so sánh đơn giản làm điều này chính xác. Một đường cong mà các nghiệm chỉ có thể cắt qua theo một chiều là một hàng rào.

::: proposition prop:foe-fences (Hàng rào)
Cho $f$ liên tục trên một tập mở $U$, cho $J = [t_0, t_1)$, và cho $\alpha \colon J \to \mathbb{R}$ khả vi với đồ thị nằm trong $U$. Cho $y$ là một nghiệm của $y' = f(t, y)$ trên $J$.

1. Nếu $\alpha'(t) < f(t, \alpha(t))$ với mọi $t \in J$ và $y(t_0) \ge \alpha(t_0)$ thì $y(t) > \alpha(t)$ với mọi $t \in (t_0, t_1)$.
2. Nếu $\alpha'(t) > f(t, \alpha(t))$ với mọi $t \in J$ và $y(t_0) \le \alpha(t_0)$ thì $y(t) < \alpha(t)$ với mọi $t \in (t_0, t_1)$.
:::

Trong trường hợp thứ nhất, $\alpha$ là một [hàng rào dưới]{.idx}, và trong trường hợp thứ hai, nó là một [hàng rào trên]{.idx}.

::: proof
Ta chứng minh khẳng định thứ nhất. Khẳng định thứ hai suy ra từ khẳng định thứ nhất áp dụng cho $-y$ và $-\alpha$, chúng giải $y' = -f(t, -y)$ và thỏa mãn bất đẳng thức đảo chiều. Đặt $d = y - \alpha$, một hàm khả vi với $d(t_0) \ge 0$. Tại mỗi điểm $s$ với $d(s) = 0$, ta có $y(s) = \alpha(s)$, nên
$$ d'(s) = f(s, \alpha(s)) - \alpha'(s) > 0 . $$
Nếu $d(t_0) = 0$, điều này cho $d > 0$ trên một khoảng $(t_0, t_0 + \delta)$. Nếu $d(t_0) > 0$, điều đó cũng đúng theo tính liên tục. Giả sử $d$ có một không điểm trong $(t_0, t_1)$, và cho $s$ là không điểm nhỏ nhất sau $t_0 + \delta/2$. Nó tồn tại, vì tập không điểm của $d$ là đóng. Khi đó $d > 0$ trên $(t_0, s)$ và $d(s) = 0$, nên $d'(s) = \lim_{h \to 0^+} (d(s) - d(s - h))/h \le 0$. Điều này mâu thuẫn với $d'(s) > 0$.
:::

Chứng minh không cần điều kiện Lipschitz, vì các bất đẳng thức là ngặt. Một vùng nằm giữa một hàng rào dưới ở bên dưới và một hàng rào trên ở bên trên là một [phễu]{.idx}: một nghiệm đi vào nó thì ở lại trong nó. Một vùng nằm giữa một hàng rào trên ở bên dưới và một hàng rào dưới ở bên trên là một [phản phễu]{.idx}: các nghiệm rời khỏi nó qua cả hai hàng rào. Các tên này là của cuốn sách của Hubbard và West [@hubbard1991].

## Ví dụ xuyên suốt

Ta áp dụng các hàng rào cho phương trình của @fig:foe-opening,
$$ y' = y^2 - t . $$ {#eq:foe-running}
Đường đẳng tà có hệ số góc $c$ của nó là parabol $t = y^2 - c$. Đường đẳng khuynh không $t = y^2$ có hai nửa, $y = \sqrt{t}$ và $y = -\sqrt{t}$. Giữa chúng $f < 0$ và các nghiệm đi xuống. Bên ngoài chúng $f > 0$ và các nghiệm đi lên.

::: example ex:foe-funnel (Một phễu dọc theo nửa dưới)
Cho $\alpha(t) = -\sqrt{t}$ và $\beta(t) = -\sqrt{t - 1}$ với $t > \tfrac54$. Khi đó $\alpha < \beta$, và
$$ \alpha'(t) = -\frac{1}{2\sqrt{t}} < 0 = f(t, \alpha(t)) , \qquad \beta'(t) = -\frac{1}{2\sqrt{t - 1}} > -1 = f(t, \beta(t)) , $$
trong đó bất đẳng thức cuối là $\sqrt{t - 1} > \tfrac12$. Vậy $\alpha$ là một hàng rào dưới và $\beta$ là một hàng rào trên, và theo @prop:foe-fences, một nghiệm với $\alpha(t_0) \le y(t_0) \le \beta(t_0)$ tại một $t_0 > \tfrac54$ nào đó nằm giữa chúng với mọi $t$ về sau mà tại đó nó tồn tại. Độ rộng của phễu là
$$ \sqrt{t} - \sqrt{t - 1} = \frac{1}{\sqrt{t} + \sqrt{t - 1}} \to 0 , $$
nên mỗi nghiệm trong phễu thỏa mãn $y(t) + \sqrt{t} \to 0$. Các nghiệm với $y(0) = -2, -1, 0, \tfrac12$ trong @fig:foe-opening đều đi vào phễu này.
:::

::: example ex:foe-antifunnel (Một phản phễu dọc theo nửa trên)
Cho $\alpha(t) = \sqrt{t}$ và $\beta(t) = \sqrt{t + 1}$ với $t \ge 0$. Bây giờ $\alpha'(t) = 1/(2\sqrt{t}) > 0 = f(t, \alpha(t))$ với $t > 0$, và $\beta'(t) = 1/(2\sqrt{t + 1}) < 1 = f(t, \beta(t))$. Vậy $\alpha$ là một hàng rào trên ở bên dưới và $\beta$ là một hàng rào dưới ở bên trên, và vùng giữa chúng là một phản phễu. Ta chỉ ra rằng có đúng một nghiệm ở lại trong nó với mọi $t \ge 0$.

Tính duy nhất. Cho $y_1 > y_2$ là hai nghiệm ở lại trong nó, và đặt $d = y_1 - y_2 > 0$. Khi đó $d' = y_1^2 - y_2^2 = (y_1 + y_2) d \ge 2 \sqrt{t} \, d \ge 2d$ với $t \ge 1$, nên $d(t) \ge d(1) e^{2(t - 1)}$ tăng không bị chặn. Nhưng $d(t) \le \beta(t) - \alpha(t) \to 0$, mâu thuẫn.

Sự tồn tại. Cho $A$ là tập các $y_0 \in [0, 1]$ mà nghiệm của nó rời phản phễu qua $\alpha$, và $B$ là tập các giá trị mà nghiệm của nó rời qua $\beta$. Một nghiệm rời đi thì cắt hàng rào với một hiệu hệ số góc khác không, nên một nghiệm ở gần cũng rời đi qua cùng hàng rào đó. Cùng với sự phụ thuộc liên tục của nghiệm vào $y_0$ (@thm:cmap-dependence, áp dụng trên một vùng bị chặn mà trên đó $f$ Lipschitz), điều này chỉ ra rằng $A$ và $B$ mở trong $[0, 1]$. Chúng rời nhau, $0 \in A$ và $1 \in B$. Khoảng $[0, 1]$ liên thông, nên có một $y_0$ không nằm trong tập nào, và nghiệm của nó ở lại trong phản phễu.
:::

Một chương trình tìm giá trị này bằng phương pháp chia đôi: $y_0 = 0.7290$, điểm bắt đầu của đường cong màu nhấn trong @fig:foe-opening. Các nghiệm nằm trên nó rời đi qua $\beta$, và Chương 3 chỉ ra rằng chúng đi ra vô cực trong thời gian hữu hạn. @sec:foe-substitutions tìm giá trị chính xác $y_0 = -\mathrm{Ai}'(0)/\mathrm{Ai}(0)$, trong đó $\mathrm{Ai}$ là hàm Airy.

::: pitfall pit:foe-antifunnel-numerics (Một chương trình không thể đi theo một phản phễu)
Một nghiệm số của @eq:foe-running bắt đầu tại $y(0) = 0.7290$ đi theo nửa trên của parabol một lúc rồi rời khỏi nó. Sai số làm tròn là một thay đổi nhỏ của giá trị ban đầu, và trong phản phễu các nghiệm tách xa nhau như $e^{\frac43 t^{3/2}}$. Đây là lý do đường cong màu nhấn trong @fig:foe-opening dừng tại $t = 4.6$. Một phễu là trường hợp ngược lại: nó quên các sai số, và một chương trình đi theo nó mãi mãi.
:::

::: check chk:foe-isoclines
1. Mô tả các đường đẳng tà của $y' = y - t$ và tìm nghiệm là một đường thẳng.
2. Chứng tỏ rằng $y = t^2$ là một hàng rào trên của $y' = y - t^2$ trên $(0, \infty)$, và tìm một nghiệm có dạng $y = at^2 + bt + c$.
3. Ở phía nào của đường đẳng khuynh không của $y' = y^2 - t$ thì các nghiệm giảm?
:::
