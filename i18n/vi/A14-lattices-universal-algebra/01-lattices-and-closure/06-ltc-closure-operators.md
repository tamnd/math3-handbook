---
title: "Toán tử bao đóng"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/06-ltc-closure-operators.md
source_hash: "84bb01e7"
translator: agent
reviewed_by: ""
---

Mỗi họ ở @sec:ltc-opening đi kèm một quy tắc tạo ra một thành viên của họ từ một tập con bất kỳ. Một tập phần tử của một nhóm sinh ra một nhóm con, một tập vectơ sinh ra một không gian con, và một tập điểm của một không gian có một bao đóng. Mục này chỉ ra rằng các quy tắc như vậy và các họ tập đóng của chúng là hai cách nhìn một đối tượng, và rằng các tập đóng luôn lập thành một dàn đầy đủ.

## Toán tử bao đóng và hệ tập đóng

::: definition def:ltc-closure-operator (Toán tử bao đóng) {lean="none: Mathlib has the structure ClosureOperator at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Cho $X$ là một tập. Một **toán tử bao đóng** trên $X$ là một ánh xạ $C : \mathcal{P}(X) \to \mathcal{P}(X)$ sao cho với mọi $A, B \subseteq X$:

1. $A \subseteq C(A)$;
2. nếu $A \subseteq B$, thì $C(A) \subseteq C(B)$;
3. $C(C(A)) = C(A)$.

Một tập $A$ là *đóng* đối với $C$ khi $C(A) = A$.
:::

Ba điều kiện nói rằng $C$ có tính mở rộng (extensive), bảo toàn thứ tự và lũy đẳng. Theo điều kiện thứ ba, mỗi tập $C(A)$ là đóng. Vậy các tập đóng chính là các tập có dạng $C(A)$.

::: definition def:ltc-closure-system (Hệ tập đóng) {lean="none: planned for Math3/A14/Ch01Lattices.lean, which is not written yet"}
Cho $X$ là một tập. Một *hệ tập đóng* trên $X$ là một họ $\mathcal{C}$ các tập con của $X$ sao cho giao của mỗi họ con của $\mathcal{C}$ thuộc $\mathcal{C}$. Giao của họ con rỗng là $X$, nên $X \in \mathcal{C}$.
:::

::: theorem thm:ltc-closure-correspondence (Toán tử bao đóng và hệ tập đóng) {lean="none: Mathlib has ClosureOperator.ofCompletePred at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Cho $X$ là một tập.

1. Với mỗi toán tử bao đóng $C$ trên $X$, họ $\mathcal{C}_C$ các tập đóng của $C$ là một hệ tập đóng.
2. Với mỗi hệ tập đóng $\mathcal{C}$ trên $X$, ánh xạ $C_{\mathcal{C}}(A) = \bigcap \{Z \in \mathcal{C} : A \subseteq Z\}$ là một toán tử bao đóng.
3. Hai cách xây dựng là ngược của nhau.
4. Các tập đóng của một toán tử bao đóng $C$, sắp thứ tự theo quan hệ bao hàm, lập thành một dàn đầy đủ. Trong dàn đó, $\bigwedge \mathcal{S} = \bigcap \mathcal{S}$ và $\bigvee \mathcal{S} = C(\bigcup \mathcal{S})$ với mỗi họ $\mathcal{S}$ các tập đóng.
:::

::: proof
*Phần 1.* Cho $\mathcal{S}$ là một họ các tập đóng, và cho $D = \bigcap \mathcal{S}$, với $D = X$ khi $\mathcal{S}$ rỗng. Với mỗi $Z \in \mathcal{S}$, ta có $D \subseteq Z$, nên $C(D) \subseteq C(Z) = Z$. Vậy $C(D) \subseteq D$, và $D \subseteq C(D)$ theo điều kiện 1. Vậy $D$ là đóng. Với họ rỗng, $X \subseteq C(X) \subseteq X$.

*Phần 2.* Tập $A$ nằm trong mỗi $Z$ của phép giao, nên $A \subseteq C_{\mathcal{C}}(A)$. Nếu $A \subseteq B$, thì mỗi $Z \in \mathcal{C}$ chứa $B$ cũng chứa $A$. Vậy phép giao cho $A$ chạy trên nhiều tập hơn, và $C_{\mathcal{C}}(A) \subseteq C_{\mathcal{C}}(B)$. Tập $C_{\mathcal{C}}(A)$ thuộc $\mathcal{C}$, vì $\mathcal{C}$ đóng đối với phép giao. Vậy $C_{\mathcal{C}}(A)$ là thành viên nhỏ nhất của $\mathcal{C}$ chứa $A$. Thành viên nhỏ nhất chứa $C_{\mathcal{C}}(A)$ là chính $C_{\mathcal{C}}(A)$, nên $C_{\mathcal{C}}(C_{\mathcal{C}}(A)) = C_{\mathcal{C}}(A)$.

*Phần 3.* Bắt đầu với một toán tử bao đóng $C$, và cho $C'$ là toán tử của phần 2 cho $\mathcal{C}_C$. Khi đó $C'(A)$ là giao của các tập đóng chứa $A$. Tập $C(A)$ là một trong các tập đó, nên $C'(A) \subseteq C(A)$. Nếu $Z$ đóng và $A \subseteq Z$, thì $C(A) \subseteq C(Z) = Z$. Vậy $C(A) \subseteq C'(A)$, và $C' = C$.

Bây giờ bắt đầu với một hệ tập đóng $\mathcal{C}$. Nếu $Z \in \mathcal{C}$, thì $Z$ là thành viên nhỏ nhất của $\mathcal{C}$ chứa $Z$, nên $C_{\mathcal{C}}(Z) = Z$, và $Z$ là đóng. Nếu $C_{\mathcal{C}}(A) = A$, thì $A$ là một giao các thành viên của $\mathcal{C}$, nên $A \in \mathcal{C}$. Vậy các tập đóng của $C_{\mathcal{C}}$ là các thành viên của $\mathcal{C}$.

*Phần 4.* Theo phần 1, $\bigcap \mathcal{S}$ là đóng. Tập này nằm trong mỗi thành viên của $\mathcal{S}$, và mỗi tập đóng nằm trong mọi thành viên của $\mathcal{S}$ thì nằm trong $\bigcap \mathcal{S}$. Vậy nó là cận dưới lớn nhất của $\mathcal{S}$. Theo dạng đối ngẫu của @prop:ltc-all-joins, các tập đóng lập thành một dàn đầy đủ. Tập $C(\bigcup \mathcal{S})$ là đóng, và nó chứa mỗi thành viên của $\mathcal{S}$. Nếu một tập đóng $Z$ chứa mỗi thành viên của $\mathcal{S}$, thì $\bigcup \mathcal{S} \subseteq Z$, nên $C(\bigcup \mathcal{S}) \subseteq C(Z) = Z$. Vậy $C(\bigcup \mathcal{S})$ là cận trên nhỏ nhất.
:::

Burris và Sankappanavar chứng minh các phần 1 và 4 trong Định lý I.5.2 và để phần 3 làm bài tập [@burrissankappanavar1981, Theorem I.5.2 and Exercise I.5.5].

## Ví dụ

::: example ex:ltc-closure-examples (Bốn toán tử bao đóng)
1. *Nhóm con.* Cho $G$ là một nhóm, và cho $C(A) = \langle A \rangle$ là nhóm con sinh bởi $A \subseteq G$ (@def:cos-generated). Đó là nhóm con nhỏ nhất chứa $A$, nên $C$ là toán tử bao đóng của hệ tập đóng gồm các nhóm con. Ở đây $C(\varnothing) = \{e\}$ không rỗng, và $C(A \cup B)$ nói chung lớn hơn $C(A) \cup C(B)$.
2. *Bao lồi.* Một tập $A \subseteq \mathbb{R}^n$ là lồi khi nó chứa đoạn thẳng nối hai điểm bất kỳ của nó. Một giao của các tập lồi là lồi, nên các tập lồi lập thành một hệ tập đóng. Toán tử bao đóng của hệ này biến $A$ thành bao lồi của nó, tập lồi nhỏ nhất chứa $A$. Bao lồi của hai điểm là một đoạn thẳng, nên nó không phải là hợp của các bao lồi của hai điểm đó.
3. *Bao đóng tôpô.* Trong một không gian tôpô, các tập đóng lập thành một hệ tập đóng, và toán tử bao đóng của hệ này là $A \mapsto \overline{A}$ (@def:tsp-closure). Toán tử này có thêm hai tính chất: $\overline{\varnothing} = \varnothing$ và $\overline{A \cup B} = \overline{A} \cup \overline{B}$. G1 gọi một toán tử có mọi tính chất này là một [[kuratowski-closure-operator|toán tử bao đóng Kuratowski]], và G1 chứng minh rằng các toán tử như vậy cũng chính là các tôpô (@thm:tsp-closure-axioms). Hai ví dụ đầu cho thấy một toán tử bao đóng không nhất thiết có hai tính chất thêm này. Vậy bao đóng của G1 là một toán tử bao đóng trong số nhiều toán tử bao đóng.
4. *Bao đóng suy diễn.* Trong F2, một tập câu $\Sigma$ có tập $\operatorname{Cn}(\Sigma)$ các hệ quả của nó, tức là các câu đúng trong mỗi mô hình của $\Sigma$. Mỗi câu của $\Sigma$ đúng trong mỗi mô hình của $\Sigma$, nên $\Sigma \subseteq \operatorname{Cn}(\Sigma)$. Nếu $\Sigma \subseteq \Sigma'$, thì mỗi mô hình của $\Sigma'$ là một mô hình của $\Sigma$, nên $\operatorname{Cn}(\Sigma) \subseteq \operatorname{Cn}(\Sigma')$. Một mô hình của $\Sigma$ là một mô hình của $\operatorname{Cn}(\Sigma)$, nên $\operatorname{Cn}(\operatorname{Cn}(\Sigma)) = \operatorname{Cn}(\Sigma)$. Vậy $\operatorname{Cn}$ là một toán tử bao đóng, và các tập đóng của nó là các [[deductively-closed-theory|lý thuyết đóng suy diễn]] (@def:dfn-theory).
:::

## Một toán tử bao đóng trên ba điểm

::: example ex:ltc-three-points (Một hệ tập đóng có năm thành viên)
Cho $X = \{1, 2, 3\}$, và cho $\mathcal{C} = \{\varnothing, \{1\}, \{2\}, \{3\}, X\}$. Giao của hai thành viên khác nhau là $\varnothing$ hoặc một trong hai thành viên đó, nên $\mathcal{C}$ là một hệ tập đóng. Toán tử bao đóng của nó giữ cố định $\varnothing$, ba điểm và $X$, và nó biến mỗi tập có hai điểm thành $X$. @fig:ltc-closure cho thấy toán tử này và dàn các tập đóng. Trong dàn này, $\{1\} \vee \{2\} = C(\{1, 2\}) = X$, còn hợp là $\{1, 2\}$. Dàn có năm phần tử: một phần tử nhỏ nhất, một phần tử lớn nhất, và ba phần tử ở giữa đôi một không so sánh được. Chương 2 gọi dàn này là $M_3$.
:::

::: figure fig:ltc-closure {fig=a14-ltc-closure width=0.85}
Bên trái: tám tập con của $\{1, 2, 3\}$, sắp thứ tự theo quan hệ bao hàm. Các tập đóng của hệ tập đóng $\{\varnothing, \{1\}, \{2\}, \{3\}, X\}$ được đánh dấu, và một mũi tên đi từ mỗi tập có hai điểm tới bao đóng $X$ của nó. Bên phải: năm tập đóng, sắp thứ tự theo quan hệ bao hàm. Hội của $\{1\}$ và $\{2\}$ là $X$, không phải $\{1, 2\}$.
:::

Có bao nhiêu hệ tập đóng trên một tập nhỏ? Trên một tập có hai điểm, $X = \{1, 2\}$, một hệ tập đóng chứa $X$ và một số tập trong các tập $\varnothing$, $\{1\}$, $\{2\}$. Nếu hệ chứa $\{1\}$ và $\{2\}$, thì nó phải chứa $\{1\} \cap \{2\} = \varnothing$. Còn lại bảy họ:
$$ \begin{aligned} &\{X\}, \quad \{X, \varnothing\}, \quad \{X, \{1\}\}, \quad \{X, \{2\}\}, \\ &\{X, \{1\}, \varnothing\}, \quad \{X, \{2\}, \varnothing\}, \quad \{X, \{1\}, \{2\}, \varnothing\} . \end{aligned} $$ {#eq:ltc-seven}
Trên một tập có $n$ điểm, một họ là một tập gồm một số trong $2^n$ tập con. Với một tập hữu hạn, chỉ cần kiểm tra rằng họ chứa $X$ và giao của hai thành viên bất kỳ. Một giao của hữu hạn thành viên đạt được bằng cách lấy giao từng hai thành viên một. Chương trình `closure.go` trong `examples/A14/lattices/` mã hóa một tập con thành một mặt nạ bit và một họ thành một mặt nạ của các mặt nạ.

Với $n = 0, 1, 2, 3$, chương trình tìm được $1$, $2$, $7$ và $61$ hệ tập đóng. Với $n = 4$, nó tìm được $2480$ hệ. Khi $n \le 3$, với mỗi hệ tập đóng, phép thử xây dựng toán tử bao đóng của phần 2. Phép thử kiểm tra rằng đây là một toán tử bao đóng có các tập đóng là họ đã cho, như phần 3 nói.

::: check chk:ltc-closure-operators

1. Trên $X = \{1, 2, 3\}$, cho $C(A) = A \cup \{1\}$ với mỗi $A$. Chứng minh rằng $C$ là một toán tử bao đóng, và liệt kê các tập đóng của nó.
2. Họ $\{\{1\}, \{2\}, \{1, 2\}\}$ có phải là một hệ tập đóng trên $\{1, 2\}$ không? Họ $\{\{1\}, \{1, 2\}, \{1, 3\}, \{1, 2, 3\}\}$ có phải là một hệ tập đóng trên $\{1, 2, 3\}$ không?
3. Trong nhóm $\mathbb{Z}$, tìm $\langle \{4\} \rangle \vee \langle \{6\} \rangle$ trong dàn các nhóm con, và so sánh nó với $\langle \{4\} \rangle \cup \langle \{6\} \rangle$.
:::
