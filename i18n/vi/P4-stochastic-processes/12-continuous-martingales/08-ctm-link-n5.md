---
title: "Liên kết: hàm điều hòa dọc theo quỹ đạo Brown trong N5"
source: content/P4-stochastic-processes/12-continuous-martingales/08-ctm-link-n5.md
source_hash: "4d8d2f53"
translator: agent
reviewed_by: ""
---

Mục này so sánh chuyển động Brown với các hàm điều hòa của N5. Không phần nào về sau phụ thuộc vào nó.

## Bài toán Dirichlet qua chuyển động Brown {#sec:ctm-kakutani-link link=N5}

Cho $U$ là một miền bị chặn trong mặt phẳng, và cho $f$ liên tục trên $\partial U$. Bài toán Dirichlet tìm một hàm liên tục trên $\bar U$, điều hòa trên $U$ và bằng $f$ trên $\partial U$ (@def:harm-dirichlet-problem). Đặt $\tau = \inf\{t \ge 0 : B_t \notin U\}$. Năm 1944, Shizuo Kakutani gắn bài toán này với hàm
$$ u(z) = \mathbb{E}_z[f(B_\tau)] , \qquad z \in U , $$ {#eq:ctm-kakutani}
tức là trung bình của $f$ tại điểm mà quỹ đạo rời $U$ [@kakutani1944]. Ta có $\mathbb{E}_z[\tau] < \infty$ theo @ex:ctm-ball, vì $U$ nằm trong một hình tròn.

*Một nghiệm phải là $u$.* Cho $v$ là một nghiệm của bài toán Dirichlet. Với $n$ lớn, gọi $\tau_n$ là thời điểm đầu tiên mà khoảng cách từ $B$ đến $\partial U$ không vượt quá $\frac1n$. Gần các điểm của $U$ có khoảng cách lớn hơn, $v$ trùng với một hàm $C^2$ có giá compact, nên @thm:ctm-dynkin cho $v(z) = \mathbb{E}_z[v(B_{\tau_n})]$. Các $\tau_n$ tăng tới một thời điểm $S \le \tau$ với $B_S \in \partial U$, nên $S = \tau$. Vì $v$ bị chặn và liên tục trên $\bar U$, giới hạn là $v(z) = \mathbb{E}_z[f(B_\tau)] = u(z)$. Đây là một chứng minh thứ hai cho tính duy nhất (@cor:harm-uniqueness). Với hình tròn đơn vị, nghiệm tồn tại (@thm:harm-dirichlet-disc). Vậy khi xuất phát từ $re^{i\theta}$, điểm thoát $e^{it}$ có mật độ $\frac{1}{2\pi} P_r(\theta - t)$ với nhân Poisson $P_r$ (@def:harm-poisson-kernel).

*Hàm $u$ luôn điều hòa trên $U$.* Nó bị chặn và đo được. Cho $\bar D(z, r) \subseteq U$, và gọi $\sigma$ là thời điểm đầu tiên quỹ đạo ở trên đường tròn. Theo tính Markov mạnh tại $\sigma$, $u(z) = \mathbb{E}_z[u(B_\sigma)]$. Phân phối của $B_\sigma$ là phân phối đều trên đường tròn, vì các phép quay quanh $z$ không làm thay đổi phân phối của quỹ đạo (@prop:bmc-rotation). Vậy $u$ thỏa mãn @eq:harm-mean trên mọi đường tròn này. Lấy trung bình theo các bán kính, ta thấy $u(z)$ cũng là trung bình của $u$ trên hình tròn. Hai hình tròn cùng bán kính có tâm gần nhau chỉ khác nhau một diện tích nhỏ, nên $u$ liên tục. Theo @thm:harm-mean-value-converse, nó điều hòa.

*Các giá trị biên có thể không đạt được.* Cho $U = \{0 < \lvert z \rvert < 1\}$, $f(0) = 1$ và $f = 0$ trên đường tròn đơn vị. Theo @prop:ctm-recurrence, quỹ đạo hầu chắc chắn không bao giờ thăm $0$. Vậy $u = 0$ trên $U$, và $u(z)$ không tiến tới $f(0)$. Theo phần đầu, bài toán Dirichlet này không có nghiệm. Tại một điểm $\zeta \in \partial U$, các giá trị là đúng nếu một quỹ đạo từ $\zeta$ hầu chắc chắn rời $U$ tại những thời điểm $t > 0$ nhỏ tùy ý. Một điểm như vậy được gọi là chính quy. Khi đó $u(z) \to f(\zeta)$ khi $z \to \zeta$ trong $U$. Ta không chứng minh điều này ở đây. Ta cũng không chứng minh rằng một điểm là chính quy nếu nó là đỉnh của một tam giác nhỏ nằm ngoài $U$. Cả hai có trong Mục 8.1 của cuốn sách của Mörters và Peres [@morters2010].

Liên kết này đi theo cả hai chiều. Nếu $v$ điều hòa gần $\bar D$ với một hình tròn $D$ có thời điểm thoát $\sigma$, thì $v(B_{\sigma \wedge t})$ là một martingale theo @thm:ctm-dynkin. Nếu $v$ liên tục trên một tập mở và điều này đúng với mọi hình tròn đóng trong tập đó, thì $v$ có tính chất giá trị trung bình và điều hòa. Vậy trên một tập mở, các hàm điều hòa chính là các hàm liên tục mà dọc theo quỹ đạo Brown là martingale, cho đến khi thoát khỏi mỗi hình tròn. Nguyên lý cực đại của N5 nói rằng một trung bình không lớn hơn giá trị lớn nhất.
