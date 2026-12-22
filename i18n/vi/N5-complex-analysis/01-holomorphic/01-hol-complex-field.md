---
title: Trường số phức
source: content/N5-complex-analysis/01-holomorphic/01-hol-complex-field.md
source_hash: "2f9d545b"
translator: agent
reviewed_by: ""
---

Phương trình $x^2 + 1 = 0$ không có nghiệm thực, vì bình phương của một số thực không bao giờ âm. Ta xây dựng một trường lớn hơn trong đó phương trình có nghiệm. Cách xây dựng chỉ dùng các cặp số thực, nên nó dựa trên các số thực của N1 và không cần tiên đề mới nào.

## Định nghĩa

::: definition def:hol-complex-field (Số phức)
**Trường số phức** $\mathbb{C}$ là tập $\mathbb{R}^2$ các cặp số thực với phép cộng và phép nhân
$$ (a, b) + (c, d) = (a + c, \; b + d), \qquad (a, b)(c, d) = (ac - bd, \; ad + bc) . $$ {#eq:hol-product}
Một phần tử của $\mathbb{C}$ là một số phức.
:::

::: lean def:hol-complex-field
:::

Theo @eq:hol-product, các cặp $(a, 0)$ cộng và nhân giống như các số thực $a$. Vì vậy ta viết $a$ thay cho $(a, 0)$, và $\mathbb{R}$ trở thành một tập con của $\mathbb{C}$. Ta viết $i$ cho cặp $(0, 1)$. Khi đó @eq:hol-product cho $i^2 = (0, 1)(0, 1) = (-1, 0) = -1$, và $(a, b) = a + bi$. Để nhân, ta khai triển rồi thay $i^2$ bằng $-1$. Với $z = a + bi$, ta gọi $a = \operatorname{Re} z$ là phần thực và $b = \operatorname{Im} z$ là phần ảo. Cả hai đều là số thực. Một số có phần thực bằng $0$ là số thuần ảo.

::: theorem thm:hol-field (Các số phức lập thành một trường)
Với các phép toán @eq:hol-product, $\mathbb{C}$ là một [[field|trường]] (@def:field). Nó chứa $\mathbb{R}$ như một trường con, và $i^2 = -1$. Mỗi $z = a + bi \neq 0$ có nghịch đảo
$$ \frac{1}{z} = \frac{a - bi}{a^2 + b^2} . $$ {#eq:hol-inverse}
:::

::: proof
Phép cộng là phép cộng vectơ trong $\mathbb{R}^2$, nên nó kết hợp và giao hoán, với $0 = (0, 0)$ và $-(a, b) = (-a, -b)$. Phép nhân giao hoán, vì $ac - bd$ và $ad + bc$ không đổi khi ta đổi chỗ $(a, b)$ và $(c, d)$. Số $1 = (1, 0)$ là phần tử trung hòa. Tính kết hợp và luật phân phối là các đồng nhất thức giữa các đa thức sáu biến thực; ta khai triển hai vế và so sánh. Chẳng hạn, cả $((a + bi)(c + di))(e + fi)$ và $(a + bi)((c + di)(e + fi))$ đều có phần thực $ace - bde - adf - bcf$. Với $z \neq 0$ ta có $a^2 + b^2 > 0$, và $(a + bi)(a - bi) = a^2 + b^2$, nên @eq:hol-inverse là một nghịch đảo.
:::

::: lean thm:hol-field
:::

::: example ex:hol-quotient (Một thương)
Để chia cho $1 - i$, ta nhân cả tử và mẫu với $1 + i$:
$$ \frac{2 + 3i}{1 - i} = \frac{(2 + 3i)(1 + i)}{(1 - i)(1 + i)} = \frac{-1 + 5i}{2} = -\frac12 + \frac52 i . $$
:::

## Số phức liên hợp và môđun

::: definition def:hol-conjugate (Phép liên hợp phức)
Với $z = a + bi$, số $\bar z = a - bi$ là số phức liên hợp của $z$. Ánh xạ $z \mapsto \bar z$ là **phép liên hợp phức**.
:::

::: lean def:hol-conjugate
:::

Phép liên hợp là phép đối xứng của $\mathbb{R}^2$ qua trục thực. Theo @eq:hol-product, nó giữ nguyên tổng và tích: $\overline{z + w} = \bar z + \bar w$ và $\overline{zw} = \bar z \, \bar w$. Nó là nghịch đảo của chính nó, và nó giữ cố định đúng các số thực. Phần thực và phần ảo là
$$ \operatorname{Re} z = \frac{z + \bar z}{2}, \qquad \operatorname{Im} z = \frac{z - \bar z}{2i} . $$ {#eq:hol-re-im}

::: definition def:hol-modulus (Môđun)
**Môđun của số phức** $z = a + bi$ là số thực $|z| = \sqrt{a^2 + b^2}$.
:::

::: lean def:hol-modulus
:::

Môđun là độ dài Euclid của vectơ $(a, b)$, và $|z - w|$ là khoảng cách giữa hai điểm $z$ và $w$ của mặt phẳng. Với một số thực, môđun là [[absolute-value|giá trị tuyệt đối]] của N1. Chứng minh của @thm:hol-field đã cho quy tắc
$$ z \bar z = |z|^2 , $$ {#eq:hol-z-zbar}
quy tắc này cho $1/z = \bar z / |z|^2$ và là nguồn gốc của phần lớn các phép tính với môđun.

::: theorem thm:hol-triangle (Các quy tắc của môđun)
Với mọi $z, w \in \mathbb{C}$:

1. $|z| \ge 0$, dấu bằng chỉ xảy ra khi $z = 0$, và $|\bar z| = |z|$;
2. $|zw| = |z| \, |w|$;
3. $|\operatorname{Re} z| \le |z|$ và $|\operatorname{Im} z| \le |z|$;
4. $|z + w| \le |z| + |w|$ (bất đẳng thức tam giác), và $\big| |z| - |w| \big| \le |z - w|$.
:::

::: proof
Phần 1 suy ra từ định nghĩa. Với phần 2, @eq:hol-z-zbar cho $|zw|^2 = zw \, \overline{zw} = z \bar z \, w \bar w = |z|^2 |w|^2$, và cả hai môđun đều không nhỏ hơn $0$. Phần 3 đúng vì $a^2 \le a^2 + b^2$. Với phần 4, ta khai triển bằng @eq:hol-z-zbar và @eq:hol-re-im:
$$ |z + w|^2 = (z + w)(\bar z + \bar w) = |z|^2 + 2 \operatorname{Re}(z \bar w) + |w|^2 \le |z|^2 + 2|z||w| + |w|^2 , $$
theo phần 2 và 3. Vế phải là $(|z| + |w|)^2$. Bất đẳng thức thứ hai suy ra từ bất đẳng thức thứ nhất áp dụng cho $z = (z - w) + w$ và cho $w = (w - z) + z$.
:::

::: lean thm:hol-triangle
:::

Đồng nhất thức trong chứng minh của phần 4 là định lý côsin, vì $\operatorname{Re}(z \bar w)$ là tích vô hướng của hai vectơ $z$ và $w$ của $\mathbb{R}^2$.

## Không có thứ tự

Trường $\mathbb{R}$ là một [[ordered-field|trường sắp thứ tự]] (@def:reals-ordered-field). Trường $\mathbb{C}$ lớn hơn, và nó trả giá cho căn bậc hai của $-1$ bằng thứ tự của mình.

::: proposition prop:hol-no-order (Các số phức không có thứ tự)
Không có thứ tự nào trên $\mathbb{C}$ biến nó thành một trường sắp thứ tự.
:::

::: proof
Trong một trường sắp thứ tự, mỗi bình phương đều không nhỏ hơn $0$, và $1 = 1^2 > 0$. Vậy $-1 = i^2 \ge 0$, và cộng thêm $1$ ta được $0 \ge 1$, điều này sai.
:::

::: lean prop:hol-no-order
:::

Vì vậy mỗi bất đẳng thức trong cuốn sách này là giữa các số thực: môđun, phần thực, phần ảo hoặc acgumen.

::: pitfall
Số $i$ không phải là “căn bậc hai” của $-1$ theo bất kỳ nghĩa nào mà một công thức có thể dùng. Số $-i$ là một căn thứ hai, và phép liên hợp phức đổi chỗ hai căn đó mà vẫn giữ mọi phép toán. Một quy tắc như $\sqrt{zw} = \sqrt z \sqrt w$ sai vì lý do này: với $\sqrt{-1} = i$ nó sẽ cho $1 = \sqrt{(-1)(-1)} = i \cdot i = -1$. @sec:hol-polar làm cho việc chọn một căn trở nên chính xác.
:::

::: check chk:hol-complex-field
1. Tính $(1 + 2i)(3 - i)$, $(1 + i)^4$ và $1/(3 + 4i)$.
2. Chứng tỏ rằng $|z| = 1$ khi và chỉ khi $1/z = \bar z$.
3. Khi nào dấu bằng xảy ra trong $|z + w| \le |z| + |w|$?
:::
