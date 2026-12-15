---
title: Phương pháp thế
source: content/S14-linear-functions/07-substitution-method/01-sub-method.md
source_hash: "8e88f0c9"
translator: agent
reviewed_by: ""
---

Trong bài toán dải ruy băng, một phương trình cho ta biết $y$ là gì: $y = 2x + 1$. Khi đó ta có thể loại $y$ khỏi phương trình kia. Nhiều hệ có một phương trình như vậy, hoặc ta có thể tạo ra một phương trình như vậy. Trong mục này, ta phát biểu phương pháp và chứng minh rằng nó tìm được mọi nghiệm, và chỉ các nghiệm.

## Phương pháp

::: definition def:sub-method (Phương pháp thế) {lean="none: the school name for solving a system by solving one equation for one unknown and putting the result into the other equation"}
**Phương pháp thế** giải một hệ hai phương trình theo $x$ và $y$ qua bốn bước.

1. Giải một phương trình theo một ẩn, chẳng hạn $y = mx + b$.
2. Thế biểu thức này vào chỗ của ẩn đó trong phương trình kia. Ta được một phương trình một ẩn.
3. Giải phương trình một ẩn đó.
4. Đưa nghiệm của nó vào biểu thức ở Bước 1 để tìm ẩn còn lại.

Sau đó thử lại cặp số trong cả hai phương trình của hệ.
:::

Từ “thế” có nghĩa là “đặt vào chỗ của”. Trong S11, ta đã thay các chữ bằng các số. Ở đây ta thế một biểu thức vào chỗ một chữ, nên ta viết biểu thức đó trong dấu ngoặc.

## Vì sao phương pháp này đúng

Phép thế làm thay đổi hệ. Định lý sau nói rằng hệ mới có đúng các nghiệm như hệ cũ. Vì vậy phương pháp không làm mất nghiệm nào, và cũng không thêm nghiệm nào.

::: theorem thm:sub-works (Phép thế giữ nguyên các nghiệm)
Cho $m$, $b$, $p$, $q$ và $r$ là các số. Hệ
$$y = mx + b, \qquad px + qy = r$$
có cùng các nghiệm với hệ
$$y = mx + b, \qquad px + q(mx + b) = r.$$
Vậy các nghiệm của nó là các cặp $(x, mx + b)$ với các số $x$ là nghiệm của $px + q(mx + b) = r$.
:::

::: proof
Cho $(x, y)$ là một nghiệm của hệ thứ nhất. Khi đó $y = mx + b$, nên $y$ và $mx + b$ là cùng một số. Đặt số này vào chỗ của $y$ trong $px + qy = r$: ta được $px + q(mx + b) = r$. Vậy $(x, y)$ là một nghiệm của hệ thứ hai.

Ngược lại, cho $(x, y)$ là một nghiệm của hệ thứ hai. Một lần nữa $y = mx + b$, nên $px + qy = px + q(mx + b) = r$. Vậy $(x, y)$ là một nghiệm của hệ thứ nhất.

Hai hệ có cùng các nghiệm. Trong hệ thứ hai, phương trình $px + q(mx + b) = r$ chỉ chứa $x$. Một cặp là nghiệm khi và chỉ khi $x$ là nghiệm của phương trình đó và $y = mx + b$.
:::

::: example ex:sub-ribbon (Dải ruy băng)
Giải hệ $y = 2x + 1$, $x + y = 7$.

Bước 1. Phương trình thứ nhất đã cho sẵn $y$: $y = 2x + 1$.

Bước 2. Thế $2x + 1$ vào chỗ của $y$ trong phương trình thứ hai: $x + (2x + 1) = 7$.

Bước 3. Giải: $3x + 1 = 7$, nên $3x = 6$ và $x = 2$.

Bước 4. Đưa $x = 2$ vào Bước 1: $y = 2 \times 2 + 1 = 5$.

Thử lại: $5 = 2 \times 2 + 1$ và $2 + 5 = 7$. Nghiệm là $(2, 5)$, giao điểm trong @fig:sub-opening.
:::

Đáp số là một cặp. Bước 3 chỉ cho $x$, và cần Bước 4 để có $y$. Một nghiệm chỉ có một ẩn là chưa xong.

::: example ex:sub-x-first (Giải theo x)
Giải hệ $x = 3y - 2$, $2x + y = 10$.

Bước 1. Phương trình thứ nhất cho $x$.

Bước 2. Thế $3y - 2$ vào chỗ của $x$: $2(3y - 2) + y = 10$.

Bước 3. Khai triển: $6y - 4 + y = 10$, nên $7y = 14$ và $y = 2$.

Bước 4. Khi đó $x = 3 \times 2 - 2 = 4$.

Thử lại: $4 = 6 - 2$ và $8 + 2 = 10$. Nghiệm là $(4, 2)$.
:::

::: example ex:sub-same-equation (Một phản ví dụ: thế lại vào chính phương trình đó)
Bao giải hệ $x + y = 7$, $2x - y = 2$. Bạn ấy viết $y = 7 - x$ từ phương trình thứ nhất, rồi đưa nó trở lại phương trình thứ nhất: $x + (7 - x) = 7$, tức là $7 = 7$. Điều này đúng, nhưng nó không nói gì về $x$. Bao đã thế vào chính phương trình mà bạn ấy xuất phát, nên bạn ấy không biết thêm điều gì mới. Thế vào phương trình thứ hai: $2x - (7 - x) = 2$, nên $3x = 9$, $x = 3$ và $y = 4$.
:::

::: pitfall pit:sub-half-answer (Một nửa đáp số)
Mai giải hệ $y = x + 4$, $3x + y = 16$ và được $4x + 4 = 16$, nên $x = 3$. Bạn ấy viết “đáp số là 3”. Nhưng hệ hỏi một cặp. Bước 4 cho $y = 3 + 4 = 7$, và nghiệm là $(3, 7)$. Thử lại: $9 + 7 = 16$. Luôn kết thúc với cả hai ẩn, và thử lại cả hai phương trình.
:::

::: check chk:sub-method
1. Giải hệ $y = x + 3$, $2x + y = 12$ bằng phương pháp thế.
2. Giải hệ $x = 2y$, $x + y = 9$ bằng phương pháp thế.
3. Giải hệ $y = 4 - x$, $3x - y = 8$ bằng phương pháp thế.
4. Tuan viết $y = 5 - x$ từ $x + y = 5$, đưa nó vào $x + y = 5$, và được $5 = 5$. Bạn ấy đã sai ở đâu?
:::
