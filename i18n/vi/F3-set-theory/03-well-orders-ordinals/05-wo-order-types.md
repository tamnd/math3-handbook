---
title: Số thứ tự như kiểu thứ tự
source: content/F3-set-theory/03-well-orders-ordinals/05-wo-order-types.md
source_hash: "4dfdad41"
translator: agent
reviewed_by: ""
---

Các số thứ tự tạo thành một đường thẳng, và mỗi số thứ tự là một thứ tự tốt. Mục này chỉ ra rằng đường thẳng đó có chỗ cho mọi thứ tự tốt: mỗi tập được sắp tốt có hình dạng của đúng một số thứ tự. Chứng minh là chỗ đầu tiên trong cuốn sách này mà tiên đề thay thế thực sự phải làm việc.

## Mỗi thứ tự tốt có một số thứ tự

::: theorem thm:wo-ordinal-type (Mỗi thứ tự tốt đẳng cấu với một số thứ tự)
Mỗi tập được sắp tốt $(W, <)$ đẳng cấu với đúng một số thứ tự. Đẳng cấu là duy nhất, và nó ánh xạ mỗi $a \in W$ tới số thứ tự đẳng cấu với $W_a$.
:::

::: proof
Tính duy nhất: nếu $W \cong \alpha$ và $W \cong \beta$ thì $\alpha \cong \beta$, nên $\alpha = \beta$ theo @prop:wo-ordinal-elements. Đẳng cấu là duy nhất theo @prop:wo-iso-unique.

Sự tồn tại. Gọi $D$ là tập các $a \in W$ sao cho $W_a$ đẳng cấu với một số thứ tự nào đó. Với $a \in D$, số thứ tự này là duy nhất; gọi nó là $F(a)$. Công thức “$\gamma$ là một số thứ tự và $W_a \cong \gamma$” định nghĩa $F$ trên $D$, nên theo tiên đề thay thế (@def:zfc-replacement), ảnh
$$ \alpha = \{F(a) : a \in D\} $$
là một tập. Ta chứng tỏ rằng $D = W$, rằng $\alpha$ là một số thứ tự, và rằng $F$ là một đẳng cấu từ $W$ lên $\alpha$.

*$F$ tăng, và $D$ là một đoạn đầu.* Cho $a \in D$, với $g : W_a \to F(a)$ là một đẳng cấu, và cho $b < a$. Khi đó $g$ ánh xạ $W_b$, một đoạn của $W_a$, lên đoạn của $F(a)$ nằm dưới $g(b)$, mà đoạn này là số thứ tự $g(b)$ theo @prop:wo-ordinal-elements. Vậy $b \in D$, và $F(b) = g(b) \in F(a)$.

*$\alpha$ là một số thứ tự.* Các phần tử của nó là các số thứ tự. Nó bắc cầu: nếu $\delta \in F(a)$ thì $\delta = g(b)$ với một $b < a$ nào đó, với $g$ như trên, và $g(b) = F(b) \in \alpha$. Theo @prop:wo-sup, $\alpha$ là một số thứ tự.

*$D = W$.* Bây giờ $F$ là một ánh xạ tăng từ $D$ lên $\alpha$, nên là một đẳng cấu. Nếu $D \ne W$ thì $D = W_c$ với một $c \in W$ nào đó theo @prop:wo-segments-are-wa. Khi đó $W_c \cong \alpha$, nên $c \in D = W_c$, điều này sai. Vậy $D = W$ và $W \cong \alpha$.
:::

::: lean thm:wo-ordinal-type
:::

Chứng minh đi theo chứng minh của @thm:wo-comparison, với lớp mọi số thứ tự thay cho $B$. Lớp này không phải là một tập, nên không thể dùng tiên đề tách để tách phép ghép ra từ một tích. Tiên đề thay thế làm việc đó: nó gom các giá trị $F(a)$, mỗi $a$ một giá trị, thành một tập.

Ở đây không thể bỏ tiên đề thay thế. Chương 10 dựng một mô hình của các tiên đề còn lại, trong đó thứ tự tốt $\{0, 1\} \times \omega$ của @ex:wo-first-examples tồn tại, và không số thứ tự nào đẳng cấu với nó. Mô hình đó là tầng $V_{\omega + \omega}$ của phân cấp tích lũy.

## Kiểu thứ tự

::: definition def:wo-order-type (Kiểu thứ tự)
**Kiểu thứ tự** của một tập được sắp tốt $W$ là số thứ tự duy nhất đẳng cấu với $W$. Ta viết nó là $\operatorname{type}(W)$.
:::

::: lean def:wo-order-type
:::

Định lý cho hai sự kiện cùng lúc. Thứ nhất, hai thứ tự tốt đẳng cấu khi và chỉ khi chúng có cùng kiểu thứ tự. Vậy kiểu thứ tự làm cho các thứ tự tốt điều mà số phần tử làm cho các tập hữu hạn. Thứ hai, đẳng cấu từ $W$ lên kiểu của nó ánh xạ $a$ tới $\operatorname{type}(W_a)$. Vậy với $a, b \in W$,
$$ a < b \iff \operatorname{type}(W_a) < \operatorname{type}(W_b) . $$ {#eq:wo-typein}
Số thứ tự $\operatorname{type}(W_a)$ là vị trí của $a$ trong $W$, đếm từ 0. Với một thứ tự tốt hữu hạn, đây là vị trí của $a$ trong danh sách của @alg:wo-check.

::: example ex:wo-order-types (Các kiểu thứ tự)
1. Một thứ tự tuyến tính có $n$ phần tử có kiểu $n$, theo @ex:wo-isomorphisms.
2. $\operatorname{type}(\mathbb{N}) = \omega$, và $\operatorname{type}(\mathbb{N} \cup \{\infty\}) = \omega + 1 = \omega \cup \{\omega\}$.
3. Kiểu của $\{0, 1\} \times \mathbb{N}$ với thứ tự từ điển là số thứ tự
$$ \omega \cdot 2 = \{0, 1, 2, \dots, \omega, \omega + 1, \omega + 2, \dots\} , $$
trong đó $\omega + n$ là số thứ tự thứ $n$ sau $\omega$, và $\omega + 0 = \omega$. Điểm $(0, n)$ đi tới $n$ và điểm $(1, n)$ đi tới $\omega + n$.
4. Kiểu của $\mathbb{N} \times \mathbb{N}$ với thứ tự từ điển được gọi là $\omega^2$. Điểm $(m, n)$ đi tới số thứ tự $\omega \cdot m + n$, số thứ tự có $m$ bản sao của $\omega$ và sau đó $n$ điểm nằm dưới nó.
:::

Các tên $\omega + 1$, $\omega \cdot 2$ và $\omega^2$ gợi ý một phép số học trên các số thứ tự. Chương 5 định nghĩa phép số học đó, với tổng, tích và lũy thừa của hai số thứ tự bất kỳ, và các tên trên trở thành các đẳng thức đúng ở đó. Trong chương này chúng chỉ là tên cho kiểu của các thứ tự trong @fig:wo-opening.

::: pitfall
Kiểu thứ tự phụ thuộc vào thứ tự, không chỉ vào tập. Tập $\mathbb{N}$ với thứ tự thông thường có kiểu $\omega$. Với thứ tự $1 < 2 < 3 < \dots < 0$, đưa 0 xuống cuối, nó có kiểu $\omega + 1$. Với thứ tự đặt các số chẵn trước rồi tới các số lẻ, nó có kiểu $\omega \cdot 2$. Cả ba tập đều có cùng số phần tử.
:::

## Lại so sánh

Với kiểu thứ tự, @thm:wo-comparison được đọc là: với các thứ tự tốt $A$ và $B$, $\operatorname{type}(A) < \operatorname{type}(B)$, hoặc hai kiểu bằng nhau, hoặc $\operatorname{type}(A) > \operatorname{type}(B)$. Trường hợp thứ nhất là trường hợp $A \cong B_b$, và khi đó $b$ là phần tử của $B$ có vị trí là $\operatorname{type}(A)$. Các số thứ tự là các vị trí trên một đường thẳng, và mỗi thứ tự tốt là một dãy vị trí đầu tiên dọc theo đường đó.

Thư viện của Lean theo quan điểm này ngay từ đầu. Nó định nghĩa một số thứ tự là một thứ tự tốt sai khác một đẳng cấu, và nó chứng minh định lý so sánh dưới dạng “các số thứ tự được sắp tuyến tính”. @sec:wo-lean trình bày các phát biểu.

::: check chk:wo-order-types
1. Hãy cho biết kiểu thứ tự của mỗi tập sau với thứ tự thông thường của $\mathbb{Q}$: $\{0, 1, 2, 3\}$, $\{1 - 2^{-n} : n \in \mathbb{N}\} \cup \{1\}$, $\{-n : n \in \mathbb{N}\}$.
2. Trong $\{0, 1\} \times \mathbb{N}$, kiểu thứ tự của đoạn dưới $(1, 3)$ là gì?
3. Vì sao chứng minh của @thm:wo-ordinal-type cần tiên đề thay thế, chứ không chỉ tiên đề tách?
:::
