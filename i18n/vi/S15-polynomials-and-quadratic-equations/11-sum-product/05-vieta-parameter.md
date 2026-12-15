---
title: "Phương trình chứa tham số"
source: content/S15-polynomials-and-quadratic-equations/11-sum-product/05-vieta-parameter.md
source_hash: "f7085e85"
translator: agent
reviewed_by: ""
---

Nhiều bài toán cho một phương trình có chữ $m$ trong các hệ số, chẳng hạn $x^2 - 2(m + 1)x + m^2 + 3 = 0$. Chữ $m$ là một tham số, như trong S11: với mỗi giá trị của $m$ ta được một phương trình. Bài toán hỏi những giá trị của $m$ mà với chúng các nghiệm có một tính chất nào đó. Trong mục này ta giải những bài toán như vậy bằng hệ thức Vi-ét, và ta để ý đến biệt thức.

## Một phương pháp

Một bài toán chứa tham số có ba bước.

1. Tìm các giá trị của $m$ mà với chúng phương trình là bậc hai và có nghiệm: $a \ne 0$ và $D \ge 0$ (hoặc $D > 0$ khi bài toán hỏi hai nghiệm phân biệt).
2. Viết điều kiện về các nghiệm theo $S$ và $P$, và do đó theo $m$. Giải tìm $m$.
3. Chỉ giữ lại những giá trị của $m$ ở bước 2 thỏa mãn bước 1.

@fig:vieta-family cho thấy vì sao bước 1 quan trọng. Với một số giá trị của tham số, parabol không cắt trục $x$, và phương trình không có nghiệm.

::: figure fig:vieta-family {fig=s15-vieta-family width=0.8}
Các parabol $y = x^2 - 2(m + 1)x + m^2 + 3$ với $m = 0, 1, 2, 3$. Với $m = 0$ đồ thị không cắt trục $x$. Với $m = 1$ nó tiếp xúc với trục tại nghiệm kép 2. Với $m = 2$ và $m = 3$ có hai nghiệm.
:::

::: example ex:vieta-parameter
Với $m$ nào thì $x^2 - 2(m + 1)x + m^2 + 3 = 0$ có các nghiệm $r$ và $s$ với $r^2 + s^2 = 22$?

Bước 1. Ở đây $a = 1 \ne 0$, và $b = -2(m + 1)$ là số chẵn, nên ta dùng biệt thức thu gọn (@def:qf-reduced):
$$ D' = (m + 1)^2 - (m^2 + 3) = 2m - 2. $$
Các nghiệm tồn tại khi và chỉ khi $2m - 2 \ge 0$, tức là khi $m \ge 1$.

Bước 2. Theo @thm:vieta-formulas, $S = 2(m + 1)$ và $P = m^2 + 3$. Vậy
$$ r^2 + s^2 = S^2 - 2P = 4(m + 1)^2 - 2(m^2 + 3) = 2m^2 + 8m - 2. $$
Điều kiện $2m^2 + 8m - 2 = 22$ trở thành $m^2 + 4m - 12 = 0$, tức là $(m + 6)(m - 2) = 0$. Vậy $m = 2$ hoặc $m = -6$.

Bước 3. Chỉ có $m = 2$ thỏa mãn $m \ge 1$. Kiểm tra: với $m = 2$ phương trình là $x^2 - 6x + 7 = 0$, với các nghiệm $3 \pm \sqrt2$, và $(3 + \sqrt2)^2 + (3 - \sqrt2)^2 = 2(9 + 2) = 22$. Đáp số là $m = 2$.
:::

::: pitfall pit:vieta-forget-discriminant (Điều kiện bị bỏ quên)
Trong @ex:vieta-parameter, giá trị $m = -6$ thỏa mãn phương trình ở bước 2. Nhưng với $m = -6$ phương trình $x^2 + 10x + 39 = 0$ có $D' = 25 - 39 < 0$ và không có nghiệm. Khi đó các công thức ở bước 2 mô tả những nghiệm không tồn tại. Luôn làm bước 3.
:::

## Cho trước một nghiệm

::: example ex:vieta-given-root
Số 3 là một nghiệm của $x^2 + mx - 12 = 0$. Tìm $m$ và nghiệm còn lại.

Tích các nghiệm là $-12$, nên nghiệm còn lại là $-12 \div 3 = -4$. Tổng các nghiệm là $3 + (-4) = -1 = -m$, nên $m = 1$. Kiểm tra: $x^2 + x - 12 = (x - 3)(x + 4)$.
:::

## Một hệ thức giữa các nghiệm

::: example ex:vieta-twice
Tìm $k$ sao cho một nghiệm của $x^2 - 6x + k = 0$ gấp đôi nghiệm kia.

Gọi các nghiệm là $s$ và $2s$. Tổng của chúng là $3s = 6$, nên $s = 2$ và các nghiệm là 2 và 4. Tích của chúng là $k = 8$. Kiểm tra: $x^2 - 6x + 8 = (x - 2)(x - 4)$.
:::

::: example ex:vieta-opposite
Với $m$ nào thì $(m - 1)x^2 + 2x + m + 3 = 0$ có hai nghiệm trái dấu?

Bước 1. Phương trình là bậc hai khi $m \ne 1$. Theo @prop:vieta-signs, phần 1, ta không cần biệt thức: nếu $P < 0$, hai nghiệm tồn tại.

Bước 2. Các nghiệm trái dấu khi và chỉ khi $P = \frac{m + 3}{m - 1} < 0$. Một thương âm khi tử số và mẫu số trái dấu. Ở đây $m + 3 > m - 1$, nên ta cần $m + 3 > 0$ và $m - 1 < 0$, tức là $-3 < m < 1$.

Bước 3. Mọi giá trị này đều thỏa mãn $m \ne 1$. Đáp số là $-3 < m < 1$.
:::

## Hiệu của các nghiệm

::: example ex:vieta-gap
Với $k$ nào thì các nghiệm của $x^2 + kx + 6 = 0$ cách nhau đúng 1?

Theo @prop:vieta-distance, $(r - s)^2 = D = k^2 - 24$. Điều kiện $|r - s| = 1$ có nghĩa là $(r - s)^2 = 1$, nên $k^2 = 25$, và $k = 5$ hoặc $k = -5$. Với cả hai giá trị $D = 1 > 0$. Kiểm tra: $x^2 + 5x + 6 = (x + 2)(x + 3)$ và $x^2 - 5x + 6 = (x - 2)(x - 3)$.
:::

::: check chk:vieta-parameter
1. Số $-2$ là một nghiệm của $x^2 - 5x + q = 0$. Tìm $q$ và nghiệm còn lại.
2. Tìm $k$ sao cho một nghiệm của $x^2 - 12x + k = 0$ gấp ba lần nghiệm kia.
3. Với $m$ nào thì $x^2 - 2x + m = 0$ có hai nghiệm trái dấu? Với $m$ nào thì nó có hai nghiệm dương phân biệt?
4. Với $m$ nào thì $x^2 - 2mx + m^2 - 4 = 0$ có các nghiệm $r$ và $s$ với $r^2 + s^2 = 26$?
:::
