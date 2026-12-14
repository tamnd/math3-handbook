---
title: Số phức
source: content/S23-vectors-and-complex-numbers/06-square-minus-one/02-complex-numbers.md
source_hash: "cc41fcef"
translator: agent
reviewed_by: ""
---

Bình phương của mọi số thực đều bằng 0 hoặc dương. Vì thế phương trình $x^2 = -1$ không có nghiệm thực: parabol $y = x^2$ không bao giờ cắt đường thẳng $y = -1$ (@fig:cx-square-graph). Dù vậy, Bombelli vẫn tính toán với một số $\sqrt{-1}$. Bây giờ ta đặt tên và ký hiệu cho số này, và đưa ra các quy tắc chính xác cho nó.

::: figure fig:cx-square-graph {fig=s23-cx-square-graph width=0.75}
Các nghiệm thực của $x^2 = c$ là hoành độ $x$ của các giao điểm của parabol $y = x^2$ với đường thẳng $y = c$. (a) Với $c = 4$ có hai giao điểm, với $x = -2$ và $x = 2$. (b) Với $c = -1$ không có giao điểm nào, vì một bình phương không bao giờ âm.
:::

## Đơn vị ảo

Ta thêm vào tập số thực một số mới, ký hiệu là $i$, với
$$ i^2 = -1. $$ {#eq:cx-i-squared}
Số $i$ không phải là số thực, và nó không nằm trên trục số. Ta nhân nó với các số thực, cộng các số thực vào nó, và tính toán theo các quy tắc đại số thông thường. Mỗi khi gặp $i^2$, ta thay nó bằng $-1$.

::: definition def:cx-number (Số phức)
Ta gọi **số phức** là một số có dạng
$$ z = a + bi, $$
trong đó $a$ và $b$ là các số thực, còn $i$ là **đơn vị ảo**, với $i^2 = -1$. Số thực $a$ là **phần thực** của $z$, ký hiệu là $\operatorname{Re} z$. Số thực $b$ là **phần ảo** của $z$, ký hiệu là $\operatorname{Im} z$. Hai số phức bằng nhau khi phần thực của chúng bằng nhau và phần ảo của chúng bằng nhau:
$$ a + bi = c + di \quad \text{khi và chỉ khi} \quad a = c \text{ và } b = d. $$ {#eq:cx-equal}
Tập hợp tất cả các số phức được ký hiệu là $\mathbb{C}$.
:::

::: lean def:cx-number
:::

Dạng $a + bi$ được gọi là [dạng đại số]{.idx} của $z$. Ta viết $a - bi$ thay cho $a + (-b)i$, viết $a$ thay cho $a + 0i$, và viết $bi$ thay cho $0 + bi$. Như vậy $3 - 2i$ có phần thực bằng 3 và phần ảo bằng $-2$, còn $5$ có phần ảo bằng 0.

Mỗi số thực $a$ là số phức $a + 0i$. Do đó tập số thực là một phần của tập số phức. Một số phức có phần ảo bằng 0 là số thực. Một số phức có phần thực bằng 0 và phần ảo khác 0, chẳng hạn $3i$ hay $-i$, được gọi là số **thuần ảo**. @fig:cx-sets cho thấy $\mathbb{C}$ chứa tất cả các tập số trước đó như thế nào.

::: figure fig:cx-sets {fig=s23-cx-sets width=0.85}
Tập số tự nhiên $\mathbb{N}$, tập số nguyên $\mathbb{Z}$, tập số hữu tỉ $\mathbb{Q}$, tập số thực $\mathbb{R}$ và tập số phức $\mathbb{C}$. Mỗi tập chứa tập đứng trước nó. Các số trong vành được tô màu là những số phức không phải số thực.
:::

::: example ex:cx-parts
| $z$ | $\operatorname{Re} z$ | $\operatorname{Im} z$ | loại |
| --- | --- | --- | --- |
| $4 + 7i$ | 4 | 7 | không phải số thực, cũng không thuần ảo |
| $-\tfrac{1}{2} - 3i$ | $-\tfrac{1}{2}$ | $-3$ | không thuộc loại nào |
| $\sqrt{2}$ | $\sqrt{2}$ | 0 | số thực |
| $-6i$ | 0 | $-6$ | thuần ảo |
| $i$ | 0 | 1 | thuần ảo |
:::

::: pitfall pit:cx-imaginary-part (Phần ảo là một số thực)
Phần ảo của $3 + 4i$ là 4, không phải $4i$. Cả hai phần của một số phức đều là số thực. Số $i$ chỉ cho biết phần nào là phần nào, và nó không thuộc về $\operatorname{Im} z$. Với quy ước này, $z = \operatorname{Re} z + (\operatorname{Im} z)\,i$ với mọi số phức $z$.
:::

Đẳng thức @eq:cx-equal nói rằng một phương trình giữa các số phức là hai phương trình giữa các số thực. Đó là cách ta tìm các số thực chưa biết từ một phương trình phức.

::: example ex:cx-equal
Tìm các số thực $x$ và $y$ sao cho $(x + 2y) + (x - y)i = 5 + 2i$. So sánh phần thực và phần ảo:
$$ x + 2y = 5, \qquad x - y = 2. $$
Trừ phương trình thứ nhất cho phương trình thứ hai: $3y = 3$, nên $y = 1$ và $x = 3$. Thử lại: $(3 + 2) + (3 - 1)i = 5 + 2i$.
:::

::: remark rem:cx-pairs
Một số phức $a + bi$ được xác định bởi cặp số thực $(a, b)$, và hai số phức bằng nhau khi và chỉ khi hai cặp số của chúng bằng nhau. Nhiều sách, và cả thư viện Lean của cuốn sách, định nghĩa số phức là một cặp số như vậy. Chương 7 vẽ cặp $(a, b)$ thành một điểm của mặt phẳng.
:::

Việc thêm một số mới vào tập số thực có hợp lý không? Ta không thể vẽ $i$ trên trục số. Nhưng các quy tắc của Mục 3 không bao giờ dẫn đến mâu thuẫn: đó là các quy tắc cho cặp số thực, và các cặp số này tồn tại. Hơn nữa, Chương 7 cho mỗi số phức một vị trí trong mặt phẳng.

::: check chk:cx-numbers
1. Cho biết phần thực và phần ảo của $-2 + 5i$, của $7$, của $-i$ và của $\frac{1 - 3i}{2}$.
2. Trong các số sau, số nào là số thực, số nào là số thuần ảo: $0 + 4i$, $\pi$, $2 - i$, $-\tfrac{1}{3}i$?
3. Tìm các số thực $x$ và $y$ sao cho $2x + (x + y)i = 6 + i$.
:::
