---
title: Ghi chú
source: content/G2-classical-geometry/06-conics-quadrics/notes.md
source_hash: "60dc67bf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Menaechmus tìm ra các thiết diện cônic vào khoảng năm $350$ trước Công nguyên, và Apollonius thành Perga viết tám cuốn sách Conics của ông vào khoảng năm $200$ trước Công nguyên [@heath1896]. Apollonius cắt một mặt nón tròn xiên bằng các mặt phẳng, và đặt tên ba đường cong theo tính chất của @exr:cnq-apollonius. Pappus thành Alexandria chứng minh tính chất tiêu điểm và đường chuẩn của cả ba đường cong vào khoảng năm $300$ sau Công nguyên.

Germinal Pierre Dandelin trình bày công trình của ông với các mặt cầu của @thm:cnq-dandelin trước Viện Hàn lâm Brussels năm 1822 [@dandelin1822]. James Joseph Sylvester chứng minh luật quán tính năm 1852 [@sylvester1852]. Nhờ nó, cặp ký số của @sec:cnq-affine trở thành một bất biến, và việc phân loại cônic và mặt bậc hai trở thành một phần của đại số tuyến tính.

## Đi tiếp từ đây

Chương 9 thêm các điểm ở vô cực của Chương 8 vào mặt phẳng. Khi đó elip, parabol và hypebol trở thành một cônic xạ ảnh duy nhất. Đường đối cực của @sec:cnq-five-points biến mỗi định lý về các điểm của một cônic thành một định lý về các tiếp tuyến của nó, như nó biến định lý Pascal thành định lý Brianchon. Chương 10 dựng mặt phẳng hyperbolic trên một tầng của mặt hyperboloid $x^2 + y^2 - z^2 = -1$ của @sec:cnq-quadrics. Tập G3 nghiên cứu các mặt bậc hai như những mặt, với độ cong của chúng, và gặp lại các mặt kẻ của @thm:cnq-rulings.

## Sách khác

[@brannan2012, Chapter 1] trình bày cônic bằng tiêu điểm và đường chuẩn, mặt cầu Dandelin, các tính chất phản xạ và loại của một cônic từ phương trình của nó, và Mục 2.5 áp dụng các ánh xạ afin cho cônic. [@glaeser2016] là một cuốn sách dài, có nhiều hình vẽ phong phú, về cônic trong mặt phẳng và trong không gian. [@bergerpansu1984], trong các chương Projective Quadrics, Affine Quadrics và Euclidean Conics, đưa ra các bài toán về chương này kèm lời giải.

Trong Mathlib, một dạng toàn phương là `QuadraticForm`, một trường hợp riêng của `QuadraticMap`, và hai dạng liên hệ với nhau bởi một ánh xạ tuyến tính khả nghịch là `QuadraticMap.Equivalent` [@mathlib2026]. Luật Sylvester xuất hiện dưới dạng `QuadraticForm.equivalent_signType_weighted_sum_squared`, viết một dạng thực thành tổng các bình phương với các dấu $1$, $-1$ và $0$, với các số đếm `QuadraticForm.sigPos` và `QuadraticForm.sigNeg`. Các trị riêng của một ma trận đối xứng là `Matrix.IsHermitian.eigenvalues`, với `Matrix.IsHermitian.spectral_theorem`, và `Matrix.det_fin_three` khai triển một định thức $3 \times 3$. Chúng tôi không tìm thấy phát biểu nào của định lý Dandelin hay của việc phân loại cônic hoặc mặt bậc hai trong Mathlib.
