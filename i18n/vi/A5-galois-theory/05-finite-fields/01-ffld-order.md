---
title: Các trường có p^n phần tử
source: content/A5-galois-theory/05-finite-fields/01-ffld-order.md
source_hash: "5345081a"
translator: agent
reviewed_by: ""
---

Các trường $\mathbb{F}_p = \mathbb{Z}/p\mathbb{Z}$ là các trường hữu hạn của A2 và A4. Mục này chứng tỏ rằng mọi trường hữu hạn có số phần tử là một lũy thừa của số nguyên tố, và dựng các trường đầu tiên có kích thước không phải số nguyên tố.

## Kích thước của một trường hữu hạn

::: definition def:ffld-finite-field (Trường hữu hạn)
Một **trường hữu hạn** là một trường có hữu hạn phần tử. Một trường hữu hạn cũng được gọi là một **trường Galois**.
:::

::: lean def:ffld-finite-field
:::

Một trường hữu hạn $F$ không thể chứa $\mathbb{Q}$, nên đặc số của nó là một số nguyên tố $p$, và trường nguyên tố của nó là $\mathbb{F}_p$. Khi đó $F$ là một không gian vectơ trên $\mathbb{F}_p$ với một số chiều hữu hạn $n$, và nó có $p^n$ phần tử. Đây là @prop:fld-finite-field-size của A2. Trong ngôn ngữ của Chương 1, $F/\mathbb{F}_p$ là một mở rộng hữu hạn bậc $n$.

Vậy không có trường nào có 6, 10 hay 12 phần tử. Câu hỏi là chiều ngược lại: với những lũy thừa nguyên tố $q = p^n$ nào thì có một trường có $q$ phần tử, và có bao nhiêu trường như vậy? @sec:ffld-exist trả lời: đúng một trường với mỗi $q$, sai khác một đẳng cấu.

## Dựng một trường từ một đa thức bất khả quy

Cho $f \in \mathbb{F}_p[x]$ bất khả quy bậc $n$. Theo Chương 1, thương $\mathbb{F}_p[x]/(f)$ là một trường, và các phần tử của nó là các lớp của các đa thức bậc nhỏ hơn $n$. Có $p^n$ lớp như vậy, mỗi lớp ứng với một cách chọn $n$ hệ số. A4 đã chứng minh rằng các đa thức bất khả quy có mọi bậc đều tồn tại (@cor:irrt-exists), nên một trường có $p^n$ phần tử tồn tại với mọi $p$ và $n$. @sec:ffld-exist cho một chứng minh thứ hai không cần đếm.

::: example ex:ffld-f4 (Trường có bốn phần tử)
Đa thức bậc hai bất khả quy duy nhất trên $\mathbb{F}_2$ là $x^2 + x + 1$, vì $x^2$, $x^2 + 1 = (x + 1)^2$ và $x^2 + x$ đều có nghiệm. Gọi $\alpha$ là lớp của $x$ trong $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$. Các phần tử là $0, 1, \alpha, \alpha + 1$, và $\alpha^2 = \alpha + 1$. Vậy
$$ \alpha \cdot \alpha = \alpha + 1, \quad \alpha(\alpha + 1) = \alpha^2 + \alpha = 1, \quad (\alpha + 1)^2 = \alpha^2 + 1 = \alpha . $$
Nhóm $\mathbb{F}_4^\times = \{1, \alpha, \alpha^2\}$ là nhóm cyclic cấp 3, và $\alpha^2 = \alpha + 1 = \alpha^{-1}$.
:::

::: pitfall pit:ffld-not-zmod (Trường có bốn phần tử không phải là các số nguyên modulo 4)
Vành $\mathbb{Z}/4\mathbb{Z}$ cũng có bốn phần tử, nhưng nó không phải là một trường: $2 \cdot 2 = 0$. Trong $\mathbb{F}_4$ ta có $1 + 1 = 0$, nên nhóm cộng của nó là $\mathbb{Z}/2 \times \mathbb{Z}/2$, còn $\mathbb{Z}/4\mathbb{Z}$ có một phần tử có cấp cộng 4. Với $n \geq 2$, trường $\mathbb{F}_{p^n}$ không bao giờ là $\mathbb{Z}/p^n\mathbb{Z}$.
:::

::: example ex:ffld-f8 (Trường có tám phần tử)
Đa thức bậc ba $x^3 + x + 1$ không có nghiệm trong $\mathbb{F}_2$, nên nó bất khả quy. Trong $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$, lớp $\alpha$ của $x$ thỏa $\alpha^3 = \alpha + 1$. Các lũy thừa của nó là
$$ \begin{array}{c|ccccccc} k & 0 & 1 & 2 & 3 & 4 & 5 & 6 \\ \hline \alpha^k & 1 & \alpha & \alpha^2 & \alpha + 1 & \alpha^2 + \alpha & \alpha^2 + \alpha + 1 & \alpha^2 + 1 \end{array} $$
và $\alpha^7 = \alpha^3 + \alpha = 1$. Bảy lũy thừa này là bảy phần tử khác không. Giờ đây tích là tổng các số mũ: $(\alpha + 1)(\alpha^2 + 1) = \alpha^3\alpha^6 = \alpha^9 = \alpha^2$. Nghịch đảo là hiệu: $(\alpha + 1)^{-1} = \alpha^{-3} = \alpha^4 = \alpha^2 + \alpha$. @fig:ffld-opening là bảng nhân đầy đủ.
:::

## Một trường có chín phần tử

Trên $\mathbb{F}_3$ các số chính phương là $0$ và $1$, nên $-1 = 2$ không phải là một số chính phương và $x^2 + 1$ bất khả quy. Trường $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + 1)$ là $\mathbb{F}_3[i]$ với $i^2 = -1$, một tương tự của các số phức. Các phần tử của nó là $a + bi$ với $a, b \in \mathbb{F}_3$.

::: example ex:ffld-f9 (Các lũy thừa của 1 + i trong trường có chín phần tử)
Trong $\mathbb{F}_9 = \mathbb{F}_3[i]$, đặt $g = 1 + i$. Khi đó $g^2 = 1 + 2i + i^2 = 2i$ và $g^4 = (2i)^2 = 4i^2 = -4 = 2$. Vậy $g^8 = 4 = 1$, và $g$ có cấp 8. Các lũy thừa của nó là
$$ 1,\ 1 + i,\ 2i,\ 1 + 2i,\ 2,\ 2 + 2i,\ i,\ 2 + i , $$
tất cả tám phần tử khác không (@fig:ffld-f9). Phần tử $i$ có cấp 4, nên nó không cho mọi phần tử khác không. Phần tử sinh $g$ là một nghiệm của $x^2 + x + 2$, vì $g^2 + g + 2 = 2i + 1 + i + 2 = 0$. Vậy $\mathbb{F}_3[x]/(x^2 + x + 2)$ là cùng trường đó trong các tọa độ khác.
:::

::: figure fig:ffld-f9 {fig=a5-ffld-f9 width=0.6}
Chín phần tử $a + bi$ của $\mathbb{F}_9 = \mathbb{F}_3[i]$, với $a$ theo các cột và $b$ theo các hàng. Các mũi tên đi theo các lũy thừa $(1 + i)^k$ với $k = 0, \dots, 7$; chúng đi qua mọi phần tử khác không và trở về 1.
:::

Trong cả ba ví dụ, một phần tử duy nhất sinh ra các phần tử khác không bằng phép nhân. @sec:ffld-cyclic chứng minh rằng điều này luôn xảy ra.

::: check chk:ffld-order
1. Có một trường có 15 phần tử không? Có 25? Có 27?
2. Trong $\mathbb{F}_8$ của @ex:ffld-f8, tính $(\alpha^2 + \alpha)(\alpha^2 + \alpha + 1)$ và $(\alpha^2 + 1)^{-1}$.
3. Chứng tỏ rằng $x^2 + 1$ khả quy trên $\mathbb{F}_5$, nên $\mathbb{F}_5[x]/(x^2 + 1)$ không phải là một trường.
:::
