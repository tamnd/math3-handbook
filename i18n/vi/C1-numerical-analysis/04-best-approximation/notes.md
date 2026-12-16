---
title: "Ghi chú"
source: content/C1-numerical-analysis/04-best-approximation/notes.md
source_hash: "6d43af7a"
translator: agent
reviewed_by: ""
---

## Lịch sử

P. L. Chebyshev đặt ra bài toán xấp xỉ đều tốt nhất vào năm 1854, trong một nghiên cứu về các cơ cấu khớp nối của máy hơi nước [@chebyshev1854]. Ông tìm ra các đa thức nay mang tên ông, là các đa thức monic có độ lớn nhỏ nhất, và ông phát biểu tính chất xen kẽ. Các chứng minh đầy đủ của định lý dao động đều đến sau, của P. Kirchberger năm 1902 và của É. Borel năm 1905. C.-J. de la Vallée Poussin đưa ra cận dưới của @prop:bap-de-la-vallee-poussin. Năm 1918, A. Haar tìm ra điều kiện trên một không gian con làm cho các xấp xỉ đều tốt nhất là duy nhất [@haar1918].

A.-M. Legendre đưa ra các đa thức của ông vào năm 1785, trong một nghiên cứu về lực hút của các phỏng cầu. D. Hilbert nghiên cứu ma trận của @def:bap-hilbert vào năm 1894 [@hilbert1894], trong một bài báo về các đa thức Legendre. E. Remez công bố thuật toán trao đổi của ông vào năm 1934 [@remez1934]. S. Bernstein chứng minh năm 1914 rằng $n E_n(\lvert x \rvert)$ tiến đến một hằng số gần $0.2802$, và các elip của ông mô tả các tốc độ của @thm:bap-analytic-decay. C. Clenshaw đưa ra phương pháp lấy tổng của ông vào năm 1955 [@clenshaw1955], vào thời mà các bảng hệ số Chebyshev là công cụ chính của Phòng thí nghiệm Vật lý Quốc gia (National Physical Laboratory) của Anh.

## Đi tiếp từ đây

Chương 5 tính các hệ số Chebyshev của @eq:bap-coeff-sum bằng biến đổi Fourier nhanh. Chương 6 dùng các không điểm của đa thức Legendre làm các nút của cầu phương Gauss, và dùng chuỗi Chebyshev làm cơ sở cho cầu phương Clenshaw-Curtis. Chương 8 dùng tính chất cực tiểu của @thm:bap-chebyshev-minimal để chặn tốc độ của phương pháp gradient liên hợp. Chương 9 tìm các nghiệm của một chuỗi Chebyshev dưới dạng các giá trị riêng của ma trận đồng hành Chebyshev (colleague matrix).

## Sách khác

Trefethen [@trefethen2019] trình bày chuỗi Chebyshev, sự suy giảm của các hệ số, xấp xỉ tốt nhất và thuật toán Remez trong các chương ngắn có kèm chương trình; @sec:bap-series và @sec:bap-near-best theo cách trình bày của ông. Süli và Mayers [@suli2003] đưa ra lý thuyết cổ điển về xấp xỉ tốt nhất theo chuẩn max và theo chuẩn 2, cùng với các đa thức trực giao và các chứng minh đầy đủ.
