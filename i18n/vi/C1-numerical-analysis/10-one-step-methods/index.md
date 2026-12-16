---
title: "Phương pháp một bước cho phương trình vi phân thường: Euler và Runge-Kutta"
source: content/C1-numerical-analysis/10-one-step-methods/index.md
source_hash: "52e88955"
translator: agent
reviewed_by: ""
---

Giải $y' = y$, $y(0) = 1$ đến $t = 1$ bằng ba phương pháp và nhiều cỡ bước, rồi so sánh với $e$. @fig:osm-opening cho thấy các sai số. Phương pháp Euler thu thêm một chữ số khi bước giảm 10 lần. Phương pháp Heun thu thêm hai chữ số, và phương pháp Runge-Kutta cổ điển thu thêm bốn. Với 1,024 bước, phương pháp Euler có sai số $1.3 \cdot 10^{-3}$, và phương pháp Runge-Kutta có sai số $2 \cdot 10^{-14}$, gần mức làm tròn. Mỗi bước Runge-Kutta tốn bốn lần tính vế phải, còn một bước Euler tốn một lần, nên sự khác biệt không nằm ở chi phí. Nó nằm ở bậc của phương pháp, chủ đề của chương này.

::: figure fig:osm-opening {fig=c1-osm-opening width=0.8}
Sai số tại $t = 1$ của $y' = y$, $y(0) = 1$ theo bước $h = 2^{-1}, \dots, 2^{-12}$, trên các thang lôgarit: phương pháp Euler, phương pháp Heun và phương pháp Runge-Kutta cổ điển (RK4). Các đường có hệ số góc 1, 2 và 4. Với $h = 2^{-10}$, các sai số là $1.3 \cdot 10^{-3}$, $4.3 \cdot 10^{-7}$ và $2.0 \cdot 10^{-14}$.
:::

N1 đã giới thiệu phương pháp Euler và phương pháp Heun, và chứng minh rằng sai số của phương pháp Euler không vượt quá một hằng số nhân với $h$. Ở đây ta đặt các phương pháp này vào một khung chung. Một phương pháp một bước tính giá trị tiếp theo chỉ từ giá trị hiện tại. Ta định nghĩa sai số địa phương và bậc của nó, và chứng minh một lần cho mọi phương pháp rằng một phương pháp bậc $p$ có sai số toàn cục cỡ $h^{p}$. Sau đó ta dựng các phương pháp bậc cao: các phương pháp Taylor, vốn lấy đạo hàm của $f$, và các phương pháp Runge-Kutta, vốn tính $f$ tại nhiều điểm trong mỗi bước. Một cặp phương pháp Runge-Kutta tự ước lượng sai số của nó, và điều này cho phép chương trình tự chọn bước. Các phương pháp ẩn giải một phương trình ở mỗi bước; chúng mở đầu cho việc nghiên cứu các bài toán cứng ở Chương 12. Chương kết thúc với dáng điệu trên những khoảng thời gian dài, ở đó bậc không nói lên toàn bộ câu chuyện.

Các chương trình nằm trong `examples/C1/ode/`, và các chương trình vẽ hình nằm trong `figs/C1/`. Chương 11 tiếp tục với các phương pháp đa bước, vốn dùng nhiều giá trị trước đó.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một bài toán giá trị ban đầu cấp bất kỳ thành một hệ cấp một trong $\mathbb{R}^{n}$;
- tính sai số chặt cụt địa phương của một phương pháp một bước, và chứng minh rằng một phương pháp bậc $p$ với hàm số gia Lipschitz có sai số toàn cục $O(h^{p})$;
- ước lượng bước mà từ đó sai số làm tròn bắt đầu chiếm ưu thế;
- viết ra các phương pháp Taylor, đọc và dùng một bảng Butcher;
- lập các điều kiện bậc của phương pháp Runge-Kutta đến bậc 3, và kiểm tra rằng phương pháp cổ điển có bậc 4;
- ước lượng sai số địa phương bằng một cặp nhúng và điều khiển cỡ bước;
- thực hiện một bước của phương pháp Euler ẩn hoặc phương pháp hình thang bằng phương pháp Newton, và giải thích vì sao điều đó có ích cho một bài toán cứng;
- so sánh dáng điệu năng lượng của các phương pháp Euler, Runge-Kutta, hình thang và Euler symplectic trên những khoảng thời gian dài.

## Kiến thức cần có

Từ N1, bạn cần [[initial-value-problem|bài toán giá trị ban đầu]] (@eq:ode-ivp), [[lipschitz-condition|điều kiện Lipschitz]] (@def:lipschitz), định lý Picard và Lindelöf (@thm:picard-lindelof) và bất đẳng thức Grönwall (@thm:gronwall). Bạn cũng cần [[euler-method|phương pháp Euler]] cùng với cận sai số của nó (@prop:euler-method-error) và phương pháp Heun (@alg:heun-method), định lý Taylor (@thm:taylor-lagrange), [[trapezoidal-rule|công thức hình thang]] và [[contraction|ánh xạ co]]. Từ N2, bạn cần một [[norm|chuẩn]] trên $\mathbb{R}^{n}$ và [[jacobian-matrix|ma trận Jacobi]]. Từ tập này, bạn cần [[unit-roundoff|đơn vị làm tròn]] của Chương 1, [[newton-method-systems|phương pháp Newton cho hệ]] (@def:nle-newton-system) và ánh xạ co trong $\mathbb{R}^{n}$ (@prop:nle-contraction-rn) từ Chương 2, và phép khử Gauss từ Chương 7.
