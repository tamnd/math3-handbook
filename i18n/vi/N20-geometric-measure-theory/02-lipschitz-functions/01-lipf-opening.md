---
title: "Đạo hàm theo hướng là chưa đủ"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/01-lipf-opening.md
source_hash: "8e2da095"
translator: agent
reviewed_by: ""
---

Giả sử một hàm nhiều biến có đạo hàm dọc theo mọi đường thẳng qua một điểm. Nó có khả vi tại điểm đó không?

::: example ex:lipf-slopes (Các độ dốc không tuyến tính)
Đặt $g(x, y) = \frac{x^2 y}{x^2 + y^2}$ và $g(0, 0) = 0$. Với mọi số thực $t$ và mọi vectơ $v$, ta có $g(tv) = t \, g(v)$. Vậy thu hẹp của $g$ trên mỗi đường thẳng qua $0$ là tuyến tính, và đạo hàm tại $0$ theo hướng $v$ tồn tại và bằng $g(v)$.

Các số này không tuyến tính theo $v$. Độ dốc bằng $0$ theo các hướng $(1, 0)$ và $(0, 1)$, nên một đạo hàm tại $0$ sẽ phải là ánh xạ không. Nhưng $g(1, 1) = \frac12$. Hàm này không khả vi tại $0$.

Có phải $g$ quá gồ ghề đối với phép tính vi phân không? Ở ngoài điểm $0$, các đạo hàm riêng của nó là
$$ \partial_x g = \frac{2xy^3}{(x^2 + y^2)^2} , \qquad \partial_y g = \frac{x^2 (x^2 - y^2)}{(x^2 + y^2)^2} . $$ {#eq:lipf-slopes-gradient}
Vì $2|xy| \le x^2 + y^2$, không đạo hàm nào có giá trị tuyệt đối lớn hơn $1$. Vậy $|\nabla g| \le \sqrt2$ ở ngoài điểm $0$. Theo định lý giá trị trung bình, $|g(p) - g(q)| \le \sqrt2 \, |p - q|$ nếu đoạn thẳng từ $p$ đến $q$ không chứa $0$. Các cặp khác là giới hạn của những cặp như vậy, và $g$ liên tục. Vậy cận này đúng với mọi $p$ và $q$.
:::

Số $\sqrt2$ không phải là hằng số nhỏ nhất có thể. Theo @exr:lipf-opening-constant, hằng số đó là $1$. @fig:lipf-opening cho thấy hàm này và các độ dốc của nó.

::: definition def:lipf-constant (Hằng số Lipschitz)
Cho $A$ là một tập con của một không gian mêtric với khoảng cách $d$. Một ánh xạ $f \colon A \to \mathbb{R}^N$ là *Lipschitz* nếu có một số $L \ge 0$ sao cho
$$ |f(a) - f(b)| \le L \, d(a, b) \qquad \text{với mọi } a, b \in A . $$ {#eq:lipf-constant}
Khi đó ta nói rằng $f$ có hằng số $L$. Số $L$ nhỏ nhất như vậy là $\operatorname{Lip}(f)$, cận trên đúng của các thương $\frac{|f(a) - f(b)|}{d(a, b)}$ trên các cặp $a \ne b$. Nếu $A$ có không quá một điểm, thì $\operatorname{Lip}(f) = 0$.
:::

N3 đã nghiên cứu [[lipschitz-map|ánh xạ Lipschitz]] giữa các không gian mêtric. Ở đây ta hỏi chúng gần với ánh xạ tuyến tính đến mức nào.

Một điểm xấu không ảnh hưởng gì đến một tích phân. Nhưng các điểm xấu cũng có thể trù mật.

::: example ex:lipf-sum (Một tập trù mật các điểm góc)
Cho $q_1, q_2, \dots$ là các số hữu tỉ của $[0, 1]$, mỗi số có mặt đúng một lần, và đặt
$$ f(x) = \sum_{j=1}^{\infty} 2^{-j} |x - q_j| . $$ {#eq:lipf-sum}
Mỗi hạng tử có hằng số $2^{-j}$, nên $f$ có hằng số $\sum_j 2^{-j} = 1$. Với $x > 1$ độ dốc bằng $1$, nên $\operatorname{Lip}(f) = 1$.

Thương $\frac{f(x+h) - f(x)}{h}$ là một tổng của các hạng tử có độ lớn không quá $2^{-j}$, nên ta có thể lấy giới hạn trong từng hạng tử (@thm:mct-dominated cho độ đo đếm). Nếu $x$ không phải là một trong các số $q_j$, thì $f$ khả vi tại $x$, và $f'(x) = \sum_{j=1}^{\infty} 2^{-j} \operatorname{sign}(x - q_j)$. Tại $x = q_k$, hạng tử có chỉ số $k$ có độ dốc $2^{-k}$ ở bên phải và $-2^{-k}$ ở bên trái. Vậy hai đạo hàm một phía của $f$ chênh nhau $2 \cdot 2^{-k}$, và $f$ có một điểm góc tại mỗi số hữu tỉ của $[0, 1]$. @fig:lipf-sum cho thấy điều này.
:::

::: figure fig:lipf-sum {fig=n20-lipf-sum width=0.95}
Hàm của @ex:lipf-sum với thứ tự $0, 1, \frac12, \frac13, \frac23, \frac14, \frac34, \frac15, \dots$ của các số hữu tỉ. (a) Các tổng của $1$, $3$ và $11$ hạng tử đầu; đường cong cuối chênh với $f$ không quá $2^{-11}$ trên $[0, 1]$. (b) Đạo hàm của tổng $11$ hạng tử nhảy tại mỗi điểm trong $11$ điểm, với bước nhảy $2 \cdot 2^{-k}$ tại $q_k$.
:::

Các điểm góc của $f$ trù mật, nhưng chúng tạo thành một tập đếm được. Một hàm Lipschitz có thể có nhiều điểm xấu hơn không? Theo định lý Rademacher trong @sec:lipf-rademacher, tập xấu có độ đo $0$. Trên đường thẳng, mọi tập có độ đo không đều nằm trong một tập như vậy (@sec:lipf-null-sets).

::: check chk:lipf-opening
1. Ánh xạ tuyến tính nào sẽ là đạo hàm của $g$ tại $0$ nếu đạo hàm đó tồn tại? Điểm nào cho thấy nó không phải là đạo hàm?
2. Hàm $x \mapsto \sqrt{|x|}$ có Lipschitz trên $[-1, 1]$ không? Nó có Lipschitz trên $[1, \infty)$ không?
3. Trong @ex:lipf-sum, $f'(x)$ bằng bao nhiêu với $x < 0$?
:::
