---
title: Giá trị p
source: content/P2-statistics/06-hypothesis-tests/02-hyt-p-values.md
source_hash: "9b42f867"
translator: agent
reviewed_by: ""
---

Một kiểm định ở mức 0.05 cho một bit thông tin: bác bỏ hay không. Hai nghiên cứu có thể cùng bác bỏ, một nghiên cứu với thống kê vừa vượt giá trị tới hạn và nghiên cứu kia vượt xa. Giá trị p giữ lại thông tin đó. Nó là mức nhỏ nhất mà tại đó dữ liệu bác bỏ.

Trong suốt mục này, các giá trị lớn của thống kê kiểm định $T$ chống lại $H_0$, và các kiểm định có các miền $R_c = \{T \ge c\}$.

::: definition def:hyt-p-value (Giá trị p)
Cho $t$ là giá trị quan sát được của $T$. **Giá trị p** của dữ liệu là
$$ p(t) = \sup_{\theta \in \Theta_0} P_\theta(T \ge t) . $$
Với một giả thuyết không đơn $\Theta_0 = \{\theta_0\}$, nó là xác suất dưới $H_0$ để $T$ có một giá trị ít nhất cũng cực đoan như giá trị quan sát được.
:::

::: lean def:hyt-p-value
:::

S22 đã gặp giá trị p như xác suất của một kết quả cực đoan như kết quả quan sát được, nếu giả thuyết không đúng. Định nghĩa ở đây thêm cận trên đúng, để xử lý một giả thuyết không hợp.

Giá trị p là mức nhỏ nhất mà tại đó dữ liệu bác bỏ. Kiểm định với miền $R_c$ có kích thước $\alpha(c) = \sup_{\Theta_0} P_\theta(T \ge c)$, một hàm không tăng của $c$. Dữ liệu bác bỏ ở mức $\alpha$ khi $t \ge c$ với một $c$ nào đó có $\alpha(c) \le \alpha$. Lựa chọn $c = t$ là lựa chọn lớn nhất vẫn còn bác bỏ, và kích thước của nó là $\alpha(t) = p(t)$. Vậy dữ liệu bác bỏ ở mức $\alpha$ khi và chỉ khi $p(t) \le \alpha$.

::: example ex:hyt-coin (Một đồng xu)
Một đồng xu ra mặt ngửa 15 lần trong 20 lần tung. Nó có lệch về mặt ngửa không? Gọi $X$ là số lần ra mặt ngửa, có phân phối nhị thức với các tham số 20 và $p$, và kiểm định $H_0 : p \le \frac12$ đối với $H_1 : p > \frac12$. Với mỗi $c$, $P_p(X \ge c)$ tăng theo $p$, nên cận trên đúng trên $p \le \frac12$ đạt tại $p = \frac12$:
$$ p(15) = \sum_{k=15}^{20} \binom{20}{k} 2^{-20} = \frac{21700}{1048576} = 0.0207 . $$
Dữ liệu bác bỏ ở mức 5 phần trăm nhưng không bác bỏ ở mức 1 phần trăm. Nếu câu hỏi là “đồng xu có cân đối không?”, thì các giá trị nhỏ hơn 10 nhiều cũng chống lại $H_0$. Giá trị p hai phía gấp đôi đuôi, $0.0414$, vì phân phối đối xứng khi $p = \frac12$.
:::

Hàm `BinomialUpper` của `examples/P2/hypothesis` tính $P(X \ge k)$ từ hàm beta không đầy đủ chuẩn hóa, không cần tổng theo $k$.

## Phân phối của một giá trị p

Giá trị p là một thống kê, một hàm của dữ liệu, nên nó có một phân phối. Khi giả thuyết không đúng, phân phối này là phân phối đều, hoặc trải về phía 1 nhiều hơn phân phối đều.

::: theorem thm:hyt-p-uniform (Giá trị p dưới giả thuyết không)
Với mỗi $\theta \in \Theta_0$ và mỗi $u \in [0, 1]$,
$$ P_\theta\bigl(p(T) \le u\bigr) \le u . $$
Nếu $\Theta_0 = \{\theta_0\}$ và $T$ có hàm phân phối liên tục dưới $\theta_0$, thì $p(T)$ có phân phối đều trên $[0, 1]$ dưới $\theta_0$.
:::

::: proof
Cố định $\theta \in \Theta_0$, và đặt $G(t) = P_\theta(T \ge t)$. Vì $p(t) \ge G(t)$ với mỗi $t$, biến cố $\{p(T) \le u\}$ nằm trong $\{G(T) \le u\}$, và chỉ cần chứng minh $P_\theta(G(T) \le u) \le u$. Với $u = 1$ không có gì phải chứng minh, nên cho $u < 1$.

Hàm $G$ không tăng, và $G(t) \to 1$ khi $t \to -\infty$. Vậy tập $A = \{t : G(t) \le u\}$ hoặc rỗng, hoặc là một nửa đường thẳng về bên phải với đầu mút $t^* = \inf A$. Nếu $A$ rỗng, xác suất bằng 0. Nếu $t^* \in A$, thì $A = [t^*, \infty)$ và $P_\theta(T \in A) = G(t^*) \le u$. Nếu $t^* \notin A$, thì $A = (t^*, \infty)$, và $P_\theta(T > t^*)$ là giới hạn của $G(s)$ khi $s$ giảm về $t^*$ trong $A$, một giới hạn của các số không vượt quá $u$.

Bây giờ cho $T$ có hàm phân phối liên tục $F$ dưới $\theta_0$, và cho $0 < u < 1$. Khi đó $G = 1 - F$ liên tục, với các giới hạn 1 và 0 tại $-\infty$ và $+\infty$. Vậy $A$ không rỗng, $A = [t^*, \infty)$ đóng, và tính liên tục cho $G(t^*) = u$, vì $G > u$ ở bên trái $t^*$. Do đó $P_{\theta_0}(p(T) \le u) = G(t^*) = u$ với mọi $u \in (0, 1)$, và đây là phân phối đều.
:::

::: lean thm:hyt-p-uniform
:::

Phần thứ hai là phép biến đổi phân vị của P1 dưới một dạng khác: $F(T)$ có phân phối đều khi $F$ liên tục (@thm:quantile-transform), và $p(T) = 1 - F(T)$. Phần thứ nhất nói rằng một kiểm định bác bỏ khi $p \le \alpha$ có mức $\alpha$ trong mọi mô hình, rời rạc hay không. @fig:hyt-p-uniform cho thấy phân phối của giá trị p dưới giả thuyết không và dưới một giả thuyết đối.

::: figure fig:hyt-p-uniform {fig=p2-hyt-p-uniform width=1}
Biểu đồ tần số ghép nhóm của 10,000 giá trị p của kiểm định z một phía, được mô phỏng với một hạt giống cố định. Bên trái: $Z \sim \mathcal N(0, 1)$, giả thuyết không; biểu đồ phẳng. Bên phải: $Z \sim \mathcal N(2, 1)$; các giá trị p dồn lại gần 0, và 64 phần trăm trong số chúng nhỏ hơn 0.05, đúng bằng lực $\Phi(2 - 1.645) = 0.639$.
:::

Dưới một giả thuyết đối, phân phối của giá trị p dịch về phía 0, và xác suất để $p \le 0.05$ là lực của kiểm định ở mức 0.05.

Với một thống kê rời rạc, bất đẳng thức là ngặt với hầu hết các $u$. Cho $X$ có phân phối nhị thức với các tham số 10 và $\frac12$. Các giá trị p $P(X \ge k)$ chỉ nhận mười một giá trị, và giá trị lớn nhất trong số đó không vượt quá 0.05 là $P(X \ge 9) = 0.0107$. Vậy một kiểm định bác bỏ khi $p \le 0.05$ có kích thước 0.0107, thấp hơn nhiều so với mức của nó. @sec:hyt-neyman-pearson quay lại khoảng cách này.

## Điều mà một giá trị p không nói

Năm 2016, Hiệp hội Thống kê Hoa Kỳ ban hành một tuyên bố về giá trị p với sáu nguyên tắc [@wasserstein2016]. Nguyên tắc thứ hai nói rằng một giá trị p không đo xác suất để giả thuyết được nghiên cứu là đúng. Nó cũng không đo xác suất để dữ liệu sinh ra do ngẫu nhiên. Nguyên tắc thứ ba nói rằng các quyết định, theo lời của tuyên bố, “không nên chỉ dựa vào việc một giá trị p có vượt qua một ngưỡng cụ thể hay không”. Nguyên tắc thứ năm nói rằng một giá trị p không đo độ lớn của một hiệu ứng hay tầm quan trọng của một kết quả. Nguyên tắc thứ sáu nói: “Tự bản thân nó, một giá trị p không cung cấp một thước đo tốt về bằng chứng liên quan đến một mô hình hay một giả thuyết.”

Các nguyên tắc này suy ra từ định nghĩa. Giá trị p là một xác suất về dữ liệu, được tính dưới $H_0$, không phải một xác suất về $H_0$. Cùng một hiệu ứng cho một giá trị p nhỏ hơn khi có nhiều dữ liệu hơn.

::: pitfall pit:hyt-p-not-probability (Một giá trị p không phải là xác suất để giả thuyết không đúng)
Giả sử một lĩnh vực kiểm định 1000 giả thuyết, trong đó 900 là giả thuyết không đúng và 100 là giả thuyết không sai, với các kiểm định ở mức 0.05 và lực 0.5. Khoảng 45 giả thuyết không đúng và 50 giả thuyết không sai bị bác bỏ. Vậy 45 trong 95 lần bác bỏ, tức 47 phần trăm, là sai, dù mỗi lần đều có $p \le 0.05$. Xác suất để một giả thuyết không bị bác bỏ là đúng phụ thuộc vào số giả thuyết không đúng ngay từ đầu, điều mà giá trị p không biết. Chương 7 tính những xác suất như vậy bằng một phân phối tiên nghiệm.
:::

::: check chk:hyt-p-values
1. Một con xúc xắc ra mặt 6 trong 9 của 30 lần gieo. Viết giá trị p cho $H_0 : p = \frac16$ đối với $p > \frac16$ dưới dạng một tổng, và nói nó dùng đuôi nào.
2. Dưới $H_0$, thống kê $T$ có phân phối $\mathcal N(0, 1)$, và kiểm định bác bỏ với $T$ lớn. Cho giá trị p của $t = 2.1$, và phân phối của $p(T)$ khi $T \sim \mathcal N(1, 1)$, dưới dạng một hàm phân phối.
3. Mười nghiên cứu độc lập, mỗi nghiên cứu kiểm định một giả thuyết không đúng ở mức 0.05. Xác suất để ít nhất một trong số chúng báo cáo $p \le 0.05$ là bao nhiêu?
:::
