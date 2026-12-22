---
title: "Lời giải"
source: content/A7-commutative-algebra/03-noetherian-artinian/solutions.md
source_hash: "ba9ca548"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nart-opening
1. Xích là $(360) \subsetneq (180) \subsetneq (90) \subsetneq (45) \subsetneq (15) \subsetneq (5) \subsetneq (1)$. Mỗi bước thực sự chia phần tử sinh cho một số nguyên lớn hơn $1$, nên nó bỏ đi ít nhất một trong sáu thừa số nguyên tố của $360 = 2^3 \cdot 3^2 \cdot 5$.
2. Trường $\mathbb{Q}$ chỉ có hai iđêan $0$ và $\mathbb{Q}$, nên nó là Artin. Vành $\mathbb{Z}_{(p)}$ thì không, vì có xích $(p) \supsetneq (p^2) \supsetneq \cdots$.
3. Phép gán $x_1, \dots, x_n$ bằng $0$ triệt tiêu $(x_1, \dots, x_n)$ và giữ cố định $x_{n + 1}$, nên $x_{n + 1} \notin (x_1, \dots, x_n)$. Ngoài ra $x_1^n \notin (x_1^{n + 1})$, vì mọi phần tử khác không của $(x_1^{n + 1})$ đều có bậc ít nhất $n + 1$.
:::

::: answer chk:nart-noetherian
1. Vành này là ảnh của $\mathbb{Z}[x, y]$ qua $x \mapsto \sqrt{2}$, $y \mapsto \tfrac13$, nên nó là một $\mathbb{Z}$-đại số hữu hạn sinh, và là Noether theo phần 3 của @prop:nart-stability.
2. Ta có $72 = 2^3 \cdot 3^2$ và $\operatorname{rad}(72) = (6)$. Khi đó $(6)^N \subseteq (72)$ đúng khi $2^3 \mid 6^N$ và $3^2 \mid 6^N$, nên $N$ nhỏ nhất là $3$.
3. Iđêan $(x_1^2, x_2^2, \dots)$ là bao tuyến tính trên $k$ của các đơn thức chia hết cho một $x_i^2$ nào đó. Đơn thức $x_1 x_2 \cdots x_n$ không thuộc số đó.
:::

::: answer chk:nart-cohen
1. Nếu $x \in P$, thì $xa \in P$, vì $P$ là một iđêan.
2. Giả sử $f_1, \dots, f_m$ sinh ra $J_1$, và cho $N$ là một cận trên của chỉ số các biến xuất hiện trong chúng. Ánh xạ gửi $x_1, \dots, x_N$ tới $0$ và giữ cố định các biến còn lại triệt tiêu mọi $f_j$, vì không đa thức nào trong số đó có hạng tử tự do. Ánh xạ này giữ cố định $x_{2N}$, nên $x_{2N} \notin (f_1, \dots, f_m)$.
3. Iđêan $(2, x)$ là nguyên tố, vì $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$. Một phần tử sinh $f$ sẽ chia hết $2$ và $x$, nên $f = \pm 1$, trong khi $(2, x)$ là iđêan thực sự.
:::

::: answer chk:nart-artinian
1. Các iđêan tối đại là $(2)$, $(3)$, $(5)$, và căn lũy linh là giao $(30)$ của chúng. Khi đó $(30)^N = 0$ đúng khi $360 \mid 30^N$, nên $N$ nhỏ nhất là $3$.
2. Iđêan $(0)$ của $\mathbb{Z}$ là nguyên tố nhưng không tối đại.
3. Trên $\mathbb{F}_2$, ta có $x^4 - 1 = (x + 1)^4$, nên phổ chỉ gồm một điểm $(x + 1)$.
:::

::: answer chk:nart-akizuki
1. Xích là $\mathbb{Z}/360 \supseteq (2) \supseteq (4) \supseteq (8) \supseteq (24) \supseteq (72) \supseteq 0$, lần lượt với các iđêan $(2), (2), (2), (3), (3), (5)$. Các thương là $\mathbb{Z}/2$, $\mathbb{Z}/2$, $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/3$, $\mathbb{Z}/5$.
2. Có: $\mathbb{Z}_{(p)}/(p^n) \cong \mathbb{Z}/p^n$, với độ dài $n$.
3. Vành này không Noether, nên không áp dụng được @prop:nart-radical-power, và thật vậy, căn lũy linh của nó không lũy linh.
:::

::: answer chk:nart-structure
1. Ta có $\mathbb{Z}/72 \cong \mathbb{Z}/8 \times \mathbb{Z}/9$. Các phần tử lũy đẳng là $0$, $1$, $9$ (bằng $1$ theo môđun $8$ và bằng $0$ theo môđun $9$) và $64$ (bằng $0$ theo môđun $8$ và bằng $1$ theo môđun $9$).
2. Trên $\mathbb{R}$, đa thức $x^2 + 1$ bất khả quy, nên $\mathbb{R}[x]/(x^2 + 1)^2$ là vành địa phương. Trên $\mathbb{C}$, vành đó là $\mathbb{C}[x]/(x - i)^2 \times \mathbb{C}[x]/(x + i)^2$, không phải vành địa phương.
3. Ở đây $m = (x^4 - 1)/(x - 1) = x^3 + x^2 + x + 1$ và $m(1) = 4$, với $4^{-1} = 4$ trong $\mathbb{F}_5$. Vậy $e = 4x^3 + 4x^2 + 4x + 4$.
:::

::: answer chk:nart-local
1. Không gian $\mathfrak{m}/\mathfrak{m}^2$ có cơ sở $x, y$, không gian $\mathfrak{m}^2/\mathfrak{m}^3$ có cơ sở $xy$, và $\mathfrak{m}^3 = 0$. Vậy $\ell(A) = 1 + 2 + 1 = 4$.
2. Sáu iđêan: $A$, và các không gian con $0$, $(x)$, $(y)$, $(x + y)$, $\mathfrak{m}$ của $\mathfrak{m}$ (@exr:nart-square-zero).
3. Trong @eq:nart-finite-algebra, số hạng của iđêan đó ít nhất là $3$, nên nó là số hạng duy nhất và độ dài của nó là $1$. Khi đó $\mathfrak{m} = 0$, và vành là trường $\mathbb{Q}(\sqrt[3]{2})$.
:::

## Bài tập

::: solution exr:nart-zn-length
Một vành hữu hạn là Artin (A4, @prop:noeth-artinian-examples). Viết $n = p_1 p_2 \cdots p_s$ với các số nguyên tố $p_j$, có lặp lại khi cần. Trong xích $\mathbb{Z}/n \supseteq (p_1) \supseteq (p_1 p_2) \supseteq \dots \supseteq (p_1 \cdots p_s) = 0$, thương thứ $j$ có $p_j$ phần tử. Một môđun có cấp nguyên tố là môđun đơn, nên đây là một dãy hợp thành và $\ell(\mathbb{Z}/n) = s$. Với $360 = 2^3 \cdot 3^2 \cdot 5$, độ dài là $6$.
:::

::: solution exr:nart-cubic
Ta có $x^3 - x = x(x - 1)(x + 1)$, và định lý phần dư Trung Hoa cho $f \mapsto (f(0), f(1), f(-1))$. Các phần tử lũy đẳng của các nhân tử là $e_0 = 1 - x^2$, $e_1 = \tfrac12 x(x + 1)$ và $e_{-1} = \tfrac12 x(x - 1)$. Mỗi phần tử nhận giá trị $1$ tại nghiệm của chính nó và $0$ tại hai nghiệm còn lại, và $e_0 + e_1 + e_{-1} = 1$.
:::

::: solution exr:nart-chain
Các iđêan của $k[x]/(x^n)$ tương ứng với các iđêan $(g)$ của $k[x]$ chứa $x^n$, nên $g \mid x^n$ và ta có thể lấy $g = x^i$ với $0 \le i \le n$. Chúng lập thành xích $0 = (x^n) \subseteq \dots \subseteq (x) \subseteq (1)$. Mỗi thương $(x^i)/(x^{i + 1})$ là một bản sao của $k$, là môđun đơn, nên độ dài là $n$.
:::

::: solution exr:nart-radical-power
Iđêan $\operatorname{rad}(I)$ hữu hạn sinh, chẳng hạn bởi $a_1, \dots, a_m$, và $a_i^{n_i} \in I$ với các $n_i$ thích hợp. Khi đó $\operatorname{rad}(I)^N$ sinh bởi các tích $a_1^{j_1} \cdots a_m^{j_m}$ với $j_1 + \dots + j_m = N$. Với $N = n_1 + \dots + n_m - m + 1$, có một $j_i \ge n_i$, nên mỗi tích nằm trong $I$. Với $I = 0$, ta có $\operatorname{rad}(0) = \operatorname{nil}(A)$, nên $\operatorname{nil}(A)^N = 0$.
:::

::: solution exr:nart-primes-maximal
Cho $B = A/\mathfrak{p}$ và $x \neq 0$ trong $B$. Xích $(x) \supseteq (x^2) \supseteq \cdots$ dừng, nên $(x^n) = (x^{n + 1})$ với một $n$ nào đó, và $x^n = x^{n + 1} y$ với một $y$ nào đó. Khi đó $x^n (1 - xy) = 0$. Vì $B$ là miền nguyên và $x^n \neq 0$, ta có $xy = 1$. Vậy $B$ là một trường và $\mathfrak{p}$ là tối đại.
:::

::: solution exr:nart-finite-algebra
Ánh xạ @eq:nart-structure là $k$-tuyến tính, nên $\dim_k A = \sum_i \dim_k A_{\mathfrak{m}_i}$. Cho $(B, \mathfrak{n})$ là một trong các vành địa phương đó, với trường thặng dư $K = B/\mathfrak{n}$, theo Chương 2 chính là $A/\mathfrak{m}_i$. Một $B$-môđun đơn $S$ bằng $Bs$ với mọi $s \neq 0$, nên $S \cong B/\operatorname{Ann}(s)$, và $\operatorname{Ann}(s)$ là một iđêan tối đại, do đó bằng $\mathfrak{n}$. Vậy $S \cong K$. Một dãy hợp thành của $B$ có $\ell(B)$ thương, mỗi thương có số chiều $[K : k]$ trên $k$, và số chiều cộng tính dọc theo dãy. Vậy $\dim_k B = \ell(B) [K : k]$. Mỗi số hạng của tổng ít nhất là $1$, nên $r \le \dim_k A$.
:::

::: solution exr:nart-idempotents
Theo @thm:nart-structure, $A$ là một tích của $r$ vành địa phương. Một vành địa phương chỉ có các phần tử lũy đẳng $0$ và $1$, như @sec:nart-structure chỉ ra. Một phần tử của tích là lũy đẳng đúng khi mọi thành phần của nó là lũy đẳng, nên có $2^r$ phần tử như vậy. Với $\mathbb{Z}/n$, các iđêan tối đại là các $(p)$ với các số nguyên tố phân biệt $p \mid n$, nên $r$ là số các số nguyên tố đó. Một tập $S$ gồm các số nguyên tố này cho phần tử lũy đẳng bằng $1$ trong các nhân tử $\mathbb{Z}/p^e$ với $p \in S$ và bằng $0$ trong các nhân tử còn lại. Mỗi phần tử lũy đẳng đến từ đúng một tập $S$.
:::

::: solution exr:nart-embedded
Vành $A$ là một thương của $k[x, y]$, nên nó là Noether. Một iđêan nguyên tố của $k[x, y]$ chứa $x^2$ thì chứa $x$, nên các iđêan nguyên tố của $A$ tương ứng với các iđêan nguyên tố của $k[x, y]/(x) \cong k[y]$, và $\dim A = \dim k[y] = 1$. Xích $(y) \supseteq (y^2) \supseteq \cdots$ là thực sự: $y^n \notin (x^2, xy, y^{n + 1})$, vì không đơn thức nào trong ba đơn thức này chia hết $y^n$. Dù sao thì theo @thm:nart-akizuki, $A$ cũng không Artin.
:::

::: solution exr:nart-square-zero
Mọi phần tử của $A$ có dạng $c + u$ với $c \in k$ và $u \in \mathfrak{m}$, và $\mathfrak{m}^2 = 0$. Một iđêan khác $A$ không chứa phần tử khả nghịch nào, nên nó nằm trong $\mathfrak{m}$, và nó là một $k$-không gian con. Ngược lại, nếu $V \subseteq \mathfrak{m}$ là một không gian con và $v \in V$, thì $(c + u)v = cv \in V$. Với $k = \mathbb{F}_2$, không gian $\mathfrak{m}$ có năm không gian con: $0$, $(x)$, $(y)$, $(x + y)$ và chính $\mathfrak{m}$. Thêm chính $A$, ta được sáu iđêan. Một dãy hợp thành là $0 \subseteq (x) \subseteq \mathfrak{m} \subseteq A$, có độ dài $3$.
:::

::: solution exr:nart-product-primes
Gọi $P(I)$ là khẳng định: $I = A$, hoặc $I$ chứa một tích các iđêan nguyên tố chứa $I$. Khi đó $P(A)$ đúng. Cho $I \neq A$, và giả sử $P$ đúng với mọi iđêan lớn hơn $I$. Nếu $I$ là nguyên tố, ta lấy tích chỉ gồm chính $I$. Nếu không, có $a, b \notin I$ với $ab \in I$. Nếu $I + (a) = A$, thì $1 = u + ra$ với $u \in I$, và $b = ub + rab \in I$, điều này sai. Vậy $I + (a)$ là iđêan thực sự, và $I + (b)$ cũng vậy. Cả hai đều lớn hơn $I$, nên mỗi iđêan chứa một tích các iđêan nguyên tố chứa nó. Tích của hai tích đó nằm trong $(I + (a))(I + (b)) \subseteq I$, và mọi iđêan nguyên tố trong đó đều chứa $I$. Theo @prop:nart-noetherian-induction, $P$ đúng với mọi iđêan.

Nếu $\mathfrak{q}$ là một iđêan nguyên tố tối tiểu trên $I$ và $\mathfrak{p}_1 \cdots \mathfrak{p}_n \subseteq I \subseteq \mathfrak{q}$, thì $\mathfrak{p}_i \subseteq \mathfrak{q}$ với một $i$ nào đó. Vì $I \subseteq \mathfrak{p}_i$, tính tối tiểu cho $\mathfrak{q} = \mathfrak{p}_i$. Vậy các iđêan nguyên tố tối tiểu trên $I$ nằm trong số $\mathfrak{p}_1, \dots, \mathfrak{p}_n$.
:::

::: solution exr:nart-cohen
Nếu $A$ là Noether, mọi iđêan đều hữu hạn sinh (A4, @thm:noeth-equivalent). Về hợp của một xích, xem chứng minh trong bài. Với @eq:nart-cohen, vế phải nằm trong $P$, vì $p_i \in P$ và $a (P : a) \subseteq P$. Ngược lại, cho $x \in P \subseteq P + (a)$, khi đó $x = \sum r_i p_i + sa$. Suy ra $sa = x - \sum r_i p_i \in P$, nên $s \in (P : a)$, và $x$ nằm trong vế phải.

Mỗi phần tử sinh của $P + (a)$ có dạng $p + ra$ với $p \in P$, nên các phần tử $p$ xuất hiện, cùng với $a$, sinh ra $P + (a)$. Điều này cho $p_1, \dots, p_n$. Iđêan $(P : a)$ chứa $b \notin P$, nên nó lớn hơn $P$ và có các phần tử sinh $c_1, \dots, c_m$. Khi đó $P = (p_1, \dots, p_n, a c_1, \dots, a c_m)$ hữu hạn sinh.
:::

::: solution exr:nart-structure-unique
Cho $B = B_1 \times \dots \times B_s$ với các vành địa phương $(B_j, \mathfrak{n}_j)$. Như trong phần 4 của @prop:nart-stability, mọi iđêan của $B$ là một tích $I_1 \times \dots \times I_s$. Iđêan đó là nguyên tố đúng khi một nhân tử $I_j$ là nguyên tố và các nhân tử còn lại là toàn bộ vành, vì $B/(I_1 \times \dots \times I_s) \cong \prod_j B_j/I_j$ phải là một miền nguyên. Vậy các iđêan tối đại là các $M_j$ có $\mathfrak{n}_j$ ở vị trí $j$, và $s = r$. Cho $e_j$ là phần tử lũy đẳng có $1$ ở vị trí $j$. Phần tử này nằm ngoài $M_j$, nên nó trở thành khả nghịch trong $B_{M_j}$. Vì $e_j(1 - e_j) = 0$, phần tử $1 - e_j$ trở thành $0$, và $B_{M_j} \cong (B/(1 - e_j))_{M_j} \cong (B_j)_{\mathfrak{n}_j} = B_j$. Bước cuối đúng vì mọi phần tử của $B_j$ nằm ngoài $\mathfrak{n}_j$ đều khả nghịch.
:::

::: solution exr:nart-powers
Các iđêan nguyên tố của $A/\mathfrak{m}^n$ đến từ các iđêan nguyên tố của $A$ chứa $\mathfrak{m}^n$, do đó chứa $\mathfrak{m}$. Vậy $\mathfrak{m}/\mathfrak{m}^n$ là iđêan nguyên tố duy nhất, và nó là tối đại. Vành này là Noether theo @prop:nart-stability, nên nó là một vành địa phương Artin theo @thm:nart-akizuki. Theo @prop:nart-local-length, độ dài của nó là $\sum_{i < n} \dim_k \mathfrak{m}^i/\mathfrak{m}^{i + 1}$, với $k = A/\mathfrak{m}$. Với vành đa thức, $\mathfrak{m}^i/\mathfrak{m}^{i + 1}$ có cơ sở là các đơn thức bậc $i$, và có $\binom{i + d - 1}{d - 1}$ đơn thức như vậy. Tổng theo $i < n$ bằng $\binom{n + d - 1}{d}$, theo quy tắc $\binom{j}{d - 1} + \binom{j}{d} = \binom{j + 1}{d}$ và quy nạp theo $n$.
:::

::: solution exr:nart-finite-residue
Theo @thm:nart-structure, $A$ là một tích hữu hạn của các vành địa phương Artin $(B, \mathfrak{n})$, và mỗi vành có độ dài hữu hạn. Như trong @exr:nart-finite-algebra, mọi thương của một dãy hợp thành của $B$ đều đẳng cấu với $B/\mathfrak{n}$, một trường thặng dư của $A$, nên hữu hạn. Một môđun có một dãy lọc hữu hạn với các thương hữu hạn thì hữu hạn, nên $|B| = |B/\mathfrak{n}|^{\ell(B)}$. Do đó $A$ hữu hạn.
:::

::: solution exr:nart-akizuki
1. Với $a \neq 0$ trong $K$, iđêan $(a)$ khác không và nằm trong $K$, nên $(a) = K$. Ánh xạ $A \to K$, $x \mapsto xa$, là toàn ánh với hạt nhân $\operatorname{Ann}(a)$, nên $K \cong A/\operatorname{Ann}(a)$. Các iđêan của $A/\operatorname{Ann}(a)$ tương ứng với các môđun con của $K$, chỉ gồm $0$ và $K$. Vậy $\operatorname{Ann}(a)$ là một iđêan tối đại.
2. Xích $J \supseteq J^2 \supseteq \cdots$ dừng, nên $I = J^N$ thỏa $I^2 = I$. Giả sử $I \neq 0$. Tập các iđêan $K$ với $IK \neq 0$ chứa $A$, nên nó có một phần tử tối tiểu $K$. Chọn $a \in K$ với $Ia \neq 0$. Khi đó $(a) \subseteq K$ và $I(a) \neq 0$, nên $K = (a)$. Tiếp theo, $I(Ia) = I^2 a = Ia \neq 0$, và $Ia \subseteq (a)$, nên $Ia = (a)$ theo tính tối tiểu. Do đó $a = ya$ với một $y \in I \subseteq J$ nào đó. Vì $1 - y$ khả nghịch (A6, @thm:jrad-characterizations), ta có $a = 0$, mâu thuẫn với $Ia \neq 0$. Vậy $J^N = 0$, và nửa đầu của chứng minh @thm:nart-akizuki đi qua được.
3. Phần 2 dùng đơn vị $1$ hai lần: $a \in (a)$ cần $a = 1 \cdot a$, và $1 - y$ phải khả nghịch. Không có đơn vị $1$, iđêan sinh bởi $a$ là $\mathbb{Z}a + Aa$, và lập luận đổ vỡ.
:::

::: solution exr:nart-hopkins
1. Cho $L_1$ là cột thứ nhất, tức là các ma trận chỉ có phần tử ở vị trí $(1, 1)$, và $L_2$ là các ma trận chỉ có phần tử ở vị trí $(1, 2)$. Phép nhân trái với một ma trận tam giác trên biến $L_1$, $L_2$ và $L_1 + L_2$ vào chính chúng. Vậy $0 \subseteq L_1 \subseteq L_1 + L_2 \subseteq T$ là một xích iđêan trái có các thương với số chiều $1$ trên $k$, do đó là môđun đơn. Độ dài là $3$.
2. Tập $N$ các ma trận tam giác trên ngặt là một iđêan hai phía với $N^2 = 0$, nên nó nằm trong căn Jacobson. Thương $T/N \cong k \times k$ có căn bằng không, nên $N$ là căn.
3. Các thương $J^i/J^{i + 1}$ của xích $R \supseteq J \supseteq \dots \supseteq J^n = 0$ là các môđun trên vành nửa đơn $R/J$, nên chúng là tổng của các môđun đơn. Chúng là Artin, vì là thương của môđun con của $R$, nên mỗi thương là một tổng hữu hạn. Độ dài cộng tính dọc theo xích, như trong @lem:nart-chain-length.
:::

::: solution exr:nart-compute
Hàm `SplitZn(360)` trả về các nhân tử $8$, $9$, $5$ với các phần tử lũy đẳng $225$, $280$, $216$, và `Idempotents(360)` trả về tám tổng của @ex:nart-z360. Với $\mathbb{Q}[x]/(x^4 - 1)$, ta tính giá trị tại các nghiệm: $e_1$ bằng $1$ tại $x = 1$ và bằng $0$ tại $-1$ và $\pm i$. Tương tự, $e_{-1}$ chỉ bằng $1$ tại $-1$, và $e_i$ chỉ bằng $1$ tại $\pm i$. Tổng của ba phần tử bằng $1$, vì $e_1 + e_{-1} = \tfrac12 (x^2 + 1)$. Ngoài ra $e_1 + e_i = 1 - e_{-1}$ và $e_{-1} + e_i = 1 - e_1$. Cùng với $0$, đây là tám phần tử lũy đẳng.

Theo môđun $5$, ta có $\tfrac14 = 4$ và $\tfrac12 = 3$. Vậy $e_1 \equiv 4x^3 + 4x^2 + 4x + 4$, chính là kết quả cho nhân tử $x + 4 = x - 1$, và $e_{-1} \equiv x^3 + 4x^2 + x + 4$. Trên $\mathbb{F}_5$, ta có $x^2 + 1 = (x - 2)(x - 3)$, nên $e_i \equiv 2x^2 + 3$ tách thành hai phần tử lũy đẳng $3x^3 + x^2 + 2x + 4$ và $2x^3 + x^2 + 3x + 4$ của các nhân tử $x - 2$ và $x - 3$. Theo môđun $2$, các phân số không có nghĩa. Chương trình tìm được một nhân tử duy nhất $(x + 1)^4$ với phần tử lũy đẳng $1$, và vành là địa phương.
:::

::: solution exr:nart-lean
```lean
import Mathlib

example (R : Type*) [CommRing R] :
    IsArtinianRing R ↔ IsNoetherianRing R ∧ Ring.KrullDimLE 0 R := by
  exact isArtinianRing_iff_isNoetherianRing_krullDimLE_zero
```

Ở đây `Ring.KrullDimLE 0 R` nói rằng mọi iđêan nguyên tố của `R` đều tối đại, tức là điều kiện thứ hai của @thm:nart-akizuki.
:::
