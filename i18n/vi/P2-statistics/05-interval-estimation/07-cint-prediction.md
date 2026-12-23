---
title: Dự báo và cỡ mẫu
source: content/P2-statistics/05-interval-estimation/07-cint-prediction.md
source_hash: "7f98d533"
translator: agent
reviewed_by: ""
---

Một khoảng tin cậy nói về một tham số. Một bệnh nhân đang cân nhắc loại thuốc thứ hai thì quan tâm đến số giờ ngủ thêm của một người, một biến ngẫu nhiên mới. Mục này đưa ra các khoảng cho một quan sát mới, rồi biến độ rộng của một khoảng thành một quy tắc chọn cỡ của một nghiên cứu.

::: definition def:cint-prediction-interval (Khoảng dự báo)
Cho $X_1, \ldots, X_n, X_{n+1}$ là i.i.d. với phân phối $P_\theta$, trong đó $X_{n+1}$ là một giá trị tương lai mà ta không thấy. Một **khoảng dự báo** với mức $1 - \alpha$ là một khoảng ngẫu nhiên $[L, U]$, tính từ $X_1, \ldots, X_n$, với
$$ P_\theta(L \le X_{n+1} \le U) \ge 1 - \alpha \quad \text{với mọi } \theta . $$
:::

::: lean def:cint-prediction-interval
:::

Cả $[L, U]$ và $X_{n+1}$ đều ngẫu nhiên. Xác suất tính đến hai nguồn sai số: sai số trong các giá trị ước lượng của phân phối, và độ tản mát của giá trị mới quanh trung bình của nó.

::: proposition prop:cint-prediction (Khoảng dự báo chuẩn)
Với một mẫu i.i.d. từ $\mathcal N(\mu, \sigma^2)$ với $n \ge 2$,
$$ \bar X_n \pm t_{n-1, \alpha/2} \, S_n \sqrt{1 + \frac1n} $$
là một khoảng dự báo cho $X_{n+1}$ với mức chính xác $1 - \alpha$.
:::

::: proof
Giá trị mới $X_{n+1}$ độc lập với $(\bar X_n, S_n^2)$, và $\bar X_n$ độc lập với $S_n^2$ (@thm:sdist-normal-sample). Vậy $X_{n+1} - \bar X_n$ có phân phối chuẩn với trung bình 0 và phương sai $\sigma^2 (1 + \frac1n)$, và nó độc lập với $\frac{(n-1)S_n^2}{\sigma^2} \sim \chi^2(n - 1)$. Theo @def:sdist-t,
$$ \frac{X_{n+1} - \bar X_n}{S_n \sqrt{1 + 1/n}} \sim t(n - 1) , $$
với mọi $\mu$ và $\sigma$. Biến cố $|\,\cdot\,| \le t_{n-1,\alpha/2}$ là biến cố trong phát biểu, và xác suất của nó là $1 - \alpha$.
:::

::: lean prop:cint-prediction
:::

::: example ex:cint-sleep-prediction (Một bệnh nhân mới)
Với các hiệu số giấc ngủ, $\bar x = 1.58$, $s = 1.230$, và $t_{9,0.025} = 2.262$. Khoảng dự báo 95 phần trăm cho số giờ ngủ thêm của một bệnh nhân mới là
$$ 1.58 \pm 2.262 \cdot 1.230 \cdot \sqrt{1.1} = 1.58 \pm 2.918 = [-1.34, 4.50] \text{ giờ} . $$
Khoảng tin cậy cho số giờ ngủ thêm trung bình là $[0.70, 2.46]$. Số giờ ngủ thêm trung bình chắc chắn dương, nhưng một bệnh nhân đơn lẻ có thể ngủ ít hơn với loại thuốc thứ hai.
:::

Khi $n$ tăng, khoảng tin cậy cho $\mu$ co lại về điểm $\mu$, trong khi khoảng dự báo dần tới $\mu \pm z_{\alpha/2} \sigma$, phần ở giữa của phân phối của một quan sát (@fig:cint-prediction). Nhiều dữ liệu hơn cho ta biết nhiều hơn về phân phối, nhưng chúng không thể làm cho một giá trị mới đơn lẻ bớt ngẫu nhiên.

::: figure fig:cint-prediction {fig=p2-cint-prediction width=1}
Nửa độ rộng của khoảng tin cậy 95 phần trăm $t_{n-1,0.025} \frac{\sigma}{\sqrt n}$ (màu nhấn) và của khoảng dự báo $t_{n-1,0.025} \, \sigma \sqrt{1 + \frac1n}$ (màu đậm) theo $n$, tính theo đơn vị $\sigma$, với $S_n$ được thay bằng $\sigma$. Đường thứ nhất dần tới 0, đường thứ hai dần tới $z_{0.025} = 1.96$ (nét đứt).
:::

::: pitfall pit:cint-prediction-normality (Một khoảng dự báo dựa vào hình dạng của phân phối)
Định lý giới hạn trung tâm cứu khoảng $t$ khi mẫu lớn và lấy từ một phân phối không chuẩn, nhưng nó không cứu được một khoảng dự báo. Khoảng này nói về một giá trị $X_{n+1}$, mà phân phối của nó không trở thành chuẩn khi $n$ tăng. Với một phân phối lệch, chẳng hạn thời gian chờ, khoảng chuẩn đặt sai số bằng nhau ở hai phía, trong khi các lần bỏ lỡ thật gần như rơi hết về một phía. Hãy dùng các phân vị của một mô hình đã khớp, hoặc các thống kê thứ tự của mẫu, thay cho $\pm t S$.
:::

## Cỡ của một mẫu

Trước một nghiên cứu, ta có thể chọn $n$ để khoảng có một nửa độ rộng $E$ cho trước. S22 gọi nửa độ rộng này là biên sai số.

::: proposition prop:cint-sample-size (Cỡ mẫu cho một độ rộng đã chọn)
1. Với trung bình của phân phối chuẩn có $\sigma$ đã biết, khoảng $\bar X_n \pm z_{\alpha/2} \frac{\sigma}{\sqrt n}$ có nửa độ rộng không quá $E$ khi và chỉ khi $n \ge \bigl( \frac{z_{\alpha/2} \sigma}{E} \bigr)^2$.
2. Với một tỉ lệ, khoảng Wald có nửa độ rộng không quá $E$ với mọi giá trị của $\hat p$ nếu $n \ge \bigl( \frac{z_{\alpha/2}}{2E} \bigr)^2$.
:::

::: proof
Phần 1 là bất đẳng thức $z_{\alpha/2} \frac{\sigma}{\sqrt n} \le E$, giải theo $n$. Với phần 2, $\hat p(1 - \hat p) \le \frac14$ với mọi $\hat p \in [0, 1]$, với dấu bằng tại $\frac12$, nên nửa độ rộng không quá $\frac{z_{\alpha/2}}{2\sqrt n}$, và ta áp dụng phần 1 với $\sigma = \frac12$.
:::

::: lean prop:cint-sample-size
:::

::: example ex:cint-poll (Một cuộc thăm dò và một phép thử pin)
Một cuộc thăm dò muốn có biên sai số 95 phần trăm là 3 điểm phần trăm. Phần 2 cho $n \ge \bigl(\frac{1.96}{0.06}\bigr)^2 = 1067.1$, vậy cần 1068 người. Đây là lý do nhiều cuộc thăm dò hỏi khoảng một nghìn người. Giảm biên sai số một nửa, còn 1.5 điểm, cần gấp bốn lần số người, tức 4269.

Ana muốn biết tuổi thọ trung bình của nhãn hiệu B với sai số trong vòng nửa giờ. Mẫu đầu tiên của cô gợi ý $\sigma \approx 1.3$ giờ, nhưng một phỏng đoán từ một mẫu nhỏ có thể thấp, nên cô lập kế hoạch với $\sigma = 2$. Phần 1 cho $n \ge \bigl(\frac{1.96 \cdot 2}{0.5}\bigr)^2 = 61.5$, vậy cần 62 viên pin. Vì $\sigma$ chưa biết, cô sẽ dùng khoảng $t$. Với $n$ gần 64, điểm $t_{n-1, 0.025}$ của nó vào khoảng 2.00, và $\bigl(\frac{2.00 \cdot 2}{0.5}\bigr)^2 = 64$, nên cô lấy 64 viên pin.
:::

Quy tắc $n \propto \frac{1}{E^2}$ là sự kiện chính về cỡ mẫu: mỗi chữ số chính xác thêm vào tốn gấp một trăm lần dữ liệu. Biên sai số của một cuộc thăm dò chỉ tính đến sai số ngẫu nhiên của việc lấy mẫu. Những người từ chối trả lời, hay một danh sách tên bỏ sót một phần tổng thể, gây ra những sai số mà không cỡ mẫu nào loại bỏ được.

::: check chk:cint-prediction
1. Một mẫu chuẩn cỡ 25 có $\bar x = 50$ và $s = 4$. Hãy đưa ra khoảng tin cậy 95 phần trăm cho $\mu$ và khoảng dự báo 95 phần trăm cho một giá trị mới, với $t_{24, 0.025} = 2.064$.
2. Cần bao nhiêu lần tung một đồng xu để có một khoảng 95 phần trăm cho $p$ với nửa độ rộng không quá 0.01?
3. Trong phần 1 của @prop:cint-sample-size, $n$ thay đổi thế nào nếu $\sigma$ tăng gấp đôi và $E$ tăng gấp đôi?
:::
