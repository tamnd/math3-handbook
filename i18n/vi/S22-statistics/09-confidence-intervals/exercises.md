---
title: Bài tập
source: content/S22-statistics/09-confidence-intervals/exercises.md
source_hash: "94fe64e6"
translator: agent
reviewed_by: ""
---

::: exercise exr:cfi-margin {level=1}
Một mẫu ngẫu nhiên 200 điện thoại của một nhà máy cho thấy 30% bị trầy xước. Tìm sai số chuẩn ước lượng, biên sai số 95% và khoảng tin cậy 95% cho tỉ lệ của tất cả điện thoại bị trầy xước.
:::

::: exercise exr:cfi-read {level=1}
Một báo cáo nói “41% học sinh đi bộ đến trường, với biên sai số 4 điểm ở mức 95%”. Hãy cho khoảng tin cậy 95% và giá trị của $\hat{p}$.
:::

::: exercise exr:cfi-levels {level=1}
Một cuộc thăm dò 900 người cho $\hat{p} = 0.64$. Tìm các biên sai số ở mức 90% và ở mức 99%.
:::

::: exercise exr:cfi-mean-large {level=1}
Một mẫu ngẫu nhiên 225 túi bột mì có khối lượng trung bình 1003 g và độ lệch chuẩn 15 g. Tìm khoảng tin cậy 95% cho khối lượng trung bình của tất cả các túi.
:::

::: exercise exr:cfi-size-4 {level=1}
Một cuộc thăm dò phải hỏi bao nhiêu người để có biên sai số 95% không quá 4 điểm, với mọi $p$?
:::

::: exercise exr:cfi-t-small {level=1}
Một mẫu gồm 10 giá trị từ một tổng thể chuẩn có $\bar{x} = 20$ và $s = 3$. Tìm khoảng tin cậy 95% cho $\mu$ với $t^{*}$.
:::

::: exercise exr:cfi-true-false {level=2}
Một khoảng tin cậy 95% cho tỉ lệ của tất cả cử tri ủng hộ một đạo luật là từ 0.46 đến 0.52. Hãy nói mỗi câu sau đúng hay sai, và sửa các câu sai. (a) 95% cử tri ủng hộ đạo luật với xác suất từ 46% đến 52%. (b) Phương pháp cho một khoảng chứa tỉ lệ thật đối với 95% tất cả các mẫu. (c) Có 95% khả năng cuộc thăm dò tiếp theo cho một giá trị từ 0.46 đến 0.52. (d) Khoảng này cho thấy ít hơn một nửa số cử tri ủng hộ đạo luật.
:::

::: exercise exr:cfi-90-size {level=2}
Một cuộc thăm dò phải hỏi bao nhiêu người để có biên sai số 90% không quá 3 điểm? So sánh với 1068 người cho mức 95%.
:::

::: exercise exr:cfi-halve {level=2}
Một cuộc thăm dò 600 người cho biên sai số 4 điểm. Bao nhiêu người cho biên 2 điểm? Biên 1 điểm?
:::

::: exercise exr:cfi-small-t {level=2}
Một mẫu gồm 20 vận động viên chạy có thời gian trung bình 52 phút và $s = 6$ phút. Tìm khoảng 95% cho thời gian trung bình với $t^{*}$, và với $z^{*}$. Bạn nên báo cáo khoảng nào, và vì sao?
:::

::: exercise exr:cfi-mean-size {level=2}
Độ lệch chuẩn chiều cao của người lớn vào khoảng 12 cm. Một nghiên cứu phải đo bao nhiêu người lớn để có biên sai số 95% bằng 2 cm cho chiều cao trung bình? Dùng $\frac{1.96\sigma}{\sqrt{n}} \le 2$.
:::

::: exercise exr:cfi-count-misses {level=2}
Hai mươi học sinh, mỗi bạn tính một khoảng 95% từ mẫu ngẫu nhiên riêng của mình. Tìm xác suất để cả hai mươi khoảng đều chứa $p$. Dùng $0.95^{20} \approx 0.358$.
:::

::: exercise exr:cfi-bias {level=2}
Một trang web mời độc giả bỏ phiếu cho một câu hỏi, và 12000 độc giả trả lời. 70% nói có. Trang web báo cáo biên sai số 0.8 điểm. Hãy giải thích vì sao biên sai số ở đây gần như không nói lên điều gì.
:::

::: exercise exr:cfi-unbiased-small {level=2}
Một tổng thể có ba phần tử, với các giá trị 1, 3 và 5. Liệt kê 9 mẫu cỡ 2 rút có hoàn lại, tính $s^2$ cho mỗi mẫu, và kiểm tra rằng trung bình của chín giá trị $s^2$ là $\sigma^2$.
:::

::: exercise exr:cfi-spreadsheet-99 {level=2}
Hãy sửa bảng tính của Mục 3 để nó tính các khoảng 99%. Ô nào thay đổi, và bạn chờ đợi tỉ lệ các khoảng đúng vào khoảng bao nhiêu?
:::

::: exercise exr:cfi-diff-hospital {level=2}
Trong một mẫu ngẫu nhiên 200 bệnh nhân của bệnh viện A, 30 người gặp tác dụng phụ của một loại thuốc. Trong một mẫu ngẫu nhiên độc lập 300 bệnh nhân của bệnh viện B, 33 người gặp tác dụng phụ đó. Tìm khoảng tin cậy 95% cho $p_A - p_B$. Số liệu có cho thấy sự khác biệt giữa hai bệnh viện không?
:::

::: exercise exr:cfi-divisor-n {level=3}
Cho $v = \frac{1}{n}\sum_i (X_i - \bar{x})^2$, với số chia $n$. Hãy dùng @thm:cfi-variance-unbiased để tìm $E(v)$ và độ chệch của $v$ khi dùng nó làm ước lượng của $\sigma^2$. Độ chệch thay đổi thế nào khi $n$ tăng?
:::

::: exercise exr:cfi-quarter-check {level=3}
Không dùng bổ đề, hãy chứng minh từ $(2p - 1)^2 \ge 0$ rằng $4p(1 - p) \le 1$. Rồi chứng minh rằng biên $1.96\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}$ không vượt quá $\frac{0.98}{\sqrt{n}}$.
:::

::: exercise exr:cfi-length {level=3}
Chứng minh rằng độ dài của khoảng 95% cho một tỉ lệ là $3.92\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}$, và với $\hat{p}$ cố định, mẫu gấp bốn lần cho độ dài bằng một nửa.
:::

::: exercise exr:cfi-both {level=3}
Hai nghiên cứu độc lập, mỗi nghiên cứu tính một khoảng 95%, cho hai tham số khác nhau. Tìm xác suất để cả hai khoảng đều đúng. Mức của mỗi khoảng phải cao bao nhiêu để xác suất cả hai đều đúng là 0.95?
:::

::: exercise exr:cfi-zero {level=3}
Trong một mẫu cỡ 20, không phần tử nào có tính chất, nên $\hat{p} = 0$. @def:cfi-proportion-interval cho khoảng nào? Giải thích vì sao khoảng này vô dụng, và quy tắc nào của chương cảnh báo về điều đó.
:::

::: exercise exr:cfi-overlap {level=3}
Hai mẫu độc lập cho các khoảng 95% là $\hat{p}_1 \pm m_1$ và $\hat{p}_2 \pm m_2$. Chứng minh rằng nếu hai khoảng không chồng lên nhau, thì khoảng 95% cho $p_1 - p_2$ của @def:cfi-difference-interval không chứa 0. Hãy dùng @fig:cfi-two để chỉ ra rằng mệnh đề đảo là sai.
:::

::: exercise exr:cfi-wilson {level=4 source=wilson1927}
Thay vì đặt $\hat{p}$ vào sai số chuẩn, hãy giữ $p$. Chứng minh rằng tập hợp tất cả các $p$ từ 0 đến 1 với $|\hat{p} - p| \le 1.96\sqrt{\frac{p(1 - p)}{n}}$ là một khoảng, và tìm hai đầu mút của nó bằng cách giải một bất phương trình bậc hai theo $p$. Tính khoảng đó với $\hat{p} = 0$ và $n = 20$, và so sánh với @exr:cfi-zero.
:::

::: exercise exr:cfi-gosset {level=4 source=student1908}
Bằng máy tính, hãy mô phỏng 10000 mẫu cỡ 5 từ một tổng thể chuẩn với $\mu = 0$ và $\sigma = 1$. Với mỗi mẫu, tính $\bar{x}$ và $s$, rồi kiểm tra xem $\bar{x} \pm 1.96\frac{s}{\sqrt5}$ có chứa 0 không, và $\bar{x} \pm 2.776\frac{s}{\sqrt5}$ có chứa 0 không. Bạn tìm được các tỉ lệ nào? Hãy giải thích kết quả.
:::

## Cùng trao đổi

1. Hãy giải thích cho một người bạn bằng lời của bạn câu “ta tin cậy 95% rằng $p$ nằm giữa 0.489 và 0.551” có nghĩa là gì. Hãy dùng năm mươi khoảng của @fig:cfi-fifty.
2. Một thị trấn 20000 người và một nước 80 triệu người cần cùng một mẫu cho cùng một biên sai số. Vì sao điều này đúng, và vì sao mọi người thấy nó lạ?
3. Dự án. Hãy tìm một cuộc thăm dò đã được công bố trên một tờ báo hay trên trang web của một công ty thăm dò, kèm cỡ mẫu và biên sai số của nó. Kiểm tra biên đó bằng công thức của chương này. Rồi tìm kết quả của cuộc bầu cử hay của lần đếm chính thức sau đó, và xem khoảng có chứa nó không.
