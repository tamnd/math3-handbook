---
title: Tóm tắt
source: content/N1-calculus/13-numerical/summary.md
source_hash: "2065b9e2"
translator: agent
reviewed_by: ""
---

- Một số dấu phẩy động có một số cố định chữ số nhị phân và một số mũ (@def:num-float). Làm tròn tới số gần nhất có sai số tương đối không quá đơn vị làm tròn $u = 2^{-53}$ (@prop:num-rounding), nhưng hiệu của hai số gần nhau làm mất chữ số.
- Phương pháp chia đôi tìm một nghiệm với chặn $(b - a)/2^{n+1}$ sau $n$ bước (@prop:bisection-rate). Với sai số làm tròn $\eta$ trong các giá trị của $f$ và $\lvert f' \rvert \ge \mu$, độ chính xác đạt được là $\eta/\mu$ (@prop:num-bisection-rounding).
- Hội tụ bậc $q$ nghĩa là $\lvert e_{n+1} \rvert \le C \lvert e_n \rvert^q$ (@def:order-of-convergence). Hội tụ tuyến tính thêm một số cố định chữ số sau mỗi bước; hội tụ bậc hai nhân đôi số chữ số.
- Một ánh xạ co của một khoảng đóng có đúng một điểm bất động, và phép lặp hội tụ về điểm đó từ mọi điểm xuất phát, với các chặn sai số tiên nghiệm và hậu nghiệm (@thm:contraction-fixed-point). Một chặn $\lvert g' \rvert \le L < 1$ cho một ánh xạ co (@prop:num-derivative-contraction).
- Phương pháp Newton $x_{n+1} = x_n - f(x_n)/f'(x_n)$ (@def:newton-iteration) hội tụ bậc hai gần một nghiệm đơn, với $\lvert e_{n+1} \rvert \le K e_n^2$ (@thm:newton-quadratic). Ở xa nghiệm, nó có thể lặp vòng hoặc chạy ra xa, và tại một nghiệm kép nó chỉ hội tụ tuyến tính.
- Công thức hình thang có chặn sai số $(b - a) h^2 M_2/12$ (@thm:trapezoidal-error), và công thức Simpson, đúng với các đa thức bậc ba, có chặn $(b - a) h^4 M_4/180$ (@thm:simpson-error).
- Sai số của công thức hình thang là $\tfrac{h^2}{12}(f'(b) - f'(a)) + O(h^4)$ (@prop:num-trapezoid-expansion). Ngoại suy Richardson loại bỏ số hạng này; lặp lại, nó cho phương pháp Romberg (@alg:romberg).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{fl}(x)$ | số dấu phẩy động gần $x$ nhất | @sec:num-floating |
| $T_n(f)$ | công thức hình thang với $n$ đoạn con | @sec:num-quadrature |
| $S_n(f)$ | công thức Simpson với $n$ đoạn con, $n$ chẵn | @sec:num-quadrature |
| $R(k, j)$ | phần tử ở dòng $k$ và cột $j$ của bảng Romberg | @sec:num-richardson |
