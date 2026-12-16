---
title: "Giai thừa"
source: content/S21-counting-and-probability/02-lining-up/02-pmn-factorial.md
source_hash: "7cb4258f"
translator: agent
reviewed_by: ""
---

Các tích $n \cdot (n - 1) \cdots 2 \cdot 1$ xuất hiện lại trong hầu hết các phép đếm của cuốn sách này. Chúng có một tên ngắn và một ký hiệu.

::: definition def:pmn-factorial (Giai thừa)
Với số tự nhiên $n \ge 1$, số $n!$ là tích
$$ n! = n \cdot (n - 1) \cdot (n - 2) \cdots 2 \cdot 1. $$
Ngoài ra $0! = 1$. Ta đọc $n!$ là “$n$ giai thừa”.
:::

Số $n!$ là **giai thừa** của $n$. Với ký hiệu này, @thm:pmn-orders nói rằng một tập gồm $n$ đồ vật có $n!$ hoán vị. Các giai thừa đầu tiên có trong bảng.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $n!$ | 1 | 1 | 2 | 6 | 24 | 120 | 720 | 5040 | 40 320 | 362 880 | 3 628 800 |

## Một quy tắc cho giai thừa tiếp theo

Mỗi giai thừa bằng giai thừa trước nó nhân với một thừa số nữa. Quy tắc này là cách nhanh nhất để điền bảng.

::: proposition prop:pmn-step (Từ một giai thừa đến giai thừa tiếp theo)
Với mỗi số tự nhiên $n \ge 1$,
$$ n! = n \cdot (n - 1)!. $$
:::

::: proof
Với $n \ge 2$, tích $(n - 1)!$ là $(n - 1) \cdots 2 \cdot 1$, và $n!$ là cùng tích đó với thêm một thừa số $n$ ở đầu. Với $n = 1$, cả hai vế đều bằng 1, vì $0! = 1$.
:::

Tại sao $0! = 1$ là một lựa chọn tốt? Có hai lý do. Thứ nhất, @prop:pmn-step với $n = 1$ nói $1! = 1 \cdot 0!$, và điều này chỉ đúng khi $0! = 1$. Thứ hai, một tập không có đồ vật nào có đúng một hoán vị: danh sách rỗng. Vậy phát biểu “$n$ đồ vật có $n!$ hoán vị” vẫn đúng với $n = 0$.

## Các số lớn

::: example ex:pmn-guests (Mười người khách ngồi thành hàng)
Ở đầu chương, mười người khách ngồi trên mười cái ghế xếp thành hàng. Theo @thm:pmn-orders, có $10! = 3\,628\,800$ thứ tự. Nếu mỗi tối những người khách gặp nhau một lần và mỗi lần dùng một thứ tự mới, họ cần 3 628 800 buổi tối. Số này nhiều hơn 9900 năm.
:::

Giai thừa tăng nhanh hơn các lũy thừa của một số cố định. Chẳng hạn, $10! > 10^6$, và $20!$ xấp xỉ $2.4 \cdot 10^{18}$. Một cỗ bài 52 lá có $52!$ thứ tự, và $52!$ xấp xỉ $8.07 \cdot 10^{67}$, một số có 68 chữ số.

Để tính một thương của các giai thừa, đừng tính các giai thừa. Hãy giản ước các thừa số chung trước.

::: example ex:pmn-cancel (Thương của các giai thừa)
$$ \frac{10!}{8!} = \frac{10 \cdot 9 \cdot 8!}{8!} = 10 \cdot 9 = 90, \qquad \frac{100!}{98!} = 100 \cdot 99 = 9900. $$
Tương tự, $\frac{(n + 1)!}{n!} = n + 1$ với mỗi số tự nhiên $n \ge 0$.
:::

## Các đồ vật luôn ở cạnh nhau

::: example ex:pmn-together (Hai người bạn ngồi cạnh nhau)
Sáu người bạn ngồi trên một hàng 6 cái ghế. Ann và Ben muốn ngồi cạnh nhau. Các bạn có thể ngồi theo bao nhiêu thứ tự?

Buộc Ann và Ben lại thành một khối. Khi đó có 5 đơn vị cần sắp xếp: khối đó và 4 người bạn còn lại. Chúng có $5! = 120$ thứ tự. Với mỗi thứ tự này, khối có thể là “Ann, Ben” hoặc “Ben, Ann”. Vậy có $2 \cdot 120 = 240$ thứ tự trong đó Ann ngồi cạnh Ben.

Tất cả các thứ tự là $6! = 720$. Vậy trong $720 - 240 = 480$ thứ tự, Ann và Ben không ngồi cạnh nhau.
:::

::: pitfall pit:pmn-factorial-algebra (Giai thừa không tuân theo các quy tắc của tích)
Giai thừa của một tích hay một tổng không tìm được từ giai thừa của các phần. Chẳng hạn, $(2 \cdot 3)! = 720$, nhưng $2 \cdot 3! = 12$. Ngoài ra $(2 + 3)! = 120$, nhưng $2! + 3! = 8$. Và $\frac{6!}{3!} = 120$, không phải $2!$. Hãy viết ra các tích khi bạn không chắc chắn.
:::

::: check chk:pmn-factorial
1. Tính $7!$ và $\frac{8!}{6!}$.
2. Viết $\frac{(n + 2)!}{n!}$ thành tích của hai thừa số.
3. 7 người có thể ngồi thành hàng theo bao nhiêu thứ tự, nếu Kim phải ngồi ở một trong hai đầu hàng?
4. Giải thích bằng lời của bạn tại sao $0! = 1$.
:::
