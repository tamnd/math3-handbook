---
title: "Tóm tắt"
source: content/C1-numerical-analysis/10-one-step-methods/summary.md
source_hash: "fc66e451"
translator: agent
reviewed_by: ""
---

- *Bài toán.* Một bài toán giá trị ban đầu $y' = f(t, y)$, $y(t_0) = y_0$ trong $\mathbb{R}^{n}$ với $f$ Lipschitz có đúng một nghiệm, và các hiệu tăng không nhanh hơn $e^{L t}$ (@eq:osm-growth). Một phương trình cấp cao trở thành một hệ cấp một.
- *Phương pháp một bước.* Một phương pháp một bước có dạng $y_{n + 1} = y_n + h \Phi(t_n, y_n; h)$ (@def:osm-one-step). Sai số chặt cụt địa phương của nó là sai số của một bước đi từ nghiệm (@def:osm-local-error), và phương pháp có bậc $p$ nếu sai số này là $O(h^{p + 1})$ (@def:osm-order). Tính nhất quán, $\Phi(t, y; 0) = f(t, y)$, cho bậc ít nhất là 1 (@prop:osm-consistent-order-one).
- *Hội tụ.* Theo bổ đề Gronwall rời rạc (@lem:osm-discrete-gronwall), một phương pháp bậc $p$ với $\Phi$ Lipschitz có sai số toàn cục không quá $(C h^{p}/\Lambda)(e^{\Lambda (t_n - t_0)} - 1)$ (@thm:osm-convergence). Cận này thường bi quan. Sai số làm tròn thêm vào một số hạng cỡ $u/h$, chỉ đáng kể với các bước rất nhỏ hoặc độ chính xác thấp.
- *Phương pháp Taylor.* Phương pháp Taylor bậc $p$ dùng các đạo hàm $f^{[k]}$ của $f$ dọc theo nghiệm và có bậc $p$ (@prop:osm-taylor-order). Vi phân tự động làm cho nó trở nên thực dụng.
- *Phương pháp Runge-Kutta.* Một phương pháp Runge-Kutta được cho bởi bảng Butcher của nó (@def:osm-runge-kutta). Nó có bậc 1, 2, 3 hoặc 4 khi 1, 2, 4 hoặc 8 điều kiện đa thức được thỏa (@thm:osm-order-conditions), mỗi điều kiện ứng với một cây có gốc. Phương pháp cổ điển có bậc 4 với 4 nấc (@thm:osm-rk4-order). Một phương pháp hiện có bậc không quá số nấc của nó, và bậc 5 cần 6 nấc (@prop:osm-butcher-barrier).
- *Điều khiển cỡ bước.* Một cặp nhúng ước lượng sai số địa phương của kết quả bậc thấp hơn mà không tốn thêm (@thm:osm-embedded-estimate). Cặp Dormand-Prince 5(4) với công thức bước @eq:osm-step-formula đi theo quỹ đạo Arenstorf với các bước thay đổi theo một thừa số lớn hơn 200. Dung sai chặn sai số địa phương, không chặn sai số toàn cục.
- *Phương pháp ẩn.* Phương pháp Euler ẩn và phương pháp hình thang có bậc 1 và 2 (@thm:osm-trapezoid-order). Có thể giải các phương trình của chúng bằng phép lặp điểm bất động khi $hL < 1$ (@prop:osm-implicit-solvable), và bằng phương pháp Newton mà không cần giới hạn này. Trên một bài toán cứng, chúng cho phép các bước vượt xa giới hạn ổn định của các phương pháp hiện.
- *Thời gian dài.* Trên bộ dao động, phương pháp Euler tăng năng lượng theo hàm mũ và RK4 làm mất năng lượng tuyến tính theo thời gian. Phương pháp hình thang giữ năng lượng chính xác, và phương pháp Euler symplectic giữ một năng lượng lân cận, nên sai số năng lượng của nó luôn bị chặn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $h$ | cỡ bước của một phương pháp một bước | @sec:osm-one-step |
| $\Phi(t, y; h)$ | hàm số gia của một phương pháp một bước | @sec:osm-one-step |
| $\tau_{n + 1}$ | sai số chặt cụt địa phương của một phương pháp một bước tại bước $n + 1$ | @sec:osm-one-step |
