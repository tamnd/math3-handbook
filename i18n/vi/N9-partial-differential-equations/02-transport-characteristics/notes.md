---
title: "Ghi chú"
source: content/N9-partial-differential-equations/02-transport-characteristics/notes.md
source_hash: "1cf18fa2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler viết định luật cân bằng khối lượng của một chất lưu chuyển động dưới dạng một phương trình đạo hàm riêng, trong một công trình in năm 1757. Đó là phương trình liên tục của @sec:pfo-continuity, với ba biến không gian [@euler1757]. Các phương pháp tổng quát cho phương trình cấp một đến muộn hơn. Lagrange đưa một phương trình cấp một, tuyến tính theo các đạo hàm, về một hệ phương trình vi phân thường. Ông làm điều đó trong một công trình cho năm 1779, in năm 1781 [@lagrange1779]. Phương pháp của ông là @exr:pfo-lagrange1779. Monge đưa ra dạng hình học: một nghiệm là một mặt được tạo nên từ các đường cong, và ông gọi các đường cong này là các đường đặc trưng. Demidov theo dõi lịch sử này qua thế kỷ mười tám và mười chín [@demidov1982].

Phương trình tích phân đứng sau @eq:pfo-lotka có trong một bài báo năm 1911 của Sharpe và Lotka về phân bố tuổi của một quần thể [@sharpe1911]. McKendrick viết phương trình đạo hàm riêng @eq:pfo-age năm 1926, trong một bài báo về các bài toán y học [@mckendrick1926].

Courant, Friedrichs và Lewy công bố bài báo của họ về các phương trình sai phân năm 1928, trước khi có máy tính điện tử [@courant1928]. Mục đích của họ là chứng minh sự tồn tại của nghiệm, như giới hạn của các nghiệm trên lưới. Họ phát hiện rằng với phương trình sóng, tỉ số của hai bước không thể chọn tùy ý. Điều kiện của họ trở thành một quy tắc cơ bản của tính toán số.

## Đi tiếp từ đây

Chương 6 giải phương trình sóng, và @exr:pfo-two-transports cho thấy bước đầu tiên của nó: trong một chiều không gian, toán tử sóng là tích của hai toán tử vận chuyển. Chương 9 xử lý các phương trình phi tuyến hoàn toàn $F(x, u, \nabla u) = 0$. Ở đó độ dốc $\nabla u$ cũng phải được mang dọc theo các đường đặc trưng, và hệ có $2n + 1$ phương trình. Chương 10 bắt đầu từ chỗ @thm:pfo-breaking kết thúc, và đi theo nghiệm sau thời điểm $T$, khi nó có các bước nhảy.

Lược đồ ngược gió là phương pháp đơn giản nhất trong các phương pháp mà lưới đi theo hướng truyền của thông tin. Sai số của nó trông giống sự khuếch tán: một bậc thang bị làm trơn trên một bề rộng cỡ $\sqrt{h}$ (@exr:pfo-spread). Các lược đồ có độ chính xác tốt hơn tại các bước nhảy là chủ đề của các sách về phương pháp thể tích hữu hạn [@leveque2002].

## Sách khác

[@evans2010, Section 2.1] giải phương trình vận chuyển với vận tốc hằng và có nguồn. [@evans2010, Section 3.2] xử lý các đường đặc trưng của phương trình phi tuyến hoàn toàn, cùng với định lý tồn tại địa phương. [@john1982, Chapter 1] trình bày ngắn gọn các phương trình tựa tuyến tính hai biến, cùng hình học của mặt nghiệm. [@strauss2008, Chapter 14] bắt đầu từ các phương trình phi tuyến cấp một và đi tới sóng xung kích. Về phía tính toán số, xem [@leveque2002].

Mathlib không có lý thuyết về phương trình đạo hàm riêng cấp một [@mathlib2026]. Những phần của chương này có trong Mathlib đến từ phương trình vi phân thường và giải tích. Một hàm có đạo hàm bằng $0$ là hằng (`is_const_of_deriv_eq_zero`), và đó là @prop:pfo-constant dọc theo một đường thẳng. Sự tồn tại địa phương của nghiệm của $x' = b(x)$ dựa trên cấu trúc `IsPicardLindelof`. Phép đổi biến là `MeasureTheory.integral_image_eq_integral_abs_det_fderiv_smul`.
