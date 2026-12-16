---
title: Ghi chú
source: content/N4-ordinary-differential-equations/01-first-order/notes.md
source_hash: "411a67ca"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1701, Isaac Newton công bố một thang nhiệt độ mà không ghi tên mình. Trong đó ông dùng quy tắc rằng một vật nóng mất nhiệt với tốc độ tỉ lệ với hiệu giữa nhiệt của nó và nhiệt của không khí xung quanh [@newton1701]. Đây là định luật làm nguội của @sec:foe-models, dù Newton phát biểu nó bằng lời và bằng một bảng, không phải như một phương trình vi phân.

Vào tháng 12 năm 1695, ở cuối một bài báo dài về đường cong đàn hồi và các bài toán khác, Jacob Bernoulli đề nghị độc giả của Acta Eruditorum giải phương trình $a \, dy = yp \, dx + by^n q \, dx$ [@bernoulli1695]. Năm 1696, Gottfried Wilhelm Leibniz trả lời rằng ông có thể đưa nó về một phương trình tuyến tính, nhưng ông không chỉ ra phép đổi biến. Chính Jacob đưa ra phép rút gọn bằng lũy thừa $y^{1 - n}$, và em trai ông là Johann công bố một lời giải khác vào năm 1697. Adam Parker theo dõi ba câu trả lời và các phương pháp của chúng [@parker2013]. Phép đổi biến của @prop:foe-bernoulli là của Jacob.

Năm 1724, Jacopo Riccati nghiên cứu cách hạ cấp của một phương trình vi phân cấp hai, và đi tới một phương trình cấp một chứa bình phương của ẩn hàm [@riccati1724]. Phương trình tổng quát @eq:foe-riccati ngày nay mang tên ông, và @thm:foe-riccati-linear nối nó với các phương trình tuyến tính cấp hai.

Leonhard Euler tập hợp các phương pháp giải phương trình cấp một của thời ông trong tập thứ nhất của bộ Institutiones calculi integralis năm 1768. Một chương của tập đó lấy tích phân các phương trình bằng các thừa số nhân [@euler1768], tức là các thừa số tích phân của @sec:foe-exact.

Năm 1895, Carl Runge chuyển các công thức cầu phương điểm giữa và hình thang sang các phương trình vi phân [@runge1895]. Wilhelm Kutta tìm ra các điều kiện cho các phương pháp có bốn hệ số góc trong một bước, trong đó có phương pháp cổ điển của @alg:foe-rk4 [@kutta1901]. Ernst Hairer, Syvert Nørsett và Gerhard Wanner kể lại câu chuyện này và lý thuyết về sau của các phương pháp đó [@hairer1993, Chapter II].

Các hàng rào, phễu và phản phễu của @sec:foe-isoclines đến từ cuốn sách của John Hubbard và Beverly West, cuốn sách xử lý các phương trình cấp một bằng hình vẽ và bằng chương trình ngay từ đầu [@hubbard1991]. Đường pha và các rẽ nhánh của @sec:foe-phase-line và @sec:foe-bifurcations theo cách trình bày của Steven Strogatz, với các mô hình từ vật lý và sinh học [@strogatz2018, Chapters 2 and 3].

## Đi tiếp từ đây

Chương 2 viết các phương trình cấp cao thành các hệ cấp một và giải các hệ tuyến tính hệ số hằng. Chương 3 chứng minh sự tồn tại, tính duy nhất và nghiệm cực đại cho các hệ, và đưa ra dòng, khái niệm tổng quát hóa đường pha lên $\mathbb{R}^n$. Chương 4 chứng minh rằng nghiệm phụ thuộc trơn vào dữ liệu của nó, và dùng điều này để chặn sai số của các phương pháp trong @sec:foe-numerics. Chương 5 và Chương 6 nghiên cứu các phương trình tuyến tính cấp hai, trong đó có phương trình Airy của @ex:foe-airy. Các Chương 9 tới 12 quay lại với các điểm cân bằng và tính ổn định của chúng, trong mặt phẳng, nơi đường pha trở thành chân dung pha. Các rẽ nhánh yên-nút và chĩa ba xuất hiện lại ở đó, cùng với rẽ nhánh Hopf, loại rẽ nhánh cần hai chiều. N10 đưa lý thuyết rẽ nhánh và động lực học đi xa hơn. C1 xử lý sâu các phương pháp số, với việc điều khiển bước và các bài toán cứng.

## Sách khác

[@hubbard1991, Chapter 1] vẽ trường hướng trước tiên và dùng hàng rào và phễu để chứng minh các sự kiện định tính, với nhiều hình vẽ được tính bằng máy. [@strogatz2018, Chapters 2 and 3] trình bày các dòng trên đường thẳng và các rẽ nhánh của chúng, cùng các ứng dụng. [@teschl2012, Chapter 1] liệt kê các phương pháp giải cổ điển, trong đó có các phương trình toàn phần, Bernoulli và Riccati. [@hirsch2013, Chapter 1] xử lý phương trình logistic có đánh bắt và rẽ nhánh của nó. [@hairer1993, Chapter II] chứng minh các điều kiện cấp của các phương pháp Runge-Kutta. Mathlib phát biểu việc một hàm có đạo hàm tại một điểm bằng `HasDerivAt`, và các quy tắc dùng trong chương là `HasDerivAt.mul`, `HasDerivAt.const_mul`, `HasDerivAt.exp` và `Real.hasDerivAt_exp`. Một nghiệm của một phương trình ôtônôm trên một đa tạp là `IsIntegralCurve`, và tính duy nhất của nghiệm dưới một điều kiện Lipschitz là `ODE_solution_unique` [@mathlib2026].
