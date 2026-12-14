---
title: Gộp cho đủ 10 để cộng
source: content/S1-numbers-to-100/07-numbers-to-20/03-make-ten-to-add.md
source_hash: "3abb7763"
translator: agent
reviewed_by: ""
---

$8 + 5$ bằng bao nhiêu? Bạn có thể đếm thêm từ 8: chín, mười, mười một, mười hai, mười ba. Nhưng có một cách nhanh hơn, dùng các cặp số tạo thành 10.

Hãy nhìn @fig:make-ten-add (a). Khung thứ nhất có 8 đồ đếm, nên còn 2 ô trống. Chuyển 2 trong số 5 đồ đếm vào các ô đó, như ở hình (b). Bây giờ khung thứ nhất đã đầy: đó là mười. Khung kia còn 3 đồ đếm. Mười và 3 là 13. Vậy $8 + 5 = 13$.

::: figure fig:make-ten-add {fig=s1-make-ten-add width=0.71}
(a) 8 đồ đếm và 5 đồ đếm. (b) 2 đồ đếm được chuyển vào các ô trống. Bây giờ có mười và 3.
:::

Cách này gọi là **gộp cho đủ 10**. Bạn tách số thứ hai thành hai phần: một phần lấp đầy chục, phần kia là phần còn lại. Với $8 + 5$, số đi cặp với 8 để được 10 là 2, và $5 = 2 + 3$.

::: proposition prop:make-ten (Gộp cho đủ 10)
Khi tổng lớn hơn mười, trước hết hãy cộng phần của số thứ hai gộp với số thứ nhất cho đủ mười. Rồi cộng phần còn lại. Ví dụ, $8 + 5 = 8 + 2 + 3 = 10 + 3 = 13$.
:::

::: proof (Vì sao lại như vậy)
Tách 5 thành 2 và 3 không làm thay đổi các đồ đếm: vẫn là 5 đồ đếm đó, chia thành hai nhóm. Chuyển 2 đồ đếm vào khung thứ nhất cũng không làm thay đổi số đồ đếm. Vậy tổng vẫn như cũ, và bây giờ đọc ra rất dễ: một chục đầy và thêm 3.
:::

@fig:make-ten-line vẽ cùng phép cộng đó trên tia số. Nhảy 2 bước từ 8 để đến 10. Rồi nhảy 3 bước còn lại để đến 13.

::: figure fig:make-ten-line {fig=s1-make-ten-line width=0.97}
$8 + 5$ trên tia số: nhảy 2 bước để đến 10, rồi nhảy thêm 3 bước.
:::

::: example ex:nine-plus-six (Chín và sáu)
$9 + 6$ bằng bao nhiêu? Số đi cặp với 9 để được 10 là 1, nên tách 6 thành 1 và 5. Khi đó $9 + 1 = 10$, và $10 + 5 = 15$. Vậy $9 + 6 = 15$.
:::

## Trò chơi: Lô tô số mười mấy

Bạn cần các thẻ số từ 1 đến 9, mỗi số hai thẻ, và một ít đồ đếm. Mỗi người chơi kẻ một bảng sáu ô và viết vào đó sáu số khác nhau từ 11 đến 18, như ở @fig:teen-bingo. Trộn các thẻ và úp mặt xuống. Đến lượt mình, bạn lật hai thẻ và cộng hai số đó. Gộp cho đủ 10 để tìm tổng, và nói bạn đã làm thế nào: “7 và 3 là mười, thêm 3 nữa là 13.” Nếu tổng có trên bảng của bạn, đặt một đồ đếm lên ô đó. Nếu không có, bạn hết lượt. Ai đặt đồ đếm kín cả sáu ô trước thì thắng.

::: figure fig:teen-bingo {fig=s1-teen-bingo width=0.63}
Hai bảng lô tô. Lan lật được 7 và 6. Tổng là 13, nên Lan đặt đồ đếm lên ô 13.
:::

::: check chk:make-ten-to-add
1. Số đi cặp với 7 để được 10 là số nào?
2. Tìm $7 + 5$ bằng cách gộp cho đủ 10.
3. Tìm $9 + 4$ bằng cách gộp cho đủ 10.
:::
