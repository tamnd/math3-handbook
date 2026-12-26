---
title: Mọi nghiệm
source: content/T1-elementary-number-theory/08-pell/04-pell-all.md
source_hash: "bab1cd17"
translator: agent
reviewed_by: ""
---

Các nghiệm dương được sắp theo độ lớn, nên có một nghiệm nhỏ nhất.

::: definition def:pell-fundamental (Nghiệm cơ bản)
**Nghiệm cơ bản** của $x^2 - d y^2 = 1$ là nghiệm dương $(x_1, y_1)$ của nó có $y_1$ nhỏ nhất. Ta cũng gọi số $\varepsilon = x_1 + y_1 \sqrt d$ là nghiệm cơ bản.
:::

::: lean def:pell-fundamental
:::

Theo @lem:pell-sizes, $\varepsilon$ là số nhỏ nhất lớn hơn 1 trong $\mathbb{Z}[\sqrt d]$ có chuẩn 1. Theo @thm:pell-from-cf, $(x_1, y_1) = (p_{k-1}, q_{k-1})$ nếu độ dài chu kỳ $k$ chẵn, và $(p_{2k-1}, q_{2k-1})$ nếu $k$ lẻ. Bảng liệt kê một vài nghiệm.

| $d$ | $\sqrt d$ | $k$ | $(x_1, y_1)$ |
| --- | ------ | --- | ------ |
| 2 | $[1; \overline{2}]$ | 1 | $(3, 2)$ |
| 3 | $[1; \overline{1, 2}]$ | 2 | $(2, 1)$ |
| 7 | $[2; \overline{1, 1, 1, 4}]$ | 4 | $(8, 3)$ |
| 13 | $[3; \overline{1, 1, 1, 1, 6}]$ | 5 | $(649, 180)$ |
| 29 | $[5; \overline{2, 1, 1, 2, 10}]$ | 5 | $(9801, 1820)$ |
| 61 | $[7; \overline{1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14}]$ | 11 | $(1766319049, 226153980)$ |

::: theorem thm:pell-all-solutions (Mọi nghiệm là lũy thừa)
Cho $\varepsilon$ là nghiệm cơ bản. Các nghiệm nguyên của $x^2 - d y^2 = 1$ chính là các cặp $(x, y)$ với
$$
x + y\sqrt d = \pm \varepsilon^n, \qquad n \in \mathbb{Z} .
$$
Các cặp $(\pm 1, n)$ khác nhau cho các nghiệm khác nhau, và các nghiệm dương là các nghiệm có dấu $+$ và $n \geq 1$.
:::

::: proof
Mỗi $\pm\varepsilon^n$ có chuẩn $(\pm 1)^2 N(\varepsilon)^n = 1$ theo @prop:pell-composition, và nằm trong $\mathbb{Z}[\sqrt d]$ vì $\varepsilon^{-1} = \varepsilon'$ nằm trong đó. Ngược lại, cho $\alpha = x + y\sqrt d$ có chuẩn 1. Thay $\alpha$ bằng $-\alpha$ nếu cần, ta có thể giả sử $\alpha > 0$. Vì $\varepsilon > 1$, các lũy thừa $\varepsilon^n$ tăng ra vô cùng khi $n \to \infty$ và giảm về 0 khi $n \to -\infty$. Vậy có duy nhất một $n$ với $\varepsilon^n \leq \alpha < \varepsilon^{n+1}$. Khi đó $\beta = \alpha \varepsilon^{-n}$ có chuẩn 1 và $1 \leq \beta < \varepsilon$. Một $\beta > 1$ sẽ là một nghiệm nhỏ hơn $\varepsilon$, điều này không thể xảy ra, nên $\beta = 1$ và $\alpha = \varepsilon^n$.

Các số $\pm\varepsilon^n$ đều khác nhau, vì các số dương trong chúng tăng ngặt theo $n$. Theo @lem:pell-sizes, các nghiệm dương là các nghiệm lớn hơn 1, tức là $\varepsilon^n$ với $n \geq 1$.
:::

::: lean thm:pell-all-solutions
:::

Vậy nhóm các nghiệm là $\{\pm 1\} \times \{\varepsilon^n\}$, tích của một nhóm cấp 2 và một nhóm cyclic vô hạn. Với $d = 2$, mọi nghiệm đều là $\pm(3 + 2\sqrt 2)^n$, và @fig:pell-composition cho thấy quỹ đạo của 1.

## Hệ thức truy hồi

Viết $\varepsilon^n = x_n + y_n \sqrt d$ với $n \geq 0$, nên $(x_0, y_0) = (1, 0)$ và $(x_1, y_1)$ là nghiệm cơ bản. Nhân với $\varepsilon$ cho bước từ $n$ đến $n + 1$.

::: proposition prop:pell-recurrence (Hệ thức truy hồi cho các nghiệm)
Với $n \geq 1$,
$$
x_{n+1} = x_1 x_n + d y_1 y_n, \qquad y_{n+1} = y_1 x_n + x_1 y_n ,
$$
và cả hai dãy đều thỏa mãn $u_{n+1} = 2x_1 u_n - u_{n-1}$.
:::

::: proof
Cặp thứ nhất là $\varepsilon^{n+1} = \varepsilon \cdot \varepsilon^n$ sau khi nhân khai triển. Với khẳng định thứ hai, $\varepsilon + \varepsilon' = 2x_1$ và $\varepsilon \varepsilon' = 1$, nên $\varepsilon^2 = 2x_1 \varepsilon - 1$. Nhân với $\varepsilon^{n-1}$ cho $\varepsilon^{n+1} = 2x_1 \varepsilon^n - \varepsilon^{n-1}$, và so sánh phần chứa và phần không chứa $\sqrt d$ cho hệ thức truy hồi của $x_n$ và của $y_n$.
:::

::: lean prop:pell-recurrence
:::

Với $d = 2$, hệ thức truy hồi là $u_{n+1} = 6u_n - u_{n-1}$. Nó cho $x_n = 1, 3, 17, 99, 577, \dots$ và $y_n = 0, 2, 12, 70, 408, \dots$. Các số hạng tăng như $\varepsilon^n$, nên các nghiệm thưa: có khoảng $\log N/\log \varepsilon$ nghiệm nhỏ hơn $N$.

::: example ex:pell-triangular (Số tam giác chính phương)
Khi nào số tam giác $n(n+1)/2$ là một số chính phương $m^2$? Nhân $n(n+1) = 2m^2$ với 4 rồi cộng 1: $(2n+1)^2 - 8m^2 = 1$. Ở đây $\sqrt 8 = [2; \overline{1, 4}]$, nên $k = 2$ và nghiệm cơ bản là $(p_1, q_1) = (3, 1)$. Các nghiệm $(3 + \sqrt 8)^j$ là $(3, 1)$, $(17, 6)$, $(99, 35)$, $(577, 204)$, và chúng cho $n = 1, 8, 49, 288$ với $m = 1, 6, 35, 204$. Vậy $1$, $36$, $1225$ và $41616$ vừa là số chính phương vừa là số tam giác.
:::

::: check chk:pell-all
1. Liệt kê bốn nghiệm dương đầu tiên của $x^2 - 3y^2 = 1$ bằng hệ thức truy hồi.
2. $(-3, 2)$ có là nghiệm với $d = 2$ không? Viết nó dưới dạng $\pm\varepsilon^n$.
3. Chứng minh rằng $y_n$ chẵn với mọi $n$ khi $d = 2$.
:::
