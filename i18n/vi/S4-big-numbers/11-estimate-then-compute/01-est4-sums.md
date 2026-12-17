---
title: Ước lượng tổng và hiệu
source: content/S4-big-numbers/11-estimate-then-compute/01-est4-sums.md
source_hash: "9eccb8d3"
translator: agent
reviewed_by: ""
---

Ở S2 bạn đã làm tròn các số đến số tròn chục và số tròn trăm gần nhất để kiểm tra một tổng. Ở Chương 3 bạn đã làm tròn các số lớn đến số tròn nghìn gần nhất. Bây giờ bạn dùng phép làm tròn để ước lượng một tổng các số lớn trước khi cộng.

## Làm tròn, rồi cộng

Một cửa hàng bán được 4872 cái bút chì trong tháng Năm và 3195 cái bút chì trong tháng Sáu. Trong hai tháng, cửa hàng bán được khoảng bao nhiêu cái bút chì?

Làm tròn mỗi số đến số tròn nghìn gần nhất. 4872 gần 5000, và 3195 gần 3000. Rồi cộng nhẩm các số tròn: $5000 + 3000 = 8000$. Vậy cửa hàng bán được khoảng 8000 cái bút chì.

Bạn cũng có thể làm tròn đến số tròn trăm gần nhất. 4872 gần 4900, và 3195 gần 3200. Khi đó $4900 + 3200 = 8100$. Cách này cần làm nhiều hơn một chút, nhưng ước lượng gần hơn. @fig:est4-sum-line cho thấy cả hai ước lượng.

::: figure fig:est4-sum-line {fig=s4-est4-sum-line width=0.9}
Một tia số từ 7800 đến 8200. Ước lượng theo số tròn nghìn gần nhất là $5000 + 3000 = 8000$. Ước lượng theo số tròn trăm gần nhất là $4900 + 3200 = 8100$. Tổng chính xác là 8067.
:::

Bây giờ hãy cộng trên giấy, theo cột: $4872 + 3195 = 8067$. Cả hai ước lượng đều gần 8067, và ước lượng theo số tròn trăm gần nhất thì gần hơn.

::: example ex:est4-sum (Ước lượng một tổng và một hiệu)
Ước lượng (a) $2908 + 6114$ và (b) $7031 - 2896$ bằng cách làm tròn đến số tròn nghìn gần nhất. Rồi tìm các đáp án chính xác.

*Đáp án.* (a) $3000 + 6000 = 9000$. Tổng chính xác là 9022. (b) $7000 - 3000 = 4000$. Hiệu chính xác là 4135.
:::

Với một hiệu, bạn làm tròn theo cùng cách đó rồi trừ các số tròn. Ở câu (b), 7031 gần 7000, và 2896 gần 3000.

## Chọn ước lượng nào

Một ước lượng thô thì nhanh. Một ước lượng kỹ hơn thì gần hơn, nhưng cần làm nhiều hơn. Hãy chọn ước lượng mà bạn cần:

- Để xem một đáp án có khoảng đúng không, số tròn nghìn gần nhất thường là đủ.
- Để so sánh hai tổng gần bằng nhau, hãy làm tròn đến số tròn trăm gần nhất.

Ví dụ, Ben hỏi $4872 + 3195$ lớn hơn 8000 hay nhỏ hơn 8000. Ước lượng 8000 không trả lời được câu hỏi của bạn ấy. Ước lượng 8100 gần hơn, và nó cho biết “lớn hơn 8000 một chút”.

## Cách nhau bao xa?

Ước lượng một hiệu cho bạn biết hai số cách nhau bao xa. Thư viện của trường có 6120 cuốn sách. Thư viện của thị trấn có 9870 cuốn sách. Thư viện thị trấn có nhiều hơn khoảng bao nhiêu cuốn sách?

Làm tròn đến số tròn nghìn gần nhất: $10\,000 - 6000 = 4000$. Làm tròn đến số tròn trăm gần nhất: $9900 - 6100 = 3800$. Vậy thư viện thị trấn có nhiều hơn khoảng 4000 cuốn, hay chính xác hơn là khoảng 3800 cuốn. Hiệu chính xác là $9870 - 6120 = 3750$.

Ở đây 9870 được làm tròn lên thành $10\,000$. Như vậy không sao cả: số tròn này vẫn dễ đem trừ.

::: pitfall pit:est4-small-error (Ước lượng không tìm ra mọi lỗi)
Kim cộng $4872 + 3195$ và được 8077. Kết quả này gần ước lượng 8000, nên trông có vẻ đúng. Nhưng tổng chính xác là 8067. Một ước lượng tìm ra lỗi lớn, chẳng hạn một chữ số đặt sai hàng. Một lỗi nhỏ, chẳng hạn một chữ số sai ở hàng chục, cần kiểm tra lại từng bước.
:::

::: check chk:est4-sums
1. Ước lượng $3870 + 4215$ bằng cách làm tròn đến số tròn nghìn gần nhất, rồi đến số tròn trăm gần nhất.
2. Ước lượng $8104 - 5960$ bằng cách làm tròn đến số tròn nghìn gần nhất.
3. Lan nói rằng $2489 + 3507$ khoảng 6000. Ước lượng của bạn ấy có tốt không? Tìm tổng chính xác.
:::
