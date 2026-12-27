---
title: "Lời giải"
source: content/F8-model-theory/01-structures-theories/solutions.md
source_hash: "100a72bc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mstr-opening
1. Công thức $\nu(x, y)$ với cặp $(0, 3)$. Trong $(3\mathbb{Z}, <)$, điểm $3$ là điểm kề sau của $0$, còn trong $(\mathbb{Z}, <)$ thì không phải.
2. “Có”. Thứ tự $(\mathbb{Q} \setminus \{0\}, <)$ là một thứ tự tuyến tính trù mật không có điểm đầu mút. Theo tính chất khử lượng từ, mỗi công thức tương đương trong $\operatorname{DLO}$ với một công thức không có lượng từ, và một công thức như vậy có cùng chân trị trong một cấu trúc và trong một cấu trúc con. Điểm bị bỏ đi không để lại dấu vết nào mà một công thức có thể tìm thấy.
3. “Không”. Cả hai thứ tự đều là mô hình của lý thuyết đầy đủ $\operatorname{DLO}$.
:::

::: answer chk:mstr-expansions
1. “Không”, vì một thu hẹp có cùng miền với cấu trúc ban đầu. Thứ tự $(\mathbb{Q}, <)$ là một cấu trúc con của $(\mathbb{R}, <)$, và chính $(\mathbb{R}, <)$ mới là thu hẹp.
2. Mọi tập con có đúng một phần tử. Công thức $x = c_a$ định nghĩa $\{a\}$.
3. “Không”. Ký hiệu $c$ là một hằng mới, nên theo @lem:mstr-new-constants câu hỏi này giống như câu hỏi $T \models \forall x \, (x \cdot x = 1)$ có đúng không. Câu này sai trong nhóm có ba phần tử.
:::

::: answer chk:mstr-diagrams
1. Có tám câu nguyên tử, và sơ đồ chứa mỗi câu trong số đó hoặc phủ định của câu ấy. Nó chứa $c_0 < c_1$, $c_0 = c_0$ và $c_1 = c_1$. Nó chứa các phủ định của $c_1 < c_0$, $c_0 < c_0$, $c_1 < c_1$, $c_0 = c_1$ và $c_1 = c_0$.
2. Các cấu trúc đẳng cấu với $\mathfrak{M}_M$. Với một mô hình $\mathfrak{N}'$, ánh xạ $h$ của @prop:mstr-diagram là một phép nhúng sơ cấp. Nếu $\mathfrak{M}$ có $n$ phần tử, thì $\mathfrak{N}$ cũng vậy, vì có một câu nói lên điều này. Vậy $h$ là toàn ánh, và nó là một đẳng cấu giữ các tên.
3. Sơ đồ nguyên tử, nếu $c_a$ có giá trị $a$. Trường $\mathbb{R}$ không phải là mô hình của sơ đồ sơ cấp, dù các hằng có giá trị nào. Sơ đồ này chứa câu $\neg \exists x \, (x \cdot x = c_2)$, và nó buộc $c_2$ phải có giá trị $2$.
:::

::: answer chk:mstr-partial-maps
1. “Có”. Đó là một hạn chế của đẳng cấu $x \mapsto x / 2$, và một đẳng cấu giữ nguyên chân trị của mọi công thức.
2. Ở Bước 4. Công thức $\exists y \, \psi(a, y)$ bắt đầu bằng một lượng từ, kể cả khi $\psi$ không có lượng từ nào.
3. “Không”. Nếu có một ánh xạ như vậy, thì $\mathfrak{M} \equiv \mathfrak{N}$. Nhưng có một câu nói rằng $\mathfrak{N}$ có đúng $n$ phần tử, và câu ấy sai trong $\mathfrak{M}$.
:::

::: answer chk:mstr-chains
1. Đó là $\mathfrak{M}_m$, vì mỗi $M_i$ là một tập con của $M_m$.
2. “Có”. Cả ba thứ tự đều trù mật và không có điểm đầu mút. Theo tính chất khử lượng từ, mỗi phép bao hàm giữa các mô hình của $\operatorname{DLO}$ là sơ cấp.
3. Hợp của nhiều tập nhỏ có thể lớn hơn mỗi tập trong số đó. Chẳng hạn, các thứ tự $\alpha \times \mathbb{Q}$ với thứ tự từ điển, trong đó $0 < \alpha < \omega_1$, tạo thành một xích sơ cấp các mô hình đếm được của $\operatorname{DLO}$. Hợp $\omega_1 \times \mathbb{Q}$ là không đếm được.
:::

::: answer chk:mstr-sizes
1. Trong cận của $\lvert X_{i + 1} \rvert$. Mỗi công thức có một hàm Skolem, nên một bước có thể thêm $\lvert \mathcal{L} \rvert \cdot \kappa$ phần tử, và tích này bằng $\kappa$ nếu $\lvert \mathcal{L} \rvert \leq \kappa$.
2. “Có”, theo @thm:mstr-downward, vì $\lvert \mathcal{L} \rvert = \aleph_0 \leq \aleph_1 \leq 2^{\aleph_0} = \lvert \mathbb{R} \rvert$.
3. Khi đó $\kappa = \lvert M \rvert$ và $\mathfrak{N} = \mathfrak{M}$, nên định lý không nói thêm điều gì mới.
:::

::: answer chk:mstr-vaught
1. Lý thuyết $T_{\mathbb{Q}}$ có đúng một mô hình, vì $\aleph_2 > \aleph_0$. Nếu $\lvert \mathbb{R} \rvert = \aleph_2$, thì $\alpha = 2$ trong phần 3 của @prop:mstr-spectra, và $T_{\mathbb{R}}$ có $\aleph_0 + 2 = \aleph_0$ mô hình ở cỡ $\aleph_2$.
2. Phần 2, với $K = \mathbb{F}_2$. Trong một nhóm như vậy, từ $x + y + x + y = 0$ ta được $x + y = y + x$, nên nhóm là một không gian vectơ trên $\mathbb{F}_2$. Các phép nhân với các vô hướng $0$ và $1$ định nghĩa được từ $+$, nên hai lý thuyết có cùng các mô hình, chỉ khác nhau ở cách chọn ngôn ngữ.
3. Điều kiện $\kappa \geq \lvert \mathcal{L}_K \rvert = \aleph_1$ không đúng. Thật ra $T_K$ không có mô hình nào ở cỡ $\aleph_0$.
:::

::: answer chk:mstr-closure
1. Toàn bộ $\mathbb{Q}$. Các số $0$ và $1$ định nghĩa được không cần tham số. Số $p / q$ với $q \geq 1$ là số $x$ duy nhất sao cho tổng của $q$ bản sao của $x$ là $p$. Với $p$ âm, viết điều này thành phương trình $q x + \lvert p \rvert = 0$. Tham số $2$ không cần thiết.
2. Toàn bộ $\mathbb{Z}$. Theo @ex:mstr-named-zero, mỗi số nguyên định nghĩa được từ $0$.
3. Nó giữ cố định $b$, vì $b$ là điểm duy nhất còn lại để làm giá trị. Nếu ta đòi hỏi mọi điểm của $A = M \setminus \{b\}$ được giữ cố định, thì không tự đẳng cấu nào dời $b$ đi, mặc dù $b \notin \operatorname{acl}(A)$. Vì thế ví dụ chỉ giữ cố định một tập hữu hạn $A_0$ và dùng tính hữu hạn của bao đóng.
:::

::: answer chk:mstr-imaginaries
1. Công thức $x = y$ với mỗi bộ là một biến. Các lớp của nó là các tập $\{a\}$, và $\pi_E$ là một song ánh từ $M$ lên $P_E$.
2. Có sáu đường thẳng, vì $(25 - 1) / 4 = 6$. Các mã là $(1, 0)$, $(1, 1)$, $(1, 2)$, $(1, 3)$, $(1, 4)$ và $(0, 1)$.
3. Ánh xạ $x \mapsto -x$ là một tự đẳng cấu đưa $\{v, -v\}$ lên chính nó. Vậy nó giữ cố định mỗi thành phần $u$ của một mã, và từ $u = -u$ suy ra $u = 0$ trên $\mathbb{F}_3$. Chỉ còn lại bộ rỗng và các bộ gồm toàn số không. Nhưng mỗi tự đẳng cấu giữ cố định các bộ này, và có một tự đẳng cấu đưa $v$ tới một vectơ khác $v$ và khác $-v$. Vậy không có mã nào.
:::

## Bài tập

::: solution exr:mstr-named-successor
Công thức $\nu(x, y)$ của @ex:mstr-even-integers định nghĩa đồ thị $y = S(x)$ trong $(\mathbb{Z}, <)$. Cho $\varphi$ là một công thức có ký hiệu $S$. Bằng cách thêm các lượng từ, ta có thể đưa nó về một dạng trong đó $S$ chỉ xuất hiện trong các công thức nguyên tử $S(x) = y$. Chẳng hạn, $S(S(x)) < z$ trở thành $\exists u \, \exists v \, (S(x) = u \wedge S(u) = v \wedge v < z)$. Bây giờ thay mỗi công thức $S(x) = y$ bằng $\nu(x, y)$. Công thức mới có cùng các biến tự do và định nghĩa cùng một tập. Vậy một tập định nghĩa được trong $(\mathbb{Z}, <, S)$ thì định nghĩa được trong $(\mathbb{Z}, <)$ với cùng các tham số. Chiều ngược lại đúng với mỗi mở rộng ngôn ngữ.
:::

::: solution exr:mstr-even-group
Tổng của hai số chẵn là chẵn, nên $(2\mathbb{Z}, +)$ là một cấu trúc con. Ánh xạ $x \mapsto x / 2$ là một đẳng cấu lên $(\mathbb{Z}, +)$, nên hai cấu trúc tương đương sơ cấp. Công thức $\exists y \, (y + y = x)$ đúng với $x = 2$ trong $(\mathbb{Z}, +)$, với $y = 1$. Nó sai với $x = 2$ trong $(2\mathbb{Z}, +)$, vì ở đó $y + y$ là một bội của 4.
:::

::: solution exr:mstr-additive-reduct
1. Cho $\lambda = p / q$ với $q \geq 1$. Trước hết cho $p \geq 0$. Với một số $n \geq 1$, gọi $n x$ là hạng thức $x + \dots + x$ với $n$ chữ $x$. Trong một không gian vectơ trên $\mathbb{Q}$, đẳng thức $w = \lambda v$ đúng khi và chỉ khi $q w = p v$. Với $p \geq 1$, đây là một phương trình giữa các hạng thức. Với $p = 0$, công thức $w + w = w$ nói rằng $w = 0$. Với $p < 0$, viết $q w + \lvert p \rvert v = u$ và $u + u = u$, với một lượng từ $\exists u$.
2. Phép liên hợp phức $\sigma$ là một tự đẳng cấu của $(\mathbb{C}, +)$. Nếu đồ thị $X = \{(v, iv) : v \in \mathbb{C}\}$ định nghĩa được không cần tham số, thì $\sigma$ sẽ ánh xạ $X$ lên chính nó (@thm:dfn-automorphism). Nhưng $\sigma$ đưa $(1, i) \in X$ tới $(1, -i)$, và cặp này không thuộc $X$.
:::

::: solution exr:mstr-closure-of-one
Trong $(\mathbb{N}, S)$, cả hai bao đóng đều là $\mathbb{N}$. Số $0$ là số $x$ duy nhất với $S(x) = 1$, và mỗi $n \geq 1$ là giá trị của một hạng thức $S(\cdots S(1) \cdots)$. Vậy $\mathbb{N} \subseteq \operatorname{dcl}(\{1\}) \subseteq \operatorname{acl}(\{1\})$.

Trong $(\mathbb{Q}, <)$, cả hai bao đóng đều là $\{1\}$. Cho $b \neq 1$. Trước hết cho $b > 1$. Với mỗi số hữu tỉ $t > 0$, ánh xạ với $x \mapsto 1 + t(x - 1)$ khi $x > 1$ và $x \mapsto x$ khi $x \leq 1$ là một tự đẳng cấu giữ cố định $1$. Nó đưa $b$ tới $1 + t(b - 1)$, và các số này là tất cả các số hữu tỉ lớn hơn $1$. Vậy một tập định nghĩa được trên $\{1\}$ và chứa $b$ là vô hạn, và $b \notin \operatorname{acl}(\{1\})$. Trường hợp $b < 1$ cũng như vậy, với thứ tự ngược lại.
:::

::: solution exr:mstr-uncountable-language
Cho $\mathcal{L}$ có một hằng $c_r$ cho mỗi $r \in \mathbb{R}$ và không có ký hiệu nào khác, và cho $T$ là tập các câu $c_r \neq c_s$ với $r \neq s$. Tập $\mathbb{R}$, trong đó $c_r$ có giá trị $r$, là một mô hình. Trong mỗi mô hình, giá trị của các hằng đều khác nhau, nên mô hình có ít nhất $2^{\aleph_0}$ phần tử, và nó không đếm được. Hệ quả chỉ nói về các cỡ $\kappa \geq \lvert \mathcal{L} \rvert$. Ở đây $\lvert \mathcal{L} \rvert = 2^{\aleph_0}$, nên hệ quả không nói gì về các mô hình đếm được.
:::

::: solution exr:mstr-union-groups
1. Cho $G$ là hợp của xích $(G_i)_{i \in I}$ các nhóm. Nếu $G_i \subseteq G_j$, thì $G_i$ là một nhóm con của $G_j$: phần tử đơn vị $e$ của $G_i$ thỏa mãn $e \cdot e = e$, và phần tử đơn vị của $G_j$ là phần tử duy nhất của $G_j$ có tính chất này. Vậy mọi $G_i$ có cùng phần tử đơn vị $1$. Ba phần tử $a$, $b$, $c$ của $G$ nằm trong một $G_i$ chung. Ở đó $(ab)c = a(bc)$ và $a1 = 1a = a$ đúng, và $a$ có một nghịch đảo. Các tích trong $G$ là các tích trong $G_i$, nên những điều ấy cũng đúng trong $G$.
2. Cho $U_n$ là nhóm các số phức $z$ với $z^{2^n} = 1$. Nhóm này có $2^n$ phần tử, và $U_n \subseteq U_{n + 1}$. Hợp là vô hạn. Một xích các nhóm hữu hạn có hợp vô hạn không bao giờ là sơ cấp. Nếu xích là sơ cấp, thì mỗi $G_i$ sẽ là một cấu trúc con sơ cấp của hợp theo @thm:mstr-elementary-chain. Nhưng có một câu nói rằng có đúng $\lvert G_i \rvert$ phần tử.
:::

::: solution exr:mstr-sum-of-orders
Thứ tự $N$ là một mô hình của $\operatorname{DLO}$. Giữa hai điểm của cùng một bản sao có một điểm của bản sao đó. Giữa $q$ trong bản sao thứ nhất và $r$ trong bản sao thứ hai có điểm $q + 1$ của bản sao thứ nhất. Một điểm nhỏ nhất của $N$ sẽ là một điểm nhỏ nhất của $\mathbb{Q}$, và một điểm lớn nhất sẽ là một điểm lớn nhất của $\mathbb{R}$. Vậy không có điểm đầu mút nào.

Cho $\varphi(x)$ là một công thức. Theo @thm:dfn-dlo-qe có một công thức $\varphi'(x)$ không có lượng từ và tương đương với $\varphi(x)$ trong mọi mô hình của $\operatorname{DLO}$. (Với một câu $\varphi$, dùng tính đầy đủ của $\operatorname{DLO}$.) Các thứ tự $\mathbb{Q}$, $\mathbb{R}$ và $N$ là những mô hình như vậy. Cho $a$ là một bộ trong bản sao thứ nhất. Công thức $\varphi'(a)$ có cùng chân trị trong bản sao và trong $N$, vì bản sao là một cấu trúc con. Vậy $\varphi(a)$ có cùng chân trị trong bản sao và trong $N$. Cùng lập luận ấy áp dụng được cho bản sao thứ hai.
:::

::: solution exr:mstr-same-size
*Bước 1.* Thêm các tên $c_a$ với $a \in M$ và một hằng $c$ nữa. *Bước 2.* Cho $\Sigma$ là $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M})$ cùng với mọi câu $c \neq c_a$ với $a \in M$. *Bước 3.* Một phần hữu hạn của $\Sigma$ chỉ chứa hữu hạn câu trong các câu $c \neq c_a$. *Bước 4.* Cấu trúc $\mathfrak{M}_M$ là một mô hình của phần này nếu $c$ nhận một giá trị khác mọi phần tử $a$ xuất hiện trong các câu ấy. Có một giá trị như vậy, vì $M$ vô hạn.

Theo tính compact và @prop:mstr-diagram có một mở rộng sơ cấp $\mathfrak{N}_1$ của $\mathfrak{M}$ với một phần tử $e \notin M$, là giá trị của $c$. Đặt $X = M \cup \{e\}$ và $\kappa = \lvert M \rvert$. Khi đó $\lvert X \rvert + \lvert \mathcal{L} \rvert = \kappa \leq \lvert N_1 \rvert$. Theo @thm:mstr-downward có một cấu trúc $\mathfrak{N} \preccurlyeq \mathfrak{N}_1$ ở cỡ $\kappa$ với $X \subseteq N$. Từ $\mathfrak{M} \preccurlyeq \mathfrak{N}_1$, $\mathfrak{N} \preccurlyeq \mathfrak{N}_1$ và $\mathfrak{M} \subseteq \mathfrak{N}$ ta được $\mathfrak{M} \preccurlyeq \mathfrak{N}$ (@prop:lsk-elementary-chain).

Nếu $\mathfrak{M}$ có đúng $n$ phần tử, thì có một câu nói lên điều đó. Câu này đúng trong mỗi mở rộng sơ cấp, nên một mở rộng sơ cấp không có phần tử mới nào.
:::

::: solution exr:mstr-one-bijection
Cho $(M, f)$ là một mô hình. Ta gọi hai điểm là tương đương nếu có thể đi từ điểm này tới điểm kia sau hữu hạn bước, mỗi bước dùng $f$ hoặc nghịch đảo của nó. Mỗi lớp vô hạn về cả hai phía, vì không có $f(\cdots f(x) \cdots)$ nào bằng $x$. Vậy một lớp cùng với $f$ đẳng cấu với $(\mathbb{Z}, S)$. Một mô hình là hợp của $\delta \geq 1$ xích như vậy, và ngược lại mỗi hợp như vậy là một mô hình. Hai mô hình có cùng $\delta$ thì đẳng cấu với nhau, và một đẳng cấu đưa các xích tới các xích, nên $\delta$ được xác định bởi mô hình. Cỡ của mô hình là $\aleph_0 \cdot \delta = \max(\aleph_0, \delta)$.

Cỡ $\aleph_0$ ứng với $\delta = 1, 2, 3, \dots$ và $\delta = \aleph_0$, nên $I(T, \aleph_0) = \aleph_0$. Một cỡ $\kappa$ không đếm được chỉ ứng với $\delta = \kappa$, nên $I(T, \kappa) = 1$. Lý thuyết $T$ có mô hình, mọi mô hình của nó đều vô hạn, và ngôn ngữ là đếm được. Theo @thm:mstr-vaught với $\kappa = \aleph_1$, $T$ đầy đủ.
:::

::: solution exr:mstr-two-classes
Một mô hình được xác định bởi các cỡ $\lambda$ và $\mu$ của hai lớp của nó. Có một đẳng cấu giữa hai mô hình khi và chỉ khi các cặp cỡ của chúng trùng nhau, không kể thứ tự. Cỡ của mô hình là $\max(\lambda, \mu)$. Với cỡ $\aleph_\alpha$, một lớp có cỡ $\aleph_\alpha$, và lớp kia có cỡ $\aleph_\beta$ với $\beta \leq \alpha$. Vậy $I(T, \aleph_\alpha)$ là số các số thứ tự $\beta \leq \alpha$. Số này là $\alpha + 1$ khi $\alpha$ hữu hạn và là $\lvert \alpha \rvert$ khi $\alpha$ vô hạn.

Nói riêng, $I(T, \aleph_0) = 1$. Lý thuyết $T$ không có mô hình hữu hạn và có ngôn ngữ đếm được, nên nó đầy đủ theo @thm:mstr-vaught.
:::

::: solution exr:mstr-finite-dcl
Nếu $b \in \operatorname{dcl}(A)$, thì $\{b\}$ định nghĩa được trên $A$, và một tự đẳng cấu giữ cố định mỗi phần tử của $A$ ánh xạ $\{b\}$ lên chính nó (@thm:dfn-automorphism).

Ngược lại, giả sử $b \notin \operatorname{dcl}(A)$. Vì $M$ hữu hạn, chỉ có hữu hạn tập con của $M$ định nghĩa được trên $A$. Cho $X$ là giao của những tập trong số đó chứa $b$. Tập này định nghĩa được trên $A$, nên $X \neq \{b\}$. Chọn $c \in X$ với $c \neq b$. Nếu $\psi(x)$ là một công thức trên $A$ đúng với $b$, thì $X \subseteq \psi(\mathfrak{M})$, nên $\psi$ đúng với $c$. Nếu $\psi$ sai với $b$, thì cùng lập luận với $\neg \psi$ chỉ ra rằng $\psi$ sai với $c$. Vậy ánh xạ $f$ trên $A \cup \{b\}$ giữ cố định mỗi phần tử của $A$ và đưa $b$ tới $c$ là một ánh xạ sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{M}$. Theo @thm:mstr-extend-map, nó mở rộng được thành một phép nhúng sơ cấp $g$ của $\mathfrak{M}$ vào một mở rộng sơ cấp $\mathfrak{M}^*$ của $\mathfrak{M}$. Vì $\mathfrak{M}$ hữu hạn, $\mathfrak{M}^* = \mathfrak{M}$, và $g$ là một đơn ánh từ một tập hữu hạn vào chính nó, nên nó là toàn ánh. Vậy $g$ là một tự đẳng cấu giữ cố định mỗi phần tử của $A$ và đưa $b$ tới $c$.
:::

::: solution exr:mstr-order-acl
1. Cho $b \in \operatorname{acl}(A)$. Khi đó $b$ là một trong đúng $k$ nghiệm của một công thức $\varphi(x)$ trên $A$. Thứ tự xếp $k$ nghiệm này thành một danh sách. Giả sử $b$ là nghiệm thứ $i$. Khi đó $\{b\}$ được định nghĩa bởi công thức nói rằng: $\varphi(x)$ đúng, và có đúng $i - 1$ nghiệm của $\varphi$ nhỏ hơn $x$. Đây là một công thức trên $A$, vì thứ tự định nghĩa được không cần tham số. Vậy $b \in \operatorname{dcl}(A)$. Bao hàm thức còn lại luôn đúng.
2. Theo @ex:mstr-closure-field, đối với trường $\mathbb{C}$, số $i$ thuộc $\operatorname{acl}(\emptyset)$ và không thuộc $\operatorname{dcl}(\emptyset)$. Theo phần 1, điều này là không thể nếu có một thứ tự tuyến tính định nghĩa được không cần tham số.
:::

::: solution exr:mstr-finite-models
1. Cho $\lambda_n$ là câu của @prop:fol-at-least-n, nói rằng có ít nhất $n$ phần tử, và đặt $T = \{ \lambda_2 \to \lambda_n : n \geq 2 \}$. Các mô hình của $T$ là các tập có một phần tử và các tập vô hạn. Với mỗi $\kappa$ vô hạn có đúng một mô hình ở cỡ $\kappa$, sai khác một đẳng cấu. Nhưng $\lambda_2$ đúng trong các mô hình vô hạn và sai trong mô hình có một phần tử. Vậy $T$ không đầy đủ.
2. Đặt $T' = T \cup \{\lambda_n : n \geq 1\}$. Các mô hình của $T'$ là các mô hình vô hạn của $T$. Vì $T$ có một mô hình ở cỡ $\kappa$, $T'$ có một mô hình, và nó không có mô hình hữu hạn. Nó là $\kappa$-phạm trù, vì nó có cùng các mô hình ở cỡ $\kappa$ như $T$. Theo @thm:mstr-vaught, $T'$ đầy đủ. Cho $\sigma$ là một câu. Khi đó $T' \models \sigma$ hoặc $T' \models \neg \sigma$. Trong trường hợp thứ nhất, $T' \cup \{\neg \sigma\}$ không có mô hình. Theo tính compact, một phần hữu hạn của tập này không có mô hình, nên có một số $n$ sao cho $T \cup \{\lambda_1, \dots, \lambda_n, \neg \sigma\}$ không có mô hình. Do đó $\sigma$ đúng trong mọi mô hình của $T$ có ít nhất $n$ phần tử. Trong trường hợp thứ hai, cùng lập luận ấy chỉ ra rằng, với một $n$ nào đó, $\sigma$ sai trong mọi mô hình của $T$ có ít nhất $n$ phần tử.
:::

::: solution exr:mstr-automorphisms-eq
*Có một mở rộng.* Cho $\sigma$ là một tự đẳng cấu của $\mathfrak{M}$. Đặt $\hat\sigma(a) = \sigma(a)$ với $a \in M$ và $\hat\sigma(a / E) = \sigma(a) / E$ với các lớp. Ánh xạ này xác định tốt và là đơn ánh, vì $\varepsilon$ không có tham số, nên $\varepsilon(a, a')$ đúng khi và chỉ khi $\varepsilon(\sigma(a), \sigma(a'))$ đúng. Nó là toàn ánh, vì $a / E = \hat\sigma(\sigma^{-1}(a) / E)$. Nó ánh xạ mỗi loại lên chính loại đó, và nó tương thích với $\pi_E$ trên các bộ phần tử thực. Nó tương thích với các ký hiệu của $\mathcal{L}$ trên $M$, vì $\sigma$ tương thích với chúng. Nếu một đối số của một hàm không phải là phần tử thực, thì giá trị là đối số đầu tiên, và $\hat\sigma$ cũng tương thích với quy tắc này. Một quan hệ của $\mathcal{L}$ sai với các đối số như vậy và với ảnh của chúng. Vậy $\hat\sigma$ là một tự đẳng cấu của $\mathfrak{M}^{\mathrm{eq}}$.

*Chỉ có một mở rộng.* Cho $\tau$ là một tự đẳng cấu của $\mathfrak{M}^{\mathrm{eq}}$ mở rộng $\sigma$. Khi đó $\tau(a / E) = \tau(\pi_E(a)) = \pi_E(\tau(a)) = \pi_E(\sigma(a)) = \sigma(a) / E$. Mỗi phần tử của $\mathfrak{M}^{\mathrm{eq}}$ là một phần tử thực hoặc là một lớp, nên $\tau = \hat\sigma$.

*Các nhóm.* Một tự đẳng cấu của $\mathfrak{M}^{\mathrm{eq}}$ ánh xạ $P$ lên $P$, và hạn chế của nó trên $M$ là một tự đẳng cấu của $\mathfrak{M}$. Phép hạn chế này là một đồng cấu nhóm. Theo hai phần ở trên, nó là toàn ánh và đơn ánh.
:::

::: solution exr:mstr-dense-codes
Ta dùng tiêu chuẩn của @lem:mstr-codes.

1. Cho $a$ là một bộ $n$ phần tử có $k$ thành phần khác nhau, và cho $d = (d_1, \dots, d_k)$ là danh sách các thành phần này theo thứ tự tăng. Cho $\psi(x, w)$ nói rằng $w_1 < \dots < w_k$, rằng mỗi $x_i$ bằng một $w_j$ nào đó, và rằng mỗi $w_j$ bằng một $x_i$ nào đó. Các nghiệm của $\psi(x, d)$ là các bộ có tập các thành phần là $\{d_1, \dots, d_k\}$, và đây là lớp của $a$. Nếu $\psi(x, w)$ định nghĩa cùng lớp ấy, thì $a$ là một nghiệm. Vậy $w$ là danh sách tăng các thành phần của $a$, và $w = d$.
2. Theo @prop:dfn-dlo-definable, $X$ là một hợp hữu hạn các điểm và các khoảng. Ta gọi $p \in \mathbb{Q}$ là một *điểm biên* của $X$ nếu mỗi khoảng mở quanh $p$ chứa cả điểm của $X$ lẫn điểm ở ngoài $X$. Chỉ các điểm ấy và các đầu mút của các khoảng ấy mới có thể là điểm biên, nên có hữu hạn điểm biên. Cho $d = (d_1, \dots, d_m)$ là danh sách tăng của các điểm biên. Trên một khoảng mở không chứa điểm biên, $X$ chứa mọi điểm hoặc không chứa điểm nào. Nếu không phải như vậy, thì khoảng đó có hai điểm $u < v$ sao cho đúng một trong hai điểm thuộc $X$. Các điểm và các đầu mút trong câu đầu tiên chia đoạn từ $u$ đến $v$ thành hữu hạn phần, và trên mỗi phần $X$ không đổi. Tại một trong các điểm chia này $X$ thay đổi, và đó là một điểm biên.

   Vậy $X$ được cho bởi $d$ và bởi một *mẫu* $s$. Mẫu cho biết mỗi điểm $d_j$ có thuộc $X$ hay không, và mỗi khoảng trong $m + 1$ khoảng mở nằm giữa, nằm dưới và nằm trên các điểm này có là tập con của $X$ hay không. Với mỗi $j$, mẫu không như nhau tại $d_j$ và trên hai khoảng ở hai bên điểm ấy, vì $d_j$ là một điểm biên. Cho $\psi(w', w)$ nói rằng $w_1 < \dots < w_m$, và rằng $\varphi(\mathbb{Q}, w')$ là tập có mẫu $s$ đối với các điểm $w_1, \dots, w_m$. Với $w = d$, các nghiệm $w'$ là các bộ với $\varphi(\mathbb{Q}, w') = X$, và đây là $b / E$. Giả sử $\psi(w', w)$ định nghĩa cùng lớp ấy. Khi đó $b$ là một nghiệm, nên $X$ có mẫu $s$ đối với các điểm của $w$. Theo tính chất của $s$, mỗi $w_j$ là một điểm biên của $X$, và không điểm nào khác là điểm biên. Vậy $w = d$. Nếu $m = 0$, thì $X$ là $\emptyset$ hoặc $\mathbb{Q}$, và bộ rỗng là một mã.
:::

::: solution exr:mstr-sums-of-z
Ta viết $\delta$ cho khoảng cách, và quy định $\infty$ lớn hơn mỗi số. Với $x < y < z$, ta có $\delta(x, z) = \delta(x, y) + \delta(y, z)$, trong đó $\infty + t = \infty$. Thật vậy, nếu $x$ và $z$ nằm trong cùng một bản sao, thì $y$ cũng nằm trong bản sao đó.

1. Giả sử điều kiện đúng với các điểm kề nhau trong bộ, và cho $i < j$. Khi đó $\delta(a_i, a_j)$ là tổng các khoảng cách của các điểm kề nhau từ $a_i$ đến $a_j$. Nếu mọi khoảng cách này trùng nhau ở hai phía, thì các tổng trùng nhau. Nếu không, thì một trong các khoảng cách ấy ít nhất là $2^n$ ở cả hai phía, nên cả hai tổng cũng vậy.

2. Do tính đối xứng, ta có thể cho $c \in L \times \mathbb{Z}$. Nếu $c = a_i$, lấy $c' = b_i$, và hai bộ không dài thêm. Nếu hai bộ là rỗng, lấy một điểm $c'$ tùy ý. Trong các trường hợp khác, theo phần 1, chỉ cần xét các cặp điểm kề nhau mới trong bộ.

   - *Trường hợp $c < a_1$.* Nếu $\delta(c, a_1) < 2^n$, cho $c'$ là điểm trong bản sao chứa $b_1$ và thấp hơn $b_1$ một khoảng $\delta(c, a_1)$. Nếu không, cho $c'$ thấp hơn $b_1$ một khoảng $2^n$. Trường hợp $c$ ở trên điểm $a_i$ cuối cùng cũng như vậy.
   - *Trường hợp $a_i < c < a_{i + 1}$ và $\delta(a_i, c) < 2^n$.* Cho $c'$ cao hơn $b_i$ một khoảng $t = \delta(a_i, c)$. Đặt $D = \delta(a_i, a_{i + 1})$ và $D' = \delta(b_i, b_{i + 1})$. Nếu $D = D'$ hữu hạn, thì $c' < b_{i + 1}$ và khoảng cách từ $c$ và từ $c'$ tới điểm tiếp theo trong bộ của nó ($a_{i + 1}$ và $b_{i + 1}$) đều là $D - t$. Nếu không, thì $D$ và $D'$ ít nhất là $2^{n + 1}$. Vậy $c' < b_{i + 1}$, và cả hai khoảng cách đều lớn hơn $2^{n + 1} - 2^n = 2^n$.
   - *Trường hợp $a_i < c < a_{i + 1}$ và $\delta(c, a_{i + 1}) < 2^n$.* Trường hợp này cũng như vậy, tính từ đầu bên kia.
   - *Trường hợp $a_i < c < a_{i + 1}$, và cả hai khoảng cách ít nhất là $2^n$.* Khi đó $D \geq 2^{n + 1}$. Nếu $D = D'$ hữu hạn, cho $c'$ cao hơn $b_i$ một khoảng $\delta(a_i, c)$, và cả hai khoảng cách mới đều trùng nhau ở hai phía. Nếu không, thì $D' \geq 2^{n + 1}$. Cho $c'$ cao hơn $b_i$ một khoảng $2^n$. Khoảng cách từ $c'$ tới $b_{i + 1}$ là $D' - 2^n \geq 2^n$.

3. Cho $a$ là một bộ trong $L \times \mathbb{Z}$, theo thứ tự tăng và không lặp lại. Vì $L \subseteq L'$, khoảng cách giữa các điểm của bộ trong $L' \times \mathbb{Z}$ vẫn như cũ. Vậy $a$ và $a$ là $n$-gần nhau với mỗi $n$. Trong trò chơi có $n$ vòng, Duplicator đáp theo phần 2, và sau mỗi vòng hai bộ là $r$-gần nhau, trong đó $r$ là số vòng còn lại. Khi kết thúc, hai bộ có cùng thứ tự, nên Duplicator thắng. Theo @thm:dfn-ef, các công thức $\varphi(a)$ có hạng không vượt quá $n$ có cùng chân trị trong cả hai thứ tự. Mỗi công thức có một hạng nào đó. Khi các thành phần lặp lại hoặc xếp theo một thứ tự khác, ta chỉ phải đổi tên các biến, và lập luận bao gồm cả bộ rỗng. Vậy $L \times \mathbb{Z} \preccurlyeq L' \times \mathbb{Z}$.

4. Thứ tự $\mathbb{Z} + \mathbb{Z}$ là $L' \times \mathbb{Z}$ với một thứ tự $L'$ có hai điểm. Hai bản sao là $L \times \mathbb{Z}$ với hai thứ tự con $L$ có một điểm. Theo phần 3, cả hai đều là các cấu trúc con sơ cấp. Mỗi bản sao đẳng cấu với $(\mathbb{Z}, <)$, nên $(\mathbb{Z}, <) \equiv \mathbb{Z} + \mathbb{Z}$.
:::

::: solution exr:mstr-many-orders
Lý thuyết cần tìm là $\operatorname{DLO}$. Theo định lý Cantor, nó có đúng một mô hình đếm được. Với $S \subseteq \omega_1$, cho $L_S$ là thứ tự trong gợi ý.

*Thứ tự $L_S$ là một mô hình ở cỡ $\aleph_1$.* Thứ tự $W$ trù mật và không có điểm đầu mút, như trong chứng minh của @prop:mstr-spectra, và $W^*$ cùng $\mathbb{Q}$ cũng vậy. Trong $D_\alpha$, có các điểm nằm giữa $w \in W$ và $p_\alpha$, vì $W$ không có điểm lớn nhất, và có các điểm nằm giữa $p_\alpha$ và một điểm ở trên nó, vì $W^*$ và $\mathbb{Q}$ không có điểm nhỏ nhất. Thứ tự $D_\alpha$ không có điểm đầu mút. Vậy thứ tự $L_S$, gồm các $D_\alpha$ đặt nối tiếp nhau, trù mật và không có điểm đầu mút. Cỡ của nó là $\aleph_1 \cdot \aleph_1 = \aleph_1$.

*Tìm các điểm $p_\alpha$.* Ta nói một điểm $p$ *cách xa phía trái* nếu mỗi tập đếm được các điểm nhỏ hơn $p$ có một cận trên cũng nhỏ hơn $p$. Mỗi tập con đếm được của $W$ có một cận trên trong $W$: các tọa độ thứ nhất của những điểm trong tập con ấy không vượt quá một $\beta < \omega_1$ nào đó (@ex:crd-omega-one-limit), và $(\beta + 1, 0)$ là một cận trên. Các điểm của những $D_\beta$ đứng trước nằm dưới $W$. Vậy $p_\alpha$ cách xa phía trái. Không điểm nào khác có tính chất này. Nếu $p = (\beta, q)$ nằm trong một bản sao của $W$, thì các điểm $(\beta, q - 1/n)$ với $n \geq 1$ không có cận trên nào nhỏ hơn $p$. Điều tương tự đúng với $q - 1/n$ trong một bản sao của $\mathbb{Q}$, và với $(\beta, q + 1/n)$ trong một bản sao của $W^*$, nơi thứ tự bị đảo ngược.

*Tìm $S$.* Ta nói $p$ *cách xa phía phải* nếu mỗi tập đếm được các điểm lớn hơn $p$ có một cận dưới lớn hơn $p$. Nếu $\alpha \in S$, thì các điểm ở trên $p_\alpha$ bắt đầu bằng một bản sao của $W^*$, và các $D_\beta$ đứng sau nằm trên bản sao này. Theo lập luận ở trên với thứ tự ngược lại, $p_\alpha$ cách xa phía phải. Nếu $\alpha \notin S$, thì các điểm ở trên $p_\alpha$ bắt đầu bằng một bản sao của $\mathbb{Q}$. Các số $-1, -2, -3, \dots$ trong bản sao này không có cận dưới nào lớn hơn $p_\alpha$. Vậy $p_\alpha$ không cách xa phía phải.

*Các tập khác nhau cho các thứ tự khác nhau.* Cho $h \colon L_S \to L_{S'}$ là một đẳng cấu. Nó đưa tập các điểm cách xa phía trái lên tập các điểm cách xa phía trái. Trong cả hai thứ tự, các điểm này là $p_0 < p_1 < \cdots$, với kiểu thứ tự $\omega_1$. Đẳng cấu duy nhất từ $\omega_1$ lên chính nó là ánh xạ đồng nhất, nên $h$ đưa $p_\alpha$ tới điểm $p_\alpha$ của thứ tự kia. Một đẳng cấu giữ tính chất “cách xa phía phải”. Vậy $\alpha \in S$ khi và chỉ khi $\alpha \in S'$, và $S = S'$. Có $2^{\aleph_1}$ tập $S$, nên có ít nhất $2^{\aleph_1}$ mô hình ở cỡ $\aleph_1$.

*Không có nhiều hơn.* Cho $\mathcal{L}$ đếm được. Mỗi cấu trúc ở cỡ $\aleph_1$ đẳng cấu với một cấu trúc có miền $\omega_1$. Một quan hệ $n$ ngôi là một tập con của $\omega_1^n$, nên có $2^{\aleph_1}$ quan hệ như vậy. Một hàm $n$ ngôi trên $\omega_1$ là một tập con của $\omega_1^{n + 1}$, nên có nhiều nhất $2^{\aleph_1}$ hàm, và một hằng có $\aleph_1$ giá trị có thể có. Ngôn ngữ có nhiều nhất $\aleph_0$ ký hiệu, nên có nhiều nhất $(2^{\aleph_1})^{\aleph_0} = 2^{\aleph_1 \cdot \aleph_0} = 2^{\aleph_1}$ cấu trúc có miền này.
:::

::: solution exr:mstr-lean-chain
```lean
import Mathlib.ModelTheory.ElementarySubstructures

open FirstOrder Language

theorem union_isElementary {L : Language} {M : Type*} [L.Structure M]
    {ι : Type*} [Nonempty ι] (S : ι → L.ElementarySubstructure M)
    (hS : Directed (· ≤ ·) fun i => (S i).toSubstructure) :
    (⨆ i, (S i).toSubstructure).IsElementary := by
  apply Substructure.isElementary_of_exists
  intro n φ x a ha
  choose j hj using fun k => (Substructure.mem_iSup_of_directed hS).1 (x k).2
  obtain ⟨i, hi⟩ := hS.finite_le j
  let y : Fin n → S i := fun k => ⟨x k, hi k (hj k)⟩
  have h : φ.ex.Realize (default : Empty → S i) y := by
    rw [← (S i).subtype.map_boundedFormula, Subsingleton.elim (_ ∘ default) default]
    exact BoundedFormula.realize_ex.2 ⟨a, ha⟩
  obtain ⟨b, hb⟩ := BoundedFormula.realize_ex.1 h
  refine ⟨⟨b, le_iSup (fun i => (S i).toSubstructure) i b.2⟩, ?_⟩
  rw [← (S i).subtype.map_boundedFormula, Subsingleton.elim (_ ∘ default) default,
    Fin.comp_snoc] at hb
  exact hb
```

Các dòng `choose` và `obtain` tìm một cấu trúc $\mathfrak{N}_i$ của họ chứa mọi tham số, và `y` là bộ các tham số trong $N_i$. Bước `h` nói rằng $\exists z \, \varphi(y, z)$ đúng trong $\mathfrak{N}_i$, vì nó đúng trong $\mathfrak{M}$ và $\mathfrak{N}_i \preccurlyeq \mathfrak{M}$. Vậy có một nhân chứng $b$ trong $N_i$. Các dòng cuối chuyển tính đúng của $\varphi(y, b)$ trở lại $\mathfrak{M}$, và $b$ nằm trong hợp.
:::
