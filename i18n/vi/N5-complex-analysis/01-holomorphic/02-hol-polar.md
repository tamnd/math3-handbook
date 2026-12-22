---
title: Dạng lượng giác và căn
source: content/N5-complex-analysis/01-holomorphic/02-hol-polar.md
source_hash: "935096ce"
translator: agent
reviewed_by: ""
---

Một số phức khác không $z$ có môđun $|z|$ và một hướng $z/|z|$ trên đường tròn đơn vị. N1 mô tả mỗi điểm của đường tròn đơn vị bằng một góc (@prop:elem-circle). Nhờ góc, tích của các số phức có một hình ảnh: các môđun nhân với nhau và các góc cộng với nhau.

## Acgumen

::: definition def:hol-argument (Acgumen)
Cho $z \neq 0$. Một số thực $\theta$ thỏa
$$ z = |z| (\cos\theta + i \sin\theta) $$ {#eq:hol-polar}
là một **acgumen của số phức** $z$. Ta viết $\arg z$ cho tập mọi acgumen của $z$. Dạng @eq:hol-polar là dạng lượng giác của $z$.
:::

::: lean def:hol-argument
:::

Theo @prop:elem-circle, điểm $z/|z|$ của đường tròn đơn vị bằng $\cos\theta + i \sin\theta$ với đúng một $\theta \in [0, 2\pi)$. Vì hàm sin và hàm côsin có chu kỳ $2\pi$ và không có chu kỳ nhỏ hơn, tập $\arg z$ là $\theta + 2\pi\mathbb{Z}$. Vậy acgumen là một tập các góc, không phải một góc. Số $0$ không có acgumen. Trong [[polar-coordinates|tọa độ cực]] của N2, $|z|$ là bán kính $r$ và mỗi acgumen là một góc $\theta$ với $z = (r\cos\theta, r\sin\theta)$.

::: definition def:hol-principal-arg (Acgumen chính)
**Acgumen chính** $\operatorname{Arg} z$ của $z \neq 0$ là acgumen của $z$ nằm trong khoảng $(-\pi, \pi]$.
:::

::: lean def:hol-principal-arg
:::

Chẳng hạn $\operatorname{Arg} i = \pi/2$, $\operatorname{Arg}(-1) = \pi$ và $\operatorname{Arg}(1 - i) = -\pi/4$, còn $\arg(1 - i) = -\pi/4 + 2\pi\mathbb{Z}$.

## Tích và lũy thừa

::: proposition prop:hol-polar-product (Tích ở dạng lượng giác)
Cho $z = |z|(\cos\theta + i\sin\theta)$ và $w = |w|(\cos\varphi + i\sin\varphi)$. Khi đó
$$ zw = |z||w| \big( \cos(\theta + \varphi) + i \sin(\theta + \varphi) \big) . $$
Vậy $\theta + \varphi$ là một acgumen của $zw$, và $\arg(zw) = \arg z + \arg w$ như các tập hợp.
:::

::: proof
Khai triển bằng @eq:hol-product. Theo các công thức cộng (@prop:elem-addition), phần thực của $(\cos\theta + i\sin\theta)(\cos\varphi + i\sin\varphi)$ là $\cos\theta\cos\varphi - \sin\theta\sin\varphi = \cos(\theta + \varphi)$, và phần ảo là $\sin\theta\cos\varphi + \cos\theta\sin\varphi = \sin(\theta + \varphi)$.
:::

::: lean prop:hol-polar-product
:::

Phép nhân với một $w \neq 0$ cố định là một ánh xạ của mặt phẳng. Theo @prop:hol-polar-product, nó quay mỗi điểm quanh $0$ một góc bằng một acgumen của $w$ và nhân khoảng cách từ điểm đó đến $0$ với $|w|$. @fig:hol-multiplication cho thấy ánh xạ này với $w = 1 + i$. Theo ngôn ngữ của A1, phép nhân với $w = c + di$ là ánh xạ tuyến tính của $\mathbb{R}^2$ có ma trận
$$ \begin{pmatrix} c & -d \\ d & c \end{pmatrix} = |w| \begin{pmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{pmatrix} , $$ {#eq:hol-rotation-matrix}
một phép quay rồi đến một phép co giãn. Các ma trận này xuất hiện lại trong @sec:hol-cauchy-riemann.

::: figure fig:hol-multiplication {fig=n5-hol-multiplication width=0.45}
Phép nhân với $w = 1 + i$ quay mặt phẳng một góc $\pi/4$ quanh $0$ và co giãn nó với hệ số $|w| = \sqrt2$. Tam giác có các đỉnh $0$, $1$ và $z = 0.5 + 0.75i$ biến thành tam giác có các đỉnh $0$, $w$ và $wz = -0.25 + 1.25i$. Mỗi cạnh được nhân với $\sqrt 2$.
:::

Quy nạp theo $n$ trong @prop:hol-polar-product cho công thức de Moivre: với mỗi số nguyên $n \ge 0$,
$$ (\cos\theta + i \sin\theta)^n = \cos n\theta + i \sin n\theta . $$ {#eq:hol-de-moivre}
Công thức cũng đúng với $n$ âm, vì theo @eq:hol-inverse ta có $(\cos\theta + i\sin\theta)^{-1} = \cos\theta - i\sin\theta$.

## Căn

::: proposition prop:hol-roots (Căn bậc n)
Cho $w = |w|(\cos\varphi + i\sin\varphi) \neq 0$ và $n \ge 1$. Phương trình $z^n = w$ có đúng $n$ nghiệm,
$$ z_k = |w|^{1/n} \Big( \cos\frac{\varphi + 2\pi k}{n} + i \sin\frac{\varphi + 2\pi k}{n} \Big), \qquad k = 0, 1, \dots, n - 1 . $$ {#eq:hol-roots}
:::

::: proof
Theo @eq:hol-de-moivre, mỗi $z_k$ là một nghiệm của phương trình. Các acgumen $(\varphi + 2\pi k)/n$ với $k = 0, \dots, n - 1$ khác nhau ít hơn $2\pi$, nên các $z_k$ đôi một khác nhau. Ngược lại, giả sử $z^n = w$ và viết $z = |z|(\cos\theta + i\sin\theta)$. Khi đó $|z|^n = |w|$, và $n\theta$ là một acgumen của $w$, nên $n\theta = \varphi + 2\pi m$ với một số nguyên $m$. Viết $m = qn + k$ với $0 \le k < n$. Khi đó $\theta$ và $(\varphi + 2\pi k)/n$ khác nhau $2\pi q$, và $z = z_k$.
:::

::: lean prop:hol-roots
:::

Các căn nằm trên đường tròn bán kính $|w|^{1/n}$ tâm $0$, tại các đỉnh của một đa giác đều $n$ cạnh. @fig:hol-roots cho thấy các căn bậc năm của $1 + i$. Với $w = 1$, các căn $e_k = \cos(2\pi k/n) + i\sin(2\pi k/n)$ là các căn bậc $n$ của đơn vị, và các căn của một $w$ bất kỳ là $z_0 e_k$.

::: figure fig:hol-roots {fig=n5-hol-roots width=0.4}
Năm căn bậc năm $z_0, \dots, z_4$ của $1 + i$. Chúng nằm trên đường tròn bán kính $2^{1/10} = 1.072$ tại các góc $\pi/20 + 2\pi k/5$ và tạo thành một ngũ giác đều. Số $1 + i$ có acgumen $\pi/4 = 5 \cdot \pi/20$.
:::

## Bước nhảy của acgumen chính

Acgumen chính chọn một acgumen cho mỗi $z \neq 0$, nhưng nó trả giá cho sự lựa chọn đó bằng một bước nhảy. @fig:hol-principal-arg cho thấy hai điểm $z = -1 + 0.25i$ và $\bar z$ gần nửa trục thực âm. Chúng gần nhau, nhưng $\operatorname{Arg} z$ gần $\pi$ còn $\operatorname{Arg} \bar z$ gần $-\pi$.

::: figure fig:hol-principal-arg {fig=n5-hol-principal-arg width=0.45}
Acgumen chính nhảy trên nửa trục thực âm, được vẽ đậm. Với $z = -1 + 0.25i$ ta có $\operatorname{Arg} z = \pi - \arctan\tfrac14 = 2.897$, và $\operatorname{Arg} \bar z = -2.897$. Các cung đi từ nửa trục thực dương tới hai điểm đó.
:::

::: proposition prop:hol-arg-continuous (Nơi acgumen chính liên tục)
Hàm $\operatorname{Arg}$ liên tục trên $\mathbb{C} \setminus (-\infty, 0]$. Nó không liên tục tại bất kỳ điểm nào của $(-\infty, 0)$, và không có hàm liên tục $\theta$ nào trên $\mathbb{C} \setminus \{0\}$ thỏa $\theta(z) \in \arg z$ với mọi $z$.
:::

::: proof
Trên nửa mặt phẳng phải $\operatorname{Re} z > 0$ ta có $\operatorname{Arg} z = \arctan(\operatorname{Im} z / \operatorname{Re} z)$, một hàm liên tục. Trên nửa mặt phẳng trên $\operatorname{Im} z > 0$ ta có $\operatorname{Arg} z = \arccos(\operatorname{Re} z / |z|)$, vì số này nằm trong $(0, \pi)$, có côsin đúng và có sin dương. Trên nửa mặt phẳng dưới, $\operatorname{Arg} z = -\arccos(\operatorname{Re} z / |z|)$. Ba tập mở này phủ $\mathbb{C} \setminus (-\infty, 0]$, nên $\operatorname{Arg}$ liên tục trên đó. Tại $x < 0$, các điểm $x + i/n$ có $\operatorname{Arg} \to \pi$ và các điểm $x - i/n$ có $\operatorname{Arg} \to -\pi$.

Giả sử $\theta$ liên tục trên $\mathbb{C} \setminus \{0\}$ và $\theta(z) \in \arg z$. Hàm $g(t) = (\theta(\cos t + i \sin t) - t)/2\pi$ trên $[0, 2\pi]$ liên tục và nhận giá trị nguyên, nên theo định lý giá trị trung gian nó là hằng. Nhưng $\cos t + i\sin t$ là cùng một điểm khi $t = 0$ và $t = 2\pi$, nên $g(2\pi) = g(0) - 1$, mâu thuẫn.
:::

::: lean prop:hol-arg-continuous
:::

Phần thứ hai của chứng minh là số vòng quấn của N2 dưới một dạng mới: một góc đi theo một điểm quanh $0$ một vòng thì tăng thêm $2\pi$ (@def:winding-number). Chương 2 gặp cùng trở ngại này với lôgarit, và Chương 3 biến nó thành một tích phân.

::: check chk:hol-polar
1. Tìm dạng lượng giác và acgumen chính của $-\sqrt3 + i$, $-2i$ và $-1 - i$.
2. Tìm ba căn bậc ba của $-8$.
3. Chứng tỏ rằng tổng các căn bậc $n$ của đơn vị bằng $0$ khi $n \ge 2$.
:::
