---
title: "Cái giá của việc không biết nguồn là một dung lượng"
source: content/P5-information-theory/07-channel-capacity/08-cpty-redundancy.md
source_hash: "1c763458"
translator: agent
reviewed_by: ""
---

Một bộ mã hóa phải lưu một từ $x$ thuộc một tập hữu hạn $\mathcal{X}$. Từ này đến từ một trong hữu hạn nguồn, và bộ mã hóa biết danh sách các nguồn nhưng không biết nguồn nào đang hoạt động. Theo Chương 5, một mã là một phân phối $q$ trên $\mathcal{X}$, sai khác khoảng hai bit cho cả từ: từ $x$ tốn khoảng $\log \frac1{q(x)}$ bit.

Cho $p_\theta$ với $\theta$ thuộc một tập hữu hạn $\Theta$ là phân phối của các nguồn. Nếu nguồn $\theta$ đang hoạt động, thì chi phí trung bình là $H(p_\theta) + D(p_\theta \,\Vert\, q)$ theo @eq:mutu-cross. Độ phân kỳ là cái giá thêm phải trả cho phân phối sai, và ta gọi nó là *độ dư thừa* của $q$ đối với $p_\theta$. Bộ mã hóa muốn có một phân phối $q$ tốt cho mỗi nguồn. Vậy cái giá của việc không biết nguồn là
$$ R(\Theta) = \min_{q} \max_{\theta \in \Theta} D(p_\theta \,\Vert\, q) . $$ {#eq:cpty-price}

Hãy so sánh công thức này với @eq:cpty-minimax. Các phân phối $p_\theta$ là các hàng của một ma trận, mỗi nguồn một hàng. Chúng lập thành một kênh từ $\Theta$ đến $\mathcal{X}$: đầu vào là tên của nguồn, và đầu ra là từ. Không có ai gửi gì qua kênh này. Nhưng công thức thì như nhau.

::: theorem thm:cpty-redundancy (Định lý độ dư thừa và dung lượng) {lean="none: chưa có trong Mathlib"}
Cho $(p_\theta)_{\theta \in \Theta}$ là một họ hữu hạn các phân phối trên một tập hữu hạn $\mathcal{X}$. Giá trị nhỏ nhất trong @eq:cpty-price tồn tại, và $R(\Theta)$ là dung lượng của kênh $\theta \mapsto p_\theta$. Nếu $w$ là một phân phối đầu vào tốt nhất của kênh này, thì hỗn hợp
$$ q^* = \sum_{\theta} w(\theta) \, p_\theta $$
là phân phối duy nhất đạt tới giá trị nhỏ nhất. Mỗi nguồn có $w(\theta) > 0$ có độ dư thừa $D(p_\theta \,\Vert\, q^*) = R(\Theta)$.
:::

::: proof
Các khẳng định đầu là @cor:cpty-minimax cho kênh này, vì $q^*$ là phân phối đầu ra của $w$. Khẳng định cuối là @thm:cpty-kkt.
:::

Đây là **định lý độ dư thừa và dung lượng** cho các họ hữu hạn. Định lý cho biết cách phòng xa. Hãy trộn các nguồn với các trọng số $w$, và mã hóa như thể hỗn hợp này là nguồn đúng. Các trọng số không phải là một niềm tin về các nguồn. Chúng được chọn sao cho không nguồn nào tốn hơn các nguồn khác, và một nguồn vốn đã rẻ thì nhận trọng số 0.

Định lý cũng chặn cái giá này. Theo @thm:cpty-exists, $R(\Theta) \le \log |\Theta|$. Đây là chi phí của một kế hoạch mà ai cũng nghĩ ra: trước hết nêu tên của nguồn, rồi dùng mã riêng của nguồn đó. Dung lượng cho biết một bộ mã hóa tốt tiết kiệm được bao nhiêu trong số $\log |\Theta|$ này. Nếu khó phân biệt được các từ của hai nguồn, thì hầu như không cần đến tên của nguồn.

## Hai đồng xu

Cho từ là kết quả của $n$ lần tung một đồng xu cho 1 với xác suất 0.4 hoặc 0.6. Với $n = 1$, kênh $\theta \mapsto p_\theta$ là kênh nhị phân đối xứng với nhiễu 0.4, và cái giá là $1 - h(0.4) = 0.029$ bit. Với $n$ lớn, từ cho thấy đó là đồng xu nào, và ta chờ đợi cái giá của việc nêu tên đồng xu, tức là 1 bit.

::: proposition prop:cpty-two-coins (Hai nguồn có các chữ cái độc lập) {lean="none: chưa có trong Mathlib"}
Cho $p \ne q$ là các phân phối trên một tập hữu hạn, và cho $R_n$ là cái giá @eq:cpty-price đối với hai nguồn $p^n$ và $q^n$. Đặt $\varrho = \sum_x \sqrt{p(x) q(x)}$. Khi đó $\varrho < 1$ và
$$ 1 - \frac{3}{\sqrt2 \, \ln 2} \, \varrho^n \le R_n \le 1 \qquad \text{với mỗi } n \ge 1 . $$ {#eq:cpty-two-sources}
:::

::: proof
Cận trên là $\log 2$. Với mỗi chữ cái, $\sqrt{p(x) q(x)} \le \frac12 (p(x) + q(x))$, và đẳng thức chỉ xảy ra nếu $p(x) = q(x)$. Hai phân phối khác nhau, nên lấy tổng theo $x$ ta được $\varrho < 1$.

Với cận dưới, cho mỗi nguồn trọng số $\frac12$. Gọi $\theta$ là nguồn và $X^n$ là từ. Theo @thm:cpty-redundancy, $R_n \ge I(\theta; X^n) = 1 - H(\theta \mid X^n)$. Từ $x$ có xác suất $m(x) = \frac12 (p^n(x) + q^n(x))$. Khi biết một từ có $m(x) > 0$, nguồn thứ nhất có xác suất $u = \frac{p^n(x)}{2 m(x)}$, và entropy của $\theta$ là $h(u)$.

Ta cần một cận cho $h$. Đặt $v = \min(u, 1 - u)$. Theo @eq:entr-small, $v \ln \frac1v \le 2 \sqrt v$. Và $\ln s \le s - 1$ với $s = \frac1{1 - v}$ cho $(1 - v) \ln \frac1{1 - v} \le v \le \sqrt v$. Vì $\max(u, 1 - u) \ge \frac12$, ta có $v \le 2 u (1 - u)$. Gộp lại,
$$ h(u) \le \frac{3 \sqrt v}{\ln 2} \le \frac{3 \sqrt2}{\ln 2} \sqrt{u (1 - u)} = \frac{3 \sqrt2}{\ln 2} \cdot \frac{\sqrt{p^n(x) q^n(x)}}{2 m(x)} . $$
Nhân với $m(x)$ rồi lấy tổng theo mọi từ. Tổng của $\sqrt{p^n(x) q^n(x)}$ theo mọi từ là $\varrho^n$, vì tổng này tách thành tích của $n$ tổng, mỗi tổng theo một chữ cái. Vậy $H(\theta \mid X^n) \le \frac{3 \sqrt2}{2 \ln 2} \varrho^n = \frac3{\sqrt2 \ln 2} \varrho^n$.
:::

Với các đồng xu 0.4 và 0.6, ta có $\varrho = 2 \sqrt{0.24} = 0.980$. Các cái giá chính xác là 0.029 bit với $n = 1$, 0.247 với $n = 10$, 0.729 với $n = 50$ và 0.917 với $n = 100$. @fig:cpty-redundancy cho thấy các giá trị này.

::: figure fig:cpty-redundancy {fig=p5-cpty-redundancy width=0.8}
Cái giá của việc không biết đồng xu nào trong hai đồng xu đã được tung $n$ lần. Đường cong phía trên: các đồng xu có xác suất 0.4 và 0.6. Đường cong phía dưới: 0.5 và 0.6. Cả hai cái giá đều nhỏ hơn 1 bit.
:::

Với các đồng xu 0.4 và 0.6, các trọng số tốt nhất bằng nhau. Kênh không thay đổi nếu ta đổi chỗ hai đồng xu và đồng thời đổi chỗ 0 và 1 trong mọi từ. Vậy $I$ có cùng giá trị với các trọng số $(w, 1 - w)$ và $(1 - w, w)$, và theo @thm:mutu-concave-convex các trọng số $(\frac12, \frac12)$ ít nhất tốt bằng cả hai. Với các đồng xu 0.5 và 0.6 không có tính đối xứng như vậy, và các cái giá trong hình được tìm bằng máy tính.

Hai đồng xu tốn không quá 1 bit, với các văn bản có độ dài bất kỳ. Trong @sec:lziv-redundancy, bộ mã hóa hoàn toàn không biết xác suất, nên $\theta$ có thể là một số bất kỳ trong $[0, 1]$. Chương 6 chứng minh rằng khi đó cái giá tăng theo $n$ và không bị chặn, xấp xỉ như $\frac12 \log n$. Một từ dài hơn có thể phân biệt được nhiều giá trị của $\theta$ hơn.

::: check chk:cpty-redundancy
1. Các nguồn là $p_1 = (1, 0, 0)$, $p_2 = (0, 1, 0)$ và $p_3 = (0, 0, 1)$. Tìm $R(\Theta)$ và $q$ tốt nhất.
2. Thêm nguồn thứ tư $p_4 = (\frac13, \frac13, \frac13)$ vào ba nguồn này. Điều gì thay đổi?
3. Một bộ mã hóa dùng hỗn hợp với các trọng số bằng nhau cho một họ gồm $k$ nguồn. Chỉ ra rằng không nguồn nào có độ dư thừa lớn hơn $\log k$.
:::
