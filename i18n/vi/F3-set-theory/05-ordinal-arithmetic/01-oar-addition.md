---
title: Phép cộng
source: content/F3-set-theory/05-ordinal-arithmetic/01-oar-addition.md
source_hash: "5448b9dc"
translator: agent
reviewed_by: ""
---

Với số tự nhiên, $m + n$ là kết quả của việc đếm thêm $n$ bước sau $m$. Cùng ý tưởng đó dùng được cho số thứ tự, nếu một bước giới hạn lấy cận trên nhỏ nhất của các bước trước nó. Mục này cho định nghĩa bằng đệ quy, chỉ ra rằng một tổng là kiểu thứ tự của một thứ tự tốt đặt sau một thứ tự tốt khác, và chứng minh các luật của phép cộng.

## Định nghĩa

Cố định một số thứ tự $\alpha$. Số liền sau $\beta + 1 = \beta \cup \{\beta\}$ của Chương 3 là bước đếm đầu tiên. Để cộng $\beta$ vào $\alpha$, ta đi $\beta$ bước sau $\alpha$.

::: definition def:oar-addition (Phép cộng số thứ tự)
Với các số thứ tự $\alpha$ và $\beta$, tổng $\alpha + \beta$ được định nghĩa bằng đệ quy trên $\beta$:

1. $\alpha + 0 = \alpha$;
2. $\alpha + (\beta + 1) = (\alpha + \beta) + 1$;
3. $\alpha + \lambda = \sup \{\alpha + \beta : \beta < \lambda\}$ với một số thứ tự giới hạn $\lambda$.

Phép toán này là **phép cộng số thứ tự**.
:::

::: lean def:oar-addition
:::

Ba trường hợp là các trường hợp của @prop:wo-three-kinds, và định lý đệ quy của Chương 4, @thm:tfr-recursion, cho một hàm lớp duy nhất $\beta \mapsto \alpha + \beta$ với mỗi $\alpha$. Trong trường hợp 3 tập $\{\alpha + \beta : \beta < \lambda\}$ tồn tại theo tiên đề thay thế, và cận trên nhỏ nhất của nó là hợp của nó, theo @prop:wo-sup. Trường hợp 2 với $\beta = 0$ cho $\alpha + 1 = \alpha \cup \{\alpha\}$, nên ký hiệu mới khớp với ký hiệu cũ.

Với số tự nhiên, các trường hợp 1 và 2 là phép đệ quy của F1, Chương 11, nên $m + n$ là tổng thông thường. Trường hợp 3 là mới. Nó cho

$$
1 + \omega = \sup \{1 + n : n < \omega\} = \sup \{1, 2, 3, \dots\} = \omega.
$$

Nhưng $\omega + 1$ là số liền sau của $\omega$, và nó lớn hơn $\omega$. Vậy $1 + \omega \ne \omega + 1$, và phép cộng không giao hoán.

## Tổng như kiểu thứ tự

Phép đệ quy thuận tiện cho các chứng minh bằng quy nạp, nhưng nó che đi hình dạng của một tổng. Kiểu thứ tự cho ta một hình ảnh.

::: definition def:oar-ordered-sum (Tổng có thứ tự)
Cho $(A, <_A)$ và $(B, <_B)$ là các thứ tự tuyến tính. *Tổng có thứ tự* $A \oplus B$ của chúng là tập $(\{0\} \times A) \cup (\{1\} \times B)$, được sắp sao cho mỗi phần tử của phần thứ nhất đứng trước mỗi phần tử của phần thứ hai, và mỗi phần giữ thứ tự riêng của nó.
:::

::: lean def:oar-ordered-sum
:::

Bạn có thể nghĩ về $A \oplus B$ như một bản sao của $A$ theo sau bởi một bản sao của $B$. Các nhãn 0 và 1 làm cho hai bản sao rời nhau, kể cả khi $A$ và $B$ có chung phần tử. Nếu $A$ và $B$ là các thứ tự tốt, thì $A \oplus B$ cũng vậy. Một tập con khác rỗng hoặc gặp phần thứ nhất hoặc không, và phần tử nhỏ nhất của nó là phần tử nhỏ nhất của phần của nó trong $A$, hoặc nếu không thì trong $B$.

Trước hết là hai bổ đề về kiểu. Cả hai dùng các sự kiện của @sec:wo-segments.

::: lemma lem:oar-embed (Phép nhúng không làm giảm kiểu)
Cho $A$ và $B$ là các thứ tự tốt, và $f : A \to B$ là hàm tăng. Khi đó $\operatorname{type}(A) \le \operatorname{type}(B)$.
:::

::: proof
Nếu không, thì $\operatorname{type}(B) < \operatorname{type}(A)$, và theo @thm:wo-comparison có một đẳng cấu $g$ từ $B$ lên một đoạn $A_a$. Ánh xạ $g \circ f : A \to A$ tăng, nên $g(f(a)) \ge a$ theo @lem:wo-increasing. Nhưng $g(f(a)) \in A_a$, nên $g(f(a)) < a$. Đây là một mâu thuẫn.
:::

::: lean lem:oar-embed
:::

::: lemma lem:oar-union (Hợp của các đoạn)
Cho $W$ là một thứ tự tốt, và $S$ là một tập khác rỗng các đoạn đầu của $W$ có hợp là $W$. Khi đó $\operatorname{type}(W) = \sup \{\operatorname{type}(I) : I \in S\}$.
:::

::: proof
Gọi $\gamma$ là cận trên nhỏ nhất. Mỗi $I \in S$ là một tập con của $W$, nên $\operatorname{type}(I) \le \operatorname{type}(W)$ theo @lem:oar-embed, và $\gamma \le \operatorname{type}(W)$. Cho chiều ngược lại, gọi $f_I$ là đẳng cấu từ $I$ lên kiểu của nó. Nếu $I \subseteq J$, thì thu hẹp của $f_J$ trên $I$ là một đẳng cấu từ $I$ lên một đoạn đầu của $\operatorname{type}(J)$, là một số thứ tự theo @prop:wo-ordinal-elements. Vậy nó bằng $f_I$, theo @prop:wo-iso-unique. Như thế các ánh xạ $f_I$ trùng nhau ở nơi hai trong chúng cùng xác định, và hợp của chúng là một ánh xạ tăng $f$ từ $W$ vào $\gamma$. Theo @lem:oar-embed, $\operatorname{type}(W) \le \gamma$.
:::

::: lean lem:oar-union
:::

::: proposition prop:oar-add-type (Tổng như một kiểu thứ tự)
Với các thứ tự tốt $A$ và $B$,

$$
\operatorname{type}(A \oplus B) = \operatorname{type}(A) + \operatorname{type}(B).
$$ {#eq:oar-add-type}
:::

::: proof
Kiểu của một thứ tự tốt không đổi qua đẳng cấu, và $A \oplus B$ chỉ thay đổi sai khác một đẳng cấu nếu $A$ và $B$ thay đổi như thế. Vậy chỉ cần chứng minh rằng $\operatorname{type}(\alpha \oplus \beta) = \alpha + \beta$ với các số thứ tự $\alpha$ và $\beta$. Ta dùng quy nạp trên $\beta$, @thm:tfr-induction.

1. Với $\beta = 0$, thứ tự $\alpha \oplus 0$ là một bản sao của $\alpha$, có kiểu $\alpha = \alpha + 0$.
2. Thứ tự $\alpha \oplus (\beta + 1)$ là $\alpha \oplus \beta$ cùng thêm một điểm, $(1, \beta)$, đứng sau toàn bộ nó. Nếu $\alpha \oplus \beta$ có kiểu $\alpha + \beta$, thì thứ tự mới có kiểu $(\alpha + \beta) + 1$, tức là $\alpha + (\beta + 1)$.
3. Cho $\lambda$ là một giới hạn. Với mỗi $\beta < \lambda$, tập $\alpha \oplus \beta$ là một đoạn đầu của $\alpha \oplus \lambda$, và hợp của các đoạn này là $\alpha \oplus \lambda$, vì mỗi phần tử của $\lambda$ nằm trong một $\beta < \lambda$ nào đó. Theo @lem:oar-union và giả thiết quy nạp, $\operatorname{type}(\alpha \oplus \lambda) = \sup \{\alpha + \beta : \beta < \lambda\} = \alpha + \lambda$.
:::

::: lean prop:oar-add-type
:::

Giờ thì $1 + \omega = \omega$ có một hình ảnh. Thứ tự $1 \oplus \omega$ là một điểm theo sau bởi một bản sao của $\omega$. Đó lại là một hàng điểm có điểm đầu và không có điểm cuối, trong đó mỗi điểm có một điểm tiếp theo, và nó là một bản sao của $\omega$. Thứ tự $\omega \oplus 1$ là một bản sao của $\omega$ với một điểm đứng sau toàn bộ nó. Điểm đó có vô hạn điểm bên dưới, nên thứ tự này không là một bản sao của $\omega$. @fig:oar-one-plus-omega vẽ cả hai.

::: figure fig:oar-one-plus-omega {fig=f3-oar-one-plus-omega width=0.9}
Các tổng $1 + \omega$ và $\omega + 1$. Ở hàng thứ nhất, điểm mới (tô đặc) đứng trước một bản sao của $\omega$, và cả hàng lại là một bản sao của $\omega$. Ở hàng thứ hai, điểm mới đứng sau toàn bộ $\omega$, tại một chỗ mà không số tự nhiên nào đến được.
:::

::: example ex:oar-sums (Các tổng nhỏ)
1. Với các số tự nhiên $n$, tổng $n + \omega$ là $\omega$, theo cùng hình ảnh đó: $n$ điểm trước một bản sao của $\omega$ cho một bản sao của $\omega$.
2. Số thứ tự $\omega + \omega$ là kiểu của hai bản sao của $\omega$, bản này sau bản kia. Đây là thứ tự $\{0, 1\} \times \mathbb{N}$ trong phần 3 của @ex:wo-order-types, mà Chương 3 đặt tên kiểu là $\omega \cdot 2$. @sec:oar-multiplication chỉ ra rằng $\omega \cdot 2 = \omega + \omega$ là một đẳng thức đúng.
3. Tổng $(\omega + 1) + \omega$ là một bản sao của $\omega$, một điểm, và một bản sao thứ hai của $\omega$. Điểm đơn lẻ và bản sao thứ hai cùng nhau tạo thành $1 + \omega = \omega$, nên tổng là $\omega + \omega$. Điều này cũng suy ra từ tính kết hợp, được chứng minh ngay sau đây: $(\omega + 1) + \omega = \omega + (1 + \omega) = \omega + \omega$.
:::

## Các luật của phép cộng

::: proposition prop:oar-add-laws (Các luật của phép cộng)
Với mọi số thứ tự $\alpha$, $\beta$ và $\gamma$:

1. $0 + \alpha = \alpha$;
2. $(\alpha + \beta) + \gamma = \alpha + (\beta + \gamma)$;
3. nếu $\beta < \gamma$, thì $\alpha + \beta < \alpha + \gamma$;
4. nếu $\alpha + \beta = \alpha + \gamma$, thì $\beta = \gamma$ (luật giản ước bên trái);
5. nếu $\beta \le \gamma$, thì $\beta + \alpha \le \gamma + \alpha$;
6. $\alpha \le \alpha + \beta$ và $\beta \le \alpha + \beta$;
7. với một tập khác rỗng $S$ các số thứ tự, $\alpha + \sup S = \sup \{\alpha + \beta : \beta \in S\}$.
:::

::: proof
Ta dùng @prop:oar-add-type trong suốt chứng minh.

1. Thứ tự $0 \oplus \alpha$ là một bản sao của $\alpha$.
2. Cả hai vế là kiểu của một bản sao của $\alpha$, rồi một bản sao của $\beta$, rồi một bản sao của $\gamma$. Ánh xạ ghép ba bản sao, mỗi bản với chính nó, là một đẳng cấu từ $(\alpha \oplus \beta) \oplus \gamma$ lên $\alpha \oplus (\beta \oplus \gamma)$.
3. Nếu $\beta < \gamma$, thì $\beta = \gamma_\beta$ là một đoạn thực sự của $\gamma$, nên $\alpha \oplus \beta$ là đoạn thực sự của $\alpha \oplus \gamma$ dưới $(1, \beta)$. Theo @prop:wo-no-segment-iso, một thứ tự tốt không đẳng cấu với một đoạn thực sự của nó, nên hai kiểu khác nhau, và thứ tự nhỏ hơn có kiểu nhỏ hơn theo @lem:oar-embed.
4. Nếu $\beta \ne \gamma$, thì một trong hai nhỏ hơn, và phần 3 cho $\alpha + \beta \ne \alpha + \gamma$.
5. Ánh xạ là phép bao hàm $\beta \subseteq \gamma$ trên bản sao thứ nhất và là ánh xạ đồng nhất trên bản sao thứ hai là một ánh xạ tăng từ $\beta \oplus \alpha$ vào $\gamma \oplus \alpha$. Áp dụng @lem:oar-embed.
6. Bản sao thứ nhất là một đoạn của $\alpha \oplus \beta$, và bản sao thứ hai là một tập con. Áp dụng @lem:oar-embed cho mỗi bản.
7. Nếu $S$ có phần tử lớn nhất $\delta$, cả hai vế là $\alpha + \delta$, theo phần 3. Nếu không, thì $\lambda = \sup S$ là một số thứ tự giới hạn và không thuộc $S$, và mỗi $\beta < \lambda$ nằm dưới một phần tử nào đó của $S$. Theo phần 3 các tập $\{\alpha + \beta : \beta < \lambda\}$ và $\{\alpha + \beta : \beta \in S\}$ có cùng các cận trên, nên chúng có cùng cận trên nhỏ nhất, là $\alpha + \lambda$ theo định nghĩa.
:::

::: lean prop:oar-add-laws
:::

Phần 3 nói rằng $\beta \mapsto \alpha + \beta$ tăng ngặt, và phần 7 nói rằng nó liên tục. Theo ngôn ngữ của Chương 4, nó là một hàm chuẩn tắc (@def:tfr-normal). Phần 5 yếu hơn phần 3. Nó không thể ngặt: $0 < 1$, nhưng $0 + \omega = 1 + \omega$. Vậy cũng không có luật giản ước bên phải.

::: check chk:oar-addition
1. Tính $2 + \omega$, $\omega + 2$ và $(\omega + 2) + \omega$.
2. Tìm các số thứ tự $\alpha \ne \beta$ với $\alpha + \omega = \beta + \omega$, cả hai đều không là số tự nhiên.
3. Vẽ thứ tự $\omega \oplus \omega$ thành các điểm trong $[0, 1]$, như trong @fig:oar-one-plus-omega. Ngoài điểm đầu tiên, điểm nào không có điểm nào ngay dưới nó?
:::
