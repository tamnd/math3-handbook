---
title: Chọn ẩn để giải theo
source: content/S14-linear-functions/07-substitution-method/02-sub-choosing.md
source_hash: "b7bee155"
translator: agent
reviewed_by: ""
---

Thường thì không phương trình nào bắt đầu bằng $y = \dots$ hay $x = \dots$. Xét hệ $3x + y = 5$, $2x - 3y = 7$. Bước 1 của phương pháp thế yêu cầu ta giải một phương trình theo một ẩn. Có bốn cách chọn: $x$ hoặc $y$, từ phương trình thứ nhất hoặc phương trình thứ hai. Có cách chọn cho số nguyên, có cách chọn cho phân số. Trong mục này, ta chứng minh rằng Bước 1 luôn làm được, và ta học cách chọn cho khéo.

## Giải một phương trình theo một ẩn

::: proposition prop:sub-solve-for (Giải theo y)
Cho $p$, $q$ và $r$ là các số với $q \neq 0$. Phương trình $px + qy = r$ có cùng các nghiệm với phương trình
$$y = \frac{r - px}{q}.$$
Tương tự, nếu $p \neq 0$, nó có cùng các nghiệm với $x = \frac{r - qy}{p}$.
:::

::: proof
Trừ $px$ ở cả hai vế của $px + qy = r$. Ta được [[equivalent-equations|phương trình tương đương]] $qy = r - px$. Vì $q \neq 0$, ta có thể chia cả hai vế cho $q$, và được phương trình tương đương $y = \frac{r - px}{q}$. Mỗi bước đều có thể làm ngược lại: nhân với $q$, rồi cộng $px$. Vậy hai phương trình có cùng các nghiệm. Chứng minh cho $x$ cũng vậy, với vai trò của $x$ và $y$ đổi cho nhau.
:::

Mệnh đề cần $q \neq 0$. Phương trình $2x + 0 \times y = 6$ không giải theo $y$ được: nó không nói gì về $y$. Thay vào đó, nó cho $x = 3$.

Vậy Bước 1 luôn làm được khi phương trình có chứa ẩn đó. Cùng với @thm:sub-works, phương pháp dùng được cho mọi hệ hai phương trình bậc nhất mà trong đó có một phương trình chứa $y$ hoặc $x$. Cách chọn phương trình và ẩn làm thay đổi cách làm, nhưng không làm thay đổi đáp số.

## Một cách chọn tốt

Hãy tìm một ẩn có hệ số 1 hoặc $-1$. Khi đó Bước 1 không sinh ra phân số. @fig:sub-choose cho thấy bốn bước với hệ ở trên.

::: figure fig:sub-choose {fig=s14-sub-choose width=0.9}
Giải hệ $3x + y = 5$, $2x - 3y = 7$. Trong phương trình thứ nhất, $y$ có hệ số 1, nên ta giải theo $y$. Biểu thức $5 - 3x$ được đặt trong dấu ngoặc và đưa vào phương trình thứ hai. Các mũi tên được đánh số theo các bước của phương pháp.
:::

::: example ex:sub-choose (Một hệ số bằng 1)
Giải hệ $3x + y = 5$, $2x - 3y = 7$.

Bước 1. Trong $3x + y = 5$, ẩn $y$ có hệ số 1. Trừ $3x$: $y = 5 - 3x$.

Bước 2. Thế vào phương trình thứ hai, có dấu ngoặc: $2x - 3(5 - 3x) = 7$.

Bước 3. [[expand|Khai triển]]: $2x - 15 + 9x = 7$, nên $11x - 15 = 7$, $11x = 22$ và $x = 2$.

Bước 4. Khi đó $y = 5 - 3 \times 2 = -1$.

Thử lại: $3 \times 2 + (-1) = 5$ và $2 \times 2 - 3 \times (-1) = 4 + 3 = 7$. Nghiệm là $(2, -1)$.
:::

::: pitfall pit:sub-brackets (Quên dấu ngoặc)
Trong @ex:sub-choose, Lan viết $2x - 3 \times 5 - 3x = 7$, không có dấu ngoặc. Bạn ấy được $-x - 15 = 7$ và $x = -22$. Nhưng cả biểu thức $5 - 3x$ thế vào chỗ của $y$, nên $-3$ nhân với cả hai hạng tử của nó: $-3(5 - 3x) = -15 + 9x$. Luôn viết biểu thức được thế trong dấu ngoặc, rồi mới khai triển. Thử lại trong cả hai phương trình sẽ tìm ra lỗi: với $x = -22$ và $y = 5 - 3 \times (-22) = 71$, ta được $2 \times (-22) - 3 \times 71 = -257$, không phải 7.
:::

## Khi không có hệ số 1

Nếu không có hệ số nào là 1 hoặc $-1$, Bước 1 sinh ra một phân số. Phương pháp vẫn dùng được. Để bỏ phân số, hãy nhân cả hai vế của phương trình mới với mẫu số của nó. @fig:sub-fractions cho thấy hệ của ví dụ tiếp theo.

::: figure fig:sub-fractions {fig=s14-sub-fractions width=0.55}
Hai đường thẳng $2x + 3y = 12$ và $5x - 4y = 7$ cắt nhau tại $(3, 2)$. Không có hệ số nào là 1, nhưng phương pháp thế vẫn cho điểm chính xác.
:::

::: example ex:sub-fractions (Phân số ở Bước 1)
Giải hệ $2x + 3y = 12$, $5x - 4y = 7$.

Bước 1. Giải phương trình thứ nhất theo $x$, như trong @prop:sub-solve-for: $x = \frac{12 - 3y}{2}$.

Bước 2. Thế: $5 \times \frac{12 - 3y}{2} - 4y = 7$.

Bước 3. Nhân cả hai vế với 2: $5(12 - 3y) - 8y = 14$. Khai triển: $60 - 15y - 8y = 14$, nên $-23y = -46$ và $y = 2$.

Bước 4. Khi đó $x = \frac{12 - 3 \times 2}{2} = \frac{6}{2} = 3$.

Thử lại: $6 + 6 = 12$ và $15 - 8 = 7$. Nghiệm là $(3, 2)$.
:::

::: example ex:sub-bad-choice (Một phản ví dụ: một cách chọn khó)
Trong @ex:sub-choose, Tuan giải phương trình thứ hai $2x - 3y = 7$ theo $x$: $x = \frac{7 + 3y}{2}$. Điều này đúng, nhưng nó sinh ra một phân số. Bạn ấy được $3 \times \frac{7 + 3y}{2} + y = 5$, rồi $21 + 9y + 2y = 10$, $11y = -11$ và $y = -1$. Đáp số vẫn như cũ, $(2, -1)$, nhưng cách làm dài hơn. Một cách chọn không sai, chỉ dễ hơn hoặc khó hơn.
:::

::: check chk:sub-choosing
1. Giải hệ $x - 4y = 2$, $3x + 2y = 20$. Bạn giải theo ẩn nào trước?
2. Giải hệ $2x + y = 1$, $3x - 2y = 12$.
3. Tuan giải hệ $x + y = 5$, $3x - 2y = 5$. Bạn ấy viết $y = 5 - x$, rồi $3x - 2 \times 5 - x = 5$. Tìm lỗi của bạn ấy, và giải hệ.
4. Giải hệ $2x + 3y = 7$, $3x + 2y = 8$.
:::
