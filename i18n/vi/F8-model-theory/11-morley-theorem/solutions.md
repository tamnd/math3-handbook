---
title: "Lời giải"
source: content/F8-model-theory/11-morley-theorem/solutions.md
source_hash: "69f928cd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mcat-opening

1. Ta có $I(T, \aleph_0) = 1$, vì cả ba lớp có cỡ $\aleph_0$. Ở cỡ $\aleph_1$, mỗi lớp có cỡ $\aleph_0$ hoặc $\aleph_1$, và ít nhất một lớp có cỡ $\aleph_1$. Số các lớp cỡ $\aleph_1$ là $1$, $2$ hoặc $3$. Vậy $I(T, \aleph_1) = 3$.
2. Các không gian có số chiều $1, 2, 3, \dots$ và $\aleph_0$ đều có $\aleph_0$ phần tử. Một không gian có $\aleph_1$ phần tử thì có một cơ sở gồm $\aleph_1$ phần tử.
3. Bước thứ nhất và bước thứ ba. Các bước 2 và 4 chỉ dùng việc $T$ là ω-ổn định và không có cặp Vaught nào.
:::

::: answer chk:mcat-ehrenfeucht-mostowski

1. Với các công thức của $\mathcal{L}$, tập $\langle X \rangle$ chứa một nhân chứng mỗi khi có một nhân chứng, nên nó là một cấu trúc con sơ cấp đối với ngôn ngữ $\mathcal{L}$. Với một công thức chứa các hàm mới, không có hàm nào cho ta một nhân chứng. Vậy $\langle X \rangle$ có thể không phải là một cấu trúc con sơ cấp đối với ngôn ngữ lớn hơn.
2. Nó có cỡ $\aleph_1$, theo phần 2 của @thm:mcat-ehrenfeucht-mostowski.
3. Một số thứ tự hữu hạn $j$ có vị trí “bằng $j$”. Một số thứ tự vô hạn ở trên mọi phần tử của $X$ và có vị trí $\infty$. Vậy có $\aleph_0$ vị trí. Vị trí “ngay dưới $x$” không xuất hiện.
4. Để có phần tử nhỏ nhất $x \in X$ với $x \geq j_k$. Phần tử này cho khoảng trống chứa $j_k$ một cái tên. Khi không có phần tử nhỏ nhất, một khoảng trống là một lát cắt, và một tập đếm được có thể có $2^{\aleph_0}$ lát cắt.
:::

::: answer chk:mcat-omega-stable

1. Các phần tử thực hiện các kiểu này phải vừa trong một mô hình cỡ $\kappa$. Ta biết rằng $\aleph_1 \leq \kappa$, nhưng ta không biết $2^{\aleph_0} \leq \kappa$ hay không.
2. Không. Với mỗi tập $P$ các số nguyên tố, có một kiểu trên $\emptyset$ nói với mỗi số nguyên tố $p$ rằng $p$ có chia hết $x$ hay không, như trong @ex:mcat-not-stable. Vậy $S_1(\emptyset)$ không đếm được, và lý thuyết không ω-ổn định.
3. Bước thứ ba. Một lớp vô hạn có thể giữ nguyên trong khi mô hình lớn lên.
:::

::: answer chk:mcat-prime

1. Chính tập $A$. Mỗi tập con vô hạn của một tập là một cấu trúc con sơ cấp, theo @thm:morr-dimension-model. Vậy một ánh xạ sơ cấp bộ phận $f \colon A \to N$ đã là một phép nhúng sơ cấp của $A$.
2. Khi ta chọn ảnh của $a_\alpha$, ánh xạ $f_\alpha$ đã được xác định trên $A_\alpha$. Ánh xạ mới phải giữ nguyên các công thức chứa $a_\alpha$ cùng với các phần tử $a_\beta$ trước đó. Vậy ảnh ấy phải có đúng kiểu cần có trên toàn bộ $f_\alpha(A_\alpha)$.
3. Một tập $B \subseteq M$ có ít hơn $\kappa$ phần tử phải là tập con của một $M_\alpha$ với $\alpha < \kappa$. Với $\kappa = \aleph_\omega$, một tập đếm được $B$ có thể có các phần tử xuất hiện ở các bước $\aleph_0, \aleph_1, \aleph_2, \dots$, và khi đó nó không là tập con của $M_\alpha$ nào.
:::

::: answer chk:mcat-vaughtian

1. Nếu $\varphi(\mathfrak{M})$ có $k$ phần tử, thì “$\varphi$ có đúng $k$ nghiệm” là một $\mathcal{L}(M)$-câu đúng trong $\mathfrak{M}$, nên cũng đúng trong $\mathfrak{N}$. Vì $\varphi(\mathfrak{M}) \subseteq \varphi(\mathfrak{N})$, hai tập bằng nhau.
2. Cho $\mathfrak{M}$ có $\aleph_0$ lớp cỡ $\aleph_0$, cho $\mathfrak{N}$ là $\mathfrak{M}$ thêm một lớp nữa cỡ $\aleph_0$, và cho $\varphi(x)$ là $x \mathrel{E} a$ với $a \in M$. Lời giải của @exr:mcat-which-pairs cho thấy $\mathfrak{M} \preccurlyeq \mathfrak{N}$.
3. Mục 1 của danh sách đưa vào $M'$ một bộ có cùng kiểu với mỗi bộ cho trước của $N'$. Hướng còn lại đúng vì $\mathfrak{M}' \preccurlyeq \mathfrak{N}'$.
4. Hợp sau $\omega_1$ bước không đếm được, nên nó không đẳng cấu với mô hình đếm được $\mathfrak{M}$. Khi đó ta không thể đặt một bản sao của cặp lên trên nó.
:::

::: answer chk:mcat-stretch

1. Công thức $\varphi(x) \wedge \neg (x \neq m)$ có nhiều nhất một nghiệm, nên nó không lớn.
2. Trong một mô hình đếm được, không công thức nào là lớn, nên không có chỗ nào để bắt đầu. Bổ đề thậm chí sai với mỗi $\mathfrak{M}$ đếm được: tập đếm được gồm các công thức $x \neq m$ với $m \in M$ được thực hiện trong mỗi mở rộng thực sự và không được thực hiện trong $\mathfrak{M}$.
3. Một đẳng cấu đưa tập đếm được $\varphi(\mathfrak{K})$ tới một tập do cùng công thức ấy định nghĩa, với các tham số khác. Ta không biết các tham số này. Vậy phép so sánh chỉ có hiệu lực nếu không có cách chọn tham số nào cho ta một tập vô hạn đếm được.
:::

::: answer chk:mcat-strongly-minimal

1. Với $y \neq 0$, có hai nghiệm là $y$ và $2y$, còn với $y = 0$ thì có một nghiệm. Tập nghiệm không bao giờ vô hạn, nên $n$ phải ít nhất là $2$, và $n = 2$ có tính chất cần tìm.
2. Việc $T$ là ω-ổn định cho ta mô hình nguyên tố, và cho ta các hạng và các bậc mà trong đó ta chọn giá trị nhỏ nhất. Việc không có cặp Vaught cho ta số $n$, và số này đưa một phép tách từ $\mathfrak{N}$ xuống $\mathfrak{M}_0$.
3. Bốn phần tử $10$, $12$, $30$ và $32$, nằm phía trên $20$.
:::

::: answer chk:mcat-theorem

1. Phần 1 dùng trực tiếp điều đó. Phần 2 dùng phần 1 hai lần: để thấy rằng $\mathfrak{M}$ được dựng trên $A$, và để thấy rằng $G$ là toàn ánh. Phần 3 dùng phần 1 một lần. Ngoài ra, công thức $\varphi(x, a)$ đến từ @prop:mcat-minimal-formula, và mệnh đề này dùng điều đó.
2. Hai mô hình có thể nhúng sơ cấp vào nhau mà vẫn không đẳng cấu. Chẳng hạn, hai thứ tự $\mathbb{R}$ và $\mathbb{R} \setminus \{0\}$ đều trù mật và không có điểm đầu mút. Mỗi thứ tự nhúng được vào thứ tự kia, và mọi phép nhúng đều là sơ cấp. Nhưng trong $\mathbb{R}$, mỗi tập bị chặn khác rỗng có một cận trên nhỏ nhất, còn trong $\mathbb{R} \setminus \{0\}$, tập các số âm không có cận trên nhỏ nhất.
3. Chúng đẳng cấu với nhau theo định lý. Hai tập không thể bằng nhau, vì khi đó $\mathfrak{M}$ sẽ là một cấu trúc con sơ cấp thực sự của $\mathfrak{N}$ chứa $D(\mathfrak{N}, a')$ và $a'$, trái với phần 1 của @lem:mcat-dimension-decides.
:::

::: answer chk:mcat-beyond

1. Ở mọi cỡ vô hạn. Nó phạm trù ở $\aleph_0$ vì nó có đúng một mô hình đếm được.
2. Không. Theo @thm:mcat-one-or-all, số các mô hình đếm được sẽ là $1$ hoặc $\aleph_0$.
3. Một không gian có số chiều $d \geq 1$ có cỡ $\aleph_1$ khi và chỉ khi $d \leq \aleph_1$. Vậy các số chiều là $1, 2, 3, \dots, \aleph_0, \aleph_1$, và có $\aleph_0$ không gian. Đây không phải là một mâu thuẫn, vì ngôn ngữ có cỡ $\aleph_1$, còn định lý nói về các cỡ lớn hơn $\lvert \mathcal{L} \rvert$.
:::

## Bài tập

::: solution exr:mcat-which-pairs

1. *Không.* Một tập con định nghĩa được vô hạn của một tập $M$, theo một biến, có phần bù hữu hạn, nên mỗi phần tử mới đều thuộc nó. Với số biến bất kỳ, ta dùng @thm:mcat-baldwin-lachlan: lý thuyết phạm trù ở mỗi cỡ không đếm được, nên nó không có cặp Vaught nào.
2. *Có.* Cho $\mathfrak{M}$ là tập các số hữu tỉ $x < 1$ và $\mathfrak{N} = \mathbb{Q}$. Cả hai đều là các thứ tự trù mật không có điểm đầu mút, và lý thuyết này có phép khử lượng từ, nên $\mathfrak{M} \preccurlyeq \mathfrak{N}$. Công thức $x < 0$ định nghĩa cùng một tập vô hạn trong cả hai.
3. *Có.* Cho $\mathfrak{M}$ có $\aleph_0$ lớp cỡ $\aleph_0$, và cho $\mathfrak{N}$ có thêm một lớp $C$ như vậy. Ta dùng tiêu chuẩn Tarski-Vaught. Cho $\mathfrak{N} \models \psi(c, b)$ với $b$ trong $M$ và $c \in C$. Cho $C'$ là một lớp của $\mathfrak{M}$ không chứa thành phần nào của $b$. Một hoán vị của $N$ đổi chỗ $C$ và $C'$ và giữ cố định mọi điểm khác là một tự đẳng cấu giữ cố định $b$. Nó đưa $c$ vào $M$, và ảnh ấy thỏa mãn $\psi(x, b)$. Vậy $\mathfrak{M} \preccurlyeq \mathfrak{N}$. Với $a \in M$, công thức $x \mathrel{E} a$ định nghĩa cùng một tập vô hạn trong cả hai.
4. *Không*, vì $\operatorname{ACF}_0$ phạm trù ở mỗi cỡ không đếm được (@cor:mcat-no-pair).
5. *Không*, vì cùng lý do (@ex:mcat-group-four).
:::

::: solution exr:mcat-two-classes-count

1. Một mô hình được xác định bởi các cỡ $\lambda \leq \mu$ của hai lớp, và cỡ của nó là $\mu$. Với $\aleph_1$, các cặp là $(\aleph_0, \aleph_1)$ và $(\aleph_1, \aleph_1)$. Với $\aleph_3$, các cặp là $(\aleph_0, \aleph_3)$, $(\aleph_1, \aleph_3)$, $(\aleph_2, \aleph_3)$ và $(\aleph_3, \aleph_3)$.
2. Ba cỡ, theo thứ tự tăng, là $(\aleph_0, \aleph_0, \aleph_1)$, $(\aleph_0, \aleph_1, \aleph_1)$ hoặc $(\aleph_1, \aleph_1, \aleph_1)$. Vậy có ba mô hình.
:::

::: solution exr:mcat-two-sides
Lý thuyết các thứ tự tuyến tính trù mật không có điểm đầu mút là $\aleph_0$-phạm trù theo định lý Cantor. Nó không ω-ổn định, nên theo @thm:mcat-omega-stable, nó không phạm trù ở cỡ không đếm được nào. Lý thuyết của hai lớp vô hạn là một ví dụ thứ hai.

Lý thuyết $\operatorname{ACF}_0$ là $\kappa$-phạm trù với mỗi $\kappa$ không đếm được. Nó không là $\aleph_0$-phạm trù, vì các bao đóng đại số của $\mathbb{Q}$ và của $\mathbb{Q}(t)$ đều đếm được và lần lượt có bậc siêu việt $0$ và $1$.

Câu trả lời cho câu hỏi cuối cùng là định lý Morley, @thm:mcat-morley.
:::

::: solution exr:mcat-vector-prime
*Trên $\mathbb{Q}$.* Giả sử $A$ chứa một vectơ $v \neq 0$. Khi đó bao tuyến tính $W$ của $A$ là vô hạn, và nó là bao đóng đại số của chính nó. Vậy $W$ là miền của một cấu trúc con sơ cấp (phần 3 của @thm:morr-dimension-model). Mỗi phần tử của $W$ là giá trị $t(b)$ của một hạng thức tại các phần tử $b$ của $A$. Vậy kiểu của nó trên $A$, và trên mỗi tập lớn hơn, được cô lập bởi $x = t(b)$. Nếu liệt kê các phần tử của $W \setminus A$ theo một thứ tự bất kỳ, ta thấy rằng $W$ được dựng trên $A$. Vậy $W$ là mô hình nguyên tố trên $A$.

Nếu $A \subseteq \{0\}$, ta chọn một $v \neq 0$ bất kỳ. Mọi vectơ khác không có cùng kiểu trên $\emptyset$, nhờ một tự đẳng cấu tuyến tính. Vậy công thức $x \neq 0$ cô lập kiểu của $v$. Khi đó $\mathbb{Q} v$ được dựng trên $A$: trước hết là $v$, sau đó là các bội của $v$. Mô hình nguyên tố là một không gian có số chiều $1$.

*Trên $\mathbb{F}_2$.* Nếu $A$ vô hạn, thì bao tuyến tính của nó vô hạn, và là mô hình nguyên tố như trước. Nếu $A$ hữu hạn, thì bao tuyến tính của nó hữu hạn và không phải là một mô hình. Cho $W$ là một không gian có số chiều $\aleph_0$ chứa $A$, và liệt kê các phần tử của nó thành $w_0, w_1, \dots$. Kiểu của $w_i$ trên tập hữu hạn $A \cup \{w_j : j < i\}$ là cô lập. Để thấy điều này, gọi $U$ là bao tuyến tính hữu hạn của tập này. Nếu $w_i \in U$, ta dùng một hạng thức. Nếu $w_i \notin U$, ta dùng công thức “$x \neq u$ với mỗi $u \in U$”, vì mọi vectơ ngoài $U$ có cùng kiểu trên $U$. Vậy $W$ được dựng trên $A$, và mô hình nguyên tố có số chiều $\aleph_0$.
:::

::: solution exr:mcat-skolem-rationals

1. Tiên đề Skolem chỉ đòi hỏi rằng $x < f(x)$ nếu có một $y$ nào đó với $x < y$. Điều này đúng với $f(x) = x + 1$. Ánh xạ $g(x) = 2x$ là một tự đẳng cấu của $(\mathbb{Q}, <)$. Nếu đồ thị của $f$ định nghĩa được mà không dùng tham số, thì $g$ đưa đồ thị tới chính nó, và $g(f(x)) = f(g(x))$ với mọi $x$. Nhưng $g(f(x)) = 2x + 2$ và $f(g(x)) = 2x + 1$.
2. Với công thức $\varphi(x, y) = (y = y)$, mỗi phần tử là một nhân chứng. Vậy mọi hàm $h \colon \mathbb{Q} \to \mathbb{Q}$ là một hàm Skolem cho công thức này. Đặt $h(x) = 0$ với $x \in S$ và $h(x) = 1$ với $x \notin S$. Khi đó công thức $h(x) = 0$ định nghĩa $S$ với tham số $0$. Các hàm cho các công thức khác có thể được chọn theo một cách được phép bất kỳ. Vậy có một mở rộng Skolem của $(\mathbb{Q}, <)$ mà trong đó $S$ định nghĩa được. Trong chính $(\mathbb{Q}, <)$, chỉ các hợp hữu hạn của các khoảng và các điểm là định nghĩa được.
:::

::: solution exr:mcat-continuum-types
Cho $(a_r)_{r \in \mathbb{R}}$ là dãy sinh ra $\mathfrak{M}$. Công thức $x_1 < x_2$ đúng với $(b_m, b_n)$ với mọi $m < n$. Vậy theo @thm:cpct-indiscernibles, ta có $a_r < a_s$ với mọi $r < s$. Đặt $A = \{a_q : q \in \mathbb{Q}\}$, một tập đếm được. Với hai số thực $r < s$, có một số hữu tỉ $q$ với $r < q < s$. Công thức $x < a_q$ đúng với $a_r$ và sai với $a_s$. Vậy các phần tử $a_r$ với $r \in \mathbb{R}$ có $2^{\aleph_0}$ kiểu khác nhau trên $A$. Không có nhiều hơn $2^{\aleph_0}$ kiểu trên một tập đếm được trong một ngôn ngữ đếm được.

Không có mâu thuẫn nào, vì $(\mathbb{R}, <)$ không phải là một thứ tự tốt. Chẳng hạn, tập các số hữu tỉ $q > \sqrt{2}$ không có phần tử nhỏ nhất, nên vị trí của $a_{\sqrt{2}}$ không được một phần tử nào của $A$ gọi tên.
:::

::: solution exr:mcat-definable-size

1. Cho $\varphi(x, b)$ định nghĩa một tập vô hạn $X$ trong $\mathfrak{M}$, và giả sử $\lvert X \rvert < \lvert M \rvert$. Theo @thm:mstr-downward, có $\mathfrak{M}_1 \preccurlyeq \mathfrak{M}$ chứa các thành phần của $b$ và của mọi phần tử của $X$, và có nhiều nhất $\lvert X \rvert + \aleph_0 < \lvert M \rvert$ phần tử. Vậy $M_1 \neq M$, và $\varphi(\mathfrak{M}_1, b) = X = \varphi(\mathfrak{M}, b)$. Đây là một cặp Vaught. Theo @cor:mcat-no-pair, không có cặp nào như vậy, mâu thuẫn.
2. Nếu $T$ có một cặp Vaught, thì theo @thm:mcat-two-cardinal, sẽ có một mô hình cỡ $\aleph_1$ có một tập định nghĩa được vô hạn đếm được. Điều này trái với giả thiết. Vậy $T$ là ω-ổn định và không có cặp Vaught nào, và theo @thm:mcat-baldwin-lachlan, nó là $\lambda$-phạm trù với mỗi $\lambda$ không đếm được.
:::

::: solution exr:mcat-indiscernible-prime
*Tính độc lập.* Giả sử các $a_i$ không độc lập đại số. Cho $n \geq 1$ là số nhỏ nhất sao cho có một đa thức $h \neq 0$ trong $\mathbb{Q}[X_1, \dots, X_n]$ thỏa mãn $h(a_{i_1}, \dots, a_{i_n}) = 0$ với các chỉ số $i_1 < \dots < i_n$ nào đó. Phương trình $h(x_1, \dots, x_n) = 0$ là một công thức. Theo tính không phân biệt được, $h(a_{j_1}, \dots, a_{j_n}) = 0$ với mọi $j_1 < \dots < j_n$. Ta viết
$$ h = \sum_k h_k(X_1, \dots, X_{n-1}) \, X_n^k . $$
Có một $h_k$ khác $0$. Theo cách chọn $n$, ta có $h_k(a_0, \dots, a_{n-2}) \neq 0$. (Với $n = 1$, đây là một số khác không.) Vậy $h(a_0, \dots, a_{n-2}, X)$ là một đa thức khác không theo một biến. Nhưng mọi $a_j$ với $j \geq n - 1$ đều là nghiệm của đa thức này, và có vô hạn $a_j$ như vậy. Đây là một mâu thuẫn.

*Mô hình nguyên tố.* Đặt $k = \mathbb{Q}(a_0, a_1, a_2, \dots)$, và gọi $L$ là bao đóng đại số của nó trong $K$. Trường $L$ đóng đại số, nên $L \preccurlyeq K$. Trường này đếm được. Như trong @ex:mcat-acf-prime, ta liệt kê các phần tử ngoài $A = \{a_i : i \in \mathbb{N}\}$. Mỗi phần tử là đại số trên $k$, nên nó có kiểu cô lập trên $A$ và các phần tử trước nó. Vậy $L$ được dựng trên $A$ và là mô hình nguyên tố trên $A$. Các $a_i$ là một cơ sở siêu việt của $L$, nên bậc siêu việt là $\aleph_0$.
:::

::: solution exr:mcat-successor

1. Trong một mô hình, $S$ là một song ánh không có chu trình hữu hạn. Vậy mô hình là hợp rời của các xích, mỗi xích đẳng cấu với $(\mathbb{Z}, S)$, và nó được xác định bởi số $\nu \geq 1$ các xích của nó. Theo @ex:morr-dimensions, mỗi $\nu \geq 1$ đều xuất hiện. Một mô hình có $\nu$ xích thì có $\nu \cdot \aleph_0$ phần tử. Vậy các mô hình đếm được có $1, 2, 3, \dots$ hoặc $\aleph_0$ xích, và có $\aleph_0$ mô hình như vậy. Một mô hình cỡ $\aleph_1$ có $\aleph_1$ xích, nên có đúng một mô hình.
2. Mô hình nguyên tố là $(\mathbb{Z}, S)$, có một xích. Cho $\mathfrak{M}$ là một mô hình và $A \subseteq M$ khác rỗng. Hợp $U$ của các xích có điểm chung với $A$ là bao đóng đại số của $A$, và hợp này vô hạn. Vậy $U$ là một cấu trúc con sơ cấp theo phần 3 của @thm:morr-dimension-model. Mỗi phần tử của $U$ có dạng $S^k(a)$ hoặc $S^{-k}(a)$ với $a \in A$ và $k \in \mathbb{N}$, nên một công thức $x = S^k(a)$ hoặc $S^k(x) = a$ cô lập kiểu của nó. Vậy $U$ được dựng trên $A$ và là mô hình nguyên tố trên $A$. Với $A = \emptyset$, trước hết ta lấy một phần tử $c$ của $\mathbb{Z}$. Mọi phần tử của một mô hình có cùng kiểu trên $\emptyset$, vì các phép tịnh tiến của các xích và các phép đổi chỗ hai xích là các tự đẳng cấu. Vậy $x = x$ cô lập kiểu của $c$, và $\mathbb{Z}$ được dựng trên $\emptyset$.
:::

::: solution exr:mcat-chain-classes

1. *Các mô hình.* Tập được chia thành các xích, là các bản sao của $(\mathbb{Z}, S)$, và mỗi lớp của $E$ là một hợp của các xích. Có vô hạn lớp. Vậy một mô hình được xác định bởi dữ liệu sau: với mỗi bản số $\nu \geq 1$, số các lớp có đúng $\nu$ xích. Ta gọi một mô hình đếm được là *đầy* nếu nó có $\aleph_0$ lớp và mỗi lớp có $\aleph_0$ xích. Mọi mô hình đầy đều đẳng cấu với nhau.

   *Mỗi mô hình đếm được $\mathfrak{M}$ có một mở rộng sơ cấp đầy.* Với $a \in M$, xét các công thức $x \mathrel{E} a$ và $S^k(x) \neq b$, $x \neq S^k(b)$ với mọi $b \in M$ và $k \in \mathbb{N}$. Hữu hạn công thức trong số đó có một nghiệm chung $S^l(a)$ với $l$ đủ lớn. Vậy đây là một kiểu bộ phận. Theo @prop:mtyp-realize, có một mở rộng sơ cấp đếm được của $\mathfrak{M}$ có một xích mới trong lớp của mỗi $a \in M$. Nếu ta lặp lại điều này $\omega$ lần, thì hợp có $\aleph_0$ xích trong mỗi lớp. Vậy hợp là đầy.

   *Đầy đủ.* Mỗi mô hình của $T$ vô hạn và có một cấu trúc con sơ cấp đếm được. Mỗi mô hình đếm được tương đương sơ cấp với mô hình đầy. Vậy mọi mô hình tương đương sơ cấp với nhau.

   *ω-ổn định.* Mỗi tập đếm được là tập con của một mô hình đếm được $\mathfrak{W}$, nên chỉ cần chỉ ra rằng $S_1(W)$ đếm được. Cho $p, q \in S_1(W)$ là các kiểu của các phần tử mới. Có một mở rộng sơ cấp đếm được $\mathfrak{N}$ của $\mathfrak{W}$ với một phần tử $c$ thực hiện $p$ và một phần tử $d$ thực hiện $q$, và ta có thể giả sử $\mathfrak{N}$ là đầy. Các xích của $c$ và của $d$ không có điểm chung với $W$. Nếu $c$ và $d$ thuộc lớp của cùng một $w \in W$, thì phép đổi chỗ hai xích của chúng đưa $c$ tới $d$, hoặc một phép tịnh tiến của một xích, là một tự đẳng cấu giữ cố định $W$. Vậy $p = q$. Bây giờ giả sử cả $c$ lẫn $d$ đều không thuộc lớp của một phần tử nào của $W$. Nếu các lớp của chúng khác nhau, thì cả hai lớp có $\aleph_0$ xích. Một phép đổi chỗ hai lớp này đưa $c$ tới $d$ là một tự đẳng cấu giữ cố định $W$. Nếu chúng thuộc cùng một lớp, ta đổi chỗ hai xích hoặc tịnh tiến. Vậy một lần nữa $p = q$. Do đó $S_1(W)$ có một kiểu cho mỗi $w \in W$, một kiểu cho mỗi lớp của $\mathfrak{W}$ và một kiểu nữa.
2. Với mỗi tập khác rỗng $Y \subseteq \{1, 2, 3, \dots\}$, cho $\mathfrak{M}_Y$ có $\aleph_0$ lớp với đúng $n$ xích cho mỗi $n \in Y$, và không có lớp nào khác. Đây là một mô hình đếm được của $T$. Từ $\mathfrak{M}_Y$ ta lấy lại được $Y$, đó là tập các số xích trong một lớp. Vậy có ít nhất $2^{\aleph_0}$ mô hình đếm được. Một ngôn ngữ đếm được có nhiều nhất $2^{\aleph_0}$ cấu trúc với miền $\mathbb{N}$.
3. Cho $\mathfrak{M}$ là đầy, và cho $\mathfrak{N}$ là $\mathfrak{M}$ thêm một lớp nữa $C$ gồm $\aleph_0$ xích. Như trong lời giải của @exr:mcat-which-pairs, một phép đổi chỗ $C$ với một lớp của $\mathfrak{M}$ không chứa thành phần nào của một bộ $b$ cho trước chỉ ra rằng $\mathfrak{M} \preccurlyeq \mathfrak{N}$. Với $a \in M$, tập vô hạn do $x \mathrel{E} a$ định nghĩa là như nhau trong cả hai.
:::

::: solution exr:mcat-finite-classes

1. Giả sử $\chi(y)$ nói điều này trong mọi mô hình của $T$. Trong $\mathfrak{M}$, mọi lớp đều hữu hạn, nên $\mathfrak{M} \models \forall y \, \neg \chi(y)$. Câu này thuộc $T$, nên không mô hình nào của $T$ có một lớp vô hạn. Bây giờ ta thêm một hằng $c$, và cho $\Sigma$ là $T$ cùng với các câu “lớp của $c$ có ít nhất $k$ phần tử” với mọi $k$. Một phần hữu hạn của $\Sigma$ đúng trong $\mathfrak{M}$ nếu $c$ là một phần tử của một lớp đủ lớn. Theo tính compact, $T$ có một mô hình có một lớp vô hạn. Đây là một mâu thuẫn.
2. Cũng theo cách đó, với hai hằng $c_1, c_2$ và câu $\neg (c_1 \mathrel{E} c_2)$, có một mô hình $\mathfrak{M}_1$ của $T$ có hai lớp vô hạn khác nhau $C_1$ và $C_2$. Cho $\mathfrak{N}$ là $\mathfrak{M}_1$ thêm một điểm mới $d$ trong lớp $C_2$. Cho $\mathfrak{N} \models \psi(d, b)$ với $b$ trong $M_1$. Lấy $d' \in C_2$ không phải là một thành phần của $b$. Ánh xạ đổi chỗ $d$ và $d'$ là một tự đẳng cấu của $\mathfrak{N}$ giữ cố định $b$, nên $\mathfrak{N} \models \psi(d', b)$. Theo tiêu chuẩn Tarski-Vaught, $\mathfrak{M}_1 \preccurlyeq \mathfrak{N}$. Công thức $x \mathrel{E} c_1$ định nghĩa tập vô hạn $C_1$ trong cả hai. Đây là một cặp Vaught.
:::

::: solution exr:mcat-one-predicate
Một cấu trúc được xác định bởi cỡ $\lambda$ của $P$ và cỡ $\mu$ của phần bù của nó, và cấu trúc là vô hạn nếu một trong hai cỡ là vô hạn. Với mỗi $n \in \mathbb{N}$, cho $T_{n, \infty}$ nói rằng $P$ có đúng $n$ phần tử và phần bù vô hạn. Cho $T_{\infty, n}$ nói cùng điều ấy với hai tập đổi chỗ cho nhau, và cho $T_{\infty, \infty}$ nói rằng cả hai tập đều vô hạn. Mỗi cấu trúc vô hạn là một mô hình của đúng một trong các lý thuyết này. Mỗi lý thuyết không có mô hình hữu hạn, và có đúng một mô hình đếm được. Vậy nó đầy đủ theo @thm:mstr-vaught. Đó là tất cả các lý thuyết đầy đủ có mô hình vô hạn.

- Các lý thuyết $T_{n, \infty}$ và $T_{\infty, n}$: trong một mô hình có cỡ vô hạn $\kappa$, tập vô hạn có cỡ $\kappa$. Vậy chúng phạm trù ở mỗi cỡ vô hạn, và có đúng một mô hình cỡ $\aleph_1$.
- Lý thuyết $T_{\infty, \infty}$: một mô hình cỡ $\kappa$ là một cặp $(\lambda, \mu)$ các bản số vô hạn có số lớn nhất là $\kappa$. Với $\kappa = \aleph_0$, có một cặp. Với $\kappa = \aleph_1$, có ba cặp: $(\aleph_0, \aleph_1)$, $(\aleph_1, \aleph_0)$ và $(\aleph_1, \aleph_1)$. Với mỗi $\kappa$ không đếm được, hai cặp $(\aleph_0, \kappa)$ và $(\kappa, \kappa)$ là khác nhau. Vậy lý thuyết chỉ phạm trù ở $\aleph_0$.

Với hai lớp vô hạn của một quan hệ tương đương, số mô hình là $2$ chứ không phải $3$, vì $E$ không phân biệt hai lớp với nhau.
:::

::: solution exr:mcat-not-complete

1. Cho $T'$ là $T$ cùng với các câu “có ít nhất $n$ phần tử” với mọi $n \in \mathbb{N}$. Các mô hình của $T'$ là các mô hình vô hạn của $T$. Vậy $T'$ có một mô hình và không có mô hình hữu hạn, và nó là $\kappa$-phạm trù. Theo @thm:mstr-vaught, nó đầy đủ. Theo @thm:mcat-morley, nó là $\lambda$-phạm trù với mỗi $\lambda$ không đếm được. Các mô hình cỡ $\lambda$ của $T$ là các mô hình cỡ $\lambda$ của $T'$. Vậy $T$ là $\lambda$-phạm trù.
2. Cho $T$ là lý thuyết của tất cả các không gian vectơ trên $\mathbb{F}_2$. Nó phạm trù ở mỗi cỡ vô hạn. Nó có các mô hình $0$ và $\mathbb{F}_2$, và câu $\forall x \, (x = 0)$ đúng trong mô hình thứ nhất và sai trong mô hình thứ hai. Vậy $T$ không đầy đủ.
:::

::: solution exr:mcat-atomic

1. Theo phần 1 của @thm:mcat-prime-over, có $\mathfrak{M}_1 \preccurlyeq \mathfrak{M}$ chứa $A$ và được dựng trên $A$. Ánh xạ đồng nhất của $A$ là một ánh xạ sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{M}_1$. Vì $\mathfrak{M}$ là nguyên tố trên $A$, ánh xạ đồng nhất này mở rộng được thành một phép nhúng sơ cấp $g \colon \mathfrak{M} \to \mathfrak{M}_1$ giữ cố định $A$. Cho $b$ là một bộ hữu hạn trong $M$. Với mỗi $\mathcal{L}(A)$-công thức $\psi$, ta có $\mathfrak{M} \models \psi(b)$ khi và chỉ khi $\mathfrak{M}_1 \models \psi(g(b))$. Vậy $\operatorname{tp}(b / A) = \operatorname{tp}(g(b) / A)$, và kiểu này là cô lập theo phần 3 của @thm:mcat-prime-over.
2. Ta mở rộng ngôn ngữ của cả hai mô hình bằng các hằng cho các phần tử của $A$. Ngôn ngữ $\mathcal{L}(A)$ đếm được. Ánh xạ đồng nhất của $A$ là sơ cấp bộ phận, nên $\mathfrak{M}_A$ và $\mathfrak{N}_A$ là các mô hình của cùng một lý thuyết đầy đủ. Cả hai đều đếm được theo phần 4 của @thm:mcat-prime-over. Theo phần 1, cả hai đều là nguyên tử. Theo @thm:omty-prime-atomic, hai mô hình nguyên tử đếm được của một lý thuyết đầy đủ trong một ngôn ngữ đếm được thì đẳng cấu với nhau. Một đẳng cấu giữa hai cấu trúc đã mở rộng ngôn ngữ giữ cố định mỗi phần tử của $A$.
:::

::: solution exr:mcat-rank-two
*Các lớp kề.* Nhóm $N_2$ là cực tiểu mạnh theo @ex:morr-components. Song ánh định nghĩa được $x \mapsto x + w$ đưa nó tới lớp kề $w + N_2$, trong mỗi mở rộng sơ cấp cũng vậy. Vậy mỗi lớp kề là cực tiểu mạnh. Một tập định nghĩa được chỉ khác một tập cực tiểu mạnh ở hữu hạn phần tử thì cũng cực tiểu mạnh, vì các tập hữu hạn có hạng không vượt quá $0$ và không làm thay đổi hạng $1$ và bậc $1$.

*Không có tập nào khác.* Cho $X \subseteq N$ là cực tiểu mạnh, được định nghĩa bởi một công thức $\varphi$ trên $N$. Các tự đẳng cấu trong ví dụ ấy dùng được trên mọi mô hình. Vậy $S_1(N)$ chứa kiểu của mỗi $w \in N$ và hai loại kiểu khác. Với mỗi lớp kề $w + N_2$, có một kiểu $p_w$ nói rằng $x \in w + N_2$ và $x \neq n$ với mọi $n \in N$. Ngoài ra có một kiểu $q$ của các phần tử ở ngoài mọi lớp kề của các phần tử của $N$. Tập $X$ vô hạn. Vậy $\varphi$ cùng với các công thức $x \neq n$ với mọi $n \in N$ là một kiểu bộ phận, và $\varphi$ thuộc một $p_w$ nào đó hoặc thuộc $q$.

*Kiểu $q$ không thể xảy ra.* Giả sử $\varphi \in q$. Cho $\mathfrak{N}' \succcurlyeq \mathfrak{N}$ chứa một phần tử $c$ thực hiện $q$, và đặt $N'_2 = \{x \in N' : 2x = 0\}$. Lấy $w \in N \setminus N_2$. Hai lớp kề $c + N'_2$ và $c + w + N'_2$ khác nhau, và không lớp nào chứa một phần tử của $N$. Vậy mọi phần tử của chúng có kiểu $q$ và thỏa mãn $\varphi$. Do đó $\varphi(\mathfrak{N}')$ chứa hai tập định nghĩa được vô hạn rời nhau. Điều này mâu thuẫn với việc $\varphi$ là cực tiểu mạnh.

Vậy $\varphi \in p_w$ với một $w \in N$ nào đó. Khi đó $X \cap (w + N_2)$ vô hạn, vì trong trường hợp ngược lại, $p_w$ sẽ chứa $\neg \varphi$. Cả $X$ và $w + N_2$ đều là cực tiểu mạnh, và một tập con định nghĩa được vô hạn của mỗi tập ấy có phần bù hữu hạn trong nó. Vậy $X \setminus (w + N_2)$ và $(w + N_2) \setminus X$ đều hữu hạn.
:::

::: solution exr:mcat-lindstrom
*Bước 1: mô hình cỡ $\kappa$ là đóng tồn tại.* Lý thuyết $T$ là lý thuyết quy nạp (@def:cpct-inductive-theory). Cho $\mathfrak{M}$ là một mô hình cỡ $\kappa$ của $T$. Theo @thm:qelm-existentially-closed, có một mô hình đóng tồn tại $\mathfrak{N} \supseteq \mathfrak{M}$ của $T$ với $\lvert N \rvert \leq \kappa + \lvert \mathcal{L} \rvert = \kappa$. Vậy $\lvert N \rvert = \kappa$. Vì $T$ là $\kappa$-phạm trù, mỗi mô hình cỡ $\kappa$ đẳng cấu với $\mathfrak{N}$, nên nó là đóng tồn tại.

*Bước 2: mọi mô hình đều đóng tồn tại.* Giả sử $\mathfrak{K} \subseteq \mathfrak{M}$ là các mô hình của $T$, và một công thức nguyên thủy $\exists y \, \theta(a, y)$ với $a$ trong $K$ đúng trong $\mathfrak{M}$ và sai trong $\mathfrak{K}$. Ta thêm vào $\mathcal{L}$ một vị từ một ngôi $P$, các hằng $c$ cho bộ $a$ và các hằng $d_i$ với $i < \kappa$. Cho $\Sigma$ chứa các câu sau:

- các tiên đề của $T$, và với mỗi tiên đề $\forall x \, \exists y \, \chi(x, y)$ của $T$, câu có được khi mọi lượng từ bị giới hạn vào $P$;
- các câu nói rằng $P$ chứa các hằng của $\mathcal{L}$ và các thành phần của $c$, và đóng đối với các hàm của $\mathcal{L}$;
- câu $\exists y \, \theta(c, y)$, và câu nói rằng không có bộ $y$ nào với các thành phần thuộc $P$ thỏa mãn $\theta(c, y)$;
- các câu $P(d_i)$ và $d_i \neq d_j$ với mọi $i \neq j$.

Một phần hữu hạn của $\Sigma$ nhắc đến hữu hạn $d_i$. Phần này đúng trong $\mathfrak{M}$ với $P = K$ và $c = a$, vì $K$ vô hạn. Theo tính compact, $\Sigma$ có một mô hình. Ngôn ngữ có cỡ $\kappa$, nên theo @thm:mstr-downward, có một mô hình $\mathfrak{M}'$ có cỡ không vượt quá $\kappa$. Gọi $K'$ là tập $P$ trong mô hình này. Nó là miền của một cấu trúc con $\mathfrak{K}'$, và $\mathfrak{K}'$ là một mô hình của $T$. Các $d_i$ cho thấy $\lvert K' \rvert = \kappa$. Công thức $\theta$ không có lượng từ, nên nó có cùng ý nghĩa trong $\mathfrak{K}'$ và trong $\mathfrak{M}'$. Vậy $\exists y \, \theta(c, y)$ đúng trong $\mathfrak{M}'$ và sai trong $\mathfrak{K}'$. Điều này mâu thuẫn với bước 1.

*Bước 3.* Theo bước 2, mỗi mô hình của $T$ là đóng tồn tại trong mỗi mô hình lớn hơn của $T$. Theo tiêu chuẩn Robinson (@thm:qelm-robinson-test), $T$ là đầy đủ theo mô hình.
:::

::: solution exr:mcat-infinitely-many
Lý thuyết là ω-ổn định và không có cặp Vaught nào. Chứng minh của @lem:mcat-dimension-decides chỉ dùng việc công thức là cực tiểu mạnh và có các tham số trong mô hình nguyên tố. Vậy bổ đề đúng cho $\varphi(x)$, với $a$ là bộ rỗng.

1. Một đẳng cấu đưa $D(\mathfrak{M})$ tới $D(\mathfrak{N})$ và đưa các cơ sở tới các cơ sở. Ngược lại, các số chiều bằng nhau cho một đẳng cấu theo phần 2 của bổ đề.
2. Cho $\mathfrak{K}$ là một mô hình không đếm được. Theo phần 3 của bổ đề, $D(\mathfrak{K})$ có một cơ sở không đếm được. Cho $\mathfrak{M} \preccurlyeq \mathfrak{K}$ là đếm được và chứa $\aleph_0$ phần tử của cơ sở này. Một tập con vô hạn của một tập độc lập là độc lập, nên $\dim \mathfrak{M} = \aleph_0$. Nếu mọi mô hình đếm được có số chiều $\aleph_0$, thì theo 1, tất cả chúng đẳng cấu với nhau, và $T$ sẽ là $\aleph_0$-phạm trù. Vậy có một mô hình đếm được có số chiều hữu hạn.
3. Mỗi phần tử của $D(\mathfrak{M})$ là đại số trên một cơ sở $B_0$, và $\lvert B_0 \rvert = m$. Tập $D(\mathfrak{M})$ vô hạn, vì $\varphi$ là cực tiểu mạnh.
4. Giả sử có một công thức $\theta(x)$ trên $B$ cô lập $q$. Ta có thể giả sử rằng $\theta$ kéo theo $\varphi$. Công thức $\theta$ có vô hạn nghiệm trong $\mathfrak{N}$: trong trường hợp ngược lại, mọi nghiệm của $\theta$ sẽ là đại số trên $B$, mà $q$ chứa phủ định của mỗi công thức trên $B$ có hữu hạn nghiệm. Vì $\varphi$ là cực tiểu mạnh, mọi phần tử của $D(\mathfrak{N})$, trừ hữu hạn phần tử, thỏa mãn $\theta$.

   Cho $B' \subseteq B$ có $m$ phần tử. Theo @lem:morr-independent-type, một song ánh $B_0 \to B'$ là một ánh xạ sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{N}$. Nếu $\sigma$ là một công thức trên $B_0$ có đúng $k$ nghiệm trong $D(\mathfrak{M})$, thì công thức tương ứng với nó trên $B'$ có đúng $k$ nghiệm trong $D(\mathfrak{N})$. Theo 3, có các tập hữu hạn dạng này với số phần tử lớn tùy ý. Vậy có vô hạn phần tử của $D(\mathfrak{N})$ là đại số trên $B'$, nên cũng đại số trên $B$. Một trong các phần tử ấy, gọi là $d$, thỏa mãn $\theta$. Cho $\sigma$ là một công thức trên $B$ có hữu hạn nghiệm và đúng với $d$. Khi đó $\neg \sigma \in q$, nên $\theta$ kéo theo $\neg \sigma$. Đây là một mâu thuẫn tại $d$.
5. Lấy một tập $B$ như vậy có $n$ phần tử trong một mô hình không đếm được $\mathfrak{N}$. Theo @thm:mcat-prime-over, có một mô hình đếm được $\mathfrak{M}_n \preccurlyeq \mathfrak{N}$ được dựng trên $B$, và kiểu trên $B$ của mỗi phần tử của nó là cô lập. Bao đóng đại số của một tập con của $M_n$ là như nhau trong $\mathfrak{M}_n$ và trong $\mathfrak{N}$, nên $B$ độc lập trong $D(\mathfrak{M}_n)$. Nếu có một $c \in D(\mathfrak{M}_n)$ không đại số trên $B$, thì kiểu của nó trên $B$ sẽ là $q$ theo phần 4 của @prop:morr-sm-tests. Nhưng $q$ không cô lập. Vậy $B$ là một cơ sở, và $\dim \mathfrak{M}_n = n$.

Theo 1, các mô hình $\mathfrak{M}_n$ với $n \geq m$ đôi một không đẳng cấu. Vậy $T$ có vô hạn mô hình đếm được, và theo @cor:mcat-countable-models, có đúng $\aleph_0$ mô hình đếm được.
:::

::: solution exr:mcat-lean
Đây là bước đi từ một song ánh giữa hai cơ sở tới một đẳng cấu giữa hai cấu trúc mà chúng sinh ra. Với các không gian vectơ, tập cực tiểu mạnh là toàn bộ không gian, nên không cần các bước khác của @lem:mcat-dimension-decides. Mathlib cho ánh xạ này dưới tên `Module.Basis.equiv`, và `Module.Basis.equiv_apply` cho các giá trị của nó trên cơ sở. Chứng minh đã được kiểm tra bằng Lean và Mathlib trên máy thử nghiệm của ta.

```lean
import Mathlib.LinearAlgebra.Basis.Basic

example {K V V' ι ι' : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup V'] [Module K V'] (b : Module.Basis ι K V)
    (b' : Module.Basis ι' K V') (e : ι ≃ ι') :
    ∃ f : V ≃ₗ[K] V', ∀ i, f (b i) = b' (e i) :=
  ⟨b.equiv b' e, fun i => b.equiv_apply i b' e⟩
```
:::
