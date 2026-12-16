---
title: Đạo hàm số và cầu phương
source: content/C1-numerical-analysis/06-quadrature/index.md
source_hash: "ad279bec"
translator: agent
reviewed_by: ""
---

Đạo hàm là một giới hạn và tích phân là một giới hạn, còn máy tính chỉ có thể tính giá trị một hàm tại hữu hạn điểm. Chương này biến hai giới hạn đó thành các công thức hữu hạn và hỏi chúng chính xác đến mức nào. @fig:qdr-opening cho thấy điều bất ngờ đầu tiên. Sai phân tiến $(f(x + h) - f(x))/h$ tiến đến $f'(x)$ khi $h$ giảm, nhưng chỉ đến $h \approx 10^{-8}$. Dưới mức đó, sai số lại tăng, vì hai giá trị gần nhau của $f$ bị trừ cho nhau và các sai số làm tròn của Chương 1 bị chia cho $h$.

::: figure fig:qdr-opening {fig=c1-qdr-opening width=0.95}
Sai số của ba xấp xỉ đạo hàm của $e^{x}$ tại $x = 1$, theo bước $h$, trong độ chính xác kép. Sai phân tiến (màu đen) tốt nhất gần $h = 10^{-8}$, với sai số gần $10^{-8}$. Sai phân trung tâm (nét đứt) tốt nhất gần $h = 10^{-5}$, với sai số gần $10^{-10}$. Với $h$ nhỏ hơn, cả hai sai số tăng như $u/h$. Bước phức (màu nhấn) không có phép trừ: sai số của nó giảm như $h^{2}$ cho đến khi đạt mức làm tròn, và nó giữ nguyên ở đó. Các sai số đúng bằng 0 được vẽ tại $10^{-16}$.
:::

Phép lấy tích phân ổn định hơn: một tổng có trọng số của các giá trị không có phép trừ các số gần nhau khi các trọng số dương. Ở đây, câu hỏi là đặt các điểm thế nào và chọn các trọng số ra sao. Các điểm cách đều cho các công thức Newton-Cotes, chúng thất bại với bậc cao giống như các đa thức nội suy trên điểm cách đều của Chương 3. Các điểm tự do cho cầu phương Gauss, và các điểm Chebyshev cho cầu phương Clenshaw-Curtis. Các phương pháp thích nghi dùng các giá trị ở nơi hàm dưới dấu tích phân cần đến chúng.

Các chương trình nằm trong `examples/C1/quad/`, và mỗi hình được vẽ bởi một chương trình trong `figs/C1/` có kiểm tra các con số của hình.

## Mục tiêu

Học xong chương này, bạn có thể:

- dẫn ra các công thức sai phân hữu hạn, chọn bước, và dùng bước phức;
- tìm các trọng số và bậc chính xác của một công thức nội suy, và giải thích vì sao các công thức Newton-Cotes bậc cao không ổn định;
- viết sai số của một công thức bằng nhân Peano của nó, và có được các hằng số chính xác của công thức hình thang và công thức Simpson;
- chứng minh công thức Euler-Maclaurin và dùng nó để giải thích phương pháp Romberg và công thức hình thang cho các hàm tuần hoàn;
- dựng các công thức Gauss, chứng minh tính chính xác, tính dương, công thức sai số và sự hội tụ của chúng, và tính chúng từ ma trận Jacobi;
- tính các công thức Clenshaw-Curtis bằng FFT và so sánh chúng với các công thức Gauss;
- viết một chương trình Simpson thích nghi, và nhận ra các tích phân làm nó thất bại.

## Kiến thức cần có

Từ N1, bạn cần [[trapezoidal-rule|công thức hình thang]] và [[simpson-rule|công thức Simpson]] cùng các sai số của chúng (@thm:trapezoidal-error, @thm:simpson-error), [[richardson-extrapolation|ngoại suy Richardson]] và [[romberg-method|phương pháp Romberg]] (@alg:romberg), và định lý Taylor với [[taylor-remainder|phần dư]] (@thm:taylor-lagrange). Chương 1 cho [[unit-roundoff|đơn vị làm tròn]] $u$ (@def:flp-unit-roundoff) và [[catastrophic-cancellation|sự triệt tiêu]]. Chương 3 cho sai số của phép nội suy (@thm:itp-error) và [[hermite-interpolation|nội suy Hermite]] (@thm:itp-hermite). Chương 4 cho [[orthogonal-polynomial|các đa thức trực giao]] (@def:bap-orthogonal-polynomials), [[three-term-recurrence|hệ thức truy hồi ba số hạng]] của chúng (@thm:bap-three-term) và các hệ số Chebyshev (@eq:bap-coeff-sum). Chương 5 cho [[discrete-cosine-transform|biến đổi côsin rời rạc]] (@def:tgi-dct) và công thức hình thang cho các hàm tuần hoàn (@prop:tgi-trapezoid-periodic).
