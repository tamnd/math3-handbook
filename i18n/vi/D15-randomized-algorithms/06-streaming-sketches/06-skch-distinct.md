---
title: "Đếm số phần tử phân biệt"
source: content/D15-randomized-algorithms/06-streaming-sketches/06-skch-distinct.md
source_hash: "43bd2ffa"
translator: agent
reviewed_by: ""
---

Một **bộ ước lượng số phần tử phân biệt** ước lượng $F_0$, số các phần tử xuất hiện trong luồng. Các phần tử lặp lại không được đếm hai lần, và một danh sách các phần tử đã thấy chiếm quá nhiều bộ nhớ. Ý tưởng là băm mỗi phần tử tới một số ngẫu nhiên trong $(0, 1)$. Các lần xuất hiện của một phần tử nhận cùng một số, nên luồng cho $m = F_0$ số ngẫu nhiên. Khi $m$ lớn, các số nhỏ nhất trong đó gần $0$, và độ lớn của chúng cho biết $m$.

Trong mục này, hàm băm là ngẫu nhiên hoàn toàn: các giá trị $h(1), \dots, h(n)$ độc lập và phân phối đều trên $(0, 1)$. Đây là một sự lý tưởng hóa. Một chương trình thực lưu một hạt giống có độ dài cố định, như trong @sec:skch-ams. Ở cuối mục, ta nói điều gì vẫn đúng với các giá trị độc lập từng đôi.

::: definition def:skch-kmv (Bản phác thảo $k$ giá trị nhỏ nhất) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Cho $k \ge 2$ và cho $h : [n] \to (0, 1)$ là một hàm băm. Bản phác thảo $k$ giá trị nhỏ nhất giữ $k$ giá trị phân biệt nhỏ nhất trong $h(a_1), \dots, h(a_j)$, sau mỗi phần tử $a_j$. Khi kết thúc, nếu nó giữ ít hơn $k$ giá trị, nó báo số các giá trị đó. Nếu không, nó báo $(k - 1)/V_{(k)}$, trong đó $V_{(k)}$ là giá trị lớn nhất mà nó giữ.
:::

Một lần cập nhật so sánh $h(a_j)$ với các giá trị đã lưu. Khi số giá trị đã lưu còn ít hơn $k$, một giá trị mới được thêm vào. Sau đó, một giá trị mới nhỏ hơn giá trị lớn nhất đã lưu thì thay thế giá trị lớn nhất ấy. Bản phác thảo giữ $k$ số. Nếu $m < k$, nó giữ cả $m$ giá trị, nên nó báo đúng $m$. Với xác suất $1$, các giá trị của các phần tử phân biệt là khác nhau, nên ta có thể bỏ qua các trường hợp bằng nhau.

::: example ex:skch-kmv (Bốn mươi phần tử)
Cho một luồng chứa $40$ phần tử phân biệt, và cho $h$ là hàm `SplitMix` của mã trong chương với khóa $6$, được ánh xạ vào $(0, 1)$. Mười giá trị nhỏ nhất là $0.012$, $0.034$, $0.056$, $0.121$, $0.122$, $0.143$, $0.153$, $0.199$, $0.203$ và $0.205$. Với $k = 8$, bản phác thảo giữ tám giá trị đầu, với $V_{(8)} = 0.1988$, và nó báo $7/0.1988 = 35.21$. @fig:skch-kmv cho thấy các giá trị này. Bốn mươi giá trị phân phối đều có khoảng $40x$ giá trị nhỏ hơn $x$, nên giá trị thứ tám ở gần $8/40 = 0.2$.
:::

::: figure fig:skch-kmv {fig=d15-skch-kmv width=0.85}
Các giá trị băm của $40$ phần tử trong @ex:skch-kmv, vẽ thành các chấm trên khoảng $(0, 1)$. $8$ giá trị nhỏ nhất là các chấm đặc, và đường thẳng đánh dấu $V_{(8)} = 0.1988$. Ước lượng là $7/V_{(8)} = 35.21$, so với giá trị thực $40$.
:::

Phân phối của $V_{(k)}$ là một phân phối beta (@def:beta-law). Chứng minh là một tổng lồng nhau.

::: proposition prop:skch-kmv-mean (Giá trị nhỏ thứ $k$) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Cho $U_1, \dots, U_m$ độc lập và phân phối đều trên $(0, 1)$, cho $1 \le k \le m$, và cho $V_{(k)}$ là giá trị nhỏ thứ $k$ trong chúng. Khi đó $V_{(k)} \sim \operatorname{Beta}(k, m - k + 1)$. Nếu $k \ge 2$ thì $\mathbb{E}[(k - 1)/V_{(k)}] = m$. Nếu $k \ge 3$ thì
$$
\mathrm{Var}\Bigl(\frac{k-1}{V_{(k)}}\Bigr) = \frac{m(m - k + 1)}{k - 2}
    \le \frac{m^2}{k - 2} .
$$
:::

::: proof
Cho $0 < x < 1$. Ta có $V_{(k)} \le x$ khi và chỉ khi ít nhất $k$ trong $m$ giá trị không vượt quá $x$. Số các giá trị như vậy có phân phối nhị thức với các tham số $m$ và $x$, nên
$$
\mathbb{P}(V_{(k)} \le x) = \sum_{j=k}^{m} \binom{m}{j} x^j (1-x)^{m-j} .
$$
Lấy đạo hàm từng số hạng, và dùng $j\binom{m}{j} = m\binom{m-1}{j-1}$ và $(m - j)\binom{m}{j} = m\binom{m-1}{j}$. Với $b_j = \binom{m-1}{j} x^j (1-x)^{m-1-j}$ khi $0 \le j \le m - 1$ và $b_m = 0$, đạo hàm là
$$
\sum_{j=k}^{m} m\,(b_{j-1} - b_j) = m\,(b_{k-1} - b_m)
    = m\binom{m-1}{k-1} x^{k-1} (1-x)^{m-k} .
$$
Theo phần 3 của @prop:cl-beta-function, $m\binom{m-1}{k-1} = 1/\mathrm{B}(k, m - k + 1)$. Vậy $V_{(k)}$ có mật độ của $\operatorname{Beta}(k, m - k + 1)$.

Đặt $\beta = m - k + 1$, và chú ý rằng $k - 1 + \beta = m$. Với $k \ge 2$, kỳ vọng của $1/V_{(k)}$ là tích phân của mật độ chia cho $x$, theo @thm:lotus. Khi đó phần 2 của @prop:cl-beta-function với $\alpha = k - 1$ cho
$$
\mathbb{E}\Bigl[\frac{1}{V_{(k)}}\Bigr]
    = \frac{\mathrm{B}(k - 1, \beta)}{\mathrm{B}(k, \beta)}
    = \frac{m}{k - 1} .
$$
Với $k \ge 3$, cùng bước đó với $\alpha = k - 2$ cho $\mathbb{E}[V_{(k)}^{-2}] = \frac{m}{k-1} \cdot \frac{m-1}{k-2}$. Do đó
$$
\mathrm{Var}\Bigl(\frac{k-1}{V_{(k)}}\Bigr)
    = \frac{(k-1)m(m-1)}{k-2} - m^2
    = \frac{m(m - k + 1)}{k - 2} .
$$
:::

::: theorem thm:skch-kmv (Số phần tử phân biệt với phép băm ngẫu nhiên hoàn toàn) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Cho $0 < \varepsilon < 1$ và $0 < \delta < 1$. Đặt $k = \lceil 4/\varepsilon^2 \rceil + 2$, và cho $g$ là số nguyên lẻ nhỏ nhất thỏa mãn $g \ge 8\ln(1/\delta)$. Chạy $g$ bản sao của bản phác thảo ở @def:skch-kmv với các hàm băm độc lập, ngẫu nhiên hoàn toàn, và cho $Y$ là trung vị của các giá trị báo của chúng. Khi đó
$$
\mathbb{P}\bigl(|Y - F_0| > \varepsilon F_0\bigr) \le \delta .
$$
:::

::: proof
Đặt $m = F_0$. Nếu $m < k$ thì mỗi bản sao báo $m$, và $Y = m$. Cho $m \ge k$. Các giá trị của $m$ phần tử phân biệt độc lập và phân phối đều, và các giá trị khác không quan trọng, nên @prop:skch-kmv-mean áp dụng cho mỗi bản sao. Giá trị báo của nó có trung bình $m$ và phương sai nhiều nhất là $m^2/(k-2) \le \varepsilon^2 m^2/4$. Theo bất đẳng thức Chebyshev (@thm:chebyshev-inequality), một bản sao lệch hơn $\varepsilon m$ với xác suất nhiều nhất là $1/4$. Các bản sao độc lập, nên @prop:bins-median-trick với $\theta = m$ và $2k' + 1 = g$ cho cận $e^{-g/8} \le \delta$.
:::

## Với ít bit ngẫu nhiên hơn

Một hàm ngẫu nhiên hoàn toàn trên $[n]$ không thể được lưu trong bộ nhớ nhỏ. Bây giờ chỉ giả sử các giá trị $h(i)$ phân phối đều trên $(0, 1)$ và độc lập từng đôi. Khi đó phân phối beta không nhất thiết đúng, và $(k - 1)/V_{(k)}$ không nhất thiết có trung bình $m$. Việc đếm các giá trị nằm dưới một ngưỡng vẫn dùng được, nhờ mômen bậc hai.

Với $0 < t < 1$, cho $X_t$ là số các phần tử phân biệt $i$ có $h(i) \le t$. Nó là tổng của $m$ biến chỉ thị độc lập từng đôi có trung bình $t$. Vậy $\mathbb{E}X_t = mt$, và theo @prop:indep-variance-pairwise, $\mathrm{Var}X_t = mt(1-t) \le mt$. Xét giá trị báo $k/V_{(k)}$. Ta dùng nó thay cho $(k-1)/V_{(k)}$ vì nó làm cho các ngưỡng $t_1$ và $t_2$ đơn giản; giá trị báo $(k-1)/V_{(k)}$ cho cùng cận đó với $k - 1$ thay cho $k$. Đặt $t_1 = k/((1+\varepsilon)m)$. Khi đó $k/V_{(k)} \ge (1 + \varepsilon)m$ nghĩa là $V_{(k)} \le t_1$, tức là $X_{t_1} \ge k = (1+\varepsilon)\mathbb{E}X_{t_1}$. Theo @eq:smm-concentration của @thm:smm-second-moment,
$$
\mathbb{P}\Bigl(\frac{k}{V_{(k)}} \ge (1+\varepsilon)m\Bigr)
    \le \frac{\mathrm{Var}X_{t_1}}{\varepsilon^2(\mathbb{E}X_{t_1})^2}
    \le \frac{1}{\varepsilon^2 m t_1}
    = \frac{1+\varepsilon}{\varepsilon^2 k} .
$$
Tương tự, với $t_2 = k/((1-\varepsilon)m)$, giá trị báo nhiều nhất là $(1 - \varepsilon)m$ chỉ khi $X_{t_2} < k$, và điều này có xác suất nhiều nhất là $(1-\varepsilon)/(\varepsilon^2 k)$. Nếu $t_2 \ge 1$ thì nó có xác suất $0$. Vậy giá trị báo lệch theo một thừa số nằm ngoài $(1 - \varepsilon, 1 + \varepsilon)$ với xác suất nhiều nhất là $2/(\varepsilon^2 k)$. Số này nhiều nhất là $1/4$ khi $k \ge 8/\varepsilon^2$, và mẹo trung vị kết thúc như trước.

Vậy tính độc lập từng đôi làm mất một thừa số khoảng $2$ trong $k$ và làm mất trung bình chính xác, nhưng không làm mất dạng của cận. Các giá trị độc lập từng đôi trên một lưới gồm $M$ điểm trong $(0, 1)$ đến từ các đa thức bậc nhất của @prop:hash-polynomial, trên một trường có $M \ge n$ phần tử, chẳng hạn $\mathbb{F}_p$ với một số nguyên tố $p = M$. Hạt giống của chúng có $2\lceil \log_2 M \rceil$ bit. Ở đây ta không phân tích việc làm tròn vào một lưới như vậy.

::: check chk:skch-distinct

1. Một bản sao của bản phác thảo với $k = 8$ giữ các giá trị mà giá trị lớn nhất là $0.01$. Nó báo số nào?
2. Vì sao bản phác thảo báo đúng $F_0$ khi $F_0 < k$?
3. Bước nào trong chứng minh của @thm:skch-kmv cần các giá trị băm ngẫu nhiên hoàn toàn?
:::
