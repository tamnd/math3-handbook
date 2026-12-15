---
title: "Chia hai phân số cùng mẫu số"
source: content/S5-fractions/10-dividing/02-same-denominator-division.md
source_hash: "fd8c49b5"
translator: agent
reviewed_by: ""
---

Bây giờ số thứ hai không phải là phân số đơn vị. Trong $\frac{6}{8}$ có bao nhiêu lần $\frac{2}{8}$?

## Đếm các nhóm phần

Hãy nhìn @fig:fdiv-eighths. Dải giấy có 8 phần bằng nhau, và 6 phần được tô màu. Đó là $\frac{6}{8}$. Ta xếp các phần tám tô màu thành nhóm, mỗi nhóm 2 phần tám. Có 3 nhóm.

::: figure fig:fdiv-eighths {fig=s5-div-eighths width=0.95}
Sáu phần tám xếp thành các nhóm 2 phần tám. Có 3 nhóm.
:::

Vậy $\frac{6}{8} \div \frac{2}{8} = 3$. Các phần đều là phần tám. Ta chỉ hỏi trong 6 có bao nhiêu số 2. Đó là $6 \div 2 = 3$.

::: proposition prop:fdiv-same-denominator (Cùng mẫu số)
Với các phân số có cùng mẫu số $c$, $\frac{a}{c} \div \frac{b}{c} = a \div b = \frac{a}{b}$, khi $b$ khác 0.
:::

::: proof (Vì sao lại như vậy)
Cả hai phân số đều đếm các phần có cùng cỡ $\frac{1}{c}$. Phân số thứ nhất là $a$ phần như thế, và phân số thứ hai là $b$ phần, như trong @fig:fdiv-eighths. Hỏi trong $a$ phần có bao nhiêu nhóm $b$ phần là tìm $a \div b$. Cỡ của các phần không làm thay đổi kết quả. Viết dưới dạng phân số, $a \div b$ là $\frac{a}{b}$, giống như khi chia $a$ cái nguyên thành $b$ phần bằng nhau.
:::

## Một phần của nhóm

Trong $\frac{3}{4}$ có bao nhiêu lần $\frac{2}{4}$? Hãy nhìn @fig:fdiv-part-group. Ba phần tư tạo thành một nhóm 2 phần tư, và còn lại 1 phần tư. Phần tư còn lại là một nửa của một nhóm.

::: figure fig:fdiv-part-group {fig=s5-div-part-group width=0.9}
Ba phần tư xếp thành các nhóm 2 phần tư: 1 nhóm và $\frac{1}{2}$ nhóm.
:::

Vậy $\frac{3}{4} \div \frac{2}{4} = 1\frac{1}{2}$. Theo quy tắc: $3 \div 2 = \frac{3}{2} = 1\frac{1}{2}$. Kết quả đếm các nhóm, và nó không nhất thiết là số tự nhiên.

::: pitfall pit:fdiv-left-over (Phần còn lại là gì?)
Trong @fig:fdiv-part-group, còn lại 1 phần tư. Kết quả không phải là $1\frac{1}{4}$. Ta đếm các nhóm 2 phần tư, nên phần tư còn lại là một nửa của một nhóm. Hãy luôn hỏi: một nhóm là gì?
:::

## Khác mẫu số

Trong $\frac{2}{3}$ có bao nhiêu lần $\frac{1}{4}$? Các phần có cỡ khác nhau. Trước hết hãy viết hai phân số với cùng một mẫu số, như ở Chương 6. Một mẫu số chung của 3 và 4 là 12. Khi đó $\frac{2}{3} = \frac{8}{12}$ và $\frac{1}{4} = \frac{3}{12}$. Bây giờ

$$\frac{2}{3} \div \frac{1}{4} = \frac{8}{12} \div \frac{3}{12} = 8 \div 3 = \frac{8}{3} = 2\tfrac{2}{3}.$$

Trong $\frac{2}{3}$ có 2 phần tư và thêm hai phần ba của một phần tư nữa.

::: example ex:fdiv-whole-by-three-quarters (Hai chia cho ba phần tư)
Tìm $2 \div \frac{3}{4}$. Viết 2 thành $\frac{8}{4}$. Khi đó $\frac{8}{4} \div \frac{3}{4} = 8 \div 3 = 2\frac{2}{3}$.
:::

::: check chk:fdiv-same-denominator
1. Tìm $\frac{9}{10} \div \frac{3}{10}$.
2. Tìm $\frac{5}{6} \div \frac{2}{6}$. Hãy vẽ một dải giấy.
3. Tìm $\frac{1}{2} \div \frac{1}{3}$. Hãy dùng mẫu số 6.
:::
