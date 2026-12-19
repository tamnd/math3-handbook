---
title: Ghi chú
source: content/N4-ordinary-differential-equations/04-dependence/notes.md
source_hash: "6c602ff9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1919 Thomas Grönwall công bố một ghi chú ngắn về đạo hàm của các nghiệm của một hệ theo một tham số [@gronwall1919]. Để chứng minh rằng đạo hàm tồn tại và là nghiệm của phương trình biến phân, ông chặn thương sai phân bằng một bổ đề cho một hàm $z$ với $0 \le z \le \int (Mz + A)$. Bổ đề này là dạng đầu tiên của bất đẳng thức ngày nay mang tên ông, và @exr:dep-gronwall-paper suy ra nó từ @cor:dep-gronwall-affine.

Năm 1838 Joseph Liouville viết một ghi chú về phép biến thiên các hằng số tùy ý [@liouville1838]. Với một phương trình cấp $n$, đã giải ra theo đạo hàm cấp cao nhất, ông nghiên cứu định thức của các đạo hàm của $x, x', \dots, x^{(n-1)}$ theo các giá trị ban đầu. Ông chứng minh rằng đạo hàm lôgarit của nó là đạo hàm riêng của vế phải theo $x^{(n-1)}$. Đạo hàm riêng này là vết của ma trận của phương trình biến phân, nên kết quả của ông là @thm:dep-liouville cho hệ mà phương trình đó sinh ra.

Năm 1895 Carl Runge mở rộng công thức trung điểm và công thức hình thang của phép cầu phương sang các phương trình vi phân, với các hệ số góc lấy tại các điểm bên trong bước [@runge1895]. Năm 1901 Wilhelm Kutta tìm ra các điều kiện cho các phương pháp có nhiều hệ số góc trong một bước tới cấp $4$, và ông đưa ra phương pháp cổ điển của @prop:dep-rk4-order [@kutta1901]. Năm 1980 John Dormand và Peter Prince đưa ra một họ các cặp nhúng, với một phương pháp cấp $5$ cho bước và một phương pháp cấp $4$ cho ước lượng sai số [@dormand1980].

Năm 1963 Edward Lorenz nghiên cứu một hệ ba phương trình mà ông nhận được từ một mô hình đối lưu trong một lớp chất lưu được đun nóng từ bên dưới [@lorenz1963]. Ông tích phân số hệ này với $\sigma = 10$, $\rho = 28$ và $\beta = 8/3$, các giá trị của @eq:dep-lorenz. Ông thấy rằng các nghiệm của nó không tuần hoàn và các khác biệt nhỏ ở trạng thái ban đầu tăng lên cho tới khi hai nghiệm không còn liên quan gì tới nhau.

## Đi tiếp từ đây

Chương 5 nghiên cứu các hệ tuyến tính hệ số biến thiên, bao gồm mọi phương trình biến phân của chương này. Các ma trận cơ bản của nó thỏa @lem:dep-det, và với phương trình cấp hai điều này cho công thức Abel của @exr:dep-abel. Chương 9 dùng @thm:dep-differentiable để so sánh một hệ phi tuyến gần một điểm cân bằng với hệ tuyến tính hóa của nó, chính là phương trình biến phân dọc theo nghiệm hằng. Chương 10 quay lại với các hệ Hamilton của @eq:dep-hamilton-form, những hệ bảo toàn năng lượng của chúng. Nó chứng minh rằng một cực tiểu chặt của năng lượng là ổn định nhưng không hút, phù hợp với sự bảo toàn diện tích của @prop:dep-volume. Chương 11 vẽ chân dung pha của các hệ trong mặt phẳng, nơi độ phân kỳ xuất hiện trở lại trong tiêu chuẩn Bendixson và Dulac loại trừ các quỹ đạo tuần hoàn.

Hệ Lorenz của @sec:dep-sensitive xuất hiện trở lại trong tập về hệ động lực. Tập đó nghiên cứu các tập hút nghiệm và đo sự tăng của sai số bằng các số mũ Lyapunov, và sự phụ thuộc nhạy cảm trở thành một phần của một định nghĩa về hỗn loạn. Tập về các phương pháp số xử lý đầy đủ các phương pháp của @sec:dep-one-step và @sec:dep-step-control.

## Sách khác

[@teschl2012, Chapter 2] chứng minh bất đẳng thức Grönwall và sự phụ thuộc vào giá trị ban đầu và tham số, và [@teschl2012, Chapter 3] chứng minh công thức Liouville cho hệ tuyến tính. [@hirsch2013, Chapter 7] chứng minh sự phụ thuộc liên tục bằng bất đẳng thức Grönwall và phương trình biến phân, và [@hirsch2013, Chapter 14] xử lý hệ Lorenz. [@hairer1993, Chapter I] trình bày sự phụ thuộc vào giá trị ban đầu, và [@hairer1993, Chapter II] trình bày lý thuyết của các phương pháp Runge-Kutta, các điều kiện cấp của chúng, chứng minh hội tụ của @thm:dep-global-error và việc điều khiển cỡ bước.

Trong Mathlib chặn của bất đẳng thức Grönwall là `gronwallBound`, và `norm_le_gronwallBound_of_norm_deriv_right_le` chứng minh nó cho một hàm có một chặn trên đạo hàm, như @exr:dep-lean dùng. Định lý `dist_le_of_trajectories_ODE` chặn khoảng cách giữa hai nghiệm của cùng một phương trình, đó là @eq:dep-two-starts, và `discrete_gronwall` là dạng rời rạc [@mathlib2026].
