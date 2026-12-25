---
title: "Liên kết: kiểm định Kolmogorov-Smirnov"
source: content/P4-stochastic-processes/13-donsker/08-dnsk-link-p2.md
source_hash: "5d03e72e"
translator: agent
reviewed_by: ""
---

Mục này giải thích một phân phối giới hạn mà P2 sử dụng. Phần còn lại của chương không phụ thuộc vào mục này.

## Khoảng cách lớn nhất của một hàm phân phối thực nghiệm {#sec:dnsk-largest-gap link=P2}

Cho $U_1, \ldots, U_n$ độc lập và có phân phối đều trên $[0, 1]$, với hàm phân phối thực nghiệm $F_n(t) = \frac1n \#\{i : U_i \le t\}$. Với $t$ cố định, số $n F_n(t)$ có phân phối nhị thức. Vậy $\sqrt n (F_n(t) - t)$ tiến tới $N(0, t (1 - t))$ theo phân phối, và đó là phân phối của một [[brownian-bridge|cầu Brown]] tại thời điểm $t$. Tại nhiều thời điểm, giới hạn là vectơ các giá trị của cầu. Điều này suy ra từ định lý giới hạn trung tâm cho các vectơ gồm các hàm chỉ thị $\mathbf{1}\{U_i \le t_j\}$, có các hiệp phương sai $\min(s, t) - st$. Như trong @thm:dnsk-donsker, toàn bộ quỹ đạo hội tụ (@fig:dnsk-bridge).

Hàm $F_n$ có bước nhảy, nên nó không thuộc $C[0, 1]$. Gọi $U_{(1)} \le \cdots \le U_{(n)}$ là các điểm xếp theo thứ tự, và gọi $G_n$ là đường gấp khúc qua $(0, 0)$, các điểm $(U_{(i)}, \frac{i}{n+1})$ và $(1, 1)$. Hầu chắc chắn các $U_{(i)}$ khác nhau, và khi đó $\lvert F_n - G_n \rvert \le \frac1n$. Vậy $G_n$ có cùng các giới hạn.

::: proposition prop:dnsk-empirical (Quá trình thực nghiệm đều) {lean="none: chứng minh dựa vào nguyên lý bất biến Donsker, mà Lean chưa có"}
Cho $X$ là một cầu Brown. Khi đó $\sqrt n (G_n(t) - t)_{0 \le t \le 1} \Rightarrow X$ trên $C[0, 1]$. Do đó với thống kê Kolmogorov-Smirnov $D_n = \sup_t \lvert F_n(t) - t \rvert$, ta có $\sqrt n \, D_n \Rightarrow \max_t \lvert X_t \rvert$.
:::

Ta phát biểu phần đầu mà không chứng minh [@billingsley1999]. Chứng minh thường gặp làm việc trong không gian $D[0, 1]$ các quỹ đạo có bước nhảy. Phần thứ hai được suy ra từ định lý ánh xạ liên tục, vì $\lvert \sqrt n D_n - \max_t \sqrt n \lvert G_n(t) - t \rvert \rvert \le \frac{1}{\sqrt n}$. Nó cũng có một chứng minh từ @thm:dnsk-donsker với các bước có phân phối mũ (@exr:dnsk-exponential-ks).

P2 phát biểu rằng $\mathbb{P}(\sqrt n \, D_n \le a)$ tiến tới hàm Kolmogorov $K(a)$ (@eq:perm-kolmogorov). Vậy giờ đây ta có thể nói $K$ là gì. Đó là hàm phân phối của giá trị tuyệt đối lớn nhất của một cầu Brown,
$$ \mathbb{P}\big(\max_{t \le 1} \lvert X_t \rvert \le a\big) = K(a) = 1 - 2 \sum_{k \ge 1} (-1)^{k-1} e^{-2 k^2 a^2} , \qquad a > 0 . $$ {#eq:dnsk-kolmogorov}
Khoảng cách về một phía thì đơn giản hơn. Theo @ex:ctm-bridge, giới hạn của $\mathbb{P}(\sqrt n \sup_t (F_n(t) - t) \ge a)$ là $e^{-2 a^2}$. Với $a$ lớn, số hạng đầu $2 e^{-2 a^2}$ gần như là toàn bộ $1 - K(a)$, mỗi phía đóng góp một $e^{-2 a^2}$.

::: figure fig:dnsk-bridge {fig=p4-dnsk-bridge width=1.0 panels=2}
(a) Quá trình $\sqrt n (F_n(t) - t)$ với $n = 1000$ điểm đều mô phỏng. (b) Một cầu Brown mô phỏng trên một lưới có $1000$ bước. Hạt giống numpy là $17$. Các đường chấm chấm nằm tại $\pm 1.358$, và một quỹ đạo của cầu rời khỏi dải giữa chúng với xác suất $0.05$.
:::

::: example ex:dnsk-quakes (Thời điểm của các trận động đất lớn)
Danh mục của @ex:ppp-quiet-months có $457$ trận động đất trong $30$ năm từ $1990$ đến $2019$. Giả sử chúng tạo thành một quá trình Poisson thuần nhất. Khi đó, khi biết số trận, các thời điểm độc lập và có phân phối đều trên $30$ năm này (@prop:ppp-conditional). Ta co giãn $30$ năm này thành $[0, 1]$. Khoảng cách lớn nhất giữa $F_n$ và đường chéo là $D_n = 0.03028$. Vậy $\sqrt n \, D_n = 0.647$, và $1 - K(0.647) = 0.80$. Kiểm định không bác bỏ cường độ hằng. Nó nhìn vào diễn biến dài hạn của bản ghi. Nó không thấy rằng một số trận động đất đến thành cặp trong vòng một ngày, như Chương 5 đã cho thấy.
:::

## Các tham số từ chính dữ liệu đó {#sec:dnsk-fitted link=P2}

Giới hạn này đúng với một phân phối được cố định trước khi xem dữ liệu. Nếu ta khớp các tham số với dữ liệu, quỹ đạo $F_n$ được so sánh với một đường cong đi theo nó. Khi đó quá trình có một giới hạn khác, không phải là cầu Brown, và phân phối giới hạn của khoảng cách lớn nhất không phải là $K$. Đây là @pit:perm-ks-estimated trong ngôn ngữ của các quỹ đạo.

Phép thử Go lấy $20000$ mẫu, mỗi mẫu gồm $100$ số chuẩn tắc, với hạt giống $5$. Với trung bình và phương sai đúng, $\sqrt n \, D_n$ lớn hơn $1.358$ với một tỉ lệ $0.0428$ các mẫu. Với trung bình và phương sai của mẫu, tỉ lệ này là $0.00015$, và $95$ phần trăm các giá trị nhỏ hơn $0.894$. Vậy một kiểm định dùng bảng của $K$ hầu như không bao giờ bác bỏ ở đây.
