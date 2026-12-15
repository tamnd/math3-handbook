---
title: "Từ tên này sang tên kia"
source: content/S5-fractions/07-mixed-numbers/02-improper-to-mixed.md
source_hash: "1265c28e"
translator: agent
reviewed_by: ""
---

Làm sao viết $\frac{11}{3}$ thành hỗn số? Ta có thể vẽ 11 phần ba rồi đếm. Nhưng có một cách nhanh hơn, bằng phép chia.

## Từ phân số lớn hơn hoặc bằng 1 sang hỗn số

Ba phần ba là một cái nguyên. Vậy ta xếp 11 phần ba thành các nhóm 3. Mỗi nhóm là một cái nguyên. Hãy nhìn @fig:mixed-division.

::: figure fig:mixed-division {fig=s5-mixed-division width=0.95}
Mười một phần ba xếp trong các dải giấy 3 phần ba. Ba dải giấy được tô kín: 3 cái nguyên. Dải giấy cuối có 2 phần ba. Vậy $\frac{11}{3} = 3\frac{2}{3}$.
:::

Trong 11 có bao nhiêu nhóm 3? Đây là phép chia $11 \div 3$. Ở S3, Chương 7, bạn đã học chia có dư: $11 \div 3 = 3$ dư 2, vì $3 \times 3 + 2 = 11$. Vậy có 3 nhóm đầy, tức là 3 cái nguyên, và còn dư 2 phần ba:

$$\frac{11}{3} = 3\frac{2}{3}$$

Thương cho ta số cái nguyên. Số dư cho ta số phần còn lại. Mẫu số giữ nguyên.

::: proposition prop:mixed-division (Chia để tìm hỗn số)
Cho $\frac{a}{b}$ là một phân số. Chia $a$ cho $b$ có dư: $a = q \times b + r$, trong đó số dư $r$ nhỏ hơn $b$. Khi đó
$$\frac{a}{b} = q + \frac{r}{b}$$
Khi $r$ khác 0, đây là hỗn số $q\frac{r}{b}$. Khi $r$ bằng 0, phân số là số tự nhiên $q$.
:::

::: proof (Vì sao lại như vậy)
Phân số $\frac{a}{b}$ là $a$ phần, và mỗi phần là $\frac{1}{b}$ của một cái nguyên. Xếp các phần thành các nhóm $b$ phần, như ở @fig:mixed-division. Một nhóm $b$ phần là $\frac{b}{b}$, tức là một cái nguyên. Vì $a = q \times b + r$, nên $a$ phần tạo thành $q$ nhóm đầy và thêm $r$ phần. $q$ nhóm là $q$ cái nguyên, và $r$ phần là $\frac{r}{b}$. Vậy $\frac{a}{b} = q + \frac{r}{b}$.
:::

::: example ex:mixed-seventeen-fifths (Mười bảy phần năm)
Hãy viết $\frac{17}{5}$ thành hỗn số. Chia: $17 \div 5 = 3$ dư 2, vì $3 \times 5 + 2 = 17$. Vậy $\frac{17}{5} = 3\frac{2}{5}$.
:::

::: example ex:mixed-no-remainder (Không có số dư)
Hãy viết $\frac{12}{4}$ theo một cách khác. Chia: $12 \div 4 = 3$ dư 0. Không còn dư phần nào, nên $\frac{12}{4} = 3$, một số tự nhiên. Mười hai phần tư là 3 cái nguyên.
:::

## Từ hỗn số sang phân số lớn hơn hoặc bằng 1

Bây giờ hãy đi ngược lại. Trong $2\frac{3}{5}$ có bao nhiêu phần năm? Hãy nhìn @fig:mixed-to-improper. Mỗi cái nguyên là 5 phần năm, nên 2 cái nguyên là $2 \times 5 = 10$ phần năm. Thêm 3 phần năm nữa, ta có $10 + 3 = 13$ phần năm:

$$2\frac{3}{5} = \frac{2 \times 5 + 3}{5} = \frac{13}{5}$$

::: figure fig:mixed-to-improper {fig=s5-mixed-to-improper width=0.95}
Hai dải giấy chia theo phần năm được tô kín và 3 phần năm của dải giấy thứ ba. Các phần năm được tô màu được đếm từ 1 đến 13.
:::

Để viết một hỗn số thành phân số, hãy nhân số tự nhiên với mẫu số, rồi cộng với tử số. Mẫu số giữ nguyên. Đây là mệnh đề đọc theo chiều ngược lại: $q\frac{r}{b} = \frac{q \times b + r}{b}$.

::: example ex:mixed-four-and-a-sixth (Bốn và một phần sáu)
Hãy viết $4\frac{1}{6}$ thành phân số. Bốn cái nguyên là $4 \times 6 = 24$ phần sáu. Thêm 1 phần sáu nữa, đó là 25 phần sáu: $4\frac{1}{6} = \frac{25}{6}$. Kiểm tra bằng phép chia: $25 \div 6 = 4$ dư 1.
:::

::: pitfall pit:mixed-multiply-right (Nhân với mẫu số)
Để viết $2\frac{3}{5}$ thành phân số, hãy nhân số tự nhiên 2 với mẫu số 5, không phải với tử số 3. Mỗi cái nguyên là 5 phần năm. Kết quả $\frac{2 \times 3 + 5}{5} = \frac{11}{5}$ là sai: $\frac{11}{5}$ là $2\frac{1}{5}$, không phải $2\frac{3}{5}$.
:::

::: check chk:improper-to-mixed
1. Hãy viết $\frac{9}{4}$ và $\frac{23}{5}$ thành hỗn số.
2. Hãy viết $3\frac{1}{2}$ và $1\frac{5}{8}$ thành phân số.
3. $\frac{20}{5}$ là một hỗn số hay một số tự nhiên?
:::
