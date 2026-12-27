---
title: "Lời giải"
source: content/F8-model-theory/10-morley-rank/solutions.md
source_hash: "275a3f64"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:morr-opening
1. Lấy các tập $\{a\} \times M^2$ với $a \in M$. Chúng đôi một rời nhau, và $(x, y) \mapsto (a, x, y)$ là một song ánh định nghĩa được từ $M^2$, tập có cỡ ít nhất là $2$.
2. Với mỗi $x \in \mathbb{C}$, phương trình $y^2 = 1 - x^2$ có một nghiệm $y$. Vậy đường tròn là vô hạn, và các điểm của nó cho thấy cỡ của nó ít nhất là $1$. Ánh xạ $(x, y) \mapsto x + iy$ là song ánh cần tìm: ta có $(x + iy)(x - iy) = 1$, nên giá trị này khác $0$. Với $t \neq 0$, điểm duy nhất có $x + iy = t$ thỏa mãn $x - iy = 1/t$, nên $x = (t + 1/t)/2$ và $y = (t - 1/t)/(2i)$.
3. Mỗi lớp định nghĩa được, đó là tập các $x$ với $E(x, a)$. Lớp này vô hạn, nên cỡ của nó ít nhất là $1$. Có vô hạn lớp, và chúng đôi một rời nhau.
:::

::: answer chk:morr-rank
1. Theo phần 3 của @prop:morr-rank-rules, số lớn hơn trong hai hạng $\operatorname{MR}(X)$ và $\operatorname{MR}(Y \setminus X)$ là $\alpha$. Cả hai hạng có thể cùng là $\alpha$: cho $Y$ là hợp của hai đường thẳng $x = 0$ và $x = 1$ trong $\mathbb{C}^2$ và $X$ là một trong hai đường thẳng ấy.
2. Tập này là $V(f)$ với $f = x(xy - 1)$, nên hạng của nó là $1$ theo @ex:morr-plane. Một cách trực tiếp, tập $xy = 1$ có một song ánh định nghĩa được với $\mathbb{C} \setminus \{0\}$, và tập $x = 0$ có một song ánh định nghĩa được với $\mathbb{C}$. Cả hai có hạng $1$, và phần 3 của các quy tắc áp dụng được.
3. Giả sử không có tập con định nghĩa được nào của $X$ có hạng $\beta$. Ta chỉ ra bằng quy nạp theo $\gamma \geq \beta$ rằng mỗi tập định nghĩa được $Z \subseteq X$ với $\operatorname{MR}(Z) \geq \beta$ có $\operatorname{MR}(Z) \geq \gamma$. Với $\gamma = \beta$ và với các số thứ tự giới hạn, điều này suy ra trực tiếp. Giả sử khẳng định đúng với $\gamma$. Hạng của $Z$ khác $\beta$, nên hạng này ít nhất là $\beta + 1$. Vậy $Z$ chứa vô hạn tập định nghĩa được đôi một rời nhau có hạng ít nhất là $\beta$. Theo giả thiết quy nạp, hạng của chúng ít nhất là $\gamma$, và $\operatorname{MR}(Z) \geq \gamma + 1$. Với $Z = X$, ta được $\operatorname{MR}(X) = \infty$, vô lý.
:::

::: answer chk:morr-degree
1. Tập $V(f)$ là hợp của hai parabol $y = x^2$ và $y = x^2 + 1$ và đường thẳng $y = x$. Hai parabol rời nhau. Đường thẳng cắt chúng tại các điểm có $x^2 - x = 0$ và tại các điểm có $x^2 - x + 1 = 0$, tất cả là bốn điểm. Mỗi đường trong ba đường này có một song ánh định nghĩa được với $\mathbb{C}$, nên có hạng $1$ và bậc $1$. Hữu hạn điểm không làm thay đổi điều này. Vậy hạng là $1$ và bậc là $3$.
2. Gọi $\alpha$ là hạng chung. Các tập con đôi một rời nhau có hạng $\alpha$ của $X$ cũng là các tập con của $Y$, nên $\operatorname{MD}(X) \leq \operatorname{MD}(Y)$ theo phần 2 của @thm:morr-degree. Nếu $\operatorname{MR}(Y \setminus X) = \alpha$, thì $\operatorname{MD}(Y) = \operatorname{MD}(X) + \operatorname{MD}(Y \setminus X) > \operatorname{MD}(X)$. Nếu $\operatorname{MR}(Y \setminus X) < \alpha$, thì $\operatorname{MD}(Y) = \operatorname{MD}(X)$ theo quy tắc thứ hai.
3. Lấy kiểu của $\sqrt[3]{2}$. Công thức $x^3 = 2$ thuộc kiểu này và có ba nghiệm. Các tự đẳng cấu của $\mathbb{C}$ đưa mỗi nghiệm trong ba nghiệm này tới mỗi nghiệm khác, nên cả ba có kiểu này. Mỗi công thức của kiểu nhận cả ba làm nghiệm. Vậy hạng nhỏ nhất là $0$ và bậc nhỏ nhất là $3$.
:::

::: answer chk:morr-omega-stable
1. Trong một mở rộng sơ cấp, hai phần tử ngoài $A$ được đổi chỗ bởi một hoán vị giữ cố định mỗi phần tử của $A$. Vậy các kiểu trên $A$ là các kiểu của các phần tử của $A$, và một kiểu của một phần tử ngoài $A$, kiểu này được thực hiện trong một mở rộng. Có $\lvert A \rvert + 1$ kiểu, và $\lvert A \rvert + 1 \leq \kappa$ nếu $\lvert A \rvert \leq \kappa$ và $\kappa$ vô hạn.
2. Theo @lem:morr-stable-tuples với $A = \emptyset$, mỗi $S_n(\emptyset)$ là đếm được. Đây chính là định nghĩa của một lý thuyết nhỏ.
:::

::: answer chk:morr-strongly-minimal
1. “Không”. Tập thứ nhất và phần bù của nó trong hợp đều vô hạn. Hạng là $1$ và bậc là $1 + 1 = 2$.
2. Theo tiêu chuẩn 3 của @prop:morr-sm-tests cho công thức $f(x) = y$, có một $k$ sao cho mỗi thớ có nhiều nhất $k$ phần tử hoặc chứa mọi phần tử của $D$ trừ nhiều nhất $k$ phần tử. Một thớ hữu hạn trong tập vô hạn $D$ thuộc loại thứ nhất. Vậy mọi thớ có nhiều nhất $k$ phần tử, và điều này đúng trong mỗi mở rộng sơ cấp $\mathfrak{N}$. Trong đó, cho $X' \subseteq D'$ là một tập định nghĩa được. Các tập $f^{-1}(X')$ và $f^{-1}(D' \setminus X')$ chia $D$ thành hai phần, nên một trong hai tập là hữu hạn, và ảnh của tập này cũng hữu hạn. Tập $D'$ là vô hạn, vì $D$ vô hạn và các thớ hữu hạn.
3. Mỗi số nguyên $5 + k$ định nghĩa được từ $5$, nên $\operatorname{acl}(\{5\}) = \mathbb{Z}$. Các phép tịnh tiến là các tự đẳng cấu, nên không có tập hữu hạn khác rỗng nào định nghĩa được trên $\emptyset$, và $\operatorname{acl}(\emptyset) = \emptyset$. Vậy $9 \in \operatorname{acl}(\{5\})$ và $9 \notin \operatorname{acl}(\emptyset)$. Tính chất trao đổi đòi hỏi $5 \in \operatorname{acl}(\{9\})$, và quả thật $S^4(5) = 9$ định nghĩa $5$ từ $9$.
:::

::: answer chk:morr-pregeometry
1. Một cơ sở như vậy là $\{(1,1,0), (1,0,0)\}$. Hai vectơ này độc lập, $(0,1,0)$ là hiệu của chúng và $(2,0,0)$ là hai lần vectơ thứ hai.
2. Tính chất 1 đúng, vì $\operatorname{cl}(X) = X$. Tính chất 2 và 3 suy ra trực tiếp: nếu $B$ có ít nhất hai phần tử, thì một tập con có hai phần tử đã có bao đóng $X$. Với tính chất trao đổi, cho $c \in \operatorname{cl}(B \cup \{b\})$ và $c \notin \operatorname{cl}(B)$. Khi đó $B$ có nhiều nhất một phần tử. Nếu $B = \emptyset$, thì $c = b$. Nếu $B = \{a\}$, thì $c \neq a$, nên $\operatorname{cl}(\{a, c\}) = X$ chứa $b$. Hai phần tử khác nhau thì độc lập, và bao đóng của chúng là $X$. Vậy số chiều là $2$.
3. Trên $\mathbb{Q}$, các mô hình đếm được có số chiều $1, 2, 3, \dots$ và $\aleph_0$, nên có $\aleph_0$ mô hình. Trên $\mathbb{F}_2$, một không gian hữu hạn chiều là hữu hạn. Vậy số chiều duy nhất có thể là $\aleph_0$, và có một mô hình đếm được.
:::

::: answer chk:morr-rank-dimension
1. Hai phần $x = y$ và $y = z$ có song ánh định nghĩa được với $D^2$, nên cả hai có hạng $2$ và bậc $1$. Giao của chúng là tập $x = y = z$ có hạng $1$. Vậy hạng là $2$ và bậc là $2$.
2. Trường $\mathbb{Q}(\pi, \pi^2, \sqrt{2})$ là đại số trên $\mathbb{Q}(\pi)$, và $\pi$ là siêu việt. Vậy hạng là $1$.
3. Chỉ với $b = 0$. Thớ trên $x = c$ là $\{y : b y^2 = b c\}$. Đó là một tập con của $\mathbb{C}$, nên hạng của nó không bao giờ là $2$, và điều kiện 1 không đúng. Nếu $b \neq 0$, mỗi thớ có nhiều nhất hai điểm, nên không có $c$ nào có thớ có hạng $1$ và điều kiện 2 không đúng. Nếu $b = 0$, mỗi thớ là $\mathbb{C}$, và điều kiện 2 đúng.
:::

::: answer chk:morr-groups
1. Theo @ex:morr-sm-examples, $V$ là cực tiểu mạnh: các vô hướng $0$ và $1$ không thêm gì vào ngôn ngữ của các nhóm. Một nhóm con định nghĩa được có chỉ số hữu hạn là vô hạn, nên nó có phần bù hữu hạn, và nó không có lớp kề thứ hai. Hạt nhân của các dạng tuyến tính khác không $V \to \mathbb{F}_2$ có chỉ số $2$, nhưng không định nghĩa được.
2. Nhóm $G$ là hợp của $H = \{x = y\}$ và $\{x = -y\}$, tập thứ hai là một lớp kề của $H$. Nhóm $H$ đẳng cấu với $\mathbb{C}^*$ qua một ánh xạ định nghĩa được, nên nó liên thông. Như trong phần 1 của @ex:morr-components, $G^\circ = H$. Hạng là $1$ và bậc là chỉ số $2$.
3. Việc chọn $a_i$ dùng $b_j p = p$, một phép tịnh tiến trái. Việc chọn $b_j$ dùng $q a_i = q$, một phép tịnh tiến phải.
:::

::: answer chk:morr-fields
1. Theo bước 3, có một $c \in K$ với $c^3 - c = a$. Với $e \in \mathbb{F}_3$, ta có $(c + e)^3 - (c + e) = c^3 - c + e^3 - e = a$. Vậy $c$, $c + 1$ và $c + 2$ là ba nghiệm.
2. Với $\mathbb{R}$, bước 2 không còn đúng: các bình phương khác không tạo thành một nhóm con định nghĩa được có chỉ số $2$ trong $\mathbb{R}^\times$. Với $\overline{\mathbb{F}_p}(t)$, bước 3 không còn đúng: phần tử $t$ không phải là một lũy thừa bậc $p$.
3. Bước 6 tìm ra một cặp $(F', F(\zeta))$ có bậc nhỏ hơn, và trường $F'$ của cặp này là một mở rộng hữu hạn của $K$, không nhất thiết là $K$. Vậy phải lấy bậc nhỏ nhất trong tất cả các cặp.
:::

## Bài tập

::: solution exr:morr-first-ranks
Tập có $5$ điểm có hạng $0$ theo phần 2 của @prop:morr-rank-rules, và bậc của nó là $5$. Tập rỗng có hạng $-\infty$ và không có bậc. Tập $M$ bỏ đi $5$ điểm là vô hạn, nên hạng của nó ít nhất là $1$. Các tập con định nghĩa được của nó hữu hạn hoặc có phần bù hữu hạn (@ex:morr-sm-examples), kể cả trong các mở rộng sơ cấp. Vậy hạng là $1$ và bậc là $1$.
:::

::: solution exr:morr-square
Tập $M$ là cực tiểu mạnh, nên $\operatorname{MR}(M^2) = 2$ theo @thm:morr-rank-dimension. Để chứng minh trực tiếp “$\geq$”, lấy các cột $\{a\} \times M$. Với phần thứ hai, chọn $a \in M$ và đặt
$$ X = \{(x, y) : x = a\} \cup \{(x, y) : y = a\} \cup \{(x, y) : x = y\} . $$
Mỗi tập trong ba tập này có một song ánh định nghĩa được với $M$, nên có hạng $1$ và bậc $1$. Hai tập bất kỳ trong số đó chỉ có điểm chung là $(a, a)$. Vậy $X$ có hạng $1$ và bậc $3$.
:::

::: solution exr:morr-cross
Tập $X$ là hợp của hai đường thẳng $x = 0$ và $y = 0$ cắt nhau tại một điểm. Mỗi đường thẳng có hạng $1$ và bậc $1$. Vậy $\operatorname{MR}(X) = 1$ và $\operatorname{MD}(X) = 2$. Ta có $\operatorname{MR}(\mathbb{C}^2) = 2$ và $\operatorname{MD}(\mathbb{C}^2) = 1$. Vì $X$ có hạng nhỏ hơn, phần bù có hạng $2$ và bậc $1$.
:::

::: solution exr:morr-three-vectors
Ta có $w = u - 2v$, nên $\{u, v\}$ sinh ra cả ba vectơ. Không có hai vectơ nào trong ba vectơ này tỉ lệ với nhau. Vậy số chiều là $2$, và các cơ sở là ba tập $\{u, v\}$, $\{u, w\}$ và $\{v, w\}$. Trên $\{v\}$, vectơ $u$ không thuộc bao đóng của $\emptyset$, tức là đường thẳng sinh bởi $v$, còn $w$ thuộc bao đóng của $u$. Vậy $\dim(u, w / v) = 1$. Khi đó $\dim(u, v, w) = 2 = 1 + 1 = \dim(v) + \dim(u, w / v)$.
:::

::: solution exr:morr-orders
Giả sử $\varphi$ và tập vô hạn $D$ được định nghĩa với tập hữu hạn $F$ các tham số. Thêm các hằng $c_r$ với $r \in \mathbb{Q}$ và các tên cho các phần tử của $M$. Xét sơ đồ sơ cấp của $\mathfrak{M}$ cùng với các câu $c_r \in D$ với mọi $r$ và $\varphi(c_r, c_s)$ với $r < s$. Một phần hữu hạn chỉ nhắc đến hữu hạn hằng $c_r$. Chọn đúng từng ấy phần tử khác nhau của $D$ và gán chúng cho các hằng theo đúng thứ tự. Vậy $\mathfrak{M}$ thỏa mãn phần này. Theo tính compact, có một mở rộng sơ cấp $\mathfrak{N}$ có các phần tử $c_r$ như yêu cầu.

Cho $A$ gồm $F$ và tất cả các $c_r$. Tập này đếm được. Với $t \in \mathbb{R} \setminus \mathbb{Q}$, cho $\Sigma_t(x)$ gồm $x \in D$, các công thức $\varphi(c_r, x)$ với mọi số hữu tỉ $r < t$ và các công thức $\varphi(x, c_s)$ với mọi số hữu tỉ $s > t$. Một phần tử $c_q$ với $q$ đủ gần $t$ thỏa mãn một phần hữu hạn cho trước. Vậy $\Sigma_t$ là một kiểu bộ phận. Nếu $t < t'$ và $t < q < t'$ với $q \in \mathbb{Q}$, thì $\Sigma_t$ chứa $\varphi(x, c_q)$ và $\Sigma_{t'}$ chứa $\varphi(c_q, x)$. Không có phần tử nào thỏa mãn cả hai. Vậy $S_1(A)$ có ít nhất $2^{\aleph_0}$ phần tử.
:::

::: solution exr:morr-integers
1. Với một xâu nhị phân $s = s_0 \cdots s_{n-1}$, đặt $r_s = \sum_{i<n} s_i 2^i$, và cho $\varphi_s(x)$ nói rằng $x = 2^n y + r_s \cdot 1$ với một $y$ nào đó. Đây là một công thức với tham số $1$, vì $2^n y$ và $r_s \cdot 1$ là các tổng. Công thức này định nghĩa lớp kề $r_s + 2^n \mathbb{Z}$, là hợp rời của lớp kề $r_s + 2^{n+1} \mathbb{Z}$ của $\varphi_{s0}$ và lớp kề $r_s + 2^n + 2^{n+1} \mathbb{Z}$ của $\varphi_{s1}$. Với một dãy nhị phân vô hạn, các công thức dọc theo dãy đều có nghiệm và mỗi công thức kéo theo các công thức đứng trước nó, nên chúng tạo thành một kiểu bộ phận. Hai dãy khác nhau cho hai kiểu mâu thuẫn với nhau. Vậy $S_1(\{1\})$ có $2^{\aleph_0}$ phần tử.
2. Ta làm việc trong một mở rộng sơ cấp $\aleph_0$-bão hòa $Z$ của $\mathbb{Z}$. Giả sử $\operatorname{MR}(Z)$ là một số thứ tự $\alpha$, và gọi $d$ là bậc. Ánh xạ $x \mapsto 2x$ là một song ánh định nghĩa được từ $Z$ tới $2Z$, nên $2Z$ có hạng $\alpha$ và bậc $d$. Điều tương tự đúng với $1 + 2Z$. Nhưng $Z$ là hợp rời của $2Z$ và $1 + 2Z$, vì điều này đúng trong $\mathbb{Z}$. Vậy bậc của $Z$ là $2d$, vô lý.
:::

::: solution exr:morr-predicates
Với các tập hữu hạn rời nhau $I, J \subseteq \mathbb{N}$, cho $C(I, J)$ là tập các phần tử thuộc $P_i$ với $i \in I$ và không thuộc $P_j$ với $j \in J$. Giả thiết chuyển được sang một mở rộng sơ cấp $\aleph_0$-bão hòa. Trong mở rộng ấy, ta chỉ ra bằng quy nạp theo $\alpha$ rằng mỗi $C(I, J)$ có hạng ít nhất là $\alpha$. Với $\alpha = 0$, đây là giả thiết, và trường hợp các số thứ tự giới hạn suy ra trực tiếp. Cho $m$ lớn hơn mọi phần tử của $I \cup J$. Với $n \in \mathbb{N}$, đặt
$$ D_n = C(I \cup \{m + n\}, \ J \cup \{m, m + 1, \dots, m + n - 1\}) . $$
Đây là các tập con đôi một rời nhau của $C(I, J)$, và theo giả thiết quy nạp, mỗi tập có hạng ít nhất là $\alpha$. Vậy $\operatorname{MR}(C(I, J)) \geq \alpha + 1$. Với $I = J = \emptyset$, đây là khẳng định cần chứng minh.

Với $X \subseteq \mathbb{N}$, các công thức $P_i(x)$ với $i \in X$ và $\neg P_j(x)$ với $j \notin X$ tạo thành một kiểu bộ phận trên $\emptyset$. Các tập $X$ khác nhau cho các kiểu mâu thuẫn với nhau, nên $S_1(\emptyset)$ có ít nhất $2^{\aleph_0}$ phần tử. Số các công thức là đếm được, nên không có nhiều hơn thế.
:::

::: solution exr:morr-rank-omega
1. Lớp của $x$ theo $E_{i+1}$ cố định các thành phần $x_j$ với $j > i$. Thành phần $x_i$ là tự do, và giá trị của nó cho lớp theo $E_i$. Vậy trong mỗi lớp của $E_{i+1}$ có vô hạn lớp của $E_i$. Điều này được diễn đạt bằng các câu, nên nó đúng trong mỗi mở rộng sơ cấp $\aleph_0$-bão hòa $\mathfrak{N}$. Bằng quy nạp theo $i$, mỗi lớp của $E_i$ trong $\mathfrak{N}$ có hạng ít nhất là $i$: một lớp của $E_0$ là một điểm, và một lớp của $E_{i+1}$ chứa vô hạn lớp của $E_i$ đôi một rời nhau. Vậy $\operatorname{MR}(M) \geq i$ với mỗi $i$, và $\operatorname{MR}(M) \geq \omega$.
2. *Tính thuần nhất.* Cho $A \subseteq N$ là một tập hữu hạn và cho $X \subseteq N$ là một tập được định nghĩa với các quan hệ $E_0, \dots, E_k$ và với các tham số trong $A$. Cho $1 \leq l \leq k + 1$, trong đó $E_{k+1}$ ở đây có nghĩa là mọi phần tử đều có quan hệ với nhau. Cho $C$ là một lớp của $E_l$ và $O$ là tập các phần tử của $C$ không có quan hệ $E_{l-1}$ với phần tử nào của $A$. Ta khẳng định rằng $X$ chứa $O$ hoặc rời với $O$. Giả sử $c \in O \cap X$ và $c' \in O \setminus X$. Với ngôn ngữ gồm $E_0, \dots, E_k$, lấy một cấu trúc con sơ cấp đếm được $\mathfrak{N}'$ của $\mathfrak{N}$ chứa $A$, $c$ và $c'$. Trong đó, mỗi lớp của $E_{i+1}$ với $i \leq k$ là hợp của đúng $\aleph_0$ lớp của $E_i$. Vậy, đi xuống từ $E_{l-1}$ tới $E_0$, ta ghép được các lớp với các lớp. Từ đó ta được một đẳng cấu từ lớp của $c$ theo $E_{l-1}$ tới lớp của $c'$ theo $E_{l-1}$ đưa $c$ tới $c'$. Nếu hai lớp khác nhau, đổi chỗ chúng bằng đẳng cấu này và ánh xạ ngược của nó. Nếu hai lớp trùng nhau, dùng đẳng cấu này trên lớp ấy. Mọi phần tử khác được giữ cố định. Đây là một tự đẳng cấu của $\mathfrak{N}'$ giữ cố định mỗi phần tử của $A$ và đưa $c$ tới $c'$, vô lý.

   *Các cận trên.* Trước hết, cho $l \geq 1$ và cho $C$ là một lớp của $E_l$. Ta chỉ ra bằng quy nạp theo $l$ rằng hạng của $C$ là $l$. Cho $X, Y \subseteq C$ là hai tập định nghĩa được rời nhau, và chọn $k \geq l$ và $A$ chung cho cả hai. Một trong hai tập, chẳng hạn $X$, rời với $O$. Vậy $X$ là tập con của hợp của hữu hạn lớp của $E_{l-1}$, và hạng của nó không vượt quá $l - 1$. Vậy $C$ không chứa hai tập định nghĩa được rời nhau có hạng ít nhất là $l$, và $\operatorname{MR}(C) \leq l$. Bây giờ, cho $X, Y \subseteq N$ là hai tập định nghĩa được rời nhau, với $k$ và $A$ chung cho cả hai. Theo khẳng định trên với $l = k + 1$, một trong hai tập là tập con của hợp của hữu hạn lớp của $E_k$, nên hạng của tập này không vượt quá $k$. Vậy không có hai tập định nghĩa được rời nhau nào có hạng ít nhất là $\omega$. Từ đó $\operatorname{MR}(M) = \omega$ và $\operatorname{MD}(M) = 1$.
:::

::: solution exr:morr-product
Giả sử $X$ và $Y$ được định nghĩa trên $A$. Ta dùng @thm:morr-rank-dimension trong một mở rộng đủ bão hòa. Với $a \in X$ và $b \in Y$, ta có
$$ \dim(a, b / A) = \dim(a / A) + \dim(b / A \cup a) \leq \operatorname{MR}(X) + \operatorname{MR}(Y) . $$
Thật vậy, số hạng thứ nhất không vượt quá $\operatorname{MR}(X)$, và số hạng thứ hai không vượt quá $\operatorname{MR}(Y)$, vì $Y$ cũng định nghĩa được trên $A \cup a$. Ngược lại, chọn $a \in X$ với $\dim(a/A) = \operatorname{MR}(X)$. Sau đó chọn $b \in Y$ với $\dim(b / A \cup a) = \operatorname{MR}(Y)$. Với cặp này, ta có đẳng thức. Vậy số chiều lớn nhất của một phần tử của $X \times Y$ là $\operatorname{MR}(X) + \operatorname{MR}(Y)$.
:::

::: solution exr:morr-separably-closed
Nếu $K$ là trường hoàn chỉnh, thì mỗi mở rộng hữu hạn của $K$ sẽ tách được, nên không có mở rộng thực sự nào như vậy, và $K$ sẽ đóng đại số. Vậy $K$ không phải là trường hoàn chỉnh. Theo @thm:sepn-perfect-fields, đặc số của nó là một số nguyên tố $p$, và ánh xạ $f(x) = x^p$ không phải là toàn ánh. Ánh xạ này là một tự đồng cấu đơn ánh của nhóm $(K, +)$, và nó định nghĩa được. Nếu $K$ là ω-ổn định, thì $f$ sẽ là toàn ánh theo phần 4 của @thm:morr-chains. Dãy trong gợi ý cho thấy lý do: áp dụng liên tiếp đơn ánh $f$ cho $K \supsetneq K^p$, ta được $K^{p^n} \supsetneq K^{p^{n+1}}$ với mỗi $n$. Đây là một dãy giảm vô hạn các nhóm con định nghĩa được.
:::

::: solution exr:morr-additive-group
Cho $H$ là một nhóm con định nghĩa được. Nhóm này hữu hạn hoặc có phần bù hữu hạn. Nếu $H$ hữu hạn, thì $H = 0$, vì với $h \neq 0$, các phần tử $h, 2h, 3h, \dots$ khác nhau. Nếu $H$ có phần bù hữu hạn và $H \neq \mathbb{C}$, thì một lớp kề thứ hai $c + H$ cũng có phần bù hữu hạn. Nhưng hai tập con có phần bù hữu hạn của $\mathbb{C}$ có điểm chung, còn hai lớp kề khác nhau thì không. Vậy $H = \mathbb{C}$.

Cho $f$ là một tự đồng cấu định nghĩa được. Hạt nhân và ảnh của nó là các nhóm con định nghĩa được. Nếu hạt nhân là $\mathbb{C}$, thì $f = 0$. Nếu không, hạt nhân là $0$. Khi đó $f$ là đơn ánh và ảnh của nó khác $0$, nên ảnh là $\mathbb{C}$.
:::

::: solution exr:morr-divisible
Cho $V$ là một mô hình. Với $n \geq 1$ và $x \in V$, có đúng một $y$ với $ny = x$, vì $V$ chia được và không xoắn. Vậy $V$ là một không gian vectơ trên $\mathbb{Q}$, trong đó $y = \frac{m}{n} x$ khi và chỉ khi $ny = mx$. Công thức này thuộc ngôn ngữ có $+$ và $0$. Vậy $V$ có cùng các tập định nghĩa được khi xem như một nhóm và khi xem như một không gian vectơ. Mỗi không gian vectơ khác không trên $\mathbb{Q}$ là một mô hình. Theo @ex:morr-sm-examples, lý thuyết của các không gian vectơ khác không trên $\mathbb{Q}$ là đầy đủ và cực tiểu mạnh. Vậy $T$ là đầy đủ, và mỗi tập con định nghĩa được của một mô hình hữu hạn hoặc có phần bù hữu hạn.

Các phần tử của bao tuyến tính của $A$ trên $\mathbb{Q}$ định nghĩa được trên $A$. Các phần tử ngoài bao tuyến tính $W$ này đều có cùng kiểu trên $A$, và trong một mô hình $V$ với $V \neq W$, có vô hạn phần tử như vậy. Vậy chúng không đại số, và $\operatorname{acl}(A)$ là bao tuyến tính của $A$. Các mô hình đếm được là các không gian có số chiều $1, 2, 3, \dots$ và $\aleph_0$, nên có $\aleph_0$ mô hình như vậy.
:::

::: solution exr:morr-domain
Cho $a \in R$ với $a \neq 0$. Ánh xạ $x \mapsto ax$ là một tự đồng cấu định nghĩa được của nhóm $(R, +)$. Ánh xạ này là đơn ánh, vì $R$ không có ước của không. Theo phần 4 của @thm:morr-chains, nó là toàn ánh. Vậy có một $b$ với $ab = 1$. Do đó mỗi phần tử khác không có nghịch đảo, và $R$ là một trường. Theo @thm:morr-macintyre, trường này đóng đại số.
:::

::: solution exr:morr-centralizers
1. Nhóm $C(S)$ là giao của các nhóm $C(\{s\})$ với $s \in S$. Mỗi nhóm trong số đó định nghĩa được bởi công thức $xs = sx$. Theo phần 3 của @thm:morr-chains, có hữu hạn nhóm trong số đó mà giao cũng là $C(S)$.
2. Vì $S$ là abel, $S \subseteq C(S)$. Một tập lớn hơn có nhóm con tâm hóa nhỏ hơn, nên $C(C(S)) \subseteq C(S)$. Cho $x, y \in C(C(S))$. Khi đó $y \in C(S)$, và $x$ giao hoán với mỗi phần tử của $C(S)$, nên $xy = yx$. Vậy $C(C(S))$ là abel. Nhóm này định nghĩa được theo phần 1. Mỗi $s \in S$ giao hoán với mỗi phần tử của $C(S)$, nên $S \subseteq C(C(S))$.
:::

::: solution exr:morr-reineke
Theo @prop:morr-connected-degree, bậc của $G$ là $1$, nên $G$ là cực tiểu mạnh theo @prop:morr-sm-tests. Vậy mỗi tập con định nghĩa được của $G$ hữu hạn hoặc có phần bù hữu hạn. Một nhóm con định nghĩa được thực sự không có phần bù hữu hạn, vì nó có một lớp kề thứ hai. Vậy nó hữu hạn. Giả sử $G$ không abel.

1. Tâm $Z$ là một nhóm con định nghĩa được thực sự, nên nó hữu hạn. Với $a \notin Z$, điều tương tự đúng với $C(a) \neq G$.
2. Cho $a \notin Z$. Lớp $a^G = \{g^{-1} a g : g \in G\}$ định nghĩa được, và các thớ của $g \mapsto g^{-1} a g$ là các lớp kề của nhóm hữu hạn $C(a)$. Vậy $a^G$ vô hạn, và do đó có phần bù hữu hạn. Hai tập có phần bù hữu hạn có điểm chung, và hai lớp có điểm chung thì bằng nhau. Vậy mọi phần tử ngoài $Z$ thuộc cùng một lớp.
3. Giả sử $a^2 \in Z$ với một $a \notin Z$ nào đó. Theo phần 2, bình phương của mỗi phần tử ngoài $Z$ thuộc $Z$, và bình phương của mỗi phần tử của $Z$ cũng vậy. Vậy trong nhóm $G/Z$, mỗi phần tử có bình phương bằng $1$, và một nhóm như vậy là abel. Vậy $g^{-1} a g \in aZ$ với mỗi $g \in G$. Tập $aZ$ hữu hạn, nhưng lớp của $a$ vô hạn, vô lý.
4. Cho $a \notin Z$. Khi đó $a^{-1} \notin Z$, nên theo phần 2, có một $b$ với $b^{-1} a b = a^{-1}$. Nếu $b \in Z$, thì $a = a^{-1}$ và $a^2 = 1 \in Z$, trái với phần 3. Vậy $b \notin Z$, và $b^2 \notin Z$ theo phần 3. Theo phần 2, hai phần tử $b$ và $b^2$ liên hợp với nhau, nên hai nhóm hữu hạn $C(b)$ và $C(b^2)$ có cùng số phần tử. Vì $C(b) \subseteq C(b^2)$, hai nhóm này bằng nhau. Bây giờ $b^{-2} a b^2 = b^{-1} a^{-1} b = a$, nên $a \in C(b^2) = C(b)$. Khi đó $a^{-1} = b^{-1} a b = a$, nên $a^2 = 1$, trái với phần 3. Vậy $G$ là abel.
:::

::: solution exr:morr-fiber-rank
Giả sử $X$, $Y$ và $f$ được định nghĩa trên $A$. Theo @prop:morr-rank-definable, khẳng định “mỗi thớ trên $Y$ có hạng $k$” là một điều kiện bậc nhất. Vậy nó chuyển được sang các mở rộng sơ cấp, và ta làm việc trong một mở rộng đủ bão hòa. Cho $a \in X$ và $b = f(a)$. Khi đó $b \in \operatorname{acl}(A \cup a)$, nên
$$ \dim(a / A) = \dim(a, b / A) = \dim(b / A) + \dim(a / A \cup b) . $$
Số hạng thứ nhất không vượt quá $\operatorname{MR}(Y)$. Số hạng thứ hai không vượt quá $k$, vì $a$ thuộc thớ trên $b$, và thớ này định nghĩa được trên $A \cup b$. Vậy $\operatorname{MR}(X) \leq \operatorname{MR}(Y) + k$ theo @thm:morr-rank-dimension. Ngược lại, chọn $b \in Y$ với $\dim(b/A) = \operatorname{MR}(Y)$, rồi chọn $a$ trong thớ trên $b$ với $\dim(a / A \cup b) = k$. Từ đó ta được đẳng thức.

Cho $f$ đưa ma trận có các hàng $(a, b)$ và $(c, d)$ tới $(a, b)$. Ảnh là $\mathbb{C}^2 \setminus \{(0, 0)\}$, có hạng $2$. Thớ trên $(a, b)$ là đường thẳng $ad - bc = 1$ trong mặt phẳng của $(c, d)$, có hạng $1$. Vậy $\operatorname{MR}(\operatorname{SL}_2(\mathbb{C})) = 3$.
:::

::: solution exr:morr-abelian-subgroup
1. Các cặp hạng và bậc được sắp thứ tự trước hết theo hạng, và mỗi tập khác rỗng các cặp như vậy có một phần tử nhỏ nhất. Vậy $H$ tồn tại. Theo phần 1 của @thm:morr-chains, một nhóm con định nghĩa được thực sự của $H$ có cặp nhỏ hơn, nên theo cách chọn $H$, nhóm con ấy hữu hạn. Một nhóm con định nghĩa được có chỉ số hữu hạn trong nhóm vô hạn $H$ là vô hạn, nên nó là $H$. Vậy $H$ liên thông.
2. Nếu $H$ không abel, thì $Z$ là một nhóm con định nghĩa được thực sự của $H$, nên nó hữu hạn. Với $a \in H \setminus Z$, nhóm con tâm hóa của $a$ trong $H$ là một nhóm con định nghĩa được thực sự, nên nó hữu hạn. Ánh xạ $h \mapsto h^{-1} a h$ từ $H$ lên lớp của $a$ có các thớ là các lớp kề của nhóm con này. Vậy theo phần 6 của @prop:morr-rank-rules, lớp này có cùng hạng với $H$.
3. Theo @prop:morr-connected-degree, bậc của $H$ là $1$. Vậy $H$ không chứa hai tập định nghĩa được rời nhau có cùng hạng với $H$. Vậy hai lớp bất kỳ của các phần tử ngoài $Z$ có điểm chung, và khi đó chúng bằng nhau.
4. Bây giờ ta có hai phần đầu của @exr:morr-reineke cho nhóm $H$, và các lớp ngoài $Z$ là vô hạn. Phần 3 và 4 trong lời giải của bài ấy chỉ dùng những điều này. Vậy chúng cho một mâu thuẫn, và $H$ là một nhóm con abel định nghĩa được vô hạn của $G$.
:::

::: solution exr:morr-lean
Tập hữu hạn trong tính chất thứ ba là một `Finset`. Cả năm trường dữ liệu (tính chất thứ nhất có hai trường) đều suy ra từ các bổ đề của Mathlib. Chứng minh đã được kiểm tra bằng Lean và Mathlib trên máy thử nghiệm của ta.

```lean
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas

structure F8.Pregeometry (X : Type*) where
  cl : Set X → Set X
  subset_cl : ∀ B, B ⊆ cl B
  cl_cl : ∀ B, cl (cl B) = cl B
  mono : ∀ B C, B ⊆ C → cl B ⊆ cl C
  finitary : ∀ B c, c ∈ cl B → ∃ B₀ : Finset X, (B₀ : Set X) ⊆ B ∧ c ∈ cl B₀
  exchange : ∀ B b c, c ∈ cl (insert b B) → c ∉ cl B → b ∈ cl (insert c B)

def F8.spanPregeometry (K V : Type*) [Field K] [AddCommGroup V] [Module K V] :
    F8.Pregeometry V where
  cl B := Submodule.span K B
  subset_cl _ := Submodule.subset_span
  cl_cl _ := congrArg _ Submodule.span_span
  mono _ _ h := Submodule.span_mono h
  finitary _ _ h := Submodule.mem_span_finite_of_mem_span h
  exchange _ _ _ h h' := mem_span_insert_exchange h h'
```
:::
