---
title: Không đâu đơn điệu
source: content/P4-stochastic-processes/11-brownian-paths/05-bpth-nowhere.md
source_hash: "976f3bd1"
translator: agent
reviewed_by: ""
---

P3 chứng minh rằng hầu hết mọi quỹ đạo không có đạo hàm tại bất kỳ thời điểm nào (@thm:brown-nowhere-differentiable). Một hàm đơn điệu có đạo hàm tại hầu hết mọi thời điểm (@thm:ldiff-monotone), nên hầu như không quỹ đạo nào đơn điệu trên một khoảng. Các không điểm gần thời điểm $0$ cho một chứng minh trực tiếp ngắn gọn, và chúng còn giúp định vị các cực đại.

::: proposition prop:bpth-nowhere-monotone (Không có khoảng đơn điệu) {lean="none: chứng minh cần một hợp đếm được trên các khoảng có đầu mút hữu tỉ và dấu của các số gia, một lập luận dài mà Lean chưa có"}
Hầu chắc chắn quỹ đạo không đơn điệu trên bất kỳ khoảng nào có độ dài dương.
:::

::: proof
Cho $r \ge 0$ là một số hữu tỉ. Theo @cor:bpth-zeros-near-zero áp dụng cho chuyển động Brown $(B_{r+t} - B_r)_{t \ge 0}$, hầu chắc chắn mỗi khoảng $(r, r + \varepsilon)$ chứa các thời điểm $u$ với $B_u > B_r$ và các thời điểm $v$ với $B_v < B_r$. Hầu chắc chắn điều này đúng với mọi số hữu tỉ $r \ge 0$. Một khoảng có độ dài dương chứa một số hữu tỉ $r$ ở phần trong của nó. Ở bên phải $r$, quỹ đạo nhận giá trị ở cả hai phía của $B_r$, nên nó không đơn điệu.
:::

Các thời điểm hữu tỉ là đếm được, nên một biến cố không đáng kể dùng được cho tất cả chúng, và mỗi khoảng đều chứa một thời điểm như vậy. Ý tưởng tương tự áp dụng cho các cực đại địa phương. Một thời điểm $t > 0$ là một cực đại địa phương của quỹ đạo nếu $B_u \le B_t$ với mọi $u$ trong một khoảng quanh $t$. Nó là cực đại địa phương ngặt nếu $B_u < B_t$ với mọi $u \ne t$ trong một khoảng quanh $t$.

::: proposition prop:bpth-local-maxima (Các cực đại địa phương) {lean="none: chứng minh cần phân phối của các cực đại trên các khoảng rời nhau, mà Lean chưa có"}
Hầu chắc chắn mọi cực đại địa phương của quỹ đạo đều ngặt, và tập các thời điểm cực đại địa phương là đếm được và trù mật trong $[0, \infty)$. Điều tương tự đúng cho các cực tiểu địa phương.
:::

::: proof
Với các số hữu tỉ $0 \le a < b$, gọi $M_{a,b}$ là giá trị lớn nhất của $B$ trên $[a, b]$.

*Trù mật.* Hầu chắc chắn quỹ đạo có giá trị lớn hơn $B_a$ tại những thời điểm ngay sau $a$, như trong chứng minh vừa rồi. Với đầu mút phải, xét $R_u = B_b - B_{b-u}$, $0 \le u \le b$. Với $u, v \le b$, hiệp phương sai của nó là $b - (b - v) - (b - u) + \min(b - u, b - v) = \min(u, v)$, nên nó có các phân phối đồng thời của một chuyển động Brown trên $[0, b]$. Chứng minh của @cor:bpth-zeros-near-zero chỉ dùng các giá trị tại những thời điểm hữu tỉ gần $0$, nên hầu chắc chắn $R$ nhận giá trị âm tại những thời điểm gần $0$ tùy ý. Điều này có nghĩa là $B$ có giá trị lớn hơn $B_b$ ngay trước $b$. Vậy $M_{a,b}$ đạt được bên trong $(a, b)$, và tại đó quỹ đạo có một cực đại địa phương. Điều này đúng hầu chắc chắn cho mọi cặp số hữu tỉ $a < b$ cùng một lúc.

*Ngặt.* Cho $a < b < c < d$ là các số hữu tỉ, $a \ge 0$. Khi đó
$$ M_{c,d} - M_{a,b} = (M_{c,d} - B_c) + (B_c - B_b) + (B_b - M_{a,b}) . $$
Ba số hạng là hàm của các số gia trên $[c, d]$, $[b, c]$ và $[a, b]$, nên chúng độc lập. Số hạng ở giữa có phân phối chuẩn với phương sai dương. Một tổng các biến độc lập không có nguyên tử nếu một trong các biến đó không có nguyên tử, nên $\mathbb{P}(M_{a,b} = M_{c,d}) = 0$. Hầu chắc chắn $M_{a,b} \ne M_{c,d}$ với mọi bộ thời điểm hữu tỉ như vậy.

Lấy một quỹ đạo có tính chất này, và giả sử $t$ là một cực đại địa phương không ngặt. Khi đó có $\eta \in (0, t)$ và $u \ne t$ với $\lvert u - t \rvert < \eta$, $B_u = B_t$, và $B_v \le B_t$ khi $\lvert v - t \rvert < \eta$. Chọn các số hữu tỉ $a < b < c < d$ trong $(t - \eta, t + \eta)$ sao cho $[a, b]$ chứa số nhỏ hơn trong hai số $u, t$ và $[c, d]$ chứa số lớn hơn. Khi đó $M_{a,b} = B_t = M_{c,d}$, mâu thuẫn.

*Đếm được.* Với một cực đại địa phương ngặt $t$, chọn các số hữu tỉ $a < t < b$ sao cho $B_u < B_t$ với mọi $u \ne t$ trong $[a, b]$. Cặp $(a, b)$ xác định $t$, và có đếm được các cặp như vậy. Quá trình $-B$ cho các khẳng định về cực tiểu.
:::

Trên một lưới, một thời điểm bên trong là cực đại địa phương nếu bước ngay trước nó dương và bước ngay sau nó âm. Điều này xảy ra với xác suất $\frac14$, nên một lưới gồm $n$ bước có trung bình $(n - 1)/4$ cực đại địa phương. @fig:bpth-local-maxima cho thấy hai lưới.

::: figure fig:bpth-local-maxima {fig=p4-bpth-local-maxima width=1.0 panels=2}
Các cực đại địa phương của một quỹ đạo mô phỏng trên hai lưới, từ hạt giống numpy $4$. Mỗi chấm đánh dấu một thời điểm lưới có giá trị lớn hơn giá trị tại hai thời điểm kề nó. (a) Lưới với bước lưới $2^{-5}$ có $8$ điểm như vậy. (b) Lưới với bước lưới $2^{-9}$ có $134$ điểm, khoảng một phần tư trong số $511$ thời điểm bên trong của nó.
:::

::: example ex:bpth-exceptional (Những thời điểm luật lôgarit lặp không đúng)
Cố định một thời điểm $s > 0$. Theo @cor:bpth-local-lil, giới hạn trên của $(B_{s+h} - B_s) / \sqrt{2 h \log \log(1/h)}$ bằng $1$ hầu chắc chắn. Vậy hầu chắc chắn $s$ không phải là cực đại địa phương. Nhưng hầu hết mọi quỹ đạo đều có cực đại địa phương, và tại mỗi cực đại đó thương không vượt quá $0$ khi $h$ nhỏ. Vậy có những thời điểm ngẫu nhiên mà tại đó luật không đúng, và chúng nằm trù mật. Biến cố không đáng kể của hệ quả phụ thuộc vào $s$, và hợp của các biến cố không đáng kể này trên mọi $s > 0$ chứa hầu hết mọi quỹ đạo.
:::

Ví dụ này cho thấy các thời điểm hữu tỉ làm được gì và không làm được gì. Một tính chất của các khoảng truyền từ đếm được các khoảng sang mọi khoảng. Một tính chất đúng hầu chắc chắn tại từng thời điểm riêng lẻ không nhất thiết đúng tại mọi thời điểm.

::: check chk:bpth-nowhere
1. Hầu chắc chắn, có phải giá trị lớn nhất của $B$ trên $[0, 1]$ chỉ đạt được tại một thời điểm duy nhất?
2. Vì sao tổng các biến độc lập không có nguyên tử nếu một trong các biến đó có phân phối $N(0, \sigma^2)$ với $\sigma > 0$?
3. Hầu chắc chắn, giá trị nhỏ nhất của $B$ trên $[0, 1]$ đạt được tại bao nhiêu thời điểm? Trả lời câu hỏi tương tự cho $\lvert B \rvert$.
:::
