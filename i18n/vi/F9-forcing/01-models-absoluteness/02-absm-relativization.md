---
title: "Tính đúng trong một lớp"
source: content/F9-forcing/01-models-absoluteness/02-absm-relativization.md
source_hash: "b9f4ec07"
translator: agent
reviewed_by: ""
---

Một câu đúng trong một lớp $M$ nếu nó đúng khi mỗi lượng từ chỉ nói về các phần tử của $M$. Mục này biến cách đọc đó thành một phép toán hình thức trên các công thức. Sau đó mục này chỉ ra cách một lớp trong đó một số tiên đề đúng cho ta một chứng minh về tính phi mâu thuẫn.

## Các lượng từ của một lớp

Mọi công thức đều là công thức của lý thuyết tập hợp (@def:zfc-formula): ngoài các ký hiệu logic chỉ có các ký hiệu $\in$ và $=$. Một lớp $M$ được cho bởi một công thức $\mu(x)$, có thể với một số tập cố định làm tham số, và $x \in M$ thay cho $\mu(x)$ (@def:zfc-class). Ta viết $\mathbf{V}$ cho lớp mọi tập và $\mathbf{Ord}$ cho lớp mọi số thứ tự.

::: definition def:absm-relativization (Sự tương đối hóa)
Cho $M$ là một lớp và cho $\varphi$ là một công thức. **Sự tương đối hóa** $\varphi^M$ của $\varphi$ về $M$ được định nghĩa bằng đệ quy theo $\varphi$.

1. Công thức $(x \in y)^M$ là $x \in y$, và $(x = y)^M$ là $x = y$.
2. Công thức $(\neg \varphi)^M$ là $\neg \varphi^M$, và $(\varphi \wedge \psi)^M$ là $\varphi^M \wedge \psi^M$. Các phép nối khác theo cùng quy tắc.
3. Công thức $(\exists x\, \varphi)^M$ là $\exists x\, (x \in M \wedge \varphi^M)$, và $(\forall x\, \varphi)^M$ là $\forall x\, (x \in M \to \varphi^M)$.

Với $a_1, \dots, a_n \in M$, ta nói rằng $\varphi(a_1, \dots, a_n)$ *đúng trong* $M$, hay *được thỏa mãn trong* $M$, nếu $\varphi^M(a_1, \dots, a_n)$ đúng.
:::

Các biến bị ràng buộc trong $\varphi$ phải khác các biến trong công thức $\mu$ của $M$. Nếu không như vậy, ta đổi tên chúng trước. Ta viết $\exists x \in M$ và $\forall x \in M$ cho hai lượng từ trong phần 3. @fig:absm-relativization cho thấy phép toán này trên cây của một công thức.

::: figure fig:absm-relativization {fig=f9-absm-relativization width=0.95}
Bên trái: công thức $\forall x\, \exists y\, (x \in y)$ dưới dạng một cây. Bên phải: sự tương đối hóa của nó về $M$. Mỗi lượng từ nhận thêm một nút mới, được tô màu, buộc biến của nó ở trong $M$. Công thức nguyên tử ở lá không thay đổi.
:::

Một cách viết tắt phải được viết đầy đủ ra trước khi ta tương đối hóa nó. Ví dụ, $x \subseteq y$ thay cho $\forall z\, (z \in x \to z \in y)$. Vậy $(x \subseteq y)^M$ nói rằng mỗi phần tử của $x$ *mà thuộc $M$* đều là một phần tử của $y$. Một tập nhìn từ bên trong $M$ giống như một tập con có thể không phải là tập con. Điều tương tự có thể xảy ra với đẳng thức giữa các tập.

::: example ex:absm-look-equal (Hai tập trông bằng nhau)
Cho $M = \{0, 1, \{0, 2\}\}$, trong đó $0 = \emptyset$, $1 = \{0\}$ và $2 = \{0, 1\}$. Tập $M$ có ba phần tử. Với mỗi phần tử này, ta tính các phần tử của nó mà thuộc $M$.

- Tập $0$ không có phần tử nào.
- Tập $1$ có phần tử $0$, và phần tử này thuộc $M$.
- Tập $\{0, 2\}$ có các phần tử $0$ và $2$. Chỉ $0$ thuộc $M$.

Vậy hai tập $1$ và $\{0, 2\}$ khác nhau, nhưng chúng có cùng các phần tử trong $M$. Tiên đề ngoại diên sai trong $M$. Hơn nữa $(\{0, 2\} \subseteq 1)^M$ đúng, còn $\{0, 2\} \subseteq 1$ sai. Nguyên nhân là $M$ không bắc cầu: $2 \in \{0, 2\} \in M$, nhưng $2 \notin M$. Nếu thêm $2$, ta được tập bắc cầu $\{0, 1, 2, \{0, 2\}\}$. Trong tập này, bốn phần tử khác nhau cả khi nhìn từ bên trong, và tiên đề ngoại diên đúng.
:::

## Hai nghĩa của từ “mô hình”

Ta nói rằng $M$ là một *mô hình* của một danh sách các tiên đề nếu mỗi tiên đề trong đó đúng trong $M$. Với một danh sách vô hạn, như các tiên đề của ZFC, điều này cần cẩn thận, vì từ “đúng” được dùng theo hai cách.

*Với một lớp $M$.* Phát biểu “$M$ là một mô hình của ZFC” không phải là một câu duy nhất của lý thuyết tập hợp. Đó là một sơ đồ: với mỗi tiên đề $\sigma$ của ZFC ta có câu $\sigma^M$, và ta khẳng định rằng mỗi câu trong đó có một chứng minh. Nói chung, không công thức nào gom được tất cả các câu này thành một. Với $M = \mathbf{V}$, đây là định lý Tarski về chân lý, với lý thuyết tập hợp thay cho số học (@thm:inc-tarski).

*Với một tập $M$.* Bây giờ $(M, \in)$ là một cấu trúc theo nghĩa của @def:fol-structure, và nó là một phần tử của $\mathbf{V}$. Các công thức có thể được mã hóa bằng các tập hữu hạn di truyền. Khi đó quan hệ thỏa mãn (@def:fol-satisfaction) được định nghĩa bằng một phép đệ quy trên các mã, và “$(M, \in) \models \varphi$” là một công thức với hai biến $M$ và $\varphi$. Vậy “$(M, \in)$ là một mô hình của ZFC” là một câu duy nhất của lý thuyết tập hợp, nói về tất cả các tiên đề cùng một lúc.

::: lemma lem:absm-two-readings (Hai cách đọc trùng nhau)
Cho $\varphi(x_1, \dots, x_n)$ là một công thức, và cho $\ulcorner \varphi \urcorner$ là mã của nó. Lý thuyết ZF chứng minh: với mỗi tập khác rỗng $M$ và mọi $a_1, \dots, a_n \in M$,
$$ \varphi^M(a_1, \dots, a_n) \iff (M, \in) \models \ulcorner \varphi \urcorner [a_1, \dots, a_n] . $$
:::

::: proof
Ta dùng quy nạp theo độ dài của $\varphi$. Với một công thức nguyên tử, cả hai vế đều nói $a_i \in a_j$ hoặc $a_i = a_j$. Các bước cho các phép nối dùng các mục về phép nối của quan hệ thỏa mãn. Với $\varphi = \exists x\, \psi$, vế trái nói rằng có $a \in M$ thỏa $\psi^M(a, a_1, \dots, a_n)$. Vế phải nói rằng có $a \in M$ thỏa $(M, \in) \models \ulcorner \psi \urcorner [a, a_1, \dots, a_n]$. Hai vế này trùng nhau theo giả thiết quy nạp cho $\psi$.
:::

Bổ đề này cũng là một sơ đồ, một định lý cho mỗi $\varphi$. Vậy với một tập $M$ và một công thức cho trước, “đúng trong $M$” có một nghĩa duy nhất. Với tất cả các tiên đề gộp lại, hai nghĩa khác nhau, và điều này trở lại trong Mục 1.7.

## Tính phi mâu thuẫn từ một lớp

Một lý thuyết là một tập các câu, và nó phi mâu thuẫn nếu không thể suy dẫn một mâu thuẫn từ nó (@def:fnd-consistent-theory). Ta muốn chỉ ra rằng một lý thuyết $S$ phi mâu thuẫn. Ta so sánh nó với một lý thuyết $T$ mà ta đã tin cậy.

::: theorem thm:absm-relative-consistency (Tính phi mâu thuẫn tương đối)
Cho $S$ và $T$ là các lý thuyết trong ngôn ngữ của lý thuyết tập hợp, và cho $N$ là một lớp được cho bởi một công thức $\nu(x)$ không có tham số. Giả sử $T$ chứng minh $\exists x\, (x \in N)$, và $T$ chứng minh $\sigma^N$ với mỗi tiên đề $\sigma$ của $S$. Nếu $S$ mâu thuẫn thì $T$ mâu thuẫn.
:::

Đây không phải là một định lý về các tập. Chứng minh của nó là một quy tắc biến một chứng minh hữu hạn thành một chứng minh hữu hạn khác. Chỉ cần số học là thực hiện được quy tắc này. Chứng minh khó ở lần đọc đầu. Bạn có thể tạm chấp nhận khẳng định và quay lại với nó trước Chương 2.

::: proof
Ta dùng suy diễn tự nhiên như trong F2, Chương 6. Ngôn ngữ không có ký hiệu hàm, nên mỗi hạng thức là một biến. Với một tập hữu hạn $W$ các biến, đặt $\nu(W)$ là tập các giả thiết $\nu(w)$ với $w \in W$, và đặt $\Gamma^N$ là tập các công thức trong $\Gamma$ sau khi tương đối hóa.

*Khẳng định.* Nếu có một phép suy dẫn của $\varphi$ từ $\Gamma$ thì có một tập hữu hạn $W$ các biến và một phép suy dẫn của $\varphi^N$ từ $\Gamma^N \cup \nu(W)$.

Ta dùng quy nạp theo phép suy dẫn và xét quy tắc cuối cùng của nó. Nếu $\varphi \in \Gamma$ thì không có gì phải làm. Sự tương đối hóa không động đến các phép nối và các công thức nguyên tử. Vậy các quy tắc cho phép nối và cho đẳng thức vẫn là quy tắc sau khi tương đối hóa. Ta lấy hợp của các tập $W$ của các tiền đề. Còn lại bốn quy tắc.

- *Từ $\forall x\, \varphi$ suy ra $\varphi[y/x]$.* Ta có một phép suy dẫn của $\forall x\, (\nu(x) \to \varphi^N)$. Nó cho $\nu(y) \to \varphi^N[y/x]$, rồi cho $\varphi^N[y/x]$ khi ta thêm $y$ vào $W$.
- *Từ $\varphi$ suy ra $\forall x\, \varphi$*, trong đó $x$ không tự do trong $\Gamma$. Ta có một phép suy dẫn của $\varphi^N$ từ $\Gamma^N \cup \nu(W)$. Ta rút bỏ $\nu(x)$ và được $\nu(x) \to \varphi^N$ từ $\Gamma^N \cup \nu(W \setminus \{x\})$. Biến $x$ không tự do trong các giả thiết này, nên ta có thể suy ra $\forall x\, (\nu(x) \to \varphi^N)$.
- *Từ $\varphi[y/x]$ suy ra $\exists x\, \varphi$.* Ta thêm $y$ vào $W$ và suy ra $\exists x\, (\nu(x) \wedge \varphi^N)$.
- *Từ $\exists x\, \varphi$ và một phép suy dẫn của $\psi$ từ $\varphi$ và $\Gamma$, suy ra $\psi$*, trong đó $x$ không tự do trong $\psi$ và $\Gamma$. Phép suy dẫn của $\psi^N$ dùng $\varphi^N$, $\nu(W)$ và $\Gamma^N$. Công thức $\varphi^N$ và, nếu $x \in W$, cả $\nu(x)$ đều suy ra từ một giả thiết duy nhất $\nu(x) \wedge \varphi^N$. Vậy cùng quy tắc đó áp dụng được cho $\exists x\, (\nu(x) \wedge \varphi^N)$, và $x$ rời khỏi $W$.

Khẳng định được chứng minh. Bây giờ giả sử $S$ mâu thuẫn. Một phép suy dẫn của một mâu thuẫn chỉ dùng hữu hạn tiên đề $\sigma_1, \dots, \sigma_k$ của $S$. Khẳng định cho một phép suy dẫn của cùng mâu thuẫn $\bot$ từ $\sigma_1^N, \dots, \sigma_k^N$ và $\nu(w_1), \dots, \nu(w_m)$. Các công thức $\sigma_i^N$ là câu, nên $w_1$ chỉ tự do trong $\nu(w_1)$. Từ $\exists x\, \nu(x)$ ta được $\bot$ mà không cần giả thiết $\nu(w_1)$, theo quy tắc cuối cùng ở trên. Ta lặp lại điều này cho $w_2, \dots, w_m$. Vậy $\bot$ có một phép suy dẫn từ $\sigma_1^N, \dots, \sigma_k^N$ và $\exists x\, \nu(x)$. Tất cả các công thức này là định lý của $T$, nên $T$ mâu thuẫn.
:::

Định lý thường được dùng theo chiều kia: nếu $T$ phi mâu thuẫn thì $S$ phi mâu thuẫn. Điều này cũng suy ra từ định lý về sự tồn tại mô hình (@thm:henk-model-existence): trong một mô hình của $T$, các phần tử thỏa $\nu$ tạo thành một mô hình của $S$. Chứng minh ở trên cho nhiều hơn: nó tính ra một mâu thuẫn trong $T$ từ một mâu thuẫn trong $S$.

::: example ex:absm-infinity-independent (Tiên đề vô hạn không chứng minh được)
Cho $T$ là ZFC, và cho $S$ là ZFC với tiên đề vô hạn được thay bằng phủ định của nó. Đặt $N = V_\omega$. Lý thuyết ZFC chứng minh rằng $V_\omega$ khác rỗng, và chứng minh $\sigma^{V_\omega}$ với mỗi tiên đề $\sigma$ của $S$ (@thm:zfc-hf-model). Vậy nếu ZFC phi mâu thuẫn thì $S$ phi mâu thuẫn. Do đó các tiên đề còn lại của ZFC không chứng minh được tiên đề vô hạn, trừ khi ZFC mâu thuẫn.
:::

Trong Chương 2, lớp $N$ là vũ trụ xây dựng được $\mathbf{L}$. Lớp đó thuộc loại sau.

::: definition def:absm-inner-model (Mô hình trong)
Một **mô hình trong** là một lớp bắc cầu $N$ với $\mathbf{Ord} \subseteq N$ sao cho mỗi tiên đề của ZF đúng trong $N$.
:::

Ở đây “mỗi tiên đề của ZF đúng trong $N$” là một sơ đồ. Mô hình trong nhỏ nhất là $\mathbf{L}$, như Mục 2.5 chứng minh, và mô hình trong lớn nhất là $\mathbf{V}$. Không thể dùng các mô hình trong cho phủ định của CH. Nếu $\mathbf{V} = \mathbf{L}$ thì $\mathbf{V}$ là mô hình trong duy nhất, và CH đúng trong đó. Với phủ định của CH, ta sẽ mở rộng một tập đếm được.

::: check chk:absm-relativization
1. Viết đầy đủ $\varphi^M$ với công thức $\varphi$ là $\exists y\, \forall z\, (z \in y \leftrightarrow z \subseteq x)$. Trước hết hãy viết đầy đủ dấu $\subseteq$.
2. Câu “có một tập rỗng” có đúng trong tập $M = \{1, \{1\}\}$ không?
3. Giả thiết nào của @thm:absm-relative-consistency không thỏa với lớp $N = \emptyset$? Với $N$ này, những tiên đề nào sau khi tương đối hóa thì đúng?
:::
