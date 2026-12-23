---
title: Kiểm định dấu
source: content/P2-statistics/08-rank-permutation-tests/02-perm-sign.md
source_hash: "5ec74101"
translator: agent
reviewed_by: ""
---

Kiểm định đơn giản nhất của chương này đếm các dấu. Nó kiểm định một [[median|trung vị]], nó chỉ cần một phân phối liên tục, và đảo ngược nó cho một khoảng tin cậy cho trung vị từ hai [[sample-order-statistic|thống kê thứ tự]] (@def:desc-order-statistics).

## Kiểm định

Cho $X_1, \dots, X_n$ là một mẫu i.i.d. từ một phân phối liên tục $F$ với trung vị $m$, nên $F(m) = \frac12$. Để kiểm định giả thuyết $H_0 : m = m_0$, ta đếm các giá trị lớn hơn $m_0$:
$$ S = \#\{i : X_i > m_0\} . $$
Dưới $H_0$, mỗi $X_i$ lớn hơn $m_0$ với xác suất $\frac12$, một cách độc lập, nên $S$ có [[binomial-distribution|phân phối nhị thức]] $\operatorname{Bin}(n, \frac12)$ (@def:binomial). Phân phối này không phụ thuộc vào $F$.

::: definition def:perm-sign-test (Kiểm định dấu)
**Kiểm định dấu** của $H_0 : m = m_0$ bác bỏ khi giá trị của $S$ ở xa $\frac n2$. Với một số đếm quan sát được $s$, và $K \sim \operatorname{Bin}(n, \frac12)$, [[p-value|giá trị p]] hai phía của nó là
$$ p = \min\bigl(1, \, 2 \min\{P(K \le s), P(K \ge s)\}\bigr) . $$
Các giá trị bằng $m_0$ bị loại bỏ, và $n$ là số giá trị còn lại.
:::

::: lean def:perm-sign-test
:::

Một phân phối liên tục cho các giá trị bằng $m_0$ với xác suất 0, nhưng dữ liệu đã làm tròn thì có, và loại bỏ chúng là quy ước thông thường.

::: example ex:perm-sleep-sign (Dữ liệu giấc ngủ)
Mười hiệu số của dữ liệu giấc ngủ (@ex:desc-sleep-data) là 1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6 và 1.4 giờ. Thuốc có làm thay đổi trung vị của giấc ngủ không, với $m_0 = 0$? Một giá trị bằng 0 và bị loại bỏ. Cả chín giá trị còn lại đều dương, nên $s = 9$ với $n = 9$, và
$$ p = 2 \, P(K \ge 9) = 2 \cdot 2^{-9} = 0.0039 . $$
[[t-test|Kiểm định t]] của Chương 6 (@prop:hyt-t-test) dùng $\bar x = 1.58$ và $s/\sqrt{n} = 0.389$, nên $t = 4.06$ với 9 bậc tự do và $p = 0.0028$. Kiểm định dấu dùng ít dữ liệu hơn, chỉ các dấu, mà vẫn bác bỏ ở mức 0.01.
:::

Một trong những lập luận loại này cổ nhất từng được in là một kiểm định dấu. Trong mỗi năm của 82 năm từ 1629 đến 1710, sổ sách ở London ghi nhận số bé trai sinh ra nhiều hơn số bé gái. Nếu mỗi năm là một lần tung đồng xu cân đối, điều này có xác suất $2^{-82} \approx 2 \times 10^{-25}$, và Arbuthnot kết luận rằng sự ngẫu nhiên không thể giải thích điều đó [@arbuthnot1710].

Với $n$ lớn, phân phối nhị thức gần với phân phối chuẩn, và $P(K \le s) \approx \Phi\bigl((s + \frac12 - \frac n2)/\frac{\sqrt n}{2}\bigr)$ với hiệu chỉnh liên tục của @prop:normal-approximation-binomial.

@fig:perm-sign cho thấy phân phối dưới giả thuyết không với $n = 20$. Kiểm định bác bỏ khi $S \le 5$ hoặc $S \ge 15$ có mức $2 \, P(K \le 5) = 0.041$. Thêm 6 và 14 vào [[rejection-region|miền bác bỏ]] cho mức 0.115. Không miền nào có mức đúng bằng 0.05.

::: figure fig:perm-sign {fig=p2-perm-sign width=0.68}
Phân phối $\operatorname{Bin}(20, \frac12)$ dưới giả thuyết không của số đếm dấu. Các cột đậm, $S \le 5$ và $S \ge 15$, tạo thành miền bác bỏ của kiểm định ở mức 0.041.
:::

::: pitfall pit:perm-discrete-level (Một phân phối rời rạc có ít mức)
Một kiểm định dựa trên một thống kê rời rạc chỉ đạt được một vài mức. Khi được yêu cầu mức 0.05, kiểm định dấu với $n = 20$ làm việc ở mức 0.041, và với $n = 9$ các mức gần 0.05 là 0.039 và 0.180. Hãy báo cáo mức chính xác, hoặc giá trị p, và đừng khẳng định mức 0.05 khi kiểm định không có mức đó.
:::

## Một khoảng tin cậy cho trung vị

Đảo ngược kiểm định: tập các $m_0$ mà kiểm định dấu không bác bỏ là một khoảng giữa hai thống kê thứ tự.

::: proposition prop:perm-sign-interval (Một khoảng cho trung vị)
Cho $X_1, \dots, X_n$ là một mẫu i.i.d. từ một phân phối liên tục với trung vị $m$, cho $K \sim \operatorname{Bin}(n, \frac12)$, và cho $1 \le k \le \frac n2$. Khi đó
$$ P\bigl(X_{(k)} \le m \le X_{(n+1-k)}\bigr) = 1 - 2 \, P(K \le k - 1) . $$
:::

::: proof
Khoảng bỏ lỡ $m$ ở bên trái khi $X_{(k)} > m$, điều xảy ra khi có ít hơn $k$ giá trị không vượt quá $m$. Số giá trị không vượt quá $m$ có phân phối $\operatorname{Bin}(n, F(m)) = \operatorname{Bin}(n, \frac12)$, nên biến cố này có xác suất $P(K \le k - 1)$. Khoảng bỏ lỡ $m$ ở bên phải khi $X_{(n+1-k)} < m$, điều xảy ra khi có ít hơn $k$ giá trị ít nhất bằng $m$. Vì $P(X_i \ge m) = \frac12$ với một phân phối liên tục, biến cố này có cùng xác suất. Hai biến cố rời nhau, vì $X_{(k)} \le X_{(n+1-k)}$. Vậy khoảng bỏ lỡ $m$ với xác suất $2 \, P(K \le k - 1)$.
:::

::: lean prop:perm-sign-interval
:::

[[coverage-probability|Xác suất phủ]] (@def:cint-coverage) là như nhau với mọi phân phối liên tục, và ta có thể tính chính xác nó với mọi $n$.

::: example ex:perm-sleep-median (Trung vị số giờ ngủ tăng thêm)
Các hiệu số giấc ngủ đã sắp xếp là 0.0, 0.8, 1.0, 1.2, 1.3, 1.3, 1.4, 1.8, 2.4, 4.6. Với $n = 10$ và $k = 2$, $P(K \le 1) = \frac{11}{1024}$, nên $[x_{(2)}, x_{(9)}] = [0.8, 2.4]$ là một khoảng cho trung vị với độ tin cậy $1 - \frac{22}{1024} = 0.979$. Với $k = 3$, $P(K \le 2) = \frac{56}{1024}$, và $[1.0, 1.8]$ có độ tin cậy 0.891. Không cặp thống kê thứ tự nào cho đúng 0.95.
:::

::: check chk:perm-sign
1. Trong 12 phép đo ghép cặp, 10 hiệu số dương và 2 hiệu số âm. Tìm giá trị p hai phía của kiểm định dấu.
2. Với $n = 5$, độ tin cậy của $[X_{(1)}, X_{(5)}]$ như một khoảng cho trung vị là bao nhiêu?
3. Vì sao kiểm định dấu của $m_0 = 0$ cho dữ liệu giấc ngủ dùng $n = 9$ mà không dùng $n = 10$?
:::
