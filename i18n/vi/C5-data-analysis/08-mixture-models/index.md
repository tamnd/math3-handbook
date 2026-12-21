---
title: "Mô hình hỗn hợp và thuật toán EM"
source: content/C5-data-analysis/08-mixture-models/index.md
source_hash: "4639fe65"
translator: agent
reviewed_by: ""
---

Mạch nước phun Old Faithful ở Yellowstone phun khoảng mỗi giờ một lần. @fig:gmm-opening đếm 299 thời gian chờ giữa các lần phun mà A. Azzalini và A. W. Bowman nghiên cứu, bắt đầu từ tháng 8 năm 1985. Biểu đồ tần suất có hai bướu, một bướu gần 54 phút và một bướu gần 80 phút, và không một đường cong chuẩn đơn lẻ nào khớp với nó.

::: figure fig:gmm-opening {fig=c5-gmm-opening width=0.95}
299 thời gian chờ trước các lần phun của Old Faithful, tính bằng phút, trong các khoảng rộng 4 phút. Đường cong liền là hỗn hợp đã khớp $0.31 \, \mathcal{N}(54.20, 4.95^2) + 0.69 \, \mathcal{N}(80.36, 7.51^2)$, được co giãn theo số lần đếm, và các đường cong nét đứt là hai thành phần của nó. Đường cong chuẩn đơn lẻ với trung bình 72.31 và độ lệch chuẩn 13.87 (nét chấm) bỏ lỡ cả hai bướu.
:::

Một câu chuyện đơn giản giải thích hai bướu: mỗi lần phun thuộc một trong hai loại ẩn, với một thời gian chờ có phân phối chuẩn cho mỗi loại. Thuật toán EM đoán loại dưới dạng các xác suất, khớp mỗi loại như thể lời đoán là dữ liệu, và nâng hàm hợp lý sau mỗi vòng. Với các lời đoán cứng, nó là thuật toán Lloyd của Chương 7.

Các chương trình nằm trong `examples/C5/mixture/`.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một hỗn hợp hữu hạn với một biến ẩn, và giải thích vì sao hàm hợp lý của nó không bị chặn;
- phát biểu bước E và bước M, chứng minh rằng EM không làm giảm hàm hợp lý, và xem nó như phép tăng theo tọa độ trên cận dưới của bằng chứng;
- dẫn ra và chạy EM cho một hỗn hợp Gauss, và đọc các độ trách nhiệm như các nhãn cụm mềm;
- chứng tỏ rằng thuật toán Lloyd là một giới hạn của EM;
- mô tả tốc độ của EM, và chọn số thành phần bằng BIC;
- điền các giá trị bị thiếu của một mẫu chuẩn bằng EM.

## Kiến thức cần có

Từ Chương 1, bạn cần [[standardized-data|dữ liệu chuẩn hóa]] (@def:dmx-standardized), [[mahalanobis-distance|khoảng cách Mahalanobis]] (@def:dmx-mahalanobis) và [[missing-data|dữ liệu bị thiếu]] (@sec:dmx-missing, @def:dmx-missing-mechanisms). Từ Chương 7, bạn cần [[lloyds-algorithm|thuật toán Lloyd]] (@def:kmc-lloyd, @alg:kmc-lloyd) và khởi tạo k-means++ (@alg:kmc-plusplus). Từ P1, bạn cần [[conditional-expectation|kỳ vọng có điều kiện]] và bất đẳng thức Jensen (@thm:jensen). Từ P2, bạn cần [[multivariate-normal-distribution|phân phối chuẩn nhiều chiều]], [[log-likelihood|hàm log hợp lý]], [[maximum-likelihood-estimator|ước lượng hợp lý cực đại]]. Bạn cũng cần [[kullback-leibler-divergence|độ phân kỳ Kullback-Leibler]] cùng bất đẳng thức Gibbs (@def:mle-kl, @thm:mle-gibbs). Từ A1, bạn cần [[eigenvalue|các trị riêng]], [[trace|vết]] và [[determinant|định thức]] của một ma trận đối xứng.
