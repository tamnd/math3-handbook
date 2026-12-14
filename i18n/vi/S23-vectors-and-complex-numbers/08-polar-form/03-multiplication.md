---
title: Phép nhân là quay và co giãn
source: content/S23-vectors-and-complex-numbers/08-polar-form/03-multiplication.md
source_hash: "16be31a5"
translator: agent
reviewed_by: ""
---

Ở Chương 6, ta nhân $a + bi$ với $c + di$ theo quy tắc $i^2 = -1$. Kết quả $(ac - bd) + (ad + bc)i$ không có hình ảnh rõ ràng nào. Ở dạng lượng giác, tích trở nên đơn giản.

::: theorem thm:polar-product (Tích ở dạng lượng giác)
Cho $z = r(\cos\alpha + i\sin\alpha)$ và $w = s(\cos\beta + i\sin\beta)$. Khi đó
$$ zw = rs\big(\cos(\alpha + \beta) + i\sin(\alpha + \beta)\big). $$ {#eq:polar-product}
:::

Hướng chứng minh: nhân ra, rồi nhận ra hai công thức cộng @eq:polar-addition trong phần thực và trong phần ảo.

::: proof
Theo quy tắc nhân,
$$ zw = rs\big[(\cos\alpha\cos\beta - \sin\alpha\sin\beta) + i(\sin\alpha\cos\beta + \cos\alpha\sin\beta)\big]. $$
Theo @eq:polar-addition, phần thực trong ngoặc vuông là $\cos(\alpha + \beta)$, và phần ảo là $\sin(\alpha + \beta)$.
:::

::: lean thm:polar-product
:::

Vậy để nhân hai số phức, ta nhân các môđun và cộng các acgumen. Vì $rs > 0$, @eq:polar-product là một dạng lượng giác của $zw$, và ta đọc ra được hai điều.

::: corollary cor:polar-mod-arg (Môđun và acgumen của một tích)
Với các số phức $z \ne 0$ và $w \ne 0$:

1. $|zw| = |z|\,|w|$;
2. nếu $\alpha$ là một acgumen của $z$ và $\beta$ là một acgumen của $w$ thì $\alpha + \beta$ là một acgumen của $zw$.
:::

::: lean cor:polar-mod-arg
:::

Điều thứ nhất cũng đúng khi $z = 0$ hoặc $w = 0$, vì khi đó cả hai vế đều bằng $0$.

## Hình ảnh của phép nhân

Cố định $w = s(\cos\beta + i\sin\beta)$ và nhân mỗi số phức $z$ với $w$. Môđun của $z$ được nhân với $s$, và acgumen tăng thêm $\beta$. Vậy phép nhân với $w$ quay mặt phẳng quanh $0$ một góc $\beta$, và nhân mỗi khoảng cách đến $0$ với hệ số $s = |w|$ (@fig:polar-product).

::: figure fig:polar-product {fig=s23-polar-product width=0.95}
Phép nhân với $w = 1 + \sqrt{3}\,i$, trong đó $|w| = 2$ và $\arg w = \pi/3$, áp dụng cho $z = 1 + i$. (a) Hai số. (b) Quay $z$ quanh $0$ một góc $\pi/3$. (c) Giãn kết quả theo hệ số $2$. Điểm cuối cùng là $zw = (1 - \sqrt{3}) + (1 + \sqrt{3})i$.
:::

::: example ex:polar-product
Cho $z = 1 + i = \sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$ và $w = 1 + \sqrt{3}\,i = 2\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right)$. Theo @thm:polar-product,
$$ zw = 2\sqrt{2}\left(\cos\frac{7\pi}{12} + i\sin\frac{7\pi}{12}\right). $$
Nhân ra, ta được $zw = 1 + \sqrt{3}\,i + i - \sqrt{3} = (1 - \sqrt{3}) + (1 + \sqrt{3})i$. So sánh các phần thực: $2\sqrt{2}\cos\frac{7\pi}{12} = 1 - \sqrt{3}$. Như vậy ta đã tìm được giá trị đúng $\cos 105^\circ = \frac{1 - \sqrt{3}}{2\sqrt{2}} = \frac{\sqrt{2} - \sqrt{6}}{4}$.
:::

Số $i = \cos\frac{\pi}{2} + i\sin\frac{\pi}{2}$ có môđun bằng $1$. Vậy phép nhân với $i$ là phép quay một phần tư vòng quanh $0$, không co giãn (@fig:polar-times-i). Theo thành phần, $i(a + bi) = -b + ai$. Đây chính là phép quay $(a, b)$ thành $(-b, a)$ ở @sec:angle của Chương 3. Tương tự, phép nhân với $-1$ là phép quay nửa vòng, và phép nhân với $-i$ là phép quay một phần tư vòng cùng chiều kim đồng hồ.

::: figure fig:polar-times-i {fig=s23-polar-times-i width=0.5}
Phép nhân với $i$ là phép quay một phần tư vòng: $z = 3 + i$, $iz = -1 + 3i$, $i^2 z = -3 - i$ và $i^3 z = 1 - 3i$. Bốn lần quay một phần tư vòng cho $i^4 z = z$.
:::

Phép nhân với một số thực dương $s$ chỉ co giãn, vì $\arg s = 0$. Phép nhân với một số có môđun bằng $1$ chỉ quay.

::: remark rem:polar-similar
Phép nhân với $z$ biến $0$ thành $0$, $1$ thành $z$ và $w$ thành $zw$. Vì nó quay và co giãn toàn bộ mặt phẳng, tam giác có các đỉnh $0$, $1$, $w$ và tam giác có các đỉnh $0$, $z$, $zw$ đồng dạng với nhau (@fig:polar-similar-triangles). Từ đó ta dựng được tích bằng thước và compa: trên cạnh đi từ $0$ đến $z$, dựng một tam giác đồng dạng với tam giác $0$, $1$, $w$.
:::

::: figure fig:polar-similar-triangles {fig=s23-polar-similar-triangles width=0.45}
Tam giác $0$, $1$, $w$ với $w = 1 + i$, và ảnh $0$, $z$, $zw$ của nó qua phép nhân với $z = 2 + i$. Mỗi cạnh được quay một góc $\theta = \arg z$ và giãn theo hệ số $|z| = \sqrt{5}$.
:::

## Thương

Phép chia là phép nhân với số nghịch đảo, nên nó chia các môđun và trừ các acgumen.

::: proposition prop:polar-quotient (Thương ở dạng lượng giác)
Cho $z = r(\cos\alpha + i\sin\alpha)$ và $w = s(\cos\beta + i\sin\beta)$. Khi đó
$$ \frac{1}{w} = \frac{1}{s}\big(\cos(-\beta) + i\sin(-\beta)\big) \quad\text{và}\quad \frac{z}{w} = \frac{r}{s}\big(\cos(\alpha - \beta) + i\sin(\alpha - \beta)\big). $$
:::

::: proof
Theo @thm:polar-product, tích của $w$ với vế phải thứ nhất là $s \cdot \frac{1}{s}(\cos 0 + i\sin 0) = 1$. Vậy vế phải thứ nhất là $1/w$. Khi đó $z/w = z \cdot (1/w)$, và @thm:polar-product cho công thức thứ hai.
:::

::: lean prop:polar-quotient
:::

Chẳng hạn, $\dfrac{1 + \sqrt{3}\,i}{1 + i} = \dfrac{2}{\sqrt{2}}\left(\cos\left(\dfrac{\pi}{3} - \dfrac{\pi}{4}\right) + i\sin\left(\dfrac{\pi}{3} - \dfrac{\pi}{4}\right)\right) = \sqrt{2}\left(\cos\dfrac{\pi}{12} + i\sin\dfrac{\pi}{12}\right)$.

## Acgumen chính của một tích

@cor:polar-mod-arg nói rằng $\arg z + \arg w$ là một acgumen của $zw$. Nó không nói rằng đó là acgumen chính.

::: remark rem:polar-arg-product
Cho $z = w = -1 + i$. Khi đó $\arg z + \arg w = 3\pi/4 + 3\pi/4 = 3\pi/2$, lớn hơn $\pi$. Tích là $zw = (-1 + i)^2 = -2i$, và $\arg(zw) = -\pi/2$ (@fig:polar-arg-sum). Hai góc này hơn kém nhau $2\pi$. Quy tắc đúng là
$$ \arg(zw) = \arg z + \arg w + 2\pi k, $$
trong đó số nguyên $k$ bằng $-1$, $0$ hoặc $1$, được chọn sao cho vế phải nằm trong $(-\pi, \pi]$. Tổng $\arg z + \arg w$ nằm giữa $-2\pi$ và $2\pi$, nên luôn có một trong ba giá trị này của $k$ thỏa mãn.
:::

::: figure fig:polar-arg-sum {fig=s23-polar-arg-sum width=0.45}
Với $z = w = -1 + i$, tổng các acgumen chính là $3\pi/2$, còn tích $zw = -2i$ có $\arg(zw) = -\pi/2$. Hai góc này dừng trên cùng một tia.
:::

Trong Mathlib, cùng sự kiện này được phát biểu cho các góc lấy theo môđulô $2\pi$: acgumen của một tích bằng tổng các acgumen khi coi là góc, nhưng không bằng khi coi là số thực.

::: check chk:polar-product
1. Tính $2\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right) \cdot 3\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right)$.
2. Không nhân ra, hãy tìm $|(3 + 4i)(5 - 12i)|$.
3. Mô tả phép nhân với $-2$ và với $3i$ như một phép quay kèm một phép co giãn.
4. Cho $z = w = -i$. Tìm $\arg z + \arg w$ và $\arg(zw)$.
:::
