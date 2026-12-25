---
title: "Cận Hamming"
source: content/D5-coding-theory/04-bounds/03-cbd-hamming.md
source_hash: "603b6a59"
translator: agent
reviewed_by: ""
---

Một mã sửa được $t$ lỗi có các quả cầu bán kính $t$ quanh các từ mã rời nhau. Không gian chỉ có $q^n$ từ, và điều này giới hạn số quả cầu. Ta đã dùng ý này cho một mã trong @ex:chan-no-six. Nhắc lại rằng $V_q(n, t) = \sum_{i=0}^{t} \binom{n}{i} (q - 1)^i$ là số từ trong một quả cầu bán kính $t$ (@thm:chan-ball-volume).

::: theorem thm:cbd-hamming (Cận Hamming)
Cho $1 \le d \le n$ và $t = \lfloor (d - 1)/2 \rfloor$. Khi đó
$$ A_q(n, d) \, V_q(n, t) \le q^n . $$ {#eq:cbd-hamming}
Đây là **cận Hamming**, hay cận xếp cầu.
:::

::: proof
Cho $C$ là một mã có $M = A_q(n, d)$ từ với mọi khoảng cách ít nhất là $d$. Giả sử một từ $y$ nằm trong các quả cầu bán kính $t$ quanh hai từ mã khác nhau $c$ và $c'$. Khi đó theo bất đẳng thức tam giác, $d(c, c') \le d(c, y) + d(y, c') \le 2t \le d - 1$, điều này không thể xảy ra. Vậy $M$ quả cầu đôi một rời nhau, như trong @fig:cbd-hamming. Mỗi quả cầu có $V_q(n, t)$ từ, và tổng cộng chúng có nhiều nhất $q^n$ từ.
:::

::: lean thm:cbd-hamming
:::

::: figure fig:cbd-hamming {fig=d5-cbd-hamming width=0.7}
Toàn bộ 64 từ nhị phân độ dài 6, với ba bit đầu chỉ hàng và ba bit cuối chỉ cột. Tám từ mã có khung đậm, và mỗi quả cầu bán kính 1 gồm 7 ô có cùng một số. Các quả cầu phủ 56 từ.
:::

Trong @fig:cbd-hamming ta có $n = 6$ và $d = 3$, nên $t = 1$ và $64/7 \approx 9.1$. Cận Hamming cho phép 9 từ mã, nhưng không có mã nào như vậy: $A_2(6, 3) = 8$. Tám từ nằm ngoài các quả cầu không chứa quả cầu bán kính 1 nào.

::: example ex:cbd-hamming-ten (Độ dài 10, khoảng cách 5)
Ở đây $t = 2$ và $V_2(10, 2) = 1 + 10 + 45 = 56$. Vậy $A_2(10, 5) \le 1024/56 \approx 18.3$, và $A_2(10, 5) \le 18$ vì kích thước là một số nguyên. Cận Singleton chỉ cho 64. Mục tiếp theo cho một cận tốt hơn cả hai cận này trong trường hợp này.
:::

Một mã có dấu bằng trong @eq:cbd-hamming được gọi là mã hoàn hảo. Các quả cầu bán kính $t$ của nó lấp đầy toàn bộ không gian.

::: example ex:cbd-perfect (Các mã có dấu bằng, từ Chương 3)
Mã Hamming nhị phân độ dài $n = 2^r - 1$ có $2^{n - r}$ từ và $d = 3$. Các quả cầu của nó có $1 + n = 2^r$ từ, và $2^{n - r} \cdot 2^r = 2^n$. Mã Golay nhị phân có độ dài 23, có $2^{12}$ từ và $d = 7$. Các quả cầu bán kính 3 của nó có $1 + 23 + 253 + 1771 = 2048 = 2^{11}$ từ, và $2^{12} \cdot 2^{11} = 2^{23}$. Vậy $A_2(2^r - 1, 3) = 2^{n - r}$ và $A_2(23, 7) = 4096$.
:::

Với $d$ chẵn, cận này bỏ phí một phần thông tin. Bán kính $t$ là như nhau với $d = 5$ và $d = 6$. Với các mã nhị phân, ta có thể dùng @lem:cbd-change-length trước. Với $n = 8$ và $d = 4$, cận cho $256/9$, tức là nhiều nhất 28 từ. Nhưng $A_2(8, 4) = A_2(7, 3) \le 128/8 = 16$, và đây là giá trị đúng.

::: check chk:cbd-hamming
1. Tính cận Hamming cho $A_2(9, 3)$ và so sánh nó với @fig:cbd-opening.
2. Với những $d$ nào thì cận Hamming chỉ là khẳng định tầm thường $A_q(n, d) \le q^n$?
3. Chứng minh rằng tetracode, với $q = 3$, $n = 4$ và $d = 3$, đạt cận Hamming.
:::
