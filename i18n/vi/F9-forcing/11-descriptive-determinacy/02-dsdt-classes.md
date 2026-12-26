---
title: "Các lớp tập số thực"
source: content/F9-forcing/11-descriptive-determinacy/02-dsdt-classes.md
source_hash: "e6d6b8f2"
translator: agent
reviewed_by: ""
---

Ta sắp xếp các tập số thực theo những gì cần có để định nghĩa chúng. Mục này dùng ZF với tiên đề chọn đếm được (@sec:cho-weak-forms).

## Các không gian

Ta dùng không gian $\mathcal{N} = \omega^\omega$ gồm mọi dãy số tự nhiên (@def:cplt-baire-sequence-space) và tập con đóng $\mathcal{C} = 2^\omega$ của nó gồm các dãy bit, gọi là *không gian Cantor*. Trong chương này, một phần tử của $\mathcal{N}$ được gọi là một *số thực*. Tập các dãy hữu hạn những số tự nhiên là $\omega^{<\omega}$. Độ dài của $s \in \omega^{<\omega}$ là $\operatorname{len}(s)$, dãy $s$ viết tiếp bởi $t$ là $s^\frown t$, và $x \restriction n$ là dãy gồm $n$ số hạng đầu tiên của $x$. Với $s \in \omega^{<\omega}$, đặt

$$ [s] = \{x \in \mathcal{N} : s \subseteq x\} , $$

là tập mọi $x$ bắt đầu bằng $s$. Các tập này là các tập mở cơ sở. Phần bù của $[s]$ là hợp của những tập mở cơ sở khác, nên mỗi tập $[s]$ cũng là tập đóng.

Theo @thm:cplt-nn-irrationals, không gian $\mathcal{N}$ đồng phôi với tập các số vô tỉ trong $(0, 1)$. Vậy nếu bỏ qua một tập đếm được, ta đang nói về đường thẳng. Ta cũng dùng các tích $\mathcal{N}^k$. Chúng đồng phôi với $\mathcal{N}$: ta viết hai dãy $x$ và $y$ thành một dãy $x_0, y_0, x_1, y_1, \dots$. Một số tự nhiên $m$ được xem là dãy $(m, 0, 0, \dots)$. Trong phần sau, $X$ là một trong các không gian này.

## Các tập Borel

Ta bắt đầu với các tập mở, và cho phép lấy hợp đếm được và phần bù. Từ đó ta được các tầng.

::: definition def:dsdt-borel (Phân cấp Borel)
Với $1 \le \alpha < \omega_1$, các lớp $\boldsymbol{\Sigma}^0_\alpha$, $\boldsymbol{\Pi}^0_\alpha$ và $\boldsymbol{\Delta}^0_\alpha$ gồm những tập con của $X$ được định nghĩa bằng đệ quy:

- một tập là $\boldsymbol{\Sigma}^0_1$ nếu nó mở;
- một tập là $\boldsymbol{\Pi}^0_\alpha$ nếu phần bù của nó là $\boldsymbol{\Sigma}^0_\alpha$;
- với $\alpha > 1$, một tập là $\boldsymbol{\Sigma}^0_\alpha$ nếu nó là một hợp $\bigcup_{i \in \omega} A_i$, trong đó mỗi $A_i$ là $\boldsymbol{\Pi}^0_{\beta_i}$ với một $\beta_i < \alpha$ nào đó;
- một tập là $\boldsymbol{\Delta}^0_\alpha$ nếu nó vừa là $\boldsymbol{\Sigma}^0_\alpha$ vừa là $\boldsymbol{\Pi}^0_\alpha$.

Đây là **phân cấp Borel**, và các tập thuộc phân cấp này là các *tập Borel* của $X$.
:::

Vậy các tập $\boldsymbol{\Pi}^0_1$ là các tập đóng. Các tập $\boldsymbol{\Sigma}^0_2$ là các hợp đếm được của những tập đóng, và các tập $\boldsymbol{\Pi}^0_2$ là các giao đếm được của những tập mở. Nếu $\beta < \alpha$, thì mỗi tập $\boldsymbol{\Sigma}^0_\beta$ hoặc $\boldsymbol{\Pi}^0_\beta$ đều là $\boldsymbol{\Delta}^0_\alpha$. Với $\beta = 1$, điều này đúng vì mỗi tập mở là một hợp đếm được của những tập đóng $[s]$.

Họ các tập Borel đóng với các hợp đếm được và phần bù, nên ở bước $\omega_1$ không có tập mới nào xuất hiện. Thật vậy, cho $A_i$ có tầng $\alpha_i$. Theo tiên đề chọn đếm được, $\omega_1$ là chính quy, nên $\alpha = \sup_i (\alpha_i + 1)$ đếm được, và tầng của $\bigcup_i A_i$ không vượt quá $\alpha$. Nghịch ảnh liên tục giữ nguyên tầng: nếu $f : X \to Y$ liên tục và $B \subseteq Y$ là $\boldsymbol{\Sigma}^0_\alpha$, thì $f^{-1}(B)$ là $\boldsymbol{\Sigma}^0_\alpha$, theo quy nạp. @fig:dsdt-hierarchy cho thấy các tầng.

::: example ex:dsdt-infinitely-many (Vô hạn bit $1$)
Cho $P \subseteq \mathcal{C}$ là tập các dãy có vô hạn bit $1$. Vậy với mỗi $n$ có một $m > n$ sao cho $x_m = 1$, và
$$ P = \bigcap_{n \in \omega} \ \bigcup_{m > n} \{x \in \mathcal{C} : x_m = 1\} . $$ {#eq:dsdt-infinitely-many}
Các hợp ở giữa là những tập mở, nên $P$ là $\boldsymbol{\Pi}^0_2$. Tập này không là $\boldsymbol{\Sigma}^0_2$. Giả sử $P = \bigcup_i F_i$ với các tập đóng $F_i$. Phần bù của $P$ đếm được, nên nó là hợp của đếm được tập đóng có một điểm. Cùng nhau, các tập đóng này phủ $\mathcal{C}$. Mỗi tập trong số đó có phần trong rỗng, vì cả $P$ lẫn phần bù của $P$ đều gặp mỗi tập $[s]$. Điều này mâu thuẫn với định lý phạm trù Baire (@thm:baire-category).
:::

::: figure fig:dsdt-hierarchy {fig=f9-dsdt-hierarchy width=0.98}
Các lớp. Mỗi lớp nằm trong mọi lớp ở bên phải nó. Các tập Borel có $\omega_1$ tầng. Sau chúng là các lớp xạ ảnh.
:::

Một tập $U \subseteq \mathcal{N} \times X$ có các *lát cắt* $U_a = \{x \in X : (a, x) \in U\}$. Tập này là *phổ dụng* cho một lớp tập $\Gamma$ nếu $U$ thuộc $\Gamma$ và các lát cắt của $U$ chính là các tập con của $X$ thuộc $\Gamma$. Một tập như vậy cho thấy các tầng khác nhau.

Với $a \in \mathcal{N}$, cho $(a)_i$ là số thực $m \mapsto a(\langle i, m \rangle)$, trong đó $\langle i, m \rangle$ là một cách đánh số tính được cho các cặp. Vậy một số thực $a$ mã hóa cả một dãy số thực $(a)_0, (a)_1, \dots$.

::: proposition prop:dsdt-borel-strict (Các tầng khác nhau)
Với $1 \le \alpha < \omega_1$, có một tập phổ dụng cho $\boldsymbol{\Sigma}^0_\alpha$, và có một tập số thực là $\boldsymbol{\Sigma}^0_\alpha$ mà không là $\boldsymbol{\Pi}^0_\alpha$.
:::

::: proof
*Các tập phổ dụng.* Cho $X = \mathcal{N}$, và cho $s_0, s_1, \dots$ là một danh sách của $\omega^{<\omega}$. Với $\alpha = 1$, đặt $(a, x) \in U^1$ nếu có một $i$ sao cho $a(i) = 1$ và $s_i \subseteq x$. Cho $\alpha > 1$, và cho $\beta_0, \beta_1, \dots$ là một danh sách các số thứ tự $\beta$ với $1 \le \beta < \alpha$, trong đó mỗi $\beta$ xuất hiện vô hạn lần. Đặt $(a, x) \in U^\alpha$ nếu có một $i$ sao cho $((a)_i, x) \notin U^{\beta_i}$. Ánh xạ $(a, x) \mapsto ((a)_i, x)$ liên tục, nên $U^\alpha$ là $\boldsymbol{\Sigma}^0_\alpha$. Mỗi hợp của các tập $A_j$ thuộc các tầng $\boldsymbol{\Pi}^0_{\gamma_j}$ là một lát cắt: với các $j$ khác nhau, ta lấy các $i$ khác nhau sao cho $\beta_i = \gamma_j$, và lấy $(a)_i$ là một mã của phần bù của $A_j$. Với các $i$ còn lại, cho $(a)_i$ là một mã của toàn bộ không gian.

*Đường chéo.* Cho $D = \{x : (x, x) \in U^\alpha\}$. Tập này là $\boldsymbol{\Sigma}^0_\alpha$, vì nó là một nghịch ảnh liên tục. Nếu phần bù của $D$ là $\boldsymbol{\Sigma}^0_\alpha$, thì nó là một lát cắt $U^\alpha_a$. Khi đó $a \in D \iff (a, a) \in U^\alpha \iff a \notin D$, và đây là một mâu thuẫn.
:::

## Các hình chiếu

Năm 1905, Lebesgue viết rằng hình chiếu của một tập Borel trong mặt phẳng lên một đường thẳng là một tập Borel [@lebesgue1905]. Điều này sai. Các hình chiếu tạo thành một lớp mới (@fig:dsdt-analytic).

::: definition def:dsdt-projective (Tập giải tích và tập xạ ảnh)
Một tập $A \subseteq X$ là một **tập giải tích**, hay $\boldsymbol{\Sigma}^1_1$, nếu có một tập đóng $F \subseteq X \times \mathcal{N}$ sao cho
$$ x \in A \quad \Longleftrightarrow \quad \text{có một } y \in \mathcal{N} \text{ sao cho } (x, y) \in F . $$ {#eq:dsdt-projection}
Với $n \ge 1$, một tập là $\boldsymbol{\Pi}^1_n$ nếu phần bù của nó là $\boldsymbol{\Sigma}^1_n$. Một tập $A \subseteq X$ là $\boldsymbol{\Sigma}^1_{n + 1}$ nếu nó là hình chiếu của một tập $B \subseteq X \times \mathcal{N}$ thuộc lớp $\boldsymbol{\Pi}^1_n$, nghĩa là $x \in A$ khi và chỉ khi $(x, y) \in B$ với một $y$ nào đó. Một tập là $\boldsymbol{\Delta}^1_n$ nếu nó vừa là $\boldsymbol{\Sigma}^1_n$ vừa là $\boldsymbol{\Pi}^1_n$. Một tập là $\boldsymbol{\Sigma}^1_n$ với một $n$ nào đó được gọi là một **tập xạ ảnh**. Các tập $\boldsymbol{\Pi}^1_1$ được gọi là các tập *đối giải tích*. (Các từ này không có liên hệ gì với các hàm giải tích.)
:::

::: figure fig:dsdt-analytic {fig=f9-dsdt-analytic width=0.8}
Một tập giải tích $A$ là cái bóng của một tập đóng $F$. Điểm $x$ thuộc $A$ nếu đường thẳng đứng đi qua $x$ gặp $F$. Điểm $y$ trên đường này là một nhân chứng. Điểm $x'$ không thuộc $A$ nếu toàn bộ đường thẳng của nó không gặp $F$.
:::

Ở đây một bức tranh trên giấy có thể gây hiểu lầm: cái bóng của một tập đóng và *bị chặn* trong mặt phẳng là tập đóng. Nhưng $\mathcal{N}$ không compact.

Trong nhiều cuốn sách, một tập giải tích là một ảnh liên tục của một không gian Ba Lan. Hai định nghĩa này là một. Nếu $A$ khác rỗng và $A = f(\mathcal{N})$ với một hàm liên tục $f$, thì đồ thị của $f$ là tập đóng, và $A$ là một hình chiếu của đồ thị đó. Mỗi không gian Ba Lan khác rỗng là một ảnh liên tục của $\mathcal{N}$ (@thm:cplt-polish-image), và tập đóng $F$ trong @eq:dsdt-projection là một không gian Ba Lan.

## Các mã mà một cái máy viết ra được

Với các câu hỏi về mô hình của lý thuyết tập hợp, ta phải biết một định nghĩa dùng *tham số* nào. Một *cây* trên một tập $Z$ là một tập gồm những dãy hữu hạn các phần tử của $Z$, sao cho mỗi đoạn đầu của một dãy thuộc cây cũng thuộc cây. Một *nhánh* của một cây $T$ là một dãy vô hạn $z$ sao cho $z \restriction n \in T$ với mọi $n$, và $[T]$ là tập các nhánh. Ta viết một dãy hữu hạn các cặp thành một cặp $(s, t)$ gồm hai dãy có cùng độ dài. Vậy với một cây $T$ trên $\omega \times \omega$, ta có

$$ [T] = \{(x, y) \in \mathcal{N}^2 : (x \restriction n, y \restriction n) \in T \text{ với mọi } n\} . $$ {#eq:dsdt-branches}

Tập $[T]$ là tập đóng. Mỗi tập đóng $F \subseteq \mathcal{N}^2$ có dạng này, trong đó $T$ là tập mọi cặp $(x \restriction n, y \restriction n)$ với $(x, y) \in F$. Với các tập con của $\mathcal{N}^k$, ta dùng các cây trên $\omega^k$ theo cùng một cách.

Cho $a \in \mathcal{N}$. Một quan hệ giữa các số và các dãy hữu hạn là *quyết định được từ $a$* nếu có một chương trình quyết định quan hệ đó. Chương trình được phép hỏi các giá trị $a(i)$, và với mỗi đầu vào, chương trình dừng sau hữu hạn bước.

::: definition def:dsdt-lightface (Các lớp có tham số)
Cho $a \in \mathcal{N}$. Một tập $A \subseteq \mathcal{N}^k$ là $\Sigma^1_1(a)$ nếu nó là hình chiếu của $[T]$ với một cây $T$ trên $\omega^k \times \omega$ quyết định được từ $a$. Các lớp $\Pi^1_n(a)$, $\Sigma^1_{n + 1}(a)$ và $\Delta^1_n(a)$ được lập từ lớp này bằng phần bù và hình chiếu như trong @def:dsdt-projective. Nếu $a = (0, 0, 0, \dots)$, ta viết $\Sigma^1_n$, $\Pi^1_n$ và $\Delta^1_n$. Các chữ mảnh này là tên của một **lớp chữ mảnh** (lightface), còn các lớp với chữ đậm được gọi là *lớp chữ đậm* (boldface).
:::

Mỗi cây trên $\omega \times \omega$ quyết định được từ một $a$ nào đó, vì một số thực có thể liệt kê các phần tử của cây. Vậy một tập là $\boldsymbol{\Sigma}^1_n$ khi và chỉ khi nó là $\Sigma^1_n(a)$ với một $a$ nào đó. Nhưng chỉ có đếm được tập là $\Sigma^1_n$, vì chỉ có đếm được chương trình.

Một phát biểu về các số thực $x, y, \dots$ là *số học theo $a$* nếu ta được phát biểu đó từ những quan hệ mà một chương trình quyết định được khi biết các giá trị của $x, y, \dots$ và $a$, bằng cách dùng “và”, “hoặc”, “không” và các lượng từ trên các số tự nhiên. Định nghĩa trong @ex:dsdt-infinitely-many là một phát biểu như vậy: với mỗi $n$ có một $m > n$ sao cho $x_m = 1$.

::: proposition prop:dsdt-closure (Các quy tắc cho các lớp)
Cho $a \in \mathcal{N}$ và $n \ge 1$.

1. Mỗi tập số học theo $a$ là $\Delta^1_1(a)$.
2. Các lớp $\Sigma^1_n(a)$ và $\Pi^1_n(a)$ đóng với các hợp và giao hữu hạn, và đóng với các lượng từ “có một $m \in \omega$” và “với mọi $m \in \omega$”.
3. Lớp $\Sigma^1_n(a)$ đóng với lượng từ “có một $y \in \mathcal{N}$”, và lớp $\Pi^1_n(a)$ đóng với lượng từ “với mọi $y \in \mathcal{N}$”.
4. Nếu $A$ thuộc một trong các lớp này và một chương trình tính các giá trị của $f(x)$ từ các giá trị của $x$ và $a$, thì $f^{-1}(A)$ thuộc cùng lớp đó.
5. Các tập thuộc $\Sigma^1_n(a)$ và các tập thuộc $\Pi^1_n(a)$ đều là $\Delta^1_{n + 1}(a)$.

Các quy tắc này cũng đúng cho các lớp chữ đậm. Khi đó $f$ có thể là một ánh xạ liên tục bất kỳ, và các hợp và giao đếm được không đưa ta ra khỏi $\boldsymbol{\Sigma}^1_n$ và $\boldsymbol{\Pi}^1_n$. Vậy mỗi tập Borel là $\boldsymbol{\Delta}^1_1$.
:::

::: proof
*Một dạng chuẩn.* Một tập $A$ là $\Sigma^1_1(a)$ khi và chỉ khi có một quan hệ $R$ sao cho
$$ x \in A \iff \exists y \, \forall k \ R(x, y, k) , $$ {#eq:dsdt-normal-form}
trong đó một chương trình quyết định $R(x, y, k)$ từ $k$ và các giá trị của $x$, $y$ và $a$. Mỗi cây cho một $R$ như vậy. Ngược lại, ta chạy chương trình trên một cặp $(s, t)$ gồm hai dãy có cùng độ dài $n$, với mỗi $k < n$ và với nhiều nhất $n$ bước. Ta cho chương trình dừng nếu nó hỏi một số hạng nằm ngoài $s$ và $t$. Cho $T$ là tập các cặp mà với chúng chương trình không lần nào trả lời “không”. Khi đó $T$ là một cây quyết định được từ $a$. Một cặp $(x, y)$ là một nhánh khi và chỉ khi $R(x, y, k)$ đúng với mọi $k$, vì một câu trả lời “không” sẽ xuất hiện sau hữu hạn bước.

*Trường hợp $n = 1$.* Ta gộp các lượng từ lại. Với “có một $m$”, ta viết $m$ vào trước $y$. Với “có một $z$”, ta mã hóa $y$ và $z$ trong một số thực. Với “với mọi $m$”, ta dùng
$$ \forall m \, \exists y \, \forall k \ R(x, m, y, k) \iff \exists z \, \forall m \, \forall k \ R(x, m, (z)_m, k) , $$ {#eq:dsdt-skolem}
trong đó tiên đề chọn đếm được chọn $y$ cho mỗi $m$, và mã của một cặp $(m, k)$ biến hai lượng từ thành một. (Với quy tắc 1, ta không cần chọn: khi đó $y$ là một số tự nhiên, và ta lấy số nhỏ nhất.) “Hoặc” và “và” là các lượng từ trên $m \in \{0, 1\}$. Nếu ta đặt một hàm tính được $f(x)$ vào $R$, thì vẫn có một chương trình quyết định quan hệ thu được. Vậy các quy tắc 2 đến 4 đúng cho $\Sigma^1_1(a)$, và lấy phần bù thì chúng đúng cho $\Pi^1_1(a)$. Các quan hệ mà một chương trình quyết định được thuộc cả hai lớp, nên theo quy tắc 2, mỗi tập số học theo $a$ cũng vậy.

*Bước từ $n$ đến $n + 1$.* Một tập $\Sigma^1_{n + 1}(a)$ có dạng $\exists y \, B(x, y)$ với $B$ thuộc $\Pi^1_n(a)$, và $\Pi^1_n(a)$ thỏa mãn các quy tắc. Các công thức trên cũng chứng minh các quy tắc này cho $\Sigma^1_{n + 1}(a)$.

*Quy tắc 5.* Ta có thể thêm một lượng từ trên một số thực không xuất hiện trong công thức. Vậy mỗi tập $\Sigma^1_n(a)$ là $\Pi^1_{n + 1}(a)$, và mỗi tập $\Pi^1_n(a)$ là $\Sigma^1_{n + 1}(a)$. Tập $\forall k \, R$ là số học theo $a$, nên nó là $\Pi^1_1(a)$. Vậy $\exists y \, \forall k \, R$ là $\Sigma^1_2(a)$, và phần còn lại suy ra bằng quy nạp với phần bù và hình chiếu.

*Chữ đậm.* Một ánh xạ liên tục tính được từ một $a$ nào đó: một số thực có thể liệt kê các cặp $(s, t)$ với $f([s]) \subseteq [t]$. Cho $A_m$ là $\Sigma^1_n(a_m)$ với mỗi $m$. Một số thực $a$ mã hóa mọi $a_m$ và số hiệu của các chương trình. Khi đó $\{(m, x) : x \in A_m\}$ là $\Sigma^1_n(a)$, và ta áp dụng quy tắc 2. Các tập mở và các tập đóng là giải tích theo trường hợp không có $y$ của @eq:dsdt-normal-form, nên mọi tập Borel đều là giải tích. Phần bù của các tập Borel cũng là tập Borel, nên các phần bù này cũng là giải tích.
:::

## Một tập giải tích không phải là tập Borel

::: theorem thm:dsdt-analytic-not-borel (Suslin)
Có một tập $U \subseteq \mathcal{N} \times \mathcal{N}$ thuộc lớp $\Sigma^1_1$ và phổ dụng cho các tập giải tích. Tập $D = \{x : (x, x) \in U\}$ là tập giải tích, và nó không là tập đối giải tích. Vậy $D$ không phải là một tập Borel.
:::

::: proof
Cho $(s, t) \mapsto \langle s, t \rangle$ là một cách đánh số tính được cho các cặp dãy hữu hạn có cùng độ dài. Với $a \in \mathcal{N}$, cho $T_a$ là tập các cặp $(s, t)$ sao cho $a(\langle s \restriction i, t \restriction i \rangle) = 0$ với mọi $i \le \operatorname{len}(s)$. Mỗi $T_a$ là một cây, và mỗi cây là $T_a$ với một $a$ nào đó. Đặt
$$ U = \{(a, x) : \exists y \, \forall i \ a(\langle x \restriction i, y \restriction i \rangle) = 0\} . $$ {#eq:dsdt-universal}
Đây là dạng của @eq:dsdt-normal-form, nên $U$ là $\Sigma^1_1$. Các lát cắt của $U$ là các hình chiếu của các tập $[T_a]$. Đó là tất cả các tập số thực giải tích.

Theo quy tắc 4, tập $D$ là giải tích. Giả sử phần bù của $D$ là giải tích. Khi đó phần bù này là một lát cắt $U_a$, và
$$ a \in D \iff (a, a) \in U \iff a \in U_a \iff a \notin D , $$ {#eq:dsdt-diagonal}
và đây là một mâu thuẫn. Phần bù của một tập Borel là tập Borel, và do đó là giải tích. Vậy $D$ không phải là một tập Borel.
:::

Cũng chứng minh này dùng được cho mỗi tầng. Nếu $V$ phổ dụng cho các tập con $\boldsymbol{\Sigma}^1_n$ của $\mathcal{N}^2$, thì tập các cặp $(a, x)$ sao cho $(a, x, y) \notin V$ với một $y$ nào đó là phổ dụng cho $\boldsymbol{\Sigma}^1_{n + 1}$. Vậy phân cấp xạ ảnh có những tập mới ở mỗi tầng.

::: check chk:dsdt-classes
1. Định nghĩa cho ta tầng nào đối với tập các $x \in \mathcal{N}$ mà trong đó mỗi số chỉ xuất hiện hữu hạn lần?
2. Vì sao một tập số thực đếm được là $\boldsymbol{\Sigma}^0_2$?
3. Xét tập các cặp $(x, y)$ sao cho $y$ là một cách sắp xếp lại của $x$. Hãy viết tập này với một lượng từ trên các số thực. Bạn có thể viết nó mà không dùng lượng từ như vậy không?
4. Trong chứng minh của @thm:dsdt-analytic-not-borel, vì sao ta không gặp mâu thuẫn nếu dùng chính $D$ thay cho phần bù của nó?
:::
