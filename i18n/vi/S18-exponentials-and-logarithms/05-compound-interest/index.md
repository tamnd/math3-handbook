---
title: "Tiền tự sinh ra tiền: lãi kép"
source: content/S18-exponentials-and-logarithms/05-compound-interest/index.md
source_hash: "7e9e3698"
translator: agent
reviewed_by: ""
---

Hai ngân hàng muốn nhận khoản tiết kiệm 1000 của bạn. Ngân hàng A trả 12 % một năm, và cộng tiền lãi vào cuối năm. Ngân hàng B trả 1 % một tháng, và cộng tiền lãi vào cuối mỗi tháng. Mười hai tháng với 1 % thành 12 %, nên hai lời mời trông như nhau. Có đúng vậy không? Ngân hàng nào cho bạn nhiều hơn sau một năm, và nhiều hơn bao nhiêu?

::: figure fig:cmpd-opening {fig=s18-cmpd-opening width=1}
Hai lời mời cho 1000 trong một năm. (a) Ngân hàng A cộng 120 vào cuối năm. Ngân hàng B cộng 1 % vào cuối mỗi tháng, nên số tiền của nó leo lên theo 12 bậc nhỏ ngày càng cao. (b) Tiền lãi của một năm: 120 ở ngân hàng A và 126,83 ở ngân hàng B.
:::

Ngân hàng B cho nhiều hơn 6,83. Mỗi tháng nó trả 1 % cả trên tiền lãi của những tháng trước, nên tiền của nó tự sinh ra tiền thường xuyên hơn. Bạn đã gặp ý này trong S9 dưới tên lãi kép, với tiền lãi được cộng mỗi năm một lần. Trong chương này ta cộng tiền lãi thường xuyên hơn, so sánh các lời mời với những quy tắc khác nhau, và gửi tiết kiệm cũng như vay tiền với những khoản trả đều đặn. Cùng quy tắc đó với một hệ số nhỏ hơn 1 mô tả một chiếc ô tô mất giá trị mỗi năm.

::: note {for=teachers}
@sec:cmpd-yearly nhắc lại lãi kép từ S9 và viết nó dưới dạng sự tăng theo một hệ số, với giá trị hiện tại và lãi suất được tìm bằng căn. @sec:cmpd-periods cộng tiền lãi $n$ lần một năm và chứng minh, bằng bất đẳng thức Bernoulli, rằng kỳ ngắn hơn thì trả nhiều hơn. @sec:cmpd-effective định nghĩa lãi suất thực tế hằng năm và dùng nó để so sánh các lời mời. @sec:cmpd-saving chứng minh tổng $1 + m + \dots + m^{n-1} = \frac{m^n - 1}{m - 1}$ và dùng nó cho các kế hoạch tiết kiệm và các khoản vay. @sec:cmpd-depreciation áp dụng hệ số giảm cho khấu hao và lạm phát, và kết thúc bằng một câu hỏi mà Chương 6 trả lời. Mọi số tiền trong chương này đều không có tên đơn vị tiền tệ. Việc làm tròn đến hai chữ số thập phân chỉ được làm ở cuối một phép tính.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tính số tiền sau $t$ năm khi tiền lãi được cộng mỗi năm một lần, hoặc $n$ lần một năm;
2. tìm giá trị hiện tại của một số tiền trong tương lai, và lãi suất biến một số tiền thành một số tiền khác;
3. tính lãi suất thực tế hằng năm của một lời mời, và dùng nó để so sánh các lời mời;
4. tìm giá trị của một kế hoạch tiết kiệm với các khoản gửi bằng nhau, và khoản trả đều của một khoản vay;
5. mô tả khấu hao và lạm phát bằng một hệ số giảm.

## Kiến thức cần có

Từ S9, Chương 8, bạn cần [[simple-interest|lãi đơn]] và [[compound-interest|lãi kép]]. Từ Chương 1 bạn cần [[growth-factor|hệ số tăng]] và [[decay-factor|hệ số giảm]], tổng của phép nhân đôi (@prop:dbl-sum) và bất đẳng thức Bernoulli (@prop:dbl-bernoulli). Từ Chương 2 và Chương 3 bạn cần lũy thừa với [[rational-exponent|số mũ hữu tỉ]] và [[real-exponent|số mũ thực]], chẳng hạn $2^{1/10}$.
