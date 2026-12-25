---
title: "Vật tự do"
source: content/C8-classical-mechanics/06-rigid-bodies/05-rigb-euler-poinsot.md
source_hash: "4ecd6e2e"
translator: agent
reviewed_by: ""
---

Chuyển động của một vật tự do quanh một điểm cố định được gọi là **chuyển động Euler-Poinsot**. Hai tích phân của nó cho thấy nó mà gần như không cần tính toán. Trong mục này $\mathbb{I}$ xác định dương và các trục là các trục chính.

## Các đường polhode

Theo @prop:rigb-integrals vectơ $\mathbf{M}(t)$ ở trên mặt cầu $\lvert\mathbf{M}\rvert = \text{const}$. Nó cũng ở trên ellipsoid $M_1^2/I_1 + M_2^2/I_2 + M_3^2/I_3 = 2E$. Vậy nó chuyển động trên giao của chúng.

::: definition def:rigb-polhode (Đường polhode)
Một **đường polhode** là đường cong trong hệ quy chiếu gắn với vật mà $\mathbf{M}(t)$ chuyển động dọc theo, với một nghiệm không là hằng số của các phương trình Euler. Các đường cong của $\boldsymbol{\Omega} = \mathbb{I}^{-1}\mathbf{M}$ có cùng tên.
:::

::: lean def:rigb-polhode
:::

Cho $I_1 < I_2 < I_3$ và $\mathbf{M} \ne \mathbf{0}$. Trên mặt cầu, $2E$ nằm giữa $\lvert\mathbf{M}\rvert^2/I_3$, tại $\pm\lvert\mathbf{M}\rvert\mathbf{e}_3$, và $\lvert\mathbf{M}\rvert^2/I_1$, tại $\pm\lvert\mathbf{M}\rvert\mathbf{e}_1$. @fig:rigb-polhodes cho thấy các đường cong. Những đường có $2E > \lvert\mathbf{M}\rvert^2/I_2$ đi quanh trục thứ nhất, và những đường có $2E < \lvert\mathbf{M}\rvert^2/I_2$ đi quanh trục thứ ba. Với $2E = \lvert\mathbf{M}\rvert^2/I_2$, hãy trừ $\lvert\mathbf{M}\rvert^2/I_2$ khỏi $2E$:
$$ \Bigl(\frac1{I_1} - \frac1{I_2}\Bigr)M_1^2 = \Bigl(\frac1{I_2} - \frac1{I_3}\Bigr)M_3^2 . $$ {#eq:rigb-separatrix}
Đây là hai mặt phẳng qua trục thứ hai. Chúng cắt mặt cầu theo hai đường tròn lớn, gặp nhau tại $\pm\lvert\mathbf{M}\rvert\mathbf{e}_2$. Bốn cung giữa hai điểm này là [[separatrix|các đường phân lưu]].

::: figure fig:rigb-polhodes {fig=c8-rigb-polhodes width=0.7}
Các đường polhode của vật $I = (1, 2, 3)$ trên mặt cầu $\lvert\mathbf{M}\rvert = 1$. Các đường cong quanh trục thứ nhất và trục thứ ba là khép kín. Bốn cung đậm là các đường phân lưu của @eq:rigb-separatrix, và chúng dẫn từ một đầu của trục giữa đến đầu kia.
:::

## Các phép quay dừng

::: proposition prop:rigb-stationary (Các phép quay quanh một trục cố định)
Một nghiệm của các phương trình Euler là hằng số khi và chỉ khi $\boldsymbol{\Omega} = \mathbf{0}$ hoặc $\boldsymbol{\Omega}$ nằm trên một trục chính. Khi đó $R(t) = R(0)e^{t\hat{\boldsymbol{\Omega}}}$: vật quay với tốc độ không đổi quanh một trục cố định trong không gian và trong vật.
:::

::: lean prop:rigb-stationary
:::

Chứng minh là @exr:rigb-stationary. Nếu $I_1 < I_2 < I_3$, thì có ba trục. Nếu hai mômen bằng nhau, thì mỗi vectơ khác không trong mặt phẳng của chúng là một vectơ riêng của $\mathbb{I}$, nên mỗi trục trong mặt phẳng này là một trục chính. Các đường polhode trong @fig:rigb-polhodes gợi ý những trục nào là ổn định.

::: theorem thm:rigb-stability (Các trục ổn định và không ổn định)
Cho $I_1 < I_2 < I_3$ và $c \ne 0$. Là các điểm cân bằng của các phương trình Euler, $(c, 0, 0)$ và $(0, 0, c)$ là ổn định, và $(0, c, 0)$ là không ổn định.
:::

::: proof
Trục thứ nhất, $\mathbf{p} = (c, 0, 0)$. Hàm
$$ V = \bigl(\lvert\mathbf{M}\rvert^2 - 2I_1E\bigr) + (2E - I_1c^2)^2 , \qquad \lvert\mathbf{M}\rvert^2 - 2I_1E = I_2(I_2 - I_1)\Omega_2^2 + I_3(I_3 - I_1)\Omega_3^2 , $$
không đổi trên các nghiệm, $V \ge 0$ và $V(\mathbf{p}) = 0$. Nếu $V = 0$, thì $\Omega_2 = \Omega_3 = 0$ và $\Omega_1^2 = c^2$. Vậy $\mathbf{p}$ là không điểm duy nhất của $V$ trong hình cầu bán kính $\lvert c\rvert$ quanh $\mathbf{p}$. Vậy $V$ là một hàm Lyapunov (@def:lyap-function), và $\mathbf{p}$ ổn định theo @thm:lyap-stability. Với trục thứ ba hãy dùng $2I_3E - \lvert\mathbf{M}\rvert^2$ theo cùng cách.

Trục thứ hai, $\mathbf{p} = (0, c, 0)$. Cho $c > 0$, và đặt $V = -\Omega_1\Omega_3$. Theo @eq:rigb-euler-components,
$$ V' = \Omega_2\Bigl(\frac{I_3 - I_2}{I_1}\,\Omega_3^2 + \frac{I_2 - I_1}{I_3}\,\Omega_1^2\Bigr) . $$ {#eq:rigb-chetaev}
Cho $B$ là hình cầu bán kính $c/2$ quanh $\mathbf{p}$ và $G$ là tập các điểm của nó có $V > 0$. Trong $G$ ta có $\Omega_2 > 0$ và $\Omega_1, \Omega_3 \ne 0$, nên $V' > 0$. Trên biên của $G$ trong $B$, $V = 0$. Các điểm của $G$ ở gần $\mathbf{p}$ bao nhiêu tùy ý. Vậy $\mathbf{p}$ không ổn định theo định lý Chetaev (@thm:lyap-chetaev). Với $c < 0$ hãy dùng $V = \Omega_1\Omega_3$.
:::

::: lean thm:rigb-stability
:::

Một sai số tăng nhanh đến mức nào? Gần $(0, c, 0)$ hãy đặt $\Omega_2 = c$ trong phương trình thứ nhất và thứ ba. Các phương trình tuyến tính cho $\Omega_1$ và $\Omega_3$ có các nghiệm $e^{\pm\sigma\lvert c\rvert t}$ với
$$ \sigma = \sqrt{\frac{(I_3 - I_2)(I_2 - I_1)}{I_1I_3}} . $$ {#eq:rigb-rate}
Với $I = (1, 2, 3)$ giá trị này là $\sigma = 1/\sqrt3 = 0.57735$. Trong một vòng quay, kéo dài $2\pi/\lvert c\rvert$, phần tăng của một sai số được nhân với $e^{2\pi\sigma} \approx 38$. @fig:rigb-stability so sánh ba trục.

::: figure fig:rigb-stability {fig=c8-rigb-stability width=0.8}
Khoảng cách từ $\boldsymbol{\Omega}(t)$ đến trục, với $I = (1, 2, 3)$ và một sai số $10^{-3}$ lúc xuất phát. Gần trục giữa nó sớm tăng song song với đường thẳng $10^{-3}e^{\sigma t}$ (đứt nét), cho đến khi nó lớn. Gần hai trục kia nó ở dưới $2 \cdot 10^{-3}$.
:::

::: pitfall pit:rigb-stable-meaning (Ổn định trong vật, không phải trong nhóm)
Định lý nói về $\boldsymbol{\Omega}$ trong vật. Nó không nói rằng $R(t)$ ở gần phép quay mà nó sẽ có nếu không có sai số. Nếu điểm xuất phát là $(c + \varepsilon, 0, 0)$ với $c, \varepsilon > 0$, thì vật quay nhanh hơn một chút, và sau thời gian $\pi/\varepsilon$ nó đi trước nửa vòng. Cái vẫn nhỏ là góc giữa trục của vật và vectơ cố định $\mathbf{M}_s$.
:::

::: example ex:rigb-equal-moments (Hai mômen bằng nhau)
Cho $I_1 = I_2 < I_3$. Trục thứ ba ổn định, với cùng hàm $2I_3E - \lvert\mathbf{M}\rvert^2$. Phép quay $(c, 0, 0)$ không ổn định. Theo @ex:rigb-symmetric nghiệm từ $(c, 0, \varepsilon)$ có $\Omega_1 = c\cos\kappa t$ với $\kappa = \frac{I_3 - I_1}{I_1}\varepsilon$. Với mỗi $\varepsilon \ne 0$ nó đến $\Omega_1 = -c$ tại $t = \pi/\lvert\kappa\rvert$. Nó rời đi chậm, nhưng nó rời đi. Vậy mômen nhỏ nhất là chưa đủ để ổn định: nó phải nhỏ hơn cả hai mômen kia.
:::

## Bức tranh của Poinsot

Poinsot mô tả chuyển động trong không gian mà không dùng tọa độ [@poinsot1834]. Tại thời điểm $t$ ellipsoid quán tính $\mathcal{E} = \{\mathbf{w} : \mathbb{I}\mathbf{w} \cdot \mathbf{w} = 1\}$ của vật chiếm tập $R(t)\mathcal{E}$.

::: proposition prop:rigb-poinsot (Ellipsoid lăn trên một mặt phẳng)
Cho vật tự do chuyển động với $E > 0$. Mặt phẳng
$$ \Pi = \{\mathbf{x} : \mathbf{x} \cdot \mathbf{M}_s = \sqrt{2E}\} $$ {#eq:rigb-poinsot}
cố định trong không gian, ở khoảng cách $\sqrt{2E}/\lvert\mathbf{M}\rvert$ đến $\mathbf{0}$. Tại mỗi thời điểm $R(t)\mathcal{E}$ chạm $\Pi$ tại đúng một điểm, $\mathbf{x} = \boldsymbol{\Omega}_s/\sqrt{2E}$. Điểm của vật ở $\mathbf{x}$ có vận tốc $\mathbf{0}$. Vậy ellipsoid lăn không trượt trên $\Pi$, với tâm của nó đứng yên.
:::

::: proof
Mặt phẳng cố định vì $\mathbf{M}_s$ và $E$ không đổi. Các thành phần của $\mathbf{x}$ trong vật là $\mathbf{w} = \boldsymbol{\Omega}/\sqrt{2E}$. Ta có $\mathbb{I}\mathbf{w} \cdot \mathbf{w} = 2E/2E = 1$, nên $\mathbf{x} \in R\mathcal{E}$, và $\mathbf{x} \cdot \mathbf{M}_s = \boldsymbol{\Omega} \cdot \mathbf{M}/\sqrt{2E} = \sqrt{2E}$, nên $\mathbf{x} \in \Pi$.

Cho $\mathbf{y}$ là một điểm của $R\mathcal{E}$ có các thành phần trong vật là $\mathbf{v}$. Khi đó
$$ \mathbf{y} \cdot \mathbf{M}_s = \mathbf{v} \cdot \mathbb{I}\boldsymbol{\Omega} = \sqrt{2E}\;\mathbb{I}\mathbf{v} \cdot \mathbf{w} , \qquad 0 \le \mathbb{I}(\mathbf{v} - \mathbf{w}) \cdot (\mathbf{v} - \mathbf{w}) = 2 - 2\,\mathbb{I}\mathbf{v} \cdot \mathbf{w} . $$
Vậy $\mathbf{y} \cdot \mathbf{M}_s \le \sqrt{2E}$, với đẳng thức chỉ khi $\mathbf{v} = \mathbf{w}$. Ellipsoid nằm về một phía của $\Pi$ và chỉ gặp nó tại $\mathbf{x}$. Theo @prop:rigb-velocities điểm của vật ở $\mathbf{x}$ có vận tốc $\boldsymbol{\Omega}_s \times \mathbf{x} = \mathbf{0}$.
:::

::: lean prop:rigb-poinsot
:::

Điểm tiếp xúc vẽ một đường cong trên ellipsoid. Đây là đường polhode của $\boldsymbol{\Omega}$, chia cho $\sqrt{2E}$. Trên mặt phẳng nó vẽ một đường cong khác, là đường herpolhode, như trong @fig:rigb-poinsot. Trừ trên một đường phân lưu, đường polhode là khép kín. Đường herpolhode nói chung không khép kín, và khi đó vật không trở lại vị trí của nó.

::: figure fig:rigb-poinsot {fig=c8-rigb-poinsot width=0.8}
Ellipsoid quán tính của vật $I = (1, 2, 3)$ lăn trên mặt phẳng cố định $\Pi$. Chấm là điểm tiếp xúc, và vectơ $\mathbf{M}_s$ vuông góc với mặt phẳng. Đường cong kín đậm trên ellipsoid là đường polhode. Đường cong trong mặt phẳng là đường herpolhode.
:::

::: check chk:rigb-euler-poinsot
1. Một hình hộp có các cạnh $1$, $2$ và $3$. Trục nào không ổn định?
2. Với $I = (1, 2, 3)$ và $\lvert\mathbf{M}\rvert = 1$, hãy tìm góc giữa hai mặt phẳng của @eq:rigb-separatrix.
3. Ellipsoid trong bức tranh của Poinsot làm gì với một phép quay dừng?
:::
