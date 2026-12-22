---
title: "Ghi chú"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/notes.md
source_hash: "ff047840"
translator: agent
reviewed_by: ""
---

## Lịch sử

Johann Bernoulli hỏi về đường ngắn nhất giữa hai điểm của một mặt, và Euler, khi đó còn trẻ, trả lời bằng một phương trình vi phân. Tên cũ của đường trắc địa là đường ngắn nhất, và Gauss dùng tên này năm 1828. Trong Điều 15 của công trình của mình, ông xét các đường ngắn nhất có độ dài bằng nhau từ một điểm. Ông chứng minh rằng các đầu mút của chúng tạo thành một đường cong vuông góc với mọi đường này [@gauss1827]. Đây là @thm:rgeo-gauss-lemma cho một mặt. Ông đưa ra hai chứng minh. Chứng minh thứ nhất là một phép tính như của ta. Chứng minh thứ hai không cần tính toán: nó so sánh độ dài của hai đường đi giữa các đường ngắn nhất có góc vô cùng bé ở điểm xuất phát.

Jacobi giảng về động lực học ở Königsberg, và Clebsch biên tập các bài giảng sau khi ông mất [@jacobi1866]. Bài giảng 6 nói rằng một cung đường tròn lớn dài hơn $180^\circ$ không còn là đường ngắn nhất. Trên các mặt khác, bài giảng này tìm giới hạn đó từ hình bao của các đường ngắn nhất xuất phát từ một điểm. Bài giảng 28 xét một điểm chuyển động không chịu lực trên một ellipsoid có ba trục. Jacobi tìm đường đi của nó bằng hai tích phân, mỗi tích phân theo một biến. Ông viết rằng cho đến khi đó, người ta tin rằng bài toán không giải được (@exr:rgeo-ellipsoid-jacobi).

Năm 1932, Whitehead chứng minh rằng mỗi điểm có các lân cận lồi nhỏ [@whitehead1932]. Ông làm việc với các đường trắc địa của một liên thông, nên định lý của ông không cần mêtric.

## Đi tiếp từ đây

Chương 5 lấy đạo hàm các họ đường trắc địa, và nhờ đó lấy đạo hàm ánh xạ mũ ở ngoài $0$. Chương 6 hỏi khi nào các đường trắc địa xác định với mọi thời gian và khi nào có một đường ngắn nhất. Chương 7 xét đạo hàm cấp hai của năng lượng, và xét điểm mà ở đó một đường trắc địa không còn ngắn nhất nữa. Chương 11 bắt đầu từ các phép đẳng cự của @exr:rgeo-point-symmetry. Các phủ tốt của Mục 3.6 nối các dạng vi phân của một đa tạp với tôpô của nó, như G4 và [@bott1982] cho thấy.

## Sách khác

[@lee2018, Chapters 5 and 6] có cùng thứ tự: trước hết là ánh xạ mũ, rồi đến khoảng cách. [@docarmo1992, Chapter 3] ngắn gọn và có cả các lân cận lồi. [@milnor1963] xét các đường trắc địa như các điểm tới hạn của năng lượng trên một không gian các đường đi. [@petersen2016, Chapter 5] xét các đường trắc địa cùng với khoảng cách.

Mathlib có sự tồn tại và tính duy nhất của các đường cong tích phân trên đa tạp, dưới tên `exists_isMIntegralCurveAt_of_contMDiffAt` và `isMIntegralCurveOn_Ioo_eqOn_of_contMDiff` [@mathlib2026]. Đây là công cụ chính cho @thm:rgeo-geodesic-flow. Thư viện này cũng có độ dài của một đường đi trong một mêtric Riemann. Mathlib chưa có đường trắc địa và ánh xạ mũ của một mêtric.
