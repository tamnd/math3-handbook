---
title: "Lời giải"
source: content/F8-model-theory/12-stability-forking/solutions.md
source_hash: "a3f9ad1a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stbl-opening
1. Chúng có độ dài $1$, với $a_1 = b_1$. Trong một bậc thang độ dài $2$, các số không trên đường chéo nói rằng $a_1 = b_1$ và $a_2 = b_2$, và số không ở dưới đường chéo nói rằng $a_2 = b_1$. Vậy $a_1 = b_2$, nhưng số ở ô ứng với $a_1$ và $b_2$ phải là $1$.
2. Phương trình là $x_1 y_1 + x_2 y_2 + 1 \cdot (-1) = 0$, với các hàm $x_1$, $x_2$ và $1$ của $x$. Vậy $N = 3$, và cận là $3$.
3. Các đỉnh là $a_1, a_2, a_3$ và $b_1, b_2, b_3$. Các cạnh giữa hai hàng là $a_1 b_2$, $a_1 b_3$ và $a_2 b_3$, và không có cạnh nào khác giữa hai hàng. Các cạnh trong cùng một hàng không quan trọng.
:::

::: answer chk:stbl-order-property
1. Công thức $\varphi$ không có bậc thang nào độ dài $1$, vì số ở ô ứng với $a_1$ và $b_1$ phải là $0$. Công thức $\neg \varphi$ luôn sai. Nó có một bậc thang độ dài $1$, và không có bậc thang nào độ dài $2$, vì số ở ô ứng với $a_1$ và $b_2$ phải là $1$.
2. Công thức $x = y$ không có bậc thang nào độ dài $3$, nên theo phần 2, công thức $x \neq y$ không có bậc thang nào độ dài $4$. Thực ra nó không có bậc thang nào độ dài $2$, theo câu hỏi tự kiểm tra thứ nhất của Mục 12.1. Vậy việc độ dài thay đổi một đơn vị chỉ cho một cận.
3. Nếu $a_i, c_j$ là một bậc thang cho $\varphi(x, f(z))$, thì $a_i, f(c_j)$ là một bậc thang có cùng độ dài cho $\varphi(x, y)$. Vậy cận cho $\varphi(x, y)$ là một cận cho $\varphi(x, f(z))$.
:::

::: answer chk:stbl-local-rank
1. Có $5$ φ-kiểu, mỗi phần tử $b$ của $M$ ứng với một φ-kiểu. Tập mọi công thức $x \neq b$ không có nghiệm trong $M$, và nó hữu hạn, nên nó không phải là một φ-kiểu.
2. Có bốn φ-kiểu. Chúng nói rằng $x < 1$; hoặc $1 \leq x < 2$; hoặc $2 \leq x < 3$; hoặc $x \geq 3$. Mỗi φ-kiểu được viết bằng ba công thức $x < 1$, $x < 2$, $x < 3$ và các phủ định của chúng.
3. Không có công thức $x < b$ nào với $b \in \mathbb{Q}$ thuộc φ-kiểu này. Vậy $\delta(y)$ có thể là $y \neq y$. Điều kiện 5 của định lý đòi hỏi một định nghĩa của mỗi φ-kiểu trên mỗi tập. Với lát cắt tại $\sqrt{2}$ thì không có định nghĩa nào.
:::

::: answer chk:stbl-definable-types
1. Với kiểu của một phần tử $m \in M$, đó là $y = m$. Với kiểu của một phần tử mới, đó là $y \neq y$.
2. Với $A$ đếm được, cận là $\aleph_0^{\aleph_0} = 2^{\aleph_0}$. Với $\lvert A \rvert = 2^{\aleph_0}$, cận là $(2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$. Vậy trong cả hai trường hợp, số các kiểu nhiều nhất là $2^{\aleph_0}$.
3. Trên đường thẳng $x_1 = 0$, tích $x_1 x_2$ luôn bằng $0$. Vậy phần của $C$ thỏa mãn $x_1 x_2 = c$ là $C$ nếu $c = 0$ và là tập rỗng trong trường hợp còn lại. Định nghĩa là $z = 0$.
:::

::: answer chk:stbl-heirs
1. Định nghĩa $d_p(x = y)$ là $y \neq y$. Vậy kiểu thừa kế chứa $x \neq c$ với mọi $c \in M \cup \{b\}$. Theo phép khử lượng từ, các công thức này xác định nó. Mỗi công thức của nó suy ra từ hữu hạn công thức $x \neq c$. Tập vô hạn $M$ chứa một nghiệm của các công thức này, nên kiểu thừa kế là một kiểu đối thừa kế.
2. Đó là chỗ dùng @lem:stbl-harrington. Chứng minh của bổ đề này dựng một bậc thang, và chỉ tính ổn định của $\varphi$ mới cấm điều đó. Dạng của kiểu thừa kế chỉ cần $p$ định nghĩa được.
3. Cho $\varphi(x, y)$ là một $\mathcal{L}(M)$-công thức và $\varphi(x, b) \in q'$ với $b$ trong $B$. Đó cũng là một $\mathcal{L}(N)$-công thức, nên $\varphi(x, b') \in q$ với một $b'$ nào đó trong $N$. Vì $q$ là một kiểu thừa kế của $p$, có $b''$ trong $M$ với $\varphi(x, b'') \in p$. Ta cũng có $p \subseteq q \subseteq q'$.
:::

::: answer chk:stbl-forking
1. Lấy các vectơ $b_0 = b, b_1, b_2, \dots$ trong $\mathbb{U}$ độc lập tuyến tính modulo $A$. Chúng tồn tại, vì $\mathbb{U}$ thực hiện mỗi kiểu trên một tập nhỏ. Theo phép khử lượng từ, kiểu của một bộ trên $A$ được xác định bởi các phương trình tuyến tính trên $A$ mà nó thỏa mãn. Một bộ gồm các $b_i$ khác nhau chỉ thỏa mãn các phương trình có mọi hệ số bằng $0$. Vậy dãy này không phân biệt được trên $A$. Không có $x$ nào bằng hai phần tử của dãy.
2. Không. Cho $(b_i)$ không phân biệt được trên $\emptyset$. Trong số $b_0, b_1, b_2$ có hai phần tử thuộc cùng một lớp. Vậy $b_i \mathrel{E} b_j$ đúng với một cặp $i < j$ nào đó, và do đó đúng với mỗi cặp. Mọi $b_i$ thuộc cùng một lớp, và $b_0$ là một nghiệm chung.
3. Một dãy không phân biệt được trên $A$ thì không phân biệt được trên $A_0$, vì mỗi $\mathcal{L}(A_0)$-công thức là một $\mathcal{L}(A)$-công thức. Vậy chính dãy ấy cho thấy rằng $\varphi(x, b)$ chia trên $A_0$.
:::

::: answer chk:stbl-independence
1. Trước hết cho $a$ là một phần tử. Công thức $x = a$ thuộc $\operatorname{tp}(a / Ma)$. Kiểu này là một kiểu đối thừa kế, nên công thức có một nghiệm trong $M$. Vậy $a \in M$. Với một bộ, lập luận cũng như vậy.
2. Trường $k(a, b) = k(b, c)$ có bậc siêu việt $2$ trên $k$. Bậc của $k(a)$ là $2$ và bậc của $k(b)$ là $1$. Vì $2 \neq 2 + 1$, bộ $a$ không độc lập với $b$. Với $c$, các số là $2 = 1 + 1$, nên $c$ độc lập với $b$.
3. Các công thức $d_p \varphi$ và $d_q \varphi$ cho cùng kết quả trên các bộ trong $N$. Chúng tương đương trong $\mathbb{U}$ vì $\mathfrak{N}$ là một cấu trúc con sơ cấp. Ngoài ra, $a \mathrel{\perp\!\!\!\perp}_N B$ chỉ được định nghĩa với một mô hình $\mathfrak{N}$.
:::

::: answer chk:stbl-map
1. Nó ở trong vùng của các lý thuyết ω-ổn định, theo @ex:morr-stable-examples.
2. Họ này gồm các tập có một phần tử. Một tập $\{a\}$ bị phá vỡ hoàn toàn: $\{a\}$ cắt ra $\{a\}$, và $\{b\}$ với $b \neq a$ cắt ra tập rỗng. Một tập có hai phần tử không bị phá vỡ hoàn toàn, vì không có phần tử nào của họ chứa cả hai.
3. Nếu $\varphi(\mathfrak{M}, b_1) \subsetneq \dots \subsetneq \varphi(\mathfrak{M}, b_n)$, thì các phần bù thỏa mãn $\neg \varphi(\mathfrak{M}, b_n) \subsetneq \dots \subsetneq \neg \varphi(\mathfrak{M}, b_1)$. Vậy $b_n, \dots, b_1$ là một xích cho $\neg \varphi$.
:::

::: answer chk:stbl-graphs
1. Tập $U$ có $20$ đỉnh. Một đỉnh $v \in U$ có $9$ đỉnh kề trong $U$, và $11$ phần tử còn lại của $U$ không phải là đỉnh kề. Một đỉnh ở ngoài $U$ không có đỉnh kề nào trong $U$. Vậy $U$ là $\varepsilon$-tốt khi và chỉ khi $9 < 20 \varepsilon$, tức là với $\frac{9}{20} < \varepsilon < \frac{1}{2}$.
2. Số $\varepsilon \lvert A \rvert$ nhiều nhất là $1$, nên một trong hai số trong định nghĩa bằng $0$. Mỗi đỉnh hoặc được nối với mọi phần tử của $A$, hoặc không được nối với phần tử nào. Một phần tử của $A$ không được nối với chính nó, nên nó không được nối với phần tử nào của $A$. Vậy không có cạnh nào bên trong $A$.
3. Cây trong chứng minh có chiều cao đúng bằng $h$, và mỗi bước làm mất một thừa số $\varepsilon$. Vậy $h$ cho ta cỡ $\varepsilon^{h-1} \lvert A \rvert$. Một đồ thị hữu hạn không bao giờ có một cây vô hạn loại này, và điều ấy không cho ta con số nào.
:::

## Bài tập

::: solution exr:stbl-four-integers
Lấy $b_1, a_1, b_2, a_2, b_3, a_3, b_4, a_4 = 1, 2, 3, 4, 5, 6, 7, 8$. Khi đó $a_i = 2i < 2j - 1 = b_j$ khi và chỉ khi $i < j$.

Trong mỗi bậc thang, $a_i < b_i$ sai, nên $b_i \leq a_i$. Và $a_i < b_{i+1}$ đúng. Hai phát biểu này với mọi $i$ chính là dãy bất đẳng thức cần tìm.
:::

::: solution exr:stbl-divides
Đặt $a_i = 2^i$ và $b_j = 2^{j-1}$ với $i, j = 1, \dots, n$. Khi đó $a_i$ là ước của $b_j$ khi và chỉ khi $i \leq j - 1$, tức là khi và chỉ khi $i < j$. Đây là một bậc thang độ dài $n$ với mỗi $n$.
:::

::: solution exr:stbl-class-types
Nếu một φ-kiểu chứa $x \mathrel{E} b$ với $b \in A$, thì với $b' \in A$ nó chứa $x \mathrel{E} b'$ khi và chỉ khi $b' \mathrel{E} b$. Vậy có một φ-kiểu cho mỗi lớp có phần tử thuộc $A$. Còn một φ-kiểu nữa chứa $\neg \, x \mathrel{E} b$ với mọi $b \in A$. Hữu hạn công thức bất kỳ trong số này có một nghiệm chung, vì có vô hạn lớp. Vậy $\lvert S_\varphi(A) \rvert$ bằng số các lớp có phần tử thuộc $A$ cộng thêm một. Số này hữu hạn khi và chỉ khi chỉ có hữu hạn lớp có phần tử thuộc $A$, chẳng hạn khi $A$ là một lớp.
:::

::: solution exr:stbl-half-graph

| | $b_1$ | $b_2$ | $b_3$ |
|---|---|---|---|
| $a_1$ | $0$ | $1$ | $1$ |
| $a_2$ | $0$ | $0$ | $1$ |
| $a_3$ | $0$ | $0$ | $0$ |

Lấy các đường thẳng $b_1 \colon x_2 = 2$, $b_2 \colon x_2 = x_1$ và $b_3 \colon x_2 = 0$, và các điểm $a_1 = (0, 0)$, $a_2 = (1, 0)$ và $a_3 = (0, 1)$. Điểm $a_1$ nằm trên $b_2$ và $b_3$, điểm $a_2$ chỉ nằm trên $b_3$, và $a_3$ không nằm trên đường thẳng nào trong số này.
:::

::: solution exr:stbl-two-equations
Một bậc thang dùng hữu hạn phần tử. Thay chúng bằng các số hữu tỉ khác nhau. Công thức nói rằng
$$ (x_1 - y_1)(x_2 - y_2) = x_1 x_2 - y_2 x_1 - y_1 x_2 + y_1 y_2 = 0 . $$
Các hàm của $x$ là $x_1 x_2$, $x_1$, $x_2$ và $1$. Theo @prop:stbl-polynomial, một bậc thang có độ dài nhiều nhất là $4$. Độ dài này xuất hiện:

| | $b_1 = (8, 8)$ | $b_2 = (7, 1)$ | $b_3 = (1, 1)$ | $b_4 = (0, 0)$ |
|---|---|---|---|---|
| $a_1 = (0, 1)$ | $0$ | $1$ | $1$ | $1$ |
| $a_2 = (1, 0)$ | $0$ | $0$ | $1$ | $1$ |
| $a_3 = (0, 5)$ | $0$ | $0$ | $0$ | $1$ |
| $a_4 = (9, 9)$ | $0$ | $0$ | $0$ | $0$ |

Có sáu số xuất hiện: $0, 1, 5, 7, 8, 9$. Trong một tập vô hạn bất kỳ, lấy sáu phần tử khác nhau thay cho chúng.
:::

::: solution exr:stbl-parameters
1. Lấy đối tượng $x$ và tham số $(y, z)$, và giả sử $a_i$ và $(b_j, c_j)$ tạo thành một bậc thang độ dài $3$. Khi đó $a_1 = b_2$, $a_1 = b_3$ và $a_2 = b_3$, nên $a_2 = b_2$. Ta cũng có $b_2 < c_2$, vì số ở ô ứng với $a_1$ và $(b_2, c_2)$ là $1$. Vậy số ở ô ứng với $a_2$ và $(b_2, c_2)$ cũng là $1$, vô lý. Do đó $\varphi$ ổn định. Bây giờ lấy đối tượng $(x, y)$ và tham số $z$. Khi đó các bộ $(i, i)$ với $i = 1, \dots, n$ và các số $1, \dots, n$ tạo thành một bậc thang, vì $\varphi(i, i, j)$ nói rằng $i < j$.
2. Cho $\psi(x, (y, z))$ là $x < z$. Nó có tính chất thứ tự. Với một $c$ cố định, công thức $\psi(x, y, c)$ là điều kiện $x < c$ chỉ về đối tượng, nên nó không có bậc thang nào độ dài $2$. Các cận cho từng $c$ riêng lẻ không thấy được rằng $c$ có thể thay đổi.
:::

::: solution exr:stbl-omega-stable
Giả sử $\varphi(x, y)$ có tính chất thứ tự. Theo @lem:stbl-staircases, có các bộ $a_r, b_r$ với $r \in \mathbb{R}$ trong một mô hình nào đó của $T$, sao cho $\varphi(a_r, b_s)$ đúng khi và chỉ khi $r < s$. Cho $A$ là tập các thành phần của các $b_q$ với $q \in \mathbb{Q}$. Tập này đếm được. Với $r < s$, chọn $q \in \mathbb{Q}$ thỏa mãn $r < q < s$. Khi đó $\varphi(a_r, b_q)$ đúng và $\varphi(a_s, b_q)$ sai. Vậy các $a_r$ có $2^{\aleph_0}$ kiểu khác nhau trên $A$. Theo @lem:morr-stable-tuples, với $\kappa = \aleph_0$, lý thuyết $T$ không ω-ổn định.
:::

::: solution exr:stbl-dense-types
Theo @prop:mtyp-cuts, một kiểu trong $S_1(\mathbb{Q})$ là kiểu của một số hữu tỉ $q$, hoặc được cho bởi một lát cắt. Lát cắt có thể nằm ngay trên hoặc ngay dưới một số hữu tỉ $q$, trên mọi số hữu tỉ, dưới mọi số hữu tỉ, hoặc tại một số vô tỉ.

| Kiểu $p$ | $d_p(x < y)$ |
|---|---|
| $x = q$ | $q < y$ |
| $x$ ngay trên $q$ | $q < y$ |
| $x$ ngay dưới $q$ | $q < y \vee q = y$ |
| $x$ ở trên $\mathbb{Q}$ | $y \neq y$ |
| $x$ ở dưới $\mathbb{Q}$ | $y = y$ |

Với $x = q$, định nghĩa $d_p(x = y)$ là $y = q$, và trong các trường hợp khác là $y \neq y$. Bây giờ cho $\varphi(x, y_1, \dots, y_m)$ là một công thức bất kỳ. Theo @thm:dfn-dlo-qe, nó là một tổ hợp Boole của các công thức $x < y_i$, $x = y_i$ và các điều kiện về các $y_i$. Cùng tổ hợp ấy của các định nghĩa sẽ định nghĩa $p$ đối với $\varphi$, vì $p$ đầy đủ. Vậy mọi kiểu này đều định nghĩa được.

Cho $p$ là kiểu của một lát cắt tại một số vô tỉ $\alpha$. Một công thức $d_p(x < y)$ sẽ định nghĩa $\{b \in \mathbb{Q} : b > \alpha\}$. Theo phép khử lượng từ, một tập con định nghĩa được của $\mathbb{Q}$ là một hợp hữu hạn các điểm và các khoảng có đầu mút trong $\mathbb{Q} \cup \{-\infty, \infty\}$. Tập trên không có dạng này. Vậy $p$ không định nghĩa được.
:::

::: solution exr:stbl-each-order
Cho $\chi(x_1, \dots, x_n)$ là một $\mathcal{L}(A)$-công thức và $1 \leq k < n$. Cho $\chi'$ là công thức $\chi$ sau khi đổi chỗ $x_k$ và $x_{k+1}$.

*Khẳng định.* Nếu $\chi$ đúng với các phần tử của dãy theo thứ tự tăng, thì $\chi'$ cũng vậy. Giả sử không phải thế. Khi đó $\chi$ đúng với các phần tử theo thứ tự tăng, và sai nếu ta đổi chỗ các phần tử ở vị trí $k$ và $k + 1$. Cho $N \geq 1$. Thứ tự $I$ vô hạn, nên ta có thể chọn các chỉ số
$$ l_1 < \dots < l_{k-1} < m_1 < m_2 < \dots < m_{2N} < r_1 < \dots < r_{n-k-1} . $$
Cho $\psi(u, v)$ là $\chi$ với $c_{l_1}, \dots, c_{l_{k-1}}$ ở các vị trí đầu, $u$ và $v$ ở các vị trí $k$ và $k+1$, và $c_{r_1}, \dots, c_{r_{n-k-1}}$ ở các vị trí cuối. Với các chỉ số khác nhau $m, m'$ trong danh sách $m_1, \dots, m_{2N}$, công thức $\psi(c_m, c_{m'})$ đúng khi và chỉ khi $m < m'$. Đặt $a_i = c_{m_{2i}}$ và $b_j = c_{m_{2j-1}}$ với $i, j \leq N$. Khi đó $\psi(a_i, b_j)$ đúng khi và chỉ khi $2i < 2j - 1$, tức là khi và chỉ khi $i < j$. Đây là một bậc thang độ dài $N$ cho một công thức mà các biến khác của nó đã được thay bằng các tham số. Vậy $\chi$ với đối tượng $x_k$ và mọi biến khác là tham số có bậc thang với mọi độ dài. Điều này mâu thuẫn với tính ổn định của $T$.

Theo khẳng định cho $\chi$ và cho $\neg \chi$, các công thức $\chi$ và $\chi'$ có cùng chân trị với các phần tử theo thứ tự tăng. Mọi cách sắp thứ tự $n$ phần tử khác nhau đều có được từ thứ tự tăng bằng cách đổi chỗ các phần tử kề nhau. Vậy việc $\chi$ đúng hay sai không phụ thuộc vào thứ tự, và dãy không phân biệt được trên $A$ theo mỗi thứ tự.
:::

::: solution exr:stbl-interval
1. Cho $(b_i)$ là một dãy bất kỳ. Hữu hạn điều kiện $x < b_i$ có một nghiệm chung, vì không có phần tử nhỏ nhất. Mô hình $\mathbb{U}$ bão hòa, nên tất cả các điều kiện hợp lại có một nghiệm chung. Vậy $x < b$ không bao giờ chia.
2. Cho $e \in A$ với $c \leq e \leq b$, và cho $(c_i, b_i)$ không phân biệt được trên $A$ với $(c_0, b_0) = (c, b)$. Mọi cặp có cùng kiểu trên $A$. Nếu $c < e < b$, thì $c_i < e < b_i$ với mọi $i$, và $e$ là một nghiệm chung. Nếu $e = c$, thì $c_i = c$ với mọi $i$ và $c < b_i$. Trong hữu hạn $b_i$ có một phần tử nhỏ nhất, nên hữu hạn khoảng trong số này có một điểm chung. Do tính bão hòa, tất cả các khoảng có một điểm chung. Trường hợp $e = b$ cũng tương tự. Vậy công thức không chia trên $A$.

   Bây giờ giả sử không có phần tử nào của $A$ nằm giữa $c$ và $b$ hoặc bằng một trong hai phần tử này. Vậy mỗi $e \in A$ nhỏ hơn $c$ hoặc lớn hơn $b$. Do tính bão hòa, ta có thể chọn $c_0 = c < b_0 = b < c_1 < b_1 < c_2 < \cdots$, tất cả đều nhỏ hơn mỗi $e \in A$ có $e > b$. Theo @thm:dfn-dlo-qe, kiểu của một bộ trên $A$ chỉ phụ thuộc vào thứ tự các thành phần của nó và vào vị trí của chúng đối với $A$. Vậy dãy $(c_i, b_i)$ không phân biệt được trên $A$. Các khoảng này rời nhau, nên không có nghiệm chung, và công thức chia trên $A$.
:::

::: solution exr:stbl-vectors
Đặt $W = M + \langle b \rangle$, và cho $a'$ là một phần của bộ $a$ tạo thành một cơ sở của $M + \langle a \rangle$ modulo $M$. Với một bộ $\lambda$ trong $K$, ta viết $\lambda \cdot x$ cho tổ hợp $\sum \lambda_i x_i$. Đẳng thức $\dim(a / W) = \dim(a / M)$ nói rằng $a'$ độc lập modulo $W$.

Giả sử $a \mathrel{\perp\!\!\!\perp}_M b$, và giả sử thêm rằng $a'$ phụ thuộc modulo $W$. Khi đó $\lambda \cdot a' = m + \mu \cdot b$ với $\lambda \neq 0$ và $m \in M$. Công thức $\lambda \cdot x' = m + \mu \cdot b$ thuộc $\operatorname{tp}(a / Mb)$. Kiểu này là một kiểu đối thừa kế, nên có một nghiệm trong $M$. Vậy $m + \mu \cdot b \in M$, và $\lambda \cdot a' \in M$. Nhưng $a'$ độc lập modulo $M$, vô lý.

Ngược lại, giả sử $a'$ độc lập modulo $W$. Cho $e$ thực hiện kiểu thừa kế của $\operatorname{tp}(a / M)$ trên $Mb$, và cho $e'$ là phần của $e$ ứng với $a'$. Theo phần thứ nhất, $e'$ độc lập modulo $W$. Ta chỉ ra rằng $a$ và $e$ có cùng kiểu trên $W$. Theo phép khử lượng từ, chỉ cần so sánh các phương trình $\lambda \cdot x = w$ với $w \in W$. Mỗi thành phần của $a$ là một tổ hợp của $a'$ cộng với một phần tử của $M$. Điều này cũng đúng với $e$ và $e'$, với cùng các hệ số và cùng các phần tử của $M$, vì $a$ và $e$ có cùng kiểu trên $M$. Vậy với cả hai bộ, phương trình trở thành $\lambda' \cdot x' = w'$ với $w' \in W$. Nếu $\lambda' \neq 0$, nó sai với $a'$ và với $e'$. Nếu $\lambda' = 0$, nó là một điều kiện chỉ về $w'$. Vậy $\operatorname{tp}(a / Mb) = \operatorname{tp}(e / Mb)$ là kiểu thừa kế.
:::

::: solution exr:stbl-integers
1. Các điều sau đúng trong $\mathbb{Z}$, nên cũng đúng trong mỗi mô hình của $T'$. Nhóm không xoắn. Công thức $D_m(x)$ đúng khi và chỉ khi $m y = x$ với một $y$ nào đó. Với mỗi $m \geq 1$, mỗi phần tử có dạng $r \cdot 1 + m y$ với đúng một $r \in \{0, \dots, m - 1\}$. Ta viết $r$ thay cho $r \cdot 1$.

   Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các mô hình của $T'$ có một cấu trúc con chung $\mathfrak{A}$. Vậy $A$ là một nhóm con chứa $1$, và $D_m$ có cùng ý nghĩa trên $A$ trong cả hai mô hình. Cho $\varphi(x)$ là một phép hội các literal có tham số trong $A$ và có một nghiệm $d$ trong $\mathfrak{M}$. Các công thức nguyên tử là $k x = a$ và $D_m(k x + a)$ với $k \in \mathbb{Z}$ và $a \in A$. Nếu $k = 0$, chúng có cùng chân trị trong cả hai mô hình. Vậy có thể giả sử $k \neq 0$ trong tất cả các công thức này.

   *Trường hợp 1: công thức chứa một phương trình $k x = a$.* Khi đó $D_{\lvert k \rvert}(a)$ đúng trong $\mathfrak{M}$, nên cũng đúng trong $\mathfrak{N}$. Vậy có $e$ trong $\mathfrak{N}$ với $k e = a$. Nhóm không xoắn, nên với $l \in \mathbb{Z}$ và $a' \in A$
   $$ l d = a' \iff l a = k a', \qquad D_m(l d + a') \iff D_{\lvert k \rvert m}(l a + k a') . $$
   Điều này cũng đúng với $e$ trong $\mathfrak{N}$. Các vế phải nói về các phần tử của $A$. Vậy $e$ thỏa mãn cùng những literal như $d$.

   *Trường hợp 2: không có phương trình nào.* Cho $m_0$ là tích của mọi $m$ mà $D_m$ xuất hiện, và là $1$ nếu không có $m$ nào như vậy. Viết $d = r + m_0 y$ với một số nguyên $r$. Với mỗi $D_m$ trong $\varphi$ và mỗi $z$ trong $\mathfrak{N}$, cả $D_m(k d + a)$ trong $\mathfrak{M}$ lẫn $D_m(k (r + m_0 z) + a)$ trong $\mathfrak{N}$ đều tương đương với $D_m(k r + a)$. Vậy mọi phần tử $r + m_0 z$ thỏa mãn các literal này. Các literal còn lại có dạng $k x \neq a$, và mỗi literal loại nhiều nhất một phần tử. Có vô hạn phần tử $r + m_0 z$ trong $\mathfrak{N}$, nên một trong số đó là một nghiệm.

   Theo @thm:qelm-test, $T'$ khử được lượng từ.
2. Theo phần 1 và @prop:stbl-boolean, chỉ cần mỗi công thức nguyên tử theo các biến của $x$ và $y$ ổn định trong $T'$. Một phương trình có dạng $g(x) = h(y)$. Công thức $D_m(g(x) - h(y))$ nói rằng $g(x)$ và $h(y)$ có cùng số dư modulo $m$. Vậy cả hai loại công thức đều nói rằng một hàm của $x$ và một hàm của $y$ có cùng giá trị, và chúng không có bậc thang nào độ dài $3$, như trong chứng minh của @cor:stbl-first-stable. Vậy $T'$ ổn định. Một công thức trong ngôn ngữ chỉ có $+$ cũng là một $\mathcal{L}'$-công thức, và các bậc thang của nó trong $\mathbb{Z}$ vẫn như vậy. Do đó lý thuyết của $(\mathbb{Z}, +)$ ổn định.
3. Với một tập $P$ các số nguyên tố, xét các công thức “$p$ là ước của $x$” với các số nguyên tố $p \in P$ và “$p$ không là ước của $x$” với các số nguyên tố khác. Hữu hạn công thức bất kỳ trong số đó có một nghiệm chung trong $\mathbb{Z}$: tích của hữu hạn số $p \in P$ xuất hiện trong chúng. Vậy các công thức này tạo thành một tập con của một kiểu $q_P \in S_1(\emptyset)$, và các tập $P$ khác nhau cho các kiểu khác nhau. Có $2^{\aleph_0}$ tập các số nguyên tố. Trên một tập đếm được $A$ có một số đếm được các công thức, nên có nhiều nhất $2^{\aleph_0}$ kiểu. Mỗi kiểu trên $\emptyset$ có một mở rộng lên $A$. Vậy $\lvert S_1(A) \rvert = 2^{\aleph_0}$ với mỗi $A$ đếm được, và lý thuyết này không ω-ổn định.
:::

::: solution exr:stbl-half-lines
*Các nửa đường thẳng.* Tập $\{0\}$ bị phá vỡ hoàn toàn, nhờ $b = 1$ và $b = 0$. Với $a < a'$, không có nửa đường thẳng nào chứa $a'$ mà không chứa $a$. Vậy số chiều là $1$.

*Các khoảng.* Tập $\{1, 2\}$ bị phá vỡ hoàn toàn. Khoảng từ $0$ đến $3$ cắt ra cả hai điểm, và khoảng từ $3$ đến $4$ cắt ra tập rỗng. Khoảng từ $0$ đến $2$ và khoảng từ $1$ đến $3$, mỗi khoảng cắt ra một điểm. Với $a < a' < a''$, một khoảng chứa $a$ và $a''$ thì chứa $a'$. Vậy số chiều là $2$.

Các nửa đường thẳng có số chiều $1$ và có bậc thang với mọi độ dài. Vậy một số chiều VC hữu hạn không cho ta cận nào của các bậc thang.
:::

::: solution exr:stbl-saturated
1. Lực lượng $\kappa$ chính quy theo @thm:cof-successor-regular, và $\kappa > \aleph_0$. Vậy các giá trị của một hàm $f \colon \mathbb{N} \to \kappa$ bị chặn bởi một $\alpha < \kappa$ nào đó (@lem:cof-bounded). Với mỗi $\alpha < \kappa$, ta có $\lvert \alpha \rvert \leq 2^{\aleph_0}$, nên có nhiều nhất $(2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0} \leq \kappa$ hàm từ $\mathbb{N}$ tới $\alpha$. Vậy $\kappa^{\aleph_0} \leq \kappa \cdot \kappa = \kappa$ theo @thm:crd-union-bound.
2. Nếu $\mathfrak{M} \models T$ có cỡ $\kappa$, thì $\lvert S_1(M) \rvert \leq \kappa^{\aleph_0} = \kappa$, theo phần 3 của @thm:stbl-stable-theories. Ta định nghĩa một xích sơ cấp các mô hình $\mathfrak{M}_\alpha$ cỡ $\kappa$ với $\alpha < \kappa$. Cho $\mathfrak{M}_0$ là một mô hình bất kỳ cỡ $\kappa$ (@cor:mstr-each-size). Theo phần 2 của @prop:mtyp-realize, có một mở rộng sơ cấp $\mathfrak{M}_{\alpha+1}$ của $\mathfrak{M}_\alpha$ có cỡ $\kappa$ và thực hiện mọi kiểu trong $S_1(M_\alpha)$. Tại một số thứ tự giới hạn, lấy hợp (@thm:mstr-elementary-chain). Hợp này có cỡ $\kappa$, vì nó là hợp của nhiều nhất $\kappa$ tập cỡ $\kappa$. Cho $\mathfrak{M}$ là hợp của cả xích. Nó cũng có cỡ $\kappa$.

   Cho $A \subseteq M$ với $\lvert A \rvert < \kappa$, và cho $p \in S_1(A)$. Với mỗi phần tử của $A$, chọn một chỉ số $\alpha$ sao cho nó thuộc $M_\alpha$. Có ít hơn $\kappa$ chỉ số như vậy, nên chúng bị chặn bởi một $\beta < \kappa$ nào đó, và $A \subseteq M_\beta$. Một mở rộng sơ cấp nào đó của $\mathfrak{M}$ chứa một phần tử $e$ thực hiện $p$. Kiểu $\operatorname{tp}(e / M_\beta)$ được thực hiện trong $\mathfrak{M}_{\beta+1} \preccurlyeq \mathfrak{M}$ bởi một $e'$ nào đó. Khi đó $e'$ thực hiện $p$ trong $\mathfrak{M}$. Vậy $\mathfrak{M}$ bão hòa.
:::

::: solution exr:stbl-tree-height
1. Ta quy nạp theo $p + q$. Nếu $p = 1$, thì hoặc có một nút màu đỏ và nút ấy là một cây màu đỏ có chiều cao $1$, hoặc mọi nút đều màu xanh và cả cây có chiều cao $q$ đều màu xanh. Trường hợp $q = 1$ cũng tương tự. Giả sử $p, q \geq 2$ và gốc có màu đỏ. Hai nửa bên dưới gốc có chiều cao $p + q - 2 = (p - 1) + q - 1$. Nếu một trong hai nửa có một cây con màu xanh có chiều cao $q$, thì chứng minh xong. Trong trường hợp còn lại, cả hai nửa đều có một cây con màu đỏ có chiều cao $p - 1$, và hai cây con này cùng với gốc tạo thành một cây con màu đỏ có chiều cao $p$. Nếu gốc có màu xanh, hãy đổi vai trò của hai màu.
2. Một cây con của một φ-cây, theo nghĩa của phần 1, là một φ-cây. Thật vậy, mỗi đường đi của cây con là một phần của một đường đi trong cây lớn, và một nghiệm ứng với đường đi lớn cũng là một nghiệm ứng với đường đi nhỏ. Cố định một φ-cây với một nghiệm ứng với mỗi đường đi. Ta chỉ ra rằng một cây có chiều cao $h_n = 2^n - 1$ cho ta một bậc thang độ dài $n$ mà các $a_i$ nằm trong số các nghiệm và các $b_i$ nằm trong số các nút.

   Với $n = 1$, cây có một nút $b$. Cho $a$ là nghiệm ứng với câu trả lời “không”. Khi đó $\varphi(a, b)$ sai, và đây là một bậc thang độ dài $1$.

   Giả sử khẳng định đúng với $n$, và lấy một φ-cây có chiều cao $h_{n+1} = 2 h_n + 1$ với gốc $b$. Cho $R$ là nửa cây ứng với câu trả lời “không”. Chiều cao của nó là $2 h_n = h_n + (h_n + 1) - 1$. Cho $a$ là nghiệm ứng với một đường đi qua $R$. Tô đỏ một nút $b_s$ trong $R$ nếu $\varphi(a, b_s)$ đúng, và tô xanh nút ấy trong trường hợp còn lại. Theo phần 1, có hai trường hợp.

   *Có một cây con màu đỏ có chiều cao $h_n$.* Nó cho ta một bậc thang $a_1, \dots, a_n$ và $b_1, \dots, b_n$. Đặt thêm $a$ và $b$ ở đầu. Khi đó $\varphi(a, b_j)$ đúng với mọi $j$, vì các $b_j$ có màu đỏ. Và $\varphi(a, b)$ cùng các $\varphi(a_i, b)$ đều sai, vì mọi nghiệm này ứng với các đường đi qua $R$. Đây là một bậc thang độ dài $n + 1$.

   *Có một cây con màu xanh có chiều cao $h_n + 1$.* Cho $b'$ là gốc của nó. Xét nửa của cây con này ứng với câu trả lời “có” cho câu hỏi $b'$. Nửa này có chiều cao $h_n$ và cho ta một bậc thang $a_1, \dots, a_n$ và $b_1, \dots, b_n$. Đặt thêm $a$ và $b'$ ở cuối. Khi đó $\varphi(a_i, b')$ đúng với mọi $i$. Và các $\varphi(a, b_j)$ cùng $\varphi(a, b')$ đều sai, vì các nút này có màu xanh. Đây lại là một bậc thang độ dài $n + 1$.
:::

::: solution exr:stbl-ordered-tuples
Với mỗi $n$, chọn $c_1, \dots, c_n$ trong $X$ tăng theo thứ tự đã cho. Đặt $a_i = c_i$ và $b_j = (c_j, e)$. Khi đó $\rho(a_i, b_j)$ đúng khi và chỉ khi $i < j$. Vậy $\rho$ với đối tượng $x$ và tham số $(x', z)$, trong đó $z$ là chỗ của $e$, có tính chất thứ tự, và $T$ không ổn định.

Ngược lại, giả sử $\varphi(x, y)$ có tính chất thứ tự. Theo @lem:stbl-staircases, có các bộ $a_i, b_i$ với $i \in \mathbb{N}$ trong một mô hình nào đó, sao cho $\varphi(a_i, b_j)$ đúng khi và chỉ khi $i < j$. Đặt $c_i = (a_i, b_i)$, và cho $\rho((x, y), (x', y'))$ là công thức $\varphi(x, y')$. Khi đó $\rho(c_i, c_j)$ đúng khi và chỉ khi $i < j$. Các $c_i$ khác nhau, vì với $i < j$, công thức $\rho(c_i, c_j)$ đúng và $\rho(c_i, c_i)$ sai. Vậy $\rho$ định nghĩa một thứ tự tuyến tính nghiêm ngặt trên tập vô hạn gồm các $c_i$.
:::

::: solution exr:stbl-dividing-line
1. Dãy ấy tồn tại theo @lem:stbl-staircases. Công thức $\varphi$ không có tính chất độc lập. Vậy có một $n$ sao cho không có $n$ bộ nào trong một mô hình mà với mỗi $S \subseteq \{1, \dots, n\}$, công thức tương ứng với $\Psi_S$ đều có nghiệm. Nói riêng, các bộ $a_1, \dots, a_n$ không có tính chất ấy, nên $\Psi_S$ không có nghiệm với một $S$ nào đó. Nếu $S = \{1, \dots, m\}$, thì $b_q$ với $q = m + \frac{1}{2}$ là một nghiệm, vì $\varphi(a_i, b_q)$ đúng khi và chỉ khi $i < m + \frac{1}{2}$.
2. Bắt đầu với một tập $S_0$ mà $\Psi_{S_0}$ không có nghiệm. Chừng nào tập hiện tại chưa có dạng $\{1, \dots, m\}$, có một $r$ không thuộc nó mà $r + 1$ thuộc nó. Thay $r + 1$ bằng $r$. Tổng các phần tử giảm đi một, nên quá trình này kết thúc, và kết thúc với một tập $\{1, \dots, m\}$ mà công thức của nó có một nghiệm. Vậy ở một bước nào đó, sau một tập $S$ không có nghiệm là một tập $S'$ có nghiệm.
3. Theo phần 2, công thức $\theta(y) \wedge \neg \varphi(a_r, y) \wedge \varphi(a_{r+1}, y)$ không có nghiệm, và $\theta(y) \wedge \varphi(a_r, y) \wedge \neg \varphi(a_{r+1}, y)$ có một nghiệm. Các tham số trong $\theta$ là các $a_i$ với $i \leq n$ và $i \neq r, r + 1$. Cho $r \leq s < t \leq r + 1$. Các chỉ số $1, \dots, r - 1, s, t, r + 2, \dots, n$ tăng dần. Dãy không phân biệt được, nên cả hai phát biểu vẫn đúng với $a_s$ và $a_t$ thay cho $a_r$ và $a_{r+1}$. Phát biểu thứ nhất nói rằng $D_t \subseteq D_s$. Phát biểu thứ hai nói rằng có một phần tử của $D_s$ không thuộc $D_t$.
4. Viết $\theta(y)$ dưới dạng $\theta(y, w)$ với các biến $w$ thay cho các bộ $a_i$ trong nó. Cho $\chi(y, (z, w))$ là $\theta(y, w) \wedge \varphi(z, y)$, với đối tượng $y$ và tham số $(z, w)$. Với mỗi $N$, chọn các số hữu tỉ $s_1 > s_2 > \dots > s_N$ giữa $r$ và $r + 1$. Khi đó $D_{s_1} \subsetneq D_{s_2} \subsetneq \dots \subsetneq D_{s_N}$ là một xích các tập mà $\chi$ định nghĩa. Vậy $\chi$ có tính chất thứ tự chặt.

Nếu $T$ không ổn định, thì một công thức $\varphi$ nào đó có tính chất thứ tự. Hoặc nó có tính chất độc lập, hoặc $T$ có tính chất thứ tự chặt theo các bước này. Chiều kia của @thm:stbl-dividing-line là @lem:stbl-two-reasons.
:::

::: solution exr:stbl-lean
Chứng minh đã được kiểm tra bằng Lean và Mathlib trên máy thử nghiệm của ta. Các phát biểu không cần các tập hữu hạn.

```lean
import Mathlib.Data.Fin.Rev

namespace F8

def Staircase {α β : Type*} (r : α → β → Prop) (n : ℕ) : Prop :=
  ∃ (a : Fin n → α) (b : Fin n → β), ∀ i j, r (a i) (b j) ↔ i < j

theorem Staircase.opposite {α β : Type*} {r : α → β → Prop} {n : ℕ}
    (h : Staircase r n) : Staircase (fun y x => r x y) n := by
  obtain ⟨a, b, h⟩ := h
  exact ⟨fun i => b i.rev, fun j => a j.rev, fun i j =>
    (h j.rev i.rev).trans Fin.rev_lt_rev⟩

theorem Staircase.of_not {α β : Type*} {r : α → β → Prop} {n : ℕ}
    (h : Staircase (fun x y => ¬ r x y) (n + 1)) : Staircase r n := by
  obtain ⟨a, b, h⟩ := h
  refine ⟨fun i => a i.rev.castSucc, fun j => b j.rev.succ, fun i j => ?_⟩
  have h₁ := h i.rev.castSucc j.rev.succ
  have h₂ : i.rev.castSucc < j.rev.succ ↔ ¬ i < j := by
    simp only [Fin.lt_def, Fin.val_castSucc, Fin.val_succ, Fin.val_rev]
    omega
  exact not_iff_not.mp (h₁.trans h₂)

end F8
```

Bậc thang cho quan hệ đối đọc cả hai hàng từ cuối lên đầu. Trong định lý thứ hai, `castSucc` bỏ $a_i$ cuối cùng và `succ` bỏ $b_j$ đầu tiên.
:::
