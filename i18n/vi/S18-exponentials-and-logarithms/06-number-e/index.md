---
title: "Số e"
source: content/S18-exponentials-and-logarithms/06-number-e/index.md
source_hash: "a33c6779"
translator: agent
reviewed_by: ""
---

Một ngân hàng trả lãi 100 % một năm. Gửi vào 1 đồng, sau một năm bạn nhận được 2. Bây giờ hãy đề nghị ngân hàng cộng một nửa tiền lãi sau sáu tháng, để nửa này cũng sinh lãi. Bạn nhận được $1.5^2 = 2.25$. Hãy đề nghị cộng tiền lãi bốn lần một năm, rồi mỗi tháng, mỗi ngày, mỗi giây. Số tiền có tăng vượt mọi giới hạn không?

::: figure fig:enum-opening {fig=s18-enum-opening width=1}
Một đồng với lãi suất 100 % một năm. (a) Số tiền cuối năm khi tiền lãi được cộng $n$ lần, với $n = 1, 2, 4, 12$ và 365. (b) Các điểm $(n, (1 + \frac1n)^n)$ với $n = 1, \dots, 40$. Chúng đi lên, nhưng luôn nằm dưới đường nét đứt ở độ cao $2.718\ldots$
:::

Câu trả lời là không. Số tiền tăng, nhưng ngày càng chậm, và không bao giờ vượt quá $2.72$. Chúng đến ngày càng gần một số, $2.718\,281\,828\ldots$, có tên là $e$. Trong chương này ta chứng minh rằng số tiền tăng và luôn nhỏ hơn 3, và ta bắt $e$ giữa hai dãy số. Sau đó ta dùng $e$ cho tiền lãi được cộng ở mọi thời điểm, và ta vẽ hàm số $y = e^x$. Đồ thị của nó cắt trục $y$ với hệ số góc 1, và điều này làm cho $e$ trở thành cơ số tự nhiên của toàn bộ giải tích.

::: note {for=teachers}
@sec:enum-more-often tính $(1 + \frac1n)^n$ và dùng bất đẳng thức Bernoulli của Chương 1 để chứng minh rằng nó tăng. @sec:enum-limit chứng minh rằng $(1 + \frac1n)^{n+1}$ giảm, bắt $e$ giữa hai dãy, và định nghĩa $e$ bằng tính đầy đủ của tập số thực từ Chương 3. Từ “giới hạn” chỉ xuất hiện trong phần ghi chú. @sec:enum-continuous dẫn ra công thức $P e^{rt}$ cho ghép lãi liên tục. @sec:enum-natural-exp chứng minh $e^x \ge 1 + x$ và kẹp hệ số góc của các dây cung để chỉ ra rằng $y = e^x$ có hệ số góc 1 tại $(0, 1)$. @sec:enum-series khai triển $(1 + \frac1n)^n$ bằng cách đếm và cho chuỗi của $e$. Lỗi hay gặp “$1^{\text{lớn}} = 1$” trong @sec:enum-more-often đáng để cả lớp thảo luận.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tính $(1 + \frac1n)^n$ và $(1 + \frac1n)^{n+1}$, và chứng minh rằng dãy thứ nhất tăng còn dãy thứ hai giảm;
2. giải thích số $e$ là gì, và cho giá trị của nó tới ba chữ số thập phân;
3. tính số tiền khi tiền lãi được cộng liên tục, $P e^{rt}$, và so sánh nó với các cách ghép lãi khác;
4. phác họa $y = e^x$ giữa $y = 2^x$ và $y = 3^x$, và giải thích vì sao hệ số góc của nó tại $(0, 1)$ bằng 1;
5. tính $e$ từ chuỗi $1 + 1 + \frac{1}{2!} + \frac{1}{3!} + \dots$ tới vài chữ số thập phân.

## Kiến thức cần có

Từ S9, Chương 8, bạn cần [[compound-interest|lãi kép]]. Từ Chương 1 của cuốn sách này, bạn cần [[growth-factor|hệ số tăng]] và bất đẳng thức Bernoulli (@prop:dbl-bernoulli). Từ Chương 3, bạn cần [[real-exponent|số mũ thực]], quy tắc thứ tự (@prop:rexp-order-real) và tính đầy đủ của tập số thực (@rem:rexp-complete). Từ S14, bạn cần hệ số góc của một đường thẳng.
