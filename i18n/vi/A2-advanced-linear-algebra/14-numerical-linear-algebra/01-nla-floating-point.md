---
title: Dấu phẩy động
source: content/A2-advanced-linear-algebra/14-numerical-linear-algebra/01-nla-floating-point.md
source_hash: "d8b23d8d"
translator: agent
reviewed_by: ""
---

Máy tính lưu một số thực bằng một số cố định các chữ số nhị phân. N1 đã mô tả định dạng `float64` (@def:num-float): một số có dạng $\pm m \cdot 2^{E - 52}$ với một số nguyên $m$ gồm 53 chữ số nhị phân, và giá trị được lưu $\operatorname{fl}(x)$ của một số thực $x$ nằm trong phạm vi là số gần nhất có dạng đó. Ta cần một con số từ định dạng này.

::: definition def:nla-machine-epsilon (Epsilon máy) {lean="none: mô hình làm tròn là một giả thiết về phần cứng; các chứng minh về tính ổn định ngược nằm trong C3"}
**Epsilon máy** $\varepsilon_{\mathrm{mach}}$ của một định dạng dấu phẩy động là khoảng cách từ 1 tới số dấu phẩy động lớn hơn kế tiếp. Đơn vị làm tròn là $u = \varepsilon_{\mathrm{mach}} / 2$.
:::

Với `float64`, các số nằm giữa 1 và 2 cách nhau $2^{-52}$, nên $\varepsilon_{\mathrm{mach}} = 2^{-52} \approx 2.2 \cdot 10^{-16}$ và $u = 2^{-53}$, chính là số của @prop:num-rounding. Một số sách, trong đó có [@trefethenbau1997], dùng tên epsilon máy cho $u$. @fig:nla-floating-line cho thấy một định dạng đồ chơi với ba chữ số nhị phân, ở đó các khoảng trống đủ lớn để nhìn thấy.

::: figure fig:nla-floating-line {fig=a2-nla-floating-line width=0.95}
Các số dương của một định dạng đồ chơi với ba chữ số nhị phân, $(1.d_1 d_2)_2 \cdot 2^e$ với $e = -2, \dots, 2$. Trong mỗi khoảng $[2^e, 2^{e + 1})$ có bốn số, và khoảng trống tăng gấp đôi từ khoảng này sang khoảng kế tiếp. Khoảng trống ngay sau 1 là $\varepsilon_{\mathrm{mach}} = 2^{-2}$. Khoảng trống chia cho số đó luôn nằm giữa $\varepsilon_{\mathrm{mach}} / 2$ và $\varepsilon_{\mathrm{mach}}$.
:::

Chuẩn IEEE làm tròn kết quả của mỗi phép toán đúng một lần (@rem:num-ieee). Vậy với các số thực $x$ và $y$ được lưu chính xác, và với mỗi phép toán $\circ = +, -, \times, /$,
$$ \operatorname{fl}(x \circ y) = (x \circ y)(1 + \delta) , \qquad \lvert \delta \rvert \le u , $$ {#eq:nla-model}
miễn là kết quả còn nằm trong phạm vi. Mọi phân tích trong chương này chỉ dùng @eq:nla-model. Một chuỗi phép toán nhân các thừa số như vậy với nhau, và bổ đề sau gom chúng lại.

::: lemma lem:nla-gamma (Tích của các thừa số làm tròn)
Cho $\lvert \delta_i \rvert \le u$ với $i = 1, \dots, n$ và $nu < 1$. Khi đó $\prod_{i = 1}^{n} (1 + \delta_i) = 1 + \theta$ với
$$ \lvert \theta \rvert \le \gamma_n = \frac{nu}{1 - nu} . $$
:::

::: proof
Mỗi thừa số đều dương, nên tích nằm giữa $(1 - u)^n$ và $(1 + u)^n$. Từ $e^{-t} \ge 1 - t$ ta được $e^{t} \le 1/(1 - t)$ với $0 \le t < 1$. Vậy $(1 + u)^n \le e^{nu} \le 1/(1 - nu) = 1 + \gamma_n$. Ở phía bên kia, $(1 - u)^n \ge 1 - nu \ge 1 - \gamma_n$ theo bất đẳng thức Bernoulli. Vậy $\lvert \theta \rvert \le \gamma_n$.
:::

::: lean lem:nla-gamma
:::

Với $n u \le 0.01$, cận này là $\gamma_n \le 1.01 \, nu$. Trong `float64` điều đó đúng tới $n \approx 10^{14}$, nên $\gamma_n$ xấp xỉ $n$ lần $u$.

::: proposition prop:nla-dot (Sai số làm tròn của một tích vô hướng) {lean="none: mô hình làm tròn là một giả thiết về phần cứng; các chứng minh về tính ổn định ngược nằm trong C3"}
Cho $x, y \in \mathbb{R}^n$ chứa các số dấu phẩy động, và cho $\hat{s}$ là giá trị của $s = \sum_i x_i y_i$ được tính từ trái sang phải theo @eq:nla-model. Khi đó
$$ \hat{s} = \sum_{i = 1}^{n} x_i y_i (1 + \theta_i) , \quad \lvert \theta_i \rvert \le \gamma_n , \qquad \text{nên} \qquad \lvert \hat{s} - s \rvert \le \gamma_n \sum_{i = 1}^{n} \lvert x_i y_i \rvert . $$ {#eq:nla-dot}
:::

::: proof
Tích $x_i y_i$ được làm tròn một lần. Tổng riêng đầu tiên chứa nó bị làm tròn thêm nhiều nhất $n - 1$ lần nữa, mỗi lần ở một phép cộng sau nó. Vậy $x_i y_i$ đến được $\hat{s}$ sau khi bị nhân với nhiều nhất $n$ thừa số $1 + \delta$, và @lem:nla-gamma cho $\lvert \theta_i \rvert \le \gamma_n$. Cận cho $\lvert \hat{s} - s \rvert$ suy ra từ bất đẳng thức tam giác.
:::

Hãy đọc @eq:nla-dot theo hai cách. Như một cận tiến, nó nói rằng $\hat{s}$ gần $s$ khi các số hạng không triệt tiêu nhau, tức là khi $\sum \lvert x_i y_i \rvert$ không lớn hơn nhiều so với $\lvert s \rvert$. Nếu chúng triệt tiêu nhau thì sai số tương đối của $\hat{s}$ có thể lớn. Cách đọc thứ hai tốt hơn. Đặt $\hat{y}_i = y_i (1 + \theta_i)$. Khi đó $\hat{s} = x^{\mathsf T} \hat{y}$ một cách chính xác: giá trị tính được là tích vô hướng chính xác của $x$ với một vectơ $\hat{y}$ khác $y$ một lượng tương đối không quá $\gamma_n$ ở mỗi phần tử. Mục tiếp theo biến cách đọc thứ hai này thành một định nghĩa.

Các tích $Av$ và $AB$ được tạo thành từ các tích vô hướng, nên cùng cận đó đúng cho từng phần tử. Đặc biệt $\lvert \operatorname{fl}(Av) - Av \rvert \le \gamma_n \lvert A \rvert \lvert v \rvert$, trong đó $\lvert A \rvert$ là ma trận gồm độ lớn của các phần tử và bất đẳng thức đúng theo từng phần tử.

::: check chk:nla-floating
1. Định dạng `float32` giữ 24 chữ số nhị phân. Tìm $\varepsilon_{\mathrm{mach}}$ và $u$ của nó.
2. Tìm $\gamma_3$ cho `float64` với hai chữ số.
3. Trong `float64`, lấy $x = (1, 1)$ và $y = (1, -1 + 2^{-52})$. @eq:nla-dot nói gì về sai số tương đối của $\hat{s}$?
:::
