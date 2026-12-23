---
title: "Định lý Stepanov"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/04-lipf-stepanov.md
source_hash: "80f26c6b"
translator: agent
reviewed_by: ""
---

Một hàm có thể không Lipschitz ở gần bất kỳ điểm nào mà vẫn khả vi tại nhiều điểm. Có một dạng của định lý Rademacher xét từng điểm một không?

Cho $U \subseteq \mathbb{R}^n$ là một tập mở và cho $f \colon U \to \mathbb{R}^N$ là một ánh xạ bất kỳ. Ta không giả sử nó liên tục hay đo được. Đặt
$$ S = \Big\{ x \in U : \limsup_{y \to x} \frac{|f(y) - f(x)|}{|y - x|} < \infty \Big\} . $$ {#eq:lipf-stepanov-set}
Nếu $f$ khả vi tại $x$, thì $x \in S$. Định lý nói rằng điều ngược lại đúng, sai khác một tập có độ đo không.

::: lemma lem:lipf-stepanov-set (Tập S là một tập Borel)
Với $k \in \mathbb{N}$, cho $S_k$ là tập các điểm $x \in U$ thỏa mãn
$$ |f(y) - f(x)| \le k|y - x| \qquad \text{với mọi } y \in U \text{ có } |y - x| < \tfrac1k . $$ {#eq:lipf-stepanov-k}
Mỗi tập $S_k$ đóng trong $U$, và $S = \bigcup_k S_k$. Vậy $S$ là một tập Borel.
:::

::: proof
Khẳng định thứ hai là định nghĩa của giới hạn trên. Cho $x_i \in S_k$ tiến tới $x \in U$. Với $i$ lớn ta có $|x - x_i| < \frac1k$, nên $|f(x) - f(x_i)| \le k|x - x_i|$ và $f(x_i) \to f(x)$. Cho $y \in U$ có $|y - x| < \frac1k$. Khi đó $|y - x_i| < \frac1k$ với $i$ lớn, và $|f(y) - f(x_i)| \le k|y - x_i|$. Giới hạn khi $i \to \infty$ cho @eq:lipf-stepanov-k đối với $x$.
:::

::: theorem thm:lipf-stepanov (Stepanov)
Cho $U \subseteq \mathbb{R}^n$ là một tập mở và $f \colon U \to \mathbb{R}^N$ là một ánh xạ bất kỳ. Khi đó $f$ khả vi tại hầu hết mọi điểm của tập $S$ trong @eq:lipf-stepanov-set.
:::

Đây là **định lý Stepanov**. Chứng minh sau là của Malý [@maly1999]. Ở gần một điểm của $S$, đồ thị của $f$ nằm giữa đồ thị của hai hàm Lipschitz chạm nó tại điểm đó, như trong @fig:lipf-stepanov.

::: proof
Tập $S$ của $f$ nằm trong tập $S$ của mỗi tọa độ $f_i$. Vậy ta có thể giả sử $N = 1$.

Xét mọi cặp $(B, k)$ với $k \in \mathbb{N}$ và một hình cầu mở $B \subseteq U$ có bán kính hữu tỉ và có tâm với tọa độ hữu tỉ, sao cho $f$ bị chặn trong $B$. Có một số đếm được các cặp. Với mỗi cặp, đặt
$$ u(x) = \sup_{y \in B} \big( f(y) - k|x - y| \big) , \qquad v(x) = \inf_{y \in B} \big( f(y) + k|x - y| \big) , \qquad x \in B . $$ {#eq:lipf-envelopes}
Cả hai nhận giá trị thực, vì $f$ bị chặn trong $B$. Như trong @thm:lipf-mcshane, cả hai có hằng số $k$, và cách chọn $y = x$ cho thấy $v \le f \le u$ trên $B$. Theo @thm:lipf-rademacher có một tập có độ đo không $Z_{B, k} \subset B$ sao cho $u$ và $v$ khả vi tại mỗi điểm của $B \setminus Z_{B, k}$. Hợp $Z$ của mọi tập này là một tập có độ đo không.

Cho $x \in S \setminus Z$. Ta có $x \in S_k$ với một $k$ nào đó. Hãy chọn một hình cầu $B$ như trên chứa $x$ và có đường kính nhỏ hơn $\frac1k$. Khi đó với $y \in B$ ta có $|f(y) - f(x)| \le k|y - x| \le 1$. Vậy $f$ bị chặn trong $B$, và $(B, k)$ là một trong các cặp. Hơn nữa $f(y) - k|x - y| \le f(x)$ với mọi $y \in B$, nên $u(x) = f(x)$. Tương tự, $v(x) = f(x)$.

Hàm $u - v \ge 0$ bằng $0$ tại $x$ và khả vi tại đó. Vậy $D(u - v)(x) = 0$, và $u$ và $v$ có cùng đạo hàm $M$ tại $x$. Từ $v \le f \le u$ trên $B$ ta được
$$ v(y) - v(x) - M(y - x) \le f(y) - f(x) - M(y - x) \le u(y) - u(x) - M(y - x) . $$
Cả hai vế ngoài cùng chia cho $|y - x|$ đều tiến tới $0$ khi $y \to x$. Vậy $f$ khả vi tại $x$ với đạo hàm $M$.
:::

::: figure fig:lipf-stepanov {fig=n20-lipf-stepanov width=0.85}
Một hàm $f$ có các bước nhảy trên $B = (-1, 1)$. Nó lần lượt bằng $\frac12 y^2$ hoặc $-\frac12 y^2$ trên các khoảng co lại về $0$ (nét đậm). Các hàm $u$ và $v$ của chứng minh với $k = 1$ (nét mảnh) kẹp $f$ và chạm nó tại $0$. Vậy $f$ có đạo hàm $0$ ở đó.
:::

::: example ex:lipf-wild (Một hàm gồ ghề ở ngoài một tập đóng)
Cho $K \subset \mathbb{R}$ là một tập đóng khác rỗng, và cho $E \subset \mathbb{R}$ là một tập sao cho cả $E$ lẫn phần bù của nó đều trù mật. Đặt $f(x) = d(x, K)^2$ với $x \in E$ và $f(x) = 0$ với $x \notin E$. Tại $x \in K$ ta có $|f(y) - f(x)| \le |y - x|^2$, nên $f'(x) = 0$ và $x \in S$. Nếu $x \notin K$, thì ở gần $x$ hàm nhận giá trị $0$ và nhận các giá trị lớn hơn một số dương cố định, cả hai đều trên các tập trù mật. Vậy $f$ không liên tục tại $x$, và $x \notin S$. Do đó $S = K$, và $f$ khả vi tại mọi điểm của $S$. Nếu $K$ là một tập Cantor béo, thì $S$ có độ đo dương, mặc dù không có khoảng mở nào mà trên đó $f$ là Lipschitz.
:::

Nếu $f$ Lipschitz trên các tập con compact của $U$, thì $S = U$, và ta được @thm:lipf-rademacher một lần nữa. Với một hàm đơn điệu trên đường thẳng, định lý cho một đạo hàm hầu khắp nơi (@exr:lipf-monotone).

::: check chk:lipf-stepanov
1. Cho $f = 1$ trên các số hữu tỉ và $f = 0$ ở những chỗ khác. Tập $S$ là gì?
2. Có phải $0 \in S$ với $f(x) = \sqrt{|x|}$ không? Còn với $f(x) = x \sin \frac1x$ và $f(0) = 0$? Trong trường hợp nào của hai trường hợp này thì $f$ khả vi tại $0$?
3. Vì sao chứng minh chỉ dùng một số đếm được các hình cầu $B$?
:::
