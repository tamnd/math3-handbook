---
title: Môđun
source: content/S23-vectors-and-complex-numbers/07-complex-plane/02-modulus.md
source_hash: "e313be77"
translator: agent
reviewed_by: ""
---

Theo định lý Pythagoras (@prop:coord-length), điểm $z = a + bi$ cách 0 một khoảng $\sqrt{a^2 + b^2}$. Khoảng cách này là độ lớn của một số phức.

::: definition def:plane-modulus (Môđun)
Ta gọi **môđun** của số phức $z = a + bi$ là số thực
$$ |z| = \sqrt{a^2 + b^2}. $$
Đó là khoảng cách từ $0$ đến điểm $z$, và là [[length>|độ dài]] của vectơ $(a, b)$.
:::

::: lean def:plane-modulus
:::

Chẳng hạn $|3 + 4i| = \sqrt{9 + 16} = 5$ (@fig:plane-modulus (a)), $|-5 + 12i| = 13$, $|-2i| = 2$ và $|1 + i| = \sqrt{2}$. Với một số thực $a = a + 0i$, môđun là $\sqrt{a^2}$, tức là giá trị tuyệt đối của $a$. Vậy khi $z$ là số thực, ký hiệu $|z|$ vẫn mang nghĩa như trước.

::: pitfall pit:plane-modulus-i (Không có $i$ dưới dấu căn)
$|3 + 4i|$ không bằng $\sqrt{3^2 + (4i)^2} = \sqrt{9 - 16}$. Công thức dùng phần ảo, mà phần ảo là số thực 4 (@pit:cx-imaginary-part). Môđun không bao giờ âm, và môđun chỉ bằng 0 khi $z = 0$.
:::

Các số phức không có thứ tự (@pit:cx-no-order), nhưng môđun của chúng là số thực nên có thứ tự. Vì vậy $|1 + 2i| < |3 + 4i|$ là có nghĩa: điểm $1 + 2i$ gần 0 hơn. Nhiều số có cùng môđun. Mọi điểm có $|z| = 5$ đều nằm trên đường tròn tâm 0 bán kính 5.

## Các quy tắc của môđun

::: proposition prop:plane-modulus-rules (Các quy tắc của môđun)
Với mọi số phức $z$ và $w$:

(a) $|z|^2 = z\overline{z}$;

(b) $|\overline{z}| = |z|$ và $|-z| = |z|$;

(c) $|zw| = |z|\,|w|$;

(d) $\left|\frac{z}{w}\right| = \frac{|z|}{|w|}$ nếu $w \ne 0$;

(e) $|\operatorname{Re} z| \le |z|$ và $|\operatorname{Im} z| \le |z|$.
:::

::: proof
Cho $z = a + bi$. (a) Theo @prop:cx-conj-rules (b), $z\overline{z} = a^2 + b^2 = |z|^2$. (b) $\overline{z} = a - bi$ và $-z = -a - bi$, mà bình phương của $\pm a$ và $\pm b$ là $a^2$ và $b^2$.

(c) Theo (a) và @prop:cx-conj-rules (c), $|zw|^2 = zw\,\overline{zw} = z\overline{z}\,w\overline{w} = |z|^2 |w|^2$. Cả $|zw|$ và $|z|\,|w|$ đều không âm, nên chúng bằng nhau.

(d) Theo (c), $|w| \left|\frac{z}{w}\right| = \left|w \cdot \frac{z}{w}\right| = |z|$. Chia cho $|w| > 0$.

(e) $a^2 \le a^2 + b^2$ và $b^2 \le a^2 + b^2$. Lấy căn bậc hai.
:::

::: lean prop:plane-modulus-rules
:::

Quy tắc (c) giúp tiết kiệm công sức. Không cần khai triển, ta có $|(1 + 2i)^4| = |1 + 2i|^4 = (\sqrt{5})^4 = 25$. Kiểm tra: $(1 + 2i)^2 = -3 + 4i$ và $(-3 + 4i)^2 = -7 - 24i$, và $\sqrt{49 + 576} = 25$. Theo quy tắc (d), $\left|\frac{3 + 4i}{5 - 12i}\right| = \frac{5}{13}$.

::: example ex:plane-sqrt
Tìm các căn bậc hai của $8 - 6i$.

Giả sử $(x + yi)^2 = 8 - 6i$. So sánh các phần, ta được $x^2 - y^2 = 8$ và $2xy = -6$. Quy tắc (c) cho phương trình thứ ba: $|x + yi|^2 = |8 - 6i| = 10$, nên $x^2 + y^2 = 10$. Cộng và trừ hai phương trình: $x^2 = 9$ và $y^2 = 1$. Vì $xy = -3 < 0$ nên $x$ và $y$ trái dấu. Các căn bậc hai là $3 - i$ và $-3 + i$. Kiểm tra: $(3 - i)^2 = 9 - 6i - 1 = 8 - 6i$.
:::

Đây là cách nhanh hơn mà @sec:quadratics đã hứa: môđun cho ngay $x^2 + y^2$, không cần đến phương trình bậc 4.

## Khoảng cách

Mũi tên từ điểm $w$ đến điểm $z$ là vectơ của $z - w$ (Mục 1). Độ dài của nó là khoảng cách giữa hai điểm. Vậy với $z = a + bi$ và $w = c + di$,
$$ \text{khoảng cách giữa } z \text{ và } w = |z - w| = \sqrt{(a - c)^2 + (b - d)^2}. $$ {#eq:plane-distance}
Đây là công thức khoảng cách của Chương 2 (@eq:coord-distance). Vì $|w - z| = |-(z - w)| = |z - w|$ nên thứ tự của hai điểm không quan trọng.

::: figure fig:plane-modulus {fig=s23-plane-modulus width=0.85}
(a) Môđun của $z = 3 + 4i$ là cạnh huyền của một tam giác vuông có hai cạnh góc vuông bằng 3 và 4. (b) Khoảng cách giữa $z = 1 + 4i$ và $w = 5 + i$ là $|z - w| = |-4 + 3i| = 5$.
:::

## Bất đẳng thức tam giác

Ba điểm $0$, $z$ và $z + w$ là ba đỉnh của một tam giác có độ dài các cạnh là $|z|$, $|w|$ và $|z + w|$ (@fig:plane-triangle). Một cạnh của tam giác không dài hơn tổng hai cạnh còn lại, như Chương 1 đã nhận xét đối với vectơ. Với số phức, ta có thể chứng minh điều này bằng tính toán.

::: theorem thm:plane-triangle (Bất đẳng thức tam giác)
Với mọi số phức $z$ và $w$,
$$ |z + w| \le |z| + |w|. $$ {#eq:plane-triangle}
Dấu bằng xảy ra khi và chỉ khi $z = 0$, hoặc $w = tz$ với một số thực $t \ge 0$.
:::

::: proof
Theo @prop:plane-modulus-rules (a) và @prop:cx-conj-rules (c),
$$ |z + w|^2 = (z + w)(\overline{z} + \overline{w}) = |z|^2 + |w|^2 + \overline{z}w + z\overline{w}. $$
Số $z\overline{w}$ là số phức liên hợp của $\overline{z}w$, nên tổng của hai số hạng cuối bằng $2\operatorname{Re}(\overline{z}w)$. Theo các quy tắc (e), (c) và (b), $\operatorname{Re}(\overline{z}w) \le |\overline{z}w| = |z|\,|w|$. Vậy
$$ |z + w|^2 \le |z|^2 + |w|^2 + 2|z|\,|w| = (|z| + |w|)^2, $$
và lấy căn bậc hai, ta được @eq:plane-triangle. Dấu bằng xảy ra khi và chỉ khi $\operatorname{Re}(\overline{z}w) = |\overline{z}w|$, tức là khi $\overline{z}w$ là một số thực $s \ge 0$. Nếu $z \ne 0$, nhân $\overline{z}w = s$ với $z$: khi đó $|z|^2 w = sz$, nên $w = tz$ với $t = \frac{s}{|z|^2} \ge 0$. Ngược lại, nếu $w = tz$ với $t \ge 0$ thì $\overline{z}w = t|z|^2 \ge 0$.
:::

::: lean thm:plane-triangle
:::

::: figure fig:plane-triangle {fig=s23-plane-triangle width=0.8}
(a) Với $z = 3 + i$ và $w = 1 + 2i$, cạnh $|z + w| = 5$ ngắn hơn $|z| + |w| = \sqrt{10} + \sqrt{5} \approx 5.40$. (b) Với $w = 2z$, tam giác bị dẹt, và $|z + w| = |z| + |w|$.
:::

::: example ex:plane-triangle
Cho $|z| = 2$. Giá trị của $|z + 3 - 4i|$ lớn nhất và nhỏ nhất là bao nhiêu?

Theo @thm:plane-triangle, $|z + (3 - 4i)| \le |z| + |3 - 4i| = 2 + 5 = 7$. Ngoài ra $3 - 4i = (z + 3 - 4i) + (-z)$, nên $5 \le |z + 3 - 4i| + 2$, và $|z + 3 - 4i| \ge 3$. Cả hai giá trị đều đạt được: $z = \frac{2}{5}(3 - 4i)$ cho 7, và $z = -\frac{2}{5}(3 - 4i)$ cho 3.
:::

::: remark rem:plane-dot (Tích vô hướng nằm trong một tích)
Cho $z = a + bi$ và $w = c + di$. Khi đó
$$ \overline{z}w = (a - bi)(c + di) = (ac + bd) + (ad - bc)i. $$
Phần thực $ac + bd$ là [[dot-product>|tích vô hướng]] của hai vectơ $(a, b)$ và $(c, d)$ (Chương 3). Vậy mũi tên của $z \ne 0$ và mũi tên của $w \ne 0$ vuông góc với nhau khi và chỉ khi $\overline{z}w$ là số thuần ảo. Phần ảo $ad - bc$ là số trong @eq:coord-parallel, nên hai mũi tên cùng phương khi và chỉ khi $\overline{z}w$ là số thực.
:::

::: check chk:plane-modulus
1. Tính $|6 - 8i|$, $|-7|$, $|5i|$ và $|2 + 3i|$.
2. Tính $|(3 - 4i)^3|$ và $\left|\frac{1 + i}{1 - i}\right|$ mà không khai triển.
3. Tìm khoảng cách giữa $2 - i$ và $-1 + 3i$.
4. Mũi tên của $2 + i$ và mũi tên của $-1 + 2i$ có vuông góc với nhau không?
:::
