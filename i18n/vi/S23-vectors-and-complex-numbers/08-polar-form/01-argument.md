---
title: Acgumen
source: content/S23-vectors-and-complex-numbers/08-polar-form/01-argument.md
source_hash: "48610705"
translator: agent
reviewed_by: ""
---

Một điểm của mặt phẳng có hai tọa độ. Ta cũng có thể xác định điểm đó từ khoảng cách của nó đến gốc tọa độ và hướng của nó nhìn từ gốc tọa độ. Với số phức $z = a + bi$, khoảng cách đến $0$ là [[modulus|môđun]] $|z| = \sqrt{a^2 + b^2}$ ở Chương 7. Trong mục này ta đo hướng.

Ta đo góc từ chiều dương của trục thực, ngược chiều kim đồng hồ, bằng radian. Góc âm thì quay cùng chiều kim đồng hồ. Góc $\theta$ cho điểm $\cos\theta + i\sin\theta$ trên đường tròn đơn vị. Khi $z \ne 0$, số $z/|z|$ có môđun bằng $1$, nên nó cũng nằm trên đường tròn đơn vị. Đó là giao điểm của đường tròn với tia đi từ $0$ qua $z$.

::: definition def:polar-argument (Acgumen)
Cho $z = a + bi$ là một số phức với $z \ne 0$. Ta gọi số thực $\theta$ là một **acgumen** của $z$ nếu
$$ \cos\theta = \frac{a}{|z|} \quad\text{và}\quad \sin\theta = \frac{b}{|z|}. $$
:::

::: lean def:polar-argument
:::

Vậy $\theta$ là một acgumen của $z$ khi tia đi từ $0$ theo góc $\theta$ đi qua $z$. Mỗi $z \ne 0$ đều có một acgumen, vì $z/|z|$ là một điểm của đường tròn đơn vị, và mỗi điểm của đường tròn đơn vị có dạng $\cos\theta + i\sin\theta$ với một góc $\theta$ nào đó. Số $0$ không có acgumen: nó không có hướng.

Acgumen không duy nhất. Sin và côsin không đổi khi ta cộng thêm $2\pi$ vào góc, nên cùng với $\theta$, các số $\theta + 2\pi$, $\theta - 2\pi$, $\theta + 4\pi$, v.v., cũng là acgumen (@fig:polar-argument). Ngược lại, hai góc có cùng sin và cùng côsin cho cùng một điểm của đường tròn đơn vị, nên chúng hơn kém nhau một số nguyên vòng. Vậy các acgumen của $z$ đúng là các số $\theta + 2\pi k$, trong đó $k$ là một số nguyên.

::: figure fig:polar-argument {fig=s23-polar-argument width=0.95}
Ba acgumen của $z = -1 + \sqrt{3}\,i$. (a) Phép quay một góc $2\pi/3$. (b) Quay thêm một vòng nữa, $2\pi/3 + 2\pi$. (c) Phép quay cùng chiều kim đồng hồ $-4\pi/3$. Cả ba phép quay đều dừng trên cùng một tia.
:::

## Acgumen chính

Để mỗi $z$ ứng với một số duy nhất, ta chọn một acgumen.

::: definition def:polar-principal-argument (Acgumen chính)
Cho $z \ne 0$. Ta gọi **acgumen chính** của $z$, ký hiệu $\arg z$, là acgumen $\theta$ của $z$ thỏa mãn $-\pi < \theta \le \pi$.
:::

::: lean def:polar-principal-argument
:::

Có đúng một acgumen như vậy. Các acgumen của $z$ cách nhau $2\pi$, còn khoảng $(-\pi, \pi]$ có độ dài $2\pi$ và chỉ chứa một trong hai đầu mút của nó. Nửa mặt phẳng trên cho các acgumen chính từ $0$ đến $\pi$, và nửa mặt phẳng dưới cho các acgumen chính nằm giữa $-\pi$ và $0$. Trên phần âm của trục thực, acgumen chính là $\pi$, không phải $-\pi$.

::: example ex:polar-four-quadrants
Bốn số nằm trên các trục có $\arg 1 = 0$, $\arg i = \pi/2$, $\arg(-1) = \pi$ và $\arg(-i) = -\pi/2$.

Bốn số $\pm 2 \pm 2i$ có môđun $2\sqrt{2}$, và mỗi số nằm trên một đường phân giác của các trục (@fig:polar-quadrants). Vậy $\arg(2 + 2i) = \pi/4$ và $\arg(-2 + 2i) = 3\pi/4$. Ở nửa mặt phẳng dưới, ta quay cùng chiều kim đồng hồ: $\arg(-2 - 2i) = -3\pi/4$ và $\arg(2 - 2i) = -\pi/4$.
:::

::: figure fig:polar-quadrants {fig=s23-polar-quadrants width=0.55}
Các acgumen chính của $\pm 2 \pm 2i$. Phía trên trục thực chúng dương, phía dưới trục thực chúng âm. Trên phần âm của trục thực, được tô màu, acgumen chính là $\pi$.
:::

## Tính acgumen chính

Với $z = a + bi$ và $a \ne 0$, mỗi acgumen $\theta$ thỏa mãn $\tan\theta = \sin\theta / \cos\theta = b/a$. Hàm arctan cho một góc có tang này, nằm giữa $-\pi/2$ và $\pi/2$. Đó là góc đúng chỉ khi $z$ nằm bên phải trục ảo.

::: proposition prop:polar-arg-formula (Acgumen chính tính từ arctan)
Cho $z = a + bi$ với $z \ne 0$. Khi đó
$$ \arg z = \begin{cases} \arctan(b/a) & \text{nếu } a > 0, \\ \arctan(b/a) + \pi & \text{nếu } a < 0 \text{ và } b \ge 0, \\ \arctan(b/a) - \pi & \text{nếu } a < 0 \text{ và } b < 0, \\ \pi/2 & \text{nếu } a = 0 \text{ và } b > 0, \\ -\pi/2 & \text{nếu } a = 0 \text{ và } b < 0. \end{cases} $$ {#eq:polar-arg-formula}
:::

::: lean prop:polar-arg-formula
:::

Hướng chứng minh: trước hết chứng minh trường hợp $a > 0$ bằng đẳng thức $1 + \tan^2\theta = 1/\cos^2\theta$. Sau đó suy ra trường hợp $a < 0$ từ $-z$, là số nằm bên phải trục ảo.

::: proof
Cho $a > 0$ và $\theta = \arctan(b/a)$. Khi đó $-\pi/2 < \theta < \pi/2$, nên $\cos\theta > 0$, và
$$ \cos\theta = \frac{1}{\sqrt{1 + \tan^2\theta}} = \frac{1}{\sqrt{1 + b^2/a^2}} = \frac{a}{\sqrt{a^2 + b^2}} = \frac{a}{|z|}. $$
Ngoài ra $\sin\theta = \tan\theta\cos\theta = (b/a)(a/|z|) = b/|z|$. Vậy $\theta$ là một acgumen của $z$, và nó nằm trong $(-\pi, \pi]$.

Cho $a < 0$. Số $-z = -a - bi$ có phần thực dương $-a$, và $(-b)/(-a) = b/a$. Theo trường hợp thứ nhất, $\theta = \arctan(b/a)$ là một acgumen của $-z$. Vì $\cos(\theta \pm \pi) = -\cos\theta$ và $\sin(\theta \pm \pi) = -\sin\theta$, cả $\theta + \pi$ và $\theta - \pi$ đều là acgumen của $z$. Nếu $b \ge 0$ thì $b/a \le 0$, nên $-\pi/2 < \theta \le 0$ và $\theta + \pi$ nằm trong $(\pi/2, \pi]$. Nếu $b < 0$ thì $b/a > 0$, nên $0 < \theta < \pi/2$ và $\theta - \pi$ nằm trong $(-\pi, -\pi/2)$.

Cho $a = 0$. Khi đó $z = bi$, và $\cos\theta = 0$ cùng với $\sin\theta = b/|b|$ cho $\theta = \pi/2$ khi $b > 0$ và $\theta = -\pi/2$ khi $b < 0$.
:::

::: example ex:polar-arg-compute
Với $z = -3 + 4i$ ta có $a < 0$ và $b \ge 0$, nên $\arg z = \arctan(-4/3) + \pi \approx -0.927 + 3.142 = 2.214$, khoảng $126.9^\circ$. Với $z = -3 - 4i$ ta có $a < 0$ và $b < 0$, nên $\arg z = \arctan(4/3) - \pi \approx 0.927 - 3.142 = -2.214$.
:::

::: pitfall pit:polar-arg-range (Miền giá trị của acgumen)
Ba lỗi bắt nguồn từ miền $(-\pi, \pi]$.

1. Một số sách và máy tính cầm tay dùng miền $[0, 2\pi)$ thay cho miền này. Theo miền đó $\arg(-i) = 3\pi/2$, còn trong cuốn sách này $\arg(-i) = -\pi/2$. Cả hai góc cho cùng một tia. Hãy luôn nói rõ bạn dùng miền nào.
2. Hàm arctan chỉ cho các góc nằm giữa $-\pi/2$ và $\pi/2$. Với $-1 - i$ ta có $b/a = 1$ và $\arctan 1 = \pi/4$, nhưng $-1 - i$ nằm ở góc phần tư thứ ba, và $\arg(-1 - i) = -3\pi/4$ (@fig:polar-arctan). Hãy xác định góc phần tư trước, rồi mới dùng @eq:polar-arg-formula.
3. Tổng $\arg z + \arg w$ có thể ra ngoài miền đó. Khi ấy nó không phải là $\arg(zw)$, dù nó là một acgumen của $zw$. @rem:polar-arg-product ở Mục 3 đưa ra một ví dụ và quy tắc đúng.
:::

::: figure fig:polar-arctan {fig=s23-polar-arctan width=0.5}
Các số $1 + i$ và $-1 - i$ nằm trên cùng một đường thẳng qua $0$, nên cả hai đều có $b/a = 1$. Hàm arctan cho $\pi/4$ với cả hai, nhưng $\arg(-1 - i) = -3\pi/4$.
:::

::: check chk:polar-argument
1. Tìm $\arg(3i)$, $\arg(-5)$ và $\arg(1 - i)$.
2. Tìm $\arg(-1 + \sqrt{3}\,i)$.
3. Một người bạn viết $\arg(-2) = -\pi$. Điều này có đúng không?
4. Cho ba acgumen khác nhau của $i$.
:::
