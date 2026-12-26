---
title: Ảnh và nghịch ảnh
source: content/F1-proofs/05-functions/02-image-preimage.md
source_hash: "a8a3ccc1"
translator: agent
reviewed_by: ""
---

Một hàm đưa phần tử tới phần tử. Nó cũng đưa tập tới tập: ta có thể áp dụng $f$ cho từng phần tử của một tập con của tập xác định, rồi gom các giá trị lại. Ta cũng có thể đi ngược lại, từ một tập con của tập đích về các phần tử của tập xác định rơi vào tập con đó. Mục này định nghĩa hai phép toán này và tìm xem chúng giữ được những luật nào của tập hợp.

## Ảnh của một tập

::: definition def:fun-image (Ảnh)
Cho $f \colon A \to B$ và $S \subseteq A$. **Ảnh** của $S$ qua $f$ là tập
$$ f(S) = \{f(s) \mid s \in S\} = \{b \in B \mid b = f(s) \text{ với một } s \in S\} . $$
:::

::: lean def:fun-image
:::

Như vậy, tập giá trị của @def:fun-range là ảnh $f(A)$ của toàn bộ tập xác định. Nói bằng lời, $b \in f(S)$ nghĩa là có một phần tử của $S$ được biến thành $b$. Để chứng minh $b \in f(S)$, bạn chỉ ra một phần tử như vậy.

::: example ex:fun-image-square (Ảnh qua phép bình phương)
Cho $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = x^2$.

1. $f(\{-1, 1, 2\}) = \{1, 4\}$. Hai phần tử $-1$ và $1$ cho cùng một giá trị, và ảnh chỉ ghi giá trị đó một lần.
2. $f([-1, 2]) = [0, 4]$. Mỗi giá trị $x^2$ với $-1 \leq x \leq 2$ nằm trong $[0, 4]$. Ngược lại, mỗi $y \in [0, 4]$ bằng $f(\sqrt{y})$, và $\sqrt{y} \in [0, 2] \subseteq [-1, 2]$.
3. $f([1, 3]) = [1, 9]$, nhưng $f([-3, -1] \cup [1, 3])$ cũng bằng $[1, 9]$.
:::

Phần 2 là hình bên trái của @fig:image-preimage. Ảnh của một khoảng không nhất thiết có hai đầu mút như bạn có thể đoán: hai đầu mút của $[-1, 2]$ đi tới $1$ và $4$, nhưng ảnh bắt đầu từ 0, giá trị tại $x = 0$.

## Nghịch ảnh của một tập

::: definition def:preimage (Nghịch ảnh)
Cho $f \colon A \to B$ và $T \subseteq B$. **Nghịch ảnh** của $T$ qua $f$ là tập
$$ f^{-1}(T) = \{a \in A \mid f(a) \in T\} . $$
:::

::: lean def:preimage
:::

Nói bằng lời, $a \in f^{-1}(T)$ nghĩa là $f(a) \in T$. Dòng này là tất cả những gì bạn cần để làm việc với nghịch ảnh. Nó biến một phát biểu về $a$ và $f^{-1}(T)$ thành một phát biểu về $f(a)$ và $T$.

::: example ex:fun-preimage-square (Nghịch ảnh qua phép bình phương)
Lại cho $f(x) = x^2$ trên $\mathbb{R}$.

1. $f^{-1}(\{4\}) = \{-2, 2\}$ và $f^{-1}(\{0\}) = \{0\}$.
2. $f^{-1}(\{-1\}) = \varnothing$, vì không có bình phương nào của một số thực là số âm.
3. $f^{-1}([1, 4]) = [-2, -1] \cup [1, 2]$, vì $1 \leq x^2 \leq 4$ đúng khi và chỉ khi $1 \leq \lvert x \rvert \leq 2$.
:::

@fig:image-preimage vẽ hai phép toán cạnh nhau. Ảnh đi từ trục hoành lên đường cong rồi sang ngang tới trục tung. Nghịch ảnh đi theo chiều ngược lại.

::: figure fig:image-preimage {fig=f1-image-preimage width=0.95}
Hàm $f(x) = x^2$. (a) Ảnh của $[-1, 2]$ trên trục $x$ là $[0, 4]$ trên trục $y$. (b) Nghịch ảnh của $[1, 4]$ trên trục $y$ gồm hai khoảng của trục $x$.
:::

::: pitfall pit:fun-preimage-notation
Ký hiệu $f^{-1}(T)$ không nói rằng $f$ có hàm ngược. Hàm bình phương không có hàm ngược trên $\mathbb{R}$, vì $-2$ và $2$ có cùng bình phương, nhưng mỗi tập con của $\mathbb{R}$ đều có nghịch ảnh. Hãy đọc $f^{-1}(T)$ như một ký hiệu liền khối: “tập các phần tử mà $f$ đưa vào $T$”. Đối số trong ngoặc là một tập, không phải một phần tử. Khi $f$ có hàm ngược, @sec:inverse-functions chỉ ra rằng hai cách đọc cho cùng một tập.
:::

## Nghịch ảnh giữ các phép toán trên tập hợp

Nghịch ảnh có tính chất tốt hơn ảnh. Lý do nằm ở dòng “$a \in f^{-1}(T)$ nghĩa là $f(a) \in T$”: nó chuyển mỗi chữ “và”, “hoặc” và “không” của một phát biểu về $f(a)$ thành đúng chữ đó trong một phát biểu về $a$.

::: proposition prop:preimage-laws (Các luật của nghịch ảnh)
Cho $f \colon A \to B$ và cho $T$, $U$ là các tập con của $B$. Khi đó

1. $f^{-1}(T \cup U) = f^{-1}(T) \cup f^{-1}(U)$;
2. $f^{-1}(T \cap U) = f^{-1}(T) \cap f^{-1}(U)$;
3. $f^{-1}(B \setminus T) = A \setminus f^{-1}(T)$;
4. nếu $T \subseteq U$, thì $f^{-1}(T) \subseteq f^{-1}(U)$.
:::

::: proof
Ta chứng minh phần 1 bằng một chuỗi phép tương đương, như ở @sec:set-algebra. Với mỗi $a \in A$,
$$ \begin{aligned} a \in f^{-1}(T \cup U) &\iff f(a) \in T \cup U \iff f(a) \in T \text{ hoặc } f(a) \in U \\ &\iff a \in f^{-1}(T) \text{ hoặc } a \in f^{-1}(U) . \end{aligned} $$
Phát biểu cuối nói rằng $a \in f^{-1}(T) \cup f^{-1}(U)$. Vậy hai tập có cùng các phần tử. Phần 2 chứng minh y như vậy, với “và” thay cho “hoặc”. Với phần 3, $a \in f^{-1}(B \setminus T)$ nghĩa là $f(a) \notin T$, tức là $a \notin f^{-1}(T)$. Với phần 4, lấy $a \in f^{-1}(T)$. Khi đó $f(a) \in T \subseteq U$, nên $a \in f^{-1}(U)$.
:::

::: lean prop:preimage-laws
:::

Chứng minh này cũng đúng cho cả một họ tập hợp: nghịch ảnh của $\bigcup_{i} T_i$ là $\bigcup_{i} f^{-1}(T_i)$, và điều tương tự đúng cho giao (@exr:fun-preimage-operations).

## Ảnh không giữ phép giao

Ảnh giữ phép hợp, theo cùng lập luận: $f(S \cup S') = f(S) \cup f(S')$. Nhưng ảnh không giữ phép giao.

::: example ex:fun-image-intersection (Ảnh của một giao)
Cho $f(x) = x^2$ trên $\mathbb{R}$, $S = \{-1\}$ và $S' = \{1\}$. Khi đó $S \cap S' = \varnothing$, nên $f(S \cap S') = \varnothing$. Nhưng $f(S) = f(S') = \{1\}$, nên $f(S) \cap f(S') = \{1\}$.
:::

Rắc rối đến từ hai phần tử có cùng giá trị. Nói chung chỉ có một bao hàm thức đúng, $f(S \cap S') \subseteq f(S) \cap f(S')$, và @exr:fun-image-intersection chỉ ra rằng đẳng thức đúng với mọi tập khi và chỉ khi hàm là đơn ánh, theo nghĩa của @sec:injective-surjective.

## Đi tới rồi quay về

Điều gì xảy ra nếu ta lấy nghịch ảnh rồi lấy ảnh, hoặc làm theo thứ tự ngược lại?

::: proposition prop:fun-image-preimage (Ảnh của nghịch ảnh, nghịch ảnh của ảnh)
Cho $f \colon A \to B$, $S \subseteq A$ và $T \subseteq B$. Khi đó
$$ f(f^{-1}(T)) \subseteq T \qquad\text{và}\qquad S \subseteq f^{-1}(f(S)) . $$
:::

::: proof
Lấy $b \in f(f^{-1}(T))$. Khi đó $b = f(a)$ với một $a \in f^{-1}(T)$ nào đó. Điều này nghĩa là $f(a) \in T$, nên $b \in T$. Với bao hàm thức thứ hai, lấy $s \in S$. Khi đó $f(s) \in f(S)$, nghĩa là $s \in f^{-1}(f(S))$.
:::

::: lean prop:fun-image-preimage
:::

Cả hai bao hàm thức đều có thể là thực sự. Với $f(x) = x^2$ trên $\mathbb{R}$, lấy $T = [-1, 1]$. Khi đó $f^{-1}(T) = [-1, 1]$, và $f(f^{-1}(T)) = [0, 1] \neq T$: phần âm của $T$ không nằm trong tập giá trị. Lấy $S = [0, 1]$. Khi đó $f(S) = [0, 1]$, và $f^{-1}(f(S)) = [-1, 1] \neq S$: nghịch ảnh mang về cả các số âm có cùng bình phương.

::: check chk:fun-images
1. Cho $f \colon \{1, 2, 3, 4\} \to \{a, b, c\}$ với $f(1) = a$, $f(2) = b$, $f(3) = a$ và $f(4) = a$. Tìm $f(\{1, 2\})$, $f^{-1}(\{a\})$, $f^{-1}(\{c\})$ và $f^{-1}(\{b, c\})$.
2. Với $g(x) = 2x + 1$ trên $\mathbb{R}$, tìm $g([0, 1])$ và $g^{-1}([0, 1])$.
3. Chứng minh rằng $f^{-1}(B) = A$ với mỗi hàm $f \colon A \to B$.
:::
