---
title: "Trò chơi phát tín hiệu"
source: content/C21-game-theory/06-bayesian-games/08-bayg-signaling.md
source_hash: "59f2d3dd"
translator: agent
reviewed_by: ""
---

Trong các trò chơi cho đến giờ, những người chơi đi cùng một lúc, nên không ai biết được gì từ các nước đi của những người khác trước khi hành động. Trong một trò chơi phát tín hiệu, một người chơi có thông tin đi trước, và người chơi kia thấy nước đi đó và rút ra kết luận về kiểu trước khi đáp lại. Người chơi có thông tin biết điều này, và cô có thể chọn nước đi của mình vì điều mà nó tiết lộ. Ví dụ chính là mô hình thị trường lao động của Spence, trong đó học vấn đóng vai trò một tín hiệu của năng lực [@spence1973]. Thông cáo báo chí của giải Nobel năm 2001 nêu đóng góp của ông là việc coi học vấn như một tín hiệu năng suất trên các thị trường lao động [@nobel2001]. Chúng tôi không mở bài báo của Spence, và chúng tôi xét phiên bản đơn giản nhất, với hai kiểu.

## Trò chơi và các cân bằng của nó

::: definition def:bayg-signaling-game (Trò chơi phát tín hiệu) {lean="none: không dự định nối với Lean"}
Một **trò chơi phát tín hiệu** có hai người chơi, một người gửi $S$ và một người nhận $R$. Nó gồm

1. một tập hữu hạn $T$ các kiểu của người gửi với một tiên nghiệm $p$ trên $T$, trong đó $p(t) > 0$ với mọi $t$;
2. một tập khác rỗng $M$ các thông điệp;
3. một tập khác rỗng $A$ các hành động của người nhận;
4. các hàm lợi ích $u_S, u_R : T \times M \times A \to \mathbb{R}$.

Tự nhiên rút kiểu $t$ theo phân phối $p$ và báo nó cho người gửi. Người gửi chọn một thông điệp $m \in M$. Người nhận thấy $m$, nhưng không thấy $t$, và chọn một hành động $a \in A$. Các lợi ích là $u_S(t, m, a)$ và $u_R(t, m, a)$.
:::

Một chiến lược thuần của người gửi là một ánh xạ $m : T \to M$, và một chiến lược thuần của người nhận là một ánh xạ $a : M \to A$: người nhận đáp lại mỗi thông điệp, kể cả các thông điệp mà người gửi không dùng. Điều mà người nhận tin sau một thông điệp là một phần của cân bằng. Một *hệ niềm tin* là một ánh xạ $\mu$ gán cho mỗi thông điệp $m$ một vectơ xác suất $\mu(\cdot \mid m)$ trên $T$. Một thông điệp nằm *trên đường đi* của một chiến lược của người gửi nếu có một kiểu gửi nó, và nằm *ngoài đường đi* trong trường hợp ngược lại.

::: definition def:bayg-perfect-bayesian-equilibrium (Cân bằng Bayes hoàn hảo) {lean="none: không dự định nối với Lean"}
Một **cân bằng Bayes hoàn hảo** trong các chiến lược thuần của một trò chơi phát tín hiệu là một bộ ba $(m, a, \mu)$ gồm một chiến lược của người gửi, một chiến lược của người nhận và một hệ niềm tin sao cho:

1. mọi kiểu đều phản ứng tốt nhất: với mọi $t \in T$ và mọi $m' \in M$, $u_S(t, m(t), a(m(t))) \ge u_S(t, m', a(m'))$;
2. người nhận phản ứng tốt nhất với niềm tin của cô sau mọi thông điệp: với mọi $m' \in M$, hành động $a(m')$ làm cực đại $\sum_{t \in T} \mu(t \mid m') \, u_R(t, m', a')$ trên $a' \in A$;
3. các niềm tin trên đường đi đến từ quy tắc Bayes: nếu $m'$ nằm trên đường đi, thì $\mu(t \mid m') = p(t) / \sum_{t' : \, m(t') = m'} p(t')$ với các kiểu có $m(t) = m'$, và $\mu(t \mid m') = 0$ với các kiểu khác.
:::

Phần 3 là quy tắc Bayes (@thm:bayes) cho biến cố thông điệp $m'$ đã được gửi. Ngoài đường đi, quy tắc không cho câu trả lời nào, vì biến cố đó có xác suất $0$, và định nghĩa cho phép mọi niềm tin ở đó. Phần 2 đòi hỏi người nhận phản ứng tốt nhất cả ngoài đường đi, với một niềm tin nào đó: nếu không có điều này, cô có thể đe dọa một cách đáp lại mà cô sẽ không bao giờ thực hiện. Chương 5 xét các khái niệm tổng quát cho các trò chơi dạng mở rộng; định nghĩa ở trên là tất cả những gì mục này cần. Một cân bằng là một **cân bằng tách** nếu các kiểu khác nhau gửi các thông điệp khác nhau, và là một **cân bằng gộp** nếu mọi kiểu gửi cùng một thông điệp. Với hai kiểu, mọi chiến lược thuần của người gửi đều thuộc một trong hai loại này.

## Học vấn như một tín hiệu

Một người lao động có năng lực $\theta \in \{1, 2\}$, với $\mathbb{P}(\theta = 2) = \frac12$, và cô biết năng lực đó. Cô chọn một mức học vấn $e \ge 0$, với chi phí $e/\theta$ cho cô: học vấn rẻ hơn đối với kiểu có năng lực. Học vấn không làm thay đổi năng suất của cô, là $\theta$. Một người sử dụng lao động thấy $e$, không thấy $\theta$, và trả một mức lương $w$. Người lao động nhận $w - e/\theta$, và người sử dụng lao động nhận $-(w - \theta)^2$, nên người sử dụng lao động muốn trả lương gần năng suất nhất có thể. Đây là một trò chơi phát tín hiệu với các kiểu $\{1, 2\}$, các thông điệp $e \in [0, \infty)$ và các hành động $w \in \mathbb{R}$. Nếu sau $e$ người sử dụng lao động tin rằng $\theta = 2$ với xác suất $\mu(e) = \mu(2 \mid e)$, lợi ích kỳ vọng $-\mathbb{E}[(w - \theta)^2]$ của cô lớn nhất tại trung bình
$$ w(e) = 1 + \mu(e) , $$ {#eq:bayg-spence-wage}
nên phần 2 của định nghĩa cố định mức lương từ niềm tin. Ta viết $e_1$ và $e_2$ cho các mức học vấn của hai kiểu.

Các đường bàng quan của kiểu $\theta$ trong mặt phẳng $(e, w)$ là các đường thẳng $w = c + e/\theta$. Độ dốc $1/\theta$ của chúng nhỏ hơn đối với kiểu có năng lực: để chấp nhận thêm một đơn vị học vấn, cô đòi mức tăng lương nhỏ hơn. Vậy một đường bàng quan của kiểu $1$ và một đường bàng quan của kiểu $2$ cắt nhau nhiều nhất một lần. Tính cắt một lần này là điều cho phép học vấn tách các kiểu.

::: proposition prop:bayg-spence (Các cân bằng của thị trường lao động) {lean="none: không dự định nối với Lean"}
Trong trò chơi này, các cân bằng Bayes hoàn hảo trong các chiến lược thuần như sau.

1. Tách: $e_1 = 0$ và $e_2 = e^*$ với một $e^* \in [1, 2]$ nào đó, với các mức lương $1$ và $2$. Với mỗi $e^*$ như vậy, các niềm tin ngoài đường đi $\mu(e) = 0$ hoàn thiện một cân bằng. Tổng quát, các niềm tin ngoài đường đi hoàn thiện một cân bằng khi và chỉ khi $\mu(e) \le e$ và $\mu(e) \le 1 + (e - e^*)/2$ với mọi $e$ ngoài đường đi.
2. Gộp: $e_1 = e_2 = e_p$ với một $e_p \in [0, \frac12]$ nào đó, với mức lương $\frac32$. Với mỗi $e_p$ như vậy, các niềm tin ngoài đường đi $\mu(e) = 0$ hoàn thiện một cân bằng.
:::

::: proof
Trong mọi cân bằng, mức lương sau mỗi $e$ là @eq:bayg-spence-wage, nên nó nằm trong $[1, 2]$.

Phần 1. Cho $e_1 \ne e_2$. Theo quy tắc Bayes, $\mu(e_1) = 0$ và $\mu(e_2) = 1$, nên các mức lương là $1$ và $2$. Nếu $e_1 > 0$, kiểu $1$ có thể chọn $e = 0$ và nhận ít nhất $1 - 0 > 1 - e_1$; vậy $e_1 = 0$. Kiểu $1$ không được thích $e_2$ hơn: $1 \ge 2 - e_2$, nên $e_2 \ge 1$. Kiểu $2$ không được thích $0$ hơn: $2 - e_2/2 \ge 1$, nên $e_2 \le 2$. Ngược lại, cho $e^* \in [1, 2]$, $e_1 = 0$, $e_2 = e^*$, và cho các niềm tin ngoài đường đi đã được cho. Kiểu $1$ nhận $1$; tại một $e$ ngoài đường đi, cô sẽ nhận $1 + \mu(e) - e$, một số nhiều nhất bằng $1$ khi và chỉ khi $\mu(e) \le e$, và tại $e^*$, cô sẽ nhận $2 - e^* \le 1$. Kiểu $2$ nhận $2 - e^*/2$; tại một $e$ ngoài đường đi, cô sẽ nhận $1 + \mu(e) - e/2$, một số nhiều nhất bằng $2 - e^*/2$ khi và chỉ khi $\mu(e) \le 1 + (e - e^*)/2$, và tại $0$, cô sẽ nhận $1 \le 2 - e^*/2$. Vậy các bất đẳng thức này chính là các điều kiện cho phần 1 của định nghĩa; các phần 2 và 3 đúng theo cách xây dựng. Các niềm tin $\mu = 0$ thỏa mãn cả hai bất đẳng thức, vì $e \ge 0$ và $e^* \le 2$.

Phần 2. Cho $e_1 = e_2 = e_p$. Theo quy tắc Bayes, $\mu(e_p) = \frac12$, nên mức lương là $\frac32$. Nếu $e_p > \frac12$, kiểu $1$ có thể chọn $0$ và nhận ít nhất $1 > \frac32 - e_p$; vậy $e_p \le \frac12$. Ngược lại, cho $e_p \in [0, \frac12]$ và $\mu(e) = 0$ ngoài đường đi. Một kiểu $\theta$ lệch sang $e \ne e_p$ nhận $1 - e/\theta \le 1$, trong khi nó nhận $\frac32 - e_p/\theta \ge \frac32 - e_p \ge 1$ trong cân bằng. Vậy không kiểu nào được lợi, và bộ ba là một cân bằng.
:::

Vậy trò chơi có vô số cân bằng, và @fig:bayg-signaling vẽ cả hai họ. Trong các cân bằng tách, người lao động có năng lực chi cho học vấn chỉ để cho thấy kiểu của mình: cô trả $e^*/2 \ge \frac12$ cho một tín hiệu không làm tăng năng suất của cô. Các cân bằng gộp được duy trì bởi các niềm tin bi quan: một người sử dụng lao động thấy một mức học vấn không được dự kiến thì cho rằng người lao động thuộc kiểu $1$.

::: figure fig:bayg-signaling {fig=c21-bayg-signaling width=0.9}
Thị trường lao động trong mặt phẳng của học vấn $e$ và lương $w$. Các mức lương $1$, $\frac32$ và $2$ được vẽ nét đứt. Trái: các cân bằng tách. Đường bàng quan của kiểu $1$ qua $(0, 1)$ và đường bàng quan của kiểu $2$ qua $(0, 1)$ gặp mức lương $2$ tại $e = 1$ và $e = 2$, và đoạn thẳng giữa chúng chứa các mức $e^*$ có thể. Phải: các cân bằng gộp, với các mức $e_p \in [0, \frac12]$ trên mức lương $\frac32$, bị chặn bởi đường bàng quan của kiểu $1$ qua $(0, 1)$.
:::

## Niềm tin ngoài đường đi

Các niềm tin $\mu = 0$ ngoài đường đi có thể không hợp lý. Lấy cân bằng tách với $e^* = 2$ và một mức $e \in (1, 2)$. Ngay cả với mức lương tốt nhất $2$, kiểu $1$ sẽ nhận $2 - e < 1$ từ $e$, ít hơn lợi ích cân bằng của cô. Vậy kiểu $1$ không bao giờ được lợi từ $e$, dù người sử dụng lao động tin gì, và một người sử dụng lao động thấy $e$ nên kết luận rằng người lao động thuộc kiểu $2$. Cho và Kreps đã biến lập luận này thành một phép thử [@chokreps1987]; chúng tôi không mở bài báo của họ, và chúng tôi đưa ra phép thử ở dạng cho hai kiểu mà chúng tôi dùng.

Một thông điệp $e$ ngoài đường đi là *bị trội bởi cân bằng* đối với một kiểu nếu kiểu đó nhận từ $e$ ít hơn so với trong cân bằng, với mọi niềm tin của người nhận. Một cân bằng với hai kiểu vượt qua *tiêu chuẩn trực giác* nếu không thông điệp $e$ ngoài đường đi nào có cả hai tính chất sau. Thứ nhất, $e$ bị trội bởi cân bằng đối với một kiểu và không bị trội bởi cân bằng đối với kiểu kia. Thứ hai, kiểu mà đối với nó $e$ không bị trội bởi cân bằng được lợi từ $e$ khi người nhận đặt xác suất $1$ lên kiểu này.

::: proposition prop:bayg-intuitive (Tiêu chuẩn trực giác chọn ra một cân bằng) {lean="none: không dự định nối với Lean"}
Trong các cân bằng tách của @prop:bayg-spence, chỉ có cân bằng với $e^* = 1$ vượt qua tiêu chuẩn trực giác, với bất kỳ niềm tin ngoài đường đi nào hoàn thiện nó.
:::

::: proof
Cho $e^* > 1$, và lấy một $e \in (1, e^*)$ bất kỳ; nó nằm ngoài đường đi. Đối với kiểu $1$, thông điệp $e$ cho nhiều nhất $2 - e < 1$, lợi ích cân bằng của cô, nên nó bị trội bởi cân bằng đối với cô. Đối với kiểu $2$ thì không, vì với niềm tin $\mu(e) = 1$, nó cho $2 - e/2 > 2 - e^*/2$, lợi ích cân bằng của cô. Vậy cân bằng không vượt qua phép thử.

Cho $e^* = 1$. Kiểu $1$ nhận $1$ trong cân bằng, và kiểu $2$ nhận $\frac32$. Một $e$ ngoài đường đi bị trội bởi cân bằng đối với kiểu $1$ khi và chỉ khi $2 - e < 1$, tức là $e > 1$. Với $e$ như vậy, kiểu $2$ nhận nhiều nhất $2 - e/2 < \frac32$, nên cô không được lợi ngay cả khi người nhận tin rằng cô thuộc kiểu $2$. Một $e$ bị trội bởi cân bằng đối với kiểu $2$ có $2 - e/2 < \frac32$, nên một lần nữa $e > 1$; khi đó kiểu $1$ nhận nhiều nhất $2 - e < 1$, và không được lợi. Vậy không thông điệp nào làm cân bằng trượt phép thử, và cân bằng vượt qua nó.
:::

Cân bằng được chọn là phép tách rẻ nhất: kiểu có năng lực lấy đúng mức học vấn mà tại đó kiểu kia không còn muốn bắt chước cô. @exr:bayg-intuitive-pooling cho thấy không cân bằng gộp nào vượt qua phép thử.

::: check chk:bayg-signaling
1. Trong cân bằng tách với $e^* = \frac32$ và $\mu = 0$ ngoài đường đi, hai kiểu nhận được gì?
2. $e_p = \frac34$ có thể xảy ra trong một cân bằng gộp không? Vì sao?
3. Người sử dụng lao động trả mức lương nào sau một thông điệp $e$ với $\mu(e) = \frac14$?
:::
