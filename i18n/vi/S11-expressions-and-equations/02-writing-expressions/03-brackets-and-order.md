---
title: Dấu ngoặc và thứ tự
source: content/S11-expressions-and-equations/02-writing-expressions/03-brackets-and-order.md
source_hash: "384dd76c"
translator: agent
reviewed_by: ""
---

Hãy nhờ hai người bạn cùng nghĩ đến số 5. Bạn thứ nhất cộng thêm 3 rồi gấp đôi. Bạn thứ hai gấp đôi rồi cộng thêm 3. Bạn thứ nhất được 16, nhưng bạn thứ hai được 13. Các bước giống nhau, nhưng thứ tự khác nhau. @fig:wri-machines vẽ hai thứ tự đó thành hai hàng máy.

::: figure fig:wri-machines {fig=s11-wri-machines width=0.8}
(a) Máy thứ nhất cộng thêm 3 và máy thứ hai gấp đôi: $5$ thành $8$ rồi thành $16$. (b) Máy thứ nhất gấp đôi và máy thứ hai cộng thêm 3: $5$ thành $10$ rồi thành $13$.
:::

Khi dùng chữ, quy tắc thứ nhất là $2(n + 3)$ và quy tắc thứ hai là $2n + 3$. Chương 1 đã nêu thứ tự thực hiện phép tính: trong ngoặc trước, rồi đến lũy thừa, rồi đến phép nhân, rồi đến phép cộng. Khi không có dấu ngoặc, tích $2n$ được tính trước tổng. Vì vậy khi lời văn cộng trước, bạn cần dấu ngoặc.

## Dấu ngoặc theo lời văn

Để viết một quy tắc có nhiều bước, hãy viết các bước theo thứ tự của lời văn. Mỗi khi một bước tác động lên toàn bộ kết quả có được đến lúc đó, hãy đặt kết quả đó trong dấu ngoặc.

::: example ex:wri-three-steps (Ba bước)
Cộng 4 vào $n$, nhân kết quả với 3, rồi bớt đi 2.

Bước 1. Cộng 4: $n + 4$.

Bước 2. Nhân toàn bộ kết quả với 3. Tổng phải được tính trước, nên nó nằm trong dấu ngoặc: $3(n + 4)$.

Bước 3. Bớt đi 2: $3(n + 4) - 2$. Phép trừ ở cuối không cần dấu ngoặc, vì tích được tính trước nó.

Bước 4. Thử với $n = 1$. Lời văn cho $1 + 4 = 5$, rồi $15$, rồi $13$. Biểu thức cho $3 \cdot 5 - 2 = 13$.
:::

Mô hình thanh cho thấy vì sao hai quy tắc ở @fig:wri-machines khác nhau. Ở @fig:wri-order-bars, quy tắc $2(n + 3)$ có hai bản sao của thanh $n + 3$. Quy tắc $2n + 3$ có hai thanh $n$ và chỉ một phần 3.

::: figure fig:wri-order-bars {fig=s11-wri-order-bars width=0.8}
Thanh của $2(n + 3)$ gồm hai bản sao của $n + 3$, nên nó chứa phần 3 hai lần. Thanh của $2n + 3$ chứa phần 3 một lần. Với $n = 5$, các thanh dài $16$ và $13$.
:::

Hình vẽ còn cho thấy thanh thứ nhất luôn dài hơn thanh thứ hai 3 đơn vị, với mọi $n$.

## Bình phương và dấu ngoặc

Lũy thừa cũng theo cùng quy tắc đó. “Cộng 1 vào $n$, rồi bình phương” là $(n + 1)^2$. “Bình phương $n$, rồi cộng thêm 1” là $n^2 + 1$. Với $n = 3$, biểu thức thứ nhất là $4^2 = 16$ và biểu thức thứ hai là $3^2 + 1 = 10$. @fig:wri-square-plus vẽ cả hai bằng các ô vuông nhỏ.

::: figure fig:wri-square-plus {fig=s11-wri-square-plus width=0.6}
Với $n = 3$, hình vuông $(n + 1)^2$ có cạnh 4 và chứa 16 ô vuông nhỏ. Hình vuông $n^2$ có cạnh 3 và chứa 9 ô, còn $n^2 + 1$ thêm một ô nữa thành 10.
:::

::: example ex:wri-half-sum (Một nửa của một tổng)
Viết “một nửa của tổng của $a$ và $b$”.

Bước 1. Tổng: $a + b$.

Bước 2. Một nửa của toàn bộ tổng: $\frac{a + b}{2}$. Gạch phân số đóng vai trò như một dấu ngoặc, vì nó nằm dưới toàn bộ $a + b$.

Bước 3. Thử với $a = 6$ và $b = 10$. Tổng là 16, và một nửa của nó là 8. Biểu thức cho $\frac{16}{2} = 8$. Cách viết $a + \frac{b}{2}$ cho $6 + 5 = 11$, nên đó là một biểu thức khác.
:::

## Một cụm từ có hai nghĩa

Cụm từ “ba lần một số cộng một” không cho một biểu thức duy nhất. Nó có thể là $3n + 1$ hoặc $3(n + 1)$, và với $n = 2$ hai biểu thức này bằng 7 và 9. Một cụm từ có hai nghĩa không phải là một quy tắc tốt. Thay vào đó, hãy viết “nhiều hơn 1 so với ba lần $n$” cho $3n + 1$. Hãy viết “ba lần tổng của $n$ và một” cho $3(n + 1)$.

::: pitfall pit:wri-brackets (Quên dấu ngoặc)
Người học thường viết “gấp đôi tổng của $n$ và 3” thành $2n + 3$, hoặc “bình phương của $n + 1$” thành $n + 1^2$. Cả hai đều thiếu dấu ngoặc. Khi một bước tác động lên toàn bộ một kết quả, hãy đặt kết quả đó trong dấu ngoặc: $2(n + 3)$ và $(n + 1)^2$. Thử với một số: với $n = 5$, $2(n + 3) = 16$ nhưng $2n + 3 = 13$.
:::

::: check chk:wri-brackets
1. Viết thành biểu thức: “cộng 5 vào $n$, rồi nhân với 4”; “nhân $n$ với 4, rồi cộng thêm 5”. Tính giá trị của cả hai với $n = 2$.
2. Viết “bớt 1 khỏi $n$, rồi bình phương” thành một biểu thức, và tính giá trị của nó với $n = 6$.
3. Nói bằng lời các bước của $\frac{x + 2}{3}$.
4. Cụm từ nào cho $3(n + 1)$: “nhiều hơn 1 so với ba lần $n$”, hay “ba lần số lớn hơn $n$ một đơn vị”?
:::
