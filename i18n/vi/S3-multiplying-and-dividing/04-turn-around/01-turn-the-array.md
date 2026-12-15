---
title: Xoay mảng
source: content/S3-multiplying-and-dividing/04-turn-around/01-turn-the-array.md
source_hash: "8200f211"
translator: agent
reviewed_by: ""
---

Xếp 21 vật để đếm thành 3 hàng, mỗi hàng 7, như trong @fig:trn-turn (a). Bây giờ xoay tờ giấy một phần tư vòng. Các vật để đếm không dịch chuyển trên tờ giấy, nhưng bây giờ chúng tạo thành 7 hàng, mỗi hàng 3, như ở (b). Không có vật nào được thêm vào và không có vật nào bị lấy đi.

::: figure fig:trn-turn {fig=s3-trn-turn width=1}
(a) 3 hàng, mỗi hàng 7. (b) Cũng mảng đó sau khi xoay một phần tư vòng: 7 hàng, mỗi hàng 3.
:::

Vậy hai mảng có cùng số vật để đếm: $3 \times 7 = 7 \times 3$. Cả hai đều là 21.

::: proposition prop:trn-any-order (Nhân theo thứ tự nào cũng được)
Khi nhân hai số, theo thứ tự nào bạn cũng được cùng một tích. Ví dụ, $3 \times 7 = 7 \times 3 = 21$. Ta gọi đây là quy tắc đổi chỗ.
:::

::: proof (Vì sao lại như vậy)
Xếp một mảng 3 hàng, mỗi hàng 7. Nó có $3 \times 7$ đồ vật. Xoay nó một phần tư vòng. Các hàng trở thành các cột, và các cột trở thành các hàng, nên bây giờ nó có 7 hàng, mỗi hàng 3: $7 \times 3$ đồ vật. Việc xoay không thêm vào và không lấy đi đồ vật nào, nên hai tích bằng nhau. Điều này đúng với mọi mảng, nên nó đúng với mọi cặp số.
:::

::: example ex:trn-big-small (Đếm theo cách ngắn)
$2 \times 9$ bằng bao nhiêu? Đếm cách 9, 2 bước? Như thế thì khó. Hãy đổi chỗ: $9 \times 2$ là gấp đôi 9, tức là 18. Vậy $2 \times 9 = 18$.
:::

::: pitfall pit:trn-not-for-minus (Chỉ dùng cho phép nhân và phép cộng)
Ben nói: “Phép tính nào tớ cũng đổi chỗ được.” Với $+$ và $\times$, thứ tự không làm thay đổi kết quả. Nhưng $7 - 3 = 4$, còn $3 - 7$ không bằng 4: bạn không thể lấy 7 vật từ 3 vật để đếm. Quy tắc đổi chỗ dùng cho phép nhân và phép cộng.
:::

::: check chk:trn-turn
1. $4 \times 6 = 24$. Vậy $6 \times 4$ bằng bao nhiêu?
2. Vẽ một mảng 2 hàng, mỗi hàng 5. Xoay nó. Bây giờ nó có mấy hàng?
3. Cái nào dễ đếm hơn: $3 \times 10$ hay $10 \times 3$?
:::
