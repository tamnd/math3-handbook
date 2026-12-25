---
title: Lượng giác
source: content/G2-classical-geometry/10-hyperboloid/05-hyb-trigonometry.md
source_hash: "90e3e014"
translator: agent
reviewed_by: ""
---

Định lý côsin của @thm:hyb-triangle-inequality mở đầu cho một môn lượng giác đầy đủ. Trong mục này ta suy ra các định lý của một tam giác hyperbolic, so sánh chúng với @sec:sph-trigonometry, và chứng minh rằng tổng các góc nhỏ hơn $\pi$.

::: definition def:hyb-triangle (Tam giác hyperbolic)
Một **tam giác hyperbolic** gồm ba điểm $A$, $B$, $C$ của $\mathbf{H}^2$ không nằm trên một đường thẳng, và ba đoạn thẳng giữa chúng. Các cạnh của nó là $a = d(B, C)$, $b = d(C, A)$ và $c = d(A, B)$, và các góc của nó tại $A$, $B$, $C$ là $\alpha$, $\beta$, $\gamma$.
:::

::: lean def:hyb-triangle
:::

Mỗi góc nằm trong $(0, \pi)$, và bất đẳng thức tam giác là ngặt. Trong các chứng minh, ta viết $x = \cosh a$, $y = \cosh b$ và $z = \cosh c$.

::: theorem thm:hyb-law-cosines (Định lý côsin) {lean="none: chứng minh cần bất đẳng thức tam giác hyperbolic, mà thư viện này chưa phát biểu"}
Trong một tam giác hyperbolic, $\cosh c = \cosh a \cosh b - \sinh a \sinh b \cos \gamma$.
:::

::: proof
Áp dụng @thm:hyb-triangle-inequality tại đỉnh $C$.
:::

Thay $a$ và $b$ bằng $i a$ và $i b$. Vì $\cosh(i a) = \cos a$ và $\sinh(i a) = i \sin a$, định lý trở thành định lý cầu của @thm:sph-law-cosines. Mặt phẳng hyperbolic giống như một mặt cầu có bán kính ảo. Với $\gamma = \pi / 2$, ta được sự kiện tiếp theo.

::: theorem thm:hyb-pythagoras (Tam giác vuông) {lean="none: chứng minh cần định lý côsin hyperbolic, mà thư viện này chưa phát biểu"}
Nếu $\gamma = \pi / 2$, thì $\cosh c = \cosh a \cosh b$.
:::

::: theorem thm:hyb-law-sines (Định lý sin) {lean="none: chứng minh cần định lý côsin hyperbolic, mà thư viện này chưa phát biểu"}
Trong một tam giác hyperbolic,
$$\frac{\sin \alpha}{\sinh a} = \frac{\sin \beta}{\sinh b} = \frac{\sin \gamma}{\sinh c}.$$
:::

::: proof
Theo định lý côsin, $\cos \gamma = (x y - z) / (\sinh a \sinh b)$. Khi đó
$$\sin^2 \gamma = \frac{(x^2 - 1)(y^2 - 1) - (x y - z)^2}{\sinh^2 a \sinh^2 b} = \frac{\Delta}{\sinh^2 a \sinh^2 b}, \qquad \Delta = 1 - x^2 - y^2 - z^2 + 2 x y z.$$
Vậy $\sin^2 \gamma / \sinh^2 c = \Delta / (\sinh^2 a \sinh^2 b \sinh^2 c)$, đối xứng theo $a$, $b$, $c$.
:::

::: theorem thm:hyb-dual-law-cosines (Định lý côsin cho các góc) {lean="none: thư viện này chưa phát biểu kết quả này"}
Trong một tam giác hyperbolic, $\cos \gamma = -\cos \alpha \cos \beta + \sin \alpha \sin \beta \cosh c$.
:::

::: proof
Chứng minh của @thm:hyb-law-sines cho $\sin \alpha = \sqrt{\Delta} / (\sinh b \sinh c)$ và $\sin \beta = \sqrt{\Delta} / (\sinh a \sinh c)$. Thế các biểu thức này và định lý côsin cho $\cos \alpha$ và $\cos \beta$ vào, rồi nhân với $\sinh a \sinh b \sinh^2 c$. Khẳng định trở thành
$$-(y z - x)(x z - y) + \Delta z = (z^2 - 1)(x y - z),$$
và cả hai vế khai triển thành $x y z^2 - x y + z - z^3$.
:::

Định lý này không có tương tự trong hình học Euclid. Các góc xác định các cạnh, nên không có các tam giác đồng dạng với kích thước khác nhau (@exr:hyb-aaa).

Với tam giác vuông có hai cạnh góc vuông bằng $1$ và $1$, $\cosh c = \cosh^2 1$ và $c \approx 1.513$, trong khi giá trị Euclid là $\sqrt{2} \approx 1.414$. Các tam giác nhỏ gần như Euclid, như trên mặt cầu (@prop:sph-small-triangles), nhưng cạnh thứ ba dài hơn.

::: theorem thm:hyb-angle-sum (Tổng các góc) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Các góc của một tam giác hyperbolic thỏa $\alpha + \beta + \gamma < \pi$.
:::

::: proof
Thế định lý côsin vào và dùng $\sinh 2a + \sinh 2b = 2 \sinh(a + b) \cosh(a - b)$:
$$\cos \alpha + \cos \beta = \frac{(y z - x) \sinh a + (x z - y) \sinh b}{\sinh a \sinh b \sinh c} = \frac{\sinh(a + b) (\cosh c - \cosh(a - b))}{\sinh a \sinh b \sinh c}.$$
Vì $c > |a - b|$, biểu thức này dương. Vậy $\cos \alpha > \cos(\pi - \beta)$ và $\alpha + \beta < \pi$. Vì $\cosh c > 1$, @thm:hyb-dual-law-cosines cho $\cos \gamma > -\cos \alpha \cos \beta + \sin \alpha \sin \beta = \cos(\pi - \alpha - \beta)$. Cả hai góc đều nằm trong $(0, \pi)$, nên $\gamma < \pi - \alpha - \beta$.
:::

::: definition def:hyb-defect (Độ hụt)
**Độ hụt của tam giác** trong $\mathbf{H}^2$ là số $\delta = \pi - (\alpha + \beta + \gamma)$.
:::

::: lean def:hyb-defect
:::

Độ hụt là số dương. Trong mỗi mặt phẳng Hilbert, tổng các góc nhiều nhất là $\pi$ (@thm:hax-saccheri-legendre), và trong $\mathbf{H}^2$ nó không bao giờ bằng $\pi$. Trên mặt cầu, tổng các góc vượt quá $\pi$ một lượng bằng số dư cầu (@def:sph-excess), chính là diện tích (@thm:sph-girard). Chương 11 chứng minh rằng độ hụt là diện tích của một tam giác hyperbolic.

::: example ex:hyb-equilateral (Tam giác đều)
Cho $a = b = c = s$, sao cho mọi góc đều bằng một $\alpha$ nào đó. Định lý côsin cho
$$\cos \alpha = \frac{\cosh^2 s - \cosh s}{\sinh^2 s} = \frac{\cosh s}{1 + \cosh s}.$$
Khi $s \to 0$, biểu thức này dần tới $1/2$, nên $\alpha \to \pi / 3$. Khi $s \to \infty$, nó dần tới $1$, nên $\alpha \to 0$ (@fig:hyb-trigonometry).
:::

::: figure fig:hyb-trigonometry {fig=g2-hyb-trigonometry width=0.66}
Tổng các góc $3 \alpha$ của tam giác đều có cạnh $s$. Nó giảm từ $\pi$ xuống $0$. Khoảng cách tới đường nét đứt $\pi$ là độ hụt.
:::

::: check chk:hyb-trigonometry
1. Một tam giác vuông có hai cạnh góc vuông bằng $1$ và $1$. Tìm cạnh huyền của nó.
2. Có tam giác hyperbolic nào có ba góc bằng $\pi / 3$ không?
3. Độ hụt của tam giác đều thay đổi thế nào khi $s \to \infty$?
:::
