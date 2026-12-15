---
title: Các quy tắc có các bước bằng nhau
source: content/S14-linear-functions/01-rules-tables-graphs/02-fn-steps.md
source_hash: "703a789a"
translator: agent
reviewed_by: ""
---

Trong S11, ta đã xếp que diêm thành một hàng hình vuông. Một hình vuông cần 4 que diêm, và mỗi hình vuông mới cần thêm 3 que. Số que diêm cho $x$ hình vuông là $3x + 1$. @fig:fn-steps cho thấy [[table-of-values|bảng giá trị]] của nó với $x = 0$ đến 5. Khi đầu vào tăng 1, đầu ra tăng 3. Bước của đầu ra là như nhau ở mọi chỗ trong bảng.

::: figure fig:fn-steps {fig=s14-fn-steps width=0.75}
Bảng của $y = 3x + 1$. Mỗi bước $+1$ ở hàng trên đi cùng một bước $+3$ ở hàng dưới.
:::

Việc thuê xe đạp có cùng tính chất này với bước 4: mỗi giờ thêm tốn thêm 4. Cây nến có tính chất này với bước $-2$: mỗi giờ lấy đi 2 cm. Diện tích của một hình vuông không có tính chất này. Diện tích của các hình vuông có cạnh 0, 1, 2, 3 và 4 là 0, 1, 4, 9 và 16, và các bước là 1, 3, 5 và 7. Chúng lớn dần.

## Hàm số bậc nhất

Các quy tắc có các bước bằng nhau là chủ đề chính của cuốn sách này. Công thức của chúng là các [[linear-expression|biểu thức bậc nhất]] của S11.

::: definition def:fn-linear (Hàm số bậc nhất) {lean="none: the school name for a rule x to m times x plus b; in Mathlib such a map of the real line is an affine map, fixed by the two numbers m and b"}
Cho $m$ và $b$ là hai số cố định. Quy tắc cho đầu ra $y = mx + b$ với đầu vào $x$ là một **hàm số bậc nhất**. Số $m$ nhân với đầu vào, và số $b$ được cộng vào ở cuối.
:::

Các số $m$ và $b$ có thể là số bất kỳ: dương, âm, 0, phân số hoặc số thập phân. Đây là một số hàm số bậc nhất mà ta đã gặp.

1. Việc thuê xe đạp $c = 4h + 6$: ở đây $m = 4$ và $b = 6$.
2. Que diêm $y = 3x + 1$: ở đây $m = 3$ và $b = 1$.
3. Cây nến $y = 20 - 2t$. Ta viết nó thành $y = -2t + 20$, nên $m = -2$ và $b = 20$.
4. Một [[proportional-relationship|quan hệ tỉ lệ thuận]] $y = kx$ từ S9, như giá của $x$ kg táo với giá 3 cho mỗi ki-lô-gam. Ở đây $m = k$ và $b = 0$.
5. Một giá cố định: một vé xem phim giá 9 với mọi độ tuổi từ 12 đến 60. Quy tắc là $y = 9$, nên $m = 0$ và $b = 9$.

Các chữ $m$ và $b$ là tên thường dùng ở nhiều nước. Những cuốn sách khác viết $y = ax + b$ hoặc $y = mx + c$. Tên gọi không quan trọng. Điều quan trọng là vai trò: một số nhân với đầu vào, và một số được cộng thêm.

## Vì sao các bước bằng nhau

Mệnh đề sau giải thích các bước bằng nhau trong mọi hàm số bậc nhất. Nó cũng nói điều gì xảy ra khi đầu vào tăng một bước khác 1.

::: proposition prop:fn-equal-steps (Các bước bằng nhau của một hàm số bậc nhất)
Cho $y = mx + b$ là một hàm số bậc nhất. Khi đầu vào tăng từ $x$ lên $x + h$, đầu ra tăng $m \times h$. Đặc biệt, khi đầu vào tăng 1, đầu ra tăng $m$.
:::

::: proof
Với đầu vào $x$, đầu ra là $mx + b$. Với đầu vào $x + h$, đầu ra là $m(x + h) + b$. Theo tính chất phân phối, số này là $mx + mh + b$. Sự thay đổi của đầu ra là hiệu của hai đầu ra: $(mx + mh + b) - (mx + b) = mh$. Sự thay đổi này không phụ thuộc vào $x$. Nó là $m \times h$ ở mọi chỗ trong bảng. Với $h = 1$, sự thay đổi là $m$.
:::

Vậy trong một hàm số bậc nhất, đầu ra thay đổi với một [[rate|tỉ suất]] không đổi: $m$ cho mỗi đơn vị của đầu vào. Với việc thuê xe đạp, tỉ suất là 4 cho mỗi giờ. Với cây nến, tỉ suất là $-2$ cm cho mỗi giờ, tức là mất đi 2 cm. Trong Chương 2, tỉ suất này có tên riêng, đó là hệ số góc.

::: example ex:fn-steps (Các bước có độ lớn khác nhau)
Với $y = 5x - 2$, ta có $m = 5$.

1. Từ $x = 3$ đến $x = 4$, đầu ra tăng 5: từ 13 lên 18.
2. Từ $x = 3$ đến $x = 7$, đầu vào tăng 4, nên đầu ra tăng $5 \times 4 = 20$: từ 13 lên 33.
3. Từ $x = 3$ đến $x = 1$, đầu vào thay đổi $-2$, nên đầu ra thay đổi $5 \times (-2) = -10$: từ 13 xuống 3.
4. Từ $x = 0$ đến $x = \tfrac{1}{2}$, đầu ra tăng $5 \times \tfrac{1}{2} = \tfrac{5}{2}$: từ $-2$ lên $\tfrac{1}{2}$.
:::

## Từ bảng đến công thức

Mệnh đề trên cũng dùng được theo chiều ngược lại. Nếu một bảng có các bước bằng nhau, ta tìm được một hàm số bậc nhất cho ra bảng đó.

::: proposition prop:fn-step-test (Một bảng có các bước bằng nhau)
Giả sử một bảng có các đầu vào $0, 1, 2, 3, \dots$, đầu ra của nó với đầu vào 0 là $b$, và mỗi đầu ra lớn hơn đầu ra đứng trước nó $m$. Khi đó mỗi đầu ra là $mx + b$ với đầu vào $x$ của nó, nên hàm số bậc nhất $y = mx + b$ cho ra bảng này.
:::

::: proof
Đầu ra với 0 là $b = m \times 0 + b$. Để đi từ đầu vào 0 đến đầu vào $x$, ta đi $x$ bước 1. Mỗi bước cộng $m$ vào đầu ra, nên $x$ bước cộng $m \times x$. Vậy đầu ra với $x$ là $b + mx$, tức là $mx + b$.
:::

Số $b$ là đầu ra với đầu vào 0, tức là giá trị ban đầu. Số $m$ là bước của đầu ra ứng với mỗi bước 1 của đầu vào. Vậy ta đọc được cả hai số từ bảng.

::: example ex:fn-method-formula (Tìm công thức của một bảng)
Tìm một công thức cho bảng này.

| $x$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $y$ | 7 | 4 | 1 | $-2$ | $-5$ |

Bước 1. Tìm các bước của đầu ra: $4 - 7 = -3$, $1 - 4 = -3$, $-2 - 1 = -3$ và $-5 - (-2) = -3$. Mọi bước đều là $-3$, nên $m = -3$.

Bước 2. Đọc đầu ra với đầu vào 0: $b = 7$.

Bước 3. Viết công thức: $y = -3x + 7$.

Bước 4. Kiểm tra thêm một cột. Với $x = 4$, $-3 \times 4 + 7 = -12 + 7 = -5$. Kết quả khớp với bảng.
:::

Bảng có thể không bắt đầu từ 0. Khi đó ta có thể lùi lại một bước để tìm $b$. Nếu một bảng có các đầu vào 1, 2, 3 và các đầu ra 11, 15, 19, thì bước là 4, và đầu ra với 0 là $11 - 4 = 7$. Vậy công thức là $y = 4x + 7$.

::: example ex:fn-not-linear (Một phản ví dụ)
Bảng diện tích của một hình vuông có các đầu vào 0, 1, 2, 3, 4 và các đầu ra 0, 1, 4, 9, 16. Các bước là 1, 3, 5 và 7. Chúng không bằng nhau. Theo @prop:fn-equal-steps, mọi hàm số bậc nhất đều có các bước bằng nhau. Vậy không có hàm số bậc nhất nào cho ra bảng này. Diện tích của một hình vuông là một quy tắc, nhưng nó không phải là một hàm số bậc nhất. S15 học các quy tắc loại này.
:::

## Các đầu vào không tăng từng 1 một

Trong nhiều bảng, các đầu vào tăng từng 2, từng 5, hoặc tăng không đều. Khi đó ta so sánh mỗi bước của đầu ra với bước của đầu vào ứng với nó.

::: example ex:fn-uneven (Một bảng có các đầu vào không đều)
Một bảng có các đầu vào 1, 2, 4 và 5 và các đầu ra 5, 8, 14 và 17. Đó có phải là một hàm số bậc nhất không?

Bước 1. Viết các bước của đầu vào: $+1$, $+2$ và $+1$.

Bước 2. Viết các bước của đầu ra: $+3$, $+6$ và $+3$.

Bước 3. Chia mỗi bước của đầu ra cho bước của đầu vào ứng với nó: $3 \div 1 = 3$, $6 \div 2 = 3$ và $3 \div 1 = 3$. Tỉ suất là 3 ở mọi chỗ.

Bước 4. Tìm $b$. Khi lùi từ đầu vào 1 về 0, đầu ra giảm 3, từ 5 xuống 2. Vậy $y = 3x + 2$. Kiểm tra: $3 \times 4 + 2 = 14$.
:::

::: pitfall pit:fn-uneven-steps (Các bước của đầu ra mà không có đầu vào)
Leo nhìn các đầu ra 5, 8, 14 và 17 của @ex:fn-uneven. Bạn ấy thấy các bước 3, 6 và 3 và nói rằng quy tắc không phải bậc nhất. Bạn ấy đã quên các đầu vào. Ở giữa, đầu vào nhảy 2, nên đầu ra nhảy gấp đôi tỉ suất. Hãy luôn so sánh một bước của đầu ra với bước của đầu vào ứng với nó. Quy tắc là bậc nhất khi thương này như nhau với mọi cặp cột.
:::

::: check chk:fn-steps
1. Những quy tắc nào sau đây là hàm số bậc nhất? Với mỗi hàm số đó, hãy cho biết $m$ và $b$: $y = 2x - 9$, $y = 7 - x$, $y = x^{2} + 1$, $y = \tfrac{1}{2}x$.
2. Với $y = -4x + 3$, đầu ra thay đổi bao nhiêu khi đầu vào tăng từ 2 lên 6?
3. Tìm một công thức cho bảng có các đầu vào 0, 1, 2, 3 và các đầu ra $-5$, $-3$, $-1$, 1.
4. Một bảng có các đầu vào 0, 2, 4, 6 và các đầu ra 1, 7, 13, 19. Tìm công thức.
:::
