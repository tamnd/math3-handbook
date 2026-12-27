---
title: "Hàm tốc độ theo độ méo"
source: content/P5-information-theory/11-rate-distortion/02-ratd-function.md
source_hash: "21c73b43"
translator: agent
reviewed_by: ""
---

Một chữ cái $x$ đi vào, và câu trả lời $\hat x$ đi ra. Câu trả lời này gây cho ta một chi phí, và chi phí này là một số phụ thuộc vào cả hai chữ cái.

::: definition def:ratd-distortion (Hàm độ méo) {lean="none: chưa có trong Mathlib"}
Cho $\mathcal{X}$ và $\hat{\mathcal{X}}$ là các bảng chữ cái hữu hạn, gồm *các chữ cái của nguồn* và *các câu trả lời*. Một **hàm độ méo** là một hàm $d : \mathcal{X} \times \hat{\mathcal{X}} \to [0, \infty)$. Với các từ có độ dài $n$, ta lấy trung bình trên các vị trí:
$$ d(x^n, \hat x^n) = \frac1n \sum_{i=1}^n d(x_i, \hat x_i) . $$ {#eq:ratd-word-distortion}
:::

Cách chọn đầu tiên khi hai bảng chữ cái bằng nhau là $d(x, \hat x) = 0$ nếu $\hat x = x$ và $d(x, \hat x) = 1$ trong trường hợp còn lại. Khi đó $d(x^n, \hat x^n)$ là tỉ lệ các chữ cái sai. Ta gọi đại lượng này là *tỉ lệ sai*. Với các số thực, người ta thường lấy *sai số bình phương* $(x - \hat x)^2$. Ta cũng cho phép một bảng có thêm câu trả lời “không biết”.

Bây giờ cho câu trả lời là ngẫu nhiên. Một ma trận chuyển $W$ từ $\mathcal{X}$ đến $\hat{\mathcal{X}}$ gán cho mỗi $x$ một phân phối $W(\cdot \mid x)$ trên các câu trả lời. Cùng với phân phối $p$ của nguồn, ma trận này có một độ méo trung bình và một thông tin tương hỗ. Hai ma trận có thể có số thứ nhất bằng nhau mà số thứ hai khác nhau.

::: example ex:ratd-two-channels (Hai cách để mất một phần tư)
Cho $X$ là một bit cân đối, với độ méo là tỉ lệ sai. Ta cho phép độ méo trung bình $\frac14$.

1. *Lật.* Câu trả lời là bit sai với xác suất $\frac14$, dù $x$ là gì. Theo @ex:mutu-noisy-bit, ta có $I(X; \hat X) = 1 - h(\frac14) = 0.189$.
2. *Bỏ bớt số một.* Chữ cái 0 được giữ nguyên. Chữ cái 1 trở thành chữ cái 0 với xác suất $\frac12$. Độ méo trung bình lại là $\frac12 \cdot \frac12 = \frac14$. Câu trả lời là số một với xác suất $\frac14$, nên $I(X; \hat X) = h(\frac14) - \frac12 \cdot 1 = 0.311$.

Câu trả lời thứ nhất nói về $X$ ít hơn, và gây ra cùng một mức thiệt hại. Vậy câu trả lời đó tốt hơn. Ta phải trả giá cho thông tin, và ta muốn có càng ít thông tin càng tốt, trong mức mà độ méo cho phép.
:::

::: definition def:ratd-function (Hàm tốc độ theo độ méo) {lean="none: một liên kết mới, chưa có trong Mathlib"}
Cho $p$ là một phân phối trên $\mathcal{X}$ và $d$ là một hàm độ méo. Một ma trận chuyển $W$ từ $\mathcal{X}$ đến $\hat{\mathcal{X}}$ được gọi là một **kênh thử** (test channel). Độ méo trung bình của kênh thử này là
$$ d(p, W) = \sum_{x, \hat x} p(x) \, W(\hat x \mid x) \, d(x, \hat x) = \mathbb{E} \, d(X, \hat X) , $$ {#eq:ratd-mean-distortion}
trong đó $X$ có phân phối $p$ và $\hat X$ là đầu ra của $W$. Giá trị nhỏ nhất có thể có là $D_{\min} = \sum_x p(x) \min_{\hat x} d(x, \hat x)$. Với $D \ge D_{\min}$, **hàm tốc độ theo độ méo** là
$$ R(D) = \min \big\{ I(p, W) : d(p, W) \le D \big\} . $$ {#eq:ratd-function}
Với $D < D_{\min}$, không có $W$ nào như vậy, và $R(D)$ không được định nghĩa.
:::

Giá trị $D_{\min}$ thuộc về ma trận cho mỗi $x$ một câu trả lời gần nhất. Nếu mỗi chữ cái có một câu trả lời không gây thiệt hại thì $D_{\min} = 0$. Ở đầu kia là câu trả lời tốt nhất mà không nhìn vào $x$. Độ méo của câu trả lời đó là
$$ D_{\max} = \min_{\hat x} \sum_x p(x) \, d(x, \hat x) . $$ {#eq:ratd-dmax}
Với $D \ge D_{\max}$, câu trả lời không đổi này được phép dùng. Câu trả lời không đổi không mang thông tin nào về $X$, nên $R(D) = 0$. Với bit cân đối, ta có $D_{\max} = \frac12$.

Định nghĩa viết “min”. Ta phải chứng minh rằng có một giá trị nhỏ nhất, và đồng thời ta thu thập các tính chất về hình dạng của $R$.

::: theorem thm:ratd-function (Hình dạng của hàm tốc độ theo độ méo) {lean="none: chưa có trong Mathlib"}
Cho $p$ là một phân phối trên $\mathcal{X}$ và $d$ là một hàm độ méo.

1. Với mỗi $D \ge D_{\min}$, giá trị nhỏ nhất trong @eq:ratd-function tồn tại, và $0 \le R(D) \le H(p)$.
2. Hàm $R$ là hàm lồi trên $[D_{\min}, \infty)$ và không tăng.
3. Hàm $R$ liên tục trên $[D_{\min}, \infty)$, kể cả tại đầu mút $D_{\min}$.
:::

::: proof
*Phần 1.* Các kênh thử lập thành một tập con của $\mathbb{R}^{\mathcal{X} \times \hat{\mathcal{X}}}$. Các kênh thử có $d(p, W) \le D$ lập thành một tập $K_D$. Các điều kiện là các phương trình và các bất đẳng thức không ngặt giữa các hàm liên tục của các phần tử của ma trận, và mỗi phần tử của ma trận thuộc $[0, 1]$. Vậy $K_D$ đóng và bị chặn, do đó compact (@thm:cpt-heine-borel). Tập này khác rỗng với $D \ge D_{\min}$. Hàm $W \mapsto I(p, W)$ liên tục theo @prop:mutu-continuous, nên hàm này có giá trị nhỏ nhất trên $K_D$ (@thm:mcont-extreme-value). Một thông tin tương hỗ nằm giữa 0 và $H(p)$.

*Phần 2.* Nếu $D$ tăng thì tập $K_D$ lớn thêm, nên giá trị nhỏ nhất không tăng. Để chứng minh tính lồi, cho $W_0$ và $W_1$ là các ma trận tốt nhất ứng với $D_0$ và $D_1$, và cho $0 \le \lambda \le 1$. Ma trận $W = (1 - \lambda) W_0 + \lambda W_1$ có độ méo $(1 - \lambda) d(p, W_0) + \lambda d(p, W_1) \le (1 - \lambda) D_0 + \lambda D_1$. Thông tin là hàm lồi của ma trận, theo @thm:mutu-concave-convex. Vậy
$$ R\big( (1 - \lambda) D_0 + \lambda D_1 \big) \le I(p, W) \le (1 - \lambda) R(D_0) + \lambda R(D_1) . $$ {#eq:ratd-convex}

*Phần 3, từ bên phải.* Cho $D \ge D_{\min}$, và cho $D_k > D$ giảm dần tới $D$. Gọi $W_k$ là một ma trận tốt nhất ứng với $D_k$. Mọi $W_k$ thuộc một tập compact, nên một dãy con hội tụ tới một ma trận $W$ (@prop:cpt-rm-sequential). Khi đó $d(p, W) \le \lim D_k = D$, và dọc theo dãy con ta có $I(p, W) = \lim R(D_k)$. Vậy $R(D) \le \lim R(D_k)$. Vì $R$ không tăng nên $R(D_k) \le R(D)$. Do đó giới hạn này bằng $R(D)$.

*Phần 3, từ bên trái.* Cho $D > D_{\min}$ và $D_{\min} \le D' < D$. Theo @eq:ratd-convex với các điểm $D_{\min}$ và $D$, ta có
$$ R(D) \le R(D') \le \frac{D - D'}{D - D_{\min}} \, R(D_{\min}) + \frac{D' - D_{\min}}{D - D_{\min}} \, R(D) . $$
Khi $D' \to D$, vế phải dần tới $R(D)$.
:::

Tính lồi có một ý nghĩa. Lấy một mã cho $D_0$ và một mã cho $D_1$. Dùng mã thứ nhất cho một nửa số chữ cái và mã thứ hai cho nửa còn lại. Hỗn hợp này có tốc độ bằng trung bình của hai tốc độ và có độ méo bằng trung bình của hai độ méo. Vậy tốc độ tốt nhất tại trung điểm không vượt quá trung bình của các tốc độ tốt nhất.

Một đường cong lồi kết thúc ở 0 thì trước đó không có đoạn nằm ngang nào. Giả sử $R(D') = R(D) > 0$ với các số $D < D'$ nào đó. Khi đó, tại vị trí $D'$, đoạn thẳng nối điểm của đường cong tại $D$ với một điểm của đường cong ở bên phải $D_{\max}$ nằm dưới $R(D')$, trái với tính lồi. Vậy $R$ giảm ngặt cho đến khi đạt tới 0.

::: remark rem:ratd-duality (Dung lượng và tốc độ theo độ méo)
Trong Chương 7, ma trận $W$ do tự nhiên cho, và ta chọn phân phối $p$. Ta tìm $I(p, W)$ lớn nhất, và $I$ là hàm lõm theo $p$. Bây giờ tự nhiên cho $p$, và ta chọn $W$. Ta tìm $I(p, W)$ nhỏ nhất, và $I$ là hàm lồi theo $W$. Cả hai bài toán đều có tính chất tốt, vì hai lý do trong @thm:mutu-concave-convex.
:::

::: check chk:ratd-function
1. Nguồn có các chữ cái 1, 2, 3 với xác suất bằng nhau. Các câu trả lời là 1 và 3, và $d(x, \hat x) = (x - \hat x)^2$. Tìm $D_{\min}$ và $D_{\max}$.
2. Cho $d(x, \hat x) = 0$ với mọi cặp. Hàm $R$ là gì?
3. Bạn thay $d$ bằng $2d$. Hàm $R$ thay đổi thế nào?
4. Chỉ ra rằng $R(D_{\min})$ bằng 0 nếu có một câu trả lời chung là câu trả lời gần nhất cho mỗi chữ cái $x$ có $p(x) > 0$.
:::
