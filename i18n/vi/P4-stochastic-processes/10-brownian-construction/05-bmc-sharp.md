---
title: Số mũ 1/2 là tối ưu
source: content/P4-stochastic-processes/10-brownian-construction/05-bmc-sharp.md
source_hash: "ceba9574"
translator: agent
reviewed_by: ""
---

Các mômen của các số gia không thể cho bậc $\frac12$ hay lớn hơn. Đây không phải là điểm yếu của phương pháp. Biến phân bậc hai của P3 loại trừ các bậc lớn hơn $\frac12$ trên mỗi khoảng, dù ngắn đến đâu.

::: proposition prop:bmc-not-holder (Không có bậc nào lớn hơn 1/2) {lean="none: chứng minh cần các tổng bình phương số gia và một lập luận Borel-Cantelli, một chứng minh dài mà Lean chưa có"}
Cho $B$ là một chuyển động Brown. Hầu chắc chắn không có khoảng $[a, b]$ nào với $0 \le a < b$ và không có $\gamma > \frac12$ nào sao cho quỹ đạo của $B$ liên tục Hölder bậc $\gamma$ trên $[a, b]$.
:::

::: proof
Cố định các số hữu tỉ $0 \le a < b$, và đặt
$$ Q_n = \sum_{k=1}^{2^n} \big(B_{t_k} - B_{t_{k-1}}\big)^2 , \qquad t_k = a + k (b - a) 2^{-n} . $$
Quá trình $W_t = B_{a+t} - B_a$ là một chuyển động Brown (@thm:brown-invariance). Các $Q_n$ là các tổng bình phương của nó trên $[0, b - a]$ dọc theo các phân hoạch có bước lưới $(b - a) 2^{-n}$, và các bước lưới này có tổng hữu hạn. Vậy $Q_n \to b - a$ hầu chắc chắn (@thm:brown-quadratic-variation). Cho $\Omega_{a,b}$ là một biến cố có xác suất $1$ trên đó điều này đúng, và cho $\Omega_0$ là giao của các $\Omega_{a,b}$ trên mọi cặp hữu tỉ. Biến cố này có xác suất $1$, vì các cặp là đếm được.

Cho $\omega \in \Omega_0$, và giả sử quỹ đạo liên tục Hölder trên một khoảng $[a', b']$ nào đó với bậc $\gamma > \frac12$ và hằng số $L$. Chọn các số hữu tỉ $a < b$ trong $[a', b']$. Khi đó
$$ Q_n \le 2^n \, L^2 \big((b - a) 2^{-n}\big)^{2\gamma} = L^2 (b - a)^{2\gamma} \, 2^{-n (2\gamma - 1)} \to 0 . $$
Nhưng $Q_n \to b - a > 0$, mâu thuẫn.
:::

Biến cố $\Omega_0$ được cố định trước khoảng, bậc và hằng số. Điều này quan trọng: có không đếm được khoảng, và một tập có độ đo không cho mỗi khoảng sẽ không chứng minh được gì.

@fig:bmc-quadratic vẽ hai hiệu ứng này. Các tổng bình phương ổn định gần độ dài của khoảng, dù mỗi bình phương dần tới $0$. Một quỹ đạo bậc $\gamma > \frac12$ sẽ kéo chúng xuống $0$.

::: figure fig:bmc-quadratic {fig=p4-bmc-quadratic width=1.0 panels=2}
Các tổng bình phương các bước trên các lưới nhị phân. (a) Các tổng $Q_n$ trên $[0, 1]$ theo $n$, cho năm quỹ đạo mô phỏng với $2^{16}$ bước, với các hạt giống numpy $1$ đến $5$. Tại $n = 16$, cả năm tổng nằm giữa $0.991$ và $0.999$. (b) Các tổng trên $[0, t]$ như các hàm của $t$ cho quỹ đạo của hạt giống $1$, trên các lưới với $n = 4$ và $n = 12$. Đường nét đứt là $t$.
:::

::: example ex:bmc-orders (Điều mà tổng bình phương không thấy)
Cho $X_t = \int_0^t B_s \, ds$. Các quỹ đạo của nó có đạo hàm liên tục $B$, nên chúng là hàm Lipschitz trên mỗi $[0, T]$. Cũng vì lý do đó, chúng có biến phân bậc hai bằng $0$. Vậy tổng bình phương thấy sự khác nhau giữa $B$ và quá trình trơn hơn $X$, nhưng nó không phân biệt được $X$ với một hằng số.
:::

Điều gì xảy ra ở chính bậc $\frac12$? Trong @fig:bmc-holder, thương với $\gamma = 0.5$ vẫn tăng. Bước lớn nhất trong $2^n$ bước độc lập của mức $n$ có cỡ khoảng $2^{-n/2} \sqrt{2 n \ln 2}$, nên $2^{n/2} M_n$ tăng như $\sqrt{n}$. Kết quả tiếp theo biến điều này thành một chứng minh.

::: proposition prop:bmc-half (Bậc 1/2 cũng không được) {lean="none: chứng minh cần một lập luận theo khối trên các số gia nhị phân, một lập luận dài mà Lean chưa có"}
Hầu chắc chắn quỹ đạo của $B$ không liên tục Hölder bậc $\frac12$ trên bất kỳ khoảng nào có độ dài dương.
:::

::: proof
Như trên, chỉ cần xét một khoảng $[a, b]$ có hai đầu mút hữu tỉ, và nhờ phép dịch và phép co giãn của @thm:brown-invariance, ta lấy $[0, 1]$. Cho $L > 0$. Các biến $Z_{n,k} = 2^{n/2} (B_{(k+1) 2^{-n}} - B_{k 2^{-n}})$, $0 \le k < 2^n$, độc lập với phân phối $N(0, 1)$. Đặt $q = \mathbb{P}(\lvert Z_{n,k} \rvert \le L) < 1$. Nếu quỹ đạo liên tục Hölder bậc $\frac12$ với hằng số $L$, thì $\lvert Z_{n,k} \rvert \le L$ với mọi $n$ và $k$. Với mỗi $n$, điều này có xác suất nhiều nhất là $q^{2^n}$, một số dần tới $0$. Vậy nó có xác suất $0$, và hợp trên $L = 1, 2, \ldots$ là một tập có độ đo không.
:::

Cả hai kết quả đều nói về cả một khoảng và không nói gì về một thời điểm riêng lẻ. Chương 11 tìm cỡ chính xác của bước lớn nhất, và @exr:bmc-paley1933 chỉ ra rằng không có thời điểm nào mà tại đó quỹ đạo có bậc lớn hơn $\frac12$.

::: check chk:bmc-sharp
1. Một quỹ đạo liên tục Hölder bậc $\frac34$ trên $[0, 1]$. Hãy chặn tổng bình phương các bước của nó trên lưới $D_n$.
2. Vì sao @prop:bmc-not-holder kéo theo rằng hầu như không quỹ đạo nào khả vi liên tục trên một khoảng?
3. Trong chứng minh của @prop:bmc-half, tính độc lập của các bước được dùng ở đâu?
:::
