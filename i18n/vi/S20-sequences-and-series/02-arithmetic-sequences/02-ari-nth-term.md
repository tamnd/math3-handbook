---
title: "Số hạng thứ n"
source: content/S20-sequences-and-series/02-arithmetic-sequences/02-ari-nth-term.md
source_hash: "9ea5b685"
translator: agent
reviewed_by: ""
---

Để tìm hàng 30 của nhà hát, ta không đi qua từng hàng. Ta đếm số bước từ hàng 1 đến hàng 30 và cộng chúng một lần. Ý tưởng này cho một công thức cho mọi số hạng của một cấp số cộng.

## Công thức

::: proposition prop:ari-nth (Số hạng thứ n)
Cho $a_1, a_2, \dots$ là một cấp số cộng với công sai $d$. Khi đó với mọi $n \ge 1$,
$$ a_n = a_1 + (n - 1)d. $$
:::

::: proof
Viết $a_n - a_1$ thành tổng các hiệu của những số hạng liền nhau:
$$ a_n - a_1 = (a_2 - a_1) + (a_3 - a_2) + \dots + (a_n - a_{n-1}). $$
Ở vế phải, mỗi số hạng trừ $a_1$ và $a_n$ xuất hiện một lần với dấu cộng và một lần với dấu trừ, nên chúng triệt tiêu nhau. Vế phải có $n - 1$ hiệu, và mỗi hiệu bằng $d$. Vậy $a_n - a_1 = (n - 1)d$. Với $n = 1$, tổng là rỗng và cả hai vế bằng 0.
:::

Thừa số là $n - 1$ chứ không phải $n$: từ số hạng đầu đến số hạng thứ $n$ có $n - 1$ bước. @fig:ari-staircase cho thấy điều này bằng các cột.

::: figure fig:ari-staircase {fig=s20-ari-staircase width=0.75}
Các số hạng $3, 5, 7, 9, 11, 13$ với $a_1 = 3$ và $d = 2$. Mỗi cột là số hạng đầu với $n - 1$ khối cao $d$ chồng lên trên. Cột thứ sáu có 5 khối, nên $a_6 = 3 + 5 \cdot 2 = 13$.
:::

Với nhà hát, $a_1 = 20$ và $d = 2$, nên hàng $n$ có $a_n = 20 + 2(n - 1) = 2n + 18$ ghế. Với các ngôi nhà ở @ex:ari-houses, $a_n = 6 + 5(n - 1) = 5n + 1$. Khi khai triển $a_1 + (n - 1)d$, ta được $dn + (a_1 - d)$. Đây là quy tắc tổng quát của dãy số theo nghĩa của S8.

## Số này có phải là một số hạng không?

Một số $x$ là một số hạng của dãy khi $a_1 + (n - 1)d = x$ với một số tự nhiên $n \ge 1$ nào đó. Ta giải phương trình bậc nhất này để tìm $n$ và xem xét kết quả.

::: example ex:ari-is-term (Các hàng có 50 và 51 ghế)
Hàng $n$ của nhà hát có $2n + 18$ ghế. Từ $2n + 18 = 50$ ta được $n = 16$, nên hàng 16 có 50 ghế. Từ $2n + 18 = 51$ ta được $n = 16.5$. Không có hàng nào mang số 16,5, nên không có hàng nào có 51 ghế. Mọi hàng đều có một số chẵn ghế.
:::

::: example ex:ari-term-403
403 có phải là một số hạng của $7, 11, 15, \dots$ không? Còn 500 thì sao?

Ở đây $a_n = 7 + 4(n - 1) = 4n + 3$. Từ $4n + 3 = 403$ ta được $n = 100$, nên 403 là số hạng thứ 100. Từ $4n + 3 = 500$ ta được $n = 124.25$, không phải là một số tự nhiên. Vậy 500 không phải là một số hạng. Bạn cũng có thể thấy điều này qua số dư: mọi số hạng chia cho 4 đều dư 3, còn 500 chia cho 4 dư 0.
:::

## Hai số hạng xác định dãy số

Ta thường không biết $a_1$ và $d$, nhưng biết hai số hạng. Cùng lập luận như ở @prop:ari-nth, với các bước từ số hạng thứ $m$ đến số hạng thứ $n$, cho kết quả sau.

::: proposition prop:ari-two-terms (Từ hai số hạng)
Trong một cấp số cộng với công sai $d$, với mọi $m, n \ge 1$,
$$ a_n = a_m + (n - m)d. $$
Vậy nếu $m \ne n$ thì $d = \dfrac{a_n - a_m}{n - m}$.
:::

::: proof
Theo @prop:ari-nth, $a_n - a_m = \left(a_1 + (n - 1)d\right) - \left(a_1 + (m - 1)d\right) = (n - m)d$. Nếu $m \ne n$, ta chia cho $n - m$.
:::

::: example ex:ari-two-terms (Tìm dãy số)
Số hạng thứ 4 của một cấp số cộng là 17 và số hạng thứ 10 là 35. Tìm $a_1$, $d$ và $a_n$.

Từ số hạng thứ 4 đến số hạng thứ 10 có 6 bước, nên $d = \frac{35 - 17}{10 - 4} = \frac{18}{6} = 3$. Lùi 3 bước từ $a_4$ cho $a_1 = 17 - 3 \cdot 3 = 8$, như trong @fig:ari-two-terms. Vậy $a_n = 8 + 3(n - 1) = 3n + 5$. Kiểm tra: $a_{10} = 35$.
:::

::: figure fig:ari-two-terms {fig=s20-ari-two-terms width=1}
Các số hạng đã cho $a_4 = 17$ và $a_{10} = 35$ (chấm tô đậm). Mỗi bước trong 6 bước nhảy bằng nhau giữa chúng bằng 3, và 3 bước lùi từ $a_4$ cho $a_1 = 8$.
:::

## Có bao nhiêu số hạng?

Danh sách $13, 17, 21, \dots, 405$ có bao nhiêu số? Một danh sách như vậy là một cấp số cộng hữu hạn. Nó bắt đầu ở $p$, đi từng bước $d$, và dừng ở $q$.

::: proposition prop:ari-count (Đếm các số hạng)
Cho $d \ne 0$. Nếu danh sách $p, p + d, p + 2d, \dots, q$ là một cấp số cộng bắt đầu ở $p$ và kết thúc ở $q$, thì nó có
$$ \frac{q - p}{d} + 1 \text{ số hạng.} $$
:::

::: proof
Giả sử danh sách có $k$ số hạng. Số hạng cuối của nó là số hạng thứ $k$, nên $q = p + (k - 1)d$ theo @prop:ari-nth. Khi đó $k - 1 = \frac{q - p}{d}$, và $k = \frac{q - p}{d} + 1$.
:::

Với $13, 17, \dots, 405$ ta được $\frac{405 - 13}{4} + 1 = 98 + 1 = 99$ số hạng. Số $\frac{q - p}{d}$ đếm các khoảng giữa các số hạng, và số số hạng nhiều hơn số khoảng một đơn vị. @fig:ari-fence cho thấy cùng sự kiện đó bằng một hàng rào.

::: figure fig:ari-fence {fig=s20-ari-fence width=0.85}
Một hàng rào dài 50 m, cứ 10 m có một cột, từ mét đầu tiên đến mét cuối cùng. Các cột đứng ở $0, 10, 20, 30, 40, 50$: 5 khoảng, nhưng 6 cột.
:::

::: pitfall pit:ari-off-by-one (Lỗi lệch một)
Từ trang 23 đến trang 57 của một cuốn sách có bao nhiêu trang, tính cả hai trang đó? Đáp số $57 - 23 = 34$ là sai. Nó đếm các khoảng giữa các trang. Các trang là $23, 24, \dots, 57$, và @prop:ari-count cho $\frac{57 - 23}{1} + 1 = 35$. Ta gọi đây là lỗi cột hàng rào, theo @fig:ari-fence.
:::

::: example ex:ari-multiples-of-7 (Các bội của 7)
Có bao nhiêu số có ba chữ số là bội của 7?

Số nhỏ nhất là $105 = 7 \cdot 15$, và số lớn nhất là $994 = 7 \cdot 142$. Các bội này tạo thành danh sách $105, 112, \dots, 994$ với $d = 7$. Nó có $\frac{994 - 105}{7} + 1 = 127 + 1 = 128$ số hạng. Cùng số đếm đó có được từ các thừa số: $15, 16, \dots, 142$ là $142 - 15 + 1 = 128$ số.
:::

::: check chk:ari-nth-term
1. Tìm $a_{25}$ của cấp số cộng $-6, -1, 4, 9, \dots$.
2. Một cấp số cộng có $a_3 = 10$ và $a_7 = 30$. Tìm $a_1$, $d$ và $a_{20}$.
3. 200 có phải là một số hạng của $2, 9, 16, 23, \dots$ không? Còn 205 thì sao?
4. Danh sách $100, 97, 94, \dots, 1$ có bao nhiêu số hạng?
:::
