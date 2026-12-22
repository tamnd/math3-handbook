---
title: Lời giải
source: content/F3-set-theory/01-paradoxes-axioms/solutions.md
source_hash: "c7ec2dfe"
translator: agent
reviewed_by: ""
---

## Đáp án phần tự kiểm tra

::: answer chk:zfc-russell
1. Cả ba. Số $1$ không là phần tử của chính nó, $\{1\} \notin \{1\}$ vì $\{1\} \ne 1$, và $\{\{1\}\} \notin \{\{1\}\}$ vì $\{\{1\}\} \ne \{1\}$. Vậy tập đó chính là $A$. Nó không phải là một phần tử của $A$: nó có ba phần tử, còn $\{1\}$ và $\{\{1\}\}$ có một.
2. Người thợ cạo đóng vai trò của $r$, và “$y$ cạo râu cho $x$” đóng vai trò của $x \in y$.
3. Ánh xạ gửi mỗi $x$ tới $x$, nên tập đường chéo $\{x \in U : x \notin f(x)\}$ là $\{x \in U : x \notin x\}$. Mỗi tập đều thuộc $U$, nên đây là $\{x : x \notin x\} = R$.
:::

::: answer chk:zfc-language
1. $\neg \exists z \, (z \in x \wedge z \in y)$.
2. $\exists y \, \bigl( y \in x \wedge \forall z \, (z \in x \to z = y) \bigr)$.
3. Nó là một lớp, vì $x \in x$ là một công thức với một biến tự do. Theo tiên đề chính quy không tập nào thỏa $x \in x$ (@thm:zfc-no-self-member), nên lớp này không có phần tử nào, và nó là tập $\emptyset$.
:::

::: answer chk:zfc-separation
1. Với mỗi $z$: $z \in \{a, a\}$ khi và chỉ khi $z = a$ hoặc $z = a$, khi và chỉ khi $z = a$, khi và chỉ khi $z \in \{a\}$. Theo tiên đề ngoại diên hai tập bằng nhau.
2. $A \setminus (A \setminus B) = \{x \in A : x \notin A \setminus B\}$. Với $x \in A$, điều kiện $x \notin A \setminus B$ nói rằng $x \notin A$ hoặc $x \in B$, ở đây có nghĩa là $x \in B$. Vậy tập đó là $\{x \in A : x \in B\} = A \cap B$.
3. $\bigcap \mathcal{F} = \{3\}$.
:::

::: answer chk:zfc-pairing-union
1. $\bigcup \{\{\emptyset\}, \{\emptyset, \{\emptyset\}\}\} = \{\emptyset, \{\emptyset\}\}$, và $\bigcup \bigcup \{\{\{\emptyset\}\}\} = \bigcup \{\{\emptyset\}\} = \{\emptyset\}$.
2. Nếu $x \in \bigcup \mathcal{P}(A)$, thì $x \in B$ với một $B \subseteq A$ nào đó, nên $x \in A$. Nếu $x \in A$, thì $x \in A$ và $A \in \mathcal{P}(A)$, nên $x \in \bigcup \mathcal{P}(A)$.
3. Tiên đề cặp cho $\{a, b\}$ và $\{c\} = \{c, c\}$, tiên đề cặp lần nữa cho $\{\{a, b\}, \{c\}\}$, và tiên đề hợp cho $\{a, b\} \cup \{c\} = \{a, b, c\}$. Tiên đề ngoại diên làm cho kết quả là duy nhất.
:::

::: answer chk:zfc-infinity-replacement
1. $S(S(S(\emptyset))) = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$. Nó có ba phần tử.
2. Không. Nó chứa $\{\emptyset\}$, nhưng không chứa $S(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\}$, chính là bản thân tập đó.
3. $F[\{\emptyset, \{\emptyset\}\}] = \{\{\emptyset\}, \{\{\emptyset\}\}\}$. Tiên đề cặp cho $\{\emptyset\}$ và $\{\{\emptyset\}\}$, và tiên đề cặp lần nữa cho ảnh. Ở đây không cần tiên đề thay thế, vì ảnh của một tập hữu hạn mà bạn liệt kê được đến từ tiên đề cặp và tiên đề hợp.
:::

::: answer chk:zfc-foundation-choice
1. Chỉ có $\emptyset$. Mỗi phần tử trong ba phần tử còn lại chứa $\emptyset$ hoặc $\{\emptyset\}$, và cả hai đều là phần tử của tập.
2. Nếu $\{a, \{a\}\} = a$, thì $a \in \{a, \{a\}\} = a$, điều mà @thm:zfc-no-self-member cấm.
3. Đặt $f(X)$ là phần tử nhỏ nhất của $X$ theo thứ tự của các số tự nhiên. Mỗi tập con khác rỗng của $\omega$ có một phần tử nhỏ nhất (Chương 2), nên $f$ được định nghĩa bởi một công thức, và tiên đề tách trong $\mathcal{P}(\omega) \times \omega$ cho nó dưới dạng một tập.
:::

::: answer chk:zfc-hereditarily-finite
1. $6 = 2^1 + 2^2$, nên $d(6) = \{d(1), d(2)\} = \{\{\emptyset\}, \{\{\emptyset\}\}\}$. $9 = 2^0 + 2^3$, nên $d(9) = \{\emptyset, \{\emptyset, \{\emptyset\}\}\}$. Mã của $\{\{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$ là $2^1 + 2^3 = 10$.
2. $11 = 2^0 + 2^1 + 2^3$, nên các phần tử có mã $0$, $1$ và $3$. Hợp của chúng là $\emptyset \cup \{\emptyset\} \cup \{\emptyset, \{\emptyset\}\} = \{\emptyset, \{\emptyset\}\}$, có mã $3$.
3. Mỗi tập hữu hạn di truyền là hữu hạn, còn $\omega$ là vô hạn (@exr:zfc-successors-differ).
:::

::: answer chk:zfc-lean
1. `ZFSet.mem_sep`. Đối số `p` của nó chạy trên mọi tính chất có kiểu `ZFSet → Prop`, và Lean có thể lượng từ hóa trên chúng, nên một định lý bao quát mọi công thức.
2. Số kế tiếp $S(n) = n \cup \{n\}$: tập `n` được thêm phần tử `n`.
3. Nó dùng `hU : r ∈ U` và giả thiết của trường hợp `h : r ∉ r`, gộp lại nói rằng `r` thuộc `U` và thỏa $x \notin x$.
:::

## Lời giải các bài tập

::: solution exr:zfc-union-power
1. $\bigcup A = \{\emptyset, \{\emptyset\}\}$, $\bigcup B = \{\emptyset, \{\emptyset\}\}$ và $\bigcup \bigcup B = \{\emptyset\}$. Tiên đề hợp, áp dụng một hoặc hai lần.
2. $A \cap B = \{\{\emptyset\}\}$ và $A \setminus B = \{\emptyset, \{\emptyset, \{\emptyset\}\}\}$, theo tiên đề tách. $A \cup B = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}, \{\{\emptyset\}\}\}$, theo tiên đề cặp và tiên đề hợp.
3. $\mathcal{P}(B) = \{\emptyset, \{\{\emptyset\}\}, \{\{\{\emptyset\}\}\}, B\}$ và $\mathcal{P}(\bigcup B) = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\}$, theo tiên đề tập lũy thừa.
:::

::: solution exr:zfc-which-sets
1. Một tập: nó là $\mathcal{P}(\omega)$, theo tiên đề vô hạn và tiên đề tập lũy thừa.
2. Một lớp thực sự: nó là $\mathbf{V}$ (@thm:zfc-no-universal-set).
3. Một tập, theo tiên đề tách từ $\omega$. Nó bằng $\omega$ dưới tiên đề chính quy.
4. Một lớp thực sự. Nếu nó là một tập $B$, thì với mỗi tập $y$ tập $\{\emptyset, y\}$ sẽ thuộc $B$, nên $y \in \bigcup B$, và $\bigcup B$ sẽ chứa mọi tập.
5. Một tập: nó là $\bigcup \{a, b\} = a \cup b$, theo tiên đề cặp và tiên đề hợp.
:::

::: solution exr:zfc-formulas
1. $\forall z \, (z \in x \to z \in y)$.
2. $\forall w \, (w \in z \leftrightarrow w = x \vee w = y)$.
3. $\forall w \, \bigl( w \in z \leftrightarrow \exists u \, (u \in x \wedge w \in u) \bigr)$.
4. $\forall w \, \bigl( w \in z \leftrightarrow \forall u \, (u \in w \to u \in x) \bigr)$.
:::

::: solution exr:zfc-codes-small
1. $2^1 + 2^2 = 6$, $2^0 + 2^1 + 2^2 = 7$ và $2^3 = 8$.
2. $20 = 2^2 + 2^4$ và $d(4) = \{d(2)\}$, nên $d(20) = \{\{\{\emptyset\}\}, \{\{\{\emptyset\}\}\}\}$. $100 = 2^2 + 2^5 + 2^6$, nên $d(100) = \{\{\{\emptyset\}\}, \{\emptyset, \{\{\emptyset\}\}\}, \{\{\emptyset\}, \{\{\emptyset\}\}\}\}$.
3. Các mã có đúng hai bit 1: $3, 5, 6, 9, 10, 12$.
:::

::: solution exr:zfc-no-universal
1. Nếu $r_A \in A$, thì $r_A \in r_A$ đúng khi $r_A \notin r_A$, theo định nghĩa của $r_A$. Đây là một mâu thuẫn, nên $r_A \notin A$.
2. $r_A \subseteq A$, nên $r_A \in \mathcal{P}(A)$, và $r_A \notin A$ theo phần 1.
3. Nếu $U$ chứa mỗi tập, thì $\mathcal{P}(U) \subseteq U$, điều mà phần 2 cấm.
:::

::: solution exr:zfc-separation-replacement
1. Lấy $a = \{\emptyset\}$ và $\psi(x, y) = (x \ne \emptyset \wedge y = x) \vee (x = \emptyset \wedge y = \{\emptyset\})$. Khi đó $F(\emptyset) = \{\emptyset\}$, $F(\{\emptyset\}) = \{\emptyset\}$ và $F(\{\{\emptyset\}\}) = \{\{\emptyset\}\}$, nên $F[A] = \{\{\emptyset\}, \{\{\emptyset\}\}\}$, chính là $\{x \in A : x \ne \emptyset\}$.
2. Giá trị cho các $x$ không thỏa $\varphi$ rơi vào ảnh. Nếu nó là $\emptyset$ và $\emptyset$ không thỏa $\varphi$, hoặc $\emptyset \notin A$, thì ảnh sẽ chứa một phần tử mà tập được tách ra không có.
3. Cố định $a \in A \setminus B$, và đặt $\psi(x, y) = (x \notin B \wedge y = x) \vee (x \in B \wedge y = a)$. Ảnh của nó trên $A$ là $A \setminus B$.
:::

::: solution exr:zfc-pairing-replacement
1. Tập con duy nhất của $\emptyset$ là $\emptyset$. Các tập con của $\{\emptyset\}$ là $\emptyset$ và $\{\emptyset\}$. Tiên đề ngoại diên chỉ ra rằng các tập được liệt kê có đúng các phần tử này.
2. Đặt $\psi(x, y) = (y = a)$. Trên $\{\emptyset\}$ nó có một giá trị duy nhất $a$, nên ảnh $\{a\}$ là một tập.
3. Ảnh là $\{a\}$: cả hai phần tử của $\{\emptyset, \{\emptyset\}\}$ đều đi tới $a$.
4. Chứng minh cần một tập để bắt đầu. Khi đó tiên đề tách từ một tập $A$ bất kỳ cho $\emptyset = \{x \in A : x \ne x\}$, và tiên đề vô hạn cho một tập $A$ như vậy.
:::

::: solution exr:zfc-no-loops
1. Tập $\{a, b, c\}$ khác rỗng. Phần tử $a$ của nó giao với nó tại $c$, $b$ giao với nó tại $a$, và $c$ giao với nó tại $b$. Vậy nó không có phần tử $\in$-tối tiểu nào, điều mà tiên đề chính quy cấm.
2. Cùng lập luận áp dụng cho $\{a_1, \dots, a_n\}$: mỗi $a_i$ chứa $a_{i-1}$, và $a_1$ chứa $a_n$.
3. Nếu $x = \{x\}$, thì $x \in x$. Nếu $x = \{\{x\}\}$, thì $x \in \{x\} \in x$, một vòng có độ dài 2.
:::

::: solution exr:zfc-intersection
1. $x \in \bigcap \{A, B\}$ khi và chỉ khi $x \in y$ với $y = A$ và với $y = B$, khi và chỉ khi $x \in A \cap B$.
2. Nếu $x \in \bigcap \mathcal{F}$, thì $x \in y$ với mỗi $y \in \mathcal{F}$, đặc biệt với $y = X$. Nếu $\mathcal{F}$ khác rỗng, chọn $X \in \mathcal{F}$; khi đó $\bigcap \mathcal{F} \subseteq X \subseteq \bigcup \mathcal{F}$.
3. Với $\mathcal{F} = \emptyset$ điều kiện $y \in \mathcal{F}$ không bao giờ đúng, nên mỗi $x$ thỏa công thức. Lớp đó là $\mathbf{V}$, không phải là một tập.
:::

::: solution exr:zfc-hf-power-code
1. Theo @thm:zfc-ackermann các bit 1 của $c(y)$ là mã của các phần tử của $y$, và các bit 1 của $n$ là mã của các phần tử của $x$. Vậy $y \subseteq x$ đúng khi mỗi bit 1 của $c(y)$ là một bit 1 của $n$.
2. Các phần tử của $\mathcal{P}(x)$ là các tập con $y$ của $x$, và $c(y)$ chạy qua các mặt nạ con của $n$. Công thức của $c$ cho tổng đó.
3. Các mặt nạ con của $3$ là $0, 1, 2, 3$, nên $c(\mathcal{P}(d(3))) = 1 + 2 + 4 + 8 = 15$, mã của $H_3 = \mathcal{P}(H_2)$. Các mặt nạ con của $5$ là $0, 1, 4, 5$, nên $c(\mathcal{P}(d(5))) = 1 + 2 + 16 + 32 = 51$.
:::

::: solution exr:zfc-rank-codes
1. $d(n)$ là bắc cầu khi mỗi phần tử $d(i)$, với $i$ là một bit 1 của $n$, là một tập con của $d(n)$. Theo @exr:zfc-hf-power-code điều này nghĩa là $i$ là một mặt nạ con của $n$.
2. Với phép thử của phần 1, `i &^ n == 0` với mỗi bit 1 `i` của `n`, các mã là $0, 1, 3, 7, 11, 15, 23, 31, 39, 47, 55, 63$.
3. $H_4$ có 6 tập bắc cầu, với các mã $0, 1, 3, 7, 11, 15$. $H_5$ có 4131 tập bắc cầu.
:::

::: solution exr:zfc-singletons-proper
1. Với mỗi tập $y$, tập $\{y\}$ thuộc $\mathbf{S}$, nên $y \in \bigcup \mathbf{S}$.
2. Một tập chứa mỗi tập không tồn tại (@thm:zfc-no-universal-set), nên $\mathbf{S}$ không phải là một tập.
3. Với $y \ne \emptyset$ tập $\{\emptyset, y\}$ có hai phần tử và chứa $y$, và $\emptyset \in \{\emptyset, \{\emptyset\}\}$. Vậy hợp của lớp này sẽ chứa mỗi tập.
:::

::: solution exr:zfc-successors-differ
1. Với $n = 0$ tập $s_0 = \emptyset$ không có phần tử nào. Giả sử khẳng định đúng với mỗi $k \le n$. Khi đó $s_{n+1} = \{s_0, \dots, s_{n-1}\} \cup \{s_n\} = \{s_0, \dots, s_n\}$. Nó có $n + 1$ phần tử nếu $s_n \ne s_k$ với mỗi $k < n$, và điều này đúng vì $s_k$ có $k$ phần tử còn $s_n$ có $n$.
2. Nếu $m \ne n$, thì $s_m$ và $s_n$ có số phần tử khác nhau.
3. Một tập quy nạp chứa mỗi $s_n$, và các tập này đều khác nhau, nên nó có một tập con song ánh với $\mathbb{N}$.
:::

::: solution exr:zfc-hf-finite
1. Cho $x \in H_n$. Dọc theo một xích $x = y_0 \ni y_1 \ni \dots$, tập $y_k$ thuộc $H_{n-k}$ theo @lem:zfc-stages, nên mỗi $y_k$ thuộc một $H_m$ nào đó và là hữu hạn.
2. Cho $x$ là hữu hạn di truyền theo nghĩa thứ hai, và giả sử $Y = \{y \in T(x) : y \notin \mathrm{HF}\}$ khác rỗng. Theo tiên đề chính quy nó có một phần tử $y$ với $y \cap Y = \emptyset$. Mỗi phần tử của $y$ thuộc $T(x)$ và không thuộc $Y$, nên nó thuộc $\mathrm{HF}$. Tập $y$ là hữu hạn, vì nó nằm trên một xích từ $x$. Vậy $y$ là một tập con hữu hạn của $\mathrm{HF}$, và $y \in \mathrm{HF}$ như trong chứng minh của @thm:zfc-hf-model. Điều này mâu thuẫn với $y \in Y$. Vậy $Y$ rỗng, và $x \in T(x)$ thuộc $\mathrm{HF}$.
3. Tiên đề chính quy cho phần tử $y$. Không có nó, một tập $x$ với $x = \{x\}$ có $T(x) = \{x\}$, và mọi xích từ $x$ đều đi qua các tập hữu hạn, nhưng $x$ không nằm trong $H_n$ nào.
:::

::: solution exr:zfc-hf-arith
1. Các bit 1 của $c(x \cup y)$ là mã của các phần tử của $x$ hoặc của $y$, tức là các bit 1 của $m$ hoặc của $n$. Cùng lập luận với “và” cho phép giao.
2. $\{x, y\}$ có các phần tử với mã $m$ và $n$, nên mã của nó có hai bit 1 này, và một bit khi $m = n$. Hợp $\bigcup x$ là hợp của các phần tử của $x$, nên phần 1 áp dụng cho từng phần tử.
3. $S(x) = x \cup \{x\}$, nên $c(S(x)) = m \mathbin{|} 2^m$. Bit $m$ của $m$ bằng 0, vì $m < 2^m$, nên phép hoặc là một phép cộng. Đây là sự kiện $x \notin x$.
4. $c(S(d(3))) = 3 + 8 = 11$, và $c(\bigcup d(11)) = 0 \mathbin{|} 1 \mathbin{|} 3 = 3$.
:::

::: solution exr:zfc-hf-foundation
1. $n \ge 1$, vì $H_0$ rỗng. Tập $y$ thuộc $H_n = \mathcal{P}(H_{n-1})$, nên $y \subseteq H_{n-1}$. Nếu $z \in y \cap x$, thì $z \in x \cap H_{n-1}$, mâu thuẫn với cách chọn $n$.
2. Chứng minh chỉ dùng các tầng, @lem:zfc-stages và nguyên lý số nhỏ nhất trên $\mathbb{N}$. Nó không dùng tiên đề chính quy cho các tập bên ngoài $\mathrm{HF}$.
3. Nếu $x_0 \in H_n$, thì $x_k \in H_{n-k}$ theo @lem:zfc-stages, nên $x_n \in H_0 = \emptyset$, điều này sai. Vậy mỗi dãy như vậy dừng sau nhiều nhất $n$ bước.
:::

::: solution exr:zfc-fraenkel
1. Bằng quy nạp. $W_0 = \omega$ là bắc cầu, vì mỗi số tự nhiên là tập các số nhỏ hơn nó (Chương 2). Nếu $W_n$ là bắc cầu và $y \in W_{n+1}$, thì $y \in W_n$ hoặc $y \in \mathcal{P}(W_n)$. Trong cả hai trường hợp $y \subseteq W_n \subseteq W_{n+1}$.
2. $\omega \subseteq W_0$, nên $\omega \in W_1$. Cho $a \in W_m$, $b \in W_n$ và $x \in W_n$, với $n \ge m$. Khi đó $\{a, b\} \subseteq W_n$, nên $\{a, b\} \in W_{n+1}$. Mỗi phần tử của $\bigcup x$ thuộc $W_n$ theo phần 1 dùng hai lần, nên $\bigcup x \in W_{n+1}$. Mỗi tập con của $x$ là một tập con của $W_n$, nên nó thuộc $W_{n+1}$. Khi đó $\mathcal{P}(x) \subseteq W_{n+1}$, và $\mathcal{P}(x) \in W_{n+2}$.
3. $\omega \notin \omega$. Giả sử $\mathcal{P}^n(\omega) \notin W_n$, và $\mathcal{P}^{n+1}(\omega) \in W_{n+1}$. Trong cả hai trường hợp của định nghĩa, $\mathcal{P}^{n+1}(\omega) \subseteq W_n$ theo phần 1. Khi đó $\mathcal{P}^n(\omega) \in W_n$, một mâu thuẫn.
4. Nếu tập đó thuộc $W_n$, nó sẽ là một tập con của $W_n$ theo phần 1, và $\mathcal{P}^n(\omega) \in W_n$ sẽ mâu thuẫn với phần 3. Vì mỗi $\mathcal{P}^n(\omega)$ đều thuộc $\mathbf{M}$, ảnh của $\omega$ qua $n \mapsto \mathcal{P}^n(\omega)$ vắng mặt trong $\mathbf{M}$.
:::

::: solution exr:zfc-mirimanoff
1. Một xích từ một phần tử $y$ của $x$ kéo dài thành xích $x \ni y \ni \dots$, nên nó hữu hạn. Một xích $x \ni x_1 \ni \dots$ từ một tập mà các phần tử của nó đều thông thường tiếp tục thành một xích từ $x_1$, xích này hữu hạn.
2. Các phần tử của $\Omega$ là thông thường, nên $\Omega$ là thông thường theo phần 1, và $\Omega \in \Omega$. Khi đó $\Omega \ni \Omega \ni \Omega \ni \dots$ là một xích vô hạn, nên $\Omega$ không thông thường. Đây là một mâu thuẫn.
3. Một xích vô hạn $x_0 \ni x_1 \ni \dots$ cho tập $\{x_0, x_1, \dots\}$, theo tiên đề thay thế trên $\omega$, và nó không có phần tử $\in$-tối tiểu nào. Vậy dưới tiên đề chính quy mỗi tập đều thông thường, và @thm:zfc-no-universal-set có thêm một chứng minh từ phần 2.
:::
