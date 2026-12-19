---
title: Ghi chú
source: content/P3-probability-theory/07-lindeberg-feller/notes.md
source_hash: "6b5ba720"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1901, Aleksandr Lyapunov chứng minh định lý giới hạn trung tâm cho các số hạng độc lập có phân phối khác nhau, dưới điều kiện của ông về các mômen bậc $2 + \delta$ [@lyapunov1901]. Năm 1922, Jarl Waldemar Lindeberg tìm ra điều kiện yếu hơn mà nay mang tên ông [@lindeberg1922]. Chứng minh của ông không dùng hàm đặc trưng: ông thay các số hạng bằng các số hạng chuẩn, lần lượt từng số hạng một, như trong @thm:lind-replacement. Năm 1936, William Feller chứng minh rằng điều kiện này cũng là điều kiện cần khi mỗi số hạng đều nhỏ [@feller1936], và Paul Lévy cũng tìm ra cùng kết quả vào khoảng thời gian đó.

Năm 1900, Karl Pearson đưa ra thống kê khi bình phương, để kiểm định xem dữ liệu có phù hợp với một mô hình hay không [@pearson1900]. Phân phối giới hạn của @prop:lind-pearson là lý do cho kiểm định của ông. Andrew Berry năm 1941 và Carl-Gustav Esseen năm 1942 chứng minh cận cho sai số của xấp xỉ chuẩn, độc lập với nhau [@berry1941] [@esseen1942]. Hằng số đã giảm từ $7.59$ của Esseen xuống giá trị $0.4748$ của Irina Shevtsova [@shevtsova2011].

Lévy nghiên cứu các phân phối ổn định trong cuốn sách năm 1925 của ông [@levy1925]. Boris Gnedenko và Andrey Kolmogorov tập hợp lý thuyết về giới hạn của tổng các biến độc lập, cùng với miền hấp dẫn và các phân phối khả phân vô hạn, trong một cuốn sách năm 1949 [@gnedenkokolmogorov1954]. John Chambers, Colin Mallows và Bernhard Stuck đưa ra phương pháp mà chương trình Go dùng để mô phỏng các phân phối ổn định [@chambersmallowsstuck1976].

## Đi tiếp từ đây

Chương 8 đặt một câu hỏi khác về cùng các tổng đó. Định lý giới hạn trung tâm mô tả các độ lệch cỡ $\sqrt{n}$, còn định lý Cramér mô tả các xác suất nhỏ theo cấp mũ của các độ lệch cỡ $n$. Các định lý giới hạn trung tâm cho các số hạng phụ thuộc, như các hiệu martingale, giữ cấu trúc của chứng minh @thm:lind-lindeberg-feller và thay tính độc lập bằng một điều kiện về các phương sai có điều kiện. Chuyển động Brown trong Chương 13 là giới hạn của các bước ngẫu nhiên, và các số gia của nó là các vectơ Gauss. Trong P2, @thm:lind-multivariate và @prop:lind-pearson là cơ sở của các kiểm định mẫu lớn.

## Sách khác

Rick Durrett (2019) chứng minh định lý Lindeberg-Feller, định lý Berry-Esseen và sự hội tụ về các phân phối ổn định, với nhiều ví dụ [@durrett2019, Sections 3.4 and 3.8]. Patrick Billingsley (1995) trình bày các định lý Lindeberg và Lyapunov cùng định lý nhiều chiều [@billingsley1995, Sections 27 and 29]. Tập hai của William Feller chứng minh bất đẳng thức làm trơn và cận Berry-Esseen cho các số hạng có phân phối khác nhau, và nghiên cứu sâu các phân phối ổn định và khả phân vô hạn [@feller1971].

## Lean

Mathlib chứng minh định lý giới hạn trung tâm cho các biến thực độc lập có cùng phân phối dưới tên `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum`, trong tệp `CentralLimitTheorem.lean`, và @exr:lind-lean dùng nó. Bước dùng hàm đặc trưng là `charFun_inv_sqrt_mul_sum`. Các vectơ Gauss là `ProbabilityTheory.multivariateGaussian μ S` trên `EuclideanSpace ℝ ι`, với hàm đặc trưng `charFun_multivariateGaussian` khi `S` nửa xác định dương. Lớp `IsGaussian` đòi hỏi mọi dạng tuyến tính liên tục đều có phân phối chuẩn, như trong phần 3 của @prop:lind-gaussian-linear. Phương pháp Cramér-Wold là `tendstoInDistribution_iff_tendstoInDistribution_inner`. Các phân phối Pareto và Cauchy là `paretoMeasure` và `cauchyMeasure`. Điều kiện Lindeberg, định lý Berry-Esseen và các phân phối ổn định chưa được tìm thấy trong Mathlib.
