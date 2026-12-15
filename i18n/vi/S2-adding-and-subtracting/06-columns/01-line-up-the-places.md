---
title: Đặt các hàng thẳng nhau
source: content/S2-adding-and-subtracting/06-columns/01-line-up-the-places.md
source_hash: "d035d7d1"
translator: agent
reviewed_by: ""
---

Trước khi cộng theo cột, bạn phải viết các số vào đúng hàng. Khi cả hai số đều có ba chữ số, việc đó dễ. Nhưng với $307 + 46$ thì sao? Số thứ nhất có ba chữ số, còn số thứ hai chỉ có hai.

Kim viết 46 dưới phía bên trái của 307, như trong @fig:col-line-up (a). Chữ số 4 của bạn ấy nằm dưới 3 trăm, và chữ số 6 nằm dưới 0 chục. Vậy trong phép tính của bạn ấy, 46 được tính như 460, và bạn ấy được 767. Số đó quá lớn: 307 và 46 cộng lại còn chưa đến 400.

::: figure fig:col-line-up {fig=s2-col-line-up width=0.6}
$307 + 46$ theo cột. (a) Sai: 46 nằm dưới phía bên trái, nên nó được tính như 460. (b) Đúng: đơn vị thẳng dưới đơn vị, và tổng là 353.
:::

Trong @fig:col-line-up (b), 46 nằm dưới phía bên phải của 307. 6 đơn vị nằm dưới 7 đơn vị, và 4 chục nằm dưới 0 chục. Bây giờ các hàng khớp với nhau. Đơn vị: $7 + 6 = 13$. Viết 3, nhớ 1. Chục: $1 + 0 + 4 = 5$. Trăm: 3, vì 46 không có trăm nào. Vậy $307 + 46 = 353$.

::: proposition prop:col-line-up (Đặt thẳng từ bên phải)
Viết các số sao cho chữ số cuối cùng của chúng nằm thẳng dưới nhau. Khi đó đơn vị thẳng dưới đơn vị, chục thẳng dưới chục và trăm thẳng dưới trăm.
:::

::: proof (Vì sao lại như vậy)
Chữ số cuối cùng của mỗi số là chữ số hàng đơn vị. Chữ số đứng trước nó là chữ số hàng chục, và chữ số đứng trước nữa là chữ số hàng trăm (@prop:hundreds-tens-ones). Vậy khi các chữ số cuối khớp nhau, tất cả các hàng đều khớp. Các chữ số đầu tiên chỉ khớp nhau khi các số có cùng số chữ số.
:::

Quy tắc này cũng đúng với phép trừ. Với $528 - 6$, hãy viết 6 dưới 8. Đơn vị: $8 - 6 = 2$. Hàng chục và hàng trăm giữ nguyên. Vậy $528 - 6 = 522$.

::: example ex:col-short-number (Một số ngắn ở trên)
Ben muốn tìm $54 + 382$. Bạn ấy có thể viết 54 ở trên và 382 ở dưới, với 4 thẳng trên 2. Hoặc bạn ấy có thể viết 382 ở trên. Trong phép cộng, thứ tự không quan trọng (@sec:any-order), nên cả hai cách đều cho 436. Phần lớn mọi người đặt số dài hơn ở trên, vì như vậy dễ nhìn hơn. Trong phép trừ, số mà bạn lấy đi từ đó phải ở trên: với $382 - 54$, hãy viết 382 ở trên.
:::

::: pitfall pit:col-zero-in-middle (Giữ lại chữ số 0)
Lan chép 307 từ tấm bảng, nhưng bạn ấy viết 37. Chữ số 0 cho thấy 307 không có chục nào, và nó giữ chữ số 3 ở hàng trăm (@sec:zero-keeps-a-place). Không có chữ số 0, chữ số 3 chuyển sang hàng chục. Vậy hãy chép mọi chữ số, cả các chữ số 0.
:::

::: check chk:col-line-up
1. Viết $506 + 73$ theo cột, và tìm tổng.
2. Viết $649 - 8$ theo cột, và tìm hiệu.
3. Ben viết 25 dưới 312 với 2 thẳng dưới 3. Bạn ấy được tổng bằng bao nhiêu? Tổng đúng là bao nhiêu?
:::
