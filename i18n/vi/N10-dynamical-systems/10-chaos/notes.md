---
title: Ghi chú
source: content/N10-dynamical-systems/10-chaos/notes.md
source_hash: "36941f06"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lorenz tìm ra sự phụ thuộc nhạy cảm năm 1961, khi ông chạy lại một mô hình thời tiết từ các số được làm tròn tới ba chữ số. Bài báo năm 1963 của ông [@lorenz1963] rút gọn một mô hình đối lưu về ba phương trình, và vẽ các cực đại liên tiếp của $z$ như trong @fig:chao-lorenz-map. Trong mười năm, bài báo được các nhà khí tượng học đọc và hầu như không được các nhà toán học đọc. Li và Yorke [@li1975] cho từ hỗn loạn cách dùng toán học của nó. Định nghĩa của Devaney, trong lần xuất bản đầu tiên của [@devaney2003] năm 1986, trở thành định nghĩa của các sách giáo khoa. Banks, Brooks, Cairns, Davis và Stacey [@banks1992] chỉ ra rằng điều kiện thứ ba của nó suy ra từ hai điều kiện đầu.

Adler, Konheim và McAndrew [@adler1965] định nghĩa entropy tôpô bằng các phủ mở, theo entropy của Kolmogorov và Sinai cho các độ đo. Bowen [@bowen1971] và Dinaburg đưa ra định nghĩa bằng các tập tách và các tập phủ mà chương này dùng. Misiurewicz và Szlenk [@misiurewicz1980] liên hệ nó với các số khúc. Adler và Weiss [@adler1970] tính entropy của ánh xạ con mèo bằng một phân hoạch Markov.

Oseledets [@oseledets1968] chứng minh định lý ergodic nhân tính, định lý này cho các số mũ của @def:chao-lyapunov-exponent với hầu hết mọi điểm theo một độ đo bất biến. Ruelle và Takens [@ruelle1971] đưa ra tên gọi tập hút lạ cho chảy rối. Hénon [@henon1976] tìm ra ánh xạ của ông như một mô hình đơn giản hơn cho ánh xạ trở về của hệ Lorenz. Kaplan và Yorke [@kaplan1979] đề xuất số chiều của họ trong một tuyển tập hội nghị năm 1979. Bowen [@bowen1975] chứng minh tính bám đuổi cho các tập hyperbolic. Tucker [@tucker2002] chứng minh rằng tập hút Lorenz tồn tại, bằng số học khoảng và một dạng chuẩn gần gốc tọa độ.

## Đi tiếp đến đâu

Chương 9 dựng móng ngựa và các tập hyperbolic, trên đó tính bám đuổi và entropy dương được chứng minh trong trường hợp tổng quát. Chương 11 biến các trung bình của @eq:chao-mean-log thành các trung bình Birkhoff và hỏi khi nào chúng hội tụ. Chương 13 gặp lại hỗn loạn trên các tập Julia của các đa thức. N16, Chương 8 định nghĩa entropy của một độ đo và chứng minh nguyên lý biến phân, nguyên lý liên hệ nó với @def:chao-entropy. Định lý Oseledets thuộc về quyển dự kiến N42 Lý thuyết ergodic trơn và tính cứng.

## Sách khác

[@devaney2003] trình bày hỗn loạn Devaney, phép dịch, ánh xạ Hénon và động lực ký hiệu, với nhiều ví dụ. [@strogatz2018, Chapters 9, 10 and 12] giới thiệu hệ Lorenz, ánh xạ trở về của nó, các số mũ Lyapunov và ánh xạ Hénon qua các thí nghiệm số. [@lind1995] là tài liệu tham khảo cho entropy của các dịch kiểu hữu hạn. [@demelo1993] chứng minh định lý Misiurewicz và Szlenk và trình bày lý thuyết nhào trộn cho entropy của các ánh xạ đơn đỉnh. [@guckenheimer1983] bàn về tập hút Lorenz hình học và các tập hút lạ nói chung.

Mathlib định nghĩa entropy tôpô của một ánh xạ của một không gian đều là `coverEntropy`, bằng các phủ theo kiểu của Bowen và Dinaburg, với giá trị trong tập số thực mở rộng [@mathlib2026]. `coverEntropy_eq_iSup_netEntropyEntourage` cho phiên bản với các tập tách, và `Metric.IsSeparated` là các tập tách của một không gian mêtric. `coverEntropy_image_of_comap` và `coverEntropy_image_le_of_uniformContinuous` là tính bất biến của @thm:chao-entropy-conjugacy và bất đẳng thức cho các nhân tử. `HasDerivAt.iterate` là quy tắc dây chuyền dọc theo một quỹ đạo đứng sau @eq:chao-mean-log, được dùng trong @exr:chao-lean. Số chiều Hausdorff là `dimH`. Các số mũ Lyapunov, tính bám đuổi và số chiều đếm hộp không có trong Mathlib.
