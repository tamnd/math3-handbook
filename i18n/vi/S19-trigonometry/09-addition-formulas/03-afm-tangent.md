---
title: "Tang của một tổng và góc giữa hai đường thẳng"
source: content/S19-trigonometry/09-addition-formulas/03-afm-tangent.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Ở Chương 2, một phép dựng hình cho $\tan 15^\circ = 2 - \sqrt3$. Liệu ta có thể có số này bằng một phép tính không? Ta cần một quy tắc cho tang của một hiệu. Nó đến từ các công thức của sin và côsin, vì $\tan x = \frac{\sin x}{\cos x}$.

## Công thức

::: theorem thm:afm-tangent (Tang của một tổng và của một hiệu)
Cho $a$ và $b$ là các góc sao cho $\tan a$, $\tan b$ và $\tan(a + b)$ tồn tại. Khi đó $1 - \tan a \tan b \ne 0$ và
$$ \tan(a + b) = \frac{\tan a + \tan b}{1 - \tan a \tan b} . $$ {#eq:afm-tan-sum}
Nếu $\tan a$, $\tan b$ và $\tan(a - b)$ tồn tại, thì $1 + \tan a \tan b \ne 0$ và
$$ \tan(a - b) = \frac{\tan a - \tan b}{1 + \tan a \tan b} . $$ {#eq:afm-tan-difference}
:::

::: proof
Các giá trị tang tồn tại, nên $\cos a \ne 0$, $\cos b \ne 0$ và $\cos(a + b) \ne 0$. Theo @thm:afm-addition,
$$ \tan(a + b) = \frac{\sin a \cos b + \cos a \sin b}{\cos a \cos b - \sin a \sin b} . $$
Chia tử số và mẫu số cho $\cos a \cos b$, là một số khác 0:
$$ \tan(a + b) = \frac{\frac{\sin a}{\cos a} + \frac{\sin b}{\cos b}}{1 - \frac{\sin a}{\cos a} \cdot \frac{\sin b}{\cos b}} = \frac{\tan a + \tan b}{1 - \tan a \tan b} . $$
Mẫu số mới là $\frac{\cos(a + b)}{\cos a \cos b}$, là một số khác 0. Công thức thứ hai là công thức thứ nhất khi thay $b$ bằng $-b$, vì $\tan(-b) = \frac{\sin(-b)}{\cos(-b)} = -\tan b$.
:::

::: example ex:afm-tan-15 (Lại là tang của $15^\circ$)
Với $\tan 45^\circ = 1$ và $\tan 30^\circ = \frac{1}{\sqrt3}$, @eq:afm-tan-difference cho
$$ \tan 15^\circ = \frac{1 - \frac{1}{\sqrt3}}{1 + \frac{1}{\sqrt3}} = \frac{\sqrt3 - 1}{\sqrt3 + 1} = \frac{(\sqrt3 - 1)^2}{3 - 1} = \frac{4 - 2\sqrt3}{2} = 2 - \sqrt3 . $$
Đây là giá trị ở Chương 2.
:::

Khi $\tan a \tan b = 1$, công thức có mẫu số bằng 0. Khi đó $\cos(a + b) = 0$, nên $\tan(a + b)$ không tồn tại. Chẳng hạn, $\tan 30^\circ \tan 60^\circ = \frac{1}{\sqrt3} \cdot \sqrt3 = 1$, và $30^\circ + 60^\circ = 90^\circ$.

## Góc giữa hai đường thẳng

Theo Chương 5, một đường thẳng tạo với chiều dương của trục $x$ góc $\theta$ có hệ số góc $m = \tan\theta$. Ta lấy $\theta$ nằm giữa $-90^\circ$ và $90^\circ$; một đường thẳng đứng không có hệ số góc. Hai đường thẳng không song song thì cắt nhau, và chúng tạo thành hai cặp góc. Hai góc cộng lại bằng $180^\circ$, nên một trong hai góc nhỏ hơn hoặc bằng $90^\circ$. Ta gọi góc này là **góc giữa hai đường thẳng**. @fig:afm-lines cho thấy một ví dụ.

::: figure fig:afm-lines {fig=s19-afm-lines width=0.75}
Đường thẳng $y = 3x$ tạo với trục $x$ góc $\theta_1$, và đường thẳng $y = \frac12 x$ tạo với trục $x$ góc $\theta_2$. Góc giữa hai đường thẳng là $\theta_1 - \theta_2 = 45^\circ$.
:::

::: proposition prop:afm-angle-lines (Góc giữa hai đường thẳng)
Cho hai đường thẳng có hệ số góc $m_1$ và $m_2$, với $m_1 m_2 \ne -1$ và $m_1 \ne m_2$. Khi đó góc $\varphi$ giữa chúng thỏa mãn
$$ \tan\varphi = \left| \frac{m_1 - m_2}{1 + m_1 m_2} \right| . $$ {#eq:afm-angle-lines}
:::

::: proof
Giả sử hai đường thẳng tạo với trục $x$ các góc $\theta_1$ và $\theta_2$, nên $m_1 = \tan\theta_1$ và $m_2 = \tan\theta_2$. Một phép tịnh tiến không làm thay đổi góc, nên ta có thể dời cả hai đường thẳng để chúng đi qua gốc tọa độ, như trong @fig:afm-lines. Góc từ đường thẳng thứ hai đến đường thẳng thứ nhất là $\theta_1 - \theta_2$, và theo @eq:afm-tan-difference
$$ \tan(\theta_1 - \theta_2) = \frac{m_1 - m_2}{1 + m_1 m_2} . $$
Góc $\theta_1 - \theta_2$ nằm giữa $-180^\circ$ và $180^\circ$. Các góc giữa hai đường thẳng là $|\theta_1 - \theta_2|$ và $180^\circ - |\theta_1 - \theta_2|$. Tang của chúng là $\pm\tan(\theta_1 - \theta_2)$, vì $\tan(-x) = -\tan x$ và $\tan(180^\circ - x) = -\tan x$. Góc $\varphi$ nhỏ hơn hoặc bằng $90^\circ$ có tang lớn hơn hoặc bằng 0. Vậy $\tan\varphi$ là giá trị tuyệt đối.
:::

::: example ex:afm-two-lines (Hai đường thẳng tạo góc $45^\circ$)
Các đường thẳng $y = 3x$ và $y = \frac12 x$ của @fig:afm-lines có $\tan\varphi = \left| \frac{3 - \frac12}{1 + \frac32} \right| = 1$. Vậy góc giữa chúng là $45^\circ$.
:::

Điều gì xảy ra khi $m_1 m_2 = -1$? Khi đó công thức có mẫu số bằng 0, và $\tan\varphi$ không tồn tại. Vậy $\varphi = 90^\circ$: hai đường thẳng vuông góc. Đây là quy tắc của S14 (@thm:ppl-perp), giờ với một chứng minh mới.

::: pitfall pit:afm-tan-sum (Tang của một tổng)
Quy tắc $\tan(a + b) = \tan a + \tan b$ là sai. Với $a = b = 30^\circ$, vế trái là $\tan 60^\circ = \sqrt3 \approx 1.73$, còn vế phải là $\frac{2}{\sqrt3} \approx 1.15$. Mẫu số $1 - \tan a \tan b$ là phần mà người ta hay quên.
:::

::: check chk:afm-tangent
1. Tìm chính xác $\tan 75^\circ$ từ $75^\circ = 45^\circ + 30^\circ$.
2. Cho $\tan a = 2$ và $\tan b = 3$. Tìm $\tan(a + b)$. Nếu $a$ và $b$ là góc nhọn, thì $a + b$ bằng bao nhiêu?
3. Tìm góc giữa hai đường thẳng $y = 2x + 1$ và $y = -3x + 4$.
:::
