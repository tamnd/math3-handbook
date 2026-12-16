---
title: "Chuỗi cấp số nhân vô hạn"
source: content/S20-sequences-and-series/11-infinite-geometric-series/index.md
source_hash: "449cb752"
translator: agent
reviewed_by: ""
---

Ở Chương 10, Lan đã biết rằng $0.999\ldots = 1$ (@pit:inf-reach). Bây giờ bạn ấy vẽ $0.9$, $0.99$ và $0.999$ trên một trục số, rồi nhìn gần hơn mười lần ở gần 1. Hình mới là một bản sao của hình cũ. Vì sao lại như vậy, và những tổng không có điểm kết thúc nào khác có hình lặp lại theo cách này?

::: figure fig:igs-opening {fig=s20-igs-opening width=0.9}
(a) Các số $0.9$, $0.99$ và $0.999$ trên một trục số từ $0.8$ đến 1. (b) Phần từ $0.98$ đến 1, được phóng to mười lần, với $0.99$, $0.999$ và $0.9999$. Dải nhạt trên mỗi trục là một phần mười cuối cùng của trục đó, và dải trong (a) là phần mà (b) cho thấy. Mỗi lần ta nhìn gần hơn mười lần, hình vẫn như cũ: khoảng cách tới 1 bằng một phần mười khoảng cách trước đó.
:::

Trong @fig:igs-opening, các khoảng cách $0.1$, $0.01$, $0.001$, ... tới 1 tạo thành một cấp số nhân với công bội $\frac{1}{10}$. Vậy [[infinite-series|chuỗi]] $\frac{9}{10} + \frac{9}{100} + \frac{9}{1000} + \dots$ có các số hạng tạo thành một cấp số nhân. Trong chương này, ta tìm tổng của mọi chuỗi như vậy khi công bội nằm giữa $-1$ và 1. Sau đó ta dùng chúng cho các số thập phân, cho diện tích, cho một quả bóng nảy mãi mãi, cho thuốc và cho tiền.

::: note {for=teachers}
Chương 10 đã đưa ra ý nghĩa của một tổng có vô hạn số hạng (@def:inf-sum) và tìm được $\frac12 + \frac14 + \dots = 1$. Chương này làm điều tương tự cho mọi chuỗi cấp số nhân. @sec:igs-formula chứng minh $a + ar + ar^2 + \dots = \frac{a}{1 - r}$ với $|r| < 1$ cùng với phần dư $\frac{ar^n}{1 - r}$, và chỉ ra rằng không có tổng khi $|r| \ge 1$. @sec:igs-decimals biến mọi số thập phân vô hạn tuần hoàn thành một phân số. @sec:igs-pictures tìm thời gian của mọi cuộc đua của Achilles và tìm diện tích cùng với Archimedes. @sec:igs-bounce cộng các lần nảy của một quả bóng và các liều của một loại thuốc. @sec:igs-money định giá một khoản trả không bao giờ kết thúc và khép lại cuốn sách. Có hai lỗi thường gặp: dùng $\frac{a}{1 - r}$ khi $|r| \ge 1$, và tin rằng một tổng “không bao giờ tới được”. Hãy yêu cầu học sinh viết các tổng riêng và khoảng cách tới tổng được nêu ra trước khi tin vào một tổng.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. tìm tổng của một chuỗi cấp số nhân vô hạn với $|r| < 1$, và giải thích vì sao không có tổng khi $|r| \ge 1$;
2. viết mọi số thập phân vô hạn tuần hoàn dưới dạng phân số, và giải thích vì sao $0.\overline{9} = 1$;
3. dùng chuỗi cấp số nhân vô hạn cho quãng đường, thời gian và diện tích;
4. tìm mức mà các liều thuốc lặp lại tiến tới;
5. tìm giá trị hiện tại của một khoản trả kéo dài mãi mãi, và tổng tác động của một vòng chi tiêu.

## Kiến thức cần có

Từ Chương 4, bạn cần các [[geometric-sequence|cấp số nhân]], với [[common-ratio|công bội]] $r$, và sự kiện là các số hạng trở nên nhỏ khi $|r| < 1$ (@thm:gsq-size). Từ Chương 5, bạn cần [[geometric-sum|tổng]] $a + ar + \dots + ar^{n-1}$ (@thm:gsm-sum) và [[present-value]]. Từ Chương 7, bạn cần các [[recursive-rule|công thức truy hồi]]. Từ Chương 10, bạn cần các [[series-partial-sum|tổng riêng]] của một chuỗi, [[sum-of-infinite-series|tổng của một chuỗi vô hạn]] (@def:inf-sum) và các [[divergent-infinite-series|chuỗi phân kỳ]]. Từ S6, bạn cần các [[repeating-decimal|số thập phân vô hạn tuần hoàn]], và từ S18, bất đẳng thức Bernoulli (@prop:dbl-bernoulli).
