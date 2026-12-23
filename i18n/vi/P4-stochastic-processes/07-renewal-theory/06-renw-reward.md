---
title: Đổi mới có thưởng và các quá trình tái sinh
source: content/P4-stochastic-processes/07-renewal-theory/06-renw-reward.md
source_hash: "083e59aa"
translator: agent
reviewed_by: ""
---

Chiếc đèn tốn bao nhiêu mỗi năm? Câu trả lời chỉ cần hai giá trị trung bình, một cho chi phí và một cho độ dài của một chu kỳ.

## Phần thưởng

::: theorem thm:renw-reward (Định lý đổi mới có thưởng) {lean="none: chứng minh cần giới hạn hầu chắc chắn của số lần đổi mới chia cho thời gian và đẳng thức Wald cho phần kỳ vọng, mà Lean chưa có"}
Cho $(X_n, Y_n)$, $n \ge 1$, là các cặp i.i.d., trong đó các $X_n > 0$ là các khoảng cách của một quá trình đổi mới với $\mu < \infty$, và $\mathbb{E}|Y_1| < \infty$. Gọi $C_t = \sum_{n \le N_t} Y_n$ là phần thưởng của các chu kỳ đã hoàn tất tới thời điểm $t$. Khi đó
$$ \frac{C_t}{t} \to \frac{\mathbb{E}[Y_1]}{\mu} \quad \text{hầu chắc chắn, và} \quad \frac{\mathbb{E}[C_t]}{t} \to \frac{\mathbb{E}[Y_1]}{\mu} . $$ {#eq:renw-reward}
Đây là **định lý đổi mới có thưởng**.
:::

::: proof
*Hầu chắc chắn.* Ta viết $C_t / t = (C_t / N_t) \cdot (N_t / t)$ khi $N_t \ge 1$. Khi $t \to \infty$, $N_t \to \infty$ qua các số nguyên, nên thừa số thứ nhất tiến tới $\mathbb{E}[Y_1]$ theo luật mạnh số lớn. Thừa số thứ hai tiến tới $1/\mu$ theo @eq:renw-rate.

*Theo trung bình.* Gọi $\mathcal{G}_n$ là $\sigma$-đại số của $n$ cặp đầu tiên. Đối với nó, $N_t + 1$ là một thời điểm dừng có trung bình hữu hạn, nên đẳng thức Wald cho các $Y_n$ cho $\mathbb{E}[C_t] + \mathbb{E}[Y_{N_t + 1}] = \mathbb{E}[Y_1] \, (U(t) + 1)$. Theo @thm:renw-elementary, chỉ cần chứng minh $\mathbb{E}|Y_{N_t + 1}| / t \to 0$. Như trong @eq:renw-age-z,
$$ \mathbb{E}|Y_{N_t + 1}| = \mathbb{E}\Big[\sum_{n=0}^{N_t} z(t - S_n)\Big] , \qquad z(s) = \mathbb{E}\big[|Y_1| \, \mathbf{1}_{\{X_1 > s\}}\big] . $$
Hàm $z$ giảm, không vượt quá $\mathbb{E}|Y_1|$, và tiến tới $0$ theo định lý hội tụ bị trội. Cho trước $\varepsilon > 0$, chọn $b$ với $z(b) \le \varepsilon$. Các số hạng với $t - S_n \ge b$ đóng góp không quá $\varepsilon (1 + U(t))$. Các số hạng còn lại có $S_n \in (t - b, t]$, và theo @eq:renw-window chúng đóng góp không quá $\mathbb{E}|Y_1| \, (2 + U(b))$. Chia cho $t$: giới hạn trên không vượt quá $\varepsilon / \mu$, với mỗi $\varepsilon > 0$.
:::

Hai biến $X_n$ và $Y_n$ của cùng một cặp có thể phụ thuộc nhau. Khoảng cách phủ $t$ không phải là điển hình, nên nói chung $\mathbb{E}[Y_{N_t + 1}]$ khác $\mathbb{E}[Y_1]$, nhưng một chu kỳ này không quan trọng về lâu dài.

::: example ex:renw-replacement (Thay bóng đèn trước khi nó hỏng)
Một lần bóng đèn hỏng tốn $5$ đơn vị, vì phải có người đến ngay. Một lần thay theo kế hoạch tốn $1$ đơn vị. Quy tắc là thay mỗi bóng đèn khi nó hỏng hoặc khi nó đạt tuổi $c$, tùy điều nào đến trước. Một chu kỳ có độ dài $\min(X, c)$, và chi phí của nó là $1$ nếu $X > c$, là $5$ trong trường hợp còn lại. Với các tuổi thọ gamma, $\mathbb{P}(X > c) = (1 + c) e^{-c}$ và $\mathbb{E}[\min(X, c)] = 2 - (2 + c) e^{-c}$, nên chi phí cho mỗi nghìn giờ là
$$ \frac{5 - 4 (1 + c) e^{-c}}{2 - (2 + c) e^{-c}} . $$ {#eq:renw-replacement}
Khi không có các lần thay theo kế hoạch, tức là $c = \infty$, chi phí là $\frac52$. Giá trị nhỏ nhất là $2.265$ tại $c \approx 1.305$, tiết kiệm được $9$ phần trăm. Với các tuổi thọ mũ, thay theo kế hoạch không bao giờ có lợi, vì một bóng đèn cũ tốt như một bóng đèn mới (@exr:renw-replace-exponential).
:::

## Các quá trình tái sinh

Nhiều phần thưởng tăng theo thời gian, chẳng hạn thời gian mà một hàng đợi trống. Khái niệm tiếp theo bao quát một quá trình mà quỹ đạo được cắt thành các mảnh i.i.d.

::: definition def:renw-regenerative (Quá trình tái sinh)
Cho $(Q_t)_{t \ge 0}$ là một quá trình nhận giá trị trong một không gian đo được $E$, với $(t, \omega) \mapsto Q_t(\omega)$ đo được. Nó là một **quá trình tái sinh** nếu có một quá trình đổi mới $(S_n)$ sao cho các chu kỳ
$$ \big( X_n, \ (Q_{S_{n-1} + s})_{0 \le s < X_n} \big) , \quad n \ge 1 , $$
là i.i.d. Các thời điểm $S_n$ là các *thời điểm tái sinh* của nó.
:::

::: lean def:renw-regenerative
:::

Tuổi $A_t$ và thời gian còn lại $R_t$ là các quá trình tái sinh. Một xích hồi quy dương xuất phát từ $x$, vẽ như một hàm bậc thang của thời gian, cũng vậy: các chu kỳ là các chuyến đi của nó (@prop:cmc-excursions-iid).

::: proposition prop:renw-regenerative (Tỉ lệ thời gian về lâu dài) {lean="none: chứng minh dựa vào định lý đổi mới có thưởng, mà Lean chưa có"}
Cho $(Q_t)$ là quá trình tái sinh với $\mu < \infty$, và cho $g : E \to \mathbb{R}$ đo được với $\mathbb{E}\big[\int_0^{X_1} |g(Q_s)| \, ds\big] < \infty$. Khi đó
$$ \frac1t \int_0^t g(Q_s) \, ds \to \frac1\mu \, \mathbb{E}\Big[ \int_0^{X_1} g(Q_s) \, ds \Big] \quad \text{hầu chắc chắn} . $$ {#eq:renw-regenerative}
Với $g = \mathbf{1}_B$, tỉ lệ thời gian ở trong $B$ tiến tới thời gian trung bình ở trong $B$ trong một chu kỳ chia cho $\mu$.
:::

::: proof
Cho $g \ge 0$, và đặt $Y_n = \int_{S_{n-1}}^{S_n} g(Q_s) \, ds$. Các cặp $(X_n, Y_n)$ là i.i.d., và $\int_0^t g(Q_s) \, ds$ nằm giữa $C_t = Y_1 + \cdots + Y_{N_t}$ và $C_t + Y_{N_t + 1}$. Theo @thm:renw-reward, $C_t / t \to \mathbb{E}[Y_1]/\mu$. Vì trung bình của các $Y_n$ hội tụ nên $Y_n / n \to 0$ hầu chắc chắn, do đó $Y_{N_t + 1}/t \to 0$. Với $g$ tổng quát, ta xét phần dương và phần âm.
:::

@fig:renw-reward minh họa một ví dụ. Ở đây phân phối của $X$ có thể có dạng lưới.

::: figure fig:renw-reward {fig=p4-renw-reward width=1.0 panels=2}
Một người phục vụ lần lượt làm việc và nghỉ, một quá trình tái sinh. (a) Quỹ đạo, bằng $1$ khi người phục vụ làm việc, với một lần tái sinh ở đầu mỗi giai đoạn làm việc. Các vùng tô đậm là các phần thưởng $Y_n$. (b) Tỉ lệ thời gian làm việc tới $t$, với giới hạn $\frac{2}{3}$, cho thời gian làm việc có trung bình $2$ và thời gian nghỉ có trung bình $1$.
:::

::: example ex:renw-time-averages (Nghịch lý kiểm tra không cần phân phối giới hạn)
Lấy $Q_t = R_t$ và $g(r) = r$. Trong một chu kỳ độ dài $X$, thời gian còn lại giảm từ $X$ về $0$, và diện tích dưới nó là $\frac12 X^2$. Vậy khi $\mathbb{E}[X^2] < \infty$, trung bình $\frac1t \int_0^t R_s \, ds$ tiến tới $\mathbb{E}[X^2]/(2\mu)$ hầu chắc chắn. Với các trận động đất của Mục 7.1, có thể đọc cùng diện tích này từ dữ liệu. Lấy trung bình trên mọi thời điểm giữa trận đầu tiên và trận cuối cùng, thời gian chờ tới trận kế tiếp là $\sum X_n^2 / (2 \sum X_n) = 25.81$ ngày. Con số này dài hơn khoảng cách trung bình $23.79$ ngày.
:::

::: check chk:renw-reward
1. Một chiếc máy làm việc trong một khoảng thời gian có trung bình 9 ngày, sau đó được sửa trong một khoảng thời gian có trung bình 1 ngày. Nó làm việc trong tỉ lệ thời gian bao nhiêu? Ở đây cái gì phải là i.i.d.?
2. Hãy tìm tỉ lệ thời gian về lâu dài mà bóng đèn trong chiếc đèn có tuổi lớn hơn 1, và so sánh với @chk:renw-age.
3. Một chiếc taxi kiếm được $Y_n$ trong chuyến đi thứ $n$, chuyến này mất thời gian $X_n$. Thu nhập mỗi giờ có phải là trung bình của $Y_n / X_n$ không?
:::
