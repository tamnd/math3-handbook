---
title: "Các dạng xoắn"
source: content/T4-elliptic-curves/11-congruent-numbers/04-cnum-twists.md
source_hash: "447e1eec"
translator: agent
reviewed_by: ""
---

Mọi đường cong $E_n$ đều có $j = 1728$, nên trên $\mathbb{C}$ chúng là một đường cong duy nhất (@thm:glaw-j-classifies). Trên $\mathbb{Q}$ chúng khác nhau, và sự khác nhau đó là một căn bậc hai của $n$. Mục này làm rõ điều đó, đếm số điểm của $E_n$ trên $\mathbb{F}_p$, và phát biểu điều mà các số đếm này gợi ý về tính chẵn lẻ của hạng.

## Xoắn bậc hai

::: definition def:cnum-twist (Xoắn bậc hai)
Cho $K$ là một trường với $2 \neq 0$, cho $E : y^2 = x^3 + ax + b$ là một đường cong eliptic trên $K$, và cho $d \in K^\times$. Ta gọi đường cong sau đây là **xoắn bậc hai** của $E$ bởi $d$:
$$ E^{(d)} : y^2 = x^3 + d^2a\,x + d^3b . $$
:::

Biệt thức của nó bằng $d^6$ nhân với biệt thức của $E$, nên $E^{(d)}$ là một đường cong eliptic. Ba sự kiện sau suy ra từ các phép co giãn của @eq:glaw-short-scaling.

- Trên $K(\sqrt d)$, phép thế $x = dX$, $y = d\sqrt{d}\,Y$ biến $E^{(d)}$ thành $E$. Vậy $E^{(d)}$ và $E$ đẳng cấu trên $K(\sqrt d)$, và $E^{(d)}$ là một dạng xoắn theo nghĩa của Chương 2.
- Với $k \in K^\times$, xoắn bởi $dk^2$ đẳng cấu trên $K$ với xoắn bởi $d$, qua $(x, y) \mapsto (k^2x, k^3y)$. Nếu $d$ là một số chính phương, $E^{(d)} \cong E$ trên $K$.
- Ánh xạ $(x, y) \mapsto (dx, d^2y)$ gửi đường cong $dy^2 = x^3 + ax + b$ lên $E^{(d)}$, vì $(d^2y)^2 = d^3 \cdot dy^2$.

Với $E_1 : y^2 = x^3 - x$ và $d = n$, xoắn là $y^2 = x^3 - n^2x$. Vậy $E_n = E_1^{(n)}$, tức xoắn của một đường cong duy nhất bởi từng $n$. Theo sự kiện thứ ba, $n$ là số đồng dư khi và chỉ khi đường cong $ny^2 = x^3 - x$ có một điểm hữu tỉ với $y \neq 0$. Phần lớn các tài liệu nghiên cứu phát biểu bài toán ở dạng này. Chẳng hạn, điểm $(-4, 6)$ của $E_5$ tương ứng với điểm $(-4/5, 6/25)$ của $5y^2 = x^3 - x$, và quả thật $5 \cdot 36/625 = 36/125 = -64/125 + 4/5$.

## Đếm số điểm của các dạng xoắn

Cho $p$ là một số nguyên tố lẻ với $p \nmid n$. Viết $a_p(E) = p + 1 - \#E(\mathbb{F}_p)$ cho vết Frobenius (@def:ecff-trace).

::: proposition prop:cnum-twist-count (Số điểm của $E_n$ trên $\mathbb{F}_p$)
Cho $p$ là một số nguyên tố lẻ với $p \nmid n$. Khi đó
$$ \#E_n(\mathbb{F}_p) = p + 1 - \left( \frac{n}{p} \right) a_p(E_1) . $$ {#eq:cnum-twist-count}
Vậy $\#E_n(\mathbb{F}_p) = p + 1$ nếu $p \equiv 3 \pmod 4$. Nếu $p \equiv 1 \pmod 4$, thì $\#E_n(\mathbb{F}_p) = p + 1 - 2A\left(\frac{n}{p}\right)$, với $A$ như trong @thm:cmul-gaussian-count.
:::

::: proof
Theo @prop:ecff-legendre-count,
$$ \#E_n(\mathbb{F}_p) = p + 1 + \sum_{x \in \mathbb{F}_p} \left( \frac{x^3 - n^2x}{p} \right) . $$
Vì $p \nmid n$, ánh xạ $u \mapsto nu$ là một song ánh của $\mathbb{F}_p$. Đặt $x = nu$. Khi đó $x^3 - n^2x = n^3(u^3 - u)$, và $\left(\frac{n^3}{p}\right) = \left(\frac{n}{p}\right)$ theo @prop:qres-multiplicative. Vậy tổng bằng $\left(\frac{n}{p}\right)$ nhân với tổng của $E_1$, tức là $-a_p(E_1)$. Với $p \equiv 3 \pmod 4$, $a_p(E_1) = 0$ theo @prop:ecff-x3-minus-x. Với $p \equiv 1 \pmod 4$, $a_p(E_1) = 2A$ theo @thm:cmul-gaussian-count.
:::

::: example ex:cnum-minus-one (Xoắn bởi $-1$)
Chứng minh của @prop:cnum-twist-count đúng cho mọi số nguyên $n$ với $p \nmid n$, kể cả các số âm. Vì $b = 0$ với $E_1$, xoắn bởi $d$ là $y^2 = x^3 - d^2x$, và nó chỉ phụ thuộc vào $d^2$. Vậy $E_{-1}$ chính là $E_1$. Với $p \equiv 3 \pmod 4$, $-1$ không phải là số chính phương theo môđun $p$ (@thm:qres-supplements), và @eq:cnum-twist-count với $n = -1$ trở thành $\#E_1(\mathbb{F}_p) = p + 1 + a_p(E_1)$. Do đó $a_p(E_1) = -a_p(E_1)$, nên $a_p(E_1) = 0$. Đây là một chứng minh thứ hai rằng $\#E_1(\mathbb{F}_p) = p + 1$ với các $p$ này, và nó cho thấy số đếm đến từ đâu: đường cong là xoắn của chính nó bởi một số không chính phương.
:::

Lấy $p = 13 = 3^2 + 2^2$. Ở đây $A = 3$ và $B = 2$, vì $3 + 2 \equiv 1 \pmod 4$, nên $a_{13}(E_1) = 6$ và $\#E_1(\mathbb{F}_{13}) = 8$. Các số chính phương theo môđun 13 là 1, 3, 4, 9, 10 và 12. Vậy $\#E_n(\mathbb{F}_{13}) = 8$ với $n \equiv 1, 3, 4, 9, 10, 12$ và $\#E_n(\mathbb{F}_{13}) = 20$ với $n \equiv 2, 5, 6, 7, 8, 11$ (@fig:cnum-twist). Một phép đếm tất cả các điểm bằng máy cho cùng kết quả, với $n = 1$ đến $12$.

::: figure fig:cnum-twist {fig=t4-cnum-twist width=0.95}
Số điểm của $E_n$ trên $\mathbb{F}_{13}$ với $n = 1, \dots, 12$, vẽ thành các cột. Sáu giá trị $n$ là số chính phương theo môđun 13 có 8 điểm, và sáu giá trị còn lại có 20 điểm. Đường nét đứt là $p + 1 = 14$, và các cột nằm thấp hơn hoặc cao hơn nó đúng $a_{13} = 6$.
:::

Vậy vết của $E_n$ là vết của $E_1$ nhân với dấu $\left(\frac{n}{p}\right)$. Chương 12 dựng hàm L của một đường cong từ các số $a_p$. Khi đó hàm L của $E_n$ là hàm L của $E_1$ với các hệ số được nhân với các dấu $\left(\frac{n}{p}\right)$. Dáng điệu của nó tại $s = 1$ là chủ đề của phần còn lại của chương này.

## Tính chẵn lẻ của hạng

Hàm L của một đường cong eliptic trên $\mathbb{Q}$ thỏa mãn một phương trình hàm liên hệ $s$ với $2 - s$, với một dấu $w(E) = \pm 1$ đứng trước, tức số gốc (root number) của Chương 12. Nếu $w(E) = -1$, hàm L triệt tiêu tại $s = 1$ với cấp lẻ. Giả thuyết Birch và Swinnerton-Dyer, cũng được phát biểu trong Chương 12, dự đoán rằng cấp triệt tiêu này chính là hạng. Với các đường cong $E_n$, dấu này có một công thức đơn giản.

::: theorem thm:cnum-parity (Tính chẵn lẻ của hạng, chỉ phát biểu)
Cho $n \geq 1$ không có ước chính phương, và cho $s$ là hạng Selmer của $E_n$ từ Chương 5, sao cho $|S^{(2)}(E_n/\mathbb{Q})| = 2^{s + 2}$.

1. Số gốc của $E_n$ là $w(E_n) = +1$ nếu $n \equiv 1, 2, 3 \pmod 8$, và $w(E_n) = -1$ nếu $n \equiv 5, 6, 7 \pmod 8$.
2. Hạng Selmer $s$ lẻ khi và chỉ khi $n \equiv 5, 6, 7 \pmod 8$.
3. Nếu Ш của $E_n$ hữu hạn, thì hạng $r$ của $E_n$ thỏa mãn $r \equiv s \pmod 2$. Vậy $r$ lẻ, và nói riêng là dương, khi và chỉ khi $n \equiv 5, 6, 7 \pmod 8$.
:::

Ta không chứng minh định lý này. Phần 1 là một phép tính với phương trình hàm [@koblitz1993, Chapter II; @tian2014, Section 1]. Phần 2 nằm trong phụ lục của Monsky cho [@heathbrown1994]. Phần 3 suy ra từ phần 2 và dãy Selmer (@thm:tdsc-selmer-sequence), vì $s = r + \dim$ Ш$[2]$. Một Ш hữu hạn là một tích $A \times A$ nhờ phép ghép cặp của Cassels, nên Ш$[2]$ có số chiều chẵn [@silverman2009, Chapter X].

Bảng của Chương 5 kiểm chứng phần 2 với $n \leq 50$. Cả 17 số $n \leq 50$ không có ước chính phương với $n \equiv 5, 6, 7 \pmod 8$ đều có $s = 1$. 14 số còn lại có $s = 0$, trừ $n = 17$, 34 và 41 có $s = 2$. Phép kiểm thử `TestTunnellDescent` kiểm tra, bằng gói `examples/T4/descent`, tính chẵn lẻ của $s$ và việc $s = 0$ khiến tiêu chuẩn của Tunnell không thỏa.

Vậy, nếu thừa nhận Ш hữu hạn, mọi số $n \equiv 5, 6, 7 \pmod 8$ không có ước chính phương đều là số đồng dư. Không có giả thiết đó, tính đến tháng 12 năm 2026, với phần lớn các $n$ này chưa có chứng minh nào đã được bình duyệt rằng $n$ là số đồng dư, và @sec:cnum-known liệt kê những gì đã được chứng minh. Với $n \equiv 1, 2, 3 \pmod 8$, tính chẵn lẻ dự đoán một hạng chẵn, có thể là 0 hoặc từ 2 trở lên: $n = 41$ là số đồng dư, còn $n = 1$ thì không.

::: check chk:cnum-twists
1. Hãy viết $E_{10}$ thành một xoắn của $E_1$, và cho biết trên trường nào hai đường cong trở nên đẳng cấu.
2. Hãy tìm $\#E_2(\mathbb{F}_{13})$ và $\#E_3(\mathbb{F}_{13})$ từ @eq:cnum-twist-count.
3. @thm:cnum-parity dự đoán gì với $n = 13$, 14 và 17?
:::
