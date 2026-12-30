---
title: Khai thác
source: content/C23-mathematical-biology/01-single-population/03-popu-harvest.md
source_hash: "58930e18"
translator: agent
reviewed_by: ""
---

Một đàn cá tăng theo luật logistic với $r = 0.4$ mỗi năm và $K = 1000$ tấn. Đội tàu muốn mỗi năm có một sản lượng cố định. Đánh bắt 100 tấn mỗi năm có vẻ an toàn, vì đàn cá có thể bù lại. Đánh bắt 105 tấn có an toàn không? Và nên cố định sản lượng, hay cố định cường độ làm việc của đội tàu?

## Hạn ngạch cố định

Một hạn ngạch lấy đi $H$ tấn mỗi năm, bất kể cỡ của đàn cá:
$$ x' = r x \Big( 1 - \frac{x}{K} \Big) - H , \qquad H \ge 0 . $$ {#eq:popu-quota}
Lượng tăng $rx(1 - x/K)$ của đàn cá lớn nhất tại $x = K/2$, ở đó nó bằng $rK/4$. Sự tăng trưởng không bù được hạn ngạch nào lớn hơn $rK/4$.

::: definition def:popu-msy (Sản lượng bền vững tối đa) {lean="none: một định nghĩa của mô hình, không có mệnh đề nào để kiểm tra"}
Với một đàn có lượng tăng $x \, g(x)$, một sản lượng $Y$ là bền vững nếu có một cỡ $x^* > 0$ với $x^* g(x^*) = Y$, sao cho việc đánh bắt $Y$ giữ cỡ $x^*$ cố định. **Sản lượng bền vững tối đa** là số lớn nhất trong các sản lượng này, $\max_{x > 0} x \, g(x)$. Với luật logistic nó bằng $rK/4$, tại cỡ $K/2$.
:::

Một điểm cân bằng là nửa ổn định nếu nó hút các nghiệm ở một phía và đẩy các nghiệm ở phía kia.

::: proposition prop:popu-quota (Hạn ngạch vượt sản lượng tối đa làm cạn đàn cá) {lean="none: chứng minh tích phân phương trình bằng một hàm arctan; Mathlib có đạo hàm của arctan, nhưng chưa có phép so sánh nghiệm phương trình vi phân ở dạng này"}
Cho $r, K > 0$, đặt $a = r/K$ và $\delta = H - rK/4$, và cho $x$ là nghiệm của @eq:popu-quota với $x(0) = x_0 > 0$.

1. Nếu $\delta < 0$, phương trình có các điểm cân bằng $x_\pm = K/2 \pm \sqrt{-\delta/a}$. Mọi nghiệm với $x_0 > x_-$ tiến tới $x_+$, nghiệm với $x_0 = x_-$ đứng yên ở đó, và mọi nghiệm với $x_0 < x_-$ chạm $0$ sau thời gian hữu hạn.
2. Nếu $\delta = 0$, điểm cân bằng $K/2$ là nửa ổn định. Các nghiệm với $x_0 \ge K/2$ tiến tới $K/2$, còn một nghiệm với $x_0 < K/2$ chạm $0$ tại thời điểm $2 x_0 / (r (K/2 - x_0))$.
3. Nếu $\delta > 0$, mọi nghiệm chạm $0$ trước thời điểm $\pi / \sqrt{a \delta}$, bất kể $x_0$ là gì.
:::

::: proof
Đặt $z = x - K/2$. Phép tách bình phương biến @eq:popu-quota thành
$$ z' = -a z^2 - \delta . $$ {#eq:popu-quota-square}
Vế phải $f$ là một đa thức, nên nghiệm tồn tại và duy nhất chừng nào nó còn bị chặn (@thm:exu-blowup).

1. Ở đây $f(z) = a(z_+^2 - z^2)$ với $z_+ = \sqrt{-\delta/a}$, nên $f > 0$ trên $(-z_+, z_+)$ và $f < 0$ ở ngoài. Với $x_- < x_0 < x_+$, phần 3 của @thm:foe-phase-line cho $x \to x_+$. Với $x_0 > x_+$, đoạn cuối trong chứng minh của @thm:popu-carrying-capacity cho $x \to x_+$. Với $x_0 < x_-$, hàm $f$ tăng trên $(-\infty, 0]$, nên $f(z) \le f(z_0) < 0$ với mọi $z \le z_0$. Chừng nào $x \le x_0$, nó giảm với tốc độ ít nhất $-f(z_0)$, nên nó chạm $0$ trước thời điểm $x_0/(-f(z_0))$.

2. Ở đây $z' = -a z^2$, với nghiệm $z(t) = z_0/(1 + a z_0 t)$. Nếu $z_0 \ge 0$ thì $z(t) \to 0$, nên $x \to K/2$. Nếu $z_0 < 0$ thì $z$ giảm, và $z(t) = -K/2$ khi $1 + a z_0 t = -2 z_0/K$. Điều này cho $t = -(K + 2 z_0)/(a K z_0) = 2 x_0/(r (K/2 - x_0))$.

3. Đặt $w = \arctan \big( z \sqrt{a/\delta} \big)$. Theo quy tắc dây chuyền và @eq:popu-quota-square,
$$ w' = \frac{\sqrt{a/\delta} \, z'}{1 + a z^2/\delta} = \frac{-\sqrt{a/\delta} \, (a z^2 + \delta)}{(\delta + a z^2)/\delta} = -\sqrt{a \delta} . $$
Vậy $w$ giảm với tốc độ không đổi $\sqrt{a \delta}$, và $x$ giảm cùng với nó. Đàn cá cạn khi $z = -K/2$, và điều này xảy ra tại thời điểm
$$ T = \frac{\arctan \big( z_0 \sqrt{a/\delta} \big) + \arctan \big( \tfrac{K}{2} \sqrt{a/\delta} \big)}{\sqrt{a \delta}} . $$ {#eq:popu-collapse-time}
Mỗi giá trị arctan nhỏ hơn $\pi/2$, nên $T < \pi/\sqrt{a \delta}$. Nghiệm bị chặn trên $[0, T]$, vì $w$ nằm trong $(-\pi/2, \pi/2)$ ở đó.
:::

::: example ex:popu-fishery (Hạn ngạch 100 và 105 tấn)
Với đàn cá ở phần mở đầu, $rK/4 = 100$ và $a = 0.0004$. Với $H = 100$ và $x_0 = 1000$ ta có $z = 500/(1 + 0.2 t)$, nên sau 10 năm đàn cá còn $500 + 500/3 = 666.67$ tấn, và nó tiến tới 500. Sau một năm xấu chỉ để lại 400 tấn, phần 2 cho biết đàn cá cạn tại $t = 800/40 = 20$ năm.

Với $H = 105$ ta có $\delta = 5$ và $\sqrt{a\delta} = 0.04472$. Từ $x_0 = 1000$, @eq:popu-collapse-time cho $T = 2 \arctan(4.472)/0.04472 = 60.41$ năm, và cận của phần 3 là $70.25$ năm. Đánh bắt nhiều hơn sản lượng tối đa 5 phần trăm làm cạn một đàn cá đầy đủ trong sáu mươi năm. Hàm `CollapseTime` trong phần ví dụ tính $T$, và một nghiệm Runge-Kutta của @eq:popu-quota khớp với nó tới $0.01$ năm.
:::

::: pitfall pit:popu-msy-quota (Sản lượng tối đa không phải là một hạn ngạch an toàn)
Tại $H = rK/4$ đàn cá có một điểm cân bằng, nên hạn ngạch trông có vẻ bền vững. Nhưng giả thiết $\delta < 0$ của phần 1 không đúng, và điểm cân bằng $K/2$ chỉ nửa ổn định. Chỉ một năm xấu đưa đàn cá xuống dưới $K/2$ là dẫn tới sụp đổ sau thời gian hữu hạn, như trường hợp bắt đầu từ 400 tấn cho thấy. Một hạn ngạch phải thấp hơn sản lượng tối đa, với một khoảng dự phòng đủ cho các năm xấu.
:::

## Cường độ khai thác cố định

Một đội tàu làm việc với cường độ cố định $E$ đánh bắt một tỉ lệ cố định của đàn cá, $E x$ tấn mỗi năm:
$$ x' = r x \Big( 1 - \frac{x}{K} \Big) - E x . $$ {#eq:popu-effort}
*Thời gian trở về* của một điểm cân bằng $x^*$ của $x' = f(x)$ với $f'(x^*) < 0$ là $-1/f'(x^*)$. Gần $x^*$, khoảng cách tới $x^*$ giảm $e$ lần sau khoảng một thời gian trở về.

::: proposition prop:popu-effort (Cường độ cố định) {lean="none: suy ra từ định lý về sức chứa, chưa có trong Mathlib"}
Cho $0 < E < r$. Mọi nghiệm của @eq:popu-effort với $x_0 > 0$ tiến tới $x_E = K(1 - E/r)$, với sản lượng $Y(E) = E x_E$ và thời gian trở về $1/(r - E)$. Sản lượng lớn nhất tại $E = r/2$, ở đó $x_E = K/2$, $Y = rK/4$ và thời gian trở về là $2/r$. Nếu $E \ge r$, mọi nghiệm tiến tới $0$.
:::

::: proof
Phương trình là @eq:popu-growth-law với $g(x) = r - E - rx/K$. Với $E < r$, luật này giảm ngặt với không điểm $x_E > 0$, nên @thm:popu-carrying-capacity cho $x \to x_E$. Với $f(x) = x g(x)$, ta có $f'(x_E) = g(x_E) + x_E g'(x_E) = -r x_E/K = -(r - E)$. Sản lượng $Y(E) = EK(1 - E/r)$ là một parabol theo $E$ với đỉnh tại $E = r/2$. Nếu $E \ge r$ thì $f < 0$ trên $(0, \infty)$, nên $x$ giảm. Giới hạn của nó là một không điểm của $f$ trong $[0, x_0]$ theo lập luận trong chứng minh của @thm:popu-carrying-capacity, và không điểm duy nhất ở đó là $0$.
:::

Với $E = 0.2$, đội tàu đánh bắt 100 tấn mỗi năm tại cỡ 500, giống như hạn ngạch (@fig:popu-harvest). Sự khác biệt hiện ra sau một năm xấu. Với cường độ cố định, một đàn cá 400 tấn trở về phía 500, và khoảng cách giảm $e$ lần sau khoảng $2/r = 5$ năm. Với hạn ngạch 100 tấn, cũng đàn cá đó biến mất sau 20 năm.

::: figure fig:popu-harvest {fig=c23-popu-harvest width=0.8}
Lượng tăng $rx(1 - x/K)$ của một đàn cá với $r = 0.4$ và $K = 1000$, so với hai hạn ngạch và một cường độ khai thác. Đường thẳng $H = 100$ tiếp xúc với parabol tại đỉnh $x = 500$. Đường thẳng $H = 105$ không gặp parabol, nên đàn cá giảm ở mọi cỡ. Đường thẳng $Ex$ với $E = 0.2$ cắt parabol tại $x = 500$, ở đó sản lượng lại là $100$.
:::

::: check chk:popu-harvest
1. Với $r = 0.4$, $K = 1000$ và $H = 64$, hãy tìm hai điểm cân bằng của @eq:popu-quota và nói điểm nào hút.
2. Với $E = 0.1$, hãy tìm cỡ, sản lượng và thời gian trở về của đàn cá ở phần mở đầu.
3. Chứng tỏ rằng thời gian trong phần 2 của @prop:popu-quota tiến tới $\infty$ khi $x_0 \to K/2$ từ phía dưới.
:::
