---
title: "Cơ sở"
source: content/F10-topos-theory/02-topologies-sites/04-gtop-bases.md
source_hash: "cf924019"
translator: agent
reviewed_by: ""
---

Trong thực hành, một tôpô được cho bởi các họ mũi tên, như các phủ mở của một không gian. Các họ không phải là sàng, và các họ khác nhau có thể cho cùng các sàng. Mục này cho biết những họ các họ nào cho một tôpô. Định nghĩa theo SGA 4 [@artingrothendieckverdier1972], với một thay đổi: nó không đòi hỏi tích thớ.

## Họ phủ

::: definition def:gtop-pretopology (Cơ sở của tôpô Grothendieck) {lean="none: Mathlib có phiên bản dùng tích thớ dưới tên CategoryTheory.Pretopology, và chương này không có liên kết với Lean"}
Cho $\mathcal{C}$ là một phạm trù nhỏ. Một **cơ sở của tôpô Grothendieck** trên $\mathcal{C}$ gán cho mỗi vật $c$ một tập $K(c)$ các họ $(f_i \colon c_i \to c)_{i \in I}$, gọi là các *họ phủ*, với ba tính chất.

1. *Đẳng cấu.* Với mỗi đẳng cấu $f \colon d \to c$, họ $(f)$ có một thành viên nằm trong $K(c)$.
2. *Tính ổn định.* Với mỗi $(f_i \colon c_i \to c)_i \in K(c)$ và mỗi mũi tên $g \colon d \to c$, có một họ $(h_j \colon d_j \to d)_j \in K(d)$ sao cho mỗi $g h_j$ phân tích được qua một $f_i$ nào đó.
3. *Tính bắc cầu.* Nếu $(f_i \colon c_i \to c)_i \in K(c)$ và $(g_{ij} \colon c_{ij} \to c_i)_j \in K(c_i)$ với mỗi $i$, thì $(f_i g_{ij})_{i, j} \in K(c)$.
:::

Nếu $\mathcal{C}$ có các tích thớ (@def:lim-pullback), người ta thường đòi hỏi trong tiên đề 2 rằng họ kéo lùi $(c_i \times_c d \to d)_i$ nằm trong $K(d)$. Dạng này kéo theo tiên đề 2, với các phép chiếu $c_i \times_c d \to d$ làm các $h_j$. Dạng ở trên dùng được trong mỗi phạm trù, và ta cần nó. Hai site của ta không có mọi tích thớ: phạm trù $\mathbb{G}$ của các đồ thị, theo @ex:gtop-atomic, và $\mathsf{FinInj}^{\mathrm{op}}$.

::: proposition prop:gtop-basis (Tôpô của một cơ sở) {lean="none: Mathlib có tôpô của một tiền tôpô dưới tên CategoryTheory.Pretopology.toGrothendieck, cho các phạm trù có tích thớ, và chương này không có liên kết với Lean"}
Cho $K$ là một cơ sở trên $\mathcal{C}$. Với mỗi vật $c$, cho $J(c)$ là tập các sàng trên $c$ chứa một họ nào đó của $K(c)$. Khi đó $J$ là một tôpô Grothendieck, gọi là tôpô *sinh bởi* $K$. Nó là tôpô nhỏ nhất trong đó sàng $\langle F \rangle$ phủ với mỗi $F \in K(c)$.
:::

::: proof
Theo @prop:gtop-sieve-pullback, một sàng chứa họ $F$ khi và chỉ khi nó chứa $\langle F \rangle$.

*Tính cực đại.* Sàng $\top_c$ chứa họ $(1_c)$, và theo tiên đề 1 họ này nằm trong $K(c)$.

*Tính ổn định.* Cho $S \supseteq F = (f_i)_i$ với $F \in K(c)$, và cho $g \colon d \to c$. Tiên đề 2 cho một họ $(h_j)_j \in K(d)$ với $g h_j = f_i u$ cho một $i$ và một $u$ nào đó. Khi đó $g h_j \in S$, nên $h_j \in g^* S$ với mỗi $j$, và $g^* S \in J(d)$.

*Tính bắc cầu.* Cho $S \supseteq F = (f_i \colon c_i \to c)_i$ với $F \in K(c)$, và cho $R$ là một sàng với $f^* R \in J$ với mỗi $f \in S$. Với mỗi $i$, sàng $f_i^* R$ chứa một họ $(g_{ij})_j \in K(c_i)$. Vậy $f_i g_{ij} \in R$ với mọi $i$ và $j$. Theo tiên đề 3, họ $(f_i g_{ij})_{i,j}$ nằm trong $K(c)$, và $R \in J(c)$.

Theo @prop:gtop-saturation, một tôpô trong đó mỗi $\langle F \rangle$ phủ thì chứa mỗi sàng chứa một $\langle F \rangle$ nào đó. Vậy nó chứa $J$.
:::

Tiên đề 3 chỉ được dùng cho tính bắc cầu. Không có tiên đề này, các sàng chứa một họ của $K$ thỏa mãn tính cực đại và tính ổn định, nhưng nói chung không thỏa mãn tính bắc cầu. Mục 2.9 chỉ ra cách sinh một tôpô từ một tập sàng bất kỳ.

## Các ví dụ

::: example ex:gtop-bases (Các cơ sở)
1. *Phủ mở.* Trên $\mathsf{Open}(X)$, cho $K(U)$ là các họ tập con mở của $U$ có hợp là $U$. Ba tiên đề là ba sự kiện của Mục 2.1. Tôpô sinh bởi cơ sở này là tôpô phủ mở của @ex:gtop-open-cover.
2. *Phủ hữu hạn.* Trên $\mathsf{Open}(X)$, cho $K'(U)$ là các họ hữu hạn có hợp là $U$. Các tiên đề đúng, vì một họ hữu hạn các họ hữu hạn là hữu hạn. Trong tôpô sinh bởi cơ sở này, một sàng phủ $U$ nếu nó chứa hữu hạn tập mở có hợp là $U$. Với $X = \mathbb{R}$, tôpô này nhỏ hơn tôpô phủ mở. Sàng của các khoảng $(-n, n)$ phủ $\mathbb{R}$ trong tôpô phủ mở, nhưng không có hữu hạn thành viên nào của nó phủ $\mathbb{R}$.
3. *Phủ đếm được.* Trên $\mathsf{Open}(\mathbb{R}^n)$, cho $K''(U)$ là các họ đếm được có hợp là $U$. Chúng sinh ra tôpô phủ mở. Cho $S$ là một sàng với $\bigcup S = U$. Các quả cầu mở có tâm hữu tỉ và bán kính hữu tỉ nằm trong một thành viên nào đó của $S$ thì nằm trong $S$, vì $S$ là một sàng. Mỗi điểm của $U$ nằm trong một quả cầu như thế, và có đếm được quả cầu như thế. Vậy $S$ chứa một họ của $K''(U)$.
4. *Một mũi tên.* Cho $\mathcal{C}$ thỏa mãn điều kiện hình vuông, và cho $K(c)$ là các họ $(f)$ có một thành viên. Tiên đề 2 là điều kiện hình vuông, và tiên đề 3 đúng vì $(f g)$ lại có một thành viên. Một sàng chứa một họ như thế khi và chỉ khi nó khác rỗng. Vậy cơ sở này sinh ra tôpô nguyên tử.
:::

Phần 1 và phần 3 cho thấy rằng một tôpô có nhiều cơ sở. Cơ sở lớn nhất của một tôpô $J$ gồm mọi họ $F$ với $\langle F \rangle \in J(c)$.

## Một site không có mọi tích thớ

Phần 4 áp dụng được cho $\mathsf{FinInj}^{\mathrm{op}}$, và ở đó các họ có một mũi tên tạo thành một cơ sở của tôpô nguyên tử. Site này không có mọi tích thớ, nên dạng của tiên đề 2 dùng tích thớ không áp dụng được ở đó.

::: example ex:gtop-no-pushouts (Các đơn ánh không có đối tích thớ)
Một tích thớ trong $\mathsf{FinInj}^{\mathrm{op}}$ là một đối tích thớ trong $\mathsf{FinInj}$. Cho $a$ là một tên, cho $\varnothing \to \{a\}$ là ánh xạ rỗng, và giả sử cặp $\{a\} \leftarrow \varnothing \to \{a\}$ có một đối tích thớ $p, q \colon \{a\} \to P$. Cặp hai ánh xạ đồng nhất của $\{a\}$ là một đối nón, nên có một đơn ánh $u \colon P \to \{a\}$ với $u p = u q = 1$. Khi đó $P$ có một phần tử, và $p = q$. Cho $b \ne a$ là một tên thứ hai. Hai ánh xạ $\{a\} \to \{a, b\}$ với các giá trị $a$ và $b$ cũng tạo thành một đối nón. Khi đó cả hai ánh xạ đều phải bằng $v p = v q$ với đơn ánh $v \colon P \to \{a, b\}$, và điều này sai. Vậy cặp mũi tên này của $\mathsf{FinInj}^{\mathrm{op}}$ không có tích thớ.
:::

Cơ sở một mũi tên là một cơ sở theo nghĩa của @def:gtop-pretopology, và @prop:gtop-basis áp dụng được mà không cần tích thớ. Mục 2.6 kiểm tra các bó trên cơ sở này.

::: check chk:gtop-bases
1. Tập mọi họ $F$ với $\langle F \rangle = \top_c$ có phải là một cơ sở không? Nó sinh ra tôpô nào?
2. Cho $K(c)$ là tập mọi họ các mũi tên đi vào $c$. $K$ có phải là một cơ sở không, và nó sinh ra tôpô nào?
3. Hãy cho một sàng trên $(0, 1)$ phủ trong tôpô phủ mở nhưng không chứa phủ hữu hạn nào. Tôpô phủ hữu hạn trên $\mathsf{Open}([0, 1])$ có bằng tôpô phủ mở không?
:::
