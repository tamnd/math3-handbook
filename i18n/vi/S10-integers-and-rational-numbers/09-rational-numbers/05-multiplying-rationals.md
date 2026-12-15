---
title: "Nhân và chia các số hữu tỉ"
source: content/S10-integers-and-rational-numbers/09-rational-numbers/05-multiplying-rationals.md
source_hash: "eb88a8f1"
translator: agent
reviewed_by: ""
---

Vào một mùa hè khô hạn, mực nước của hồ giảm $\tfrac{3}{4}$ mét mỗi tuần. Vậy sự thay đổi của nó là $-\tfrac{3}{4}$ mét mỗi tuần. Trong 2 tuần, mực nước thay đổi $2 \times (-\tfrac{3}{4}) = -\tfrac{3}{2}$ mét. Mực nước cách đây 2 tuần là bao nhiêu, so với hôm nay? Thời gian trong quá khứ là số âm, nên ta cần $(-2) \times (-\tfrac{3}{4})$. Cách đây hai tuần, nước cao hơn $\tfrac{3}{2}$ mét. Vậy $(-2) \times (-\tfrac{3}{4}) = \tfrac{3}{2}$, đúng như các quy tắc dấu của Chương 5 nói.

::: proposition prop:rq-multiply (Nhân các số hữu tỉ)
Với các số nguyên $a$ và $c$ và các số tự nhiên $b$ và $d$ khác 0,
$$\frac{a}{b} \times \frac{c}{d} = \frac{a \times c}{b \times d}.$$
Vậy các quy tắc dấu vẫn đúng: tích của hai số cùng dấu là số dương, và tích của hai số khác dấu là số âm.
:::

::: proof
Với các số tự nhiên $a$ và $c$, đây là quy tắc nhân phân số của những cuốn sách trước. Ở Chương 5, các quy tắc dấu đến từ các tính chất của phép tính: tính chất giao hoán, kết hợp và phân phối, và $q + (-q) = 0$. Các tính chất này đúng với mọi số hữu tỉ, nên các quy tắc dấu cũng đúng. Vậy $(-\tfrac{a}{b}) \times \tfrac{c}{d} = -(\tfrac{a}{b} \times \tfrac{c}{d})$ và $(-\tfrac{a}{b}) \times (-\tfrac{c}{d}) = \tfrac{a}{b} \times \tfrac{c}{d}$. Với $-\tfrac{a}{b} = \tfrac{-a}{b}$, đây là công thức với tử số âm.
:::

::: example ex:rq-multiply (Các tích)
1. $(-\tfrac{2}{3}) \times (-\tfrac{9}{4}) = \tfrac{18}{12} = \tfrac{3}{2}$. Hai số cùng dấu, nên tích là số dương.
2. $\tfrac{5}{6} \times (-\tfrac{3}{10}) = -\tfrac{15}{60} = -\tfrac{1}{4}$.
3. $(-1.2) \times 0.5 = -0.6$, vì $1.2 \times 0.5 = 0.6$.
4. $(-\tfrac{1}{2}) \times (-\tfrac{1}{2}) \times (-\tfrac{1}{2}) = -\tfrac{1}{8}$: ba thừa số âm cho một tích âm.
:::

## Số nghịch đảo

Hai số là nghịch đảo của nhau khi tích của chúng bằng 1, như $\tfrac{2}{3}$ và $\tfrac{3}{2}$. Số nghịch đảo của $-2$ là gì? Ta cần một số mà khi nhân với $-2$ thì được 1. Tích phải là số dương, nên số đó phải là số âm. Đó là $-\tfrac{1}{2}$, vì $(-2) \times (-\tfrac{1}{2}) = 1$.

::: definition def:rq-reciprocal (Số nghịch đảo) {lean="none: the school word for the inverse of a rational number that is not 0; Mathlib has Rat.inv and mul_inv_cancel"}
Số nghịch đảo của một số hữu tỉ $p$ khác 0 là số $r$ sao cho $p \times r = 1$.
:::

::: proposition prop:rq-reciprocal-sign (Số nghịch đảo của một số âm)
Với các số tự nhiên $a$ và $b$ khác 0, số nghịch đảo của $-\tfrac{a}{b}$ là $-\tfrac{b}{a}$. Một số và số nghịch đảo của nó luôn cùng dấu.
:::

::: proof
Theo @prop:rq-multiply, $(-\tfrac{a}{b}) \times (-\tfrac{b}{a}) = \tfrac{a \times b}{b \times a} = 1$. Vậy $-\tfrac{b}{a}$ là một số nghịch đảo của $-\tfrac{a}{b}$. Nếu $p \times r = 1$, thì tích là số dương, nên $p$ và $r$ cùng dấu. Số 0 không có số nghịch đảo, vì $0 \times r = 0$ với mọi $r$.
:::

@fig:rq-reciprocal nối một số số với số nghịch đảo của chúng trên trục số. Các vòng cung không bao giờ vượt qua 0. Các số 1 và $-1$ là số nghịch đảo của chính chúng.

::: figure fig:rq-reciprocal {fig=s10-rq-reciprocal width=0.9}
Mỗi vòng cung nối một số với số nghịch đảo của nó: 2 và $\tfrac{1}{2}$, 3 và $\tfrac{1}{3}$, $-2$ và $-\tfrac{1}{2}$, $-3$ và $-\tfrac{1}{3}$. Các chấm rỗng 1 và $-1$ là số nghịch đảo của chính chúng.
:::

::: example ex:rq-reciprocal-non (Một ví dụ sai)
Leo nói rằng số nghịch đảo của $-\tfrac{2}{3}$ là $\tfrac{3}{2}$. Bạn ấy kiểm tra: $(-\tfrac{2}{3}) \times \tfrac{3}{2} = -1$, không phải 1. Lật ngược phân số không làm đổi dấu. Số nghịch đảo là $-\tfrac{3}{2}$.
:::

## Phép chia

::: proposition prop:rq-divide (Chia là nhân với số nghịch đảo)
Với các số hữu tỉ $p$ và $q$ mà $q$ khác 0, $p \div q = p \times r$, trong đó $r$ là số nghịch đảo của $q$.
:::

::: proof
Ở Chương 6, $p \div q$ là số $c$ duy nhất sao cho $c \times q = p$. Hãy thử $c = p \times r$. Theo tính chất kết hợp, $(p \times r) \times q = p \times (r \times q) = p \times 1 = p$. Vậy $p \times r$ thỏa mãn, và chỉ có một thương.
:::

Vậy các quy tắc dấu của phép chia ở Chương 6 cũng đúng với mọi số hữu tỉ. Chẳng hạn, $(-\tfrac{3}{4}) \div (-\tfrac{1}{2}) = (-\tfrac{3}{4}) \times (-2) = \tfrac{3}{2}$.

## Cách làm: mọi thương

::: example ex:rq-method-divide (Chia hai số hữu tỉ)
Tính $(-\tfrac{5}{6}) \div \tfrac{10}{9}$.

Bước 1. Xác định dấu. Hai số khác dấu, nên thương là số âm.

Bước 2. Đổi phép chia thành phép nhân với số nghịch đảo của $\tfrac{10}{9}$, tức là $\tfrac{9}{10}$.

Bước 3. Nhân các giá trị tuyệt đối: $\tfrac{5}{6} \times \tfrac{9}{10} = \tfrac{45}{60} = \tfrac{3}{4}$.

Bước 4. Vậy $(-\tfrac{5}{6}) \div \tfrac{10}{9} = -\tfrac{3}{4}$. Kiểm tra: $(-\tfrac{3}{4}) \times \tfrac{10}{9} = -\tfrac{30}{36} = -\tfrac{5}{6}$.
:::

::: pitfall pit:rq-reciprocal-opposite (Số nghịch đảo không phải là số đối)
Số đối của $-2$ là 2, vì $(-2) + 2 = 0$. Số nghịch đảo của $-2$ là $-\tfrac{1}{2}$, vì $(-2) \times (-\tfrac{1}{2}) = 1$. Số đối đổi dấu và giữ nguyên độ lớn. Số nghịch đảo giữ nguyên dấu và lật ngược phân số.
:::

::: check chk:rq-multiplying-rationals
1. Tính $(-\tfrac{4}{9}) \times \tfrac{3}{8}$ và $(-\tfrac{4}{9}) \times (-\tfrac{3}{8})$.
2. Tìm số nghịch đảo của $-5$, $-\tfrac{3}{7}$ và $-0.25$.
3. Tính $\tfrac{2}{3} \div (-\tfrac{4}{9})$.
4. Một thợ lặn đi xuống 1.5 mét trong mỗi bước, gồm 4 bước bằng nhau. Viết sự thay đổi tổng cộng thành một tích và tính nó.
:::
