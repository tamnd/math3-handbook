---
title: Lời giải
source: content/F2-logic/09-definability-theories/solutions.md
source_hash: "5b104158"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dfn-definable
1. Công thức $\exists y \, (y < x \wedge \forall z \, (z < x \to z = y))$ nói rằng có đúng một phần tử nằm dưới $x$. Nó định nghĩa $\{1\}$.
2. Tập $\{0\}$ được định nghĩa bởi $x + x = x$. Tập $\{1\}$ không định nghĩa được không cần tham số: tự đẳng cấu $x \mapsto -x$ biến $1$ thành $-1$, nên theo @thm:dfn-automorphism, một tập định nghĩa được chứa $1$ thì chứa $-1$.
3. Ngôn ngữ đếm được, nên có đếm được công thức (@lem:henk-formulas-countable). Mỗi phần tử định nghĩa được $a$ được định nghĩa bởi một công thức $\varphi(x)$ nào đó, và theo cách này một công thức định nghĩa nhiều nhất một phần tử. Vậy có nhiều nhất đếm được phần tử định nghĩa được, và tập không đếm được $A$ có một phần tử không định nghĩa được.
:::

::: answer chk:dfn-theories
1. Không. Câu $\forall x \, (x = x)$ đúng trong mỗi cấu trúc, nên $\emptyset \models \forall x \, (x = x)$, nhưng nó không nằm trong $\emptyset$. Tập $\operatorname{Cn}(\emptyset)$ là tập các câu của $\mathcal{L}$ đúng trong mọi $\mathcal{L}$-cấu trúc.
2. $\operatorname{Th}(\mathbb{Z}, <)$ đầy đủ theo @prop:dfn-th-complete. Lý thuyết của các thứ tự tuyến tính thì không: nó không quyết định được $\exists x \, \forall y \, (x = y \vee x < y)$ lẫn phủ định của câu đó.
3. $\operatorname{Cn}(T) \subseteq \operatorname{Cn}(T')$ vì $T \subseteq T'$. Giả sử $T' \models \sigma$. Nếu $T \not\models \sigma$, thì $T \models \neg \sigma$ do tính đầy đủ, nên $T' \models \neg \sigma$ và $T'$ không có mô hình. Vậy $T \models \sigma$.
:::

::: answer chk:dfn-categoricity
1. Không có gì nằm giữa $0$ và $1$. Tiên đề trù mật $\forall x \, \forall y \, (x < y \to \exists z \, (x < z \wedge z < y))$ không thỏa.
2. Có, theo @thm:dfn-cantor. Cả hai đều là mô hình đếm được của $\mathrm{DLO}$.
3. Một cấu trúc là một tập không rỗng, và mọi song ánh giữa hai tập là một đẳng cấu. Vậy hai mô hình có cùng cỡ vô hạn thì đẳng cấu với nhau. Câu $\forall x \, \forall y \, (x = y)$ đúng trong một tập có một phần tử và sai trong một tập có hai phần tử, nên $T$ không quyết định được câu đó lẫn phủ định của nó. Giả thiết không thỏa là $T$ không có mô hình hữu hạn.
:::

::: answer chk:dfn-ef-games
1. Hạng là $1 + \max(1, 2) = 3$.
2. Spoiler thắng. Ở vòng $1$ anh ta chọn điểm giữa $2$ của $L_3$. Nếu Duplicator đáp $1$ trong $L_2$, Spoiler chọn $1$ trong $L_3$, nằm dưới $2$, và $L_2$ không có gì dưới $1$. Nếu Duplicator đáp $2$, Spoiler chọn $3$ trong $L_3$, và $L_2$ không có gì trên $2$.
3. Sau một vòng, ánh xạ $\{(a, b)\}$ có một điểm. Các điều kiện $a = a$, $b = b$ đều thỏa, còn $a < a$ và $b < b$ đều sai, nên nó là một đẳng cấu bộ phận.
:::

::: answer chk:dfn-qe
1. Một mô hình của $\mathrm{DLO}$ không có phần tử nhỏ nhất, và dưới số nhỏ hơn trong hai số $x$ và $z$ có một phần tử. Vậy công thức tương đương với $\neg \bot$. Thuật toán cho cùng kết quả: $y$ không có cận trên nào, nên không còn điều kiện nào.
2. Không. Công thức sai tại $(0, 1)$ và đúng tại $(0, 2)$. Một công thức nguyên tử theo $x, y$ là một trong các công thức $x < y$, $y < x$, $x = y$, $x < x$, $y < y$, $x = x$, $y = y$, và mỗi công thức có cùng giá trị chân lý tại $(0, 1)$ và tại $(0, 2)$. Vậy mỗi công thức không có lượng từ cũng thế.
3. Các số chẵn được định nghĩa bởi $\exists y \, (y + y = x)$. Tập các lũy thừa của $2$ không tuần hoàn từ bất kỳ điểm nào trở đi, vì khoảng cách giữa $2^k$ và $2^{k + 1}$ tăng dần. Theo @prop:dfn-presburger-periodic, nó không định nghĩa được.
:::

::: answer chk:dfn-interpretations
1. Các cặp $(a, b)$ với $a - b = -2$, tức là $(0, 2), (1, 3), (2, 4)$, và cứ thế tiếp tục.
2. Mỗi số phức là $a + i b$ với đúng một cặp $(a, b)$ các số thực, nên ánh xạ $h$ là đơn ánh trên $\mathbb{R}^2$.
3. Với $\delta$ là $x_1 = x_1$ và công thức cho thứ tự lấy từ @ex:dfn-z-in-n, bản dịch là
$$
\forall y_1 \, \forall y_2 \, \big( y_1 = y_1 \to \exists z_1 \, \exists z_2 \, ( z_1 = z_1 \wedge \exists w \, (\neg (w = w + w) \wedge y_1 + z_2 + w = y_2 + z_1) ) \big) .
$$
:::

::: answer chk:dfn-ax-grothendieck
1. Nếu $a < b$ thì $a^3 < b^3$, nên ánh xạ là đơn ánh. Giả sử $(p / q)^3 = 2$ với $p, q$ là các số nguyên không có ước nguyên tố chung. Khi đó $p^3 = 2 q^3$, nên $p$ chẵn, $8$ chia hết $2 q^3$, và $q$ chẵn, mâu thuẫn. Vậy $2$ không nằm trong ảnh. Trường $\mathbb{Q}$ không đóng đại số, nên nó không là mô hình của $\mathrm{ACF}_0$, và bước đi từ $\mathrm{ACF}_0$ tới một trường không thực hiện được.
2. Các đơn thức có bậc nhiều nhất $2$ theo một biến là $1, x, x^2$, nên
$$
\forall c_1 \, \forall c_2 \, \forall c_3 \, \big( \forall x \, \forall y \, (c_1 + c_2 x + c_3 x x = c_1 + c_2 y + c_3 y y \to x = y) \to \forall z \, \exists x \, (c_1 + c_2 x + c_3 x x = z) \big) .
$$
3. Trong chứng minh của @lem:dfn-lefschetz, ở bước từ (2) sang (3), thông qua @cor:lsk-compactness-consequence. Bước từ (4) sang (2) lại dùng nó qua bước từ (2) sang (3).
:::

## Bài tập

::: solution exr:dfn-small-definable
1. Phần tử $0$ được định nghĩa bởi $\forall y \, \neg (y < x)$, và mỗi phần tử được định nghĩa bởi $\delta_k$ của @ex:dfn-n-order. Một tập $\{a_1, \dots, a_r\}$ được định nghĩa bởi $\delta_{a_1}(x) \vee \dots \vee \delta_{a_r}(x)$, và $\emptyset$ bởi $\neg (x = x)$.
2. Phép quay $i \mapsto i + 1$ theo modulo $4$ là một tự đẳng cấu của $C_4$. Theo @thm:dfn-automorphism, một tập định nghĩa được $X$ được biến lên chính nó. Nếu $X$ chứa một đỉnh, nó chứa cả bốn đỉnh.
3. Các tự đẳng cấu giữ cố định $0$ là ánh xạ đồng nhất và ánh xạ đổi chỗ $1$ và $3$. Vậy một tập định nghĩa được với tham số $0$ là hợp của một số tập trong các tập $\{0\}$, $\{2\}$ và $\{1, 3\}$. Mỗi hợp như thế đều định nghĩa được: $\{0\}$ bởi $x = c$, $\{1, 3\}$ bởi $E(x, c)$, $\{2\}$ bởi $\neg (x = c) \wedge \neg E(x, c)$, và các hợp bởi các tuyển. Vậy có $8$ tập như thế.
:::

::: solution exr:dfn-which-complete
1. Đầy đủ, theo @prop:dfn-th-complete.
2. Không đầy đủ: có phần tử nhỏ nhất trong $(\mathbb{N}, <)$ nhưng không có trong $(\mathbb{Z}, <)$.
3. Đầy đủ: các mô hình của nó là các tập có một phần tử, hai tập bất kỳ như thế đẳng cấu với nhau, nên chúng tương đương sơ cấp, và áp dụng được @prop:dfn-complete-iff-equivalent.
4. Không đầy đủ, theo @chk:dfn-categoricity.
5. Đầy đủ, theo @prop:dfn-acf-complete.
6. Không đầy đủ: $\exists x \, (x \cdot x = 1 + 1)$ đúng trong $\mathbb{R}$ và sai trong $\mathbb{Q}$.
:::

::: solution exr:dfn-two-rounds
1. Ở vòng $1$, Duplicator đáp một điểm bất kỳ. Ở vòng $2$, nếu Spoiler chọn điểm đã chọn trước đó, Duplicator đáp điểm ghép với nó. Nếu Spoiler chọn một điểm dưới nó, Duplicator đáp một điểm bất kỳ dưới điểm ghép, và với phía trên cũng vậy. Cả hai thứ tự đều không có điểm đầu mút, nên câu trả lời tồn tại, và hai cặp tạo thành một đẳng cấu bộ phận.
2. Spoiler chọn $0$ rồi $1$ trong $\mathbb{Z}$. Duplicator phải đáp bằng các số hữu tỉ $q < q'$, nếu không cô ấy đã thua. Ở vòng $3$, Spoiler chọn $(q + q') / 2$ trong $\mathbb{Q}$. Duplicator cần một số nguyên nằm ngặt giữa $0$ và $1$, và không có số nào như thế.
3. Câu trù mật $\forall x \, \forall y \, (x < y \to \exists z \, (x < z \wedge z < y))$ có hạng $3$. Nó đúng trong $\mathbb{Q}$ và sai trong $\mathbb{Z}$. Hai nước đi đầu của Spoiler là các giá trị của $x$ và $y$ làm câu sai trong $\mathbb{Z}$, và nước đi thứ ba của anh ta là một giá trị của $z$ trong $\mathbb{Q}$ không có điểm ghép.
:::

::: solution exr:dfn-real-order
$\{0\}$ được định nghĩa bởi $x + x = x$, và $\{1\}$ bởi $x \cdot x = x \wedge \neg (x + x = x)$. Vì một số thực $\geq 0$ khi và chỉ khi nó là một bình phương, $a \leq b$ đúng khi và chỉ khi $\exists z \, (b = a + z \cdot z)$ đúng tại $(a, b)$. Theo @thm:dfn-automorphism với $n = 2$, một tự đẳng cấu $\pi$ thỏa $a \leq b$ khi và chỉ khi $\pi(a) \leq \pi(b)$.
:::

::: solution exr:dfn-evens-z
Ánh xạ $x \mapsto x + 1$ là một tự đẳng cấu của $(\mathbb{Z}, <)$. Nó biến các số chẵn lên các số lẻ, nên theo @thm:dfn-automorphism, tập các số chẵn không định nghĩa được không cần tham số. Trong $(\mathbb{Z}, +)$, công thức $\exists y \, (y + y = x)$ định nghĩa tập đó. Các tự đẳng cấu $x \mapsto x + c$ cho thấy $\emptyset$ và $\mathbb{Z}$ là các tập con duy nhất của $\mathbb{Z}$ định nghĩa được trong $(\mathbb{Z}, <)$ không cần tham số.
:::

::: solution exr:dfn-infinite-sets
Một mô hình của $T$ là một tập vô hạn. Hai tập cùng cỡ thì có song ánh giữa chúng, và trong ngôn ngữ rỗng một song ánh là một đẳng cấu. Vậy $T$ phạm trù ở mỗi cỡ vô hạn. Nó có một mô hình là $\mathbb{N}$, và không có mô hình hữu hạn. Ngôn ngữ đếm được, nên $T$ đầy đủ theo @thm:dfn-vaught. Theo @prop:dfn-complete-iff-equivalent, $\operatorname{Th}(\mathbb{N}) = \operatorname{Cn}(T) = T$.
:::

::: solution exr:dfn-z-plus-z
Gọi $d(u, v)$ là khoảng cách trong $\mathbb{Z}$, và trong $\mathbb{Z} + \mathbb{Z}$ gọi $d(u, v)$ là khoảng cách khi $u$ và $v$ nằm trong cùng một bản sao và là $\infty$ trong trường hợp còn lại. Sau vòng $i$, Duplicator giữ tính chất trong chứng minh của @prop:dfn-linear-orders-rank: các điểm đã chọn có cùng thứ tự như các điểm ghép với chúng, và các khoảng cách bằng nhau hoặc cùng ít nhất $2^{n - i}$. Không cần điểm canh nào. Nếu Spoiler chọn $x$ giữa hai điểm đã chọn gần nhất $u < v$, Duplicator đáp như trong chứng minh đó. Nếu $x$ nằm dưới mọi điểm đã chọn, cô ấy đáp ở cùng khoảng cách phía dưới điểm ghép nhỏ nhất nếu $x$ cách điểm đã chọn nhỏ nhất ít hơn $e = 2^{n - i - 1}$, và ở khoảng cách $e$ phía dưới nó trong trường hợp còn lại. Cả hai thứ tự đều không có điểm đầu mút, nên các điểm này tồn tại. Trong $\mathbb{Z} + \mathbb{Z}$, khoảng cách giữa hai bản sao là $\infty$, lớn hơn hoặc bằng mỗi cận, nên việc xét các trường hợp vẫn đi qua được. Sau vòng $n$, các điểm đã chọn tạo thành một đẳng cấu bộ phận. Theo @thm:dfn-ef, $(\mathbb{Z}, <) \equiv_n \mathbb{Z} + \mathbb{Z}$ với mỗi $n$, và mỗi câu có một hạng $n$ nào đó. Vậy $(\mathbb{Z}, <) \equiv \mathbb{Z} + \mathbb{Z}$.
:::

::: solution exr:dfn-finite-structure
Cho $A = \{a_1, \dots, a_m\}$ với các $a_i$ khác nhau. Gọi $\Delta(x_1, \dots, x_m)$ là hội của các công thức sau đây đúng trong $\mathfrak{A}$ tại $a_1, \dots, a_m$. Đó là $R(x_{i_1}, \dots, x_{i_r})$ hoặc phủ định của nó với mỗi ký hiệu quan hệ $R$; $f(x_{i_1}, \dots, x_{i_r}) = x_j$ với mỗi ký hiệu hàm $f$; và $c = x_j$ với mỗi hằng $c$. Vì $\mathcal{L}$ và $m$ hữu hạn, có hữu hạn công thức như thế. Đặt
$$
\sigma = \exists x_1 \cdots \exists x_m \, \Big( \textstyle\bigwedge_{i < j} \neg (x_i = x_j) \wedge \forall y \, \textstyle\bigvee_{i} y = x_i \wedge \Delta \Big) .
$$
$\mathfrak{A} \models \sigma$ với $x_i = a_i$. Nếu $\mathfrak{B} \models \sigma$ với các phần tử chứng kiến $b_1, \dots, b_m$, thì $a_i \mapsto b_i$ là một song ánh, và $\Delta$ nói rằng nó giữ các quan hệ, các hàm và các hằng. Vậy $\mathfrak{B} \cong \mathfrak{A}$. Mỗi mô hình của $\operatorname{Th}(\mathfrak{A})$ thỏa $\sigma$, nên nó đẳng cấu với $\mathfrak{A}$. Nếu $\mathfrak{B} \equiv \mathfrak{A}$ là hữu hạn, thì $\mathfrak{B} \models \sigma$ và $\mathfrak{B} \cong \mathfrak{A}$.
:::

::: solution exr:dfn-z-not-categorical
Theo @exr:dfn-z-plus-z, $\mathbb{Z} + \mathbb{Z}$ là một mô hình của $\operatorname{Th}(\mathbb{Z}, <)$, và nó đếm được. Trong $\mathbb{Z}$, giữa hai phần tử bất kỳ chỉ có hữu hạn phần tử. Trong $\mathbb{Z} + \mathbb{Z}$, giữa $(0, 0)$ và $(1, 0)$ có vô hạn phần tử. Một đẳng cấu giữ tính chất này, nên hai thứ tự không đẳng cấu với nhau. Không có mâu thuẫn nào: @thm:dfn-vaught nói rằng tính phạm trù cho tính đầy đủ, chứ không nói điều ngược lại.
:::

::: solution exr:dfn-compute
Chương trình in ra bảng số vòng lớn nhất mà Duplicator thắng, với $4$ trên đường chéo. Ngoài đường chéo, ô bằng $1$ khi $\min(m, k) \leq 2$, bằng $2$ khi $3 \leq \min(m, k) \leq 6$, và bằng $3$ khi $\min(m, k) \geq 7$. Vậy với $m \neq k$, ô là $n$ lớn nhất sao cho $\min(m, k) \geq 2^n - 1$, tức là $\lfloor \log_2 (\min(m, k) + 1) \rfloor$. Cận trên là @exr:dfn-linear-orders-sharp, và cận dưới là @prop:dfn-linear-orders-rank. Trên đường đi có $4$ đỉnh và $C_4$, Duplicator thắng $2$ vòng: trong cả hai đồ thị, mỗi đỉnh có một đỉnh kề và một đỉnh khác không kề với nó. Spoiler thắng $3$ vòng nhờ một đầu mút của đường đi, đỉnh chỉ có một đỉnh kề, và câu $\exists x \, \exists y \, (E(x, y) \wedge \forall z \, (E(x, z) \to z = y))$ có hạng $3$ cho thấy điều này. Các phép thử của examples/F2/efgame kiểm tra cả hai kết quả.
:::

::: solution exr:dfn-embed-q
Liệt kê $A$ thành $a_0, a_1, a_2, \dots$. Định nghĩa $h(a_k)$ bằng đệ quy theo $k$. Ánh xạ $\{(a_i, h(a_i)) : i < k\}$ giữ thứ tự. $\mathbb{Q}$ trù mật và không có điểm đầu mút, nên có một số hữu tỉ $q$ có cùng vị trí đối với $h(a_0), \dots, h(a_{k - 1})$ như $a_k$ đối với $a_0, \dots, a_{k - 1}$. Đây là nửa Tiến của chứng minh @lem:dfn-extension, nửa này chỉ dùng các tính chất đó của thứ tự bên phải. Đặt $h(a_k) = q$. Khi đó $h$ giữ thứ tự, và vì thứ tự là ngặt, $h$ là đơn ánh.
:::

::: solution exr:dfn-dlo-completions
1. Cho $M$ là một mô hình đếm được, và cho $M'$ là $M$ bỏ đi các điểm đầu mút. Nếu $a < b$ trong $M$, có một phần tử nằm giữa chúng, và nó không là điểm đầu mút, nên $M' \neq \emptyset$. $M'$ trù mật. Nó không có phần tử nhỏ nhất: dưới $m \in M'$ có phần tử nhỏ nhất của $M$, nếu phần tử đó tồn tại, và tính trù mật cho một phần tử của $M'$ nằm giữa hai phần tử này. Nếu $M$ không có phần tử nhỏ nhất, một phần tử dưới $m$ thuộc $M'$. Tương tự, $M'$ không có phần tử lớn nhất. Theo @thm:dfn-cantor, $M' \cong \mathbb{Q} \cap (0, 1)$. Mở rộng đẳng cấu bằng cách biến phần tử nhỏ nhất của $M$ thành $0$ và phần tử lớn nhất thành $1$, khi chúng tồn tại.
2. Cho $\lambda$ nói rằng có một phần tử nhỏ nhất và $\gamma$ nói rằng có một phần tử lớn nhất. Cho $T_{\pm \pm}$ là $\operatorname{Cn}(T_0 \cup \{\pm \lambda, \pm \gamma\})$ với bốn cách chọn dấu. Theo phần 1, mỗi lý thuyết có một mô hình, không có mô hình hữu hạn, và phạm trù đếm được. Theo @thm:dfn-vaught, mỗi lý thuyết đầy đủ. Chúng khác nhau, vì chúng khác nhau ở $\lambda$ hoặc $\gamma$. Một mở rộng đầy đủ $T'$ của $T_0$ quyết định $\lambda$ và $\gamma$, nên nó chứa một $T_{\pm \pm}$, và theo @chk:dfn-theories nó bằng lý thuyết đó. Vậy có đúng bốn mở rộng.
:::

::: solution exr:dfn-linear-orders-sharp
Ta chứng minh khẳng định trong gợi ý. Trò chơi bên trong các đoạn có nghĩa là các đầu mút đã được ghép với nhau, và không bao giờ cần đến một điểm mà Spoiler chọn bên ngoài một đoạn. Nếu Duplicator đáp một nước đi bên trong một đoạn bằng một điểm nằm ngoài đoạn tương ứng, hoặc nằm trên một đầu mút, cô ấy thua ngay.

Với $n = 0$ không có gì phải chứng minh, vì $g, g' \geq 1$. Giả sử khẳng định đúng với $n$, và cho $g < g'$ với $g < 2^{n + 1}$. Nếu $g < 2^n$, Spoiler thắng trong $n$ vòng theo khẳng định cho $n$. Ngược lại $2^n \leq g < g'$, và Spoiler chọn điểm $u' + 2^n$ của đoạn dài hơn. Điểm này nằm bên trong, vì $g' > 2^n$. Duplicator đáp $u + s$ với $1 \leq s \leq g - 1$.

- Nếu $s < 2^n$, các phần bên trái có độ dài $s \neq 2^n$ với $\min = s < 2^n$.
- Nếu $s \geq 2^n$, các phần bên phải có độ dài $g - s$ và $g' - 2^n$. Ở đây $g - s \leq g - 2^n < g' - 2^n$ và $g - s \leq 2^{n + 1} - 1 - 2^n < 2^n$.

Trong cả hai trường hợp, Spoiler thắng $n$ vòng còn lại theo khẳng định cho $n$, chơi trong các phần đó.

Với bài tập, thêm $0$ và $m + 1$ vào $L_m$, và $0$ và $k + 1$ vào $L_k$. Các độ dài $m + 1 \neq k + 1$ thỏa $m + 1 < 2^n$, nên Spoiler thắng $n$ vòng.
:::

::: solution exr:dfn-infinite-sets-qe
Theo @lem:dfn-qe-one, chỉ cần xét $\exists y \, \psi$ với $\psi$ là một hội các literal. Các literal không chứa $y$ được đưa ra ngoài phạm vi của $\exists y$. Một literal $y = y$ có thể bỏ đi, còn $\neg (y = y)$ làm $\psi$ tương đương với $\bot$. Nếu có một thành phần của hội là $y = x_i$, thì $\exists y \, \psi$ tương đương với công thức $\psi$ trong đó $x_i$ được thay cho $y$. Ngược lại, $\psi$ là một hội các công thức $\neg (y = x_i)$, và trong một tập vô hạn một $y$ như thế luôn tồn tại, nên $\exists y \, \psi$ tương đương với $\neg \bot$. Vậy $T$ có tính chất khử lượng từ. Một công thức không có lượng từ theo $x$ với các tham số $c_1, \dots, c_k$ được dựng từ $x = c_i$, $c_i = c_j$ và các giá trị chân lý. Vậy nó định nghĩa một tổ hợp Boole của các tập $\{c_i\}$, tổ hợp này hữu hạn hoặc có phần bù hữu hạn. Ngược lại, $\{c_1, \dots, c_k\}$ được định nghĩa bởi $x = c_1 \vee \dots \vee x = c_k$ và phần bù của nó bởi phủ định.
:::

::: solution exr:dfn-ax-frobenius
1. Câu $1 + 1 = 0$.
2. Trong đặc số $p$, các hệ số nhị thức $\binom{p}{i}$ với $0 < i < p$ đều bằng $0$, nên $(a - b)^p = a^p - b^p$. Nếu $a^p = b^p$, thì $(a - b)^p = 0$, và một trường không có phần tử khác không nào có một lũy thừa bằng $0$, nên $a = b$. Ánh xạ này là một ánh xạ đa thức bậc $p$ theo một biến. Theo @lem:dfn-ax-closure nó là toàn ánh, nên mỗi phần tử của $K_p$ là một lũy thừa bậc $p$.
3. Tính đơn ánh đúng như trong phần 2. Giả sử $t = (g / h)^p$ với các đa thức $g$ và $h \neq 0$. Khi đó $t \cdot h^p = g^p$. Bậc của vế trái là $1 + p \deg h$, chia cho $p$ dư $1$, còn bậc của vế phải là $p \deg g$, chia cho $p$ dư $0$. Đây là một mâu thuẫn.
:::

::: solution exr:dfn-vaught
Tiêu chuẩn Vaught đòi một lý thuyết không có mô hình hữu hạn và phạm trù ở một cỡ vô hạn nào đó không nhỏ hơn cỡ của ngôn ngữ. Với một ngôn ngữ đếm được, đây là @thm:dfn-vaught. Với lý thuyết $T$ của bài tập, lấy một đẳng cấu bộ phận hữu hạn $p$ giữ $<$ và $P$, và một điểm mới $a$. Giả sử $a$ nằm giữa hai điểm của miền xác định. Khoảng tương ứng của mô hình kia chứa một điểm có $P$ và một điểm không có $P$. Lấy điểm có cùng giá trị của $P$ như $a$. Giả sử $a$ nằm trên mọi điểm của miền xác định. Mô hình kia không có điểm đầu mút, nên nó có một điểm nằm trên ảnh của điểm lớn nhất, và giữa hai điểm này có các điểm có $P$ và không có $P$. Trường hợp nằm dưới cũng vậy. Vậy bước mở rộng của @lem:dfn-extension đúng với $T$, và chứng minh của @thm:dfn-cantor cho thấy $T$ phạm trù đếm được. $T$ có một mô hình: $\mathbb{Q}$ với $P$ là tập các số hữu tỉ có mẫu số là một lũy thừa của $2$. Các mô hình của $T$ đều vô hạn, nên $T$ đầy đủ theo @thm:dfn-vaught.
:::

::: solution exr:dfn-ehrenfeucht
1. Cho $\mathfrak{A}$ và $\mathfrak{B}$ là các mô hình của $\mathrm{DLO}$. Theo @lem:dfn-extension, Duplicator có thể mở rộng mỗi đẳng cấu bộ phận hữu hạn bằng một điểm bất kỳ ở bên nào cũng được, nên cô ấy thắng trò chơi $n$ vòng với mỗi $n$. Theo @thm:dfn-ef, $\mathfrak{A} \equiv_n \mathfrak{B}$ với mỗi $n$, nên $\mathfrak{A} \equiv \mathfrak{B}$.
2. Dùng chiến lược của @exr:dfn-z-plus-z với một điểm canh: phần tử nhỏ nhất $0$ của $\mathbb{N}$ được ghép với phần tử nhỏ nhất của $\mathbb{N} + \mathbb{Z}$ trước khi chơi. Khoảng cách giữa một điểm của $\mathbb{N}$ và một điểm của bản sao của $\mathbb{Z}$ là $\infty$. Cả hai thứ tự đều không có phần tử lớn nhất, nên các câu trả lời nằm trên mọi điểm đã chọn tồn tại, và dưới điểm đã chọn nhỏ nhất, điểm canh chặn khe như trong @prop:dfn-linear-orders-rank. Vậy Duplicator thắng $n$ vòng với mỗi $n$, và @thm:dfn-ef cho $(\mathbb{N}, <) \equiv \mathbb{N} + \mathbb{Z}$.
:::

::: solution exr:dfn-langford
Các hạng thức là các biến và các hằng $b$ và $e$. Theo @lem:dfn-qe-one và dạng chuẩn của @alg:dfn-dlo-qe, chỉ cần khử $\exists y$ khỏi một hội các công thức $u < y$, $y < v$ và $y = w$, trong đó $u, v, w$ là các biến hoặc hằng khác $y$. Một thành phần của hội là $y < y$ cho $\bot$. Nếu có một thành phần của hội là $y = w$, thay $w$ cho $y$. Ngược lại, gọi $U$ là tập các cận dưới $u$ và $V$ là tập các cận trên $v$. Khi đó $\exists y \, \psi$ tương đương trong $T$ với
$$
\textstyle\bigwedge_{u \in U, \, v \in V} u < v \ \wedge \ \textstyle\bigwedge_{u \in U} u < e \ \wedge \ \textstyle\bigwedge_{v \in V} b < v .
$$
Nếu $U$ và $V$ đều không rỗng, tính trù mật cho một $y$ nằm giữa $u$ lớn nhất và $v$ nhỏ nhất. Nếu $V$ rỗng, $y = e$ thỏa khi mỗi $u < e$, và không có $y$ nào khi có một $u$ bằng $e$. Trường hợp $U$ rỗng cũng vậy, với $b$. Vậy $T$ có tính chất khử lượng từ.

Thiếu các hằng, một công thức nguyên tử chỉ có biến $x$ là $x = x$ hoặc $x < x$, nên một công thức không có lượng từ theo $x$ định nghĩa $\emptyset$ hoặc toàn bộ tập nền. Công thức $\forall y \, (x = y \vee x < y)$ định nghĩa tập chỉ gồm phần tử nhỏ nhất, và trong một mô hình có ít nhất hai phần tử, tập này không phải là tập nào trong hai tập trên.
:::
