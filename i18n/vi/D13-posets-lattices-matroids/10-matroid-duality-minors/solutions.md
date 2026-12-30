---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/solutions.md
source_hash: "58c58bbe"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mdm-opening
1. Còn lại các cạnh $a$ và $c$. Cạnh $a^{*}$ nối đỉnh ngoài với đỉnh của tam giác $abc$, và $c^{*}$ nối các đỉnh của hai tam giác. Vậy $\{a^{*}, c^{*}\}$ là một cây khung của $G^{*}$.
2. Cạnh $c^{*}$ nối các đỉnh của hai tam giác $abc$ và $cde$. Các cây khung của $G^{*}$ chứa $c^{*}$ là $\{c^{*}, x^{*}\}$ với $x = a, b, d, e$, tức là bốn cây. Các cây khung của $G$ không chứa $c$ là bốn đường đi nhận được từ chu trình $a, d, e, b$ khi bỏ đi một cạnh. Song ánh cho $\{c^{*}, x^{*}\}$ tương ứng với cây $E \setminus \{c, x\}$.
3. Cạnh mới $f$ nằm bên trong một mặt, và cả hai phía của nó đều là mặt đó. Vậy $f^{*}$ là một khuyên tại đỉnh của mặt đó. Mọi cây khung đều chứa $f$, nên không có cây khung nào thiếu $f$.
:::

::: answer chk:mdm-dual
1. Một cây là cây khung duy nhất của chính nó, nên mỗi cạnh trong $n - 1$ cạnh của nó nằm trong mọi cơ sở và là một phần tử đối khuyên. Matroid đối ngẫu có tập rỗng là cơ sở duy nhất, nên nó là $U_{0,n-1}$.
2. Ở đây $r(E) = 3$. Tập $E \setminus \{c\}$ là chu trình $a, d, e, b$ có hạng 3, nên $r^{*}(\{c\}) = 1 - 3 + 3 = 1$. Tập $\{c, d, e\}$ là một tam giác có hạng 2, nên $r^{*}(\{a, b\}) = 2 - 3 + 2 = 1$. Vậy $a$ và $b$ song song trong $M(G)^{*}$, giống như $a^{*}$ và $b^{*}$ trong $G^{*}$.
3. Một khuyên không nằm trong cơ sở nào, nên nó nằm trong mọi phần bù của một cơ sở, tức là trong mọi cơ sở của matroid đối ngẫu. Trong một đồ thị phẳng đã vẽ, một khuyên $e$ tách các mặt bên trong nó khỏi các mặt bên ngoài nó, và $e^{*}$ nối một mặt bên trong với một mặt bên ngoài. Vậy $e^{*}$ là một cầu của $G^{*}$, tức là một cạnh không nằm trên chu trình nào.
:::

::: answer chk:mdm-minors
1. Trong $U_{2,4} \setminus e$, mọi tập có nhiều nhất 2 trong 3 phần tử còn lại đều độc lập, nên $U_{2,4} \setminus e = U_{2,3}$. Trong $U_{2,4} / e$, hạng của một tập $A$ là $\min(\lvert A \rvert + 1, 2) - 1 = \min(\lvert A \rvert, 1)$, nên $U_{2,4} / e = U_{1,3}$.
2. Phần 1 cho $(M \setminus e)^{*} = M^{*} / e$. Vì $e$ là một phần tử khuyên của $M^{*}$, co nó cũng như xóa nó, nên $M^{*} / e = M^{*} \setminus e$.
3. Các phẳng nằm trên $\{12, 34\}$ là $\{12, 34\}$ và $E$. Co $12$ và $34$ thì còn lại hai đỉnh được nối bởi bốn cạnh $13, 14, 23, 24$. Vậy $M(K_4) / \{12, 34\} = U_{1,4}$, và hai phẳng của nó tương ứng với hai phẳng nằm trên $\{12, 34\}$.
:::

::: answer chk:mdm-planar
1. Vẽ $C_n$ thành một đường tròn. Đồ thị đối ngẫu $H$ của nó có hai đỉnh, ở trong và ở ngoài, được nối bởi $n$ cạnh. Vậy $M(H) = U_{1,n} = U_{n-1,n}^{*}$.
2. $M(K_4)$ có hạng 3 và 6 phần tử, nên $H'$ sẽ có 4 đỉnh và 6 cạnh. Tổng các bậc bằng $12 = 4 \cdot 3$, nên không có gì buộc phải có một đỉnh bậc nhiều nhất 2. Không có mâu thuẫn, và thật vậy $K_4$ là đồ thị phẳng.
3. Mọi minor của một matroid đối đồ thị là matroid đối đồ thị: nếu $N$ là một minor của $M^{*}$ thì $N^{*}$ là một minor của $M$ theo phần 1 của @prop:mdm-minors, và minor của các matroid đồ thị là matroid đồ thị. Không phải mọi minor đều là matroid đồ thị: $M(K_{3,3})^{*}$ là một minor của chính nó và không là matroid đồ thị.
:::

::: answer chk:mdm-representations
1. Phần tử 3 là một phần tử khuyên, và hai phần tử 1 và 2 song song, vì $(2) = 2 \cdot (1)$. Ma trận đã ở dạng chuẩn đối với cơ sở $\{1\}$.
2. Ở đây $D = (2 \;\; 0)$, và $-D^{\mathsf{T}}$ có cột $(1, 0)$ trên $\mathbb{F}_3$. Vậy matroid đối ngẫu có ma trận với các hàng $(1, 1, 0)$ và $(0, 0, 1)$. Phần tử 3, một phần tử khuyên của matroid, là một phần tử đối khuyên của matroid đối ngẫu.
3. Theo @prop:mdm-line, nhiều nhất là $5 + 1 = 6$ phần tử.
:::

::: answer chk:mdm-binary
1. Các cột của $12, 13, 14$ là các vectơ đơn vị. Các mạch cơ bản là $\{12, 13, 23\}$, $\{12, 14, 24\}$ và $\{13, 14, 34\}$, nên các cột của $23, 24, 34$ lần lượt là $(1, 1, 0)$, $(1, 0, 1)$ và $(0, 1, 1)$.
2. Mạch duy nhất của $U_{2,3}$ là $E$. Các đối mạch là các mạch của $U_{2,3}^{*} = U_{1,3}$, tức là ba cặp phần tử. Mỗi cặp có chung với $E$ đúng 2 phần tử.
3. Không. Trong $U_{3,5} / e$, hạng của $A$ là $\min(\lvert A \rvert + 1, 3) - 1 = \min(\lvert A \rvert, 2)$, nên $U_{3,5} / e \cong U_{2,4}$.
:::

::: answer chk:mdm-fano-vamos
1. $\det(4, 5, 6) = 1 \cdot (0 \cdot z - 1 \cdot y) - 1 \cdot (x z - 0) = -(y + x z)$. Với $x = y = z = 1$, định thức này bằng $-2$.
2. Có, trong cả hai trường hợp, theo @prop:mdm-fano, vì $1 + 1 \neq 0$ trong $\mathbb{F}_5$ và trong $\mathbb{Q}$.
3. Vế trái bằng $2 + 2 + 4 + 4 + 3 = 15$, vì $aa'bb' \in \mathcal{H}$. Vế phải bằng $4 + 3 + 3 + 3 + 3 = 16$. Bất đẳng thức đúng với cách chọn này.
:::

::: answer chk:mdm-connected
1. Mỗi tam giác là một mạch. Một chu trình không thể đi qua đỉnh chung hai lần, nên không mạch nào có phần tử chung với cả hai tam giác. Hai tam giác là các thành phần.
2. Cả hai. $K_4 \setminus e$ và $K_4 / e$ là 2-liên thông, lần lượt có 4 và 3 đỉnh và không có khuyên, nên @prop:mdm-graph-connected áp dụng được.
3. Không, và không. $U_{0,2}$ có hai phần tử khuyên, và $U_{1,1} \oplus U_{1,1}$ có hai phần tử đối khuyên, mỗi phần tử là một thành phần theo phần 4 của @prop:mdm-components.
:::

::: answer chk:mdm-frontier
1. Theo @prop:mdm-line, $U_{2,5}$ không là tam phân. Theo phần 2 và phần 3 của @prop:mdm-minors, mỗi minor khác $U_{2,5}$ là một minor của $U_{2,5} \setminus e \cong U_{2,4}$ hoặc của $U_{2,5} / e \cong U_{1,4}$ với một $e$ nào đó. Cả hai đều là tam phân, theo @prop:mdm-line và ma trận $(1 \; 1 \; 1 \; 1)$. Minor của các matroid tam phân là tam phân theo phần 3 của @prop:mdm-representable-dual.
2. $M(K_4)$ là matroid đồ thị, nên nó là chính quy theo @sec:mdm-binary, và nói riêng là tam phân. $F_7^-$ không là nhị phân theo @prop:mdm-fano, nên nó không là chính quy.
3. Xếp $B_1$ theo thứ tự $e_1, e_2$ và $B_2$ theo thứ tự $e_1 + e_2, e_1$. Các cột $\{e_1, e_1 + e_2\}$ và $\{e_2, e_1\}$ là các cơ sở. Thứ tự kia của $B_2$ không được, vì cột đầu tiên khi đó sẽ là $\{e_1, e_1\}$.
:::

## Bài tập

::: solution exr:mdm-u25-dual
Mọi tập có nhiều nhất 2 phần tử đều độc lập và mọi tập có 3 phần tử đều phụ thuộc, nên các mạch là $\binom{5}{3} = 10$ tập có kích thước 3. Các đối mạch là các mạch của $U_{2,5}^{*} = U_{3,5}$, tức là $5$ tập có kích thước 4. Kiểm tra bằng phần 3: không có hai phần tử nào của $U_{2,5}$ song song, nên các phẳng hạng 1, tức là các siêu phẳng, là năm tập một phần tử, và phần bù của chúng là các tập có kích thước 4.
:::

::: solution exr:mdm-coloops
Cho $e$ nằm trong một mạch $C$. Tập $C \setminus \{e\}$ sinh ra $e$, nên $r(E \setminus \{e\}) = r(E)$ và $E \setminus \{e\}$ chứa một cơ sở. Vậy $e$ không nằm trong mọi cơ sở, và $e$ không là phần tử đối khuyên. Ngược lại, cho $e$ không là phần tử đối khuyên, và lấy một cơ sở $B$ với $e \notin B$. Theo @prop:mtd-fundamental, $B \cup \{e\}$ chứa một mạch $C(e, B)$ đi qua $e$. Trong một đồ thị, các phần tử đối khuyên là các cầu, tức là các cạnh không nằm trên chu trình nào.
:::

::: solution exr:mdm-k4-cocircuits
Theo @prop:mdm-bonds, các đối mạch là các lát cắt tối tiểu. Một lát cắt tối tiểu chia tập đỉnh thành hai tập mà mỗi tập vẫn liên thông. Tách riêng một đỉnh, ta được 4 hình sao, mỗi hình sao có 3 cạnh. Chia tập đỉnh thành hai cặp, ta được 3 tập có 4 cạnh, tức là các chu trình độ dài 4. Vậy có 7 đối mạch. Phần bù của chúng là 4 tam giác và 3 cặp cạnh không có đầu mút chung, tức là 7 phẳng hạng 2, và đây là các siêu phẳng vì $r(E) = 3$.
:::

::: solution exr:mdm-binary-dual
Ma trận có dạng $(I_2 \mid D)$ với $D = \left(\begin{smallmatrix} 1 & 1 \\ 1 & 0 \end{smallmatrix}\right)$. Trên $\mathbb{F}_2$ ta có $-D^{\mathsf{T}} = D^{\mathsf{T}}$, nên $M^{*}$ có ma trận với các hàng $(1, 1, 1, 0)$ và $(1, 0, 0, 1)$. Mỗi hàng của $A$ có tích vô hướng bằng $0$ với mỗi hàng này. Trong $M$, các cột của 1 và 4 bằng nhau, nên $\{1, 4\}$ là cặp song song. Trong $M^{*}$, các cột của 2 và 3 bằng nhau, nên $\{2, 3\}$ là cặp song song.
:::

::: solution exr:mdm-loop-components
Phần tử 4 là một phần tử khuyên, và $\{4\}$ là một thành phần. Hai phần tử 1 và 2 song song. Vì $(1, 0) + (0, 1) = (1, 1)$, các tập $\{1, 3, 5\}$ và $\{2, 3, 5\}$ là các mạch. Vậy các thành phần là $\{1, 2, 3, 5\}$ và $\{4\}$. Phần 2 đúng: $r(E) = 2 = r(\{1, 2, 3, 5\}) + r(\{4\}) = 2 + 0$.
:::

::: solution exr:mdm-circuit-cocircuit
Giả sử $C$ là một mạch và $D$ là một đối mạch với $C \cap D = \{e\}$. Theo phần 3 của @prop:mdm-cocircuits, $H = E \setminus D$ là một siêu phẳng, nên là một phẳng. Vì $C \setminus \{e\}$ độc lập và $C$ phụ thuộc, ta có $r(C) = r(C \setminus \{e\})$, nên $e \in \operatorname{cl}(C \setminus \{e\})$ theo @eq:mtd-closure. Vì $C \setminus \{e\} \subseteq H$, @thm:mtd-closure cho $e \in \operatorname{cl}(H) = H$. Nhưng $e \in D$, mâu thuẫn.
:::

::: solution exr:mdm-uniform-minors
Hàm hạng của $U_{k,n}$ là $r(A) = \min(\lvert A \rvert, k)$. Trên $E \setminus \{e\}$, phép xóa giữ nguyên hàm này, nên $U_{k,n} \setminus e \cong U_{k,n-1}$ nếu $k \le n - 1$, và $U_{n,n} \setminus e \cong U_{n-1,n-1}$. Với $k \ge 1$, phép co có hạng $\min(\lvert A \rvert + 1, k) - 1 = \min(\lvert A \rvert, k - 1)$, nên nó là $U_{k-1,n-1}$. Với $k = 0$, phần tử $e$ là một phần tử khuyên và $U_{0,n} / e = U_{0,n} \setminus e \cong U_{0,n-1}$. Theo phần 2 và phần 3 của @prop:mdm-minors, mỗi minor nhận được bằng cách xóa hoặc co từng phần tử một, nên phép quy nạp chỉ ra rằng nó là matroid đều.
:::

::: solution exr:mdm-rank-two-f3
Bốn cột phải khác không, và không có hai cột nào song song. Cột $(1, x)$ song song với $(1, 0)$ khi và chỉ khi $x = 0$, và không bao giờ song song với $(0, 1)$. Hai cột $(1, x)$ và $(1, y)$ song song khi và chỉ khi $x = y$. Vậy $x, y \in \{1, 2\}$ và $x \neq y$, tức là $(x, y) = (1, 2)$ hoặc $(2, 1)$. Với khẳng định thứ hai, đổi tên các phần tử sao cho $\{1, 2\}$ là một cơ sở và lấy dạng chuẩn $(I_2 \mid D)$ của @prop:mdm-standard-form. Không phần tử nào của $D$ bằng $0$, vì nếu không thì một cột sẽ bằng $0$ hoặc song song với một cột đơn vị. Nhân các cột 3 và 4 với các số khác không thích hợp thì hàng đầu tiên trở thành $(1, 0, 1, 1)$.
:::

::: solution exr:mdm-k4-self-dual
Các mạch của $M(K_4)$ là 4 tam giác và 3 chu trình độ dài 4. Ba cạnh của tam giác trên $\{u, v, w\}$ không có đầu mút là đỉnh thứ tư $z$, nên ảnh của chúng là ba cạnh tại $z$, tức là lát cắt tối tiểu $\delta(z)$. Chu trình $1, 2, 3, 4$ độ dài 4 có các cạnh $12, 23, 34, 14$, và $\sigma$ đổi chỗ $12$ và $34$, và đổi chỗ $23$ và $14$. Vậy $\sigma$ biến chu trình này thành chính nó, và tập này cũng là lát cắt tối tiểu giữa $\{1, 3\}$ và $\{2, 4\}$. Vậy $\sigma$ biến 7 mạch thành 7 đối mạch đã tìm trong @exr:mdm-k4-cocircuits. Một matroid được xác định bởi các mạch của nó (@thm:mtd-circuits), nên $\sigma$ là một phép đẳng cấu từ $M(K_4)$ đến $M(K_4)^{*}$.
:::

::: solution exr:mdm-two-drawings
Đồ thị có 6 đỉnh và 8 cạnh, nên theo @thm:euler-formula, một cách vẽ có $8 - 6 + 2 = 4$ mặt. Mỗi mặt nằm giữa hai đường đi kề nhau quanh $u$ (phần 2 của @thm:kur-plane-facts), và độ dài biên của mặt đó bằng tổng độ dài của hai đường đi. Thứ tự $1, 2, 2, 3$ cho các độ dài mặt $3, 4, 5, 4$, và thứ tự $1, 2, 3, 2$ cho $3, 5, 5, 3$. Mỗi cạnh nằm trên một chu trình, nên nó giáp với hai mặt khác nhau (phần 1 của @thm:kur-plane-facts). Vậy bậc của một đỉnh của đồ thị đối ngẫu là độ dài của mặt tương ứng (@prop:kur-dual-faces), và hai danh sách bậc khác nhau. Theo @prop:mdm-plane-dual, cả hai đồ thị đối ngẫu đều có matroid chu trình $M(G)^{*}$.
:::

::: solution exr:mdm-binary-count
Các số đếm cho $0, 1, \dots, 5$ phần tử là $1, 2, 4, 8, 16, 32$, như trong bảng của @sec:mdm-frontier. Trên 5 phần tử có sáu matroid không là nhị phân. Ba matroid trong số đó có hạng 2: $U_{2,5}$, $U_{2,4}$ thêm một phần tử song song với một phần tử, và $U_{2,4}$ thêm một phần tử khuyên. Ba matroid còn lại là đối ngẫu của chúng và có hạng 3: $U_{3,5}$, đối ngẫu của matroid thứ hai, và $U_{2,4} \oplus U_{1,1}$. Xóa hoặc co phần tử thêm vào, ta được $U_{2,4}$. Chương trình của chúng tôi xác nhận danh sách này.
:::

::: solution exr:mdm-ingleton-graph
Trong chu trình độ dài 4, mọi tập có nhiều nhất 3 cạnh đều độc lập. Vậy vế trái bằng $1 + 1 + 3 + 3 + 2 = 10$, và vế phải bằng $2 \cdot 5 = 10$: đẳng thức xảy ra. Trong $U_{2,4}$, vế trái bằng $1 + 1 + 2 + 2 + 2 = 8$ và vế phải bằng $10$.
:::

::: solution exr:mdm-sum-flats
Cho $X = A_1 \cup A_2$ với $A_i \subseteq E_i$. Với $e \in E_1$, @def:mdm-direct-sum cho $r(X \cup \{e\}) - r(X) = r_1(A_1 \cup \{e\}) - r_1(A_1)$. Vậy $\operatorname{cl}(X) = \operatorname{cl}_1(A_1) \cup \operatorname{cl}_2(A_2)$, và $X$ là một phẳng khi và chỉ khi $A_1$ và $A_2$ là các phẳng. Ánh xạ $(F_1, F_2) \mapsto F_1 \cup F_2$ là một song ánh từ các cặp phẳng đến các phẳng, và $F_1 \cup F_2 \subseteq F_1' \cup F_2'$ khi và chỉ khi $F_1 \subseteq F_1'$ và $F_2 \subseteq F_2'$. Vậy nó là một phép đẳng cấu từ tích, được sắp thứ tự theo từng tọa độ, lên $L(M_1 \oplus M_2)$.
:::

::: solution exr:mdm-mod-p
Cho $S$ là một tập gồm $s$ cột, và cho $A_S$ là ma trận của các cột này. Trên mọi trường, $S$ độc lập khi và chỉ khi $A_S$ có hạng $s$. Theo @thm:row-rank-column-rank, điều này đúng khi và chỉ khi $s$ hàng nào đó của $A_S$ độc lập, tức là khi một ma trận con cỡ $s \times s$ nào đó có định thức khác $0$ (@thm:det-invertible). Một định thức là một tổng các tích của các phần tử ma trận, kèm theo dấu (@thm:det-formula). Vì thế trên $\mathbb{F}_p$, nó bằng định thức tính trên các số nguyên, lấy theo modulo $p$. Nếu $S$ độc lập trên $\mathbb{F}_p$ thì một định thức nguyên như vậy không chia hết cho $p$, nên nó khác $0$, và $S$ độc lập trên $\mathbb{Q}$. Với mỗi $S$ độc lập trên $\mathbb{Q}$, chọn một định thức $d_S$ khác $0$. Chỉ hữu hạn số nguyên tố chia hết một $d_S$ nào đó. Với mọi số nguyên tố khác, các tập độc lập trên $\mathbb{F}_p$ và trên $\mathbb{Q}$ trùng nhau. Với ma trận của @def:mtd-fano, các định thức bằng $0$, $\pm 1$ hoặc $\pm 2$, như trong chứng minh của @prop:mdm-fano. Vậy chỉ $p = 2$ là ngoại lệ: nó cho $F_7$, và mọi số nguyên tố lẻ cho $F_7^-$.
:::

::: solution exr:mdm-wheel
Vẽ vành thành một đường tròn, với đỉnh tâm ở bên trong. Các mặt là $n$ tam giác $t_i = h v_i v_{i+1}$, với $v_{n+1} = v_1$, và mặt ngoài $o$. Cạnh vành $v_i v_{i+1}$ ngăn cách $t_i$ với $o$, và nan hoa $h v_{i+1}$ ngăn cách $t_i$ với $t_{i+1}$. Vậy đồ thị đối ngẫu có chu trình $t_1 t_2 \cdots t_n$ và đỉnh tâm $o$ nối với mỗi $t_i$: đó là $W_n$. Theo @prop:mdm-plane-dual, $M(W_n)^{*} \cong M(W_n)$. Bỏ $h$ thì còn lại một chu trình, và bỏ $v_i$ thì còn lại một đồ thị liên thông, nên $W_n$ là 2-liên thông. Theo @prop:mdm-graph-connected, $M(W_n)$ liên thông. Mỗi cạnh nằm trong một tam giác $h v_i v_{i+1}$. Ba cạnh tại một đỉnh vành $v_i$ tạo thành một lát cắt tối tiểu, vì $W_n - v_i$ liên thông, và mỗi cạnh nằm tại một đỉnh vành nào đó. Theo @prop:mdm-bonds, các lát cắt tối tiểu này là các đối mạch có ba phần tử.
:::

::: solution exr:mdm-whitney
1. Bỏ $\delta(v)$ thì còn lại hai thành phần $\{v\}$ và $G - v$, và $G - v$ liên thông. Mỗi tập con thực sự của $\delta(v)$ để lại một cạnh từ $v$ đến $G - v$. Vậy $\delta(v)$ là một lát cắt tối tiểu. Matroid $M(G) \setminus \delta(v)$ là matroid chu trình của $G - v$. Đồ thị này có ít nhất 3 đỉnh, và bỏ thêm một đỉnh thì nó vẫn liên thông, nên nó là 2-liên thông. Theo @prop:mdm-graph-connected, $M(G - v)$ liên thông.
2. Giả sử $G \setminus D$ có từ ba thành phần trở lên. Khi đó một cạnh $f \in D$ nối hai thành phần trong số đó, và $D \setminus \{f\}$ vẫn làm tăng số thành phần, trái với tính tối tiểu của $D$. Vậy $G \setminus D$ có hai thành phần, với các tập đỉnh $X$ và $Y$, và mỗi cạnh của $D$ nối $X$ với $Y$. Nếu $X = \{x\}$ thì $D$ chứa mọi cạnh tại $x$, nên $D = \delta(x)$. Vậy $X$ và $Y$ đều có ít nhất 2 đỉnh, và mỗi phía chứa một cạnh. Mỗi chu trình của $G \setminus D$ nằm trong $X$ hoặc nằm trong $Y$. Vậy không mạch nào của $M(G) \setminus D$ chứa cạnh ở cả hai phía, và $M(G) \setminus D$ không liên thông.
3. Theo @prop:mdm-bonds, các lát cắt tối tiểu là các đối mạch, nên bước 1 và bước 2 cho khẳng định thứ nhất. Mỗi đỉnh có ít nhất 3 đỉnh kề. Thật vậy, đồ thị có ít nhất 4 đỉnh, nên nếu một đỉnh có nhiều nhất 2 đỉnh kề thì bỏ các đỉnh kề này sẽ tách nó khỏi các đỉnh khác. Nếu $\delta(u) = \delta(v)$ với $u \neq v$ thì mỗi cạnh tại $u$ đi đến $v$, nên $u$ chỉ có một đỉnh kề, mâu thuẫn.
4. Một phép đẳng cấu matroid biến cơ sở thành cơ sở, nên nó biến $M(G)^{*}$ thành $M(H)^{*}$ và biến $M(G) \setminus D$ thành $M(H) \setminus \varphi(D)$. Theo bước 3, $\varphi$ biến các tập $\delta(v)$ của $G$ thành các tập $\delta(v)$ của $H$, và mỗi tập $\delta(w)$ của $H$ là ảnh của một tập $\delta(v)$ nào đó. Điều này cho một song ánh $\psi$ giữa các tập đỉnh sao cho $\varphi(\delta(v)) = \delta(\psi(v))$. Một cạnh $e = uv$ nằm trong đúng hai tập $\delta(u)$ và $\delta(v)$. Vậy $\varphi(e)$ nằm trong đúng hai tập $\delta(\psi(u))$ và $\delta(\psi(v))$, và nối $\psi(u)$ với $\psi(v)$. Vậy $\psi$ và $\varphi$ tạo thành một phép đẳng cấu đồ thị.

Trong đường đi và hình sao có ba cạnh, một số đỉnh chỉ có một đỉnh kề, nên hai đồ thị này không 3-liên thông.
:::

::: solution exr:mdm-lean-dual-dual
Mathlib chứng minh điều này dưới tên `Matroid.dual_dual`.

```lean
import Mathlib

example {α : Type*} (M : Matroid α) : M.dual.dual = M :=
  Matroid.dual_dual M
```
:::
