---
title: "Một đường tròn trên ba vành"
source: content/G13-schemes/04-fibre-products/01-fpr-opening.md
source_hash: "08647433"
translator: agent
reviewed_by: ""
---

## Các nghiệm modulo m

Cho $C = \operatorname{Spec}\mathbb{Z}[x, y]/(x^2 + y^2 - 1)$. Với một vành $A$, tập $C(A)$ các điểm với giá trị trong $A$ là tập các nghiệm trong $A$ (@ex:schm-solutions). Vậy $C(\mathbb{R})$ là đường tròn đơn vị, và $C(\mathbb{Z}/m)$ là một tập hữu hạn. Một chương trình đếm các phần tử của nó.

| $m$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| số nghiệm modulo $m$ | $2$ | $4$ | $8$ | $4$ | $8$ | $8$ | $16$ | $12$ | $8$ | $12$ | $32$ | $12$ |

Với một số nguyên tố lẻ $p$, số nghiệm là $p - 1$ hoặc $p + 1$. Để thấy điều này, ta lấy các đường thẳng qua điểm $(-1, 0)$. Đường thẳng $y = t(x + 1)$ cắt đường tròn tại một điểm nữa, với
$$ x = \frac{1 - t^2}{1 + t^2} , \qquad y = \frac{2t}{1 + t^2} , $$ {#eq:fpr-circle-lines}
nếu $1 + t^2 \ne 0$. Với $t = 0$ đó là $(1, 0)$. Nếu $1 + t^2 = 0$ thì không có điểm thứ hai. Mỗi nghiệm với $x \ne -1$ nằm trên đúng một trong các đường thẳng này. Với $x = -1$ ta có $y = 0$. Vậy số nghiệm bằng $p + 1$ trừ đi số các $t \in \mathbb{F}_p$ với $t^2 = -1$. Số sau cùng này là $2$ khi $p \equiv 1$ modulo $4$ và là $0$ khi $p \equiv 3$ modulo $4$.

## Một lược đồ, nhiều đường cong

Với một vành $A$, đặt $C_A = \operatorname{Spec} A[x, y]/(x^2 + y^2 - 1)$. Vành của $C_A$ là tích tensor trên $\mathbb{Z}$ của $A$ với vành của $C$. Ta có thể nói gì về lược đồ $C_A$ mà không cần đến phương trình? Theo @thm:tnsm-algebra, một đồng cấu từ tích tensor này đến một vành $B$ là một cặp đồng cấu, mỗi nhân tử cho một đồng cấu. Vậy một điểm của $C_A$ với giá trị trong $B$ là một cặp: một điểm của $C$ với giá trị trong $B$, và một cấu xạ $\operatorname{Spec} B \to \operatorname{Spec} A$. Tính chất này mô tả $C_A$ sai khác một đẳng cấu. Nó chỉ dùng các lược đồ $C$, $\operatorname{Spec} A$ và $\operatorname{Spec}\mathbb{Z}$, và nó có nghĩa cả với các lược đồ không phải là afin. Trong mục tiếp theo nó trở thành định nghĩa.

Ba vành $A = \mathbb{R}$, $\mathbb{F}_7$ và $\mathbb{F}_2$ cho thấy ba kiểu tình huống.

::: example ex:fpr-three-circles (Đường tròn trên ba trường)
1. *Trên $\mathbb{R}$.* Lược đồ $C_{\mathbb{R}}$ có các điểm của đường tròn, với trường thặng dư $\mathbb{R}$. Nó cũng có các điểm đóng với trường thặng dư $\mathbb{C}$. Một trong số đó là $(x - 2, y^2 + 3)$, điểm này ứng với cặp nghiệm $(2, \pm i\sqrt{3})$. Và nó có một điểm tổng quát.
2. *Trên $\mathbb{F}_7$.* Lược đồ $C_{\mathbb{F}_7}$ có $8$ điểm với trường thặng dư $\mathbb{F}_7$. Các điểm đóng khác có trường thặng dư lớn hơn.
3. *Trên $\mathbb{F}_2$.* Modulo $2$ ta có
$$ x^2 + y^2 - 1 = (x + y + 1)^2 . $$ {#eq:fpr-circle-two}
Vậy $C_{\mathbb{F}_2}$ có các điểm của đường thẳng $x + y + 1 = 0$. Hàm $x + y + 1$ khác $0$, nhưng bình phương của nó là $0$. Đường cong này là một đường thẳng được làm dày ở mọi nơi, như trong @ex:aff-embedded.
:::

## Điểm của thớ và nghiệm modulo m

Vành $\mathbb{Z}/4$ không phải là một trường. Vậy $8$ nghiệm modulo $4$ không phải là $8$ điểm của một lược đồ trên một trường. Chúng là $8$ cấu xạ $\operatorname{Spec}\mathbb{Z}/4 \to C$. Lược đồ $\operatorname{Spec}\mathbb{Z}/4$ có một điểm, và điểm này đi đến một điểm trên $2$ với trường thặng dư $\mathbb{F}_2$. Chỉ có hai điểm như vậy: $(1, 0)$ và $(0, 1)$. Mỗi điểm trong hai điểm đó là ảnh của $4$ cấu xạ. Với $(1, 0)$ chúng là các nghiệm có $x$ lẻ và $y$ chẵn, vì $x^2 = 1$ và $y^2 = 0$ trong $\mathbb{Z}/4$ với mọi $x$ và $y$ như vậy.

::: pitfall pit:fpr-solutions-points (Các nghiệm modulo m không phải là các điểm trên m)
Các thớ của $C \to \operatorname{Spec}\mathbb{Z}$ ứng với các số nguyên tố và với $(0)$. Với một số nguyên tố $p$, các nghiệm modulo $p$ là các điểm của thớ trên $p$ có trường thặng dư $\mathbb{F}_p$. Với $m = 4$ hoặc $m = 6$ không có thớ nào trên $m$. Chỉ có tập $C(\mathbb{Z}/m)$ các điểm với giá trị trong một vành.
:::

Với $p$ lẻ, mỗi nghiệm modulo $p$ đến từ đúng $p$ nghiệm modulo $p^2$. Bảng cho thấy điều này với $p = 3$, trong đó $12 = 3 \cdot 4$. Với $p = 2$ ta đã tìm được $8 = 4 \cdot 2$ chứ không phải $2 \cdot 2$. Hàm lũy linh trong @eq:fpr-circle-two là một dấu hiệu của sự khác biệt này. Chương 10 giải thích nó bằng các cấu xạ trơn.

::: check chk:fpr-opening
1. Liệt kê các nghiệm của $x^2 + y^2 = 1$ modulo $5$ và modulo $3$. Làm thế nào để có được $4 \cdot 4$ nghiệm modulo $15$?
2. Những nghiệm nào modulo $8$ đi đến điểm $(1, 0)$ của thớ trên $2$?
3. Có bao nhiêu nghiệm modulo $17$ và modulo $19$?
4. Viết một cấu xạ $\operatorname{Spec}\mathbb{Z} \to C$ như một cặp số nguyên. Có bao nhiêu cấu xạ như vậy? Có bao nhiêu cấu xạ $\operatorname{Spec}\mathbb{Q} \to C$?
:::
