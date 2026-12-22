---
title: "Tóm tắt"
source: content/N4-ordinary-differential-equations/08-sturm-liouville/summary.md
source_hash: "e8ddec07"
translator: agent
reviewed_by: ""
---

- Một bài toán Sturm-Liouville là phương trình $-(p y')' + q y = \lambda w y$ với một điều kiện tách tại mỗi đầu mút, cho bởi các góc $\alpha$ và $\beta$ (@def:strm-problem). Nó là chính quy khi khoảng bị chặn, $p$ thuộc lớp $C^1$, $q$ và $w$ liên tục, và $p, w > 0$ trên khoảng đóng (@def:strm-regular). Mọi phương trình tuyến tính cấp hai đều có thể đưa về dạng này, và sợi dây của @ex:strm-euler có các mode tường minh @eq:strm-euler.
- Đồng nhất thức Lagrange @eq:strm-lagrange và dạng tích phân @eq:strm-green của nó làm cho $L$ đối xứng dưới các điều kiện tách (@prop:strm-lagrange). Vì thế các trị riêng là thực, các hàm riêng ứng với các trị riêng khác nhau trực giao theo tích trong có trọng @eq:strm-weighted (@thm:strm-real-orthogonal), và mỗi trị riêng là đơn (@prop:strm-simple).
- Định lý so sánh Sturm nói rằng một nghiệm của phương trình có hệ số lớn hơn có một không điểm nằm giữa hai không điểm liên tiếp của một nghiệm của phương trình kia (@thm:strm-comparison). Các không điểm của hai nghiệm độc lập của cùng một phương trình xen kẽ nhau (@thm:strm-separation). Với $u'' + Q u = 0$, các cận $m \le Q \le M$ cho các cận của khoảng cách giữa các không điểm (@ex:strm-spacing), và phương trình Euler quyết định khi nào một phương trình là dao động (@def:strm-oscillatory, @ex:strm-kneser).
- Góc Prüfer $\theta$ của @eq:strm-polar là nghiệm của phương trình cấp một @eq:strm-pruefer (@def:strm-pruefer). Góc đi qua mỗi bội của $\pi$ theo chiều đi lên, tại các không điểm của $y$, và nó tăng thực sự theo $\lambda$ (@lem:strm-angle-comparison, @prop:strm-pruefer-monotone). Các trị riêng là các nghiệm của @eq:strm-eigen-angle, và phương pháp bắn trên góc với phép chia đôi tìm ra chúng (@alg:strm-pruefer-shoot).
- Một bài toán chính quy có các trị riêng $\lambda_1 < \lambda_2 < \cdots \to \infty$, và hàm riêng thứ $k$ có đúng $k - 1$ không điểm trong $(a, b)$ (@thm:strm-oscillation). Các trị riêng tăng như $(k\pi/\ell)^2$ với $\ell = \int_a^b \sqrt{w / p} \, dt$ (@eq:strm-weyl, @fig:strm-weyl).
- Sau một phép dịch $q$, nghịch đảo của $L$ là toán tử tích phân đối xứng compact @eq:strm-green-operator với các trị riêng $1 / \lambda_k$ (@prop:strm-green-compact). Các hàm riêng đã chuẩn hóa là đầy đủ: mỗi $f$ thuộc lớp $C^2$ thỏa các điều kiện có một khai triển hội tụ đều, và mỗi $f$ liên tục có một khai triển hội tụ theo nghĩa trung bình, với đẳng thức Parseval (@thm:strm-expansion).
- Với các điều kiện Dirichlet, trị riêng thứ nhất là giá trị nhỏ nhất của thương Rayleigh @eq:strm-rayleigh trên các hàm chấp nhận được, và với các hàm trực giao với $k - 1$ hàm riêng đầu tiên, $\int y \, L y \ge \lambda_k \| y \|_w^2$ (@thm:strm-rayleigh). Mỗi hàm thử cho một cận trên, và việc so sánh các hệ số cho các cận dưới. Nguyên lý min-max @eq:strm-minmax đặc trưng $\lambda_k$ mà không cần đến các hàm riêng.
