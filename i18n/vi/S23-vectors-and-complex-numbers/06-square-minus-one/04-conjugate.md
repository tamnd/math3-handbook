---
title: Số phức liên hợp và phép chia
source: content/S23-vectors-and-complex-numbers/06-square-minus-one/04-conjugate.md
source_hash: "2378045f"
translator: agent
reviewed_by: ""
---

Chia cho một số thực thì dễ: $\frac{6 + 4i}{2} = 3 + 2i$. Để chia cho một số như $1 - 2i$, trước hết ta làm cho mẫu số trở thành số thực. Bạn đã biết một mẹo cùng kiểu với căn bậc hai:
$$ \frac{1}{2 + \sqrt{3}} = \frac{2 - \sqrt{3}}{(2 + \sqrt{3})(2 - \sqrt{3})} = \frac{2 - \sqrt{3}}{4 - 3} = 2 - \sqrt{3}. $$
Tích $(2 + \sqrt{3})(2 - \sqrt{3})$ không còn căn bậc hai. Với số phức, cùng ý tưởng đó áp dụng cho $a + bi$ và $a - bi$.

::: definition def:cx-conjugate (Số phức liên hợp)
Ta gọi **số phức liên hợp** của số phức $z = a + bi$ là số phức
$$ \overline{z} = a - bi. $$
:::

::: lean def:cx-conjugate
:::

Ta đọc $\overline{z}$ là “z gạch”. Số phức liên hợp giữ nguyên phần thực và đổi dấu phần ảo. Chẳng hạn $\overline{3 + 4i} = 3 - 4i$, $\overline{-2i} = 2i$ và $\overline{5} = 5$. Hai số $z$ và $\overline{z}$ là một cặp: mỗi số là số liên hợp của số kia.

::: proposition prop:cx-conj-rules (Các quy tắc của số phức liên hợp)
Cho $z = a + bi$ và $w$ là các số phức. Khi đó

(a) $z + \overline{z} = 2\operatorname{Re} z$ và $z - \overline{z} = 2i\operatorname{Im} z$;

(b) $z\overline{z} = a^2 + b^2$, là một số thực không âm, và $z\overline{z} = 0$ chỉ khi $z = 0$;

(c) $\overline{z + w} = \overline{z} + \overline{w}$ và $\overline{zw} = \overline{z}\,\overline{w}$;

(d) $\overline{\overline{z}} = z$, và $\overline{z} = z$ khi và chỉ khi $z$ là số thực.
:::

::: proof
(a) $(a + bi) + (a - bi) = 2a$ và $(a + bi) - (a - bi) = 2bi$.

(b) Theo quy tắc $(x + y)(x - y) = x^2 - y^2$,
$$ z\overline{z} = (a + bi)(a - bi) = a^2 - b^2 i^2 = a^2 + b^2. $$ {#eq:cx-norm}
Tổng bình phương của hai số thực không âm, và nó bằng 0 chỉ khi $a = 0$ và $b = 0$.

(c) Quy tắc cho tổng đúng theo từng phần. Với tích, cho $w = c + di$. Theo @eq:cx-product, $zw = (ac - bd) + (ad + bc)i$, nên $\overline{zw} = (ac - bd) - (ad + bc)i$. Cũng theo @eq:cx-product,
$$ \overline{z}\,\overline{w} = (a - bi)(c - di) = (ac - bd) + (-ad - bc)i. $$
Hai kết quả bằng nhau.

(d) $\overline{z} = z$ nghĩa là $-b = b$, tức là $b = 0$.
:::

::: lean prop:cx-conj-rules
:::

@fig:cx-conj-grid biểu diễn quy tắc (b) dưới dạng một bảng. Hai ô chứa $i$ triệt tiêu nhau, và ô chứa $i^2$ cho $+b^2$.

::: figure fig:cx-conj-grid {fig=s23-cx-conj-grid width=0.85}
Tích của một số phức với số phức liên hợp của nó. (a) Các ô $-abi$ và $abi$ triệt tiêu nhau, và $-b^2 i^2 = b^2$, nên tích là số thực $a^2 + b^2$. (b) $(3 + 4i)(3 - 4i) = 9 + 16 = 25$.
:::

## Phép chia

Cho $w \ne 0$. Thương $\frac{z}{w}$ là số $q$ thỏa mãn $qw = z$. Để tìm nó, ta nhân cả tử số và mẫu số với $\overline{w}$:
$$ \frac{z}{w} = \frac{z\,\overline{w}}{w\,\overline{w}}. $$ {#eq:cx-divide}
Theo @prop:cx-conj-rules (b), mẫu số $w\overline{w}$ là một số thực dương, và ta chia cả hai phần của $z\overline{w}$ cho nó. Kết quả $q$ thỏa mãn $qw = z$, vì $\frac{z\overline{w}}{w\overline{w}}\,w = z\,\frac{\overline{w}w}{w\overline{w}} = z$. Với $z = 1$ và $w = a + bi$, ta được số nghịch đảo:
$$ \frac{1}{a + bi} = \frac{a - bi}{a^2 + b^2} = \frac{a}{a^2 + b^2} - \frac{b}{a^2 + b^2}\,i. $$ {#eq:cx-inverse}

::: example ex:cx-divide
$$ \frac{3 + 4i}{1 - 2i} = \frac{(3 + 4i)(1 + 2i)}{(1 - 2i)(1 + 2i)} = \frac{3 + 6i + 4i + 8i^2}{1 + 4} = \frac{-5 + 10i}{5} = -1 + 2i. $$
Thử lại: $(-1 + 2i)(1 - 2i) = -1 + 2i + 2i - 4i^2 = 3 + 4i$. Ngoài ra $\frac{1}{2 + i} = \frac{2 - i}{5} = \frac{2}{5} - \frac{1}{5}i$, và $\frac{1}{i} = \frac{-i}{1} = -i$, như ở Mục 3.
:::

::: example ex:cx-linear
Giải phương trình $(1 + i)z = 3 - i$. Chia cho $1 + i$:
$$ z = \frac{3 - i}{1 + i} = \frac{(3 - i)(1 - i)}{(1 + i)(1 - i)} = \frac{3 - 3i - i + i^2}{2} = \frac{2 - 4i}{2} = 1 - 2i. $$
Thử lại: $(1 + i)(1 - 2i) = 1 - 2i + i - 2i^2 = 3 - i$.
:::

Như vậy mọi số phức khác 0 đều có số nghịch đảo, và bốn phép tính số học trong $\mathbb{C}$ thực hiện được như trong $\mathbb{R}$, trừ phép chia cho 0. Ở các tập sau, một tập số có những tính chất này được gọi là một [trường]{.idx}.

::: pitfall pit:cx-divide-parts (Đừng chia riêng từng phần)
$\frac{6 + 8i}{2 + 4i}$ không bằng $3 + 2i$. Kiểm tra bằng phép nhân: $(3 + 2i)(2 + 4i) = 6 + 12i + 4i + 8i^2 = -2 + 16i$, chứ không phải $6 + 8i$. Chia riêng từng phần chỉ đúng khi mẫu số là số thực. Thương đúng là $\frac{(6 + 8i)(2 - 4i)}{20} = \frac{44 - 8i}{20} = \frac{11}{5} - \frac{2}{5}i$.
:::

::: check chk:cx-conjugate
1. Cho biết số phức liên hợp của $4 - 7i$, $-3i$ và $6$.
2. Tính $(5 + 2i)(5 - 2i)$.
3. Tính $\frac{2 + 3i}{1 + i}$ và $\frac{1}{3 - 4i}$, rồi kiểm tra kết quả thứ nhất bằng phép nhân.
:::
