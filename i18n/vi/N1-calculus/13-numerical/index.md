---
title: Phương pháp số
source: content/N1-calculus/13-numerical/index.md
source_hash: "cd44d3aa"
translator: agent
reviewed_by: ""
---

Phương trình $x^3 = x + 1$ có một nghiệm thực $p$, và không có công thức nào với căn bậc hai cho nghiệm này ở một dạng mà người ta dùng được. Tích phân $\int_1^2 dx/x$ bằng $\ln 2$, một số mà ta biết tên nhưng không biết các chữ số của nó. Trong cả hai trường hợp, máy tính cho ta các chữ số: $p = 1.324717957244746$ và $\ln 2 = 0.6931471805599453$. Chương này hỏi một chương trình tìm các chữ số đó như thế nào, và làm sao ta biết chúng đúng. @fig:num-digits so sánh ba phương pháp tìm $p$ theo số chữ số đúng sau mỗi bước.

::: figure fig:num-digits {fig=n1-newton-error-log width=0.8}
Số chữ số đúng $-\log_{10} \lvert x_n - p \rvert$ của ba phương pháp tìm nghiệm $p$ của $x^3 = x + 1$, trong `float64`. Phương pháp chia đôi trên $[1, 2]$ thu thêm khoảng $0.3$ chữ số ở mỗi bước, và không đều đặn. Phép lặp điểm bất động $x_{n+1} = \sqrt[3]{x_n + 1}$ thu thêm khoảng $0.72$ chữ số ở mỗi bước. Phương pháp Newton xuất phát từ $1.5$ nhân đôi số chữ số đúng ở mỗi bước và đạt 16 chữ số của `float64` sau 5 bước.
:::

Sau một mục về các số mà máy tính dùng, chương này chứng minh ba tốc độ trong hình. Phương pháp chia đôi thu thêm một chữ số nhị phân ở mỗi bước, một phép lặp điểm bất động thu thêm một số cố định chữ số, và phương pháp Newton nhân đôi số chữ số đúng ở gần một nghiệm đơn. Nửa sau chuyển sang tích phân: công thức hình thang và công thức Simpson, và ngoại suy Richardson, phương pháp kết hợp hai kết quả kém thành một kết quả tốt hơn nhiều. Mỗi phương pháp đi kèm một chặn đã được chứng minh, một chương trình Go ngắn và kết quả của nó.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích cách `float64` lưu một số và ý nghĩa của chặn $\lvert \operatorname{fl}(x) - x \rvert \le u \lvert x \rvert$;
- phân biệt hội tụ tuyến tính với hội tụ bậc hai, và đếm số bước mà một phương pháp cần để đạt một độ chính xác cho trước;
- chứng minh định lý ánh xạ co trên một khoảng, cùng các chặn sai số của nó;
- chứng minh rằng phương pháp Newton hội tụ bậc hai ở gần một nghiệm đơn, và nhận ra các trường hợp nó thất bại;
- chứng minh các chặn sai số của công thức hình thang và công thức Simpson, và chọn số đoạn con;
- cải thiện một kết quả bằng ngoại suy Richardson, và lập một bảng Romberg.

## Kiến thức cần có

Bạn cần phương pháp chia đôi (@alg:bisection) với số bước của nó (@eq:int-bisection-steps), định lý giá trị trung gian (@thm:intermediate-value) và điểm bất động (@def:int-fixed-point), tất cả từ Chương 6, cùng phép lặp Heron (@alg:cpl-heron) và chặn hình học (@prop:cpl-geometric-steps) từ Chương 3. Từ Chương 7 đến Chương 9, bạn cần đạo hàm (@def:derivative), định lý giá trị trung bình (@thm:mean-value) và định lý Taylor với phần dư Lagrange (@thm:taylor-lagrange). Từ Chương 10 và Chương 11, bạn cần tích phân Riemann (@def:riemann-integral), các tính chất của nó (@thm:integral-properties), định lý cơ bản của giải tích (@thm:ftc-first, @thm:ftc-second) và tích phân từng phần (@thm:integration-by-parts). Hàm $\ln$ chỉ xuất hiện trong giá trị chính xác của các tích phân thử; Chương 16 định nghĩa hàm này.
