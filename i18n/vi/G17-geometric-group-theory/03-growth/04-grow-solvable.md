---
title: "Các nhóm giải được"
source: content/G17-geometric-group-theory/03-growth/04-grow-solvable.md
source_hash: "3bf4dc7e"
translator: agent
reviewed_by: ""
---

Các nhóm abel và các nhóm lũy linh là giải được (@prop:solv-nilpotent-solvable), và chúng có tăng trưởng đa thức. Nhóm người thắp đèn cũng giải được, và nó có tăng trưởng theo hàm mũ. Mục này chứng tỏ rằng một nhóm giải được hữu hạn sinh không có khả năng thứ ba. Ta cần kết quả này cho bước cuối của định lý Gromov.

::: lemma lem:grow-milnor (Bổ đề Milnor)
Cho $G$ là một nhóm hữu hạn sinh có tăng trưởng dưới hàm mũ, và cho $\pi \colon G \to \mathbb{Z}$ là một đồng cấu lên toàn bộ $\mathbb{Z}$. Khi đó hạt nhân $K$ của $\pi$ là hữu hạn sinh.
:::

::: proof
Chọn $t \in G$ với $\pi(t) = 1$. Nếu $s_1, \dots, s_k$ sinh ra $G$, thì các phần tử $x_j = s_j t^{-\pi(s_j)}$ nằm trong $K$, và $t, x_1, \dots, x_k$ sinh ra $G$. Lấy các phần tử này và các nghịch đảo của chúng làm tập $S$. Một từ trong các phần tử đó là một tích của các nhân tử $t^i x_j^{\pm 1} t^{-i}$, với một lũy thừa của $t$ ở phía sau. Lũy thừa này là $1$ với một phần tử của $K$. Vậy $K$ được sinh bởi các phần tử $t^i x_j t^{-i}$ với $i \in \mathbb{Z}$ và $1 \leq j \leq k$.

Cố định $j$, viết $x = x_j$ và $y_i = t^i x t^{-i}$. Với $n \geq 0$ và $\epsilon_0, \dots, \epsilon_n \in \{ 0, 1 \}$, ta có
$$ x^{\epsilon_0} t \, x^{\epsilon_1} t \cdots x^{\epsilon_n} t = y_0^{\epsilon_0} y_1^{\epsilon_1} \cdots y_n^{\epsilon_n} \, t^{n+1} . $$ {#eq:grow-choices}
Độ dài không quá $2n + 2$. Nếu $2^{n+1}$ tích này khác nhau với mọi $n$, thì $b(2n + 2) \geq 2^{n+1}$ và tốc độ sẽ ít nhất là $\sqrt2$. Vậy với một $n$ nào đó, hai cách chọn khác nhau $\epsilon$ và $\delta$ cho cùng một tích. Cho $m$ là chỉ số lớn nhất với $\epsilon_m \neq \delta_m$. Ta giản ước các nhân tử bằng nhau ở phía bên phải và được $y_m \in \langle y_0, \dots, y_{m-1} \rangle$. Phép liên hợp bởi $t$ cho
$$ y_{m+1} \in \langle y_1, \dots, y_m \rangle \subseteq \langle y_0, \dots, y_{m-1} \rangle , $$
và bằng quy nạp, mọi $y_i$ với $i \geq 0$ nằm trong $\langle y_0, \dots, y_{m-1} \rangle$. Cũng lập luận đó với $t^{-1}$ thay cho $t$ cho một số $m'$ sao cho mọi $y_i$ với $i \leq 0$ nằm trong $\langle y_0, y_{-1}, \dots, y_{-m'+1} \rangle$. Vậy hữu hạn phần tử trong các $y_i$ sinh ra tất cả chúng. Điều này đúng với mỗi $j$, nên $K$ là hữu hạn sinh.
:::

Giả thiết về sự tăng trưởng là cần thiết. Với nhóm người thắp đèn và $\pi(A, p) = p$, hạt nhân là nhóm gồm mọi tập đèn hữu hạn. Hữu hạn tập chỉ sinh ra một nhóm hữu hạn, nên hạt nhân không hữu hạn sinh. Theo bổ đề, $L_2$ có tăng trưởng theo hàm mũ, và chứng minh này không cần công thức nào cho độ dài.

## Các nhóm đa cyclic

::: definition def:grow-polycyclic (Nhóm đa cyclic)
Một **nhóm đa cyclic** là một nhóm $G$ với một dãy các nhóm con $G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_l = 1$ sao cho mỗi $G_{i+1}$ chuẩn tắc trong $G_i$ và mỗi nhóm thương $G_i/G_{i+1}$ là cyclic. Ta gọi $l$ là độ dài của dãy.
:::

::: lemma lem:grow-polycyclic (Các quy tắc cho nhóm đa cyclic)
1. Các nhóm con và các nhóm thương của một nhóm đa cyclic là đa cyclic. Nếu $N$ chuẩn tắc trong $G$, và $N$ và $G/N$ là đa cyclic, thì $G$ là đa cyclic.
2. Mỗi nhóm con của một nhóm đa cyclic là hữu hạn sinh.
3. Các nhóm lũy linh hữu hạn sinh là đa cyclic.
:::

::: proof
*1.* Cho $G$ có dãy $(G_i)$. Với $H \leq G$, nhóm $(H \cap G_i)/(H \cap G_{i+1})$ nhúng được vào $G_i/G_{i+1}$, nên nó là cyclic. Với một nhóm thương cho bởi $q \colon G \to Q$, nhóm $q(G_i)/q(G_{i+1})$ là một nhóm thương của $G_i/G_{i+1}$. Với khẳng định cuối, hãy đặt nghịch ảnh của một dãy của $G/N$ trước một dãy của $N$.

*2.* Theo phần 1, chỉ cần xét chính nhóm $G$. Với mỗi $i$, chọn $g_i \in G_i$ có ảnh sinh ra $G_i/G_{i+1}$. Khi đó $g_0, \dots, g_{l-1}$ sinh ra $G$.

*3.* Theo Bước 1 trong chứng minh của @thm:grow-nilpotent, mỗi $\gamma_i/\gamma_{i+1}$ là một nhóm abel hữu hạn sinh. Vậy nó là một tích hữu hạn của các nhóm cyclic. Nghịch ảnh của các tích này cho dãy cần tìm.
:::

Một nhóm giải được không nhất thiết là đa cyclic: nhóm người thắp đèn là hữu hạn sinh và giải được, và nó có một nhóm con không hữu hạn sinh.

## Các ma trận

Một nhóm đa cyclic được tạo thành từ các nhóm cyclic. Một trong các nhóm đó tác động lên các nhóm khác bằng phép liên hợp, và trên một nhóm $\mathbb{Z}^r$ tác động này là một ma trận nguyên. Các trị riêng của nó quyết định sự tăng trưởng.

::: lemma lem:grow-kronecker (Định lý Kronecker)
Cho $M \in \mathrm{GL}(r, \mathbb{Z})$ chỉ có các trị riêng có môđun $1$ trong $\mathbb{C}$. Khi đó mỗi trị riêng của $M$ là một căn của đơn vị.
:::

::: proof
Với $k \geq 1$, đa thức đặc trưng của $M^k$ có các hệ số nguyên. Các nghiệm của nó là các số $\lambda^k$ ứng với các trị riêng $\lambda$ của $M$, nên chúng có môđun $1$. Hệ số của $X^{r-j}$, sai khác về dấu, là tổng của mọi tích gồm $j$ nghiệm, nên môđun của nó không quá $\binom{r}{j}$. Chỉ có hữu hạn đa thức như vậy, và tất cả chúng chỉ có hữu hạn nghiệm. Vậy với mỗi trị riêng $\lambda$, các số $\lambda, \lambda^2, \lambda^3, \dots$ nằm trong một tập hữu hạn. Khi đó $\lambda^k = \lambda^l$ với $k < l$ nào đó, và $\lambda^{l-k} = 1$.
:::

::: theorem thm:grow-milnor-wolf (Sự tăng trưởng của các nhóm giải được)
Một nhóm giải được hữu hạn sinh có tăng trưởng theo hàm mũ, hoặc nó lũy linh ảo và có tăng trưởng đa thức.
:::

Đây là **định lý Milnor-Wolf**. Milnor chứng minh rằng một nhóm giải được hữu hạn sinh không có tăng trưởng theo hàm mũ thì là đa cyclic [@milnor1968b], và Wolf xét các nhóm đa cyclic [@wolf1968]. Chứng minh của ta có cùng hai phần đó. Phần thứ nhất dùng @lem:grow-milnor, và phần thứ hai dùng các trị riêng.

::: proof
Các nhóm lũy linh ảo có tăng trưởng đa thức theo Mục 3.3. Vậy cho $G$ là hữu hạn sinh và giải được, và giả sử nó có tăng trưởng dưới hàm mũ. Ta chứng tỏ rằng $G$ là lũy linh ảo. Theo phần 2 của @prop:grow-invariant, mỗi nhóm con hữu hạn sinh của $G$ cũng có tăng trưởng dưới hàm mũ.

*Bước 1: nhóm $G$ là đa cyclic.* Trước hết, cho $N$ là một nhóm con chuẩn tắc của $G$ sao cho $G/N$ là abel. Khi đó $G/N \cong \mathbb{Z}^r \times F$ với một nhóm hữu hạn $F$ (@thm:fab-structure). Ta khẳng định rằng $N$ là hữu hạn sinh, bằng quy nạp theo $r$. Nếu $r = 0$, thì $N$ có chỉ số hữu hạn trong $G$. Nếu $r \geq 1$, hãy chiếu $G$ lên một nhân tử $\mathbb{Z}$. Theo @lem:grow-milnor, hạt nhân $K$ là hữu hạn sinh. Nó có tăng trưởng dưới hàm mũ, và $K/N \cong \mathbb{Z}^{r-1} \times F$. Vậy ta áp dụng được giả thiết quy nạp cho $K$ và $N$.

Bây giờ ta dùng quy nạp theo độ dài của dãy dẫn xuất (@def:solv-derived-series). Nếu $G$ là abel, thì nó là đa cyclic. Ngược lại, $N = [G, G]$ là hữu hạn sinh theo khẳng định trên, nó giải được với một dãy dẫn xuất ngắn hơn, và nó có tăng trưởng dưới hàm mũ. Vậy $N$ là đa cyclic, và $G$ cũng vậy theo @lem:grow-polycyclic.

*Bước 2: đưa về một nhóm lũy linh và thêm một phần tử.* Ta dùng quy nạp theo độ dài $l$ của một dãy cho nhóm đa cyclic $G$. Với $l = 0$, nhóm là tầm thường. Cho $l \geq 1$. Nhóm $G_1$ có một dãy với độ dài $l - 1$, nên nó có một nhóm con lũy linh $N_0$ có chỉ số hữu hạn $m$ nào đó. Nếu $G/G_1$ hữu hạn, thì $N_0$ có chỉ số hữu hạn trong $G$, và ta đã xong. Vậy giả sử $G/G_1 \cong \mathbb{Z}$, và cho $t \in G$ là một phần tử có ảnh sinh ra nhóm này.

Phép liên hợp bởi $t$ không nhất thiết đưa $N_0$ vào chính nó. Cho $N$ là giao của mọi nhóm con có chỉ số $m$ trong $G_1$. Theo @lem:wmet-finitely-many, có hữu hạn nhóm con như vậy, nên $N$ có chỉ số hữu hạn trong $G_1$. Mỗi tự đẳng cấu của $G_1$ hoán vị các nhóm con này, nên nó đưa $N$ lên chính nó. Ngoài ra $N \subseteq N_0$ là lũy linh. Vậy $tNt^{-1} = N$, và $N \langle t \rangle$ là một nhóm con. Nó có chỉ số hữu hạn trong $G = G_1 \langle t \rangle$: nếu $G_1$ là hợp của các lớp kề $g_i N$, thì $G$ là hợp của các $g_i N \langle t \rangle$. Chỉ cần xét $N \langle t \rangle$, nên từ đây trở đi cho $G = N \langle t \rangle$.

*Bước 3: các ma trận.* Cho $N = \gamma_1 \supseteq \gamma_2 \supseteq \dots \supseteq \gamma_{c+1} = 1$ là dãy tâm dưới của $N$. Ánh xạ $\tau(g) = tgt^{-1}$ đưa mỗi $\gamma_i$ lên chính nó và tác động lên $A_i = \gamma_i/\gamma_{i+1}$. Nhóm này là abel và hữu hạn sinh. Cho $F_i$ là nhóm con hữu hạn của nó gồm các phần tử có cấp hữu hạn. Khi đó $\tau$ tác động lên $A_i/F_i \cong \mathbb{Z}^{r_i}$ bằng một ma trận $M_i \in \mathrm{GL}(r_i, \mathbb{Z})$.

*Bước 4: mọi trị riêng có môđun $1$.* Giả sử $M = M_i$ có một trị riêng có môđun khác $1$. Tích của mọi trị riêng là $\det M = \pm 1$, nên có một trị riêng $\lambda$ với $|\lambda| > 1$. Chọn $k$ với $|\lambda|^k \geq 2$ và đặt $\mu = \lambda^k$. Chuyển vị của $M^k$ có trị riêng $\mu$. Vậy có một ánh xạ tuyến tính $\phi \colon \mathbb{C}^{r_i} \to \mathbb{C}$ với $\phi \neq 0$ và $\phi(M^k v) = \mu \, \phi(v)$ với mọi $v$. Chọn $v \in \mathbb{Z}^{r_i}$ với $\phi(v) \neq 0$, và $x \in \gamma_i$ có ảnh $v$ trong $A_i/F_i$. Với $u = t^k$, như trong @eq:grow-choices, ta có
$$ u x^{\epsilon_1} u x^{\epsilon_2} \cdots u x^{\epsilon_n} = \Big( \prod_{j=1}^{n} u^j x^{\epsilon_j} u^{-j} \Big) u^n , \qquad \epsilon_j \in \{ 0, 1 \} . $$ {#eq:grow-strings}
Tích trong ngoặc nằm trong $\gamma_i$, và $\phi$ đưa ảnh của nó trong $A_i/F_i$ đến $\phi(v) \sum_j \epsilon_j \mu^j$. Giả sử hai cách chọn $\epsilon$ và $\delta$ cho cùng một phần tử, và cho $m$ là chỉ số lớn nhất với $\epsilon_m \neq \delta_m$. Khi đó ta có
$$ |\mu|^m \leq \sum_{j=1}^{m-1} |\mu|^j = \frac{|\mu|^m - |\mu|}{|\mu| - 1} \leq |\mu|^m - |\mu| , $$
và đây là một mâu thuẫn. Vậy $2^n$ phần tử trong @eq:grow-strings khác nhau. Độ dài của chúng không quá $n(k|t| + |x|)$, nên $G$ có tăng trưởng theo hàm mũ. Điều này trái với giả thiết của ta.

*Bước 5: một nhóm con lũy linh.* Theo @lem:grow-kronecker, mọi trị riêng của mọi $M_i$ là căn của đơn vị. Chọn $k \geq 1$ sao cho $\lambda^k = 1$ với mỗi trị riêng đó, và sao cho $\sigma = \tau^k$ là ánh xạ đồng nhất trên mỗi nhóm hữu hạn $F_i$. Khi đó $M_i^k$ chỉ có trị riêng $1$. Theo định lý Cayley-Hamilton, $(M_i^k - 1)^{r_i} = 0$. Vậy $(\sigma - 1)^{r_i} A_i \subseteq F_i$ và $(\sigma - 1)^{r_i + 1} A_i = 0$.

Đặt $H = N \langle t^k \rangle$. Nhóm này có chỉ số hữu hạn trong $G$. Cho $\gamma_{i,j}$ là nghịch ảnh của $(\sigma - 1)^j A_i$ trong $\gamma_i$. Ta được dãy
$$ H \supseteq N = \gamma_{1,0} \supseteq \gamma_{1,1} \supseteq \dots \supseteq \gamma_{1,r_1+1} = \gamma_2 = \gamma_{2,0} \supseteq \gamma_{2,1} \supseteq \dots \supseteq 1 , $$
và ta chứng tỏ rằng nó là một dãy tâm (@def:solv-central-series). Nhóm $H/N$ là abel. Cho $y \in \gamma_{i,j}$. Với $g \in N$, ta có $[g, y] \in \gamma_{i+1} \subseteq \gamma_{i,j+1}$. Lớp của $[t^k, y] = \sigma(y) y^{-1}$ trong $A_i$ là $(\sigma - 1)$ áp dụng vào lớp của $y$, nên $[t^k, y] \in \gamma_{i,j+1}$. Vì $\sigma(A_i) = A_i$, ánh xạ $\sigma$ đưa ảnh của $\gamma_{i,j+1}$ trong $A_i$ lên chính nó. Các điều này cho thấy $N$ và $t^k$ chuẩn hóa $\gamma_{i,j+1}$, và $y$ nằm trong tâm theo modulo $\gamma_{i,j+1}$. Vậy $[H, \gamma_{i,j}] \subseteq \gamma_{i,j+1}$, và $H$ là lũy linh.
:::

::: example ex:grow-cat (Ba ma trận)
Cho $M \in \mathrm{GL}(2, \mathbb{Z})$, và cho $G_M = \mathbb{Z}^2 \rtimes \mathbb{Z}$ là nhóm trong đó $t$ tác động bởi $tvt^{-1} = Mv$.

- Với $M = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, các trị riêng là $\frac{3 \pm \sqrt5}{2}$, và trị riêng lớn hơn là $2.618$. Vậy $k = 1$ là đủ trong Bước 4. Với $v = (1, 0)$, các chuỗi $tv^{\epsilon_1} \cdots tv^{\epsilon_n}$ cho $2^n$ phần tử khác nhau có độ dài không quá $2n$, và tốc độ ít nhất là $\sqrt2$ (@fig:grow-solvable).
- Với $M = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, trị riêng duy nhất là $1$. Nhóm này là $H(\mathbb{Z})$: lấy $x = t$, và lấy các phần tử $z^a y^b$ cho $v$. Nó có bậc $4$.
- Với $M = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, các trị riêng là $\pm i$ và $M^4 = 1$. Nhóm con $\mathbb{Z}^2 \langle t^4 \rangle \cong \mathbb{Z}^3$ có chỉ số $4$, nên bậc là $3$.
:::

::: figure fig:grow-solvable {fig=g17-grow-solvable width=1.0}
Các chuỗi $tv^{\epsilon_1} tv^{\epsilon_2} \cdots tv^{\epsilon_n}$ trong $\mathbb{Z}^2 \rtimes \mathbb{Z}$ cho ma trận thứ nhất của @ex:grow-cat và $v = (1, 0)$. (a) Với $n = 3$, các cách chọn cho một cây nhị phân. Mỗi đường đi cộng thêm $0$ hoặc $M^jv$ trong bước $j$. (b) Với $n = 6$, có $2^6 = 64$ tổng $\sum \epsilon_j M^j v$, tất cả đều khác nhau. Chúng nằm gần đường thẳng của trị riêng lớn hơn.
:::

::: check chk:grow-solvable
1. Trong chứng minh của @lem:grow-milnor, bạn có thể lấy $y_m$ nào với $G = H(\mathbb{Z})$, $\pi(p, q, r) = p$, $t = x$ và phần tử sinh $y$ của $K$?
2. Vì sao $\lambda = \frac{3 + 4i}{5}$ không phải là trị riêng của một ma trận trong $\mathrm{GL}(r, \mathbb{Z})$ mà mọi trị riêng đều có môđun $1$?
3. Dùng @lem:grow-milnor, chứng tỏ rằng $BS(1, 2)$ có tăng trưởng theo hàm mũ.
:::
