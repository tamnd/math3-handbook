---
title: "Dung lượng giải mã danh sách"
source: content/D5-coding-theory/13-list-decoding/03-ldec-capacity.md
source_hash: "080c3ef1"
translator: agent
reviewed_by: ""
---

Cận Johnson đúng cho mọi mã có một khoảng cách cho trước, và có những mã làm tốt hơn nhiều. Tỉ lệ $\rho$ lớn nhất mà với nó một mã có tốc độ $R$ vẫn có thể có các danh sách ngắn là bao nhiêu?

::: theorem thm:ldec-capacity (Mã ngẫu nhiên có danh sách ngắn) {lean="none: rests on thm:chan-ball-entropy"}
Cho $A$ có $q \ge 2$ chữ cái, cho $0 < \rho < \theta$ và $0 < \varepsilon < 1 - h_q(\rho)$. Đặt $L = \lceil 1/\varepsilon \rceil$ và $M = \lceil q^{(1 - h_q(\rho) - \varepsilon)n} \rceil$. Chọn các từ $X_1, \dots, X_M \in A^n$ một cách độc lập, mỗi từ có phân phối đều trên $A^n$. Với xác suất ít nhất $1 - 2q^{-\varepsilon n}$, mỗi quả cầu bán kính $\lfloor \rho n \rfloor$ chứa $X_i$ với nhiều nhất $L$ chỉ số $i$. Trong trường hợp này, $\{X_1, \dots, X_M\}$ là một mã giải mã được theo danh sách $(\rho, L)$ có ít nhất $M/L$ từ.
:::

::: proof
Đặt $V = V_q(n, \lfloor \rho n \rfloor)$. Theo @thm:chan-ball-entropy và vì $h_q$ tăng trên $[0, \theta]$, ta có $V \le q^{h_q(\rho) n}$. Nếu khẳng định thứ nhất sai thì có một tâm $y$ và một tập gồm $L + 1$ chỉ số $i$ với $X_i \in B(y, \lfloor \rho n \rfloor)$. Với $y$ cố định và các chỉ số cố định, biến cố này có xác suất $(V/q^n)^{L+1}$, vì các từ độc lập. Có $q^n$ tâm và $\binom{M}{L+1} \le M^{L+1}/(L + 1)!$ tập chỉ số. Số mũ trong $M$ dương, nên $M \le 2q^{(1 - h_q(\rho) - \varepsilon)n}$. Xác suất để một trong các biến cố này xảy ra không quá tổng các xác suất của chúng. Vậy nó không quá
$$ q^n \cdot \frac{2^{L+1}}{(L + 1)!} \, q^{(1 - h_q(\rho) - \varepsilon) n (L + 1)} \, q^{(h_q(\rho) - 1) n (L + 1)} = \frac{2^{L+1}}{(L + 1)!} \, q^{n - \varepsilon n (L + 1)} . $$ {#eq:ldec-union}
Vì $L \ge 1$, phân số không quá 2. Vì $L \ge 1/\varepsilon$, ta có $\varepsilon (L + 1) \ge 1 + \varepsilon$, và số mũ không quá $-\varepsilon n$.

Bây giờ giả sử khẳng định đó đúng. Tập $C = \{X_1, \dots, X_M\}$ có nhiều nhất $L$ phần tử trong mỗi quả cầu. Quả cầu quanh $X_i$ chứa $X_j$ với mỗi $j$ mà $X_j = X_i$. Vậy mỗi từ xuất hiện nhiều nhất $L$ lần, và $|C| \ge M/L$.
:::

Vậy với $n$ lớn, hầu hết mọi cách chọn đều cho một mã có tốc độ ít nhất $1 - h_q(\rho) - \varepsilon - (\log_q L)/n$. Ta không nhận được một mã tường minh. Mệnh đề tiếp theo nói rằng không thể có tốc độ cao hơn.

::: proposition prop:ldec-capacity-converse (Trên dung lượng, có những danh sách dài) {lean="none: rests on thm:chan-ball-entropy"}
Cho $0 < \rho < \theta$ và $0 < \varepsilon \le h_q(\rho)$. Có một số $n_0$ sao cho điều sau đúng với $n \ge n_0$. Nếu $C \subseteq A^n$ có ít nhất $q^{(1 - h_q(\rho) + \varepsilon)n}$ từ thì có một quả cầu bán kính $\lfloor \rho n \rfloor$ chứa ít nhất $q^{\varepsilon n/2}$ từ mã.
:::

::: proof
Đặt $e = \lfloor \rho n \rfloor$. Trung bình của $|C \cap B(y, e)|$ trên mọi $y \in A^n$ là $|C| \, V_q(n, e)/q^n$, như trong @eq:ldec-average. Có một $y$ cho giá trị ít nhất bằng trung bình. Theo @thm:chan-ball-entropy, giá trị trung bình ít nhất bằng
$$ \frac{1}{n + 1} \, q^{(h_q(e/n) - h_q(\rho) + \varepsilon) n} . $$
Ta có $e/n \to \rho$ và $h_q$ liên tục. Với $n$ lớn, ta có $h_q(e/n) \ge h_q(\rho) - \varepsilon/4$ và $n + 1 \le q^{\varepsilon n/4}$, nên giá trị trung bình ít nhất bằng $q^{\varepsilon n/2}$.
:::

Hai kết quả gặp nhau tại một số. **Dung lượng giải mã danh sách** ứng với tỉ lệ lỗi $\rho$ là tốc độ $1 - h_q(\rho)$.

::: example ex:ldec-capacity (Một phần năm số bit bị sai)
Cho $q = 2$ và $\rho = 0.2$. Dung lượng giải mã danh sách là $1 - h(0.2) \approx 0.278$. Để sửa một tỉ lệ lỗi $0.2$ với chỉ một câu trả lời, một mã cần khoảng cách tương đối lớn hơn $0.4$. Theo @prop:ldec-elias-bassalygo, các mã như vậy có tốc độ không quá $1 - h(J_2(0.4)) \approx 0.150$ trong giới hạn. Vậy các danh sách cho phép tốc độ gần gấp đôi.
:::

Với $q$ lớn, hàm entropy gần với hàm đồng nhất. Theo @eq:cbd-large-q
$$ 1 - \rho - \frac{1}{\log_2 q} \le 1 - h_q(\rho) \le 1 - \rho . $$ {#eq:ldec-large-q}
Vậy với tốc độ $R$ và $q$ lớn, tỉ lệ lỗi có thể gần $1 - R$. Theo cận Singleton, giải mã duy nhất dừng lại ở $(1 - R)/2$. @fig:ldec-tradeoff so sánh dung lượng với các thuật toán của các mục tiếp theo.

::: figure fig:ldec-tradeoff {fig=d5-ldec-tradeoff width=0.8}
Tỉ lệ lỗi theo tốc độ, cho các mã Reed-Solomon dài và cho dung lượng khi $q$ lớn. Từ dưới lên tại $R = 0.1$: giải mã duy nhất, ước lượng cho thuật toán Sudan, bán kính đúng của thuật toán đó, thuật toán Guruswami-Sudan, và dung lượng.
:::

Số $1 - h(\rho)$ cũng là giới hạn trong @thm:chan-shannon-bsc. Ở đó các lỗi là ngẫu nhiên, và bộ giải mã đưa ra một câu trả lời. Ở đây mọi mẫu gồm $\rho n$ lỗi đều được phép, và câu trả lời là một danh sách ngắn. P5 (Lý thuyết thông tin) nghiên cứu dung lượng của các kênh nói chung.

::: check chk:ldec-capacity
1. Trong @thm:ldec-capacity, cho $q = 2$, $\rho = 0.1$ và $\varepsilon = 0.03$. Tìm $L$. Cho biết giá trị $h(0.1) \approx 0.469$. Tốc độ của mã là bao nhiêu khi $n$ lớn?
2. Vì sao chứng minh của @thm:ldec-capacity đếm các chỉ số chứ không đếm các từ?
3. Một mã có tốc độ $0.6$ trên một bảng chữ cái lớn có thể giải mã được theo danh sách $(0.5, L)$ với một $L$ cố định và mọi $n$ lớn không? Dùng @prop:ldec-capacity-converse với một $\varepsilon \le h_q(0.5)$ nhỏ.
:::
