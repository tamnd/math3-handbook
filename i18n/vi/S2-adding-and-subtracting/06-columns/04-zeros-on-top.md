---
title: Chữ số 0 ở số trên
source: content/S2-adding-and-subtracting/06-columns/04-zeros-on-top.md
source_hash: "7c5f1371"
translator: agent
reviewed_by: ""
---

Quyển sách của Lan có 403 trang. Bạn ấy đã đọc 168 trang. Bạn ấy còn phải đọc bao nhiêu trang nữa? Ta tìm $403 - 168$.

Hãy nhìn hàng đơn vị trước. Có 3 đơn vị, và bạn phải lấy đi 8. Vậy bạn phải tách một chục. Nhưng 403 có 0 chục. Không có chục nào để tách.

Vậy hãy đi thêm một hàng nữa sang trái. Xếp 403 bằng các khối, như trong @fig:col-zero-blocks (a). Tách một trăm thành mười chục, như trong (b). Bây giờ có 3 trăm, 10 chục và 3 đơn vị. Bây giờ đã có một chục để tách. Tách nó thành mười đơn vị, như trong (c). Bây giờ có 3 trăm, 9 chục và 13 đơn vị. Đó vẫn là 403.

::: figure fig:col-zero-blocks {fig=s2-col-zero-blocks width=0.9}
403 trước khi bạn lấy đi 168. (a) 4 tấm, không có thanh nào và 3 khối nhỏ. (b) Một tấm bây giờ là mười thanh (màu trắng). (c) Một thanh bây giờ là mười khối nhỏ (màu trắng): 3 tấm, 9 thanh và 13 khối nhỏ.
:::

Bây giờ hàng nào cũng đủ. Đơn vị: $13 - 8 = 5$. Chục: $9 - 6 = 3$. Trăm: $3 - 1 = 2$. Vậy $403 - 168 = 235$, và Lan còn phải đọc 235 trang.

@fig:col-zero-written (a) cho thấy các bước đó theo cột. Số 4 được gạch và đổi thành 3. Số 0 được gạch và đổi thành 9, vì nó trở thành 10 chục rồi cho hàng đơn vị một chục. Số 3 được gạch và đổi thành 13.

::: figure fig:col-zero-written {fig=s2-col-zero-written width=0.6}
$403 - 168$ theo cột. (a) Đúng: 3 trăm, 9 chục và 13 đơn vị, và kết quả là 235. (b) Bài làm của Kim: bạn ấy viết 10 lên trên số 0, và kết quả 245 là sai.
:::

::: proposition prop:col-zero-on-top (Chữ số 0 ở số trên)
Nếu bạn phải tách một chục, nhưng chữ số hàng chục của số ở trên là 0, hãy tách một trăm trước. 0 chục trở thành 10 chục. Sau đó tách một chục trong số đó: chữ số hàng trăm giảm đi một, số 0 trở thành 9, và hàng đơn vị được thêm 10.
:::

::: proof (Vì sao lại như vậy)
Một trăm là mười chục, và một chục là mười đơn vị (@prop:break-a-hundred). Vậy hai lần đổi không làm thay đổi số ở trên. Một trăm đã trở thành 9 chục và 10 đơn vị, và $90 + 10 = 100$.
:::

::: example ex:col-five-hundred (Năm trăm trừ đi)
$500 - 237$ bằng bao nhiêu? Đơn vị: 0 bé hơn 7. Hàng chục cũng là 0, nên hãy tách một trăm trước. 500 trở thành 4 trăm, 9 chục và 10 đơn vị. Đơn vị: $10 - 7 = 3$. Chục: $9 - 3 = 6$. Trăm: $4 - 2 = 2$. Vậy $500 - 237 = 263$. Kiểm tra: $263 + 237 = 500$.
:::

::: example ex:col-from-thousand (Một nghìn trừ đi)
$1000 - 365$ bằng bao nhiêu? Bạn có thể tách nghìn, rồi trăm, rồi chục, lần lượt từng cái. Nhưng có một cách nhanh hơn. 1000 hơn 999 một đơn vị. Và $999 - 365$ không cần tách: $9 - 5 = 4$, $9 - 6 = 3$ và $9 - 3 = 6$, nên kết quả là 634. Sau đó cộng lại một: $1000 - 365 = 635$. Kiểm tra: $635 + 365 = 1000$.
:::

::: pitfall pit:col-ten-not-nine (Mười chục, rồi chín chục)
Kim tìm $403 - 168$, như trong @fig:col-zero-written (b). Bạn ấy tách một trăm và viết 10 lên trên số 0. Sau đó bạn ấy tách một chục và viết 13 lên trên số 3. Nhưng bạn ấy không đổi 10 thành 9. Vậy ở hàng chục, bạn ấy tính $10 - 6 = 4$, và được 245. Phép kiểm tra cho thấy chỗ sai: $245 + 168 = 413$, không phải 403. Khi một chục chuyển sang hàng đơn vị, 10 chục trở thành 9 chục.
:::

::: check chk:col-zero-on-top
1. Tính $605 - 248$.
2. Tính $700 - 456$.
3. Tính $1000 - 528$ theo cách nhanh.
:::
