---
title: "Thương"
source: content/S24-precalculus/02-new-from-old/02-nfo-quotients.md
source_hash: "236e75ee"
translator: agent
reviewed_by: ""
---

Chia một hàm số cho một hàm số khác tạo ra dáng điệu mới: đồ thị có thể bị đứt ra tại những chỗ mẫu số bằng 0. Mục này hỏi điều gì xảy ra ở đó.

## Những chỗ mẫu số bằng không

::: definition def:nfo-quotient (Thương)
**Thương của hai hàm số** $\frac{f}{g}$ là hàm số với
$$ \left(\frac{f}{g}\right)(x) = \frac{f(x)}{g(x)}. $$
Nó xác định tại những số $x$ thuộc tập xác định của $f$ và của $g$ và có $g(x) \neq 0$.
:::

Cho $a$ là một không điểm của $g$. Ở gần $a$, mẫu số $g(x)$ nhỏ. Thương làm gì ở đó phụ thuộc vào tử số.

1. Nếu $f(a) \neq 0$ thì tử số vẫn ở gần $f(a)$ trong khi mẫu số nhỏ dần. Thương lớn lên về độ lớn không bị chặn, và đồ thị có một [[vertical-asymptote|tiệm cận đứng]] $x = a$.
2. Nếu cũng có $f(a) = 0$ thì tử số và mẫu số cùng nhỏ dần, và thương có thể tiến gần một số. Khi đó đồ thị có một [[hole-of-graph|điểm bị khuyết]] tại $x = a$.

Với các đa thức, trường hợp thứ hai có thể giải quyết bằng định lý về nghiệm và nhân tử của S17.

::: proposition prop:nfo-hole (Giản ước một nhân tử chung)
Cho $p$ và $q$ là các đa thức với $p(a) = q(a) = 0$. Khi đó $p(x) = (x - a) p_1(x)$ và $q(x) = (x - a) q_1(x)$ với các đa thức $p_1$ và $q_1$ nào đó, và
$$ \frac{p(x)}{q(x)} = \frac{p_1(x)}{q_1(x)} \quad \text{với mọi } x \neq a \text{ mà } q_1(x) \neq 0. $$
Nếu $q_1(a) \neq 0$ thì đồ thị của $\frac{p}{q}$ là đồ thị của $\frac{p_1}{q_1}$ bỏ đi đúng một điểm tại $x = a$.
:::

::: proof
Theo [[factor-theorem|định lý về nghiệm và nhân tử]], $x - a$ chia hết $p(x)$ và $q(x)$, và điều này cho ta $p_1$ và $q_1$. Với $x \neq a$, nhân tử $x - a$ khác 0, và ta giản ước nó. Hai hàm số bằng nhau tại mọi $x \neq a$, và chỉ có $\frac{p_1}{q_1}$ xác định tại $a$.
:::

::: example ex:nfo-hole (Một đường thẳng có điểm bị khuyết)
Thương $\frac{x^2 - 1}{x - 1}$ không xác định tại $x = 1$. Với $x \neq 1$,
$$ \frac{x^2 - 1}{x - 1} = \frac{(x - 1)(x + 1)}{x - 1} = x + 1. $$
Vậy đồ thị của nó là đường thẳng $y = x + 1$ thiếu điểm $(1, 2)$, như trong @fig:nfo-hole. Một bảng cho các giá trị ở gần 1: tại $x = 0.99$ thương bằng $1.99$, và tại $x = 1.001$ nó bằng $2.001$.
:::

::: figure fig:nfo-hole {fig=s24-nfo-hole width=0.7}
Đồ thị của $y = \frac{x^2 - 1}{x - 1}$ là đường thẳng $y = x + 1$ với một điểm bị khuyết tại $(1, 2)$, vẽ bằng một vòng tròn rỗng.
:::

::: example ex:nfo-hole-asymptote (Một điểm bị khuyết và một tiệm cận)
Cho $r(x) = \frac{x^2 - 4}{x^2 - x - 2}$. Mẫu số là $(x - 2)(x + 1)$, nên $r$ không xác định tại 2 và tại $-1$. Tử số là $(x - 2)(x + 2)$. Với $x \neq 2$, ta giản ước và được $\frac{x + 2}{x + 1}$. Tại $x = 2$ biểu thức này bằng $\frac{4}{3}$, nên đồ thị của $r$ có một điểm bị khuyết tại $(2, \frac{4}{3})$. Tại $x = -1$, tử số $x + 2$ bằng 1 chứ không bằng 0, nên đường thẳng $x = -1$ là một tiệm cận đứng.
:::

## Dấu của một thương

Một thương chỉ đổi dấu tại những chỗ tử số hoặc mẫu số của nó đổi dấu. Vì vậy một [[sign-chart|bảng xét dấu]] với các không điểm của cả hai cho ta dấu ở mọi nơi.

::: example ex:nfo-sign (Dấu của $\frac{x - 1}{x^2 - 4}$)
Cho $q(x) = \frac{x - 1}{x^2 - 4} = \frac{x - 1}{(x - 2)(x + 2)}$. Tử số bằng 0 tại 1, và mẫu số bằng 0 tại $-2$ và 2. Ba số này chia trục số thành bốn khoảng. Hãy đếm số nhân tử âm trong mỗi khoảng:
$$ \begin{array}{c|cccc} & x < -2 & -2 < x < 1 & 1 < x < 2 & x > 2 \\ \hline x - 1 & - & - & + & + \\ x + 2 & - & + & + & + \\ x - 2 & - & - & - & + \\ \hline q(x) & - & + & - & + \end{array} $$
Đồ thị trong @fig:nfo-quotient-sign theo đúng bảng này. Nó có các tiệm cận đứng tại $x = \pm 2$, một không điểm tại 1, và nó tiến gần trục $x$ ở xa, vì mẫu số có bậc cao hơn.
:::

::: figure fig:nfo-quotient-sign {fig=s24-nfo-quotient-sign width=0.85}
Đồ thị của $y = \frac{x - 1}{x^2 - 4}$ với các tiệm cận đứng $x = -2$ và $x = 2$ (nét đứt) và không điểm tại $x = 1$. Các dấu bên dưới trục lấy từ bảng xét dấu của ba nhân tử.
:::

Hàm tang cũng là một thương: $\tan x = \frac{\sin x}{\cos x}$. Mẫu số của nó bằng 0 tại các bội lẻ của $\frac{\pi}{2}$, và ở đó tử số bằng $\pm 1$. Vậy đồ thị của $\tan x$ có một tiệm cận đứng tại mỗi số này, như S19 đã chỉ ra.

## Thương $\frac{\sin x}{x}$

Tại $x = 0$, tử số và mẫu số của $\frac{\sin x}{x}$ đều bằng 0. Định lý về nghiệm và nhân tử không áp dụng được, vì $\sin x$ không phải là đa thức. Vậy điều gì xảy ra ở gần 0? Một bảng, tính theo radian, gợi ý câu trả lời:
$$ \begin{array}{c|ccccc} x & 1 & 0.5 & 0.1 & 0.01 & 0.001 \\ \hline \frac{\sin x}{x} & 0.8415 & 0.9589 & 0.99833 & 0.9999833 & 0.999999833 \end{array} $$
Các giá trị tiến gần 1. Hàm số là hàm chẵn, nên điều tương tự cũng đúng với $x$ âm. Đây là [[small-angle-approximation|xấp xỉ góc nhỏ]] $\sin x \approx x$ của S19. Đường tròn đơn vị chứng minh điều này.

::: theorem thm:nfo-sinc (Kẹp $\frac{\sin x}{x}$)
Với $0 < |x| < \frac{\pi}{2}$,
$$ \cos x < \frac{\sin x}{x} < 1. $$
:::

::: proof
Cả hai vế đều là hàm chẵn của $x$, nên cho $0 < x < \frac{\pi}{2}$. Vẽ đường tròn đơn vị với tâm $O$, điểm $A = (1, 0)$, điểm $P = (\cos x, \sin x)$ ứng với góc $x$, và điểm $T = (1, \tan x)$ là giao điểm của đường thẳng $OP$ với đường thẳng đứng đi qua $A$. Tam giác $OAP$ nằm bên trong hình quạt $OAP$, và hình quạt nằm bên trong tam giác $OAT$. Ba diện tích lần lượt là $\frac{1}{2} \sin x$, $\frac{1}{2} x$ và $\frac{1}{2} \tan x$, vì một hình quạt có góc $x$ trong đường tròn bán kính 1 có diện tích $\frac{x}{2}$. Vậy
$$ \sin x < x < \frac{\sin x}{\cos x}. $$
Bất đẳng thức thứ nhất cho $\frac{\sin x}{x} < 1$. Nhân bất đẳng thức thứ hai với số dương $\frac{\cos x}{x}$ để được $\cos x < \frac{\sin x}{x}$.
:::

Khi $x$ tiến gần 0, $\cos x$ tiến gần 1, và $\frac{\sin x}{x}$ bị kẹp giữa $\cos x$ và 1. Vậy $\frac{\sin x}{x}$ cũng tiến gần 1. Theo ngôn ngữ của sách này, đồ thị của $\frac{\sin x}{x}$ có một điểm bị khuyết tại $(0, 1)$. Cuốn N1 *Giải tích* cho cụm từ “tiến gần” một ý nghĩa chính xác. @fig:nfo-sinc vẽ toàn bộ đồ thị: ở xa 0, nó là một sóng nằm bên trong đường bao $y = \pm \frac{1}{x}$, theo @prop:nfo-envelope.

::: figure fig:nfo-sinc {fig=s24-nfo-sinc width=0.9}
Đồ thị của $y = \frac{\sin x}{x}$ với $-4\pi \le x \le 4\pi$, có một điểm bị khuyết tại $(0, 1)$. Ở xa 0, nó nằm bên trong đường bao $y = \pm \frac{1}{|x|}$ (nét đứt), và các không điểm của nó là các bội khác không của $\pi$.
:::

::: pitfall pit:nfo-cancel-sin (Giản ước nhân tử, không giản ước chữ cái)
Trong $\frac{\sin x}{x}$, chữ $x$ không phải là một nhân tử của $\sin x$, nên việc “giản ước $x$” để được $\sin$ là vô nghĩa. Chỉ giản ước một nhân tử chung, như trong @prop:nfo-hole.
:::

::: check chk:nfo-quotients
1. Tìm tập xác định của $\frac{x + 3}{x^2 - 9}$. Đồ thị của nó có điểm bị khuyết ở đâu, và có tiệm cận đứng ở đâu?
2. $\frac{x(x - 3)}{x + 1}$ âm ở đâu?
3. Dùng phương pháp lập bảng với $x = 0.1$ và $x = 0.01$ để đoán xem $\frac{1 - \cos x}{x^2}$ tiến gần giá trị nào ở gần 0.
4. Vì sao $\frac{\sin x}{x}$ là một hàm số chẵn?
:::
