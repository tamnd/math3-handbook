---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/solutions.md
source_hash: "26585257"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mtd-opening

1. Các cây khung là tám tập ba cạnh khác với các tam giác $abc$ và $cde$. Đó cũng chính là tám cơ sở của các vectơ: $abd$, $acd$, $bcd$, $abe$, $ace$, $bce$, $ade$, $bde$.
2. Bây giờ $e' = a + d$, nên các bộ ba phụ thuộc là $abc$ và $ade'$; tám bộ ba còn lại là độc lập. Mọi tập bốn vectơ đều phụ thuộc. Đồ thị với $a = 12$, $b = 13$, $c = 23$, $d = 14$, $e' = 24$ có các tam giác $abc$ và $ade'$, và bốn cạnh trên bốn đỉnh luôn chứa một chu trình. Vậy đồ thị này có cùng danh sách.
3. Trong $\{\emptyset, \{x\}, \{y\}\}$, hai phần tử của danh sách có kích thước khác nhau là $\emptyset$ và một tập một phần tử, và có thể thêm phần tử đó vào $\emptyset$. Trong danh sách thứ hai, $I = \{z\}$ và $J = \{x, y\}$ không thỏa luật thứ ba: cả $\{x, z\}$ lẫn $\{y, z\}$ đều không có trong danh sách.
:::

::: answer chk:mtd-independence

1. Các cơ sở là $abd$, $acd$, $bcd$, $abe$, $ace$, $bce$, $ade$, $bde$. Với $B_2 = bce$ và $e = a$ ta có $B_2 \setminus B_1 = \{c, e\}$. Lựa chọn $f = c$ cho $abe$, một cơ sở, còn $f = e$ cho $abc$, một tập phụ thuộc. Vậy chỉ $f = c$ dùng được, và $C(a, bce) = abc$ chứa $c$ nhưng không chứa $e$.
2. Mỗi tập gồm hai trong ba cạnh là một chu trình độ dài 2. Vậy các rừng là $\emptyset$, $\{p\}$, $\{q\}$, $\{s\}$, và matroid chu trình là $U_{1,3}$ của @sec:mtd-small: hạng 1, với hai phần tử bất kỳ là song song.
3. Không. Trên $\mathbb{F}_2$ cột cuối là $(1, 1)$, bằng cột thứ ba, nên phần tử thứ ba và phần tử thứ tư là song song. Trên $\mathbb{Q}$ các cột $(1, 1)$ và $(1, 3)$ độc lập, và hai cột bất kỳ đều độc lập. Một matroid có một cặp song song còn matroid kia thì không.
:::

::: answer chk:mtd-rank

1. Với $n = 4$: một tam giác để lại một đỉnh không có cạnh nào, nên $c = 2$ và hạng là $2$. Một đường đi ba cạnh qua mọi đỉnh có $c = 1$ và hạng $3$. Một cặp ghép hoàn hảo có $c = 2$ và hạng $2$.
2. Nếu $e \in A$ hoặc $f \in A$ hoặc $e = f$ thì không có gì phải chứng minh. Trong trường hợp còn lại, áp dụng (R3) cho $A \cup \{e\}$ và $A \cup \{f\}$. Hợp của chúng là $A \cup \{e, f\}$ và giao của chúng là $A$, nên $r(A \cup \{e, f\}) + r(A) \le 2 r(A)$, tức là $r(A \cup \{e, f\}) \le r(A)$. Bất đẳng thức chiều kia là (R2).
3. Ta có $r(A \cup B) + r(A \cap B) = 2 + 0 \le 2 + 2$. Các tập độc lập là các tập có nhiều nhất hai phần tử; đây là $U_{2,4}$.
:::

::: answer chk:mtd-circuits

1. Khuyên $\ell$ tại đỉnh $1$ cho mạch $\{\ell\}$, và tam giác cho mạch $\{12, 23, 13\}$. Không có mạch nào khác.
2. Từ $c = a + b$ ta có $C(c, abd) = abc$, và từ $e = a + b + d$ ta có $C(e, abd) = abde$.
3. Cho $\lambda$ là một hệ thức có giá $C_1$ và $\mu$ là một hệ thức có giá $C_2$, nên $\lambda_e \neq 0$ và $\mu_e \neq 0$. Hệ thức $\mu_e \lambda - \lambda_e \mu$ bằng không tại $e$. Nó không phải là hệ thức không: theo (C2) có một $f \in C_1 \setminus C_2$, và hệ số tại $f$ là $\mu_e \lambda_f \neq 0$. Giá của nó nằm trong $(C_1 \cup C_2) \setminus \{e\}$ và phụ thuộc, nên chứa một mạch.
:::

::: answer chk:mtd-closure

1. Ta có $\operatorname{cl}(\{a, b\}) = \{a, b, c\}$, $\operatorname{cl}(\{a, d\}) = \{a, d\}$, $\operatorname{cl}(\{c, d\}) = \{c, d, e\}$. Các siêu phẳng là các phẳng hạng 2: $abc$, $cde$, $ad$, $ae$, $bd$, $be$.
2. Ta có $e \in \operatorname{cl}(\emptyset)$ khi và chỉ khi $r(\{e\}) = r(\emptyset) = 0$, tức là khi $\{e\}$ phụ thuộc. Với một phẳng $F$, ta có $\operatorname{cl}(\emptyset) \subseteq \operatorname{cl}(F) = F$.
3. Cho $e \notin \operatorname{cl}(A)$ và $e \in \operatorname{cl}(A \cup \{f\})$. Khi đó $\operatorname{cl}(A) \neq E$, nên $\lvert A \rvert \le 1$. Nếu $A = \emptyset$ thì $e \in \operatorname{cl}(\{f\}) = \{f\}$, nên $e = f$ và $f \in \operatorname{cl}(\{e\})$. Nếu $A = \{x\}$ thì $e \neq x$, và $f \in E = \operatorname{cl}(\{x, e\})$. Matroid đó là $U_{2,3}$.
:::

::: answer chk:mtd-greedy

1. Thuật toán lấy $a$ và $b$, loại $c$ (vì mạch $abc$), lấy $d$ và loại $e$: kết quả là cơ sở $abd$ với trọng số $11$. Với $w(c) = 6$ thứ tự là $c, a, b, d, e$. Thuật toán lấy $c$ và $a$, loại $b$, lấy $d$ và loại $e$: kết quả là cơ sở $acd$ với trọng số $13$.
2. Bây giờ cả bốn hạn chót đều nhiều nhất là 2, nên một tập là đúng hạn khi và chỉ khi nó có nhiều nhất hai công việc, và $b$ là công việc duy nhất có hạn chót 1. Matroid là $U_{2,4}$, và thuật toán tham lam trả về $\{a, b\}$ với lợi nhuận $14$.
3. Trong hiệu của hai tổng, số hạng cuối là $w_n(\lvert X \rvert - \lvert Y \rvert)$. Với một cơ sở $Y$ số hạng này bằng không. Với một tập độc lập $Y$ biểu thức trong ngoặc ít nhất bằng 0, nhưng $w_n$ có thể âm.
:::

::: answer chk:mtd-transversals

1. Hạng là 3, với cơ sở $\{1, 2, 3\}$. Phần tử $4$ không thuộc tập nào, nên nó là một phần tử khuyên. Không có cặp song song: $\{1, 2\}$ độc lập, vì $1 \in A_1$ và $2 \in A_2$.
2. Các phần tử $3$ và $4$ chỉ thuộc $A_2$, nên $\{3, 4\}$ là một mạch. Các phần tử của $\{1, 2, 3\}$ và của $\{1, 2, 4\}$ chỉ thuộc $A_1$ và $A_2$, nên cả hai tập đều phụ thuộc, và chúng là các mạch. Mọi tập phụ thuộc đều chứa một trong ba tập này, nên đó là tất cả các mạch. Phần tử $5$ không thuộc mạch nào.
3. Thứ tự là $1, 2, 5, 4, 3$. Thuật toán lấy $1$, $2$ và $5$, với $1 \mapsto A_1$, $2 \mapsto A_2$, $5 \mapsto A_3$, và loại $4$ và $3$. Giá trị là $20$.
:::

::: answer chk:mtd-small

1. Khi bỏ $a$, mạch ba phần tử duy nhất là $cde$: hình vẽ là đường $cde$ và điểm $b$ nằm ngoài đường đó. Hình vẽ của $M(K_4)$ có sáu điểm và bốn đường, mỗi đường có ba điểm, một đường cho mỗi tam giác; mỗi điểm nằm trên hai đường.
2. Matroid $U_{2,3}$ là matroid chu trình của một tam giác. Matroid $U_{2,4}$ không phải là một matroid chu trình. Trong matroid này, ba phần tử bất kỳ tạo thành một mạch, nên trong một đồ thị, ba cạnh bất kỳ trong bốn cạnh sẽ tạo thành một tam giác. Các cạnh $1, 2, 3$ tạo thành một tam giác, và các cạnh $1$ và $2$ gặp nhau tại một đỉnh. Các cạnh $1, 2, 4$ cũng tạo thành một tam giác, nên cạnh $4$ nối hai đầu mút còn lại của $1$ và $2$, giống như cạnh $3$. Khi đó $\{3, 4\}$ là một mạch, điều này sai trong $U_{2,4}$.
3. Tập $\{a, b, c, c'\}$ có bốn phần tử và không thuộc $\mathcal{H}$, nên nó là một cơ sở. Tập $\{a, a', b, b', c\}$ chứa $aa'bb' \in \mathcal{H}$, nên nó phụ thuộc nhưng không phải là một tập phụ thuộc tối tiểu.
:::

## Bài tập

::: solution exr:mtd-u24-bases
Các cơ sở là sáu tập hai phần tử: $12$, $13$, $14$, $23$, $24$, $34$. Với $B_1 = 12$, $B_2 = 34$ và $e = 1$, cả $f = 3$ lẫn $f = 4$ đều dùng được, vì $23$ và $24$ là các cơ sở.
:::

::: solution exr:mtd-four-cycle-circuits
Các mạch là các chu trình của đồ thị. Các cạnh $a$ và $a'$ tạo thành một chu trình độ dài 2. Một chu trình qua nhiều hơn hai đỉnh phải đi vòng qua $1, 2, 3, 4$, vì không có cạnh nào khác, và nó dùng $a$ hoặc $a'$ giữa $1$ và $2$. Vậy các mạch là $\{a, a'\}$, $\{a, b, c, d\}$ và $\{a', b, c, d\}$. Đồ thị liên thông và có bốn đỉnh, nên hạng là $4 - 1 = 3$.
:::

::: solution exr:mtd-triangle-ranks
Đồ thị liên thông và có ba đỉnh, nên hạng của $E$ là 2. Tập rỗng có hạng 0. Một tập có hạng 1 nếu nó là một cạnh đơn lẻ hoặc là cặp song song $\{a, a'\}$: có năm tập như vậy. Mỗi tập trong mười tập còn lại chứa hai cạnh không song song, và hai cạnh như vậy tạo thành một rừng, nên hạng của tập đó là 2. Các phẳng là $\emptyset$, $\{a, a'\}$, $\{b\}$, $\{c\}$ và $E$. Tập $\{a\}$ không phải là một phẳng, vì $a'$ không làm tăng hạng của nó. Mỗi tập hạng 2 có bao đóng là $E$.
:::

::: solution exr:mtd-vector-loops
Phần tử $2$ là một phần tử khuyên. Các vectơ của $1$, $3$, $6$ là các bội khác không của $(1, 2, 0)$, nên $\{1, 3\}$, $\{1, 6\}$ và $\{3, 6\}$ là các cặp song song. Vectơ của $5$ là $(1, 2, 0) + (0, 1, 1)$, nên mọi vectơ đều nằm trong không gian sinh bởi $(1, 2, 0)$ và $(0, 1, 1)$, và hạng là 2. Các mạch là $\{2\}$, ba cặp song song, và các tập $\{x, 4, 5\}$ với $x \in \{1, 3, 6\}$. Một tập không có phần tử khuyên và không có cặp song song thì có nhiều nhất một phần tử của $\{1, 3, 6\}$, nên nó nằm trong một tập $\{x, 4, 5\}$ nào đó. Mỗi tập như vậy có ba phần tử thì phụ thuộc, vì hạng là 2, và các cặp của nó đều độc lập.
:::

::: solution exr:mtd-uniform-flats
Cho $k \ge 1$. Một tập $A$ với $\lvert A \rvert < k$ có hạng $\lvert A \rvert$, và mỗi $e \notin A$ làm tăng hạng lên $\lvert A \rvert + 1 \le k$. Vậy $A$ là một phẳng. Một tập có ít nhất $k$ phần tử có hạng $k = r(E)$, nên bao đóng của nó là $E$. Các phẳng là các tập có ít hơn $k$ phần tử, và $E$. Các siêu phẳng là các tập có $k - 1$ phần tử. Với $k = 0$ mỗi phần tử là một phần tử khuyên, phẳng duy nhất là $E$, và không có siêu phẳng nào.
:::

::: solution exr:mtd-symmetric-exchange
Cho $C = C(e, B_2)$ là mạch cơ bản của $e$ trong $B_2 \cup \{e\}$. Tập $B_1 \setminus \{e\}$ không sinh ra $e$, vì $B_1$ độc lập. Nếu mọi phần tử của $C \setminus \{e\}$ đều thuộc $\operatorname{cl}(B_1 \setminus \{e\})$ thì $e \in \operatorname{cl}(C \setminus \{e\}) \subseteq \operatorname{cl}(B_1 \setminus \{e\})$, vì $C$ là một mạch; điều này sai. Vậy có một $f \in C \setminus \{e\}$ không thuộc $\operatorname{cl}(B_1 \setminus \{e\})$. Khi đó $f \in B_2$, và $f \notin B_1$, vì $B_1 \setminus \{e\} \subseteq \operatorname{cl}(B_1 \setminus \{e\})$ và $f \neq e$. Vì $f$ làm tăng hạng của $B_1 \setminus \{e\}$, tập $(B_1 \setminus \{e\}) \cup \{f\}$ độc lập và có $r$ phần tử, nên nó là một cơ sở. Vì $f \in C(e, B_2)$, tập $(B_2 \setminus \{f\}) \cup \{e\}$ là một cơ sở theo @prop:mtd-fundamental.
:::

::: solution exr:mtd-hyperplanes
(H1): $r(E) \neq r(E) - 1$. (H2): nếu $H_1 \subsetneq H_2$ thì $r(H_1) < r(H_2)$ theo @prop:mtd-flats, nhưng cả hai đều có hạng $r(E) - 1$. (H3): đặt $F = H_1 \cap H_2$, một phẳng. Vì $H_1 \neq H_2$, (H2) cho $F \neq H_1$, nên $r(F) < r(H_1) = r(E) - 1$. Phẳng $G = \operatorname{cl}(F \cup \{e\})$ có hạng nhiều nhất là $r(F) + 1 \le r(E) - 1$, nên $r(G) \le r(E) - 1$. Cho $I$ là một cơ sở của $G$. Theo phần 1 của @prop:mtd-bases, $I$ nằm trong một cơ sở $B$ của $M$, và $\lvert I \rvert \le r(E) - 1$. Lấy $J$ với $I \subseteq J \subseteq B$ và $\lvert J \rvert = r(E) - 1$, và đặt $H_3 = \operatorname{cl}(J)$. Đó là một phẳng hạng $r(E) - 1$, nên là một siêu phẳng. Vì $r(I) = r(G)$, ta có $G \subseteq \operatorname{cl}(I) \subseteq \operatorname{cl}(J) = H_3$, nên $H_3$ chứa $(H_1 \cap H_2) \cup \{e\}$. Trong $M(K_4)$ các tam giác $\{12, 13, 23\}$ và $\{12, 14, 24\}$ giao nhau tại $\{12\}$, và cạnh không thuộc tam giác nào trong hai tam giác đó là $34$. Siêu phẳng $\{12, 34\}$ chứa cả hai.
:::

::: solution exr:mtd-graph-closure
Theo @sec:mtd-closure, một cạnh $e \notin A$ thuộc $\operatorname{cl}(A)$ khi và chỉ khi có một mạch $C$ với $e \in C \subseteq A \cup \{e\}$. Các mạch của $M(G)$ là các chu trình. Một khuyên $e$ tự nó là một chu trình. Cho $e$ có hai đầu mút khác nhau $u$ và $v$. Một chu trình qua $e$ nằm trong $A \cup \{e\}$ là $e$ cùng với một đường đi từ $v$ đến $u$ trong $A$. Một đường đi như vậy tồn tại khi và chỉ khi $u$ và $v$ nằm trong cùng một thành phần của $(V, A)$. Vậy $\operatorname{cl}(A)$ là $A$ cùng với các khuyên và các cạnh có hai đầu mút nằm trong cùng một thành phần của $(V, A)$. Vậy một tập $F$ là một phẳng khi và chỉ khi nó chứa mọi khuyên và mọi cạnh có hai đầu mút nằm trong cùng một thành phần của $(V, F)$. Nói cách khác, gọi các khối là các tập đỉnh của các thành phần của $(V, F)$; khi đó $F$ là một phẳng khi và chỉ khi nó là tập gồm mọi cạnh có hai đầu mút nằm trong cùng một khối.
:::

::: solution exr:mtd-parallel-classes
Cho $e \notin L$. Khi đó $r(\{e\}) = 1$, và $\operatorname{cl}(\{e\})$ là một phẳng hạng 1 chứa $e$. Nếu $F$ là một phẳng hạng 1 với $e \in F$ thì $\operatorname{cl}(\{e\}) \subseteq F$, và cả hai phẳng đều có hạng 1. Theo @prop:mtd-flats, một phẳng nằm thực sự trong $F$ có hạng nhỏ hơn, nên $F = \operatorname{cl}(\{e\})$. Vậy mỗi phần tử ngoài $L$ nằm trong đúng một phẳng hạng 1. Mỗi phẳng hạng 1 $F$ chứa $L = \operatorname{cl}(\emptyset)$ và khác $L$, vì $r(L) = 0$. Vậy các tập $F \setminus L$ khác rỗng, và chúng tạo thành một phân hoạch của $E \setminus L$. Với các phần tử khác nhau $e, f \notin L$: chúng nằm trong cùng một phần khi và chỉ khi $f \in \operatorname{cl}(\{e\})$, tức là $r(\{e, f\}) = 1$. Điều này có nghĩa là $\{e, f\}$ phụ thuộc, và vì không phần tử nào trong hai phần tử đó là phần tử khuyên, có nghĩa là $\{e, f\}$ là một mạch. Khi $M$ là matroid đơn, $L = \emptyset$ và mỗi phần có một phần tử.
:::

::: solution exr:mtd-partition-transversal
Cho họ chứa $k_i$ bản sao của $E_i$ với mỗi $i$. Một phần tử của $E_i$ chỉ thuộc các bản sao của $E_i$, vì các khối rời nhau. Nếu một cặp ghép phủ $I$ thì các phần tử của $I \cap E_i$ được ghép với các bản sao khác nhau của $E_i$, nên $\lvert I \cap E_i \rvert \le k_i$. Ngược lại, nếu $\lvert I \cap E_i \rvert \le k_i$ với mọi $i$, hãy ghép các phần tử của $I \cap E_i$ với các bản sao khác nhau của $E_i$. Vậy các tập độc lập là các hệ đại diện riêng phần của họ này, và @thm:mtd-transversal chỉ ra rằng chúng tạo thành một matroid.
:::

::: solution exr:mtd-uniform-transversal
Lấy họ gồm $k$ bản sao của $\{1, \dots, n\}$. Mỗi phần tử thuộc cả $k$ tập. Vậy một tập là một hệ đại diện riêng phần khi và chỉ khi nó có nhiều nhất $k$ phần tử: ghép các phần tử của nó với các bản sao khác nhau. Đây là các tập độc lập của $U_{k,n}$. Với $k = 0$ họ là rỗng, và chỉ $\emptyset$ là một hệ đại diện riêng phần.
:::

::: solution exr:mtd-small-count
Mã hóa một họ thành một mặt nạ bit gồm $2^n$ bit, một bit cho mỗi tập con. Với $n \le 4$ có nhiều nhất $2^{16}$ họ, nên ta thử tất cả. Một họ được nhận nếu nó chứa $\emptyset$, chứa mọi tập con của mọi phần tử của họ, và có (I3) với mọi cặp phần tử của họ. Hai họ là đẳng cấu nếu một hoán vị của $\{1, \dots, n\}$ biến họ này thành họ kia; lấy làm dạng chính tắc mặt nạ nhỏ nhất qua cả $n!$ hoán vị, và đếm các dạng chính tắc khác nhau. Gói Go `examples/D13/matroid` làm việc này trong `AllMatroids` và `IsoClasses`, và các phép thử của gói kiểm tra kết quả. Số các họ có ba luật đó là $1, 2, 5, 16, 68$ với $n = 0, \dots, 4$. Sai khác một phép đẳng cấu, các số đó là $1, 2, 4, 8, 17$. Với $n = 4$ các hạng $0, 1, 2, 3, 4$ lần lượt cho $1, 4, 7, 4, 1$ lớp. Chẳng hạn, bốn lớp hạng 1 là: một lớp phần tử song song có $1, 2, 3$ hoặc $4$ phần tử, và các phần tử còn lại là khuyên.
:::

::: solution exr:mtd-greedy-min
Áp dụng @thm:mtd-greedy cho trọng số $-w$. Sắp xếp theo $-w$ từ lớn nhất cũng là sắp xếp theo $w$ từ nhỏ nhất, nên thuật toán của bài tập là thuật toán tham lam cho $-w$. Nó trả về một cơ sở $X$ sao cho $-w(X) \ge -w(B)$, tức là $w(X) \le w(B)$, với mọi cơ sở $B$. Trong một đồ thị liên thông, các cơ sở của $M(G)$ là các cây khung, và $X \cup \{e\}$ là một rừng khi và chỉ khi hai đầu mút của $e$ nằm trong các thành phần khác nhau của $(V, X)$. Vậy thuật toán Kruskal (@alg:kruskal) là thuật toán tham lam này, và nó trả về một cây khung nhỏ nhất. Nói chung thuật toán không tìm được một tập độc lập có trọng số nhỏ nhất: nếu mọi trọng số đều dương thì $\emptyset$ có trọng số nhỏ nhất là 0, nhưng thuật toán trả về một cơ sở. Nếu mọi trọng số đều nhiều nhất là 0, khẳng định cuối của @thm:mtd-greedy cho $-w \ge 0$ chỉ ra rằng thuật toán tìm được tập đó.
:::

::: solution exr:mtd-k4-not-transversal
Giả sử $M(K_4)$ là matroid hoành của $A_1, \dots, A_m$. Với một tập cạnh $S$, đặt $N(S) = \bigcup_{e \in S} N(e)$, tập các đỉnh kề với $S$ trong đồ thị hai phía $\Delta$. Định lý Hall (@thm:hall), áp dụng cho phần của $\Delta$ tại các đỉnh thuộc $S$, nói rằng: $S$ độc lập khi và chỉ khi $\lvert N(S') \rvert \ge \lvert S' \rvert$ với mọi $S' \subseteq S$.

Cho $T$ là một tam giác. Nó phụ thuộc, và các tập con thực sự của nó đều độc lập. Vậy tập con $S'$ vi phạm điều kiện Hall chính là $T$, và $\lvert N(T) \rvert \le 2$. Mỗi cặp trong $T$ đều độc lập, nên $\lvert N(T) \rvert \ge 2$. Vậy $P_T = N(T)$ là một tập gồm hai chỉ số.

Giả sử một cạnh nào đó, chẳng hạn $12$, có $\lvert N(12) \rvert = 2$. Cạnh đó nằm trong các tam giác $T = \{12, 13, 23\}$ và $T' = \{12, 14, 24\}$, nên từ $N(12) \subseteq P_T \cap P_{T'}$ suy ra $P_T = P_{T'} = N(12)$. Khi đó các chỉ số của các cạnh $13$, $14$, $23$ đều nằm trong tập hai chỉ số này. Nhưng $\{13, 14, 23\}$ là một đường đi, nên là một cây khung, và một tập độc lập ba cạnh cần ba chỉ số; đó là một mâu thuẫn. Do tính đối xứng, mỗi cạnh có nhiều nhất một chỉ số, và có đúng một chỉ số, vì không có phần tử khuyên. Bây giờ ba cạnh của một tam giác $T$ có các chỉ số đôi một khác nhau, vì mỗi cặp đều độc lập. Đó là ba chỉ số nằm trong tập $P_T$ gồm hai chỉ số, một mâu thuẫn.
:::

::: solution exr:mtd-greedy-bottleneck
Phần 1. Cho $x \in B$ có trọng số nhỏ nhất trong $B$, và giả sử một cơ sở $B'$ có mọi trọng số lớn hơn $w(x)$. Khi đó $x \notin B'$, nên $x \in B \setminus B'$. Theo phần 2 của @prop:mtd-bases, có một $f \in B' \setminus B$ làm cho $(B \setminus \{x\}) \cup \{f\}$ là một cơ sở. Trọng số của cơ sở đó là $w(B) - w(x) + w(f) > w(B)$, trái với cách chọn $B$.

Phần 2. Cho thuật toán tham lam lấy $x_1, x_2, \dots, x_r$ theo thứ tự này, với $w(x_i) = b_i$. Giả sử $c_i > b_i$ với một $i$ nào đó. Cho $J$ là tập gồm $i$ phần tử của cơ sở kia có các trọng số $c_1, \dots, c_i$, tất cả đều ít nhất bằng $c_i$, và đặt $I = \{x_1, \dots, x_{i-1}\}$. Theo (I3), có một $e \in J \setminus I$ làm cho $I \cup \{e\}$ độc lập. Trọng số của $e$ ít nhất bằng $c_i > b_i$, nên thuật toán xét $e$ trước $x_i$. Tại thời điểm đó thuật toán đang giữ một tập con của $I$, và thêm $e$ vào thì được một tập con của $I \cup \{e\}$, một tập độc lập. Vậy thuật toán lấy $e$, và $e$ là một trong các phần tử $x_1, \dots, x_{i-1}$, tức là $e \in I$. Điều này sai. Phần 2 với $i = r$ lại cho phần 1 đối với cơ sở tham lam.
:::

::: solution exr:mtd-matching-matroid
Gọi $S$ là ghép được nếu có một cặp ghép phủ $S$. Các luật (I1) và (I2) là hiển nhiên. Cho $I$ và $J$ ghép được với $\lvert I \rvert < \lvert J \rvert$, với một cặp ghép $M_I$ phủ $I$ và một cặp ghép $M_J$ phủ $J$. Nếu $M_I$ phủ một $x \in J \setminus I$ nào đó thì $I \cup \{x\}$ ghép được. Vậy giả sử mỗi $x \in J \setminus I$ đều tự do đối với $M_I$. Cho $H$ là đồ thị có các cạnh $M_I \mathbin{\triangle} M_J$; các thành phần của nó là các đường đi và các chu trình có cạnh luân phiên. Một đỉnh $x \in J \setminus I$ được phủ bởi một cạnh của $M_J$ không thuộc $M_I$, và không được phủ bởi cạnh nào của $M_I$, nên $x$ có bậc 1 trong $H$. Cho $P_x$ là đường đi của $H$ bắt đầu tại $x$, và $y$ là đầu mút kia của nó. Đầu mút $y$ là tự do đối với cặp ghép không chứa cạnh cuối của $P_x$, như trong chứng minh của @thm:mtd-transversal. Khi đó $M' = M_I \mathbin{\triangle} E(P_x)$ là một cặp ghép.

Nếu cạnh cuối của $P_x$ thuộc $M_J$ thì $y$ tự do đối với $M_I$, và $M'$ phủ các đỉnh mà $M_I$ phủ, và cả $x$ và $y$. Vậy $I \cup \{x\}$ ghép được. Nếu cạnh cuối thuộc $M_I$ thì $M'$ phủ các đỉnh mà $M_I$ phủ và $x$, nhưng không phủ $y$. Nếu $y \notin I$ thì một lần nữa $I \cup \{x\}$ ghép được. Trong trường hợp còn lại $y \in I$, và $y$ tự do đối với $M_J$, nên $y \in I \setminus J$.

Vậy nếu không thể thêm vào $I$ một $x \in J \setminus I$ nào, thì mỗi $x \in J \setminus I$ là đầu mút của một đường đi $P_x$ có đầu mút kia nằm trong $I \setminus J$. Các $x$ khác nhau cho các đường đi khác nhau, vì một đường đi có hai đầu mút và đầu mút thứ hai của nó không thuộc $J \setminus I$. Vậy $\lvert J \setminus I \rvert \le \lvert I \setminus J \rvert$, và $\lvert J \rvert \le \lvert I \rvert$, một mâu thuẫn. Kết quả này là của Edmonds và Fulkerson [@edmondsfulkerson1965].
:::

::: solution exr:mtd-rado
Phần 1. Cho $t_1, \dots, t_m$ là các phần tử khác nhau với $t_i \in A_i$ tạo thành một tập độc lập. Với mỗi $K$, tập $\{t_i : i \in K\}$ độc lập, nằm trong $A(K)$ và có $\lvert K \rvert$ phần tử, nên $r(A(K)) \ge \lvert K \rvert$.

Phần 2. Nếu điều kiện không đúng sau khi thay $A_1$ bằng $A_1 \setminus \{x\}$, thì tập chỉ số làm điều kiện sai chứa $1$. Vậy có một $K \subseteq \{2, \dots, m\}$ với $r(X) \le \lvert K \rvert$, trong đó $X = (A_1 \setminus \{x\}) \cup A(K)$. Nếu điều kiện cũng không đúng với $y$, thì có một $L \subseteq \{2, \dots, m\}$ với $r(Y) \le \lvert L \rvert$, trong đó $Y = (A_1 \setminus \{y\}) \cup A(L)$. Vì $x \neq y$, ta có $X \cup Y = A_1 \cup A(K \cup L)$, và $X \cap Y \supseteq A(K \cap L)$. Theo (R2), (R3) và điều kiện cho $\{1\} \cup K \cup L$ và cho $K \cap L$:
$$ 1 + \lvert K \cup L \rvert + \lvert K \cap L \rvert \le r(X \cup Y) + r(X \cap Y) \le r(X) + r(Y) \le \lvert K \rvert + \lvert L \rvert . $$
Vế trái bằng $1 + \lvert K \rvert + \lvert L \rvert$, một mâu thuẫn.

Phần 3. Điều tương tự đúng với mỗi $A_i$ thay cho $A_1$. Mỗi bước giữ nguyên điều kiện và làm một tập nhỏ đi, nên sau hữu hạn bước không tập nào có hai phần tử. Điều kiện cho $K = \{i\}$ cho $r(A_i) \ge 1$, nên bây giờ mỗi tập là một tập một phần tử $\{t_i\}$, với $t_i$ thuộc $A_i$ ban đầu. Điều kiện cho $K = \{1, \dots, m\}$ nói rằng $\{t_1, \dots, t_m\}$ có hạng ít nhất là $m$. Tập này có nhiều nhất $m$ phần tử, nên các $t_i$ khác nhau và tạo thành một tập độc lập: một hệ đại diện phân biệt độc lập.

Phần 4. Trong matroid tự do $r(X) = \lvert X \rvert$, và định lý nói rằng $(A_1, \dots, A_m)$ có một hệ đại diện phân biệt khi và chỉ khi $\lvert A(K) \rvert \ge \lvert K \rvert$ với mọi $K$. Đây là định lý Hall (@thm:hall) cho đồ thị hai phía $\Delta$, với phía $\{1, \dots, m\}$.
:::

::: solution exr:mtd-lean-uniform
Lấy một phần tử $e$ của $J$ không thuộc $I$; phần tử đó tồn tại vì $J$ có nhiều phần tử hơn. Khi đó $I \cup \{e\}$ có $\lvert I \rvert + 1 \le \lvert J \rvert \le k$ phần tử, và nằm trong $E$ vì $e \in J \subseteq E$ và $I \subseteq E$.

```lean
import Mathlib

open Finset

abbrev unifIndep {α : Type*} (E : Set α) (k : ℕ) (I : Finset α) : Prop :=
  I.card ≤ k ∧ (I : Set α) ⊆ E

theorem unifIndep_aug {α : Type*} [DecidableEq α] (E : Set α) (k : ℕ) ⦃I J : Finset α⦄
    (hI : unifIndep E k I) (hJ : unifIndep E k J) (hIJ : I.card < J.card) :
    ∃ e ∈ J, e ∉ I ∧ unifIndep E k (insert e I) := by
  obtain ⟨hJk, hJE⟩ := hJ
  obtain ⟨e, heJ, heI⟩ := exists_mem_notMem_of_card_lt_card hIJ
  refine ⟨e, heJ, heI, ?_, ?_⟩
  · rw [card_insert_of_notMem heI]
    omega
  · rw [coe_insert]
    exact Set.insert_subset (hJE (mem_coe.2 heJ)) hI.2

/-- The uniform matroid of rank `k` on `E`, built from its independent sets. -/
def unif {α : Type*} [DecidableEq α] (E : Set α) (k : ℕ) : IndepMatroid α :=
  IndepMatroid.ofFinset E (unifIndep E k) ⟨by simp, by simp⟩
    (fun _ _ hJ hIJ => ⟨(card_le_card hIJ).trans hJ.1, (coe_subset.2 hIJ).trans hJ.2⟩)
    (unifIndep_aug E k) (fun _ hI => hI.2)
```
:::
