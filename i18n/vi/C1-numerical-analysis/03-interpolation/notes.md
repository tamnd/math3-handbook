---
title: "Ghi chú"
source: content/C1-numerical-analysis/03-interpolation/notes.md
source_hash: "9e993724"
translator: agent
reviewed_by: ""
---

## Lịch sử

I. Newton dùng tỉ sai phân để nội suy các bảng số, và dạng @eq:itp-newton mang tên ông. E. Waring công bố dạng Lagrange năm 1779 [@waring1779]; J.-L. Lagrange đưa ra nó lần nữa trong các bài giảng năm 1795 của ông, và nó mang tên ông. C. Hermite nghiên cứu phép nội suy giá trị và đạo hàm năm 1878. C. Runge phát hiện năm 1901 rằng phép nội suy $1/(1 + 25 x^2)$ trên các điểm cách đều phân kỳ, và ông xác định miền hội tụ bằng lập luận thế vị của @sec:itp-error [@runge1901]. G. Faber chứng minh năm 1914 rằng không có họ nút cố định nào cho sự hội tụ với mọi hàm liên tục, và S. Bernstein đã chứng minh năm 1912 rằng các đa thức nội suy của $\lvert x \rvert$ trên các điểm cách đều phân kỳ.

I. Schoenberg đưa ra spline năm 1946, trong một bài báo về làm trơn các bảng số [@schoenberg1946]. J. Holladay chứng minh tính chất độ cong nhỏ nhất năm 1957 [@holladay1957], và cuốn sách của C. de Boor [@deboor2001] biến B-spline thành công cụ tiêu chuẩn. Công thức trọng tâm đã có từ lâu, nhưng J.-P. Berrut và L. N. Trefethen chỉ ra năm 2004 rằng nó nên là phương pháp tính giá trị tiêu chuẩn [@berrut2004], và N. Higham chứng minh tính ổn định của nó trong cùng năm [@higham2004].

## Đi tiếp từ đây

Chương 4 chứng minh rằng các đa thức Chebyshev có độ lớn nhỏ nhất trong các đa thức monic, điều này giải thích cận $2^{1 - n}$ của @prop:itp-weights-chebyshev, và chứng minh tốc độ $\rho^{-n}$ của @fig:itp-convergence. Chương 5 nội suy các hàm tuần hoàn bằng đa thức lượng giác và tính các đa thức nội suy Chebyshev bằng FFT. Chương 6 lấy tích phân đa thức nội suy: các công thức Newton-Cotes dùng các nút cách đều, và các công thức Gauss dùng công thức sai số Hermite @eq:itp-hermite-error. Chương 7 giải hệ ba đường chéo của spline. Chương 11 xây dựng các phương pháp Adams cho phương trình vi phân từ phép nội suy các giá trị trước đó.

## Sách khác

Trefethen [@trefethen2019] trình bày phép nội suy Chebyshev, công thức trọng tâm, hằng số Lebesgue và cách nhìn thế vị trong các chương ngắn có kèm chương trình; @sec:itp-error và @sec:itp-runge theo cách trình bày của ông. Süli và Mayers [@suli2003] cho lý thuyết cổ điển của phép nội suy và spline với chứng minh đầy đủ. De Boor [@deboor2001] là sách tiêu chuẩn về spline.
