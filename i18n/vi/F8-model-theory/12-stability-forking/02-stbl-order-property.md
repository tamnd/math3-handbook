---
title: "Tính chất thứ tự"
source: content/F8-model-theory/12-stability-forking/02-stbl-order-property.md
source_hash: "750a3f9f"
translator: agent
reviewed_by: ""
---

Với một $n$ cố định, phát biểu “$\varphi$ có một bậc thang độ dài $n$” là một câu của $\mathcal{L}$. Câu này nói rằng có các bộ $x_1, \dots, x_n, y_1, \dots, y_n$ thỏa mãn một danh sách hữu hạn các điều kiện. Lý thuyết $T$ đầy đủ, nên câu này đúng trong mọi mô hình của $T$ hoặc không đúng trong mô hình nào. Vì vậy định nghĩa tiếp theo không phụ thuộc vào mô hình.

::: definition def:stbl-order-property (Tính chất thứ tự và công thức ổn định)
Công thức $\varphi(x, y)$ có **tính chất thứ tự** trong $T$ nếu với mỗi $n$, nó có một bậc thang độ dài $n$ trong một mô hình của $T$. Một công thức không có tính chất thứ tự là một **công thức ổn định**.
:::

Vậy một công thức là ổn định khi và chỉ khi các bậc thang của nó có một cận. Cận này có thể khác nhau với các công thức khác nhau. Các ví dụ của Mục 12.1 nói rằng đẳng thức, một quan hệ tương đương và mỗi phương trình đa thức trên một trường đều ổn định, còn $x < y$ trong $(\mathbb{Z}, <)$ có tính chất thứ tự.

::: example ex:stbl-random-graph-order (Đồ thị ngẫu nhiên không ổn định)
Cho $E(x, y)$ là quan hệ cạnh của đồ thị ngẫu nhiên. Chọn $n$ đỉnh khác nhau $b_1, \dots, b_n$. Theo tính chất mở rộng (@def:frai-extension-property), với mỗi $i$ có một đỉnh $a_i$ được nối với $b_{i+1}, \dots, b_n$ và không được nối với đỉnh nào trong số $b_1, \dots, b_i$. Đây là một bậc thang độ dài $n$. Vậy quan hệ cạnh có tính chất thứ tự. Không có công thức nào của đồ thị ngẫu nhiên định nghĩa một thứ tự tuyến tính trên một tập vô hạn các đỉnh, như Mục 12.8 chỉ ra. Cái tên “tính chất thứ tự” nói về bảng của công thức, chứ không nói về một thứ tự định nghĩa được.
:::

Nhờ tính compact, ta có thể đi từ các bậc thang hữu hạn tới các bậc thang vô hạn, dọc theo bất kỳ thứ tự nào ta muốn.

::: lemma lem:stbl-staircases (Các bậc thang vô hạn)
Giả sử $\varphi(x, y)$ có tính chất thứ tự trong $T$, và cho $\mathfrak{M} \models T$ cùng một thứ tự tuyến tính $(I, <)$. Khi đó có một mở rộng sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$ và các bộ $a_i, b_i$ trong $\mathfrak{N}$ với $i \in I$ sao cho với mọi $i, j \in I$
$$ \mathfrak{N} \models \varphi(a_i, b_j) \quad \text{khi và chỉ khi} \quad i < j . $$
Ta có thể chọn chúng sao cho dãy các bộ $a_i b_i$ không phân biệt được trên $\emptyset$. Ngược lại, nếu một mô hình nào đó có các bộ như vậy với $I = \mathbb{N}$, thì $\varphi$ có tính chất thứ tự.
:::

::: proof
Chiều ngược lại suy ra trực tiếp, vì $n$ cặp đầu tiên tạo thành một bậc thang độ dài $n$. Để chứng minh khẳng định thứ nhất, ta đi qua bốn bước của tính compact.

*Bước 1, các ký hiệu mới.* Lấy tên của các phần tử của $M$ và các hằng mới cho các thành phần của những bộ $c_i$ và $d_i$ với $i \in I$.

*Bước 2, các câu.* Cho $\Sigma$ gồm sơ đồ sơ cấp của $\mathfrak{M}$, các câu $\varphi(c_i, d_j)$ với $i < j$, và các câu $\neg \varphi(c_i, d_j)$ với $i \geq j$.

*Bước 3, một phần hữu hạn.* Một phần hữu hạn của $\Sigma$ chỉ dùng các hằng mới ứng với hữu hạn chỉ số, chẳng hạn $i_1 < \dots < i_n$.

*Bước 4, một mô hình của phần hữu hạn.* Công thức $\varphi$ có một bậc thang độ dài $n$ trong chính $\mathfrak{M}$, vì $T$ đầy đủ. Diễn giải $c_{i_k}$ và $d_{i_k}$ bằng các bộ thứ $k$ của bậc thang này, và diễn giải các hằng mới khác một cách tùy ý. Vậy phần hữu hạn ấy có một mô hình.

Theo tính compact, $\Sigma$ có một mô hình, và mô hình này là một mở rộng sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$, sai khác cách đặt tên (@prop:mstr-diagram).

Để có dãy không phân biệt được, trước hết lấy các bộ $a_n b_n$ ứng với thứ tự $\mathbb{N}$ trong một mở rộng sơ cấp $\mathfrak{N}$. Với mọi $n$, công thức $\neg \varphi(a_n, b_n)$ đúng, và với mọi $m < n$, các công thức $\varphi(a_m, b_n)$ và $\neg \varphi(a_n, b_m)$ đúng. Bây giờ áp dụng @thm:cpct-indiscernibles cho $\mathfrak{N}$, dãy $(a_n b_n)$ và thứ tự $I$. Chứng minh của định lý ấy cũng dùng được cho các bộ có cùng một độ dài cố định. Ta được một dãy không phân biệt được gồm các bộ $a'_i b'_i$ với $i \in I$, và đối với dãy này các điều trên cũng đúng với mọi $i$ và mọi $i < j$ trong $I$.
:::

Mệnh đề tiếp theo tập hợp các quy tắc cho các công thức ổn định. Với $\varphi(x, y)$, gọi $\varphi^*(y, x)$ là công thức *đối*. Đó vẫn là công thức ấy, nhưng bây giờ $y$ chỉ đối tượng và $x$ chỉ tham số.

::: proposition prop:stbl-boolean (Các quy tắc cho công thức ổn định)
Cho $\varphi(x, y)$ và $\psi(x, z)$ là các công thức.

1. Công thức $\varphi^*(y, x)$ có một bậc thang độ dài $n$ khi và chỉ khi $\varphi(x, y)$ có một bậc thang độ dài $n$. Vậy $\varphi^*$ ổn định khi và chỉ khi $\varphi$ ổn định.
2. Nếu $\neg \varphi$ có một bậc thang độ dài $n + 1$, thì $\varphi$ có một bậc thang độ dài $n$. Vậy $\neg \varphi$ ổn định khi và chỉ khi $\varphi$ ổn định.
3. Nếu $\varphi(x, y)$ và $\psi(x, z)$ ổn định, thì $\varphi(x, y) \vee \psi(x, z)$ và $\varphi(x, y) \wedge \psi(x, z)$ cũng ổn định, với đối tượng $x$ và tham số $(y, z)$.
:::

::: proof
1. Cho $a_1, \dots, a_n$ và $b_1, \dots, b_n$ là một bậc thang cho $\varphi$. Đọc cả hai hàng từ cuối lên đầu: đặt $c_i = b_{n+1-i}$ và $d_j = a_{n+1-j}$. Khi đó $\varphi^*(c_i, d_j)$ nói rằng $\varphi(a_{n+1-j}, b_{n+1-i})$. Điều này đúng khi và chỉ khi $n + 1 - j < n + 1 - i$, tức là khi và chỉ khi $i < j$. Công thức đối của $\varphi^*$ là $\varphi$, nên ta có chiều ngược lại.

2. Cho $a_1, \dots, a_{n+1}$ và $b_1, \dots, b_{n+1}$ là một bậc thang cho $\neg \varphi$. Vậy $\varphi(a_i, b_j)$ đúng khi và chỉ khi $j \leq i$. Với $i, j \leq n$, đặt $c_i = a_{n+1-i}$ và $d_j = b_{n+2-j}$. Khi đó $\varphi(c_i, d_j)$ đúng khi và chỉ khi $n + 2 - j \leq n + 1 - i$, tức là khi và chỉ khi $i < j$. Nếu $\neg \varphi$ có tính chất thứ tự, thì $\varphi$ cũng có tính chất ấy. Chiều ngược lại là cùng phát biểu này với $\neg \varphi$ thay cho $\varphi$.

3. Giả sử $\varphi(x, y) \vee \psi(x, z)$ có tính chất thứ tự. Theo @lem:stbl-staircases, có các bộ $a_i$ và $b_i c_i$ với $i \in \mathbb{N}$ sao cho $\varphi(a_i, b_j) \vee \psi(a_i, c_j)$ đúng khi và chỉ khi $i < j$. Tô đỏ tập $\{i, j\}$ với $i < j$ nếu $\varphi(a_i, b_j)$ đúng, và tô xanh tập ấy trong trường hợp còn lại. Nếu tập ấy có màu xanh, thì $\psi(a_i, c_j)$ đúng. Theo @thm:cpct-infinite-ramsey, có một tập vô hạn $H \subseteq \mathbb{N}$ mà mọi cặp của nó có cùng một màu. Giả sử đó là màu đỏ. Với $i, j \in H$ và $i \geq j$, công thức $\varphi(a_i, b_j) \vee \psi(a_i, c_j)$ sai, nên $\varphi(a_i, b_j)$ cũng sai. Vậy với $i, j \in H$, công thức $\varphi(a_i, b_j)$ đúng khi và chỉ khi $i < j$, và $\varphi$ có tính chất thứ tự. Nếu đó là màu xanh, thì tương tự $\psi$ có tính chất thứ tự. Cả hai trường hợp đều vô lý.

Công thức $\varphi \wedge \psi$ tương đương với $\neg (\neg \varphi \vee \neg \psi)$. Vậy nó ổn định theo phần 2 và theo trường hợp của “hoặc”.
:::

Cận trong phần 3 đến từ định lý Ramsey, nên nó có thể lớn hơn nhiều so với các cận cho $\varphi$ và $\psi$.

Ta luôn dùng hai phép biến đổi nhỏ. Thứ nhất, thêm các biến không xuất hiện: nếu $\varphi(x, y)$ ổn định, thì nó cũng ổn định với tham số $(y, z)$. Thứ hai, cố định một số tham số. Nếu $\varphi(x, (y, z))$ ổn định và $c$ là một bộ trong một mô hình $\mathfrak{M}$, thì $\varphi(x, y, c)$ cũng không có bậc thang dài trong $\mathfrak{M}$. Thật vậy, nếu $a_i, b_j$ là một bậc thang cho công thức này, thì $a_i, b_j c$ là một bậc thang cho $\varphi(x, (y, z))$.

::: definition def:stbl-stable-theory (Lý thuyết ổn định)
Lý thuyết đầy đủ $T$ là một **lý thuyết ổn định** nếu mỗi công thức $\varphi(x, y)$ ổn định trong $T$, với mọi cách tách các biến tự do của nó thành hai bộ $x$ và $y$.
:::

::: corollary cor:stbl-first-stable (Những lý thuyết ổn định đầu tiên)
Lý thuyết các tập vô hạn trong ngôn ngữ rỗng, lý thuyết các không gian vectơ vô hạn trên một trường $K$, và lý thuyết các trường đóng đại số có đặc số cho trước đều ổn định.
:::

::: proof
Các lý thuyết này đầy đủ và khử được lượng từ (@thm:qelm-examples, @thm:acfm-elimination, @cor:acfm-complete). Vậy mỗi công thức $\varphi(x, y)$ tương đương với một tổ hợp Boole của các công thức nguyên tử theo các biến của $x$ và $y$. Theo @prop:stbl-boolean, chỉ cần chỉ ra rằng mỗi công thức nguyên tử ổn định.

Với các tập vô hạn, một công thức nguyên tử là một phương trình giữa hai biến. Với các không gian vectơ, đó là một phương trình tuyến tính. Ta có thể gom các hạng tử, sao cho $g(x)$ là một tổ hợp của các thành phần của $x$ và $h(y)$ là một tổ hợp của các thành phần của $y$. Cả hai đều có dạng $g(x) = h(y)$, hoặc là một điều kiện chỉ về $x$ hay chỉ về $y$. Như trong @ex:stbl-first-staircases, một phương trình $g(x) = h(y)$ không có bậc thang nào độ dài $3$: từ $g(a_1) = h(b_2)$, $g(a_1) = h(b_3)$ và $g(a_2) = h(b_3)$ suy ra $g(a_2) = h(b_2)$. Một điều kiện chỉ về $x$ không có bậc thang nào độ dài $2$, vì $a_1$ sẽ phải thỏa mãn điều kiện ấy khi đi với $b_2$ và không thỏa mãn khi đi với $b_1$. Với $y$ cũng vậy, khi xét $a_1$, $a_2$ và bộ $b_2$. Với các trường, một công thức nguyên tử là một phương trình đa thức trên vành nguyên tố, và @prop:stbl-polynomial cho ta cận.
:::

Vậy không có công thức nào sắp thứ tự một tập vô hạn trong trường $\mathbb{C}$. Chứng minh cần phép khử lượng từ, như công thức có lượng từ trên $\mathbb{R}$ ở Mục 12.1 cho thấy.

Cách tách thành đối tượng và tham số là quan trọng.

::: example ex:stbl-splitting (Cùng một công thức với một cách tách khác)
Trong $(\mathbb{Z}, <)$, cho $\varphi$ là công thức $x < z$ và thêm một biến $y$ không xuất hiện. Với đối tượng $(x, z)$ và tham số $y$, công thức này ổn định, vì nó là một điều kiện chỉ về đối tượng. Với đối tượng $x$ và tham số $(z, y)$, nó có tính chất thứ tự. Vì lý do này, định nghĩa của một lý thuyết ổn định nói tới mọi cách tách.
:::

::: check chk:stbl-order-property

1. Cho $\varphi(x, y)$ đúng với mọi cặp. Các bậc thang của nó dài bao nhiêu, và các bậc thang của $\neg \varphi$ dài bao nhiêu?
2. Bậc thang dài nhất của $x = y$ trong một tập vô hạn có độ dài $2$. Phần 2 của @prop:stbl-boolean nói gì về $x \neq y$, và thực ra điều gì đúng?
3. Cho $\varphi(x, y)$ là một công thức, và cho $f$ là một hàm định nghĩa được trên các bộ $z$ nhận giá trị là các bộ $y$. Chỉ ra rằng $\varphi(x, f(z))$ ổn định nếu $\varphi(x, y)$ ổn định.
:::
