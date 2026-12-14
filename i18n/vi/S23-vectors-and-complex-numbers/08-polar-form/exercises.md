---
title: Bài tập
source: content/S23-vectors-and-complex-numbers/08-polar-form/exercises.md
source_hash: "012905fd"
translator: agent
reviewed_by: ""
---

::: exercise exr:polar-args-basic {level=1}
Tìm acgumen chính. Trước hết hãy vẽ từng số.

(a) $4$ (b) $-4i$ (c) $-3 + 3i$ (d) $\sqrt{3} - i$ (e) $-1 - \sqrt{3}\,i$
:::

::: exercise exr:polar-to-cartesian {level=1}
Viết dưới dạng $a + bi$.

(a) $2\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$ (b) $3(\cos\pi + i\sin\pi)$ (c) $4\left(\cos\left(-\frac{\pi}{6}\right) + i\sin\left(-\frac{\pi}{6}\right)\right)$ (d) $\cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3}$
:::

::: exercise exr:polar-to-polar {level=1}
Viết dưới dạng lượng giác với acgumen chính.

(a) $5i$ (b) $-2$ (c) $1 - i$ (d) $-1 + \sqrt{3}\,i$ (e) $-3\sqrt{3} - 3i$
:::

::: exercise exr:polar-multiply-basic {level=1}
Cho $z = 2\left(\cos\frac{\pi}{12} + i\sin\frac{\pi}{12}\right)$ và $w = 4\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$. Tính $zw$ và $w/z$ ở dạng lượng giác, rồi ở dạng $a + bi$.
:::

::: exercise exr:polar-times-i-basic {level=1}
Cho $z = 2 + 5i$. Tính $iz$, $-z$ và $-iz$, rồi vẽ bốn số này. Mô tả mỗi phép nhân như một phép quay.
:::

::: exercise exr:polar-arg-traps {level=2}
Bài tập này luyện tập @pit:polar-arg-range.

(a) Cho biết $\arg(-i)$ và $\arg(-1 - i)$ theo cuốn sách này, và theo một cuốn sách dùng miền $[0, 2\pi)$.

(b) Nam tính $\arg(-2 - 2\sqrt{3}\,i) = \arctan\sqrt{3} = \pi/3$. Hãy giải thích cho Nam lỗi sai, và tìm giá trị đúng.

(c) Cho $z = w = -\sqrt{3} + i$. Tính $\arg z + \arg w$, tích $zw$, và $\arg(zw)$. Hai góc này cách nhau bội nào của $2\pi$?

(d) Với những $z \ne 0$ nào thì $\arg \overline{z} \ne -\arg z$?
:::

::: exercise exr:polar-not-polar {level=2}
Mỗi biểu thức sau không phải là dạng lượng giác. Hãy viết lại nó thành dạng lượng giác với acgumen chính.

(a) $-3\left(\cos\frac{\pi}{5} + i\sin\frac{\pi}{5}\right)$ (b) $2\left(\cos\frac{\pi}{7} - i\sin\frac{\pi}{7}\right)$ (c) $4\left(\sin\frac{\pi}{3} + i\cos\frac{\pi}{3}\right)$
:::

::: exercise exr:polar-exact-cos {level=2}
Tính $(\sqrt{3} + i)(1 + i)$ theo hai cách: nhân ra, và dùng dạng lượng giác. Suy ra giá trị đúng của $\cos\frac{5\pi}{12}$ và $\sin\frac{5\pi}{12}$.
:::

::: exercise exr:polar-modulus-product {level=2}
Không nhân ra, hãy tính
$$ \left| \frac{(1 + 2i)^3 (3 - 4i)}{(2 - i)^2} \right|. $$
:::

::: exercise exr:polar-rotate-point {level=2}
Quay $z = 4 + i$ quanh $c = 1 + 2i$ một góc (a) $\pi/2$, (b) $\pi$, (c) $\pi/3$. Kiểm tra từng đáp số: khoảng cách đến $c$ phải vẫn bằng $\sqrt{10}$.
:::

::: exercise exr:polar-square {level=2}
Các điểm $a = 1 + i$ và $b = 4 + 2i$ là hai đỉnh kề nhau của một hình vuông. Tìm hai đỉnh còn lại của cả hai hình vuông có cạnh $ab$. Vẽ các hình vuông đó.
:::

::: exercise exr:polar-region {level=2}
Tô đậm tập hợp các điểm $z$ trong mặt phẳng phức.

(a) $\arg z = \pi/3$ (b) $\pi/4 \le \arg z \le 3\pi/4$ và $1 \le |z| \le 2$ (c) $\arg z > \pi/2$

Ở câu (a), hãy giải thích vì sao tập hợp đó là một tia chứ không phải cả một đường thẳng.
:::

::: exercise exr:polar-arg-sum-rule {level=3}
Cho $\operatorname{Re} z > 0$ và $\operatorname{Re} w > 0$. Chứng minh rằng $\arg(zw) = \arg z + \arg w$. Tìm một ví dụ với $\operatorname{Re} z > 0$ và $\operatorname{Re} w < 0$ mà quy tắc này sai.
:::

::: exercise exr:polar-two-rotations {level=3}
Trước hết quay mặt phẳng quanh $0$ một góc $\pi/2$, rồi quay nó quanh $1$ một góc $\pi/2$.

(a) Chứng minh rằng hai phép quay này kết hợp lại biến $z$ thành $-z + (1 - i)$.

(b) Chứng minh rằng đây là phép quay nửa vòng quanh một điểm, và tìm điểm đó.
:::

::: exercise exr:polar-equilateral-test {level=3}
Cho $z$ và $w$ là các số phức khác $0$. Chứng minh rằng tam giác có các đỉnh $0$, $z$, $w$ là tam giác đều khi và chỉ khi $z^2 - zw + w^2 = 0$.
:::

::: exercise exr:polar-cosine-rule {level=3}
Cho $z = r(\cos\alpha + i\sin\alpha)$ và $w = s(\cos\beta + i\sin\beta)$. Chứng minh rằng
$$ |z + w|^2 = r^2 + s^2 + 2rs\cos(\alpha - \beta). $$
Đây là kết quả nào của Chương 3?
:::

::: exercise exr:polar-arctan-sum {level=3}
Tính $(2 + i)(3 + i)$ và dùng @thm:polar-product để chứng minh rằng
$$ \arctan\frac{1}{2} + \arctan\frac{1}{3} = \frac{\pi}{4}. $$
:::

::: exercise exr:polar-napoleon {level=4 source=coxeter1967}
Trên mỗi cạnh của một tam giác, dựng ra phía ngoài một tam giác đều. Chứng minh rằng tâm của ba tam giác đều này là các đỉnh của một tam giác đều. Đây là định lý Napoleon.
:::

## Cùng thảo luận

1. Máy tính cầm tay của bạn cho góc trong $(-180^\circ, 180^\circ]$, còn máy của một người bạn cho góc trong $[0^\circ, 360^\circ)$. Hãy thảo luận khi nào hai đáp số khác nhau, và cách đổi đáp số này sang đáp số kia.
2. Giải thích vì sao số $0$ không có acgumen, và vì sao trong mỗi phát biểu về $\arg z$ ta phải viết $z \ne 0$.
3. Giải thích cho một người bạn vì sao phép nhân với $i$ là phép quay một phần tư vòng. Hãy đưa ra một lý do dùng dạng lượng giác và một lý do dùng các thành phần $i(a + bi) = -b + ai$.
4. Dự án: vẽ một tam giác trên giấy kẻ ô, nhân các đỉnh của nó với $1 + 2i$, rồi vẽ ảnh. Đo góc quay và hệ số co giãn, rồi so sánh chúng với $\arg(1 + 2i)$ và $|1 + 2i|$.
