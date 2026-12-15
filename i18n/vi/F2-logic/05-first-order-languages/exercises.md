---
title: Bài tập
source: content/F2-logic/05-first-order-languages/exercises.md
source_hash: "1481052e"
translator: agent
reviewed_by: ""
---

::: exercise exr:fol-terms-formulas {level=1}
Trong ngôn ngữ $\mathcal{L}_{\mathrm{ar}}$, với mỗi xâu, hãy quyết định nó là một hạng thức, một công thức hay không phải cả hai. Hãy viết mỗi hạng thức và mỗi công thức theo ký pháp thông thường.

1. $+ S x \cdot y 0$
2. $S + x$
3. ${<} S 0 + x y$
4. $\forall x = x$
5. $\exists x \, ({<} x y \to \forall y = x y)$
6. $\forall 0 \, {<} 0 0$
7. $\neg = \cdot x x S 0$
:::

::: exercise exr:fol-free-variables {level=1}
Trong ngôn ngữ $\{c, f, R\}$, hãy tìm $\operatorname{FV}(\varphi)$ cho mỗi công thức, và cho biết công thức nào là câu.

1. $\forall x \, (R(x, y) \to \exists y \, R(y, x))$
2. $\exists x \, R(x, x) \wedge R(x, c)$
3. $\forall x \, \forall y \, (R(x, y) \to R(f(y), f(x)))$
4. $\exists z \, (f(z) = x) \to \forall x \, (f(z) = x)$

Sau đó hãy cho một công thức $\varphi$ với $\operatorname{FV}(\varphi) = \{x\}$ trong đó $x$ cũng có một lần xuất hiện ràng buộc.
:::

::: exercise exr:fol-evaluate-four {level=1}
Hãy quyết định mỗi câu trong cấu trúc $\mathfrak{A}$ của @fig:fol-structure-tables, và cho một nhân chứng hoặc một phản ví dụ.

1. $f(c) = f(f(f(f(c))))$
2. $\forall x \, \exists y \, (R(x, y) \wedge \neg (y = x))$
3. $\forall x \, \forall y \, \forall z \, ((R(x, y) \wedge R(y, z)) \to R(x, z))$
4. $\exists x \, R(x, c)$

Hãy quyết định mỗi câu trong đồ thị $\mathfrak{G}$ của @fig:fol-digraph-structure.

5. $\forall x \, \forall y \, \forall z \, ((E(x, y) \wedge E(y, z)) \to E(z, x))$
6. $\exists x \, \exists y \, (E(x, y) \wedge E(y, x))$
7. $\forall x \, (\exists y \, E(y, x) \to \exists y \, E(x, y))$
:::

::: exercise exr:fol-evaluate-z5 {level=1}
Hãy quyết định mỗi câu của ngôn ngữ $\{0, 1, +, \cdot\}$ trong $\mathbb{Z}_5$ và trong $\mathbb{Z}_6$.

1. $\forall x \, \exists y \, (x + y = 0)$
2. $\forall x \, (\neg (x = 0) \to \exists y \, (x \cdot y = 1))$
3. $\forall x \, \forall y \, (x \cdot y = 0 \to (x = 0 \vee y = 0))$
4. $\exists x \, (x \cdot x = 1 + 1 + 1 + 1)$
5. $\forall x \, (x + x + x + x + x = 0)$
6. $\forall x \, \exists y \, (y \cdot y = x)$
:::

::: exercise exr:fol-count-structures {level=1}
1. Có bao nhiêu cấu trúc cho ngôn ngữ $\{c, f, R\}$ có miền $\{0, 1\}$?
2. Có bao nhiêu cấu trúc cho một ngôn ngữ có một ký hiệu hằng và một ký hiệu hàm hai ngôi có miền là một tập $n$ phần tử cố định từ trước? Hãy tính số đó với $n = 2$.
3. Có bao nhiêu cấu trúc cho $\{E\}$ với miền $\{0, 1, 2\}$ là mô hình của $\forall x \, \forall y \, (E(x, y) \to E(y, x))$?
:::

::: exercise exr:fol-write-sentences {level=2}
Hãy viết một câu cho mỗi tính chất.

1. Trong ngôn ngữ rỗng: miền có đúng ba phần tử.
2. Trong ngôn ngữ $\{<\}$: $<$ là một thứ tự toàn phần chặt có phần tử nhỏ nhất và không có phần tử lớn nhất.
3. Trong ngôn ngữ $\{0, 1, +, \cdot\}$: mỗi phần tử có một căn bậc hai; và mỗi phần tử khác $0$ có đúng hai căn bậc hai.
4. Trong ngôn ngữ $\{E\}$: có một đỉnh có đúng một cạnh đi ra.
5. Trong ngôn ngữ $\{c, f, R\}$: $f$ là một song ánh.

Những câu nào của phần 3 đúng trong $\mathbb{Z}_5$?
:::

::: exercise exr:fol-coincidence-terms {level=2}
1. Cho $s_1$ và $s_2$ trùng nhau trên $\operatorname{var}(t)$. Hãy chứng minh $t^{\mathfrak{A}}[s_1] = t^{\mathfrak{A}}[s_2]$, bằng quy nạp theo $t$.
2. Hãy cho một cấu trúc, một công thức $\varphi$, và hai phép gán trùng nhau tại mỗi biến trừ một biến của $\operatorname{FV}(\varphi)$, sao cho một phép gán thỏa mãn $\varphi$ còn phép gán kia thì không.
3. Hãy giải thích định nghĩa của $\mathfrak{A} \models \sigma$ cho các câu dùng @thm:fol-coincidence ở chỗ nào.
:::

::: exercise exr:fol-countermodel {level=2}
Hãy cho một phản mô hình cho mỗi công thức.

1. $\forall x \, (R(x) \vee S(x)) \to (\forall x \, R(x) \vee \forall x \, S(x))$
2. $(\exists x \, R(x) \wedge \exists x \, S(x)) \to \exists x \, (R(x) \wedge S(x))$
3. $\forall x \, \exists y \, R(x, y) \to \exists x \, R(x, x)$
4. $(\forall x \, \exists y \, R(x, y) \wedge \forall x \, \forall y \, \forall z \, ((R(x, y) \wedge R(y, z)) \to R(x, z))) \to \exists x \, R(x, x)$

Sau đó hãy chỉ ra rằng công thức của phần 4 đúng trong mỗi cấu trúc hữu hạn.
:::

::: exercise exr:fol-z-q-addition {level=2}
1. Hãy cho một câu của ngôn ngữ $\{0, +\}$ đúng trong $(\mathbb{Q}, 0, +)$ và sai trong $(\mathbb{Z}, 0, +)$. Hãy kết luận rằng hai cấu trúc không đẳng cấu.
2. Hãy cho một câu của $\{0, +\}$ đúng trong $(\mathbb{Z}_5, 0, +)$ và sai trong $(\mathbb{Z}, 0, +)$.
3. Cho $2\mathbb{Z}$ là tập các số nguyên chẵn. Hãy chỉ ra rằng $(\mathbb{Z}, 0, +)$ và $(2\mathbb{Z}, 0, +)$ thỏa mãn cùng các câu.
:::

::: exercise exr:fol-valid-or-not {level=2}
Hãy quyết định mỗi công thức có hằng đúng logic hay không. Hãy cho một chứng minh hoặc một phản mô hình.

1. $\exists x \, (R(x) \wedge S(x)) \to (\exists x \, R(x) \wedge \exists x \, S(x))$
2. $\forall x \, (R(x) \to S(x)) \to (\exists x \, R(x) \to \exists x \, S(x))$
3. $(\forall x \, R(x) \to \forall x \, S(x)) \to \forall x \, (R(x) \to S(x))$
4. $\neg \exists y \, \forall x \, (R(x, y) \leftrightarrow \neg R(x, x))$
5. $\forall x \, (x = c) \to \forall x \, \forall y \, (x = y)$
6. $\exists x \, \exists y \, \neg (x = y)$
:::

::: exercise exr:fol-count-models {level=2 compute=true}
Hãy dùng hàm `CountModels` của examples/F2/fol, hoặc một chương trình của chính bạn, để đếm các mô hình có miền $\{0, 1, \dots, n - 1\}$, với $n = 1, 2, 3, 4$, của:

1. các tiên đề của một thứ tự bộ phận trong ngôn ngữ $\{<\}$, với $<$ được đọc là $\leq$: tính phản xạ, tính phản đối xứng và tính bắc cầu;
2. các tiên đề của một quan hệ tương đương.

Hãy giải thích các số đếm cho các quan hệ tương đương bằng F1, Chương 6. Chương trình của bạn chạy mất bao lâu với $n = 4$, và vì sao $n = 5$ lại lâu hơn nhiều?
:::

::: exercise exr:fol-simultaneous-substitution {level=3}
*Phép thế đồng thời* $\varphi[t_1/x_1, \dots, t_n/x_n]$, với các biến phân biệt $x_1, \dots, x_n$, thay mỗi lần xuất hiện tự do của mỗi $x_i$ bởi $t_i$ trong một bước.

1. Hãy định nghĩa nó bằng đệ quy theo hạng thức và công thức, như trong @def:fol-term-substitution.
2. Hãy chỉ ra rằng $R(x, y)[y/x, x/y] = R(y, x)$, trong khi $(R(x, y)[y/x])[x/y] = R(x, x)$. Vậy phép thế đồng thời không phải là phép thế làm lần lượt từng biến một.
3. Hãy định nghĩa “thế được” cho phép thế đồng thời, và chứng minh: nếu mỗi $t_i$ thế được cho $x_i$ trong $\varphi$, thì $\mathfrak{A} \models \varphi[t_1/x_1, \dots, t_n/x_n][s]$ khi và chỉ khi $\mathfrak{A} \models \varphi[s']$, trong đó $s'(x_i) = t_i^{\mathfrak{A}}[s]$ với mỗi $i$ và $s'(y) = s(y)$ với các biến $y$ khác.
:::

::: exercise exr:fol-homomorphism-positive {level=3}
Cho $h \colon A \to B$ là một hàm song ánh thỏa mãn các mệnh đề 1 và 2 của @def:fol-isomorphism, và chỉ một chiều của mệnh đề 3: nếu $(a_1, \dots, a_n) \in R^{\mathfrak{A}}$, thì $(h(a_1), \dots, h(a_n)) \in R^{\mathfrak{B}}$.

1. Cho $\varphi$ được dựng từ các công thức nguyên tử khác $\bot$ chỉ bằng $\wedge$, $\vee$, $\forall$ và $\exists$. Hãy chứng minh rằng $\mathfrak{A} \models \varphi[s]$ kéo theo $\mathfrak{B} \models \varphi[h \circ s]$.
2. Hãy cho một ví dụ về một $h$ như vậy và một công thức có $\neg$ đúng trong $\mathfrak{A}$ và sai trong $\mathfrak{B}$.
3. Chứng minh của phần 1 dùng việc $h$ toàn ánh ở chỗ nào? Nó có dùng việc $h$ đơn ánh không?
:::

::: exercise exr:fol-prenex-forms {level=3}
1. Hãy tìm một dạng tiền tố của $(\forall x \, R(x) \wedge \exists x \, S(x)) \to \exists x \, (R(x) \wedge S(x))$.
2. Hãy tìm một dạng tiền tố của $\neg \forall x \, (R(x) \to \exists y \, S(x, y))$.
3. Hãy tìm một dạng tiền tố của $\exists x \, R(x) \leftrightarrow \exists y \, S(y)$, và đếm các lượng từ trong đó.
4. Hãy chỉ ra bằng một phản mô hình rằng $\forall x \, R(x) \vee \forall x \, S(x)$ không tương đương logic với $\forall x \, (R(x) \vee S(x))$. Bước nào của chứng minh @thm:fol-prenex ngăn được sai lầm này?
:::

::: exercise exr:fol-relations-three {level=3}
Một hoán vị $\pi$ của $\{0, 1, 2\}$ ánh xạ một quan hệ $E$ trên $\{0, 1, 2\}$ tới $\pi(E) = \{(\pi(a), \pi(b)) : (a, b) \in E\}$, và hai quan hệ cho các cấu trúc đẳng cấu cho $\{E\}$ khi có một $\pi$ ánh xạ quan hệ này lên quan hệ kia.

1. Hãy chỉ ra rằng một quan hệ $E$ với $\pi(E) = E$ là một hợp của các quỹ đạo của $\pi$ trên tập các cặp, và đếm các quan hệ với $\pi(E) = E$ cho mỗi hoán vị trong sáu hoán vị.
2. Hãy dùng bổ đề đếm của Burnside, bổ đề nói rằng số lớp là trung bình cộng của sáu số này, để chỉ ra rằng có $104$ lớp đẳng cấu.
3. Hãy làm tương tự cho $\{0, 1\}$, và kiểm tra đáp số $10$ bằng một danh sách các lớp.
:::

::: exercise exr:fol-universal-substructure {level=3}
Một câu *phổ dụng* là một câu $\forall x_1 \cdots \forall x_n \, \theta$ với $\theta$ không có lượng từ, và một câu *tồn tại* là $\exists x_1 \cdots \exists x_n \, \theta$.

1. Hãy chứng minh: nếu $\mathfrak{A} \subseteq \mathfrak{B}$ và một câu phổ dụng đúng trong $\mathfrak{B}$, thì nó đúng trong $\mathfrak{A}$.
2. Hãy chứng minh: nếu $\mathfrak{A} \subseteq \mathfrak{B}$ và một câu tồn tại đúng trong $\mathfrak{A}$, thì nó đúng trong $\mathfrak{B}$.
3. Hãy kết luận rằng mỗi tập con khác rỗng của một thứ tự toàn phần chặt, cùng với thứ tự được cắt xuống tập đó, là một thứ tự toàn phần chặt.
4. Hãy chỉ ra rằng câu trù mật $\delta$ không tương đương logic với bất kỳ câu phổ dụng nào.
:::

::: exercise exr:fol-tarski-sequences {level=4 source=tarski1971}
Bài tập này viết định nghĩa của sự thỏa mãn bằng dãy thay cho phép gán. Hãy đọc định nghĩa sự thỏa mãn trong bài báo nguồn, và so sánh nó với @def:fol-satisfaction. Cho $\mathfrak{A}$ là một cấu trúc, và cho một *dãy* là một hàm $\mathbb{N} \to A$, sao cho dãy $(a_0, a_1, a_2, \dots)$ gán $a_i$ cho biến $v_i$.

1. Hãy chỉ ra rằng $s \mapsto (s(v_0), s(v_1), \dots)$ là một song ánh từ các phép gán lên các dãy.
2. Hãy viết các mệnh đề 6 và 7 của @def:fol-satisfaction cho dãy: một dãy thỏa mãn $\forall v_i \, \varphi$ khi mỗi dãy khác nó nhiều nhất tại vị trí $i$ đều thỏa mãn $\varphi$.
3. Hãy chỉ ra rằng một câu được thỏa mãn bởi mọi dãy hoặc không bởi dãy nào.
4. Hãy giải thích vì sao chân lý không thể định nghĩa bằng một phép đệ quy chỉ trên các câu: mệnh đề nào sẽ cần đến chân lý của một công thức không phải là câu?
:::

::: exercise exr:fol-many-sorted {level=4 source=enderton2001}
Một ngôn ngữ *nhiều loại* có một tập các loại, các biến của mỗi loại, và các ký hiệu mà đối số và giá trị có các loại cho trước. Một cấu trúc có một miền khác rỗng $A_i$ cho mỗi loại $i$, và một lượng từ trên một biến loại $i$ chạy trên $A_i$. Chẳng hạn, một không gian vectơ trên một trường là một cấu trúc có hai loại, vô hướng và vectơ.

1. Hãy biến một ngôn ngữ nhiều loại $\mathcal{L}$ thành một ngôn ngữ một loại $\mathcal{L}^*$, bằng một ký hiệu quan hệ một ngôi mới $S_i$ cho mỗi loại $i$. Hãy dịch mỗi công thức $\varphi$ của $\mathcal{L}$ thành một công thức $\varphi^*$ của $\mathcal{L}^*$, bằng cách thay $\forall x \, \psi$, với $x$ thuộc loại $i$, bởi $\forall x \, (S_i(x) \to \psi^*)$, và $\exists x \, \psi$ bởi $\exists x \, (S_i(x) \wedge \psi^*)$.
2. Hãy biến một cấu trúc nhiều loại $\mathfrak{A}$ thành một $\mathcal{L}^*$-cấu trúc $\mathfrak{A}^*$ có miền là hợp của các $A_i$, giả sử các $A_i$ rời nhau. Hãy cho biết cách diễn giải một ký hiệu hàm bên ngoài các loại của nó.
3. Hãy chứng minh rằng $\mathfrak{A} \models \sigma$ khi và chỉ khi $\mathfrak{A}^* \models \sigma^*$, với mỗi câu $\sigma$ của $\mathcal{L}$.
4. Hãy viết một tập câu của $\mathcal{L}^*$ mà các mô hình của nó, sai khác lựa chọn ở phần 2, chính là các cấu trúc $\mathfrak{A}^*$.
:::
