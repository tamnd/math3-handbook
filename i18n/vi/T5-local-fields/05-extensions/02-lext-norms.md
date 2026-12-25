---
title: "Chuẩn trên một không gian vectơ"
source: content/T5-local-fields/05-extensions/02-lext-norms.md
source_hash: "3b740d9b"
translator: agent
reviewed_by: ""
---

Cho $K$ là một trường có giá trị tuyệt đối, Archimedes hoặc không, và $V$ là một không gian vectơ trên $K$. Như trong N3, một [[norm|chuẩn]] trên $V$ là một hàm $x \mapsto \lVert x \rVert$ từ $V$ vào tập các số thực sao cho $\lVert x \rVert > 0$ với $x \neq 0$, và với mọi $x, y \in V$ và $c \in K$
$$ \lVert cx \rVert = \lvert c \rvert \lVert x \rVert , \qquad \lVert x + y \rVert \leq \lVert x \rVert + \lVert y \rVert . $$
Hai chuẩn là [[equivalent-norms|tương đương]] nếu có các hằng số $a, b > 0$ sao cho $a\lVert x \rVert \leq \lVert x \rVert' \leq b\lVert x \rVert$ với mọi $x \in V$. Khi đó chúng có cùng các dãy hội tụ và cùng các dãy Cauchy.

Với một cơ sở $e_1, \dots, e_n$ của $V$, *chuẩn cực đại* là
$$ \Bigl\lVert \sum x_ie_i \Bigr\rVert_{\max} = \max_i \lvert x_i \rvert . $$ {#eq:lext-max-norm}
Nếu $K$ đầy đủ thì $V$ đầy đủ đối với chuẩn cực đại, vì một dãy là dãy Cauchy khi và chỉ khi mọi dãy tọa độ của nó là dãy Cauchy. Nếu một mở rộng $L$ của $K$ có một giá trị tuyệt đối thác triển giá trị tuyệt đối của $K$ thì giá trị tuyệt đối này là một chuẩn trên $K$-không gian vectơ $L$.

::: theorem thm:lext-norms (Chuẩn trên không gian hữu hạn chiều)
Cho $K$ là một trường đầy đủ có giá trị tuyệt đối và $V$ là một không gian vectơ hữu hạn chiều trên $K$. Khi đó hai chuẩn bất kỳ trên $V$ đều tương đương, và $V$ đầy đủ đối với mỗi chuẩn.
:::

::: proof
Ta so sánh một chuẩn $\lVert x \rVert$ với chuẩn cực đại ứng với một cơ sở $e_1, \dots, e_n$. Một chiều không cần giả thiết nào: với $b = \sum_i \lVert e_i \rVert$, ta có $\lVert x \rVert \leq b\lVert x \rVert_{\max}$. Với chiều còn lại, ta quy nạp theo $n$. Khi $n = 0$ thì không có gì phải chứng minh.

Cho $n \geq 1$, và gọi $W_i$ là không gian con có cơ sở $\{e_j : j \neq i\}$. Theo giả thiết quy nạp, $W_i$ đầy đủ đối với chuẩn $\lVert x \rVert$. Vậy $W_i$ là một tập đóng trong $V$ (@thm:cmpl-closed-subspace), và $e_i + W_i$ cũng đóng, vì một phép tịnh tiến bảo toàn các khoảng cách. Tập $e_i + W_i$ không chứa $0$. Do đó có $\rho > 0$ với
$$ \lVert e_i + w \rVert \geq \rho \quad \text{với mọi } w \in W_i \text{ và mọi } i . $$ {#eq:lext-distance}

Bây giờ xét $x = \sum x_ie_i \neq 0$, và gọi $x_j$ là một tọa độ có giá trị tuyệt đối lớn nhất. Khi đó $x_j^{-1}x \in e_j + W_j$. Vậy $\lVert x \rVert \geq \rho\lvert x_j \rvert = \rho\lVert x \rVert_{\max}$.

Như vậy, mỗi chuẩn đều tương đương với chuẩn cực đại, và $V$ đầy đủ đối với chuẩn đó.
:::

::: lean thm:lext-norms
:::

Nếu $K = \mathbb{R}$ thì có một chứng minh ngắn hơn dùng mặt cầu đơn vị compact (@prop:nsp-norms-equivalent). Trường $K$ ở đây không nhất thiết compact địa phương, và chứng minh chỉ dùng tính đầy đủ của $K$.

@fig:lext-norms cho thấy hai chuẩn trên $K^2$ với $K = \mathbb{Q}_3$. Đó là chuẩn cực đại và
$$ \lVert (x, y) \rVert' = \max(\lvert x \rvert, 3\lvert x - y \rvert) , \qquad \lVert (x, y) \rVert_{\max} \leq \lVert (x, y) \rVert' \leq 3\lVert (x, y) \rVert_{\max} . $$

::: figure fig:lext-norms {fig=t5-lext-norms width=0.8}
Hình vuông $\frac13\mathbb{Z}_3 \times \frac13\mathbb{Z}_3$, được các lớp modulo $3$ chia thành $81$ ô vuông. Hình cầu đơn vị của chuẩn cực đại là $\mathbb{Z}_3 \times \mathbb{Z}_3$ và gồm $9$ ô. Hình cầu đơn vị của $\lVert (x, y) \rVert'$ gồm $3$ ô với $x \in \mathbb{Z}_3$ và $x \equiv y \pmod 3$. Nó chứa hình cầu $3\mathbb{Z}_3 \times 3\mathbb{Z}_3$ (ô dưới cùng bên trái) của chuẩn cực đại.
:::

::: corollary cor:lext-unique (Nhiều nhất một cách thác triển) {lean="none: Mathlib có tính duy nhất của chuẩn phổ trong các chuẩn nhân lũy thừa, nhưng không có dạng của hệ quả cho giá trị tuyệt đối trên mọi mở rộng"}
Cho $K$ là một trường đầy đủ có giá trị tuyệt đối, và cho $L$ là một mở rộng hữu hạn của $K$.

1. Có nhiều nhất một giá trị tuyệt đối trên $L$ thác triển giá trị tuyệt đối của $K$, và $L$ đầy đủ đối với nó.
2. Cho $M$ là một mở rộng bất kỳ của $K$ với một giá trị tuyệt đối thác triển giá trị tuyệt đối của $K$, và cho $L \subseteq M$. Khi đó $L$ là một tập đóng trong $M$.
:::

::: proof
1. Mỗi giá trị tuyệt đối như vậy là một chuẩn trên $K$-không gian vectơ $L$, nên $L$ đầy đủ. Gọi $\lvert x \rvert_1$ và $\lvert x \rvert_2$ là hai giá trị tuyệt đối như vậy. Chúng tương đương theo nghĩa của các chuẩn, nên có $b > 0$ với $\lvert x \rvert_1 \leq b\lvert x \rvert_2$ với mọi $x \in L$. Thay $x^m$ vào $x$ rồi lấy căn bậc $m$. Ta được $\lvert x \rvert_1 \leq b^{1/m}\lvert x \rvert_2$ với mọi $m \geq 1$, nên $\lvert x \rvert_1 \leq \lvert x \rvert_2$. Do tính đối xứng, hai giá trị tuyệt đối này bằng nhau.
2. Theo phần 1, trường $L$ đầy đủ, nên nó đóng trong $M$ (@thm:cmpl-closed-subspace).
:::

::: example ex:lext-norms-q (Một trường không đầy đủ)
Xét $K = \mathbb{Q}$ với giá trị tuyệt đối thông thường và $V = \mathbb{Q}(\sqrt2) \subset \mathbb{R}$. Ta so sánh giá trị tuyệt đối thông thường của $\mathbb{R}$ với chuẩn cực đại ứng với cơ sở $1, \sqrt2$. Các lũy thừa của $\sqrt2 - 1$ là
$$ 3 - 2\sqrt2 , \quad -7 + 5\sqrt2 , \quad 17 - 12\sqrt2 , \quad \dots $$
Chúng tiến tới $0$ trong $\mathbb{R}$, nhưng các chuẩn cực đại $3, 7, 17, \dots$ của chúng tiến tới vô cực. Vậy hai chuẩn này không tương đương. Chứng minh trên không áp dụng được ở bước cần một không gian con đóng: $\mathbb{Q}$ trù mật trong $V$ đối với giá trị tuyệt đối thông thường.
:::

::: check chk:lext-norms
1. Kiểm tra các bất đẳng thức cho $\lVert (x, y) \rVert'$, và tìm những điểm mà tại đó mỗi bất đẳng thức trở thành đẳng thức.
2. Cho $K$ đầy đủ. Vì sao mọi ánh xạ tuyến tính giữa các $K$-không gian vectơ định chuẩn hữu hạn chiều đều liên tục?
3. Cho $L$ là một mở rộng hữu hạn của một trường đầy đủ $K$. Dãy $a_m + b_m\alpha$ hội tụ trong $L$, với $a_m, b_m \in K$ và $\alpha \in L$, $\alpha \notin K$. Các dãy $a_m$ và $b_m$ có hội tụ không?
:::
