---
title: "Trong ba có bao nhiêu nửa?"
source: content/S5-fractions/10-dividing/01-how-many-halves.md
source_hash: "b43c9597"
translator: agent
reviewed_by: ""
---

Với số tự nhiên, $12 \div 3$ có thể có nghĩa là “Trong 12 có bao nhiêu số 3?” Bạn đếm các nhóm 3 trong 12, và bạn được 4 nhóm. Ta dùng ý nghĩa này để chia cho một phân số.

## Đếm các bước nhảy

Trong 3 có bao nhiêu nửa? Hãy nhìn @fig:fdiv-halves-line. Ta bắt đầu ở 0 và mỗi lần nhảy $\frac{1}{2}$. Ta đếm các bước nhảy cho đến khi tới 3.

::: figure fig:fdiv-halves-line {fig=s5-div-halves-line width=0.95}
Các bước nhảy $\frac{1}{2}$ từ 0 đến 3. Có 6 bước nhảy.
:::

Có 6 bước nhảy. Vậy $3 \div \frac{1}{2} = 6$. Mỗi cái nguyên có 2 nửa, và có 3 cái nguyên, nên có $3 \times 2 = 6$ nửa.

## Đếm các phần

Trong 2 có bao nhiêu phần ba? Hãy nhìn @fig:fdiv-thirds-strips. Hai cái nguyên, mỗi cái được cắt thành các phần ba, có 6 phần. Vậy $2 \div \frac{1}{3} = 6$.

::: figure fig:fdiv-thirds-strips {fig=s5-div-thirds-strips width=0.85}
Hai cái nguyên được cắt thành các phần ba. Trong 2 có 6 phần ba.
:::

Mỗi cái nguyên có 3 phần ba. Hai cái nguyên có $2 \times 3 = 6$ phần ba.

::: proposition prop:fdiv-whole-by-unit (Số tự nhiên chia cho phân số đơn vị)
Với các số tự nhiên $n$ và $b$, trong đó $b$ khác 0, $n \div \frac{1}{b} = n \times b$.
:::

::: proof (Vì sao lại như vậy)
$n \div \frac{1}{b}$ hỏi trong $n$ có bao nhiêu phần cỡ $\frac{1}{b}$. Một cái nguyên là $b$ phần cỡ $\frac{1}{b}$, như trong @fig:fdiv-thirds-strips. Vậy $n$ cái nguyên là $n \times b$ phần như thế.
:::

::: example ex:fdiv-four-by-fifth (Những cốc nước ép)
Một chai có 4 lít nước ép. Một cốc chứa $\frac{1}{5}$ lít. Kim rót đầy được bao nhiêu cốc? Mỗi lít rót đầy 5 cốc. Vậy 4 lít rót đầy $4 \div \frac{1}{5} = 4 \times 5 = 20$ cốc.
:::

::: example ex:fdiv-ribbon-quarters (Những đoạn ruy băng)
Ben có 6 m ruy băng. Ben cắt thành các đoạn dài $\frac{1}{4}$ m. Ben được bao nhiêu đoạn? Mỗi mét có 4 phần tư, nên $6 \div \frac{1}{4} = 6 \times 4 = 24$ đoạn.
:::

## Phép chia có thể cho một số lớn hơn

Với số tự nhiên, $12 \div 3$ nhỏ hơn 12. Nhưng $3 \div \frac{1}{2}$ lớn hơn 3. Vì sao? Khi ta chia cho một số nhỏ hơn 1, ta đếm các phần nhỏ, và nhiều phần nhỏ vừa trong một cái nguyên. Các phần càng nhỏ thì càng có nhiều phần.

::: pitfall pit:fdiv-half-not-two (Chia cho một nửa không phải là chia cho 2)
Một số người đọc viết $3 \div \frac{1}{2} = 1\frac{1}{2}$. Đó là $3 \div 2$, tức là một nửa của 3. "Chia cho $\frac{1}{2}$“ hỏi trong 3 có bao nhiêu nửa. ”Chia cho 2" hỏi mỗi phần là bao nhiêu khi chia thành 2 phần bằng nhau. Đó là hai câu hỏi khác nhau.
:::

::: check chk:fdiv-how-many
1. Trong 2 có bao nhiêu phần tư? Hãy vẽ một trục số.
2. Tìm $5 \div \frac{1}{3}$.
3. Số nào lớn hơn, $6 \div \frac{1}{2}$ hay $6 \div 2$? Vì sao?
:::
