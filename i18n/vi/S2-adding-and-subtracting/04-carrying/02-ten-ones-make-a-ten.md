---
title: Mười đơn vị làm thành một chục
source: content/S2-adding-and-subtracting/04-carrying/02-ten-ones-make-a-ten.md
source_hash: "b8a40069"
translator: agent
reviewed_by: ""
---

Bây giờ hãy tìm $47 + 26$, như Ben đã làm với các que tính. Xếp 47 và 26 bằng các khối, rồi gộp chúng lại. Bạn được 6 thanh và 13 khối nhỏ, như trong @fig:carry-ten-steps (a). Kết quả có phải là 6 chục và 13 đơn vị không? Điều đó đúng, nhưng đó chưa phải là một số mà bạn viết được. Mỗi hàng chỉ chứa được một chữ số, và một chữ số không bao giờ lớn hơn 9.

::: figure fig:carry-ten-steps {fig=s2-carry-ten-steps width=1}
$47 + 26$ bằng các khối. (a) Gộp lại: 6 thanh và 13 khối nhỏ. Đường nét đứt bao quanh mười khối nhỏ. (b) Mười khối nhỏ bây giờ là một thanh (màu trắng): 7 thanh và 3 khối nhỏ.
:::

Vậy hãy lấy mười khối nhỏ, và đổi chúng lấy một thanh, như trong @fig:carry-ten-steps (b). Bây giờ có 7 thanh và 3 khối nhỏ. Lượng đó vẫn như cũ, vì một thanh là mười khối nhỏ (@prop:break-a-hundred). Bây giờ mỗi hàng có 9 hoặc ít hơn. Vậy $47 + 26 = 73$.

Khi các đơn vị cộng lại được từ mười trở lên, bạn gộp mười đơn vị thành một chục và chuyển nó sang hàng chục. Ta nói rằng bạn **nhớ** một chục. Đó là cùng một lần đổi như khi bạn tách một chục trong Chương 5, nhưng theo chiều ngược lại.

::: proposition prop:carry-ten (Nhớ một chục)
Nếu các đơn vị cộng lại được từ 10 trở lên, hãy gộp mười đơn vị thành một chục. Viết số đơn vị còn lại vào hàng đơn vị. Cộng chục mới vào hàng chục.
:::

::: proof (Vì sao lại như vậy)
Mười đơn vị là một chục (@prop:break-a-hundred), nên việc đổi không làm thay đổi tổng. Và một lần đổi là luôn đủ. Mỗi số có nhiều nhất 9 đơn vị, nên các đơn vị cộng lại được nhiều nhất là $9 + 9 = 18$. Sau khi bạn lấy đi mười, còn lại nhiều nhất 8 đơn vị. Đó là một chữ số.
:::

## Viết phép nhớ

Bạn không cần lần nào cũng vẽ các khối. @fig:carry-written (a) cho thấy tổng sau khi nhớ, trong một bảng giá trị theo hàng: 7 chục và 3 đơn vị. Chục được nhớ có màu trắng. Trong @fig:carry-written (b), ta viết các bước đó theo cột.

::: figure fig:carry-written {fig=s2-carry-written width=0.9}
$47 + 26$ sau khi nhớ. (a) Trong bảng giá trị theo hàng: 7 chục và 3 đơn vị. (b) Theo cột: chục được nhớ là số 1 nhỏ ở trên hàng chục, và kết quả là 73.
:::

Bắt đầu từ hàng đơn vị: $7 + 6 = 13$. Đó là 1 chục và 3 đơn vị. Viết 3 ở dưới gạch ngang, ở hàng đơn vị. Viết một số 1 nhỏ ở trên hàng chục: đó là chục được nhớ. Sau đó cộng các chục, và đừng quên số 1 nhỏ: $1 + 4 + 2 = 7$. Vậy $47 + 26 = 73$.

::: example ex:carry-fifty-eight (Năm mươi tám cộng ba mươi tư)
$58 + 34$ bằng bao nhiêu? Đơn vị: $8 + 4 = 12$. Đó là 1 chục và 2 đơn vị. Viết 2, nhớ 1 sang hàng chục. Chục: $1 + 5 + 3 = 9$. Vậy $58 + 34 = 92$.
:::

::: example ex:carry-zero-ones (Vừa đúng mười đơn vị)
$36 + 44$ bằng bao nhiêu? Đơn vị: $6 + 4 = 10$. Đó là 1 chục và 0 đơn vị. Viết 0 ở hàng đơn vị, và nhớ 1. Chục: $1 + 3 + 4 = 8$. Vậy $36 + 44 = 80$. Chữ số 0 giữ hàng đơn vị, nên đừng bỏ nó đi.
:::

::: pitfall pit:carry-whole-thirteen (Chỉ viết các đơn vị ở dưới hàng đơn vị)
Ben viết $47 + 26 = 613$, như trong @fig:carry-pitfall (a). Các đơn vị cộng lại được 13, và bạn ấy viết cả số 13 ở dưới gạch ngang. Sau đó các chục cộng lại được 6, và bạn ấy viết 6 ở phía trước. Nhưng 13 không vừa trong hàng đơn vị: nó là 1 chục và 3 đơn vị. Kim mắc một lỗi khác, như trong @fig:carry-pitfall (b). Bạn ấy viết 3 nhưng quên chục được nhớ, và được 63. Hãy hỏi: “Kết quả có hợp lí không?” 47 và 26 đều bé hơn 50, nên tổng bé hơn 100. Vậy không thể là 613. Còn 63 thì quá bé. Các chục cho $40 + 20 = 60$, và các đơn vị cho $7 + 6$, lớn hơn 10. Vậy tổng lớn hơn 70. Kết quả đúng là 73.
:::

::: figure fig:carry-pitfall {fig=s2-carry-pitfall width=0.55}
Hai kết quả sai của $47 + 26$. (a) Ben đã viết cả số 13 ở dưới gạch ngang. (b) Kim đã quên chục được nhớ.
:::

::: check chk:carry-ten
1. Tính $29 + 45$.
2. Tính $63 + 27$.
3. Bạn có cần nhớ khi tính $52 + 36$ không? Khi tính $57 + 36$ thì sao? Tìm cả hai kết quả.
:::
