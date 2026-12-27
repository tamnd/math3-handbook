---
title: "Bài tập"
source: content/F13-proof-theory/01-hilberts-program/exercises.md
source_hash: "5df25a92"
translator: agent
reviewed_by: ""
---

::: exercise exr:hilp-one-plus-two {level=1}
Viết một phép suy dẫn của $S0 + SS0 = SSS0$ trong phép tính của @sec:hilp-opening. Với mỗi dòng, nêu tên quy tắc và các dòng đứng trước được dùng.
:::

::: exercise exr:hilp-six-signs {level=1}
Gọi $c_n$ là số các hạng thức đóng có đúng $n$ ký hiệu $0$, $S$ và $+$. Giải thích vì sao
$$ c_{n + 1} = c_n + \sum_{i + j = n} c_i c_j \qquad (n \ge 1, \; i, j \ge 1) , $$
và tính $c_6$ từ $c_1, \dots, c_5 = 1, 1, 2, 4, 9$.
:::

::: exercise exr:hilp-which-pi-one {level=1}
Những câu nào sau đây là câu $\Pi_1$ theo đúng cách chúng được viết? Với mỗi câu còn lại, hãy tìm một câu $\Pi_1$ tương đương nếu bạn làm được.

1. Câu $\forall x \, \forall y \; x \cdot y = y \cdot x$
2. Câu $\exists x \; x \cdot x = \bar{2}$
3. Câu $\forall x \, \exists y < S(x) \; ( y + y = x \vee S(y + y) = x )$
4. Câu $\forall x \, \exists y \; ( x < y \wedge \mathrm{Prime}(y) )$
5. Câu $\neg \exists x \, \exists y \; ( \bar{0} < y \wedge x \cdot x = \bar{2} \cdot (y \cdot y) )$
:::

::: exercise exr:hilp-multiplication {level=1}
F5 định nghĩa phép nhân bởi $\operatorname{Rec}(\operatorname{zero}, \operatorname{add} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_1))$ (@prop:prec-arithmetic).

1. Viết các đẳng thức xác định của mọi ký hiệu tham gia, và suy ra $x \cdot 0 = 0$ và $x \cdot S(y) = x \cdot y + x$ trong $\mathsf{PRA}$.
2. Chứng minh $0 \cdot x = 0$ trong $\mathsf{PRA}$.
:::

::: exercise exr:hilp-new-rule {level=2}
Ta thêm một quy tắc vào phép tính của @sec:hilp-opening.

1. Cho quy tắc mới đi từ $t + u = v$ tới $t = v$. Hãy suy dẫn $0 = S0$.
2. Cho quy tắc mới là $t + u = u + t$, không có tiền đề. Chỉ ra rằng $0 = S0$ vẫn không có phép suy dẫn nào. Ta có được đẳng thức mới nào không?
:::

::: exercise exr:hilp-associative {level=2}
Chứng minh $(x + y) + z = x + (y + z)$ trong $\mathsf{PRA}$. Nói rõ công thức quy nạp là gì và những biến nào được giữ cố định.
:::

::: exercise exr:hilp-trichotomy {level=2}
Hiệu có các đẳng thức $\operatorname{pred}(0) = 0$, $\operatorname{pred}(S(x)) = x$, $x \mathbin{\dot -} 0 = x$ và $x \mathbin{\dot -} S(y) = \operatorname{pred}(x \mathbin{\dot -} y)$. Nhắc lại rằng $x < y$ có nghĩa là $y \mathbin{\dot -} x \ne 0$. Chứng minh các điều sau trong $\mathsf{PRA}$, mỗi lần bằng quy nạp theo một biến cho một công thức không có lượng từ:

1. hai đẳng thức $S(x) \mathbin{\dot -} S(y) = x \mathbin{\dot -} y$ và $(x + u) \mathbin{\dot -} x = u$;
2. công thức $x \mathbin{\dot -} y = 0 \vee y + (x \mathbin{\dot -} y) = x$;
3. công thức $x \mathbin{\dot -} y = 0 \rightarrow y = x + (y \mathbin{\dot -} x)$;
4. cả $x \mathbin{\dot -} y = 0$ lẫn $y \mathbin{\dot -} x = 0$ khi và chỉ khi $x = y$;
5. đúng một trong ba trường hợp $x < y$, $x = y$, $y < x$ xảy ra, và $x \mathbin{\dot -} y = 0$ khi và chỉ khi $x < y$ hoặc $x = y$.
:::

::: exercise exr:hilp-cases {level=2}
Cho $A(\vec{x})$ là một công thức của $\mathsf{PRA}$ không có lượng từ, và cho $f$ và $g$ là các ký hiệu hàm. Tìm một ký hiệu hàm $h$ sao cho $\mathsf{PRA}$ chứng minh
$$ ( A(\vec{x}) \rightarrow h(\vec{x}) = f(\vec{x}) ) \wedge ( \neg A(\vec{x}) \rightarrow h(\vec{x}) = g(\vec{x}) ) . $$
:::

::: exercise exr:hilp-twin-primes {level=2}
Giả thuyết về các số nguyên tố sinh đôi nói rằng có vô hạn số nguyên tố $y$ mà $y + 2$ cũng là một số nguyên tố.

1. Viết giả thuyết này thành một câu của $\mathcal{L}_A$ với công thức $\mathrm{Prime}$. Vì sao câu này không có dạng $\Pi_1$?
2. Giả sử có người chứng minh: với mỗi $x$ có một $y$ như vậy sao cho $x < y \le (x + 10) \cdot (x + 10)$. Khi đó câu $\Pi_1$ nào đã được chứng minh?
3. Vì sao @prop:hilp-real-statements không nói gì về một chứng minh của giả thuyết này trong lý thuyết tập hợp? Điều gì có thể sai, nếu lý thuyết tập hợp phi mâu thuẫn và chứng minh giả thuyết?
:::

::: exercise exr:hilp-from-lob {level=2}
Định lý Löb (@thm:ginc-lob) nói: nếu $T \vdash \Box_T A \rightarrow A$ thì $T \vdash A$, đối với các lý thuyết $T$ của F5 chứa $\mathsf{PA}$. Từ đó suy ra rằng một lý thuyết như vậy không chứng minh $\mathrm{Con}_T$ nếu nó phi mâu thuẫn.
:::

::: exercise exr:hilp-compose {level=2}
Cho $\iota$ là một phép diễn giải của $S$ trong $T$ với miền $\delta$, và cho $\kappa$ là một phép diễn giải của $T$ trong $U$ với miền $\varepsilon$. Ngôn ngữ của mỗi lý thuyết này có hữu hạn ký hiệu.

1. Định nghĩa một phép diễn giải của $S$ trong $U$. Miền của nó là gì?
2. Chỉ ra rằng $U$ chứng minh bản dịch của mỗi tiên đề của $S$.
3. Giả sử $\iota$ và $\kappa$ thỏa mãn một trong các điều kiện của @thm:hilp-relative. Lý thuyết $\mathsf{PRA}$ chứng minh điều gì về $S$ và $U$?
:::

::: exercise exr:hilp-finite-extension {level=2}
Cho $T$ là một lý thuyết phi mâu thuẫn và cho $A$ là một câu của ngôn ngữ của $T$.

1. Chỉ ra rằng nếu $T$ không chứng minh $A$ thì $T$ với tiên đề $\neg A$ phi mâu thuẫn.
2. Cho $A$ độc lập với $T$: $T$ không chứng minh $A$ và cũng không chứng minh $\neg A$. Suy ra rằng $T$ có hai mở rộng phi mâu thuẫn bằng một tiên đề, và hai mở rộng này mâu thuẫn với nhau.
3. Tìm một lý thuyết phi mâu thuẫn chứa $\mathsf{PA}$ và chứng minh một câu $\Sigma_1$ sai. Vì sao điều này không trái với @prop:hilp-real-statements?
:::

::: exercise exr:hilp-bare-interpretation {level=3}
Gọi $\mathsf{PA}^{+}$ là $\mathsf{PA}$ với tiên đề $\mathrm{Con}_{\mathsf{PA}}$. Gọi $\alpha_n$ là câu $0 = 1$ nếu $n$ là mã của một chứng minh của $0 = 1$ trong $\mathsf{PA}^{+}$, và là câu $0 = 0$ nếu $n$ không phải là mã như vậy. Lý thuyết $S$ có các tiên đề của $\mathsf{PA}$ và mọi $\alpha_n$.

1. Chỉ ra rằng các tiên đề của $S$ có một danh sách đệ quy nguyên thủy, và $S$ có cùng các định lý như $\mathsf{PA}$. Vì vậy phép dịch không thay đổi gì là một phép diễn giải của $S$ trong $\mathsf{PA}$.
2. Chỉ ra rằng $\mathsf{PRA} \vdash \mathrm{Con}_S \rightarrow \mathrm{Con}_{\mathsf{PA}^{+}}$.
3. Suy ra rằng $\mathsf{PRA}$ không chứng minh $\mathrm{Con}_{\mathsf{PA}} \rightarrow \mathrm{Con}_S$. Điều kiện nào của @thm:hilp-relative không đúng?
:::

::: exercise exr:hilp-strange-axioms {level=3}
Cho $\alpha$ là một danh sách đệ quy nguyên thủy các tiên đề của $\mathsf{PA}$. Cho $\mathrm{Ax}^{*}(y)$ nói rằng: “có một số $n$ sao cho $y = \alpha(n)$ và không phép suy dẫn nào của $0 = 1$ chỉ dùng các tiên đề $\alpha(0), \dots, \alpha(n)$.”

1. Chỉ ra rằng $\mathrm{Ax}^{*}(y)$ đúng khi và chỉ khi $y$ là mã của một tiên đề của $\mathsf{PA}$.
2. Cho $\mathrm{Con}^{*}$ nói rằng không phép suy dẫn nào có mọi giả thiết mở đều thỏa mãn $\mathrm{Ax}^{*}$ lại kết thúc bằng $0 = 1$. Chỉ ra rằng $\mathsf{PA}$ chứng minh $\mathrm{Con}^{*}$. Bạn có thể dùng kết quả sau: $\mathsf{PA}$ chứng minh rằng không phép suy dẫn nào không có giả thiết mở lại kết thúc bằng $0 = 1$.
3. Vì sao điều này không trái với @thm:hilp-second?
:::

::: exercise exr:hilp-least-number {level=3}
Cho $A(y)$ là một công thức của $\mathsf{PRA}$ không có lượng từ. Nó có thể chứa thêm các biến khác, và các biến này được giữ cố định. Hàm $b$ có đệ quy $b(0) = 1$, với $b(S(z)) = 1$ nếu $b(z) = 1$ và $\neg A(z)$, và $b(S(z)) = 0$ trong các trường hợp còn lại.

1. Định nghĩa một hàm $c$ sao cho khi $b(z) = 0$, giá trị $c(z)$ là $y$ nhỏ nhất thỏa mãn $A(y)$. Viết đệ quy của hàm này.
2. Chứng minh trong $\mathsf{PRA}$: $b(z) = 1$, hoặc $c(z) < z$ và $A(c(z))$ và $b(c(z)) = 1$.
3. Chứng minh trong $\mathsf{PRA}$: nếu $b(z) = 1$ và $v < z$ thì $\neg A(v)$. Suy ra rằng $b(z) = 1$ tương đương với $\forall v < z \, \neg A(v)$.
4. Chứng minh nguyên lý số nhỏ nhất trong $\mathsf{PRA}$: $A(z) \rightarrow \exists y \, ( A(y) \wedge \forall v < y \, \neg A(v) )$.
:::

::: exercise exr:hilp-pi-one-reflection {level=4 source=zach2007}
Cho $T$ chứa $\mathsf{PRA}$ và có danh sách tiên đề đệ quy nguyên thủy. Bài tập này chứng minh điều Hilbert đã nói năm 1928: một chứng minh hữu hạn luận của tính phi mâu thuẫn làm cho các chứng minh lý tưởng của các mệnh đề thực trở thành hữu hạn luận. Cho $\theta(x)$ là một công thức của $\mathsf{PRA}$ không có lượng từ, và giả sử $T \vdash \theta^{\circ}(x)$.

1. Tìm một hàm $k$ sao cho $\mathsf{PRA}$ chứng minh rằng $k(x)$ là một chứng minh của $\theta^{\circ}(\dot{x})$ trong $T$.
2. Chỉ ra rằng $\mathsf{PRA}$ chứng minh: nếu $\neg \theta(x)$ thì $T$ có một chứng minh của $\neg \theta^{\circ}(\dot{x})$.
3. Suy ra rằng $\mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow \theta(x)$.
4. Cho $T$ là $\mathsf{PA}$ với tiên đề $\neg \mathrm{Con}_{\mathsf{PA}}$. Nêu một câu $\Sigma_1$ mà $T$ chứng minh và $\mathsf{PRA}$ với tiên đề $\mathrm{Con}_T$ không chứng minh. Bạn có thể dùng việc $\mathsf{PRA}$ và $\mathrm{Con}_T$ đúng trong các số tự nhiên.
:::

::: exercise exr:hilp-seven-signs {level=2 compute=true}
Viết một chương trình máy tính liệt kê các hạng thức đóng với nhiều nhất $n$ ký hiệu và áp dụng các quy tắc của @sec:hilp-opening cho đến khi không có đẳng thức mới nào giữa các hạng thức này xuất hiện. Chương trình tìm được bao nhiêu đẳng thức với $n = 6$ và $n = 7$? So sánh với số các cặp hạng thức có cùng số ký hiệu $S$.
:::

::: exercise exr:hilp-lean-invariant {level=3 lean=true}
Viết phép tính của @sec:hilp-opening trong Lean: một kiểu quy nạp `Tm` gồm các hạng thức đóng, và một họ quy nạp `Der : Tm → Tm → Prop` với một hàm tạo cho mỗi quy tắc trong tám quy tắc. Định nghĩa số ký hiệu $S$ của một hạng thức, chứng minh rằng một đẳng thức suy dẫn được có cùng số ký hiệu này ở hai vế, và suy ra rằng `Der zero (succ zero)` sai.
:::
