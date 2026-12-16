---
title: "Đồ thị của tang"
source: content/S19-trigonometry/07-waves/04-wav-tangent.md
source_hash: "b35083ad"
translator: agent
reviewed_by: ""
---

Tang $\tan x = \frac{\sin x}{\cos x}$ không xác định tại những chỗ $\cos x = 0$, tức là tại $x = \frac{\pi}{2} + k\pi$. Gần các điểm này, côsin nhỏ và tang lớn. Trong mục này, ta vẽ đồ thị và chứng minh rằng nó có các tiệm cận đứng, theo định nghĩa của S17.

## Chu kỳ, nghiệm và tính đối xứng

::: proposition prop:wav-tan-period (Tang có chu kỳ $\pi$)
Tang là một hàm số lẻ tuần hoàn với chu kỳ $\pi$. Nó bằng 0 tại đúng các điểm $x = k\pi$ với $k$ là số nguyên.
:::

::: proof
Tập xác định của tang là tập hợp mọi $x \ne \frac{\pi}{2} + k\pi$. Nếu $x$ thuộc tập xác định thì $x + \pi$ và $x - \pi$ cũng vậy. Theo @prop:rad-repeat, $\tan(x + \pi) = \tan x$. Vậy $\pi$ là một chu kỳ. Cho $0 < p < \pi$. Khi đó 0 thuộc tập xác định, và $\tan(0 + p)$ hoặc không xác định, hoặc bằng $\frac{\sin p}{\cos p}$ với $\sin p > 0$. Trong cả hai trường hợp, nó không bằng $\tan 0 = 0$. Vậy không có số nào trong $(0, \pi)$ là chu kỳ, và $\pi$ là chu kỳ nhỏ nhất.

Tang là hàm số lẻ, vì theo @prop:rad-symmetry, $\tan(-x) = \frac{-\sin x}{\cos x} = -\tan x$. Cuối cùng, $\tan x = 0$ đúng khi $\sin x = 0$, tức là tại $x = k\pi$ theo @prop:wav-zeros.
:::

Vậy tang lặp lại nhanh gấp đôi sin. Để vẽ đồ thị của nó, chỉ cần biết nó trên một khoảng có độ dài $\pi$. Ta chọn khoảng $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, nằm giữa hai điểm mà tại đó nó không xác định.

## Một nhánh

::: theorem thm:wav-tangent (Tang trên một chu kỳ)
(a) Nếu $-\frac{\pi}{2} < a < b < \frac{\pi}{2}$ thì $\tan a < \tan b$.

(b) Với mọi số thực $m$, có đúng một $t$ với $-\frac{\pi}{2} < t < \frac{\pi}{2}$ và $\tan t = m$.
:::

::: proof
(a) Nếu $0 < a < b$ thì cả hai đều là góc nhọn, và @prop:rtt-increasing cho $\tan a < \tan b$. Nếu $a = 0$ thì $\tan b > 0 = \tan a$, vì $\sin b > 0$ và $\cos b > 0$. Với $a < b \le 0$, hãy dùng tính lẻ, như trong chứng minh của @prop:wav-increasing. Nếu $a < 0 < b$ thì $\tan a < 0 < \tan b$.

(b) Đặt $r = \sqrt{1 + m^2}$ và $Q = \left(\frac{1}{r}, \frac{m}{r}\right)$. Theo công thức khoảng cách, $OQ = \frac{\sqrt{1 + m^2}}{r} = 1$. Vậy $Q$ nằm trên đường tròn đơn vị, và tọa độ thứ nhất của nó dương. Như trong chứng minh của @prop:wav-range, $Q = P(t)$ với một số $t$ thỏa mãn $-\frac{\pi}{2} < t < \frac{\pi}{2}$. Khi đó $\tan t = \frac{m/r}{1/r} = m$. Theo (a), hai số khác nhau trong khoảng này có tang khác nhau, nên $t$ là duy nhất.
:::

Phần (b) cũng suy ra từ @prop:uci-slope: đường thẳng $y = mx$ qua gốc tọa độ có một góc nghiêng $t$ nào đó nằm giữa $-\frac{\pi}{2}$ và $\frac{\pi}{2}$, và hệ số góc $m$ của nó là $\tan t$. Vậy các giá trị của tang lấp đầy cả trục số, khác với các giá trị của sin và côsin.

Theo độ, phần (a) nói rằng tang tăng trên $(-90^\circ, 90^\circ)$. Ở Chương 9, điều này cho phép ta so sánh hai góc thuộc khoảng này qua tang của chúng.

## Các tiệm cận

::: theorem thm:wav-asymptote (Các tiệm cận của tang)
Với mọi số nguyên $k$, đường thẳng $x = \frac{\pi}{2} + k\pi$ là một tiệm cận đứng của đồ thị của $y = \tan x$.
:::

::: proof
Theo @prop:wav-tan-period, chỉ cần chứng minh cho $k = 0$, tại $a = \frac{\pi}{2}$. Tang xác định tại mọi $x$ với $0 < |x - a| < \pi$. Cho $0 < |x - a| < \frac{\pi}{3}$. Khi đó $\frac{\pi}{6} < x < \frac{5\pi}{6}$.

Thứ nhất, $\sin x > \frac12$. Với $\frac{\pi}{6} < x \le \frac{\pi}{2}$, điều này đúng theo @prop:wav-increasing, vì $\sin\frac{\pi}{6} = \frac12$. Với $\frac{\pi}{2} < x < \frac{5\pi}{6}$, hãy dùng $\sin x = \sin(\pi - x)$, với $\pi - x$ nằm giữa $\frac{\pi}{6}$ và $\frac{\pi}{2}$.

Thứ hai, theo @prop:rad-symmetry, $\cos x = \sin\left(\frac{\pi}{2} - x\right)$. Vậy theo @cor:rad-sin-bound, $|\cos x| \le |x - a|$, và $\cos x \ne 0$. Do đó
$$ |\tan x| = \frac{\sin x}{|\cos x|} > \frac{1}{2|x - a|} . $$
Bây giờ cho $M > 0$, và đặt $\delta$ là số nhỏ hơn trong hai số $\frac{\pi}{3}$ và $\frac{1}{2M}$. Nếu $0 < |x - a| < \delta$ thì $|\tan x| > \frac{1}{2\delta} \ge M$. Đây chính là @def:rfn-vertical.
:::

Bên trái $\frac{\pi}{2}$, côsin dương, nên tang lớn và dương. Bên phải, nó lớn và âm. @fig:wav-tangent vẽ ba nhánh của đồ thị. Mỗi nhánh đi lên từ tiệm cận bên trái đến tiệm cận bên phải của nó, và đi qua một nghiệm ở chính giữa.

::: figure fig:wav-tangent {fig=s19-wav-tangent width=0.7}
Đồ thị của $y = \tan x$ với $-\frac{3\pi}{2} < x < \frac{3\pi}{2}$, các tiệm cận vẽ nét đứt. Ba nhánh là bản sao của nhau, dời đi $\pi$.
:::

::: example ex:wav-tan-solve (Mọi nghiệm)
Tìm mọi $x$ với $\tan x = 1$.

Theo @thm:wav-tangent, có đúng một nghiệm trong $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, và đó là $\frac{\pi}{4}$. Do chu kỳ là $\pi$, các nghiệm là $x = \frac{\pi}{4} + k\pi$ với $k$ là số nguyên. Mỗi nhánh của đồ thị cắt đường thẳng $y = 1$ đúng một lần.
:::

::: pitfall pit:wav-tan-connect (Đừng nối các nhánh)
Một phần mềm vẽ đồ thị có thể vẽ một đường gần như thẳng đứng tại $x = \frac{\pi}{2}$, từ đỉnh của một nhánh đến đáy của nhánh tiếp theo. Đường này không thuộc đồ thị. Tang không có giá trị tại $\frac{\pi}{2}$, và tại đó nó nhảy từ những giá trị dương lớn sang những giá trị âm lớn.
:::

::: check chk:wav-tangent
1. Tìm mọi $x$ với $\tan x = 0$ và mọi $x$ với $\tan x = -\sqrt3$.
2. Chu kỳ của $y = \tan 3x$ là bao nhiêu? Các tiệm cận của nó ở đâu?
3. Số nào lớn hơn, $\tan 1.5$ hay $\tan(-1.5)$? Số nào lớn hơn, $\tan 1.5$ hay $\tan 1.6$? Hãy giải thích bằng đồ thị.
:::
