---
title: "Newcomb đo ánh sáng"
source: content/P7-mathematical-statistics/05-m-estimators/01-mzes-opening.md
source_hash: "1509b5a6"
translator: agent
reviewed_by: ""
---

Năm 1882, Simon Newcomb đo tốc độ ánh sáng. Ông cho ánh sáng đi đến một tấm gương rồi quay về, trên một quãng đường dài khoảng $7.4$ km. Một dãy số đo của ông gồm $66$ thời gian [@newcomb1891]. Một giá trị $x$ trong bảng dưới đây ứng với thời gian $24.8 + \frac{x}{1000}$ phần triệu giây. Các giá trị này lấy từ Bảng 5 trong một bài báo của Stephen Stigler [@stigler1977], theo bản chép trong gói MASS của R:

| Giá trị | $-44$ | $-2$ | 16 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số lần | 1 | 1 | 2 | 1 | 1 | 2 | 2 | 3 | 5 | 5 | 5 | 6 |

| Giá trị | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 36 | 37 | 39 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số lần | 7 | 5 | 3 | 2 | 5 | 2 | 1 | 4 | 1 | 1 | 1 |

Hai giá trị $-44$ và $-2$ nằm thấp hơn hẳn các giá trị khác (@fig:mzes-newcomb). Ước lượng nào cho tâm là tốt? Trung bình là $26.21$, trung vị là $27$, còn trung bình khi bỏ hai giá trị thấp là $27.75$. Sai số chuẩn thông thường của trung bình là $1.32$, và khi bỏ hai giá trị đó thì là $0.64$.

Mỗi ước lượng trong ba ước lượng này là nghiệm của một phương trình với ẩn là tâm $\theta$:

- trung bình là nghiệm của $\sum_i (x_i - \theta) = 0$;
- trung vị là nghiệm của $\sum_i \operatorname{sgn}(x_i - \theta) = 0$, theo nghĩa là tổng đổi dấu tại $\theta = 27$;
- ước lượng thứ ba là nghiệm của $\sum_i w_i (x_i - \theta) = 0$, với trọng số $w_i = 0$ cho hai giá trị thấp và $1$ cho các giá trị khác.

Các phương trình này khác nhau ở ảnh hưởng của một giá trị. Trong phương trình thứ nhất, số hạng của $-44$ vào khoảng $-70$, còn một số hạng thông thường có độ lớn khoảng $5$. Trong phương trình thứ hai, mọi số hạng là $-1$, $0$ hoặc $1$. Phương trình thứ ba xem dữ liệu trước, rồi quyết định bằng tay.

Khi nào nghiệm của một phương trình như vậy hội tụ về giá trị đúng, và sai số của nghiệm có phân phối nào? Phương trình nào là tốt nếu một phần dữ liệu bị sai?

## Những gì ta đã biết

Với một tham số và một mô hình đúng, trong đó lôgarit của mật độ có ba đạo hàm, P2 chứng minh rằng một không điểm vững của hàm điểm có phân phối giới hạn chuẩn với phương sai $1/I(\theta_0)$ (@thm:mle-asymptotic-normal). Với mô hình tuyến tính có các sai số với phương sai khác nhau, P2 ước lượng phương sai của ước lượng bằng một [[sandwich-estimator|ước lượng sandwich]] (@prop:nlm-sandwich).

Ở đây, phương trình không nhất thiết đến từ một hàm hợp lý, và mô hình có thể sai.

::: check chk:mzes-opening
1. Đổi giá trị $-44$ thành $-440$. Ba ước lượng thay đổi thế nào?
2. Trong bảng có bao nhiêu giá trị nhỏ hơn $27$, bằng $27$ và lớn hơn $27$? Tính $\sum_i \operatorname{sgn}(x_i - 27)$.
3. Hai sai số chuẩn là $s/\sqrt n$ với $s = 10.75$ và $s = 5.08$. Hãy kiểm tra hai giá trị này.
:::
