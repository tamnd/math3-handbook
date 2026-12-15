---
title: Cách viết ngắn một quy tắc
source: content/S8-patterns-rules-and-data/03-a-letter-for-a-number/03-ltr-short.md
source_hash: "8c37128a"
translator: agent
reviewed_by: ""
---

Các nhà toán học viết $3 \times n$ theo cách ngắn hơn: $3n$. Một số viết sát cạnh một chữ cái nghĩa là nhân chúng với nhau. Vì vậy quy tắc của các que là $3n + 1$, và quy tắc của các hình chữ thập là $4n + 1$.

Số đứng trước: ta viết $3n$, chứ không viết $n3$. Vì $n \times 3 = 3 \times n$, dạng ngắn $3n$ đúng cho cả hai cách viết.

::: example ex:ltr-short-forms (Các dạng ngắn)
$5 \times n$ là $5n$. $n \times 7$ là $7n$. $2 \times n + 9$ là $2n + 9$. $1 \times n$ được viết là $n$.
:::

@fig:ltr-cups cho thấy ý nghĩa của $3n + 1$ bằng thẻ đếm. Mỗi cốc có $n$ thẻ đếm, và có 3 cốc cùng 1 thẻ đếm nữa. Bạn không nhìn được vào trong cốc, nên $n$ có thể là bất kỳ số nào. Khi mỗi cốc có 2 thẻ đếm, có tất cả $3 \times 2 + 1 = 7$ thẻ đếm. Khi mỗi cốc có 5 thẻ đếm, có tất cả $3 \times 5 + 1 = 16$.

::: figure fig:ltr-cups {fig=s8-ltr-cups width=1}
$3n + 1$ bằng các cốc. (a) 3 cốc, mỗi cốc $n$ thẻ đếm, và 1 thẻ đếm nữa. (b) Với $n = 2$: 7 thẻ đếm. (c) Với $n = 5$: 16 thẻ đếm.
:::

::: example ex:ltr-three-times (Ba lần cùng một số)
$n + n + n$ là ba cốc $n$, nên $n + n + n = 3n$. Tương tự, $n + n = 2n$.
:::

::: pitfall pit:ltr-digits (3n không phải là một số có hai chữ số)
Với $n = 5$, Ben đọc $3n$ thành 35. Nhưng $3n$ nghĩa là $3 \times n$, nên $3n$ là $3 \times 5 = 15$. Hai chữ số của 35 chỉ 3 chục và 5 đơn vị. Trong $3n$, số 3 và $n$ được nhân với nhau.
:::

Thứ tự các số hạng của một tổng không làm thay đổi tổng. Vì vậy $3n + 1$ và $1 + 3n$ là cùng một quy tắc. Cách Ben nhìn các que, “một que và 3 que cho mỗi hình vuông”, là $1 + 3n$, và cả hai cách viết đều cho 301 ở bước 100.

::: check chk:ltr-short
1. Viết ở dạng ngắn: $8 \times n + 1$, $n \times 4$, $n + n + n + n$.
2. Tính $7n$ và $7n + 3$ với $n = 6$.
3. Kim nói rằng $2n$ với $n = 4$ là 24. Bạn ấy nói đúng không?
:::
