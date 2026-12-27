---
title: "Định nghĩa"
source: content/F8-model-theory/13-o-minimality/02-omin-definition.md
source_hash: "05f1d56e"
translator: agent
reviewed_by: ""
---

Trong chương này, $\mathfrak{M}$ là một cấu trúc có miền $M$. Ngôn ngữ của nó chứa ký hiệu $<$, và $<$ là một thứ tự tuyến tính trù mật không có điểm đầu mút trên $M$ (@def:dfn-dlo). Cấu trúc này có thể có thêm các quan hệ và các hàm khác. Từ “định nghĩa được” luôn có nghĩa là định nghĩa được trong $\mathfrak{M}$ với tham số lấy từ $M$. Một hàm $f \colon X \to M^k$ với $X \subseteq M^n$ là định nghĩa được nếu đồ thị của nó là một tập con định nghĩa được của $M^{n+k}$.

Ta thêm hai đầu mút vào đường thẳng và viết $M_\infty = M \cup \{-\infty, \infty\}$. Một *khoảng* là một tập $(a, b) = \{x \in M : a < x < b\}$ với $a < b$ trong $M_\infty$. Vậy các khoảng luôn mở và không bao giờ rỗng, và $M = (-\infty, \infty)$ cũng là một khoảng. Một *hộp* trong $M^n$ là một tích của $n$ khoảng. Các hộp là một cơ sở của một tôpô trên $M^n$. Các từ như mở, đóng, bao đóng và liên tục đều được hiểu theo tôpô này. Với các số thực, đây là tôpô thông thường.

::: definition def:omin-structure (Cấu trúc o-cực tiểu)
Cấu trúc $\mathfrak{M}$ là một **cấu trúc o-cực tiểu** (o-minimal structure) nếu mỗi tập con định nghĩa được của $M$ là một hợp hữu hạn của các điểm và các khoảng.
:::

Các điểm và các khoảng định nghĩa được trong mọi cấu trúc có thứ tự. Vậy một cấu trúc o-cực tiểu có ít tập con định nghĩa được của đường thẳng nhất có thể, và chữ o là chữ đầu của từ “order” (thứ tự). Định nghĩa này nói về một cấu trúc, chứ không nói về lý thuyết của nó. Việc tính chất này truyền sang mọi cấu trúc thỏa mãn cùng các câu là một định lý (@cor:omin-elementary), và trước định lý ấy, không chứng minh nào dùng điều này. @fig:omin-definition cho thấy những tập nào được phép.

::: figure fig:omin-definition {fig=f8-omin-definition width=0.85}
Bốn tập con của một đường thẳng. Ba tập đầu là các hợp hữu hạn của các điểm và các khoảng. Tập cuối cùng có vô hạn điểm rời nhau ở gần một chỗ, và tập ấy không được phép. Hình vẽ bỏ qua hầu hết các điểm này.
:::

::: example ex:omin-examples (Các cấu trúc o-cực tiểu)

1. Mỗi thứ tự tuyến tính trù mật không có điểm đầu mút là o-cực tiểu. Nhờ phép khử lượng từ (@thm:dfn-dlo-qe), một tập con định nghĩa được của $M$ là một tổ hợp Boole của các tập $\{x : x < c\}$, $\{x : x = c\}$ và $\{x : c < x\}$. Với $(\mathbb{Q}, <)$, đây là @prop:dfn-dlo-definable.
2. Mỗi nhóm abel chia được có thứ tự là o-cực tiểu, theo @cor:qelm-doag-line. Một không gian vectơ có thứ tự trên $\mathbb{Q}$ là một nhóm như vậy. Ánh xạ $v \mapsto \frac{m}{n} v$ vốn đã định nghĩa được trong nhóm, vì $w = \frac{m}{n} v$ có nghĩa là $nw = mv$. Vậy các ánh xạ này không thêm tập định nghĩa được nào.
3. Mỗi trường đóng thực cùng với thứ tự của nó là o-cực tiểu, theo @cor:rcfm-line.
:::

::: example ex:omin-not (Các cấu trúc không o-cực tiểu)

1. Trường sắp thứ tự $\mathbb{Q}$ không o-cực tiểu. Tập các bình phương dương không có cận trên. Nếu $0 < a < b$ là các số hữu tỉ, thì có một số hữu tỉ $r$ thỏa mãn $a < 2r^2 < b$, và $2r^2$ không phải là một bình phương. Vậy tập này vô hạn và không chứa khoảng nào.
2. Thứ tự $(\mathbb{R}, <)$ có thêm một tên cho tập con $\mathbb{Z}$ không o-cực tiểu, vì $\mathbb{Z}$ vô hạn và không chứa khoảng nào. Trường $\mathbb{R}$ với hàm $\sin$ không o-cực tiểu, do các không điểm của hàm này.
:::

## Điều kiện cho ta điều gì trên đường thẳng

::: lemma lem:omin-germs (Ở gần một điểm)
Cho $\mathfrak{M}$ là o-cực tiểu, và cho $A \subseteq M$ là một tập định nghĩa được.

1. Nếu $A$ vô hạn, thì $A$ chứa một khoảng.
2. Với mỗi $p \in M \cup \{-\infty\}$, có $q > p$ trong $M$ sao cho $(p, q) \subseteq A$ hoặc $(p, q) \cap A = \emptyset$. Với mỗi $p \in M \cup \{\infty\}$, có $q < p$ trong $M$ sao cho $(q, p) \subseteq A$ hoặc $(q, p) \cap A = \emptyset$.
:::

::: proof
Viết $A$ thành một hợp hữu hạn của các điểm và các khoảng. Nếu trong hợp không có khoảng nào, thì $A$ hữu hạn. Điều này chứng minh phần 1. Với phần 2, gọi $F$ là tập hữu hạn gồm các điểm và những đầu mút thuộc $M$ của các khoảng. Chọn $q > p$ trong $M$ sao cho không phần tử nào của $F$ thuộc $(p, q)$. Khi đó mỗi khoảng của hợp chứa $(p, q)$ hoặc không gặp nó. Phía bên kia chứng minh tương tự.
:::

Ta thường dùng phần 2 cho một phân hoạch. Nếu một khoảng $(p, r)$ là hợp của hữu hạn tập định nghĩa được, thì một trong các tập ấy chứa một khoảng $(p, q)$ nào đó. Ta nói rằng một tính chất đúng *với mọi $x$ gần $p$ về bên phải* nếu nó đúng trên một $(p, q)$ nào đó.

Khác với các số thực, $M$ có thể có các tập bị chặn trên mà không có cận trên nhỏ nhất. Trong $(\mathbb{Q}, <)$, tập tất cả các $x$ thỏa mãn $x < \sqrt{2}$ là một tập như thế. Nhưng một tập như vậy không định nghĩa được. Với các tập định nghĩa được, [[supremum|cận trên nhỏ nhất]] tồn tại, và kéo theo nó là các định lý quen thuộc về hàm liên tục, ở một dạng yếu nhưng đủ dùng ở đây.

::: definition def:omin-connected (Tập liên thông định nghĩa được)
Một tập định nghĩa được $X \subseteq M^n$ là một **tập liên thông định nghĩa được** nếu nó không phải là hợp của hai tập con định nghĩa được, rời nhau, khác rỗng và đều mở trong $X$.
:::

Nói cách khác, một tập con định nghĩa được của $X$ vừa mở vừa đóng trong $X$ thì bằng $\emptyset$ hoặc bằng $X$. Tập rỗng là liên thông định nghĩa được.

::: proposition prop:omin-supremum (Cận trên nhỏ nhất và giá trị trung gian)
Cho $\mathfrak{M}$ là o-cực tiểu.

1. Một tập con định nghĩa được, khác rỗng và bị chặn trên của $M$ có cận trên nhỏ nhất trong $M$. Một tập con định nghĩa được, khác rỗng và bị chặn dưới của $M$ có cận dưới lớn nhất trong $M$.
2. Mỗi khoảng là liên thông định nghĩa được.
3. Cho $f \colon I \to M$ là một hàm định nghĩa được và liên tục trên một khoảng $I$. Nếu $a < b$ trong $I$ và $d$ nằm giữa $f(a)$ và $f(b)$, thì $f(c) = d$ với một $c \in [a, b]$ nào đó.
:::

::: proof
1. Một hợp hữu hạn của các điểm và các khoảng, nếu bị chặn trên, có một điểm lớn nhất hoặc một đầu mút phải lớn nhất. Đó là cận trên nhỏ nhất. Trường hợp còn lại chứng minh tương tự.

2. Cho $I = U \cup V$, trong đó $U$, $V$ định nghĩa được, rời nhau, khác rỗng và mở trong $I$. Chọn $u \in U$ và $v \in V$. Ta có thể giả sử $u < v$. Gọi $s$ là cận trên nhỏ nhất của $U \cap [u, v]$. Phần tử này thuộc $[u, v] \subseteq I$. Nếu $s \in U$, thì $s < v$, và $U$ chứa một $(s, q)$ nào đó với $q < v$, trái với cách chọn $s$. Nếu $s \in V$, thì $s > u$, và $V$ chứa một $(q, s)$ nào đó với $q > u$, nên $q$ đã là một cận trên, mâu thuẫn.

3. Giả sử $f$ không nhận giá trị $d$ tại điểm nào của $[a, b]$. Khi đó các tập $\{x \in (a, b) : f(x) < d\}$ và $\{x \in (a, b) : f(x) > d\}$ là định nghĩa được, mở và rời nhau, và hợp của chúng là $(a, b)$. Do tính liên tục tại $a$ và tại $b$, cả hai tập đều khác rỗng, trái với phần 2.
:::

::: lemma lem:omin-connected (Các quy tắc cho tập liên thông định nghĩa được)
Cho $\mathfrak{M}$ là một cấu trúc bất kỳ như ở trên, và cho $X, Y \subseteq M^n$ là các tập liên thông định nghĩa được.

1. Nếu $f \colon X \to M^k$ định nghĩa được và liên tục, thì $f(X)$ là liên thông định nghĩa được.
2. Nếu $X \cap Y \neq \emptyset$, thì $X \cup Y$ là liên thông định nghĩa được.
3. Nếu $X \neq \emptyset$ và $a$ thuộc bao đóng của $X$, thì $X \cup \{a\}$ là liên thông định nghĩa được.
4. Nếu $\mathfrak{M}$ là o-cực tiểu và $f \colon X \to M$ là một hàm định nghĩa được, liên tục và không nhận giá trị $d$, thì $f < d$ trên $X$ hoặc $f > d$ trên $X$.
:::

::: proof
1. Nếu $U$ định nghĩa được và vừa mở vừa đóng trong $f(X)$, thì $f^{-1}(U)$ có các tính chất này trong $X$. 2. Cho $U$ là một tập định nghĩa được, vừa mở vừa đóng trong $X \cup Y$. Khi đó $U \cap X$ là $\emptyset$ hoặc $X$, và $U \cap Y$ là $\emptyset$ hoặc $Y$. Điểm chung làm cho cả hai trường hợp có cùng một câu trả lời. 3. Cho $U$ là một tập định nghĩa được, vừa mở vừa đóng trong $X \cup \{a\}$. Khi đó $U \cap X$ là $\emptyset$ hoặc $X$. Nếu giao này là $X$, thì $a \in U$, vì $U$ đóng. Nếu giao này là $\emptyset$, ta áp dụng lập luận vừa rồi cho phần bù của $U$. 4. Các tập $\{x \in X : f(x) < d\}$ và $\{x \in X : f(x) > d\}$ là định nghĩa được, mở trong $X$ và rời nhau, và $X$ là hợp của chúng. Vậy một trong hai tập là rỗng.
:::

Tính liên thông định nghĩa được yếu hơn tính liên thông. Đường thẳng của $(\mathbb{Q}, <)$ là liên thông định nghĩa được, nhưng tập tất cả các $x < \sqrt{2}$ cùng với phần bù của tập ấy cho thấy đường thẳng này không liên thông.

## Nhóm có thứ tự và trường sắp thứ tự

Một nhóm có thứ tự là một nhóm với một thứ tự tuyến tính sao cho $a < b$ kéo theo $ca < cb$ và $ac < bc$ với mọi $c$. Ta không giả thiết tính giao hoán.

::: theorem thm:omin-groups-fields (Nhóm và trường o-cực tiểu)
Cho $\mathfrak{M}$ là o-cực tiểu.

1. Nếu một phép toán định nghĩa được làm cho $(M, <)$ trở thành một nhóm có thứ tự, thì nhóm ấy là abel và chia được.
2. Nếu hai phép toán định nghĩa được làm cho $(M, <)$ trở thành một trường sắp thứ tự, thì trường ấy là đóng thực.
:::

::: proof
1. Viết nhóm theo lối nhân với đơn vị $e$. Trước hết, ta chỉ ra rằng một nhóm con định nghĩa được $H$ là $\{e\}$ hoặc $M$.

Cho $e < a < b$ với $b \in H$. Ta khẳng định rằng $a \in H$. Giả sử không phải vậy. Với $n \geq 0$, tính bất biến của thứ tự cho ta $b^n < b^n a < b^{n+1}$. Ở đây $b^n \in H$ và $b^n a \notin H$. Vậy dọc theo đường thẳng, có vô hạn lần chuyển giữa $H$ và phần bù của $H$, và $H$ không phải là một hợp hữu hạn của các điểm và các khoảng. Đây là một mâu thuẫn.

Giả sử $H \neq \{e\}$ và $H \neq M$. Bằng cách lấy nghịch đảo, ta tìm được $h \in H$ với $h > e$ và $a \notin H$ với $a > e$. Theo khẳng định trên, không phần tử nào của $H$ lớn hơn $a$. Vậy $H$ có một cận trên nhỏ nhất $s$ trong $M$. Vì $s h^{-1} < s$, có $h' \in H$ thỏa mãn $s h^{-1} < h'$. Khi đó $s < h' h$ và $h' h \in H$, mâu thuẫn.

Cho $g \neq e$. [[centralizer|Nhóm con tâm hóa]] của $g$ (@def:act-centralizer) là một nhóm con định nghĩa được, và nó chứa $g$. Vậy nhóm con này là $M$. Do đó nhóm là abel. Khi đó với $n \geq 1$, tập $\{x^n : x \in M\}$ là một nhóm con định nghĩa được. Nhóm con này chứa $g^n$ với một $g > e$ nào đó, và $g^n > e$. Vậy nhóm con này là $M$, và mỗi phần tử có một căn bậc $n$.

2. Trong một trường sắp thứ tự, phép cộng và phép nhân liên tục đối với tôpô của thứ tự. Chứng minh giống như với $\mathbb{R}$. Vậy mỗi đa thức $p$ có hệ số trong $M$ cho ta một hàm định nghĩa được và liên tục $M \to M$. Theo phần 3 của @prop:omin-supremum, hàm này có tính chất giá trị trung gian. Theo sự tương đương của các điều kiện 1 và 4 trong @thm:rcfm-equivalents, trường này là đóng thực.
:::

Cùng với @ex:omin-examples, ta được hai mô tả chính xác. Một nhóm có thứ tự, không có cấu trúc nào khác và có nhiều hơn một phần tử, là o-cực tiểu khi và chỉ khi nó là abel và chia được. Một trường sắp thứ tự là o-cực tiểu khi và chỉ khi nó là đóng thực. Một nhóm abel chia được có thứ tự và khác $0$ là trù mật, vì $a < \frac{a + b}{2} < b$ khi $a < b$.

::: pitfall
Điều kiện này nói về các tập con của $M$, không phải của $M^2$. Tập $\{(x, y) : x < y\}$ định nghĩa được trong mọi cấu trúc có thứ tự, và tập này không phải là một hợp hữu hạn của các điểm và các hộp. Ở số chiều $2$, các hộp là không đủ, và Mục 13.5 tìm ra những mảnh thích hợp.
:::

::: check chk:omin-definition

1. Vì sao định nghĩa nói đến các điểm và các khoảng, chứ không chỉ nói đến các khoảng?
2. Cho $\mathfrak{M}$ là o-cực tiểu, và cho $f \colon M \to M$ là một hàm định nghĩa được. Chỉ ra rằng tập các không điểm của $f$ chỉ có hữu hạn điểm không thuộc khoảng nào gồm toàn không điểm.
3. Trường sắp thứ tự $\mathbb{Q}(\sqrt{2}) \subseteq \mathbb{R}$ có là o-cực tiểu không?
:::
