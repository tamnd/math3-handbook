---
title: Các phép quay của mặt phẳng
source: content/S23-vectors-and-complex-numbers/08-polar-form/04-rotations.md
source_hash: "f51dc70a"
translator: agent
reviewed_by: ""
---

Một phép quay của mặt phẳng quay mỗi điểm quanh một tâm cố định một góc cố định. Khoảng cách đến tâm không đổi. Các phép quay quanh $0$ là các phép nhân, còn các phép quay quanh những tâm khác cần thêm một bước.

## Phép quay quanh gốc tọa độ

Cho $u = \cos\alpha + i\sin\alpha$. Khi đó $|u| = 1$ và $\arg u$ sai khác $\alpha$ một bội của $2\pi$. Theo @thm:polar-product, phép nhân với $u$ quay mỗi $z$ quanh $0$ một góc $\alpha$, và không co giãn. Vậy phép quay quanh $0$ một góc $\alpha$ là
$$ z \mapsto uz, \qquad u = \cos\alpha + i\sin\alpha. $$
Thực hiện liên tiếp hai phép quay quanh $0$, một góc $\alpha$ rồi một góc $\beta$, ta được phép quay một góc $\alpha + \beta$. Viết bằng số: $(\cos\beta + i\sin\beta)(\cos\alpha + i\sin\alpha) = \cos(\alpha + \beta) + i\sin(\alpha + \beta)$.

::: example ex:polar-rotate-origin
Quay $z = 4 + 2i$ quanh $0$ một góc $\pi/3$. Với $u = \frac{1}{2} + \frac{\sqrt{3}}{2}\,i$,
$$ uz = \left(\tfrac{1}{2} + \tfrac{\sqrt{3}}{2}\,i\right)(4 + 2i) = (2 - \sqrt{3}) + (1 + 2\sqrt{3})i. $$
Kiểm tra: $|uz|^2 = (2 - \sqrt{3})^2 + (1 + 2\sqrt{3})^2 = 7 - 4\sqrt{3} + 13 + 4\sqrt{3} = 20 = |z|^2$.
:::

## Phép quay quanh một tâm bất kỳ

Để quay quanh một điểm $c$, ta dời $c$ về $0$, quay quanh $0$, rồi dời $0$ trở lại $c$ (@fig:polar-rotate-about).

::: proposition prop:polar-rotate-about (Phép quay quanh một tâm)
Phép quay tâm $c$ góc $\alpha$ biến $z$ thành
$$ z' = c + u(z - c), \qquad u = \cos\alpha + i\sin\alpha. $$ {#eq:polar-rotate-about}
:::

::: proof
Phép quay giữ nguyên khoảng cách đến $c$ và quay mũi tên từ $c$ đến $z$ một góc $\alpha$. Mũi tên từ $c$ đến $z$ là số phức $z - c$, và mũi tên từ $c$ đến $z'$ là $z' - c$. Vậy $z' - c$ là ảnh của $z - c$ qua phép quay quanh $0$ một góc $\alpha$, tức là $z' - c = u(z - c)$.
:::

::: lean prop:polar-rotate-about
:::

::: figure fig:polar-rotate-about {fig=s23-polar-rotate-about width=0.95}
Phép quay tâm $c = 3 + 2i$ góc $\pi/2$, áp dụng cho $z = 5 + 3i$. (a) Dời $c$ về $0$: $z - c = 2 + i$. (b) Quay quanh $0$: $i(z - c) = -1 + 2i$. (c) Dời $0$ trở lại $c$: $z' = c + i(z - c) = 2 + 4i$.
:::

::: example ex:polar-rotate
Quay $z = 5 + 3i$ quanh $c = 3 + 2i$ một góc $\pi/2$. Ở đây $u = i$, $z - c = 2 + i$ và $i(2 + i) = -1 + 2i$. Vậy $z' = 3 + 2i + (-1 + 2i) = 2 + 4i$. Kiểm tra: $|z' - c| = |-1 + 2i| = \sqrt{5} = |z - c|$.
:::

Phép quay nửa vòng quanh $c$, với $u = -1$, biến $z$ thành $c - (z - c) = 2c - z$. Đó là phép đối xứng qua điểm $c$, và $c$ là trung điểm của $z$ và $2c - z$.

## Hình vuông và tam giác đều

Các phép quay cho ta nhanh chóng các đỉnh của những hình đều.

::: example ex:polar-equilateral
Cho $a = 1 + i$ và $b = 4 + 2i$. Tìm đỉnh thứ ba $c$ của một tam giác đều có cạnh $ab$.

Cạnh từ $a$ đến $c$ là ảnh của cạnh từ $a$ đến $b$ qua phép quay quanh $a$ một góc $\pi/3$. Với $u = \frac{1}{2} + \frac{\sqrt{3}}{2}\,i$ và $b - a = 3 + i$,
$$ c = a + u(b - a) = 1 + i + \left(\tfrac{3 - \sqrt{3}}{2} + \tfrac{1 + 3\sqrt{3}}{2}\,i\right) = \frac{5 - \sqrt{3}}{2} + \frac{3 + 3\sqrt{3}}{2}\,i. $$
Phép quay một góc $-\pi/3$ cho tam giác thứ hai, nằm ở phía bên kia của $ab$: $c' = a + \overline{u}(b - a)$ (@fig:polar-equilateral).
:::

::: figure fig:polar-equilateral {fig=s23-polar-equilateral width=0.5}
Hai tam giác đều có chung cạnh từ $a = 1 + i$ đến $b = 4 + 2i$. Đỉnh thứ ba là $c = a + u(b - a)$ hoặc $c' = a + \overline{u}(b - a)$, với $u = \cos\frac{\pi}{3} + i\sin\frac{\pi}{3}$.
:::

Với một hình vuông có cạnh $ab$, ta quay một góc $\pi/2$ thay vào đó. Đỉnh kề với $b$ là $b + i(b - a)$, và đỉnh kề với $a$ là $a + i(b - a)$. @exr:polar-square yêu cầu tìm cả hai hình vuông.

Ở Chương 3, ta kiểm tra góc vuông bằng tích vô hướng. Ở đây góc vuông là một thừa số $i$: với các điểm $p$ và $q$ khác $c$, góc $pcq$ là góc vuông khi và chỉ khi $q - c = t\,i\,(p - c)$ với một số thực $t \ne 0$. Ở Chương 10, các đỉnh của một đa giác đều có tâm $0$ là các lũy thừa của một số có môđun bằng $1$.

::: check chk:polar-rotations
1. Quay $3$ quanh $0$ một góc $\pi/3$.
2. Quay $2 + i$ quanh $1$ một góc $\pi$.
3. Đoạn thẳng từ $0$ đến $2$ là một cạnh của một hình vuông nằm phía trên trục thực. Tìm hai đỉnh còn lại của nó.
:::
