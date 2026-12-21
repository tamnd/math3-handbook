---
title: "Ghi chú"
source: content/N8-fourier-analysis/02-convergence-summability/notes.md
source_hash: "1168df00"
translator: agent
reviewed_by: ""
---

## Lịch sử

Dirichlet đưa ra chứng minh đúng đầu tiên về sự hội tụ vào năm 1829, cho các hàm có hữu hạn bước nhảy, cực đại và cực tiểu, bằng nhân mà ngày nay mang tên ông [@dirichlet1829]. Bản báo cáo của Riemann về chuỗi lượng giác, viết năm 1854 và công bố năm 1867, chứa nguyên lý địa phương hóa [@riemann1867]. Dini chứng minh tiêu chuẩn của mình trong cuốn sách năm 1880 [@dini1880], và Jordan đưa ra các hàm có biến phân bị chặn năm 1881 để mở rộng định lý Dirichlet cho chúng [@jordan1881].

Du Bois-Reymond tìm ra hàm liên tục đầu tiên có chuỗi Fourier phân kỳ tại một điểm vào năm 1876 [@duboisreymond1876]. Fejér đưa ra các ví dụ đơn giản hơn vào năm 1909 và 1910, với các khối của Mục 2.8, và tìm ra tốc độ tăng của các hằng số Lebesgue [@fejer1910]. Kolmogorov tìm ra một hàm khả tích có chuỗi phân kỳ hầu khắp nơi vào năm 1923 [@kolmogorov1923]. Năm 1915 Lusin đã hỏi liệu chuỗi của một hàm bình phương khả tích có hội tụ hầu khắp nơi hay không, và Carleson chứng minh điều đó năm 1966 [@carleson1966].

Fejér chứng minh định lý của mình trong một ghi chú năm 1900, khi còn là sinh viên [@fejer1900]. Trước ông, Cesàro đã nghiên cứu các trung bình của chuỗi phân kỳ năm 1890, và Frobenius đã chứng minh @prop:fejr-cesaro-abel năm 1880. Tauber chứng minh chiều đảo một phần của định lý Abel trong @exr:fejr-tauber năm 1897 [@tauber1897], và Hardy chứng minh định lý Tauber của @exr:fejr-jordan-tauber năm 1910.

Wilbraham tính độ vượt quá gần một bước nhảy năm 1848 [@wilbraham1848]. Bài báo của ông không được ai đọc, và hiện tượng này mang tên theo hai lá thư của Gibbs gửi tạp chí Nature năm 1898 và 1899, trong một cuộc thảo luận về sóng răng cưa do Michelson khởi xướng [@gibbs1899]. Lá thư thứ hai sửa lá thư thứ nhất và mô tả độ vượt quá. Bôcher đưa ra phân tích đầy đủ đầu tiên năm 1906.

## Đi tiếp từ đây

Chương 3 của tập này nghiên cứu chuỗi trong $L^2(\mathbb{T})$, nơi các tổng riêng hội tụ theo chuẩn với mọi $f$. Chương 4 thêm nhân nhiệt của đường tròn vào các nhân tốt, và dùng nhân de la Vallée Poussin của @exr:fejr-vallee-poussin cho chứng minh của Hardy rằng hàm Weierstrass không có đạo hàm. Chương 5 chứng minh công thức nghịch đảo của biến đổi Fourier với hàm Gauss làm nhân tốt trên $\mathbb{R}^n$. Chương 6 phát biểu định lý của M. Riesz về hàm liên hợp, định lý này cho sự hội tụ trong $L^p(\mathbb{T})$ với $1 < p < \infty$.

Tập giải tích số C1 nghiên cứu các hằng số Lebesgue của phép nội suy đa thức, chúng tăng như $\log n$ với các điểm Chebyshev và tăng theo hàm mũ với các điểm cách đều. Các bộ lọc trong xử lý tín hiệu thay các trọng số $1$ của $S_N$ bằng các trọng số giảm về $0$, như các trung bình Fejér, và nhờ đó loại bỏ độ vượt quá Gibbs.

## Sách khác

[@katznelson2004, Chapters I and II] chứng minh định lý Fejér cho các không gian Banach thuần nhất gồm các hàm trên đường tròn, và xây dựng các hàm liên tục có chuỗi phân kỳ cùng hàm Kolmogorov. [@steinshakarchi2003a, Chapters 2 and 3] giới thiệu các nhân tốt và chứng minh định lý Fejér và sự hội tụ của các trung bình Abel ở trình độ của chương này. [@korner1988, Part I] chứng minh định lý Fejér trước, và theo dõi bài toán hội tụ qua lịch sử của nó trong các chương ngắn. [@trefethen2019, Chapter 9] nghiên cứu hiện tượng Gibbs cho phép nội suy và xấp xỉ đa thức.

Mathlib có các hệ số Fourier của một hàm trên `AddCircle T` dưới tên `fourierCoeff`, sự hội tụ trong $L^2$ dưới tên `hasSum_fourier_series_L2`, và tổng từng điểm khi các hệ số khả tổng dưới tên `has_pointwise_sum_fourier_series_of_summable` [@mathlib2026]. Sự hội tụ của các trung bình Cesàro của một dãy hội tụ là `Filter.Tendsto.cesaro`, và định lý giới hạn Abel là `Real.tendsto_tsum_powerSeries_nhdsWithin_lt`. Tích chập với một họ nhân dương có tích phân $1$ và có giá co lại về một điểm là `convolution_tendsto_right`, và nó chứng minh phần 1 của @thm:fejr-good-kernel cho các nhân như vậy trên một nhóm. Mathlib chưa có nhân Dirichlet, cũng chưa có nhân Fejér.
