---
title: Đoạn đầu và đẳng cấu
source: content/F3-set-theory/03-well-orders-ordinals/02-wo-segments.md
source_hash: "93303614"
translator: agent
reviewed_by: ""
---

Hai thứ tự tốt có thể có cùng hình dạng mà khác phần tử. Thứ tự của $\mathbb{N}$ và thứ tự của các số chẵn $0, 2, 4, \dots$ là như vậy: ánh xạ $n \mapsto 2n$ đưa thứ tự này lên thứ tự kia và giữ nguyên thứ tự. Mục này làm chính xác khái niệm “cùng hình dạng”, và chứng minh ba sự kiện mà phần còn lại của chương dựa vào. Một thứ tự tốt không có ánh xạ bảo toàn thứ tự nào từ nó vào chính nó mà đi xuống. Nó không có cùng hình dạng với một phần của chính nó dừng lại sớm hơn. Hai thứ tự tốt có cùng hình dạng được ghép với nhau theo một cách duy nhất.

## Đẳng cấu thứ tự

::: definition def:wo-isomorphism (Đẳng cấu thứ tự)
Cho $(A, <_A)$ và $(B, <_B)$ là các thứ tự tuyến tính chặt. Một ánh xạ $f : A \to B$ là *tăng* nếu $x <_A y$ kéo theo $f(x) <_B f(y)$. Một **đẳng cấu thứ tự** là một song ánh tăng $f : A \to B$. Nếu có một đẳng cấu như vậy thì $A$ và $B$ *đẳng cấu*, và ta viết $A \cong B$.
:::

::: lean def:wo-isomorphism
:::

Một ánh xạ tăng giữa các thứ tự tuyến tính là đơn ánh: nếu $x \ne y$ thì $x < y$ hoặc $y < x$, nên $f(x) \ne f(y)$. Nó cũng phản ánh thứ tự: nếu $f(x) < f(y)$ thì $x < y$, vì $x = y$ và $y < x$ sẽ cho $f(x) = f(y)$ và $f(y) < f(x)$. Vậy nghịch đảo của một đẳng cấu thứ tự là một đẳng cấu thứ tự. Ánh xạ đồng nhất là một đẳng cấu, và hợp thành của hai đẳng cấu là một đẳng cấu, nên $\cong$ hành xử như một quan hệ tương đương trên các thứ tự tuyến tính.

::: example ex:wo-isomorphisms (Đẳng cấu và không đẳng cấu)
1. Các thứ tự $\mathbb{N}$ và $\{1 - 2^{-n} : n \in \mathbb{N}\}$, một tập con của $\mathbb{Q}$, đẳng cấu nhờ $n \mapsto 1 - 2^{-n}$. Đây là cách ta vẽ $\mathbb{N}$ trong các hình.
2. Hai thứ tự tuyến tính hữu hạn đẳng cấu khi và chỉ khi chúng có cùng số phần tử. Hãy liệt kê mỗi thứ tự theo thứ tự tăng dần; ánh xạ đưa phần tử thứ $k$ của thứ tự này tới phần tử thứ $k$ của thứ tự kia.
3. Các thứ tự $\mathbb{N}$ và $\mathbb{N} \cup \{\infty\}$ của @ex:wo-first-examples cùng lực lượng, nhưng chúng không đẳng cấu. Thứ tự thứ hai có một phần tử lớn nhất còn thứ tự thứ nhất thì không, và một đẳng cấu đưa phần tử lớn nhất tới phần tử lớn nhất.
:::

Ví dụ 3 cho thấy một đẳng cấu thứ tự đòi hỏi nhiều hơn một song ánh. Các tập cùng lực lượng (@def:equinumerous) có thể mang những thứ tự tốt có hình dạng khác nhau. @sec:wo-countable chỉ ra rằng một tập đếm được mang rất nhiều thứ tự tốt như vậy.

## Đoạn đầu

::: definition def:wo-initial-segment (Đoạn đầu)
Cho $(W, <)$ là một thứ tự tuyến tính. Một tập con $I \subseteq W$ là một **đoạn đầu** của $W$ nếu nó đóng theo chiều đi xuống: nếu $y \in I$ và $x < y$ thì $x \in I$. Với $a \in W$, *đoạn dưới* $a$ là
$$ W_a = \{x \in W : x < a\} . $$
Một đoạn đầu $I$ là *thực sự* nếu $I \ne W$.
:::

::: lean def:wo-initial-segment
:::

Tập $W_a$ là một đoạn đầu, và nó là đoạn đầu thực sự, vì $a \notin W_a$. Trong một thứ tự tốt, đây là các đoạn đầu thực sự duy nhất.

::: proposition prop:wo-segments-are-wa (Các đoạn của một thứ tự tốt)
Cho $W$ được sắp tốt. Mỗi đoạn đầu thực sự $I$ của $W$ là $W_a$, trong đó $a$ là phần tử nhỏ nhất của $W \setminus I$.
:::

::: proof
Tập $W \setminus I$ khác rỗng, nên nó có một phần tử nhỏ nhất $a$. Nếu $x < a$ thì $x \notin W \setminus I$ theo cách chọn $a$, nên $x \in I$. Nếu $x \in I$ và $x \not< a$ thì $a \le x$, và $a \in I$ vì $I$ đóng theo chiều đi xuống. Điều này sai. Vậy $I = W_a$.
:::

::: lean prop:wo-segments-are-wa
:::

Trong @fig:wo-segments, đoạn $W_a$ là vô hạn, mặc dù $a$ chỉ là điểm thứ hai sau bản sao của $\mathbb{N}$. Với chính $\mathbb{N}$, $\mathbb{N}_n = \{0, 1, \dots, n - 1\}$. Trong $\mathbb{Q}$, tập $I = \{x \in \mathbb{Q} : x < \sqrt{2}\}$ là một đoạn đầu thực sự không có dạng $\mathbb{Q}_a$, vì $\mathbb{Q} \setminus I$ không có phần tử nhỏ nhất.

::: figure fig:wo-segments {fig=f3-wo-segments width=0.8}
Một thứ tự tốt gồm một bản sao của $\mathbb{N}$ và thêm ba điểm. Đoạn $W_a$ dưới điểm $a$ là mọi thứ nằm bên trái $a$: toàn bộ bản sao của $\mathbb{N}$ và điểm đầu tiên trong ba điểm.
:::

Các đoạn dưới các điểm lồng nhau theo thứ tự của các điểm: nếu $a < b$ thì $W_a \subseteq W_b$, và $(W_b)_a = W_a$. Một đoạn của một đoạn là một đoạn.

## Ánh xạ tăng đi lên

::: lemma lem:wo-increasing (Ánh xạ tăng đi lên)
Cho $W$ được sắp tốt và cho $f : W \to W$ là ánh xạ tăng. Khi đó $f(x) \ge x$ với mỗi $x \in W$.
:::

::: proof
Giả sử tập $S = \{x \in W : f(x) < x\}$ khác rỗng, và gọi $x$ là phần tử nhỏ nhất của nó. Đặt $y = f(x)$. Khi đó $y < x$, và vì $f$ tăng nên $f(y) < f(x) = y$. Vậy $y \in S$ và $y < x$, trái với cách chọn $x$.
:::

::: lean lem:wo-increasing
:::

Chứng minh ngắn, và nó dùng thứ tự tốt ở một chỗ: phần tử nhỏ nhất của $S$. Với $\mathbb{Z}$ bổ đề sai, vì $x \mapsto x - 1$ là ánh xạ tăng. Với $\mathbb{Q}$ nó sai với $x \mapsto x / 2$ trên các số hữu tỉ dương. @exr:wo-increasing yêu cầu bạn viết chứng minh dưới dạng một dãy đi xuống: nếu $f(x) < x$ thì $x > f(x) > f(f(x)) > \dots$ đi xuống mãi mãi.

::: proposition prop:wo-no-segment-iso (Không thứ tự tốt nào là một đoạn của chính nó)
Một tập được sắp tốt $W$ không đẳng cấu với $W_a$ với bất kỳ $a \in W$ nào. Tổng quát hơn, nó không đẳng cấu với bất kỳ tập con nào của $W_a$.
:::

::: proof
Cho $f : W \to W$ là một đẳng cấu lên một tập con của $W_a$. Khi đó $f$ là ánh xạ tăng từ $W$ vào $W$, nên $f(a) \ge a$ theo @lem:wo-increasing. Nhưng $f(a) \in W_a$, nên $f(a) < a$.
:::

::: lean prop:wo-no-segment-iso
:::

Đây là chỗ các thứ tự tốt khác với các tập hữu hạn của F1. Tập $\mathbb{N}$ cùng lực lượng với tập con thực sự của nó gồm các số chẵn, và không cùng lực lượng với $\mathbb{N}_n$ với bất kỳ $n$ nào. Một tập vô hạn có thể cùng lực lượng với một phần của chính nó. Một thứ tự tốt không bao giờ đẳng cấu với một đoạn của chính nó, dù hữu hạn hay không. Cùng bổ đề đó cho tính duy nhất của đẳng cấu.

::: proposition prop:wo-iso-unique (Đẳng cấu là duy nhất)
Nếu $A$ và $B$ được sắp tốt và $A \cong B$ thì chỉ có một đẳng cấu $f : A \to B$. Nói riêng, đẳng cấu duy nhất từ $A$ lên chính nó là ánh xạ đồng nhất.
:::

::: proof
Cho $f, g : A \to B$ là các đẳng cấu. Ánh xạ $g^{-1} \circ f : A \to A$ là ánh xạ tăng, nên $g^{-1}(f(x)) \ge x$ với mỗi $x$ theo @lem:wo-increasing. Áp dụng $g$, một ánh xạ tăng: $f(x) \ge g(x)$. Tương tự, $f^{-1} \circ g$ cho $g(x) \ge f(x)$. Vậy $f = g$.
:::

::: lean prop:wo-iso-unique
:::

Mệnh đề này sai với các thứ tự tuyến tính khác. Ánh xạ $x \mapsto x + 1$ là một đẳng cấu từ $\mathbb{Z}$ lên chính nó và không phải là ánh xạ đồng nhất, và $x \mapsto 2x$ trên $\mathbb{Q}$ cũng vậy. Một thứ tự tốt không có đối xứng: mỗi phần tử được cố định bởi vị trí của nó trong thứ tự. Chính điều này cho phép mục sau dựng một đẳng cấu bằng cách ghép từng điểm một, mà không phải lựa chọn gì.

::: proposition prop:wo-segments-distinct (Đoạn của các điểm khác nhau thì khác nhau)
Cho $W$ được sắp tốt và cho $a, b \in W$. Nếu $W_a \cong W_b$ thì $a = b$.
:::

::: proof
Nếu $a < b$ thì $W_a$ là một đoạn của $W_b$, cụ thể là $(W_b)_a$. Theo @prop:wo-no-segment-iso, $W_b$ không đẳng cấu với nó. Trường hợp $b < a$ cũng vậy. Vậy $a = b$.
:::

::: lean prop:wo-segments-distinct
:::

::: check chk:wo-segments
1. Hãy liệt kê các đoạn đầu của thứ tự tốt $0 < 1 < 2$. Có bao nhiêu đoạn, và những đoạn nào có dạng $W_a$?
2. Ánh xạ $n \mapsto n + 1$ có phải là một đẳng cấu từ $\mathbb{N}$ lên một đoạn đầu thực sự của $\mathbb{N}$ không? Điều này có phù hợp với @prop:wo-no-segment-iso không?
3. Trong $\mathbb{N} \cup \{\infty\}$, đoạn dưới $\infty$ là gì? Nó có đẳng cấu với toàn bộ thứ tự không?
:::
