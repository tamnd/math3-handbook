---
title: "Bổ đề Assouad"
source: content/P7-mathematical-statistics/08-minimax-bounds/06-mnlb-assouad.md
source_hash: "430aad75"
translator: agent
reviewed_by: ""
---

Nếu lấy tất cả $2^m$ từ làm giả thuyết thì một số cặp ở gần nhau. Nhưng ta có thể dùng chính các cặp gần nhau này. Tìm một từ nghĩa là tìm $m$ bit, và mỗi bit là một bài toán với hai giả thuyết (@fig:mnlb-cube).

::: figure fig:mnlb-cube {fig=p7-mnlb-cube width=0.55}
Hình lập phương $\{0, 1\}^3$. Mỗi đỉnh là một tham số. Mỗi cạnh nối hai đỉnh kề, khác nhau tại một bit, và là một kiểm định giữa hai phân phối. Bốn cạnh nét đậm là các kiểm định cho bit thứ nhất.
:::

::: theorem thm:mnlb-assouad (Bổ đề Assouad) {lean="none: dự định, với hammingDist"}
Với mỗi từ $w \in \{0, 1\}^m$, cho $P_w$ là một phân phối của mẫu và $q(w)$ là một điểm sao cho
$$ d \big( q(w), q(w') \big)^2 \ge 4 s^2 \, d_H(w, w') \quad \text{với mọi } w, w' . $$ {#eq:mnlb-cube-distance}
Gọi $\delta$ là giá trị lớn nhất của $d_{TV}(P_w, P_{w'})$ trên mọi cặp đỉnh kề, tức là các từ với $d_H(w, w') = 1$. Khi đó với mỗi ước lượng $T$
$$ \frac{1}{2^m} \sum_w E_w \, d \big( T, q(w) \big)^2 \ge \frac m2 \, s^2 (1 - \delta) . $$ {#eq:mnlb-assouad}
:::

::: proof
Gọi $\hat w$ là từ đầu tiên theo một thứ tự cố định mà $d(T, q(\hat w))$ đạt giá trị nhỏ nhất. Khi đó $d(q(\hat w), q(w)) \le 2 \, d(T, q(w))$ với mỗi $w$. Theo @eq:mnlb-cube-distance
$$ d \big( T, q(w) \big)^2 \ge s^2 d_H(\hat w, w) = s^2 \sum_{k=1}^m \mathbf{1}_{\hat w_k \ne w_k} . $$
Cố định $k$. Tất cả $2^m$ từ tạo thành $2^{m-1}$ cặp $(w, w')$ chỉ khác nhau tại bit thứ $k$. Với mỗi cặp, $\hat w_k$ là một kiểm định giữa $P_w$ và $P_{w'}$, nên theo @prop:umpt-error-sum, $P_w(\hat w_k \ne w_k) + P_{w'}(\hat w_k \ne w'_k) \ge 1 - \delta$. Vậy trung bình trên mọi $w$ của xác suất sai tại bit thứ $k$ ít nhất là $\frac12 (1 - \delta)$. Lấy tổng theo $k$, ta được khẳng định.
:::

Đây là **bổ đề Assouad**. Rủi ro lớn nhất ít nhất bằng trung bình, nên vế phải cũng là cận dưới của giá trị lớn nhất trên hình lập phương.

## Một chứng minh thứ hai

Lấy tất cả các hàm $f_w$ trong @eq:mnlb-many-bumps. Theo @eq:mnlb-hamming-loss, điều kiện của bổ đề đúng với $4 s^2 = L_1^2 \kappa \, m^{-2\beta - 1}$. Với hai đỉnh kề, entropy tương đối của hai mẫu không vượt quá $\frac{2n}{b} L_1^2 \kappa \, m^{-2\beta - 1}$. Gọi $m$ là số nguyên nhỏ nhất với $m^{2\beta + 1} \ge \frac4b L_1^2 \kappa \, n$. Khi đó entropy tương đối không vượt quá $\frac12$, nên $\delta \le \frac12$ theo bất đẳng thức Pinsker. Bổ đề cho cận dưới
$$ \frac m2 \cdot \frac{L_1^2 \kappa}{4} m^{-2\beta - 1} \cdot \frac12 = \frac{L_1^2 \kappa}{16} \, m^{-2\beta} $$ {#eq:mnlb-second-proof}
cho sai số tích phân trong trường hợp xấu nhất.

::: example ex:mnlb-constants (Các hằng số cho hàm với cận Lipschitz)
Cho $\beta = 1$ trong mô hình hồi quy với các sai số từ $N(0, \sigma^2)$. Ta nêu các cận khi $n \to \infty$ cho sai số tích phân trên $[0, 1]$, dưới dạng bội của $L^{2/3} (\sigma^2/n)^{2/3}$.

Với các cận dưới, cho mỗi ô một hàm hình lều $\pm \frac Lm t(mx - k + 1)$ với $t(u) = \min(u, 1 - u)$. Để thuộc lớp này, chỉ cần một cận cho hệ số góc, nên các lều có thể chạm nhau. Ta có $\int_0^1 t^2 = \frac{1}{12}$, và với hai đỉnh kề, tích phân của bình phương hiệu là $4 s^2 = \frac{L^2}{3 m^3}$. Hai phân phối là phân phối chuẩn, nên $1 - \delta \approx 2 \Phi(-v)$ với $v^2 = \frac{n s^2}{\sigma^2}$. Cận $m s^2 \Phi(-v)$ của @thm:mnlb-assouad bằng $12^{-1/3} v^{4/3} \Phi(-v)$ nhân với đơn vị của ta. Cách chọn tốt nhất $v = 0.915$ cho $0.0699$.

Với cùng các hàm hình lều đó và các từ của @lem:mnlb-varshamov-gilbert, cận Fano ít nhất là $s^2 \cdot \frac m8 \big( 1 - \frac{16 v^2}{\ln 2} \big)$. Cách chọn $v$ tốt nhất cho $0.0022$.

Với cận trên, lấy hạch $1 - \lvert u \rvert$. Tại một điểm bên trong $(0, 1)$, bình phương độ chệch không vượt quá $\frac{L^2 h^2}{9}$, và phương sai là $\frac{2 \sigma^2}{3 n h}$, sai khác các thừa số tiến tới $1$. Với $h$ tốt nhất, tổng là $0.693$. Hai đoạn có độ dài $h$ ở hai đầu mút không có ảnh hưởng trong giới hạn.
:::

Vậy với bài toán này, cận trên gấp $10$ lần cận từ bổ đề Assouad, và gấp $316$ lần cận từ bổ đề Fano với các từ của ta. Tất cả đều có cùng tốc độ.

| Phương pháp | Các giả thuyết | Phù hợp với | Điểm yếu |
| --- | --- | --- | --- |
| Le Cam (@thm:mnlb-le-cam) | hai phân phối | một số, chẳng hạn $f(x_0)$ | quá nhỏ nếu có nhiều số chưa biết |
| Fano (@lem:mnlb-fano) | $M$ phân phối có khoảng cách lớn | khoảng cách bất kỳ; chỉ cần nhiều điểm | hằng số nhỏ |
| Assouad (@thm:mnlb-assouad) | một hình lập phương với $2^m$ phân phối | một tổn thất là tổng theo $m$ phần | cần có dạng hình lập phương |

::: check chk:mnlb-assouad
1. Với $m = 1$, @thm:mnlb-assouad nói gì? So sánh với @thm:mnlb-le-cam.
2. Một hình lập phương với $m = 10$ có bao nhiêu kiểm định giữa các đỉnh kề?
3. Ước lượng trong bổ đề Assouad không nhất thiết phải ứng với một từ. Chứng minh dùng điều này ở đâu?
:::
