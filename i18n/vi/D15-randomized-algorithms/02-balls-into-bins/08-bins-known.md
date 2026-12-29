---
title: "Những điều đã biết"
source: content/D15-randomized-algorithms/02-balls-into-bins/08-bins-known.md
source_hash: "a7fd2d86"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các kết quả chặt hơn mà không chứng minh. Mỗi phát biểu cho mô hình và các giả thiết của nó. Trong tất cả các phát biểu, $m = n$ viên bi đi vào $n$ hộp và $n$ tiến ra vô cùng, và $d \ge 2$ cố định, trừ đoạn về một lựa chọn. “Với xác suất cao” nghĩa là với xác suất $1 - o(1)$, trừ khi một tốc độ được cho.

*Nhiều lựa chọn hơn.* Cho mỗi viên bi chọn $d$ hộp như trong @def:bins-two-choices và đi vào hộp có tải nhỏ nhất trong số chúng. Chứng minh của @thm:bins-two-choices dùng được với $(\nu_i/n)^d$ thay cho $(\nu_i/n)^2$. Khi đó các tầng thỏa mãn $\beta_{i+1} = e\beta_i^d/n^{d-1}$, tỉ số $e\beta_i/n$ được nâng lên lũy thừa $d$ ở mỗi bước, và số bước là $\log_d\log n + O(1)$. Azar, Broder, Karlin và Upfal [@azaretal1999] chứng minh cận trên $\ln\ln n/\ln d + O(1)$ và một cận dưới khớp với nó. Theo dạng của [@mitzenmacherupfal2017], trong chương về phân bổ cân bằng, hai phát biểu như sau. Khi trường hợp hòa được giải quyết bằng cách chọn ngẫu nhiên, tải lớn nhất nhiều nhất là $\ln\ln n/\ln d + O(1)$ với xác suất $1 - o(1/n)$, và nó ít nhất là $\ln\ln n/\ln d - O(1)$ với xác suất $1 - o(1/n)$. Chứng minh của cận trên không dùng quy tắc phá hòa, như trong @thm:bins-two-choices, nên cận trên đúng cho mọi quy tắc phá hòa của @def:bins-two-choices. Vậy lợi ích khi đi từ $d = 2$ đến $d$ lớn hơn chỉ là một thừa số hằng trong $\ln\ln n$, còn lợi ích khi đi từ $d = 1$ đến $d = 2$ thì lớn theo hàm mũ. @exr:bins-abku-lower chứng minh cận dưới với $d = 2$.

*Quy tắc tham lam là tối ưu trong các quy tắc đều.* Gọi một quy tắc là đều nếu $d$ lựa chọn của mỗi viên bi độc lập và đều trên cả $n$ hộp, như trong @def:bins-two-choices. Quy tắc được phép đặt mỗi viên bi vào bất kỳ hộp nào trong các hộp đã chọn, có thể không phải hộp có tải nhỏ nhất. Azar, Broder, Karlin và Upfal chứng minh rằng quy tắc lấy hộp có tải nhỏ nhất là quy tắc đều tốt nhất theo một nghĩa mạnh. Với mọi $z$, xác suất để tải lớn nhất vượt quá $z$ là nhỏ nhất với quy tắc này [@mitzenmacherrichasitaraman2001, Section 2.2]. Vậy với mọi quy tắc đều, tải lớn nhất ít nhất là $\ln\ln n/\ln d - O(1)$ với xác suất cao. Với các lựa chọn đều, quy tắc phá hòa không làm thay đổi gì trong bậc $\ln\ln n/\ln d$.

*Các lựa chọn không đều.* Quy tắc sau đây và phân tích của nó là của Vöcking [@vocking2003]; xem [@mitzenmacherrichasitaraman2001, Section 3.1.1]. Chia $n$ hộp thành $d$ nhóm, mỗi nhóm $n/d$ hộp (giả sử $d$ chia hết $n$), đánh số từ trái sang phải. Mỗi viên bi thực hiện lựa chọn thứ $i$ của nó đều trong nhóm $i$, một cách độc lập, và đi vào một hộp đã chọn có tải nhỏ nhất. Nếu nhiều hộp đã chọn có tải nhỏ nhất, viên bi đi vào hộp ở bên trái nhất trong số chúng. Đây là quy tắc luôn sang trái (Always-Go-Left). Mỗi lựa chọn riêng lẻ của một viên bi không đều trên cả $n$ hộp, nên kết quả ở trên không áp dụng được. Với quy tắc này, tải lớn nhất là

$$ \frac{\ln\ln n}{d \ln \varphi_d} + O(1) $$ {#eq:bins-vocking}

với xác suất cao. Ở đây $\varphi_d$ là nghiệm duy nhất trong $(1, 2)$ của $x^d = 1 + x + \dots + x^{d-1}$, tức là tốc độ tăng của các số Fibonacci bậc $d$. Với $d = 2$, nó là tỉ số vàng. Bảng dưới đây so sánh $d\ln\varphi_d$ với $\ln d$; số lớn hơn cho tải nhỏ hơn.

| $d$ | $\varphi_d$ | $d \ln \varphi_d$ | $\ln d$ |
| --- | --- | --- | --- |
| $2$ | $1.618034$ | $0.962424$ | $0.693147$ |
| $3$ | $1.839287$ | $1.828134$ | $1.098612$ |
| $4$ | $1.927562$ | $2.625024$ | $1.386294$ |

Với $d = 2$, lợi ích so với @thm:bins-two-choices là thừa số $0.693147/0.962424 = 0.72$ trong số hạng chính. Trong @sec:bins-two-choices, lần chạy với hai nửa và khi hòa thì lấy bên trái, nêu sau @ex:bins-million, có tải lớn nhất $3$, so với $4$ của lần chạy với hai lựa chọn đều trong ví dụ đó. Vöcking cũng chứng minh một cận dưới khớp với nó; ở đây ta theo dạng mà bài tổng quan [@mitzenmacherrichasitaraman2001, Section 3.1.1] phát biểu, với các giả thiết của mô hình được viết rõ. Giả sử mọi viên bi dùng cùng một phân phối xác suất trên $\{1, \dots, n\}^d$, và mỗi viên bi chọn $d$ hộp của nó theo phân phối này, độc lập với các viên bi khác. Cũng giả sử mỗi viên bi đi vào một trong các hộp đã chọn theo một quy tắc tùy ý, có thể phụ thuộc vào các tải hiện tại. Khi đó tải lớn nhất ít nhất là $\ln\ln n/(d\ln\varphi_d) - O(1)$ với xác suất cao. Vậy Always-Go-Left là quy tắc tốt nhất với $d$ lựa chọn, sai khác một hằng số cộng.

*Một lựa chọn, một cách chính xác.* Raab và Steger [@raabsteger1998, Theorem 1] tìm ra tải lớn nhất $M$ của @def:bins-model đến số hạng thứ hai. Với $m = n$ và $\alpha > 0$, đặt

$$ k_\alpha = \frac{\ln n}{\ln\ln n}\Bigl(1 + \alpha\,\frac{\ln\ln\ln n}{\ln\ln n}\Bigr) . $$ {#eq:bins-raab-steger}

Khi đó $\mathbb{P}(M > k_\alpha) = o(1)$ với mỗi $\alpha > 1$, và $\mathbb{P}(M > k_\alpha) = 1 - o(1)$ với mỗi $\alpha$ thỏa mãn $0 < \alpha < 1$. Vậy $M = (1 + o(1))\ln n/\ln\ln n$ với xác suất cao, và các cận của @sec:bins-max-load và @sec:bins-poisson có đúng số hạng chính, sai khác nhiều nhất thừa số $3$. Cùng bài báo đó cho các công thức loại này trong những miền khác của $m$, cho đến $m$ lớn hơn $n\ln n$ nhiều.

*Phần tiếp theo.* Trong thực tế, các viên bi là các khóa, và các hộp được chọn bằng các hàm băm chứ không bằng các lựa chọn ngẫu nhiên thật. Chương 3 hỏi các hàm băm cần bao nhiêu tính ngẫu nhiên. Nó nghiên cứu các họ hàm băm phổ dụng, và nó dùng lại hai lựa chọn trong phép băm chim cu, trong đó mỗi khóa có hai chỗ trong hai bảng và có thể chuyển giữa chúng.
