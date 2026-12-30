---
title: Số phức là điểm
source: content/S23-vectors-and-complex-numbers/07-complex-plane/01-numbers-as-points.md
source_hash: "37839b9d"
translator: agent
reviewed_by: ""
---

Một số phức $a + bi$ được xác định bởi cặp $(a, b)$ gồm phần thực và phần ảo của nó (@rem:cx-pairs). Một điểm của mặt phẳng cũng được xác định bởi một cặp số thực, đó là tọa độ của điểm. Vậy ta có thể biểu diễn mỗi số phức bằng một điểm.

::: definition def:plane-complex-plane (Mặt phẳng phức)
Ta gọi **mặt phẳng phức** là một mặt phẳng có hệ tọa độ, trong đó số phức $a + bi$ là điểm $(a, b)$. Trục $x$ là **trục thực**, còn trục $y$ là **trục ảo**.
:::

::: lean def:plane-complex-plane
:::

Các điểm của trục thực là các số $a + 0i = a$, nên trục thực chính là trục số của các tập trước. Các điểm của trục ảo là các số $0 + bi = bi$: số $0$ và các số thuần ảo. Số $0$ là gốc tọa độ, $1$ là điểm $(1, 0)$ và $i$ là điểm $(0, 1)$ (@fig:plane-points). Mỗi số phức là một điểm, và mỗi điểm là một số phức. Vì vậy ta thường nói “điểm $z$” để chỉ điểm biểu diễn số phức $z$.

::: figure fig:plane-points {fig=s23-plane-points width=0.62}
Mặt phẳng phức. Số $3 + 2i$ là điểm $(3, 2)$: đi 3 đơn vị dọc theo trục thực rồi đi lên 2 đơn vị. Số thực $-1$ nằm trên trục thực, còn số thuần ảo $3i$ nằm trên trục ảo.
:::

Bốn lũy thừa $1$, $i$, $-1$ và $-i$ trong @fig:cx-powers là bốn giao điểm của hai trục với đường tròn tâm 0 bán kính 1. Mỗi lần nhân với $i$ dời một điểm trong số đó đi một phần tư vòng tròn này. Mục 4 chứng minh rằng điều này đúng với mọi điểm.

## Tổng là tổng của các vectơ

Mỗi số phức $z = a + bi$ cũng cho ta vectơ $(a, b)$. Mũi tên của vectơ này vẽ từ $0$ có điểm cuối là điểm $z$, nên vectơ này là [[position-vector|vectơ vị trí]] của điểm $z$. Bây giờ ta so sánh tổng của các số phức với tổng của các vectơ:
$$ (a + bi) + (c + di) = (a + c) + (b + d)i, \qquad (a, b) + (c, d) = (a + c, b + d). $$
Các phần của tổng chính là các [[component|thành phần]] của tổng. Vậy để cộng các số phức, ta cộng các mũi tên của chúng. Theo [[parallelogram-rule|quy tắc hình bình hành]], điểm $z + w$ là đỉnh thứ tư của hình bình hành có các đỉnh $0$, $z$ và $w$ (@fig:plane-sum). Tương tự, với một số thực $t$, số $tz = ta + tbi$ là bội $t(a, b)$ của vectơ, và $-z$ là [[opposite-vector|vectơ đối]].

Quy tắc “điểm cuối trừ điểm đầu” của Chương 2 (@thm:coord-arrow) giờ được phát biểu như sau: mũi tên từ điểm $z$ đến điểm $w$ là vectơ của $w - z$. Vậy $z + (w - z) = w$, đúng như quy tắc ba điểm.

::: figure fig:plane-sum {fig=s23-plane-sum width=0.85}
(a) Tổng của $z = 3 + i$ và $w = 1 + 2i$ là $z + w = 4 + 3i$, đỉnh thứ tư của hình bình hành. (b) Mũi tên từ $z$ đến $w$ là vectơ của $w - z = -2 + i$. Vẽ từ 0, mũi tên này có điểm cuối là điểm $w - z$.
:::

::: example ex:plane-parallelogram
Các điểm $A = 1 + i$, $B = 4 + 2i$ và $C = 5 + 5i$ là ba đỉnh của hình bình hành $ABCD$. Tìm $D$.

Trong hình bình hành $ABCD$, mũi tên từ $A$ đến $B$ và mũi tên từ $D$ đến $C$ bằng nhau. Vậy $B - A = C - D$, và
$$ D = A + C - B = (1 + i) + (5 + 5i) - (4 + 2i) = 2 + 4i. $$
Kiểm tra: hai đường chéo của hình bình hành cắt nhau tại trung điểm của mỗi đường, và quả thật $\frac{A + C}{2} = 3 + 3i = \frac{B + D}{2}$.
:::

Trung điểm của đoạn thẳng nối $z$ và $w$ là $\frac{z + w}{2}$, giống như với vectơ vị trí ở Chương 2.

::: pitfall pit:plane-product (Không tính tích theo từng phần)
Tổng của các số phức là tổng của các vectơ. Nhưng tích của $a + bi$ và $c + di$ không phải là điểm $(ac, bd)$. Chẳng hạn $(1 + i)(1 + i) = 2i$, không phải $1 + i$. Tích của hai số phức là một điều mới: các vectơ ở Chương 1 đến Chương 3 không có tích nào lại là một vectơ của mặt phẳng. Mục 4 và Chương 8 cho thấy phép nhân làm gì với các điểm.
:::

::: check chk:plane-points
1. Vẽ các điểm $2 - 3i$, $-4$, $3i$ và $-1 + i$. Những điểm nào nằm trên một trục?
2. Cho $z = 2 + i$ và $w = -1 + 3i$. Tính $z + w$, $w - z$ và $3z$, rồi vẽ chúng thành các mũi tên từ 0.
3. Các điểm $0$, $1 + 2i$ và $3 + i$ là ba đỉnh của một hình bình hành, trong đó $0$ là đỉnh đối diện với đỉnh thứ tư. Tìm đỉnh thứ tư.
:::
