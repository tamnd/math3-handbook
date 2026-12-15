---
title: Tìm một số còn thiếu
source: content/S8-patterns-rules-and-data/08-the-mean/04-fsh-missing.md
source_hash: "138ccd8c"
translator: agent
reviewed_by: ""
---

Học kỳ này Kim đã làm bốn bài kiểm tra. Điểm của bạn ấy trong ba bài đầu là 6, 8 và 5, và bạn ấy đã làm mất tờ giấy của bài thứ tư. Cô giáo nói: “Điểm trung bình cộng của con là 7.” Kim được bao nhiêu điểm ở bài 4? @fig:fsh-missing cho thấy bài toán.

::: figure fig:fsh-missing {fig=s8-fsh-missing width=0.62}
Các điểm 6, 8 và 5 của Kim, và một tháp nét đứt cho điểm bị mất. Số trung bình cộng của bốn điểm là 7.
:::

Hãy dùng quy tắc ở @prop:fsh-mean theo chiều ngược lại. Tổng bằng số trung bình cộng nhân với số điểm: $7 \times 4 = 28$. Ba điểm bạn ấy biết có tổng là $6 + 8 + 5 = 19$. Vậy điểm bị mất là $28 - 19 = 9$. Kiểm tra: $6 + 8 + 5 + 9 = 28$ và $28 \div 4 = 7$.

Bạn có thể viết điều này thành một phương trình với ô trống, như ở Chương 7: $(6 + 8 + 5 + \square) \div 4 = 7$. Dấu ngoặc cho biết phải cộng trước. Làm ngược “$\div 4$”: $19 + \square = 28$. Khi đó $\square = 9$.

::: example ex:fsh-next (Lần tiếp theo phải là bao nhiêu?)
Sau 4 trận, số bàn thắng trung bình cộng của Ben là 3, nên bạn ấy có $4 \times 3 = 12$ bàn thắng. Bạn ấy muốn có số trung bình cộng là 4 bàn thắng sau 5 trận. Điều đó cần tất cả $5 \times 4 = 20$ bàn thắng. Vậy bạn ấy phải ghi $20 - 12 = 8$ bàn thắng ở trận 5.
:::

::: example ex:fsh-add-one (Thêm một số vào một dãy)
Số trung bình cộng của 5, 7 và 9 là 7. Thêm số 7 vào dãy. Bây giờ tổng là 28, và có 4 số, nên số trung bình cộng vẫn là 7. Một số mới bằng số trung bình cộng thì không làm nó thay đổi. Một số mới lớn hơn làm số trung bình cộng tăng lên, và một số mới nhỏ hơn làm nó giảm xuống.
:::

::: pitfall pit:fsh-guess-missing (Cho số còn thiếu bằng số trung bình cộng)
Ben nghĩ rằng điểm bị mất của Kim phải là 7, vì số trung bình cộng là 7. Kiểm tra: $6 + 8 + 5 + 7 = 26$ và $26 \div 4 = 6.5$, không phải 7. Số còn thiếu phải bù cho các số khác. Hãy tìm tổng trước.
:::

::: check chk:fsh-missing
1. Số trung bình cộng của ba số là 10. Hai trong ba số là 8 và 13. Số thứ ba là bao nhiêu?
2. Số trung bình cộng của năm điểm số là 6. Bốn trong năm điểm là 5, 7, 4 và 8. Điểm thứ năm là bao nhiêu?
3. Sau 3 bài kiểm tra, điểm trung bình cộng của Sam là 7. Bạn ấy phải được bao nhiêu điểm ở bài 4 để điểm trung bình cộng là 8?
:::
