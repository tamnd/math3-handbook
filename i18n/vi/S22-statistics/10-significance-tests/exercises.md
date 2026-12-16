---
title: Bài tập
source: content/S22-statistics/10-significance-tests/exercises.md
source_hash: "be902826"
translator: agent
reviewed_by: ""
---

::: exercise exr:tst-state {level=1}
Hãy viết $H_0$ và $H_a$ cho mỗi câu hỏi. Cho biết phép kiểm định là một phía hay hai phía. (a) Một con xúc xắc có ra mặt sáu nhiều hơn một lần trong sáu lần không? (b) Chiều cao trung bình của học sinh một trường có khác 165 cm không? (c) Có ít hơn một nửa số cử tri của một thị trấn ủng hộ một con đường mới không?
:::

::: exercise exr:tst-read-p {level=1}
Một phép kiểm định cho $H_0\colon p = 0.5$ cho giá trị p bằng 0.08. Những phát biểu nào sau đây là đúng? (a) Nếu $p = 0.5$, một kết quả ít nhất cũng cực đoan như kết quả của ta xuất hiện xấp xỉ 8 lần trong 100. (b) Có xác suất 8% để $p = 0.5$. (c) Kết quả có ý nghĩa ở mức 0.05. (d) Kết quả có ý nghĩa ở mức 0.10.
:::

::: exercise exr:tst-z-compute {level=1}
Một mẫu ngẫu nhiên 900 người lớn cho thấy 315 người trong số đó đọc báo mỗi ngày. Hãy tính thống kê $z$ cho $H_0\colon p = 0.4$.
:::

::: exercise exr:tst-sides-p {level=1}
Một phép kiểm định cho $z = 1.5$. Hãy tìm giá trị p một phía cho $H_a\colon p > p_0$ và giá trị p hai phía. Có giá trị nào có ý nghĩa ở mức 5% không?
:::

::: exercise exr:tst-level-decide {level=1}
Bốn nghiên cứu cho các giá trị p 0.003, 0.04, 0.06 và 0.3. Những giá trị nào có ý nghĩa ở mức 0.05? Những giá trị nào có ý nghĩa ở mức 0.01?
:::

::: exercise exr:tst-errors-name {level=1}
Một thiết bị báo khói kiểm định $H_0$: “không có cháy”. Hãy mô tả một sai lầm loại I và một sai lầm loại II của thiết bị báo khói. Sai lầm nào tệ hơn?
:::

::: exercise exr:tst-tea-six {level=2}
Một người nếm nhận 6 tách, 3 tách cho sữa trước, theo một thứ tự ngẫu nhiên, và phải chọn ra 3 tách cho sữa trước. Hãy tìm xác suất dưới $H_0$ của mỗi số tách tìm được $k = 0, 1, 2, 3$. Cách bố trí này có bao giờ cho một kết quả có ý nghĩa ở mức 0.05 không?
:::

::: exercise exr:tst-dice {level=2}
Một con xúc xắc được gieo 600 lần và ra mặt sáu 120 lần. Hãy kiểm định $H_0\colon p = \frac16$ với $H_a\colon p > \frac16$. Tìm $z$ và giá trị p.
:::

::: exercise exr:tst-mean-test {level=2}
Một mẫu ngẫu nhiên 100 viên pin có tuổi thọ trung bình $\bar{x} = 52.1$ giờ với $s = 8$ giờ. Nhà sản xuất khẳng định $\mu = 50$. Hãy kiểm định khẳng định đó bằng một kiểm định hai phía, và cho biết giá trị p.
:::

::: exercise exr:tst-interval-test {level=2}
Một khoảng tin cậy 95% cho một trung bình, từ một mẫu lớn, là từ 3.2 đến 4.8. Với giá trị nào trong các giá trị 3.0, 3.5, 4.0 và 5.0 thì một kiểm định hai phía ở mức 5% bác bỏ $H_0\colon \mu = \mu_0$? Hãy dùng @thm:tst-duality.
:::

::: exercise exr:tst-restate {level=2}
Hãy viết lại bằng lời của bạn câu hiểu giá trị p ở Mục 2. Rồi giải thích mỗi phát biểu sau sai ở đâu. (a) “Giá trị p là xác suất để kết quả là do ngẫu nhiên.” (b) “Một giá trị p bằng 0.2 chứng minh rằng $H_0$ đúng.”
:::

::: exercise exr:tst-power-200 {level=2}
Với phép kiểm định đồng xu của @ex:tst-power-coin với $n = 200$ lần tung, hãy tìm ngưỡng cắt cho $\hat{p}$ và lực tại $p = 0.6$. So sánh với @fig:tst-power-n.
:::

::: exercise exr:tst-many-10 {level=2}
Một công ty kiểm định 10 quảng cáo mới so với quảng cáo cũ, mỗi phép ở mức 0.05, và các phép kiểm định là độc lập. Nếu không quảng cáo mới nào tốt hơn, xác suất để có ít nhất một phép kiểm định có ý nghĩa là bao nhiêu? Mức nào cho mỗi phép kiểm định làm xác suất này xấp xỉ 0.05?
:::

::: exercise exr:tst-big-n {level=2}
Hai đồng xu đều cho $\hat{p} = 0.51$, đồng thứ nhất sau 100 lần tung và đồng thứ hai sau 10 000 lần tung. Hãy tính $z$ và giá trị p hai phía cho $H_0\colon p = 0.5$ với mỗi đồng xu. Giải thích sự khác biệt.
:::

::: exercise exr:tst-t-small {level=2}
Năm chai có thể tích 498, 502, 497, 495 và 498 ml. Hãy kiểm định $H_0\colon \mu = 500$ bằng một kiểm định $t$ hai phía ở mức 5%. Dùng $t^{*} = 2.776$ cho 4 bậc tự do.
:::

::: exercise exr:tst-duality-level {level=3}
Cho $0 < C < 1$, và cho $z^{*} > 0$ thỏa mãn $\Phi(z^{*}) = \frac{1 + C}{2}$. Hãy chứng minh rằng kiểm định hai phía ở mức $1 - C$ có ý nghĩa khi và chỉ khi $\mu_0$ nằm ngoài khoảng $\bar{x} \pm z^{*}\operatorname{SE}$.
:::

::: exercise exr:tst-half {level=3}
Hãy chứng minh rằng nếu $z > 0$ thì giá trị p một phía cho $H_a\colon p > p_0$ bằng một nửa giá trị p hai phía. Giá trị p một phía bằng bao nhiêu khi $z < 0$?
:::

::: exercise exr:tst-tea-general {level=3}
Một người nếm nhận $2m$ tách, $m$ tách cho sữa trước, và phải chọn ra $m$ tách cho sữa trước. Hãy chứng minh rằng xác suất dưới $H_0$ để tìm được tất cả các tách đó là $\frac{1}{\binom{2m}{m}}$. Tìm $m$ nhỏ nhất để xác suất này nhỏ hơn 0.01.
:::

::: exercise exr:tst-bonferroni {level=3}
Thực hiện $k$ phép kiểm định, không nhất thiết độc lập, mỗi phép có xác suất $\alpha$ mắc sai lầm loại I, và cho mọi giả thuyết không đều đúng. Hãy chứng minh rằng xác suất có ít nhất một kết quả có ý nghĩa nhiều nhất là $k\alpha$. Dùng $P(A \text{ hoặc } B) \le P(A) + P(B)$.
:::

::: exercise exr:tst-power-grow {level=3}
Trong phép kiểm định đồng xu của Mục 5 với $n$ lần tung, hãy chứng tỏ rằng lực tại $p = 0.6$ là $1 - \Phi(w)$ với
$$ w = \frac{0.5 + 1.645\sqrt{0.25/n} - 0.6}{\sqrt{0.24/n}} = \frac{0.8225}{\sqrt{0.24}} - \frac{0.1\sqrt{n}}{\sqrt{0.24}} . $$
Từ đó suy ra rằng lực tăng theo $n$ và tiến gần 1 bao nhiêu cũng được.
:::

::: exercise exr:tst-arbuthnot-ex {level=4 source=arbuthnot1710}
Lập luận của Arbuthnot giả định rằng 82 năm là độc lập và rằng mỗi năm có xác suất $\frac12$ để có nhiều bé trai hơn. Thay vào đó, giả sử rằng trong mỗi năm, số bé trai trong $N$ ca sinh có phân phối nhị thức với $p = \frac12$. Với $N = 10\,000$ ca sinh mỗi năm, hãy tính xác suất để trong một năm số bé trai nhiều hơn số bé gái. Rồi thảo luận xem dữ liệu của Arbuthnot bác bỏ phần nào của $H_0$.
:::

::: exercise exr:tst-fisher-tea {level=4 source=fisher1935}
Cách bố trí của Fisher đưa cho người nếm 8 tách và cho người nếm biết rằng mỗi loại có 4 tách. Một cách bố trí khác tung một đồng xu cho mỗi tách trong 8 tách để chọn loại, và người nếm gọi tên loại của từng tách. Dưới $H_0$, hãy tìm xác suất để người nếm gọi đúng cả 8 tách trong cách bố trí thứ hai. Cách bố trí nào nhạy hơn, và mỗi cách có những nhược điểm gì?
:::

::: exercise exr:tst-neyman {level=4 source=neyman1933}
Với phép kiểm định đồng xu có $n = 100$ và $H_a\colon p > 0.5$, hãy so sánh hai quy tắc ở mức 0.05: quy tắc một phía “bác bỏ khi $z > 1.645$” và quy tắc hai phía “bác bỏ khi $|z| > 1.96$”. Tính lực của mỗi quy tắc tại $p = 0.6$. Giải thích vì sao Neyman và Pearson ưa quy tắc thứ nhất cho giả thuyết đối này.
:::

## Cùng trao đổi

1. Hãy giải thích cho một người bạn chưa đọc chương này rằng một giá trị p bằng 0.01 có nghĩa là gì. Dùng phép thử trà, và đừng nói “xác suất để $H_0$ đúng”.
2. Một số nhà khoa học muốn thôi dùng cụm từ “có ý nghĩa thống kê” và ngưỡng 0.05. Hãy đưa ra một lý do ủng hộ ngưỡng đó và một lý do phản đối nó.
3. Dự án. Hãy tìm một bản tin về một nghiên cứu gọi một kết quả là “có ý nghĩa”. Tìm cỡ mẫu, độ lớn của hiệu ứng và, nếu được, giá trị p hoặc một khoảng tin cậy. Quyết định xem hiệu ứng có quan trọng không, và xem nghiên cứu có thể đã chạy nhiều phép kiểm định không.
