---
title: "Số nghịch đảo"
source: content/S5-fractions/10-dividing/03-reciprocals.md
source_hash: "460f7573"
translator: agent
reviewed_by: ""
---

Trong 1 có bao nhiêu lần $\frac{3}{4}$? Câu hỏi này dẫn đến một ý tưởng mới.

## Bao nhiêu lần vừa trong một?

Hãy nhìn @fig:fdiv-reciprocal. Một bước nhảy $\frac{3}{4}$ đưa ta từ 0 đến $\frac{3}{4}$. Từ $\frac{3}{4}$ đến 1 còn 1 phần tư nữa. Một bước nhảy trọn vẹn là 3 phần tư, nên 1 phần tư là $\frac{1}{3}$ bước nhảy.

::: figure fig:fdiv-reciprocal {fig=s5-div-reciprocal width=0.85}
Từ 0 đến 1 có 1 bước nhảy $\frac{3}{4}$ và thêm $\frac{1}{3}$ bước nhảy nữa.
:::

Vậy $1 \div \frac{3}{4} = 1\frac{1}{3} = \frac{4}{3}$. Phân số $\frac{3}{4}$ vừa $\frac{4}{3}$ lần trong 1. Hãy nhìn: kết quả là $\frac{3}{4}$ lật ngược.

## Số nghịch đảo

**Số nghịch đảo** của một phân số $\frac{a}{b}$ là phân số $\frac{b}{a}$. Ta đổi chỗ tử số và mẫu số. Ví dụ:

- số nghịch đảo của $\frac{3}{4}$ là $\frac{4}{3}$;
- số nghịch đảo của $\frac{1}{5}$ là $\frac{5}{1} = 5$;
- số nghịch đảo của 7 là $\frac{1}{7}$, vì $7 = \frac{7}{1}$.

::: proposition prop:fdiv-reciprocal (Một số nhân với số nghịch đảo của nó)
Với một phân số $\frac{a}{b}$ có $a$ và $b$ khác 0,
$$\frac{a}{b} \times \frac{b}{a} = 1, \qquad 1 \div \frac{a}{b} = \frac{b}{a}.$$
:::

::: proof (Vì sao lại như vậy)
Theo quy tắc của Chương 9, $\frac{a}{b} \times \frac{b}{a} = \frac{a \times b}{b \times a}$. Tử số và mẫu số là cùng một số, nên phân số bằng 1. Với phần thứ hai, hãy nhìn lại @fig:fdiv-reciprocal. Một cái nguyên là $b$ phần cỡ $\frac{1}{b}$, và một bước nhảy $\frac{a}{b}$ là $a$ phần như thế. Vậy trong 1 có $b \div a = \frac{b}{a}$ bước nhảy.
:::

Vậy số nghịch đảo của một số trả lời câu hỏi “có bao nhiêu lần số này vừa trong 1?” Hai nửa vừa trong 1, và số nghịch đảo của $\frac{1}{2}$ là 2. Bốn phần ba lần $\frac{3}{4}$ vừa trong 1, và số nghịch đảo của $\frac{3}{4}$ là $\frac{4}{3}$.

::: example ex:fdiv-check-reciprocal (Kiểm tra một số nghịch đảo)
$\frac{5}{2}$ có phải là số nghịch đảo của $\frac{2}{5}$ không? Hãy nhân: $\frac{2}{5} \times \frac{5}{2} = \frac{10}{10} = 1$. Đúng vậy.
:::

::: example ex:fdiv-two-fifths-in-one (Bao nhiêu lần hai phần năm vừa trong một?)
Một cái nguyên là 5 phần năm. Xếp các phần năm thành nhóm, mỗi nhóm 2 phần năm. Có 2 nhóm đủ, và còn lại 1 phần năm. Một phần năm là một nửa của một nhóm 2 phần năm. Vậy $\frac{2}{5}$ vừa $2\frac{1}{2} = \frac{5}{2}$ lần trong 1. Số nghịch đảo của $\frac{2}{5}$ là $\frac{5}{2}$, đúng như quy tắc nói.
:::

::: pitfall pit:fdiv-zero (Số 0 không có số nghịch đảo)
Không có số nào nhân với 0 được 1, nên 0 không có số nghịch đảo. Cũng như vậy, ta không thể chia cho 0. Bao nhiêu số 0 vừa trong 1? Không có số lượng số 0 nào lấp đầy được 1.
:::

::: pitfall pit:fdiv-mixed-reciprocal (Số nghịch đảo của hỗn số)
Số nghịch đảo của $2\frac{1}{2}$ không phải là $2\frac{2}{1}$. Trước hết hãy viết $2\frac{1}{2} = \frac{5}{2}$. Số nghịch đảo của nó là $\frac{2}{5}$. Kiểm tra: $\frac{5}{2} \times \frac{2}{5} = 1$.
:::

::: check chk:fdiv-reciprocal
1. Viết số nghịch đảo của $\frac{7}{9}$, của 4 và của $\frac{1}{8}$.
2. Bao nhiêu lần $\frac{2}{3}$ vừa trong 1?
3. Tìm số nghịch đảo của $1\frac{1}{3}$.
:::
