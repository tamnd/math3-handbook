---
title: "Xử lý ảnh"
source: content/C6-signal-processing/08-image-processing/index.md
source_hash: "ebfc9cfa"
translator: agent
reviewed_by: ""
---

Một bức ảnh có 64 hàng và 64 cột. Nó cho thấy một hình tròn bán kính 20 có mức xám $1$ trên nền $0$, và mỗi giá trị mang nhiễu có độ lệch chuẩn $0.2$. Một chương trình tìm đường viền của hình tròn trong @fig:imgp-edges bằng cách nào?

::: figure fig:imgp-edges {fig=c6-imgp-edges width=0.95}
Từ trái sang phải: hình tròn có nhiễu, độ lớn của gradient sau khi làm trơn, các điểm mà tại đó độ lớn này là lớn nhất dọc theo hướng của gradient, và đường viền còn lại. Nhiều điểm trong số đó do nhiễu mà ra. Trong hai bức ảnh đầu, màu trắng là giá trị lớn.
:::

Chương trình tìm được $149$ điểm, và mỗi điểm cách đường tròn chưa đến $0.8$. Trước hết nó làm trơn bức ảnh, vì hiệu của các giá trị kề nhau sẽ chủ yếu cho thấy nhiễu. Sau đó nó tìm những chỗ mà mức xám thay đổi nhanh nhất.

Trong chương này ta làm trơn các bức ảnh, tìm các cạnh, khử độ nhòe và loại bỏ nhiễu mà không làm dịch các cạnh. Sau đó ta lưu một bức ảnh bằng ít số. Cuối cùng ta tính lát cắt qua một vật thể từ các bóng của nó theo nhiều hướng.

## Mục tiêu

Sau chương này, bạn có thể:

- lọc một ảnh bằng một mặt nạ, và tách mặt nạ thành hai bộ lọc theo một chiều khi có thể;
- giải thích vì sao bộ lọc Gauss đặc biệt, và phép làm trơn làm gì ở các độ rộng khác nhau;
- tìm các cạnh bằng một gradient và hai ngưỡng;
- chọn giữa trung bình và trung vị, và nói được mỗi phép làm gì với một cạnh;
- phục hồi một ảnh nhòe bằng một bộ lọc có tính đến nhiễu;
- loại bỏ nhiễu bằng biến phân toàn phần, và tính kết quả cho một bước nhảy;
- mô tả các bước của JPEG, và đo xem một cơ sở giúp được bao nhiêu;
- tính các hình chiếu của những hình đơn giản, và dựng lại một ảnh từ chúng.

## Kiến thức cần có

Từ N8 bạn cần biến đổi Fourier (@def:ftr-fourier-transform) cùng với định lý tích chập (@thm:ftr-convolution, @thm:tgi-convolution), hàm Gauss (@thm:ftr-gaussian) và công thức nghịch đảo (@thm:ftr-inversion). Từ N6 bạn cần @thm:fub-fubini và @thm:cvar-polar. Từ C4 bạn cần đối ngẫu Fenchel (@thm:ldual-fenchel) và phương pháp gần kề tăng tốc (@def:prox-fista). Từ C3 bạn cần phương pháp Tikhonov (@def:svdc-tikhonov), và từ A1 là định lý phổ (@thm:spectral-real). Các vectơ ngẫu nhiên và hiệp phương sai có trong P1 (@def:random-vector, @def:covariance).

Trong mặt phẳng, $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$. Chuẩn $\lVert \cdot \rVert$ của một ảnh là chuẩn Euclid, tức là căn bậc hai của tổng bình phương các phần tử của nó. Biến $x$ chạy sang phải dọc theo một hàng. Trên lưới của một ảnh, $y$ chạy xuống dưới, giống như số thứ tự của các hàng.
