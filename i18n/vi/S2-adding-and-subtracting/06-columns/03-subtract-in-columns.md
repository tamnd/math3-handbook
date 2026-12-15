---
title: Trừ theo cột
source: content/S2-adding-and-subtracting/06-columns/03-subtract-in-columns.md
source_hash: "9da3e4d4"
translator: agent
reviewed_by: ""
---

Hội chợ có 724 cốc nước quả. Hội chợ đã bán 358 cốc. Còn lại bao nhiêu cốc? Ta tìm $724 - 358$. Viết 358 dưới 724, với đơn vị thẳng dưới đơn vị. Sau đó trừ từng hàng một, từ bên phải, như trong @fig:col-sub-steps.

::: figure fig:col-sub-steps {fig=s2-col-sub-steps width=0.85}
$724 - 358$, từng hàng một. (a) Đơn vị: tách một chục, rồi $14 - 8 = 6$. (b) Chục: tách một trăm, rồi $11 - 5 = 6$. (c) Trăm: $6 - 3 = 3$.
:::

Đơn vị: có 4 đơn vị, và bạn phải lấy đi 8. Như vậy không đủ, nên hãy tách một chục. Gạch 2 chục và viết 1. Gạch 4 đơn vị và viết 14. Bây giờ $14 - 8 = 6$.

Chục: còn lại 1 chục, và bạn phải lấy đi 5. Như vậy không đủ, nên hãy tách một trăm. Gạch số 7 và viết 6. 1 chục trở thành 11 chục. Trong @fig:col-sub-steps (b), số 11 nhỏ nằm ở trên hàng chục. Bây giờ $11 - 5 = 6$.

Trăm: $6 - 3 = 3$. Vậy $724 - 358 = 366$, và còn lại 366 cốc.

Cách trừ này được gọi là **trừ theo cột**. Bạn đã làm từng bước của nó trong Chương 5. Bây giờ bạn có thể làm tất cả các bước cùng một lúc.

::: proposition prop:col-sub-steps (Trừ theo cột)
Viết số lớn hơn ở trên, với đơn vị thẳng dưới đơn vị. Bắt đầu từ hàng đơn vị, và đi sang trái từng hàng một. Ở mỗi hàng, hãy nhìn chữ số ở trên. Nếu nó quá nhỏ, hãy tách một cái của hàng tiếp theo bên trái: gạch chữ số đó và viết số kém nó một, rồi viết chữ số ở trên thêm 10. Sau đó lấy chữ số ở trên trừ chữ số ở dưới, và viết kết quả.
:::

::: proof (Vì sao lại như vậy)
Mỗi hàng được trừ từ chính hàng của nó, nên bạn lấy đi tất cả các phần của số ở dưới (@prop:brk-place-by-place). Một lần tách đổi một cái của một hàng lấy mười cái của hàng tiếp theo bên phải, nên số ở trên không thay đổi (@prop:brk-break-next-place). Sau một lần tách, chữ số ở trên ít nhất là 10, và chữ số ở dưới nhiều nhất là 9, nên bước trừ luôn làm được.
:::

## Kiểm tra bằng một phép cộng

Bạn có thể kiểm tra một phép trừ bằng một phép cộng. Nếu $724 - 358 = 366$, thì $366 + 358$ phải cho lại 724. Đơn vị: $6 + 8 = 14$. Viết 4, nhớ 1. Chục: $1 + 6 + 5 = 12$. Viết 2, nhớ 1. Trăm: $1 + 3 + 3 = 7$. Tổng là 724, nên kết quả 366 là đúng. Trong Chương 7, bạn học thêm các cách kiểm tra khác.

::: example ex:col-one-break (Một lần tách)
$852 - 317$ bằng bao nhiêu? Đơn vị: 2 bé hơn 7, nên tách một chục: 5 chục trở thành 4, và 2 đơn vị trở thành 12. $12 - 7 = 5$. Chục: $4 - 1 = 3$. Trăm: $8 - 3 = 5$. Vậy $852 - 317 = 535$. Kiểm tra: $535 + 317 = 852$.
:::

::: pitfall pit:col-forget-cross (Gạch sau mỗi lần tách)
Kim tìm $852 - 317$. Bạn ấy tách một chục và viết 12 lên trên số 2. Nhưng bạn ấy không gạch 5 chục. Ở hàng chục, bạn ấy tính $5 - 1 = 4$, và được 545. Phép kiểm tra cho thấy chỗ sai: $545 + 317 = 862$, không phải 852. Một lần tách lấy một chục từ hàng chục, nên chữ số hàng chục phải giảm đi một.
:::

::: check chk:col-sub-steps
1. Tính $645 - 271$.
2. Tính $913 - 486$.
3. Kiểm tra kết quả của câu 2 bằng một phép cộng.
:::
