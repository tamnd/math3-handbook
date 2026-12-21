---
title: "Một biên cong"
source: content/C5-data-analysis/11-kernel-methods/01-krn-opening.md
source_hash: "a2defecf"
translator: agent
reviewed_by: ""
---

Các vành của @fig:krn-opening là dữ liệu mô phỏng, được tạo bởi cùng chương trình và cùng hạt giống như các vành của Chương 7 trong @fig:kmc-rings, nếu bạn đã đọc chương đó. Mỗi vành có 150 điểm ở bán kính 1 hoặc 3, với nhiễu chuẩn có độ lệch chuẩn 0.1 theo bán kính. Ta gán nhãn $y_i = +1$ cho các điểm $x_i \in \mathbb{R}^2$ của vành trong và $y_i = -1$ cho các điểm của vành ngoài. Một lần rút thứ hai gồm 300 điểm với hạt giống 20261224 đóng vai trò dữ liệu kiểm tra.

## Không có đường thẳng nào tách được các vành

Một bộ phân loại tuyến tính dự đoán nhãn của $x$ bằng dấu của $\langle w, x \rangle + \beta$. Các điểm của vành ngoài nằm khắp xung quanh vành trong, không có khoảng trống nào về góc rộng hơn 0.2. Vì vậy bao lồi của vành ngoài chứa hình tròn bán kính 2.69 quanh gốc tọa độ, và cùng với nó là toàn bộ vành trong. Giả sử có một đường thẳng để mọi điểm ngoài nằm về một phía của nó. Phía đó là một tập lồi, nên nó sẽ chứa bao lồi của vành ngoài, và cùng với đó là vành trong. Vậy không có đường thẳng nào tách được các vành, và mọi bộ phân loại tuyến tính đều phân loại sai nhiều điểm. Máy vectơ hỗ trợ lề mềm của C4 (@eq:ldual-soft-margin) với $C = 10$ mắc 104 lỗi trên 300 điểm kiểm tra.

## Một tọa độ thứ ba

Ánh xạ mỗi điểm thành ba tọa độ,
$$ \varphi(x_1, x_2) = (x_1, \; x_2, \; x_1^2 + x_2^2) . $$ {#eq:krn-lift}
Tọa độ thứ ba là bình phương khoảng cách đến gốc tọa độ. Trên dữ liệu mô phỏng, nó không quá 1.75 trên vành trong và ít nhất là 7.31 trên vành ngoài. Vì vậy mặt phẳng ở độ cao 4 tách các vành đã được nâng: hàm tuyến tính $4 - z_3$ của $z = \varphi(x)$ dương trên vành trong và âm trên vành ngoài. Trong mặt phẳng, nó có dạng $4 - x_1^2 - x_2^2$, và tập không điểm của nó là đường tròn bán kính 2 trong @fig:krn-opening.

Một ánh xạ như $\varphi$, từ dữ liệu vào một không gian tích trong, được gọi là một **ánh xạ đặc trưng**, và không gian đó là không gian đặc trưng. Một phương pháp tuyến tính trong không gian đặc trưng là một phương pháp phi tuyến trong mặt phẳng. Cái giá phải trả là số chiều. Các đơn thức có bậc không quá 2 theo $p$ biến đã cho $(p + 1)(p + 2)/2$ tọa độ, và các đơn thức có bậc không quá $d$ cho $\binom{p + d}{d}$ tọa độ.

## Chỉ cần các tích trong

Bài toán đối ngẫu của máy vectơ hỗ trợ trong @prop:ldual-svm-dual chỉ dùng các điểm qua các tích trong $\langle x_k, x_l \rangle$ của chúng, và bộ phân loại của nó, $\sum_k \lambda_k y_k \langle x_k, x \rangle + \beta$, cũng vậy. Các thành phần chính của Chương 3 có thể tính từ ma trận Gram của các điểm đã quy tâm (@prop:eym-gram-trick). Chạy một trong hai phương pháp trên $\varphi(x_1), \dots, \varphi(x_n)$ thay cho các điểm, thì phương pháp chỉ cần các số
$$ k(x, y) = \langle \varphi(x), \varphi(y) \rangle . $$
Với ánh xạ @eq:krn-lift, số này là $k(x, y) = \langle x, y \rangle + \lVert x \rVert^2 \lVert y \rVert^2$, và chi phí tính nó xấp xỉ chi phí tính $\langle x, y \rangle$. Các tọa độ của $\varphi$ không bao giờ xuất hiện.

Việc dùng một hàm $k$ thay cho tích trong, để một phương pháp tuyến tính chạy trong một không gian đặc trưng mà không cần các tọa độ của nó, được gọi là **thủ thuật hạch**. Thủ thuật này cho phép không gian đặc trưng có số chiều cao hoặc vô hạn, miễn là $k$ rẻ. Hạch Gauss $\exp(-\lVert x - y \rVert^2 / (2 \sigma^2))$ của @sec:krn-kernels là một hàm như vậy. Không gian đặc trưng của nó có số chiều vô hạn, và máy vectơ hỗ trợ của nó không mắc lỗi nào trên các vành kiểm tra (@sec:krn-svm). @sec:krn-kernels và @sec:krn-rkhs tìm xem những hàm $k$ nào là tích trong của một ánh xạ đặc trưng, và @sec:krn-representer cho thấy một phương pháp trong một không gian vô hạn chiều vẫn chỉ cần hữu hạn con số.

::: check chk:krn-opening
1. Tìm $\varphi(x)$ với $x = (1, 2)$ và $y = (0, -1)$, và kiểm tra rằng $\langle \varphi(x), \varphi(y) \rangle = \langle x, y \rangle + \lVert x \rVert^2 \lVert y \rVert^2$.
2. Đường tròn nào trong mặt phẳng là tập không điểm của hàm tuyến tính $6 - z_3$ của $z = \varphi(x)$? Nó có tách được các vành mô phỏng không?
3. Có bao nhiêu đơn thức có bậc không quá 3 theo 10 biến?
:::
