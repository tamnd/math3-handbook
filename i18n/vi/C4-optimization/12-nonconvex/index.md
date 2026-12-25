---
title: "Tối ưu không lồi: điều gì có thể được bảo đảm"
source: content/C4-optimization/12-nonconvex/index.md
source_hash: "d4ff2cd3"
translator: agent
reviewed_by: ""
---

Cho $f(x, y) = \frac12 x^2 - \frac12 y^2 + \frac14 y^4$. Gradient $(x, y^3 - y)$ của nó triệt tiêu tại ba điểm: gốc tọa độ, nơi $f$ đi lên theo $x$ và đi xuống theo $y$, và hai điểm cực tiểu toàn cục $(0, \pm 1)$, với giá trị $-\frac14$. Khởi động phương pháp hạ gradient tại $(1, 0)$, và nó hội tụ về gốc tọa độ, vốn không phải là một cực tiểu. Khởi động nó tại $(1, 10^{-6})$, và nó đi qua gần gốc tọa độ, ở lại đó khoảng một trăm bước, rồi rời đi về phía $(0, 1)$. Khởi động nó tại một điểm ngẫu nhiên của $[-1, 1]^2$, và nó kết thúc tại một điểm cực tiểu với xác suất $1$. @fig:ncvx-opening cho thấy các đường đi.

::: figure fig:ncvx-opening {fig=c4-ncvx-opening width=1}
Phương pháp hạ gradient với bước $\frac18$ trên $f(x, y) = \frac12 x^2 - \frac12 y^2 + \frac14 y^4$ từ mười hai điểm xuất phát ngẫu nhiên trong $[-1, 1]^2$, với hạt giống $12$. Các đường mảnh là các đường mức của $f$ tại $-0.2$, $-0.1$, $0$, $0.25$ và $0.6$. Đường mức $0$ đi qua điểm yên ngựa ngặt tại gốc tọa độ. Mỗi đường đi kết thúc tại điểm cực tiểu $(0, 1)$ hoặc $(0, -1)$ ở cùng phía với điểm xuất phát của nó, và các đường đi xuất phát gần đường thẳng $y = 0$ đi qua gần điểm yên ngựa trước.
:::

Hàm này không lồi, và không điều gì trong các Chương 6 đến 10 áp dụng được cho nó ở dạng hiện có. Phần lớn các bài toán của thống kê, xử lý tín hiệu và học máy thuộc loại này. Chương này hỏi những gì vẫn còn chứng minh được. Một số bảo đảm còn nguyên vẹn: phương pháp hạ gradient tìm được một điểm có gradient nhỏ với tốc độ của Chương 6, và dưới một bất đẳng thức, yếu hơn tính lồi mạnh, nó hội tụ tuyến tính tới một điểm cực tiểu toàn cục. Một số còn lại ở dạng yếu hơn: từ một điểm xuất phát ngẫu nhiên, phương pháp hạ gradient tránh được các điểm yên ngựa ngặt, và một phiên bản có nhiễu loạn thoát khỏi chúng trong một thời gian bị chặn. Và một số mất hẳn: quyết định một điểm có phải là điểm cực tiểu địa phương hay không là NP-khó, và việc tìm một cực tiểu toàn cục của một hàm Lipschitz theo $n$ biến cần một số lần tính giá trị tăng theo hàm mũ của $n$.

@sec:ncvx-stationary và @sec:ncvx-pl đưa ra các tốc độ, @sec:ncvx-saddles và @sec:ncvx-escape xét các điểm yên ngựa, @sec:ncvx-hard đưa ra các cận dưới và hai phương pháp toàn cục, và @sec:ncvx-benign xét các bài toán lành tính. Các chương trình nằm trong `examples/C4/nonconvex/`.

## Mục tiêu

Sau chương này bạn có thể:

- tìm và phân loại các điểm tới hạn của một hàm, và phân biệt một điểm yên ngựa ngặt với một điểm dừng bậc hai;
- chặn số bước mà phương pháp hạ gradient cần để đạt một điểm ε-dừng, và giải thích vì sao cận này không thể cải thiện;
- kiểm tra bất đẳng thức Polyak-Łojasiewicz, và chứng minh tốc độ tuyến tính của phương pháp hạ gradient và sự hội tụ của các điểm lặp của nó dưới bất đẳng thức này;
- theo dõi phương pháp hạ gradient gần một điểm yên ngựa, tìm đa tạp ổn định, và ước lượng thời gian thoát;
- phát biểu những gì các điểm xuất phát ngẫu nhiên và các nhiễu loạn bảo đảm, và vì sao phương pháp Newton cần các cải biên của Chương 8;
- giải thích vì sao tính cực tiểu địa phương khó quyết định, chạy thuật toán Piyavskii và nhánh và cận bằng tay, và đếm số lần tính giá trị của một phương pháp toàn cục;
- chứng minh rằng thương Rayleigh trên mặt cầu không có cực đại địa phương xấu, và nhận ra phương pháp lũy thừa là phương pháp tăng gradient.

## Kiến thức cần có

Bạn cần các hàm L-trơn và lồi mạnh với @eq:cvxf-sufficient-decrease và @eq:cvxf-pl từ Chương 2, các điều kiện bậc hai của Chương 3 (@prop:kkt-second-order-unconstrained), và các tốc độ của Chương 6 (@thm:gdes-nonconvex-rate, @thm:gdes-strong-rate). @sec:ncvx-escape dùng phương pháp Newton từ Chương 8, và @sec:ncvx-hard dùng phương pháp đơn hình của Chương 5. Từ A1 bạn cần thương Rayleigh (@thm:rayleigh) và phân tích giá trị kỳ dị. Định lý đa tạp ổn định của N4 và N10 được trích dẫn, không được dùng trong một chứng minh.
