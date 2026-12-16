---
title: "Thứ tự có quan trọng không?"
source: content/S21-counting-and-probability/03-choosing-subsets/01-cmb-order.md
source_hash: "3c6e8431"
translator: agent
reviewed_by: ""
---

Ở các câu lạc bộ đầu chương, cả hai kết quả đều là ba người của câu lạc bộ. Điểm khác nhau là thứ tự. Ban $\{A, B, C\}$ là cùng một ban với $\{C, A, B\}$. Nhưng “chủ nhiệm $A$, thư ký $B$, thủ quỹ $C$” không phải là cùng một kết quả với “chủ nhiệm $C$, thư ký $A$, thủ quỹ $B$”.

## Phép thử

Trước khi đếm, hãy áp dụng phép thử này.

1. Viết ra một đối tượng mà bạn đếm.
2. Viết một đối tượng thứ hai có cùng các thành phần theo một thứ tự khác.
3. Hỏi: đây là cùng một đối tượng, hay là hai đối tượng khác nhau?

Nếu chúng là hai đối tượng khác nhau, thứ tự là quan trọng, và bạn đếm các danh sách, như ở Chương 2. Nếu chúng là cùng một đối tượng, thứ tự không quan trọng, và bạn đếm các tập hợp. Chương này đếm các tập hợp.

::: example ex:cmb-test (Sáu phép đếm)
Áp dụng phép thử cho mỗi phép đếm.

| Phép đếm | Hai đối tượng có cùng các thành phần | Cùng một đối tượng? | Thứ tự quan trọng? |
| --- | --- | --- | --- |
| các bộ 5 lá bài trên tay | cùng 5 lá bài, được rút theo một thứ tự khác | có | không |
| các mã gồm 4 chữ số | 1234 và 4321 | không | có |
| các bánh pizza có 3 loại nhân | giăm bông, ô liu, nấm và nấm, giăm bông, ô liu | có | không |
| các huy chương trong một cuộc đua có 8 người | vàng cho Ana, bạc cho Bo, và ngược lại | không | có |
| các đội 5 người từ 12 cầu thủ | cùng 5 cầu thủ, được gọi tên theo một thứ tự khác | có | không |
| các từ gồm 4 chữ cái | STOP và POTS | không | có |
:::

Phép thử hỏi về các đối tượng, không hỏi về cách bạn chọn chúng. Bạn có thể rút các lá bài của một bộ bài trên tay lần lượt từng lá, nhưng cuối cùng bộ bài trên tay vẫn là cùng một tập các lá bài.

::: example ex:cmb-pairs (Những cái bắt tay)
Sáu người gặp nhau, và mỗi người bắt tay mỗi người khác một lần. Có bao nhiêu cái bắt tay?

Áp dụng phép thử. Cái bắt tay của Ana với Bo là cùng một cái bắt tay với cái bắt tay của Bo với Ana. Vậy thứ tự không quan trọng. Đếm các danh sách trước: người thứ nhất có 6 phương án, và người thứ hai có 5. Ta được $6 \cdot 5 = 30$ danh sách. Mỗi cái bắt tay xuất hiện hai lần trong đó, nên có $\frac{30}{2} = 15$ cái bắt tay.
:::

::: pitfall pit:cmb-lock (Một “khóa tổ hợp”)
Một ổ khóa có mã gồm 3 số thường được gọi là “khóa tổ hợp”. Nhưng mã 4, 17, 25 không mở được khóa nếu bạn nhập 25, 17, 4. Thứ tự là quan trọng, nên các mã là danh sách, không phải tổ hợp theo nghĩa của chương này. Hãy áp dụng phép thử cho các đối tượng, và đừng tin vào cái tên.
:::

::: check chk:cmb-order
Áp dụng phép thử. Thứ tự có quan trọng không?

1. Một lớp chọn 4 học sinh để dọn phòng.
2. Một lớp chọn một lớp trưởng và một lớp phó.
3. Một học sinh trả lời 3 trong 5 câu hỏi của một bài kiểm tra.
4. Một gia đình xếp thứ tự cho 3 lần đi thăm bạn bè.
:::
