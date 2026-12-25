---
title: Trường phân rã
source: content/A5-galois-theory/02-splitting-fields/03-splf-splitting.md
source_hash: "9038dc60"
translator: agent
reviewed_by: ""
---

Trường của @thm:splf-existence chứa mọi nghiệm của $f$ và không chứa gì mà các nghiệm không bắt buộc phải có. Các trường như vậy được đặt một cái tên.

::: definition def:splf-splitting-field (Trường phân rã)
Cho $f \in K[x]$ có bậc $n \geq 1$. Một mở rộng $L/K$ là một **trường phân rã** của $f$ trên $K$ khi $f$ tách được hoàn toàn trên $L$ dưới dạng $c(x - \alpha_1) \cdots (x - \alpha_n)$ và $L = K(\alpha_1, \dots, \alpha_n)$.
:::

::: lean def:splf-splitting-field
:::

Vậy @thm:splf-existence nói rằng mọi $f$ đều có một trường phân rã. Khi $f$ đã tách được hoàn toàn trên một trường lớn $M \supseteq K$, các nghiệm $\alpha_1, \dots, \alpha_n$ của nó nằm trong $M$, và $K(\alpha_1, \dots, \alpha_n) \subseteq M$ là một trường phân rã. Với $K = \mathbb{Q}$ ta luôn lấy $M = \mathbb{C}$, nơi mọi đa thức đều tách được hoàn toàn theo định lý cơ bản của đại số. Một trường phân rã $L$ cũng là trường nhỏ nhất trên đó $f$ tách được hoàn toàn: nếu $f$ tách được hoàn toàn trên $E$ với $K \subseteq E \subseteq L$, thì $E$ chứa mọi nghiệm, nên $E = L$.

::: proposition prop:splf-degree-bound (Bậc của một trường phân rã)
Cho $L$ là một trường phân rã của $f \in K[x]$ bậc $n$. Khi đó $L/K$ là hữu hạn và $[L : K] \le n!$. Nếu $f$ có một nhân tử bất khả quy bậc $d$, thì $d$ chia hết $[L : K]$.
:::

::: proof
Cận trên là phần thứ hai của @thm:splf-existence. Nếu $p$ là một nhân tử bất khả quy bậc $d$, thì $p$ có một nghiệm $\alpha$ trong $L$, vì $p$ tách được hoàn toàn trên $L$ theo @prop:splf-split-factors. Đa thức tối tiểu của $\alpha$ là $p$ chia cho hệ số cao nhất của nó, nên $[K(\alpha) : K] = d$, và $d$ chia hết $[L : K]$ theo @cor:fext-degree-divides.
:::

::: lean prop:splf-degree-bound
:::

Một mở rộng $L/K$ là một **mở rộng đại số** khi mọi phần tử của $L$ đều đại số trên $K$. Một mở rộng hữu hạn là đại số (@thm:fext-finite-algebraic). Vậy một trường phân rã là một mở rộng đại số có bậc hữu hạn. Trường $\overline{\mathbb{Q}}$ các số đại số là đại số trên $\mathbb{Q}$ và không hữu hạn.

## Sáu trường phân rã trên Q

Các ví dụ dưới đây là vốn cơ bản của tập sách. Các bậc của chúng được vẽ trong @fig:splf-degrees, bên cạnh cận $n!$.

::: figure fig:splf-degrees {fig=a5-splf-degrees width=0.95}
Bậc trên $\mathbb{Q}$ của các trường phân rã của sáu đa thức, dưới dạng các cột, với cận $n!$ của @prop:splf-degree-bound được đánh dấu bằng một vạch trên mỗi cột. Chỉ $x^2 - 2$ và $x^3 - 2$ đạt tới cận.
:::

::: example ex:splf-six (Sáu trường phân rã)
1. $x^2 - 2$ có các nghiệm $\pm\sqrt 2$, và trường phân rã của nó là $\mathbb{Q}(\sqrt 2)$, có bậc 2.
2. $x^3 - 2$ có các nghiệm $\theta, \omega\theta, \omega^2\theta$ với $\theta = \sqrt[3]{2}$. Trường phân rã của nó là $\mathbb{Q}(\theta, \omega\theta, \omega^2\theta) = \mathbb{Q}(\theta, \omega)$, có bậc 6 (@ex:fext-cbrt2-omega).
3. $x^4 - 2$ có các nghiệm $\pm\delta$ và $\pm i\delta$ với $\delta = \sqrt[4]{2}$. Trường phân rã của nó chứa $\delta$ và $i = i\delta/\delta$, và vì vậy nó là $\mathbb{Q}(\delta, i)$. @exr:splf-x4-minus-2 chỉ ra rằng bậc của nó là 8.
4. Cho $p$ là một số nguyên tố và $\zeta = e^{2\pi i/p}$. Các nghiệm của $x^p - 1$ là các lũy thừa $1, \zeta, \dots, \zeta^{p-1}$, nên trường phân rã là $\mathbb{Q}(\zeta)$. Vì $x^p - 1 = (x - 1)\Phi_p$ với $\Phi_p = x^{p-1} + \dots + x + 1$ bất khả quy (A4, @prop:irrt-cyclotomic-prime), bậc của nó là $p - 1$.
5. $x^4 + 1$: xem @ex:splf-x4-plus-1. Trường phân rã của nó là $\mathbb{Q}(i, \sqrt 2)$, có bậc 4.
6. $x^3 - 3x + 1$: xem @ex:splf-cubic-one-root. Trường phân rã của nó có bậc 3.
:::

Các nghiệm của $x^4 - 2$ tạo thành một hình vuông trong mặt phẳng (@fig:splf-x4-minus-2-roots). Trường phân rã của nó sinh bởi một nghiệm thực $\delta$ và bởi phép quay một phần tư vòng $i$, phép quay mang một đỉnh tới đỉnh kế tiếp.

::: figure fig:splf-x4-minus-2-roots {fig=a5-splf-x4-minus-2-roots width=0.55}
Bốn nghiệm $\pm\delta$ và $\pm i\delta$ của $x^4 - 2$, với $\delta = \sqrt[4]{2}$, ở các đỉnh của một hình vuông trên đường tròn bán kính $\delta$. Hai đỉnh nằm trong $\mathbb{R}$. Phép nhân với $i$ quay hình vuông một phần tư vòng và mang mỗi nghiệm tới nghiệm kế tiếp.
:::

## Các căn bậc 8 của đơn vị

Cho $\zeta = e^{2\pi i/8} = (1 + i)/\sqrt 2$. Khi đó $\zeta^4 = e^{\pi i} = -1$, nên $\zeta$ là một nghiệm của $x^4 + 1$. Bốn nghiệm là các lũy thừa lẻ $\zeta, \zeta^3, \zeta^5, \zeta^7$, các đỉnh của một hình vuông trên đường tròn đơn vị (@fig:splf-x4-plus-1).

::: figure fig:splf-x4-plus-1 {fig=a5-splf-x4-plus-1 width=0.9}
Bên trái: các nghiệm $\zeta, \zeta^3, \zeta^5, \zeta^7$ của $x^4 + 1$ trên đường tròn đơn vị, với $\zeta = e^{2\pi i/8}$, và các lũy thừa chẵn $\pm 1, \pm i$ là các chấm rỗng. Bên phải: trường $\mathbb{Q}(\zeta) = \mathbb{Q}(i, \sqrt 2)$ và ba trường con bậc 2 của nó, với phần tử của mỗi trường con đến từ $\zeta$.
:::

::: example ex:splf-x4-plus-1 (Trường phân rã của x⁴ + 1)
Trường phân rã là $\mathbb{Q}(\zeta)$, vì các nghiệm khác là các lũy thừa của $\zeta$. Ta chỉ ra rằng $\mathbb{Q}(\zeta) = \mathbb{Q}(i, \sqrt 2)$. Trước hết $\zeta^2 = i$, và $\zeta + \zeta^7 = \zeta + \overline{\zeta} = 2\cos(\pi/4) = \sqrt 2$, vì $\zeta^7 = \zeta^{-1} = \overline\zeta$. Vậy $i$ và $\sqrt 2$ nằm trong $\mathbb{Q}(\zeta)$. Ngược lại, $\zeta = (1 + i)/\sqrt 2$ nằm trong $\mathbb{Q}(i, \sqrt 2)$. Trường $\mathbb{Q}(i, \sqrt 2)$ có bậc 4, vì $\mathbb{Q}(\sqrt 2) \subset \mathbb{R}$ không chứa $i$. Vậy $x^4 + 1$ là đa thức tối tiểu của $\zeta$, và nó bất khả quy trên $\mathbb{Q}$. Ba trường con bậc 2 là $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt 2)$ và $\mathbb{Q}(i\sqrt 2)$, với $i\sqrt 2 = \zeta + \zeta^3$.
:::

## Một đa thức bậc ba có ba nghiệm thực

::: example ex:splf-cubic-one-root (Một đa thức bậc ba có các nghiệm là đa thức của một nghiệm)
Cho $f = x^3 - 3x + 1$. Nó không có nghiệm hữu tỉ, vì $f(1) = -1$ và $f(-1) = 3$, nên nó bất khả quy trên $\mathbb{Q}$. Đặt $x = 2\cos\phi$. Đẳng thức $\cos 3\phi = 4\cos^3\phi - 3\cos\phi$ cho
$$ f(2\cos\phi) = 2\cos 3\phi + 1 , $$
biểu thức này triệt tiêu khi $\cos 3\phi = -1/2$. Vậy các nghiệm là
$$ r_1 = 2\cos\tfrac{2\pi}{9}, \qquad r_2 = 2\cos\tfrac{4\pi}{9}, \qquad r_4 = 2\cos\tfrac{8\pi}{9} , $$
xấp xỉ $1.532$, $0.347$ và $-1.879$. Ta có $(2\cos\phi)^2 - 2 = 2\cos 2\phi$. Vậy $r_1^2 - 2 = r_2$, $r_2^2 - 2 = r_4$, và $r_4^2 - 2 = 2\cos\frac{16\pi}{9} = r_1$. Mỗi nghiệm là một đa thức của mỗi nghiệm khác, nên trường phân rã là $\mathbb{Q}(r_1)$, có bậc 3, bằng một nửa cận $3! = 6$.
:::

Sự khác nhau giữa $x^3 - 2$ và $x^3 - 3x + 1$ không phải là số nghiệm thực. Chương 10 chỉ ra rằng đó là biệt thức: $-108$ với $x^3 - 2$ và $81 = 9^2$ với $x^3 - 3x + 1$, một số chính phương.

::: check chk:splf-splitting
1. Tìm trường phân rã trên $\mathbb{Q}$ của $x^4 - 5x^2 + 6$ và bậc của nó.
2. Trường phân rã của $x^3 - 1$ trên $\mathbb{Q}$ là gì? Của $x^4 - 1$?
3. $\mathbb{R}$ có phải là một mở rộng đại số của $\mathbb{Q}$ không? $\mathbb{C}$ có phải là một mở rộng đại số của $\mathbb{R}$ không?
4. Kiểm tra bằng số rằng $1.532^2 - 2 \approx 0.347$.
:::
