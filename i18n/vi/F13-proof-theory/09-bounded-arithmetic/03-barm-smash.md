---
title: "Tốc độ thích hợp"
source: content/F13-proof-theory/09-bounded-arithmetic/03-barm-smash.md
source_hash: "08fe39f7"
translator: agent
reviewed_by: ""
---

Với $+$ và $\cdot$, các giá trị của hạng thức có độ dài vào khoảng một hằng số nhân với độ dài của $x$. Hàm $2^x$ có các giá trị mà độ dài lớn bằng chính $x$. Mục này tìm điểm ở giữa: một phép toán mới, mà khi lặp lại thì cho các số có độ dài là những đa thức theo độ dài của $x$.

## Vì sao một thừa số hằng là chưa đủ?

Hãy nghĩ đến một chương trình nhận $n$ chữ số và lập một bảng có $n$ hàng và $n$ cột, như bạn làm khi nhân bằng tay. Nếu ta muốn nói về cả bảng như một số duy nhất, số này có khoảng $n \cdot n$ chữ số. Không hạng thức nào với $+$ và $\cdot$ lớn như vậy, nên theo định lý Parikh, lý thuyết $\mathsf{I}\Delta_0$ không thể chứng minh rằng với mỗi $x$ có một bảng như thế. Ta cần một phép toán nhân các *độ dài* với nhau.

## Độ dài và phép toán mới

Từ đây trở đi, chữ số là chữ số nhị phân. Chẳng hạn, 5 được viết là 101 và 9 được viết là 1001.

::: definition def:barm-smash (Độ dài và hàm thăng) {lean="none: Mathlib có độ dài nhị phân của một số, nhưng không có phép toán này"}
*Độ dài* $|x|$ của một số $x$ là số chữ số nhị phân của nó, và $|0| = 0$. **Hàm thăng** (smash function) là hàm
$$ x \mathbin{\#} y = 2^{|x| \cdot |y|} . $$
:::

Vậy $|x|$ là số $n$ nhỏ nhất với $x < 2^n$. Số $2^n$ có $n + 1$ chữ số, gồm một chữ số 1 và $n$ chữ số 0. Do đó
$$ |x \mathbin{\#} y| = |x| \cdot |y| + 1 . $$ {#eq:barm-smash-length}

::: example ex:barm-smash (Các giá trị)
Ta có $|5| = 3$ và $|9| = 4$. Vậy $5 \mathbin{\#} 9 = 2^{3 \cdot 4} = 4096$, một số có 13 chữ số. Chỉ các độ dài mới có vai trò, nên $4 \mathbin{\#} 15$ cũng bằng 4096. Có hai trường hợp nhỏ: $x \mathbin{\#} 0 = 2^0 = 1$, và $x \mathbin{\#} 1 = 2^{|x|}$, số nhỏ nhất trong các lũy thừa của hai lớn hơn $x$.

Bây giờ hãy áp dụng phép toán này nhiều lần liên tiếp. Với $x = 99999$, ta có $|x| = 17$.

| Hạng thức | Độ dài khi $x = 99999$ | Độ dài khi $\lvert x \rvert = n$ |
| --- | --- | --- |
| $x$ | 17 | $n$ |
| $x \cdot x$ | 34 | nhiều nhất $2n$ |
| $x \mathbin{\#} x$ | 290 | $n^2 + 1$ |
| $x \mathbin{\#} (x \mathbin{\#} x)$ | 4931 | $n^3 + n + 1$ |
| $x \mathbin{\#} (x \mathbin{\#} (x \mathbin{\#} x))$ | 83828 | $n^4 + n^2 + n + 1$ |
| $2^x$ | 100000 | ít nhất $2^{n - 1} + 1$ |
:::

Mỗi ký hiệu $\#$ thêm vào làm tăng số mũ của $n$ lên một. Mệnh đề sau nói rằng bằng cách này ta được mọi đa thức, và không được thứ gì dài hơn.

::: proposition prop:barm-growth (Hạng thức và đa thức) {lean="none: dự kiến làm trong mô đun Lean của chương này, và chưa được làm"}

1. Với mỗi hạng thức $t(\vec{x})$ có các ký hiệu $0, S, +, \cdot, \#$, có một đa thức $p$ với các hệ số thuộc $\mathbb{N}$ sao cho $|t(\vec{x})| \le p(|x_1|, \dots, |x_k|)$ với mọi $\vec{x}$.
2. Với mỗi đa thức $p$ có các hệ số thuộc $\mathbb{N}$, có một hạng thức $t(\vec{x})$ như vậy sao cho $p(|x_1|, \dots, |x_k|) < |t(\vec{x})|$ với mọi $\vec{x}$. Vậy $t(\vec{x})$ lớn hơn mỗi số có nhiều nhất $p(|x_1|, \dots, |x_k|)$ chữ số.
:::

::: proof

1. Ta chứng minh bằng quy nạp theo hạng thức. Với 0, lấy đa thức 0, và với $x_i$, lấy $|x_i|$. Với các phép toán, ta có
$$ |S(x)| \le |x| + 1 , \quad |x + y| \le |x| + |y| + 1 , \quad |x \cdot y| \le |x| + |y| , \quad |x \mathbin{\#} y| = |x| \cdot |y| + 1 . $$
Bất đẳng thức thứ ba đúng vì từ $x < 2^{|x|}$ và $y < 2^{|y|}$ ta suy ra $x \cdot y < 2^{|x| + |y|}$. Hai bất đẳng thức đầu cũng tương tự. Nếu $p$ và $q$ ứng với $t$ và $s$ thì các đa thức $p + 1$, $p + q + 1$, $p + q$ và $p \cdot q + 1$ ứng với $S(t)$, $t + s$, $t \cdot s$ và $t \mathbin{\#} s$. Ở đây ta dùng tính chất: các đa thức với hệ số thuộc $\mathbb{N}$ không giảm khi các đối số của chúng tăng.

2. Một đa thức được dựng từ các hằng số và các biến bằng các tổng và các tích, nên ta quy nạp theo cách dựng này. Với một hằng số $c$, lấy một số hạng số có nhiều hơn $c$ chữ số. Với biến $|x_i|$, lấy $x_i + x_i + \bar{1}$, hạng thức này có $|x_i| + 1$ chữ số. Bây giờ cho $p < |t|$ và $q < |s|$. Khi đó $p + 1 \le |t|$ và $q + 1 \le |s|$, nên
$$ p + q < (p + 1) \cdot (q + 1) \le |t| \cdot |s| < |t \mathbin{\#} s| . $$
Ta cũng có $p \cdot q < (p + 1) \cdot (q + 1)$. Vậy cùng một hạng thức $t \mathbin{\#} s$ dùng được cho cả tổng lẫn tích. Về khẳng định cuối: một số có ít chữ số hơn $t(\vec{x})$ thì nhỏ hơn $t(\vec{x})$.
:::

Chẳng hạn, lấy đa thức $n \cdot n + 3$, với $n = |x|$. Chứng minh cho ta hạng thức $\bigl( (x + x + 1) \mathbin{\#} (x + x + 1) \bigr) \mathbin{\#} 8$, vì 8 có 4 chữ số. Với $x = 5$, độ dài của hạng thức này là $(4 \cdot 4 + 1) \cdot 4 + 1 = 69$, còn đa thức có giá trị 12. Vậy cận trong chứng minh khá rộng, và điều đó không có hại gì.

@fig:barm-smash so sánh bốn độ dài ở đầu chương, xem như các hàm theo $n$.

::: figure fig:barm-smash {fig=f13-barm-smash width=0.95}
Độ dài của bốn số, với $x$ là số lớn nhất có $n$ chữ số. Cả hai trục có thang chia mà mỗi bước là nhân với một hằng số. Trong thang này, một đa thức trở thành gần như một đường thẳng, còn độ dài của $2^x$ cong lên phía trên và vượt xa mỗi đường thẳng.
:::

Ký hiệu $\#$ do E. Nelson đưa ra [@buss1998fragments, Mục 1.3.3]. Trong một lý thuyết chỉ có $+$ và $\cdot$, thay vào đó người ta có thể thêm tiên đề nói rằng số $x \mathbin{\#} y$ tồn tại với mọi $x$ và $y$. J. Paris và A. Wilkie đã làm việc với một tiên đề loại này [@buss1995a]. Ta chọn cách thêm ký hiệu, vì khi đó các hạng thức của ta có độ lớn thích hợp ngay từ đầu.

::: check chk:barm-smash

1. Tính $|12|$, $|16|$ và $12 \mathbin{\#} 16$.
2. Số $(x \mathbin{\#} y) \mathbin{\#} z$ có bằng $x \mathbin{\#} (y \mathbin{\#} z)$ với mọi $x, y, z$ không?
3. Cho một lý thuyết có các ký hiệu $0, S, +, \cdot, \#$, và giả sử định lý Parikh đúng cho lý thuyết ấy. Nó có thể chứng minh rằng $2^x$ tồn tại với mọi $x$ không?
:::
