---
title: Tóm tắt
source: content/P2-statistics/01-descriptive-statistics/summary.md
source_hash: "1ca78087"
translator: agent
reviewed_by: ""
---

- Dữ liệu $x_1, \ldots, x_n$ là các giá trị của một mẫu độc lập cùng phân phối $X_1, \ldots, X_n$ từ một hàm phân phối $F$ chưa biết (@def:desc-iid-sample). Khi đó mỗi số tóm tắt của dữ liệu là một biến ngẫu nhiên.
- Trung bình cực tiểu hóa tổng bình phương các độ lệch, và trung vị cực tiểu hóa tổng các độ lệch tuyệt đối (@prop:desc-mean-minimizes, @prop:desc-median-minimizes). Trung bình cắt tỉa bỏ $\lfloor \alpha n \rfloor$ giá trị ở mỗi đầu (@def:desc-trimmed-mean). Một giá trị bất thường có thể dịch chuyển trung bình đi xa tùy ý, nhưng không thể làm vậy với trung vị hay trung bình cắt tỉa.
- Phương sai mẫu $S_n^2$ chia tổng bình phương các độ lệch cho $n - 1$ (@def:desc-sample-variance, @prop:desc-variance-identity). Phép cập nhật Welford tính nó trong một lượt duyệt mà không mất chữ số như công thức trong sách giáo khoa (@alg:desc-welford). MAD là trung vị của các khoảng cách đến trung vị, và $1.4826 \cdot \operatorname{MAD}$ ước lượng $\sigma$ với dữ liệu chuẩn (@def:desc-mad).
- Các thống kê thứ tự là mẫu đã sắp xếp (@def:desc-order-statistics). Phân phối của $X_{(k)}$ đến từ một số đếm nhị thức: $X_{(k)} \le x$ khi có ít nhất $k$ giá trị không quá $x$ (@prop:desc-order-statistic-cdf). Với một mẫu đều, $X_{(k)}$ có phân phối Beta với các tham số $k$ và $n + 1 - k$.
- Phân vị mẫu bậc $p$ là $X_{(\lceil np \rceil)}$ (@def:desc-sample-quantile). Các chương trình dùng những quy ước khác, chênh nhau nhiều nhất khoảng một khoảng cách giữa hai giá trị kề nhau. Biểu đồ hộp vẽ bản tóm tắt năm số với các rào ở $1.5 (Q_3 - Q_1)$.
- Hàm phân phối thực nghiệm $F_n$ đặt khối lượng $\frac1n$ tại mỗi giá trị (@def:desc-ecdf). $n F_n(x)$ có phân phối nhị thức, nên $F_n(x)$ có kỳ vọng $F(x)$ và phương sai $\frac{F(x)(1 - F(x))}{n}$, và nó hội tụ hầu chắc chắn về $F(x)$ (@prop:desc-ecdf-moments, @thm:desc-ecdf-pointwise).
- Định lý Glivenko-Cantelli: $D_n = \sup_x \lvert F_n(x) - F(x) \rvert \to 0$ hầu chắc chắn, với mọi $F$ (@thm:desc-glivenko-cantelli). Bất đẳng thức DKW $\mathbb{P}(D_n > \varepsilon) \le 2e^{-2n\varepsilon^2}$ cho một dải có nửa độ rộng $\sqrt{\ln(2/\alpha)/(2n)}$ chứa toàn bộ $F$ với xác suất ít nhất $1 - \alpha$ (@thm:desc-dkw).
- Một biểu đồ tần số ghép nhóm ước lượng một mật độ với độ chệch tăng theo độ rộng khoảng chia và phương sai tăng khi độ rộng giảm. Ước lượng mật độ hạt nhân $\hat{f}_h$ là trung bình của $n$ bướu có độ rộng $h$, và nó là một hàm mật độ (@def:desc-kde, @prop:desc-kde-density). Độ rộng băng tốt nhất giảm như $n^{-1/5}$, và quy tắc Silverman $0.9 \min(s, \frac{Q_3 - Q_1}{1.34}) \, n^{-1/5}$ là một lựa chọn ban đầu thường dùng (@alg:desc-kde).
- Một biểu đồ phân vị-phân vị vẽ dữ liệu đã sắp xếp theo các phân vị của một phân phối mô hình tại $p_k = \frac{k - 1/2}{n}$. Một đường thẳng có nghĩa là dữ liệu phù hợp với một họ vị trí-tỉ lệ, và các đường cong cho thấy độ lệch và các đuôi nặng.
- Với các cặp giá trị, hiệp phương sai mẫu và hệ số tương quan $r$ chỉ đo một xu hướng tuyến tính. Bốn tập dữ liệu của Anscombe và parabol $y = x^2$ cho thấy một hệ số tương quan phải đi kèm một biểu đồ phân tán.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S_n^2$ | phương sai mẫu của $n$ biến đầu tiên, với số chia $n - 1$ | @sec:desc-summaries |
| $\hat{\sigma}_n^2$ | phương sai của mẫu với số chia $n$ | @sec:desc-summaries |
| $\operatorname{MAD}$ | độ lệch tuyệt đối trung vị của dữ liệu | @sec:desc-summaries |
| $X_{(k)}$ | thống kê thứ tự thứ $k$ của một mẫu | @sec:desc-order |
| $F_n$ | hàm phân phối thực nghiệm của $n$ giá trị đầu tiên của một mẫu | @sec:desc-ecdf |
| $D_n$ | khoảng cách lớn nhất $\sup_x \lvert F_n(x) - F(x) \rvert$ giữa hàm phân phối thực nghiệm và hàm phân phối thật | @sec:desc-glivenko |
| $\hat{f}_h$ | ước lượng mật độ hạt nhân với độ rộng băng $h$ | @sec:desc-density |
