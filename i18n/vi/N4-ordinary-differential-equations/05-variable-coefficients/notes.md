---
title: Ghi chú
source: content/N4-ordinary-differential-equations/05-variable-coefficients/notes.md
source_hash: "c97296fa"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hoëné Wroński dùng các định thức lập từ một họ hàm trong cuốn sách năm 1812 của ông, viết để phản bác lý thuyết hàm giải tích của Lagrange. Lịch sử định thức của Thomas Muir mô tả chúng: các hàng của chúng là các sai phân liên tiếp của các hàm, và ở một chỗ các vi phân thay cho các sai phân [@muir1906]. Định thức của @def:lvar-wronskian, với các đạo hàm trong các hàng, ngày nay mang tên Wroński.

Niels Henrik Abel tìm ra công thức @eq:lvar-abel-two năm 1827 trong một bài báo về tích phân xác định [@abel1827]. Với hai nghiệm $y_1$, $y_2$ của $y'' + p y' + q y = 0$, ông khử $q$ rồi lấy tích phân, thu được $y_1 y_2' - y_2 y_1' = C e^{-\int p}$, chính là lập luận của @exr:lvar-abel-direct. Ông dùng đồng nhất thức này để tìm các hệ thức giữa những tích phân xác định là nghiệm của các phương trình như vậy. Joseph Liouville chứng minh dạng cho các phương trình cấp $n$ năm 1838 [@liouville1838].

Émile Mathieu gặp phương trình @eq:lvar-mathieu năm 1868, khi ông nghiên cứu dao động của một màng có biên elip [@mathieu1868]. Trong tọa độ elip, phương trình sóng tách biến được, và thừa số góc $P$ thỏa mãn $P'' + (R - 2h^2 \cos 2\alpha) P = 0$, chính là @eq:lvar-mathieu với các tên khác cho các hằng số.

George William Hill nghiên cứu chuyển động của cận điểm của mặt trăng, điểm trên quỹ đạo của nó gần trái đất nhất. Công trình của ông được in riêng năm 1877 và in lại trên Acta Mathematica năm 1886 [@hill1886]. Ông đưa bài toán về một phương trình tuyến tính cấp hai có hệ số là một chuỗi côsin theo thời gian. Ông viết nghiệm dưới dạng một chuỗi các hàm mũ, như trong @exr:lvar-hill-paper, và thu được vô hạn phương trình tuyến tính cho các hệ số. Định thức của chúng có cấp vô hạn, và Hill chứng minh rằng điều kiện cho số mũ $c$ có dạng $\sin^2 \frac{\pi c}{2} = \nabla(0) \sin^2 \frac{\pi \sqrt{\theta_0}}{2}$, trong đó $\nabla(0)$ là giá trị của định thức này tại $c = 0$ và $\theta_0$ là số hạng hằng của hệ số. Ông phát biểu tiêu chuẩn để $c$ là số thực, điều quyết định nghiệm có bị chặn hay không, chính là nội dung của @thm:lvar-hill.

Gaston Floquet xét năm 1883 một phương trình tuyến tính cấp bất kỳ có các hệ số cùng một chu kỳ [@floquet1883]. Ông lập phương trình bậc $n$ cho các nhân tử của phép thế mà một chu kỳ tác động lên một hệ nghiệm cơ bản, và chứng minh rằng với mỗi nghiệm $s$ có một nghiệm với $f(t + T) = s f(t)$. Với các nghiệm bội, các đa thức theo $t$ xuất hiện, như trong @exr:lvar-floquet-paper. Phương pháp của ông tiếp nối công trình của Fuchs về phương trình tuyến tính.

## Đi tiếp từ đây

Chương 6 tìm nghiệm của các phương trình có hệ số giải tích dưới dạng chuỗi lũy thừa. Các hàm Airy của @fig:lvar-basis và các đa thức Legendre của @ex:lvar-legendre xuất hiện từ đó, và phương trình Euler-Cauchy @eq:lvar-euler-cauchy là mô hình cho một điểm kỳ dị chính quy. Chương 7 dùng hàm Green @eq:lvar-green với các điều kiện biên tại hai đầu thay cho các điều kiện ban đầu. Chương 8 chứng minh định lý so sánh Sturm, cho tính xen kẽ của các không điểm trong @sec:lvar-second-order và các không điểm của các nghiệm dao động trong @exr:lvar-euler-cauchy-solve, và chứng minh của nó dùng định thức Wronski.

Chương 9 tuyến tính hóa một hệ phi tuyến dọc theo một nghiệm. Dọc theo một điểm cân bằng, hệ tuyến tính có hệ số hằng, nhưng dọc theo một quỹ đạo tuần hoàn nó là một hệ tuần hoàn như trong @sec:lvar-floquet. Khi đó luôn có một nhân tử bằng $1$, đến từ phép dịch dọc theo quỹ đạo, và các nhân tử còn lại quyết định tính ổn định của quỹ đạo. Chương 12 và tập về hệ động lực dùng điều này cho các chu trình giới hạn. Các biểu đồ ổn định của phương trình Hill trở lại trong tập về vật lý toán, nơi các hàm Mathieu mô tả sóng trong các miền elip và trong các môi trường tuần hoàn.

## Sách khác

[@teschl2012, Chapter 3] trình bày các hệ tuyến tính hệ số biến thiên, ma trận nghiệm chính, công thức Liouville và lý thuyết Floquet, với phương trình Hill là ví dụ chính. [@hirsch2013, Chapter 7] gặp một hệ tuyến tính hệ số biến thiên dưới dạng phương trình biến phân dọc theo một nghiệm của một hệ phi tuyến.

Trong Mathlib, định thức Wronski của hai hàm chưa được định nghĩa, nhưng nó là định thức `Matrix.det` của một ma trận $2 \times 2$, và `Matrix.det_fin_two_of` khai triển nó, như @exr:lvar-lean sử dụng. Hàm mũ của ma trận là `NormedSpace.exp`, và `Matrix.exp_add_of_commute` cho $e^{A + B} = e^A e^B$ với các ma trận giao hoán, sự kiện nằm sau @exr:lvar-scalar-multiple [@mathlib2026].
