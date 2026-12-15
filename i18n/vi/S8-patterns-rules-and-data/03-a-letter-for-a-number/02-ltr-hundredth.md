---
title: Bước thứ 100
source: content/S8-patterns-rules-and-data/03-a-letter-for-a-number/02-ltr-hundredth.md
source_hash: "c4e18cef"
translator: agent
reviewed_by: ""
---

Bây giờ Kim có thể trả lời cô giáo. Hàng có 100 hình vuông, nên số thứ tự của bước là 100. Bạn ấy đặt 100 vào chỗ của $n$, như trong @fig:ltr-swap.

::: figure fig:ltr-swap {fig=s8-ltr-swap width=1}
Để dùng quy tắc, hãy lấy chữ cái $n$ ra và đặt số thứ tự của bước vào chỗ của nó.
:::

$$3 \times n + 1 \quad\text{với } n = 100: \quad 3 \times 100 + 1 = 300 + 1 = 301.$$

Lớp phải mua 301 que. Đặt một số vào chỗ của một chữ cái rồi tính kết quả gọi là tính giá trị của quy tắc tại số đó.

::: example ex:ltr-step-fifty (Bước 50 của các hình chữ thập)
Quy tắc của các hình chữ thập là $4 \times n + 1$. Với $n = 50$: $4 \times 50 + 1 = 200 + 1 = 201$ viên gạch.
:::

::: example ex:ltr-table (Một bảng từ một quy tắc)
Quy tắc $5 \times n + 2$ cho một dãy. Với $n = 1$: $5 + 2 = 7$. Với $n = 2$: $10 + 2 = 12$. Với $n = 3$: $15 + 2 = 17$. Dãy là 7, 12, 17, và nó nhảy mỗi lần 5.
:::

Một quy tắc có chữ cái như thế có nhiều hơn một phép tính, nên thứ tự rất quan trọng. @fig:ltr-order cho thấy thứ tự của $3 \times n + 1$: trước hết nhân số thứ tự của bước với 3, rồi cộng 1. Đây là thứ tự bạn đã học ở S4: nhân và chia trước, cộng và trừ sau.

::: figure fig:ltr-order {fig=s8-ltr-order width=1}
Thứ tự của quy tắc $3 \times n + 1$. Số thứ tự của bước đi vào, được nhân với 3, rồi được cộng thêm 1.
:::

::: pitfall pit:ltr-order (Cộng trước)
Ben tính $3 \times n + 1$ với $n = 100$ thành $3 \times 101 = 303$. Bạn ấy đã cộng trước. Hãy nhân trước: $3 \times 100 = 300$, rồi $300 + 1 = 301$. Hãy kiểm tra với một bước nhỏ mà bạn đếm được: với $n = 1$, quy tắc phải cho 4 que, chứ không phải 6.
:::

::: example ex:ltr-two-sizes (Hai quy tắc, một bước)
Ở bước 100, các hình góc của Kim có $2 \times 100 + 1 = 201$ chấm, còn các hình chữ thập của Lan có $4 \times 100 + 1 = 401$ viên gạch. Các hình chữ thập lớn nhanh hơn, vì chúng có 4 nhánh, còn các hình góc chỉ có 2 nhánh.
:::

::: check chk:ltr-hundredth
1. Tính $6 \times n + 3$ với $n = 10$ và với $n = 100$.
2. Tính $2 \times n + 5$ với $n = 1$, 2, 3 và 4. Bước nhảy của dãy là bao nhiêu?
3. Lan tính $4 \times n + 1$ với $n = 20$ và được 84. Bạn ấy đã sai ở đâu? Kết quả đúng là bao nhiêu?
:::
