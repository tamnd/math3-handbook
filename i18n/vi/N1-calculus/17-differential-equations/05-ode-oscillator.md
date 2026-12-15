---
title: Phương trình của một lò xo
source: content/N1-calculus/17-differential-equations/05-ode-oscillator.md
source_hash: "d3710d24"
translator: agent
reviewed_by: ""
---

Một vật khối lượng $m$ treo trên một lò xo. Cho $y(x)$ là khoảng cách của nó tới vị trí cân bằng tại thời điểm $x$. Lò xo kéo nó trở lại với lực $-\kappa y$, trong đó $\kappa > 0$ đo độ cứng của lò xo, nên định luật Newton cho $m y'' = -\kappa y$. Với các đơn vị sao cho $m = \kappa = 1$, phương trình này là
$$ y'' + y = 0 . $$ {#eq:ode-oscillator}
Phương trình này có cấp 2. Một nghiệm cần hai số lúc ban đầu, vị trí $y(0)$ và vận tốc $y'(0)$. Theo @thm:sin-cos-derivatives, $\sin'' = -\sin$ và $\cos'' = -\cos$, nên $a \cos x + b \sin x$ là nghiệm của @eq:ode-oscillator với mọi số thực $a$ và $b$. Không có nghiệm nào khác.

::: theorem thm:sin-cos-ode (Các nghiệm của y'' + y = 0)
Cho $y : \mathbb{R} \to \mathbb{R}$ khả vi hai lần với $y'' + y = 0$ trên $\mathbb{R}$. Khi đó
$$ y(x) = a \cos x + b \sin x, \qquad a = y(0), \quad b = y'(0) . $$
Vậy với $y(0)$ và $y'(0)$ cho trước, phương trình có đúng một nghiệm trên $\mathbb{R}$.
:::

::: proof
Đặt $z = y - a \cos - b \sin$. Khi đó $z'' + z = 0$, $z(0) = y(0) - a = 0$ và $z'(0) = y'(0) - b = 0$. Đặt $E = z^2 + (z')^2$. Khi đó
$$ E' = 2 z z' + 2 z' z'' = 2 z' (z + z'') = 0 , $$
nên $E$ là hằng số theo @prop:zero-derivative-constant, và $E = E(0) = 0$. Tổng của hai bình phương bằng 0 chỉ khi cả hai bằng 0, nên $z = 0$ và $y = a \cos + b \sin$.
:::

::: lean thm:sin-cos-ode
:::

Hàm $E$ của chứng minh là năng lượng của lò xo. Với mỗi nghiệm $y$, tổng $y^2 + (y')^2$ là hằng số: năng lượng tích trong lò xo cộng với năng lượng của chuyển động không thay đổi. Vậy điểm $(y(x), y'(x))$ chuyển động trên một đường tròn tâm tại gốc tọa độ, như @fig:ode-harmonic-oscillator cho thấy.

::: figure fig:ode-harmonic-oscillator {fig=n1-harmonic-oscillator width=0.5}
Các nghiệm của $y'' + y = 0$ trong mặt phẳng với tọa độ $(y, y')$. Mỗi nghiệm chạy theo chiều kim đồng hồ trên một đường tròn tâm tại gốc tọa độ, với bán kính $\sqrt{a^2 + b^2}$, và đi hết một vòng trong thời gian $2\pi$. Các điểm được đánh dấu cho thấy nghiệm với $y(0) = 1$, $y'(0) = 0$ (tức là $\cos$) tại các thời điểm $x = k\pi/4$.
:::

Định lý cho một mô tả thứ ba của hàm sin và hàm côsin, sau chuỗi và đường tròn của Chương 16. Hàm sin là hàm duy nhất với $y'' = -y$, $y(0) = 0$ và $y'(0) = 1$, và hàm côsin là hàm duy nhất với $y'' = -y$, $y(0) = 1$ và $y'(0) = 0$. Tính duy nhất cũng chứng minh được các đồng nhất thức. Cố định $c$ và đặt $y(x) = \sin(x + c)$. Khi đó $y'' + y = 0$, $y(0) = \sin c$ và $y'(0) = \cos c$, nên theo @thm:sin-cos-ode
$$ \sin(x + c) = \sin c \cos x + \cos c \sin x . $$
Đây là công thức cộng của @prop:elem-addition, với một chứng minh mới.

Mỗi nghiệm có thể viết dưới dạng $a \cos x + b \sin x = R \cos(x - \varphi)$, trong đó $R = \sqrt{a^2 + b^2}$ là biên độ và pha $\varphi$ thỏa mãn $\cos \varphi = a/R$, $\sin \varphi = b/R$. Công thức cộng cho hàm côsin cho thấy điều này. Mọi nghiệm đều có chu kỳ $2\pi$. Với một lò xo có khối lượng $m$ và độ cứng $\kappa$, các nghiệm của $my'' + \kappa y = 0$ là $a\cos \omega x + b \sin \omega x$ với $\omega = \sqrt{\kappa/m}$ (@exr:ode-oscillator), nên chu kỳ là $2\pi\sqrt{m/\kappa}$. Một vật nặng hơn dao động chậm hơn, và một lò xo cứng hơn làm nó dao động nhanh hơn.

::: check chk:ode-oscillator
1. Giải $y'' + y = 0$ với $y(0) = 2$, $y'(0) = -1$.
2. Viết $\cos x + \sin x$ dưới dạng $R \cos(x - \varphi)$.
3. Chứng minh rằng $\sin 2x$ không phải là nghiệm của $y'' + y = 0$. Nó là nghiệm của phương trình nào có dạng $y'' + cy = 0$?
:::
