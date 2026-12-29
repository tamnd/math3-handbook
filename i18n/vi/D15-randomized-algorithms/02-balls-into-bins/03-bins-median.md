---
title: "Mẹo trung vị"
source: content/D15-randomized-algorithms/02-balls-into-bins/03-bins-median.md
source_hash: "3035384a"
translator: agent
reviewed_by: ""
---

Nhiều thuật toán ngẫu nhiên hóa cho một ước lượng tốt với một xác suất cố định, chẳng hạn $\frac{3}{4}$. Giả sử ta cần xác suất sai là $10^{-6}$. Ta chạy thuật toán nhiều lần với các đồng xu độc lập rồi gộp các câu trả lời. Trung bình của các câu trả lời là một cách gộp kém, vì chỉ một câu trả lời sai rất xa có thể kéo trung bình đi xa. Trung vị là một cách tốt. Nó chỉ xấu nếu nhiều câu trả lời xấu, và một cận Chernoff làm cho điều đó khó xảy ra.

Gọi $\theta$ là số cần ước lượng, cho $\varepsilon > 0$, và gọi một ước lượng $Z$ là tốt nếu $|Z - \theta| \le \varepsilon$. Với một số lẻ $2k + 1$ số thực, trung vị là số nhỏ thứ $(k + 1)$ trong chúng, tính cả lặp lại. **Mẹo trung vị** thay một ước lượng bằng trung vị của $2k + 1$ bản sao độc lập.

::: proposition prop:bins-median-trick (Mẹo trung vị) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Cho $\theta$ là một số thực, $\varepsilon > 0$ và $k \ge 0$ là một số nguyên. Cho $Z_1, \dots, Z_{2k+1}$ là các biến ngẫu nhiên độc lập với $\mathbb{P}(|Z_j - \theta| > \varepsilon) \le \frac{1}{4}$ với mỗi $j$, và gọi $M$ là trung vị của chúng. Khi đó

$$ \mathbb{P}(|M - \theta| > \varepsilon) \le e^{-(2k+1)/8} . $$ {#eq:bins-median}

Nói riêng, với $0 < \delta < 1$, nếu $2k + 1 \ge 8 \ln(1/\delta)$ thì $\mathbb{P}(|M - \theta| > \varepsilon) \le \delta$.
:::

::: proof
Gọi bản sao $j$ là xấu nếu $|Z_j - \theta| > \varepsilon$, và gọi $B$ là số bản sao xấu. Trước hết ta chứng minh rằng một trung vị xấu cần $k + 1$ bản sao xấu. Giả sử $M > \theta + \varepsilon$. Trung vị là giá trị nhỏ thứ $(k+1)$, nên các giá trị nhỏ thứ $(k+1)$, thứ $(k+2)$, ..., thứ $(2k+1)$ đều ít nhất là $M$. Đó là $k + 1$ bản sao, và mỗi bản sao này lớn hơn $\theta + \varepsilon$, nên mỗi bản sao này xấu. Nếu $M < \theta - \varepsilon$ thì $k + 1$ giá trị nhỏ nhất nhiều nhất là $M$, và chúng xấu theo cùng cách đó. Vậy $|M - \theta| > \varepsilon$ kéo theo $B \ge k + 1$.

Biến chỉ thị của biến cố bản sao $j$ xấu là một hàm chỉ của $Z_j$. Vậy $2k + 1$ biến chỉ thị này độc lập, nhận giá trị trong $[0, 1]$, và $B$ là tổng của chúng. Trung bình của $B$ nhiều nhất là $(2k+1)/4$. Đặt $s = k + 1 - \mathbb{E}B$. Khi đó
$$ s \ge k + 1 - \frac{2k+1}{4} = \frac{2k+3}{4} > 0 . $$
Bất đẳng thức Hoeffding (@thm:hoeffding) với $b_j - a_j = 1$ cho mỗi $j$ cho ta
$$ \mathbb{P}(B \ge k + 1) = \mathbb{P}(B - \mathbb{E}B \ge s) \le \exp\Bigl(-\frac{2s^2}{2k+1}\Bigr) \le \exp\Bigl(-\frac{(2k+3)^2}{8(2k+1)}\Bigr) . $$
Vì $(2k+3)^2 \ge (2k+1)^2$, số mũ nhiều nhất là $-(2k+1)/8$, và @eq:bins-median suy ra từ đó. Về khẳng định cuối, $2k + 1 \ge 8\ln(1/\delta)$ cho $e^{-(2k+1)/8} \le \delta$.
:::

Ngoài con số $\frac{1}{4}$, cận này không dùng gì về phân phối của các $Z_j$. Các bản sao không cần có cùng phân phối, và trung bình của chúng không cần tồn tại. Bất kỳ xác suất cố định nào dưới $\frac{1}{2}$ cũng dùng được thay cho $\frac{1}{4}$, với một hằng số khác thay cho $8$.

Với $\delta = 10^{-6}$ ta được $8 \ln 10^6 = 110.52$, nên $111$ bản sao là đủ. Xác suất chính xác còn nhỏ hơn. Khi mỗi bản sao xấu với xác suất đúng bằng $\frac{1}{4}$, trung vị của $111$ bản sao xấu với xác suất $\mathbb{P}(\operatorname{Bin}(111, \frac{1}{4}) \ge 56) = 7.39642 \cdot 10^{-9}$, còn cận là $e^{-111/8} = 9.42245 \cdot 10^{-7}$. Với $\delta = 10^{-3}$, quy tắc cho $8 \ln 10^3 = 55.26$, nên $57$ bản sao là đủ, vì số bản sao là số lẻ. Chi phí tăng theo $\ln(1/\delta)$, nên mỗi lần chia $\delta$ cho $10$ chỉ tốn thêm khoảng $18.4$ bản sao.

::: example ex:bins-median-five (Năm bản sao)
Lấy $2k + 1 = 5$ bản sao, mỗi bản sao xấu với xác suất đúng bằng $\frac{1}{4}$. Trung vị chỉ xấu nếu ít nhất $3$ bản sao xấu, và
$$ \mathbb{P}\bigl(\operatorname{Bin}(5, \tfrac{1}{4}) \ge 3\bigr) = \frac{10 \cdot 9 + 5 \cdot 3 + 1}{4^5} = \frac{106}{1024} = 0.103516 . $$
Cận @eq:bins-median cho $e^{-5/8} = 0.535261$. Vậy năm bản sao đã hạ xác suất sai từ $0.25$ xuống khoảng $0.10$. Trong @fig:bins-median, hai trong năm bản sao xấu, mỗi phía một bản sao, và trung vị là một trong ba bản sao tốt.
:::

::: figure fig:bins-median {fig=d15-bins-median width=0.9}
Mẹo trung vị. Bên trái: năm ước lượng của $\theta$; ba ước lượng nằm trong khoảng tốt $[\theta - \varepsilon, \theta + \varepsilon]$, hai ước lượng nằm ngoài nó, mỗi phía một ước lượng, và trung vị (chấm lớn hơn) là tốt. Bên phải: xác suất chính xác $\mathbb{P}(\operatorname{Bin}(2k+1, \frac{1}{4}) \ge k + 1)$ để trung vị của $2k + 1$ bản sao xấu (nét liền) và cận $e^{-(2k+1)/8}$ của @prop:bins-median-trick (nét đứt), vẽ theo giá trị $\log_{10}$ với $2k + 1 = 1, 3, \dots, 121$.
:::

::: pitfall pit:bins-median-mean (Trung bình của các bản sao)
Trung bình $\frac{1}{2k+1}\sum_j Z_j$ không có tính chất của @prop:bins-median-trick. Cho mỗi $Z_j$ bằng $\theta$ với xác suất $\frac{3}{4}$ và bằng $\theta + 4(2k+1)\varepsilon$ với xác suất $\frac{1}{4}$. Khi đó một bản sao xấu kéo trung bình đi $4\varepsilon$, nên trung bình xấu mỗi khi có ít nhất một bản sao xấu. Điều này có xác suất $1 - (\frac{3}{4})^{2k+1}$, tiến tới $1$. Trung vị bỏ qua độ lớn của các giá trị xấu. Nó chỉ đếm xem có bao nhiêu giá trị xấu.
:::

Mẹo này sẽ trở lại ở phần sau của cuốn sách này. Chương 6 (luồng dữ liệu và bản phác thảo) lấy trung vị của một vài bản phác thảo, và Chương 10 (đếm gần đúng) lấy trung vị của một vài bộ ước lượng tích.

::: check chk:bins-median

1. @prop:bins-median-trick đòi hỏi bao nhiêu bản sao khi $\delta = 10^{-9}$?
2. Ba bản sao nhận các giá trị $1$, $5$ và $2$. Trung vị của chúng là bao nhiêu?
3. Vì sao chứng minh cần các bản sao độc lập?
:::
