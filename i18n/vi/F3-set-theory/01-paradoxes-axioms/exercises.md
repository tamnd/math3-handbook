---
title: Bài tập
source: content/F3-set-theory/01-paradoxes-axioms/exercises.md
source_hash: "aac1b5a3"
translator: agent
reviewed_by: ""
---

::: exercise exr:zfc-union-power {level=1}
Cho $A = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$ và $B = \{\{\emptyset\}, \{\{\emptyset\}\}\}$. Hãy tính mỗi tập, và nêu tên các tiên đề làm cho nó là một tập.

1. $\bigcup A$, $\bigcup B$ và $\bigcup \bigcup B$.
2. $A \cap B$, $A \cup B$ và $A \setminus B$.
3. $\mathcal{P}(B)$ và $\mathcal{P}(\bigcup B)$.
:::

::: exercise exr:zfc-which-sets {level=1}
Những lớp nào sau đây là tập? Với mỗi tập, hãy nêu tên các tiên đề cho nó. Với mỗi lớp thực sự, hãy nêu một lý do, bằng @thm:zfc-no-universal-set hoặc lập luận trong chứng minh của nó.

1. $\{x : x \subseteq \omega\}$.
2. $\{x : x = x\}$.
3. $\{x \in \omega : x \notin x\}$.
4. $\{x : \emptyset \in x\}$.
5. $\{x : x \in a \text{ or } x \in b\}$, với các tập $a$ và $b$.
:::

::: exercise exr:zfc-formulas {level=1}
Hãy viết mỗi phát biểu dưới dạng một công thức chỉ dùng $\in$ và $=$, như trong @ex:zfc-abbreviations.

1. $x \subseteq y$.
2. $z = \{x, y\}$.
3. $z = \bigcup x$.
4. $z = \mathcal{P}(x)$.
:::

::: exercise exr:zfc-codes-small {level=1}
Dùng @thm:zfc-ackermann.

1. Hãy tìm mã của $\{\{\emptyset\}, \{\{\emptyset\}\}\}$, của $\{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$ và của $\{\{\emptyset, \{\emptyset\}\}\}$.
2. Hãy viết $d(20)$ và $d(100)$ dưới dạng tập, chỉ với $\emptyset$ và dấu ngoặc nhọn.
3. Những tập nào trong các tập $d(0), \dots, d(15)$ có đúng hai phần tử?
:::

::: exercise exr:zfc-no-universal {level=2}
Cho $A$ là một tập, và đặt $r_A = \{x \in A : x \notin x\}$.

1. Chỉ ra rằng $r_A \notin A$, bằng lập luận của nghịch lý Russell.
2. Suy ra rằng $\mathcal{P}(A) \not\subseteq A$ với mỗi tập $A$, không dùng định lý Cantor.
3. Suy ra lại @thm:zfc-no-universal-set từ phần 2.
:::

::: exercise exr:zfc-separation-replacement {level=2}
Bài tập này xem xét chứng minh của @prop:zfc-replacement-separation.

1. Cho $A = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$ và $\varphi(x) = (x \ne \emptyset)$. Hãy chọn $a$, viết công thức $\psi(x, y)$ của chứng minh, và tính $F(x)$ với mỗi $x \in A$ và ảnh $F[A]$.
2. Chứng minh chọn một giá trị $a$ thỏa $\varphi$. Vì sao nó không thể dùng cùng một tập cố định, như $\emptyset$, cho mỗi công thức $\varphi$?
3. Dùng cùng phương pháp để chỉ ra rằng $A \setminus B$ là một tập khi $A \setminus B \ne \emptyset$, với tiên đề thay thế thay cho tiên đề tách.
:::

::: exercise exr:zfc-pairing-replacement {level=2}
Bài tập này đi theo @prop:zfc-pairing-from-replacement.

1. Chỉ ra rằng $\mathcal{P}(\emptyset) = \{\emptyset\}$ và $\mathcal{P}(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\}$, bằng tiên đề ngoại diên.
2. Dùng tiên đề thay thế trên $\{\emptyset\}$ để chỉ ra rằng $\{a\}$ là một tập với mỗi tập $a$, không dùng tiên đề cặp.
3. Trong chứng minh của mệnh đề, ảnh là gì khi $a = b$?
4. Tiên đề nào cho sự tồn tại của $\emptyset$ trong chứng minh này? Bạn có thể nêu tên một tiên đề thứ hai cũng làm được việc đó không?
:::

::: exercise exr:zfc-no-loops {level=2}
Dùng tiên đề chính quy.

1. Chỉ ra rằng không có các tập $a, b, c$ nào với $a \in b$, $b \in c$ và $c \in a$.
2. Chỉ ra rằng không có các tập $a_1, \dots, a_n$ nào với $a_1 \in a_2 \in \dots \in a_n \in a_1$, với mỗi $n \ge 1$.
3. Chỉ ra rằng $x \ne \{x\}$ và $x \ne \{\{x\}\}$ với mỗi tập $x$.
:::

::: exercise exr:zfc-intersection {level=2}
Bài tập này đi theo @prop:zfc-intersection-set.

1. Chỉ ra rằng $\bigcap \{A, B\} = A \cap B$.
2. Chỉ ra rằng $\bigcap \mathcal{F} \subseteq X$ với mỗi $X \in \mathcal{F}$, và rằng $\bigcap \mathcal{F} \subseteq \bigcup \mathcal{F}$ với mỗi $\mathcal{F}$ khác rỗng.
3. Công thức định nghĩa của $\bigcap \mathcal{F}$ là $\forall y \, (y \in \mathcal{F} \to x \in y)$. Nó định nghĩa lớp nào khi $\mathcal{F} = \emptyset$? Lớp này có phải là một tập không?
:::

::: exercise exr:zfc-hf-power-code {level=2}
Cho $x \in \mathrm{HF}$ có mã $n = c(x)$. Gọi $m$ là một *mặt nạ con* của $n$ nếu mỗi bit 1 của $m$ là một bit 1 của $n$.

1. Chỉ ra rằng $y \subseteq x$ đúng khi $c(y)$ là một mặt nạ con của $n$.
2. Suy ra rằng $c(\mathcal{P}(x)) = \sum 2^m$, trong đó tổng lấy trên các mặt nạ con $m$ của $n$.
3. Hãy tính mã của $\mathcal{P}(d(3))$ và $\mathcal{P}(d(5))$, và đối chiếu mã thứ nhất với @ex:zfc-codes.
:::

::: exercise exr:zfc-rank-codes {level=2 compute=true}
Các tập của $H_5$ có mã từ $0$ tới $65535$, theo @thm:zfc-ackermann. Chương 10 chỉ ra rằng chúng là các tập có hạng nhiều nhất là 4. Một tập $x$ là *bắc cầu* nếu mỗi phần tử của $x$ là một tập con của $x$.

1. Chỉ ra rằng $d(n)$ là bắc cầu đúng khi, với mỗi bit 1 $i$ của $n$, mỗi bit 1 của $i$ là một bit 1 của $n$.
2. Với gói `examples/F3/hfset`, hoặc với chương trình của riêng bạn, hãy liệt kê các mã nhỏ hơn 64 của các tập bắc cầu.
3. Hãy đếm các tập bắc cầu trong $H_4$ và trong $H_5$.
:::

::: exercise exr:zfc-singletons-proper {level=3}
Cho $\mathbf{S} = \{x : \exists y \; x = \{y\}\}$ là lớp của mọi tập đơn tử.

1. Chỉ ra rằng nếu $\mathbf{S}$ là một tập, thì $\bigcup \mathbf{S}$ sẽ là một tập chứa mỗi tập.
2. Suy ra rằng $\mathbf{S}$ là một lớp thực sự.
3. Chỉ ra theo cùng cách rằng lớp của mọi tập có đúng hai phần tử là lớp thực sự.
:::

::: exercise exr:zfc-successors-differ {level=3}
Đặt $s_0 = \emptyset$ và $s_{n+1} = S(s_n) = s_n \cup \{s_n\}$. Không dùng tiên đề chính quy.

1. Chỉ ra bằng quy nạp mạnh theo $n$ rằng $s_n = \{s_0, \dots, s_{n-1}\}$ và rằng $s_n$ có đúng $n$ phần tử.
2. Suy ra rằng $s_m \ne s_n$ khi $m \ne n$.
3. Suy ra rằng mỗi tập quy nạp là vô hạn.
:::

::: exercise exr:zfc-hf-finite {level=3}
Gọi một tập $x$ là *hữu hạn di truyền theo nghĩa thứ hai* nếu mỗi tập $y$ trên một xích hữu hạn $x = y_0 \ni y_1 \ni \dots \ni y_k = y$ là hữu hạn. Bạn có thể dùng một sự kiện từ Chương 2: các tập trên các xích như vậy tạo thành một tập $T(x)$, và $T(x)$ chứa mỗi phần tử của mỗi phần tử của nó.

1. Chỉ ra rằng mỗi $x \in \mathrm{HF}$ là hữu hạn di truyền theo nghĩa thứ hai.
2. Dùng tiên đề chính quy trên tập $\{y \in T(x) : y \notin \mathrm{HF}\}$ để chứng minh chiều đảo.
3. Phần 2 dùng tiên đề chính quy ở đâu? Bạn có thấy một tập, trong một lý thuyết không có tiên đề chính quy, mà với nó chiều đảo sai không?
:::

::: exercise exr:zfc-hf-arith {level=3}
Cho $x, y \in \mathrm{HF}$ với các mã $m = c(x)$ và $n = c(y)$. Viết $\mathbin{|}$, $\mathbin{\&}$ cho phép hoặc theo bit và phép và theo bit.

1. Chỉ ra rằng $c(x \cup y) = m \mathbin{|} n$ và $c(x \cap y) = m \mathbin{\&} n$.
2. Chỉ ra rằng $c(\{x, y\}) = 2^m \mathbin{|} 2^n$, và rằng $c(\bigcup x)$ là phép hoặc theo bit của các mã của các phần tử của $x$.
3. Chỉ ra rằng $c(S(x)) = m + 2^m$. Điều này dùng sự kiện nào về $x$?
4. Hãy tính mã của $S(d(3))$ và của $\bigcup d(11)$.
:::

::: exercise exr:zfc-hf-foundation {level=3}
Bài tập này đưa ra một chứng minh thứ hai rằng tiên đề chính quy đúng trong $\mathrm{HF}$, với các tầng $H_n$ thay cho các mã.

1. Cho $x \in \mathrm{HF}$ khác rỗng, và cho $n$ là số nhỏ nhất với $x \cap H_n \ne \emptyset$. Lấy $y \in x \cap H_n$. Chỉ ra rằng $y \cap x = \emptyset$.
2. Chỉ ra rằng chứng minh không dùng tiên đề chính quy cho mọi tập. Vậy $\mathrm{HF}$ thỏa tiên đề chính quy ngay cả trong một lý thuyết mà trong đó một tập nào đó là phần tử của chính nó.
3. Chỉ ra rằng không có dãy vô hạn $x_0 \ni x_1 \ni x_2 \ni \dots$ nào với $x_0 \in \mathrm{HF}$.
:::

::: exercise exr:zfc-fraenkel {level=4 source=fraenkel1922}
Năm 1922 Fraenkel nhận xét rằng các tiên đề năm 1908 của Zermelo cho mỗi tập $\omega, \mathcal{P}(\omega), \mathcal{P}(\mathcal{P}(\omega)), \dots$ nhưng không cho tập nào chứa tất cả chúng. Đặt $W_0 = \omega$, $W_{n+1} = W_n \cup \mathcal{P}(W_n)$, và cho $\mathbf{M}$ là lớp các tập nằm trong một $W_n$ nào đó. Làm việc trong ZFC.

1. Chỉ ra rằng mỗi $W_n$ là bắc cầu: mỗi phần tử của $W_n$ là một tập con của $W_n$.
2. Chỉ ra rằng $\mathbf{M}$ chứa $\omega$, và rằng nó chứa $\{a, b\}$, $\bigcup x$, $\mathcal{P}(x)$ và mỗi tập con của $x$ khi nó chứa $a$, $b$ và $x$. Vậy tiên đề tách, tiên đề cặp, tiên đề hợp, tiên đề tập lũy thừa và tiên đề vô hạn đúng trong $\mathbf{M}$. Tiên đề ngoại diên, tiên đề chính quy và tiên đề chọn cũng đúng ở đó, và bạn có thể thừa nhận điều này.
3. Chỉ ra bằng quy nạp rằng $\mathcal{P}^n(\omega) \notin W_n$.
4. Suy ra rằng tập $\{\mathcal{P}^n(\omega) : n \in \omega\}$ không thuộc $\mathbf{M}$, nên tiên đề thay thế không đúng trong $\mathbf{M}$.
:::

::: exercise exr:zfc-mirimanoff {level=4 source=mirimanoff1917}
Mirimanoff gọi một tập là *thông thường* nếu mỗi xích giảm $x = x_0 \ni x_1 \ni x_2 \ni \dots$ là hữu hạn, và *bất thường* nếu một xích như vậy là vô hạn.

1. Chỉ ra rằng mỗi phần tử của một tập thông thường là thông thường, và rằng một tập mà mọi phần tử của nó đều thông thường là thông thường.
2. Giả sử các tập thông thường tạo thành một tập $\Omega$. Chỉ ra rằng $\Omega$ là thông thường, và suy ra một mâu thuẫn từ $\Omega \in \Omega$. Đây là nghịch lý Mirimanoff.
3. Chỉ ra rằng dưới tiên đề chính quy mỗi tập đều thông thường, nên $\Omega$ sẽ là lớp $\mathbf{V}$. Khi đó phần 2 chứng minh lại định lý nào của chương này?
:::
