---
title: "Dấu của các nghiệm và cách kiểm tra nhanh"
source: content/S15-polynomials-and-quadratic-equations/11-sum-product/04-vieta-signs.md
source_hash: "fee0fd88"
translator: agent
reviewed_by: ""
---

Phương trình $3x^2 + 100x - 1 = 0$ có nghiệm dương không? Công thức nghiệm trả lời được câu hỏi này, với một ít tính toán. Hệ thức Vi-ét trả lời ngay: tích các nghiệm là $-\frac13 < 0$, nên một nghiệm dương và nghiệm kia âm. Trong mục này ta đọc dấu của các nghiệm từ các hệ số, và ta kiểm tra nhanh các lời giải.

## Dấu từ tổng và tích

::: proposition prop:vieta-signs (Dấu của các nghiệm)
Cho $a \ne 0$, và xét $ax^2 + bx + c = 0$ với $D = b^2 - 4ac$, $S = -\frac{b}{a}$ và $P = \frac{c}{a}$.

1. Nếu $P < 0$, thì $D > 0$, và phương trình có hai nghiệm trái dấu.
2. Phương trình có hai nghiệm dương (có thể bằng nhau) khi và chỉ khi $D \ge 0$, $S > 0$ và $P > 0$.
3. Phương trình có hai nghiệm âm (có thể bằng nhau) khi và chỉ khi $D \ge 0$, $S < 0$ và $P > 0$.
4. Nếu $P = 0$, thì một nghiệm bằng 0, và nghiệm kia là $S$.
:::

::: proof
1. $P = \frac{c}{a} < 0$ có nghĩa là $a$ và $c$ trái dấu, nên $ac < 0$. Khi đó $D = b^2 - 4ac > b^2 \ge 0$, và có hai nghiệm $r$ và $s$. Tích $rs = P$ của chúng âm, nên một nghiệm dương và nghiệm kia âm.

2. Giả sử cả hai nghiệm đều dương. Khi đó các nghiệm tồn tại, nên $D \ge 0$, và $S = r + s > 0$ và $P = rs > 0$. Ngược lại, giả sử $D \ge 0$, $S > 0$ và $P > 0$. Khi đó các nghiệm $r$ và $s$ tồn tại. Vì $rs > 0$, không nghiệm nào bằng 0, và chúng cùng dấu. Nếu cả hai đều âm, thì $r + s < 0$, nhưng $S > 0$. Vậy cả hai đều dương.

3. Cách chứng minh giống như phần 2, với các dấu của tổng đổi cho nhau.

4. Nếu $P = 0$, thì $c = 0$, và $ax^2 + bx = x(ax + b)$. Các nghiệm là $0$ và $-\frac{b}{a} = S$.
:::

Phần 1 không cần biệt thức: khi $a$ và $c$ trái dấu, các nghiệm luôn tồn tại. Các phần 2 và 3 cần biệt thức. Phương trình $x^2 + x + 1 = 0$ có $S = -1 < 0$ và $P = 1 > 0$, nhưng nó hoàn toàn không có nghiệm.

::: example ex:vieta-signs
(a) $2x^2 - 9x + 4 = 0$. Ở đây $D = 81 - 32 = 49 > 0$, $S = \frac92 > 0$ và $P = 2 > 0$. Cả hai nghiệm đều dương. (Chúng là 4 và $\frac12$.)

(b) $x^2 + 7x + 11 = 0$. Ở đây $D = 49 - 44 = 5 > 0$, $S = -7 < 0$ và $P = 11 > 0$. Cả hai nghiệm đều âm.

(c) $3x^2 + 100x - 1 = 0$. Ở đây $P = -\frac13 < 0$. Các nghiệm trái dấu. Tổng $S = -\frac{100}{3}$ âm, nên nghiệm âm ở xa 0 hơn nghiệm dương.
:::

Khi $a > 0$, parabol $y = ax^2 + bx + c$ quay lên trên và cắt trục $y$ tại độ cao $c$. @fig:vieta-signs-graphs cho thấy ba trường hợp. Nếu $c < 0$, đồ thị nằm dưới trục $x$ tại $x = 0$ và nằm trên trục đó ở rất xa về bên trái và rất xa về bên phải. Vậy nó cắt trục $x$ một lần ở mỗi phía của 0. Đây là phần 1 của mệnh đề trên một hình vẽ.

::: figure fig:vieta-signs-graphs {fig=s15-vieta-signs-graphs width=1}
Ba parabol quay lên trên và các nghiệm của chúng. (a) $y = x^2 - 5x + 4$: $S = 5$, $P = 4$, hai nghiệm dương. (b) $y = x^2 + 5x + 4$: $S = -5$, $P = 4$, hai nghiệm âm. (c) $y = x^2 - 2x - 3$: $P = -3$, hai nghiệm trái dấu, và đồ thị cắt trục $y$ ở dưới 0.
:::

@fig:vieta-sign-regions đặt mọi trường hợp vào mặt phẳng của $S$ và $P$ ở Mục 2. Ở dưới trục $S$ các nghiệm trái dấu. Giữa trục $S$ và parabol các nghiệm cùng dấu với $S$. Ở phía trên parabol không có nghiệm.

::: figure fig:vieta-sign-regions {fig=s15-vieta-sign-regions width=0.8}
Dấu của các nghiệm với mỗi điểm $(S, P)$. Ở phía trên parabol $P = \frac{S^2}{4}$: không có nghiệm. Giữa parabol và trục $S$: hai nghiệm dương ở bên phải, hai nghiệm âm ở bên trái. Ở dưới trục $S$: hai nghiệm trái dấu.
:::

## Các nghiệm 1 và $-1$

Hai phép thử nhanh tìm ra một nghiệm mà không cần công thức nào.

::: proposition prop:vieta-one-root (Khi 1 hoặc $-1$ là một nghiệm)
Cho $a \ne 0$.

1. Nếu $a + b + c = 0$, thì các nghiệm của $ax^2 + bx + c = 0$ là $1$ và $\frac{c}{a}$.
2. Nếu $a - b + c = 0$, thì các nghiệm của $ax^2 + bx + c = 0$ là $-1$ và $-\frac{c}{a}$.
:::

::: proof
1. Tại $x = 1$ đa thức có giá trị $a + b + c = 0$, nên $1$ là một nghiệm. Khi đó $D \ge 0$, và theo @thm:vieta-formulas tích các nghiệm là $\frac{c}{a}$. Vậy nghiệm còn lại là $\frac{c}{a} \div 1 = \frac{c}{a}$.

2. Tại $x = -1$ giá trị là $a - b + c = 0$, nên $-1$ là một nghiệm, và nghiệm còn lại là $\frac{c}{a} \div (-1) = -\frac{c}{a}$.
:::

::: example ex:vieta-one-root
(a) $5x^2 - 3x - 2 = 0$. Ở đây $5 - 3 - 2 = 0$, nên các nghiệm là $1$ và $-\frac25$.

(b) $2023x^2 + 2024x + 1 = 0$. Ở đây $2023 - 2024 + 1 = 0$, nên các nghiệm là $-1$ và $-\frac{1}{2023}$. Công thức nghiệm sẽ cần đến những số lớn.
:::

## Kiểm tra một lời giải

Sau khi bạn giải một phương trình, hệ thức Vi-ét cho một cách kiểm tra nhanh. Hãy cộng các nghiệm và nhân chúng, rồi so sánh với $-\frac{b}{a}$ và $\frac{c}{a}$.

::: example ex:vieta-check-solution
Một học sinh giải $2x^2 + 3x - 5 = 0$ và viết các nghiệm $1$ và $\frac52$. Kiểm tra: tổng phải là $-\frac32$, nhưng $1 + \frac52 = \frac72$. Câu trả lời sai. Tích $\frac52$ cũng sai dấu: nó phải là $-\frac52$. Vì $2 + 3 - 5 = 0$, nghiệm 1 là đúng, và nghiệm còn lại là $\frac{c}{a} = -\frac52$. Bây giờ tổng là $1 - \frac52 = -\frac32$, và câu trả lời qua được phép kiểm tra.
:::

::: pitfall pit:vieta-check-not-proof (Kiểm tra không phải là giải)
Hai số qua được phép kiểm tra cả tổng và tích là các nghiệm, theo @prop:vieta-converse. Nhưng chỉ kiểm tra tổng, hoặc chỉ kiểm tra tích, thì không chứng minh được điều gì. Các số $2$ và $3$ có tích bằng 6, giống như các nghiệm của $x^2 - 7x + 6 = 0$, nhưng các nghiệm là 1 và 6. Hãy kiểm tra cả hai.
:::

::: check chk:vieta-signs
1. Không giải, hãy tìm dấu của các nghiệm: (a) $x^2 - 8x + 5 = 0$ (b) $4x^2 + 9x + 2 = 0$ (c) $2x^2 - x - 7 = 0$ (d) $x^2 - 3x + 4 = 0$.
2. Giải bằng @prop:vieta-one-root: (a) $3x^2 - 7x + 4 = 0$ (b) $4x^2 + 3x - 1 = 0$.
3. Một học sinh nói rằng các nghiệm của $x^2 - 2x - 15 = 0$ là $-5$ và $3$. Hãy kiểm tra câu trả lời và sửa nó.
:::
