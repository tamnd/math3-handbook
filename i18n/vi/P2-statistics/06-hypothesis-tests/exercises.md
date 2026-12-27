---
title: Bài tập
source: content/P2-statistics/06-hypothesis-tests/exercises.md
source_hash: "a6702180"
translator: agent
reviewed_by: ""
---

::: exercise exr:hyt-t-data {level=1}
Mười viên pin nhãn hiệu B trong @ex:cint-batteries có trung bình 17.58 giờ và $s^2 = 1.753$. Hãy thực hiện kiểm định t hai phía của $\mu = 18$ ở mức 0.05, với $t_{9, 0.025} = 2.262$, và cho giá trị p dưới dạng một khoảng từ bảng của $t(9)$. Kiểm định có cho thấy trung bình bằng 18 không?
:::

::: exercise exr:hyt-binomial-p {level=1}
Một khảo sát thấy 8 trong 20 học sinh đi bộ đến trường. Hãy kiểm định $H_0 : p = \frac12$ với $H_1 : p < \frac12$, trong đó $p$ là tỉ lệ học sinh đi bộ. Cho giá trị p chính xác và giá trị p hai phía.
:::

::: exercise exr:hyt-size-region {level=1}
Một đồng xu được tung năm lần, và $X$ là số lần ra mặt ngửa. Hãy kiểm định $H_0 : p = \frac12$ với $H_1 : p > \frac12$.

1. Cho kích thước của kiểm định bác bỏ khi $X = 5$, và của kiểm định bác bỏ khi $X \ge 4$.
2. Cho lực của cả hai kiểm định tại $p = 0.8$.
3. Một kiểm định không ngẫu nhiên hóa có dạng này có thể có những kích thước nào?
:::

::: exercise exr:hyt-exponential-np {level=2}
Cho $X_1, \ldots, X_5$ là các thời gian chờ mũ độc lập với cường độ $\lambda$.

1. Dùng @thm:hyt-neyman-pearson để tìm kiểm định tốt nhất có kích thước 0.05 của $\lambda = 1$ với $\lambda = 2$. Dùng sự kiện $2 \lambda \sum_i X_i$ có phân phối $\chi^2(10)$, và $\chi^2_{10, 0.95} = 3.940$.
2. Tính lực của nó.
3. Giải thích vì sao cùng kiểm định đó là kiểm định UMP của $\lambda \le 1$ với $\lambda > 1$.
:::

::: exercise exr:hyt-z-power {level=2}
Với kiểm định z một phía của @prop:hyt-power-normal ở mức 0.05:

1. Tìm cỡ mẫu cho lực 0.8 tại cỡ hiệu ứng $d = 0.3$, với $z_{0.2} = 0.842$.
2. Tìm cỡ mẫu cho kiểm định hai phía với cùng lực và cỡ hiệu ứng, bỏ qua phần đuôi nhỏ ở phía xa.
3. Chứng tỏ rằng $\beta$ là một hàm phân phối theo $d$ khi $n$ cố định, và tìm trung vị của nó.
:::

::: exercise exr:hyt-die {level=2}
Một con xúc xắc được gieo 60 lần, với các số đếm 5, 8, 9, 8, 10 và 20 cho các mặt từ 1 đến 6. Hãy kiểm định xem con xúc xắc có cân đối không bằng kiểm định Pearson ở mức 0.05, với $\chi^2_{5, 0.05} = 11.070$. Mặt nào đóng góp nhiều nhất vào $X^2$?
:::

::: exercise exr:hyt-two-by-two {level=2}
Một bảng 2 nhân 2 có các số đếm $a$, $b$ ở hàng thứ nhất và $c$, $d$ ở hàng thứ hai, với $n = a + b + c + d$.

1. Chứng tỏ rằng
$$ X^2 = \frac{n\,(ad - bc)^2}{(a + b)(c + d)(a + c)(b + d)} . $$
2. Trong 50 bệnh nhân dùng một cách điều trị mới, 30 người hồi phục; trong 50 người dùng cách cũ, 15 người hồi phục. Hãy kiểm định tính độc lập ở mức 0.01, với $\chi^2_{1, 0.01} = 6.635$.
:::

::: exercise exr:hyt-sleep-paired {level=2}
Dùng các hiệu số giấc ngủ của @ex:hyt-sleep-t.

1. Hãy kiểm định $H_0 : \mu \le 1$ với $H_1 : \mu > 1$, trong đó $\mu$ là số giờ tăng thêm trung bình, với $t_{9, 0.05} = 1.833$.
2. Bỏ qua việc ghép cặp và chạy kiểm định Welch trên hai cột, có các trung bình 0.75 và 2.33 và các phương sai 3.201 và 4.009. So sánh giá trị p với giá trị p của kiểm định ghép cặp, và giải thích sự khác biệt.
:::

::: exercise exr:hyt-t-power-compute {level=2 compute=true}
Dùng gói `examples/P2/hypothesis`.

1. Với `TPower`, tìm $n$ nhỏ nhất để kiểm định t hai phía có kích thước 0.05 đạt lực 0.8 tại $d = 0.5$. So sánh với công thức z của @sec:hyt-logic cho kiểm định hai phía.
2. Kiểm tra $n$ của bạn bằng `TPowerSim` với 20,000 lần chạy. Hai con số cách nhau bao xa, và chúng nên cách nhau bao xa?
3. Lặp lại với $d = 0.2$ và $d = 0.8$, và vẽ $n$ theo $d$ trên thang lôgarit.
:::

::: exercise exr:hyt-prove-np {level=3}
1. Cho $\phi^*$ là một kiểm định tốt nhất có kích thước $\alpha \in (0, 1)$ của $f_0$ với $f_1$. Chứng minh rằng lực của nó ít nhất bằng $\alpha$. Gợi ý: so sánh nó với kiểm định $\phi \equiv \alpha$.
2. Chứng minh rằng lực bằng $\alpha$ chỉ khi $f_0 = f_1$ hầu khắp nơi.
3. Chứng minh trực tiếp bổ đề cho các phân phối rời rạc, bằng cách viết $E_1 \phi^* - E_1 \phi$ thành một tổng trên các điểm của không gian mẫu.
:::

::: exercise exr:hyt-prove-p-uniform {level=3}
1. Cho $T$ có hàm phân phối liên tục, và cho $p = P_0(T \ge t)$ là giá trị p của một giả thuyết không đơn. Chứng minh lại phần thứ hai của @thm:hyt-p-uniform, từ @thm:quantile-transform.
2. Cho $p_1, \ldots, p_k$ là các giá trị p độc lập của các giả thuyết không đơn đúng với các thống kê liên tục. Chứng minh rằng $-2 \sum_i \ln p_i$ có phân phối $\chi^2(2k)$.
3. Dùng phần 2 để gộp các giá trị p 0.08, 0.11 và 0.06 của ba nghiên cứu độc lập thành một kiểm định ở mức 0.05, với $\chi^2_{6, 0.05} = 12.592$.
:::

::: exercise exr:hyt-t-lrt {level=3}
Với hai mẫu chuẩn độc lập có cỡ $m$ và $n$, các trung bình chưa biết và một phương sai chung chưa biết, chứng minh rằng thống kê tỉ số hợp lý cho $H_0 : \mu_1 = \mu_2$ thỏa mãn
$$ \Lambda^{2/(m+n)} = \Bigl(1 + \frac{T^2}{m + n - 2}\Bigr)^{-1} , $$
trong đó $T$ là thống kê của kiểm định t hai mẫu.
:::

::: exercise exr:hyt-prove-holm {level=3}
Với các giá trị p đã sắp xếp $p_{(1)} \le \cdots \le p_{(m)}$, định nghĩa các giá trị p hiệu chỉnh
$$ \tilde p_{(j)} = \max_{i \le j} \min\bigl(1, (m - i + 1)\, p_{(i)}\bigr) . $$

1. Chứng minh rằng thủ tục Holm ở mức $\alpha$ bác bỏ $H_{(j)}$ khi và chỉ khi $\tilde p_{(j)} \le \alpha$.
2. Tính các giá trị p hiệu chỉnh của @ex:hyt-ten-p-values, và kiểm tra ba lần bác bỏ.
3. Chứng minh lại @prop:hyt-holm dưới dạng này: chứng tỏ rằng nếu $\tilde p_{(j)} \le \alpha$ với một giả thuyết không đúng nào đó thì $\min_{i \in I_0} p_i \le \frac{\alpha}{m_0}$.
:::

::: exercise exr:hyt-uniform-ump {level=3}
Cho $X_1, \ldots, X_n$ là một mẫu từ phân phối đều trên $(0, \theta)$, và kiểm định $H_0 : \theta \le 1$ với $H_1 : \theta > 1$.

1. Chứng tỏ rằng kiểm định bác bỏ khi $\max_i X_i > (1 - \alpha)^{1/n}$ có kích thước $\alpha$, và tìm hàm lực của nó.
2. Chứng minh rằng nó là một kiểm định UMP ở mức $\alpha$, không dùng @thm:hyt-karlin-rubin. Gợi ý: với $\theta_1 > 1$, chặn lực của một kiểm định bất kỳ ở mức $\alpha$ trên hai tập $\{\max_i x_i \le 1\}$ và $\{\max_i x_i > 1\}$.
3. Tìm lực tại $\theta = 1.2$ với $n = 10$ và $\alpha = 0.05$.
:::

::: exercise exr:hyt-neyman-pearson-1933 {level=4 source=neyman1933}
Hãy đọc các mục đầu tiên trong bài báo năm 1933 của Neyman và Pearson. Tìm hai loại sai lầm của họ và cách họ chọn một miền tới hạn, và phát biểu kết quả chính của họ bằng ký hiệu của @thm:hyt-neyman-pearson. Một kiểm định ngẫu nhiên hóa sẽ khớp vào lập luận của họ như thế nào?
:::

::: exercise exr:hyt-pearson-1900 {level=4 source=pearson1900}
Bài báo năm 1900 của Pearson áp dụng tiêu chuẩn của ông cho dữ liệu. Hãy chọn một trong các ví dụ của ông và làm lại phép tính $X^2$. Ông đếm số bậc tự do như thế nào, và @prop:hyt-pearson-df có thay đổi kết luận của ông không? So sánh “giá trị của P” của ông với giá trị p của @def:hyt-p-value.
:::

::: exercise exr:hyt-holm-1979 {level=4 source=holm1979}
Hãy theo dõi chứng minh về mức trong bài báo năm 1979 của Holm, và so sánh nó với chứng minh của @prop:hyt-holm. Sau đó gán cho mỗi giả thuyết một trọng số $w_i > 0$ với $\sum_i w_i = 1$, sắp xếp các giả thuyết theo $\frac{p_i}{w_i}$, thay các ngưỡng bằng $\alpha w_{(j)} / \sum_{i \ge j} w_{(i)}$ cho các giả thuyết còn lại, và chứng minh rằng thủ tục mới kiểm soát tỉ lệ sai lầm theo họ.
:::

## Cùng trao đổi

- Một thử nghiệm thuốc báo cáo $p = 0.049$ cho kết cục chính, và một thử nghiệm khác báo cáo $p = 0.051$. Một tờ báo gọi thuốc thứ nhất là thành công và thuốc thứ hai là thất bại. Bạn sẽ nói gì với người đọc?
- Một phòng thí nghiệm kiểm định một giả thuyết, không bác bỏ, thu thêm hai mươi giá trị, kiểm định lại, và dừng khi bác bỏ. Vì sao cách làm này nâng xác suất bác bỏ sai lên trên mức?
- Một nghiên cứu lớn bác bỏ $\mu = 0$ với giá trị ước lượng 0.03 có nên được báo cáo giống như một nghiên cứu nhỏ với giá trị ước lượng 0.5 và cùng giá trị p không?
