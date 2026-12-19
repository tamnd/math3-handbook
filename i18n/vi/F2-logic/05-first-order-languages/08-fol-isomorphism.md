---
title: "Cấu trúc con, đẳng cấu và dạng chuẩn tiền tố"
source: content/F2-logic/05-first-order-languages/08-fol-isomorphism.md
source_hash: "5b5a14e4"
translator: agent
reviewed_by: ""
---

Mục này so sánh các cấu trúc. Một cấu trúc con là một phần của một cấu trúc đóng với các hàm của nó, và nó giữ các công thức không có lượng từ. Một đẳng cấu là một phép đổi tên các phần tử, và nó giữ mọi công thức. Phần cuối của mục đưa mỗi công thức về một dạng có mọi lượng từ ở đầu, dạng mà các chương sau dùng để đo độ phức tạp của một công thức.

## Cấu trúc con

::: definition def:fol-substructure (Cấu trúc con)
Cho $\mathfrak{A}$ và $\mathfrak{B}$ là các $\mathcal{L}$-cấu trúc. Khi đó $\mathfrak{A}$ là một **cấu trúc con** của $\mathfrak{B}$, viết là $\mathfrak{A} \subseteq \mathfrak{B}$, khi $A \subseteq B$ và:

1. $c^{\mathfrak{A}} = c^{\mathfrak{B}}$ với mỗi ký hiệu hằng $c$;
2. $f^{\mathfrak{A}}(a_1, \dots, a_n) = f^{\mathfrak{B}}(a_1, \dots, a_n)$ với mỗi ký hiệu hàm $n$ ngôi $f$ và mọi $a_1, \dots, a_n \in A$;
3. $R^{\mathfrak{A}} = R^{\mathfrak{B}} \cap A^n$ với mỗi ký hiệu quan hệ $n$ ngôi $R$.
:::

::: lean def:fol-substructure
:::

Vậy một cấu trúc con được cho bởi miền của nó: một [[subset]] khác rỗng $A \subseteq B$ chứa mỗi $c^{\mathfrak{B}}$ và đóng với mỗi $f^{\mathfrak{B}}$. Các quan hệ được cắt xuống $A$. Với một ngôn ngữ chỉ có ký hiệu quan hệ, mỗi tập con khác rỗng là miền của một cấu trúc con.

::: example ex:fol-substructures (Cấu trúc con)
1. $(\mathbb{Z}, <) \subseteq (\mathbb{Q}, <) \subseteq (\mathbb{R}, <)$, và mỗi tập khác rỗng các số hữu tỉ, cùng thứ tự, là một cấu trúc con của $(\mathbb{Q}, <)$.
2. Trong ngôn ngữ $\{0, +\}$ các số nguyên chẵn tạo thành một cấu trúc con của $(\mathbb{Z}, 0, +)$. Trong ngôn ngữ $\{0, 1, +, \cdot\}$ thì không, vì $1$ không chẵn.
3. Trong cấu trúc $\mathfrak{A}$ của @fig:fol-structure-tables, một cấu trúc con chứa $c^{\mathfrak{A}} = 0$ và đóng với $f^{\mathfrak{A}}$, nên nó chứa $0$, $1$, $2$ và $3$. Cấu trúc con duy nhất của $\mathfrak{A}$ là chính $\mathfrak{A}$.
:::

::: proposition prop:fol-substructure-qf (Cấu trúc con giữ các công thức không có lượng từ)
Cho $\mathfrak{A} \subseteq \mathfrak{B}$, cho $\varphi$ là một công thức không có lượng từ, và cho $s$ là một phép gán cho $\mathfrak{A}$. Khi đó $\mathfrak{A} \models \varphi[s]$ khi và chỉ khi $\mathfrak{B} \models \varphi[s]$.
:::

::: proof
Một phép gán cho $\mathfrak{A}$ cũng là một phép gán cho $\mathfrak{B}$, vì $A \subseteq B$. Bằng quy nạp theo hạng thức, $t^{\mathfrak{A}}[s] = t^{\mathfrak{B}}[s]$ với mỗi hạng thức $t$: điều này đúng với các biến và các ký hiệu hằng theo mệnh đề 1, và nó đi qua các ký hiệu hàm theo mệnh đề 2. Với một công thức nguyên tử $R(t_1, \dots, t_n)$ bộ các giá trị nằm trong $A^n$, và theo mệnh đề 3 nó thuộc $R^{\mathfrak{A}}$ đúng khi nó thuộc $R^{\mathfrak{B}}$. Các đẳng thức và $\bot$ như nhau trong cả hai. Các phép nối suy ra bằng quy nạp.
:::

::: lean prop:fol-substructure-qf
:::

Các lượng từ không được giữ. Thứ tự $(\mathbb{Q}, <)$ thỏa mãn câu trù mật
$$
\delta = \forall x \, \forall y \, (x < y \to \exists z \, (x < z \wedge z < y)) ,
$$
còn cấu trúc con $(\mathbb{Z}, <)$ của nó thì không: không có số nguyên nào giữa $0$ và $1$. Nhân chứng $z = 1/2$ trong $\mathbb{Q}$ không nằm trong cấu trúc con. Nhưng một câu có dạng $\forall x_1 \cdots \forall x_n \, \theta$, với $\theta$ không có lượng từ, thì đi được từ $\mathfrak{B}$ xuống mỗi cấu trúc con (@exr:fol-universal-substructure).

## Đẳng cấu

::: definition def:fol-isomorphism (Đẳng cấu giữa các cấu trúc)
Cho $\mathfrak{A}$ và $\mathfrak{B}$ là các $\mathcal{L}$-cấu trúc. Một **đẳng cấu** từ $\mathfrak{A}$ tới $\mathfrak{B}$ là một hàm song ánh $h \colon A \to B$ sao cho:

1. $h(c^{\mathfrak{A}}) = c^{\mathfrak{B}}$ với mỗi ký hiệu hằng $c$;
2. $h(f^{\mathfrak{A}}(a_1, \dots, a_n)) = f^{\mathfrak{B}}(h(a_1), \dots, h(a_n))$ với mỗi ký hiệu hàm $n$ ngôi $f$ và mọi $a_1, \dots, a_n \in A$;
3. $(a_1, \dots, a_n) \in R^{\mathfrak{A}}$ khi và chỉ khi $(h(a_1), \dots, h(a_n)) \in R^{\mathfrak{B}}$, với mỗi ký hiệu quan hệ $n$ ngôi $R$ và mọi $a_1, \dots, a_n \in A$.

Các cấu trúc là *đẳng cấu*, viết là $\mathfrak{A} \cong \mathfrak{B}$, khi có một đẳng cấu từ $\mathfrak{A}$ tới $\mathfrak{B}$.
:::

::: lean def:fol-isomorphism
:::

Một đẳng cấu đổi tên các phần tử và giữ mọi thứ mà ngôn ngữ thấy được. Ở đây song ánh được hiểu theo nghĩa của @def:bijective. Nghịch đảo của một đẳng cấu là một đẳng cấu, và hợp của hai đẳng cấu là một đẳng cấu, nên $\cong$ là một quan hệ tương đương trên các cấu trúc của một ngôn ngữ. Ánh xạ $n \mapsto 2n$ là một đẳng cấu từ $(\mathbb{Z}, 0, +)$ tới cấu trúc con của các số nguyên chẵn, nên một cấu trúc có thể đẳng cấu với một cấu trúc con thực sự của chính nó. @fig:fol-isomorphism cho thấy một đẳng cấu giữa hai đồ thị.

::: figure fig:fol-isomorphism {fig=f2-fol-isomorphism width=0.95}
Hai cấu trúc cho ngôn ngữ $\{E\}$ và một đẳng cấu $h$ giữa chúng. Cấu trúc bên trái là đồ thị $\mathfrak{G}$ có miền $\{a, b, c, d\}$; cấu trúc bên phải có miền $\{1, 2, 3, 4\}$. Ánh xạ $h$ gửi $a \mapsto 2$, $b \mapsto 3$, $c \mapsto 1$ và $d \mapsto 4$, và mỗi cạnh của $\mathfrak{G}$ đi tới một cạnh bên phải, và mỗi cạnh bên phải đến từ một cạnh của $\mathfrak{G}$.
:::

::: theorem thm:fol-isomorphism-invariance (Đẳng cấu giữ sự thỏa mãn)
Cho $h$ là một đẳng cấu từ $\mathfrak{A}$ tới $\mathfrak{B}$. Với mỗi công thức $\varphi$ và mỗi phép gán $s$ cho $\mathfrak{A}$,
$$
\mathfrak{A} \models \varphi[s] \quad \text{khi và chỉ khi} \quad \mathfrak{B} \models \varphi[h \circ s] .
$$
Nói riêng, các cấu trúc đẳng cấu thỏa mãn cùng các câu.
:::

::: proof
Trước hết, $h(t^{\mathfrak{A}}[s]) = t^{\mathfrak{B}}[h \circ s]$ với mỗi hạng thức $t$, bằng quy nạp theo $t$: với một biến cả hai vế là $h(s(x))$, với một ký hiệu hằng dùng mệnh đề 1, và với $f(t_1, \dots, t_n)$ dùng mệnh đề 2 và giả thiết quy nạp. Giờ dùng quy nạp theo $\varphi$, cho mọi $s$ cùng một lúc.

Với $R(t_1, \dots, t_n)$, mệnh đề 3 và sự kiện về hạng thức cho khẳng định. Với $t_1 = t_2$: $t_1^{\mathfrak{A}}[s] = t_2^{\mathfrak{A}}[s]$ đúng khi và chỉ khi $h(t_1^{\mathfrak{A}}[s]) = h(t_2^{\mathfrak{A}}[s])$, vì $h$ đơn ánh, và điều này là $t_1^{\mathfrak{B}}[h \circ s] = t_2^{\mathfrak{B}}[h \circ s]$. Các phép nối suy ra từ giả thiết quy nạp.

Với $\forall x \, \psi$: lưu ý rằng $h \circ (s(x \mid a)) = (h \circ s)(x \mid h(a))$. Vậy $\mathfrak{A} \models \forall x \, \psi[s]$ có nghĩa là $\mathfrak{A} \models \psi[s(x \mid a)]$ với mỗi $a \in A$, mà theo giả thiết quy nạp có nghĩa là $\mathfrak{B} \models \psi[(h \circ s)(x \mid h(a))]$ với mỗi $a \in A$. Vì $h$ toàn ánh, $h(a)$ chạy khắp $B$ khi $a$ chạy khắp $A$, nên điều này có nghĩa là $\mathfrak{B} \models \psi[(h \circ s)(x \mid b)]$ với mỗi $b \in B$, tức là $\mathfrak{B} \models \forall x \, \psi[h \circ s]$. Trường hợp $\exists x \, \psi$ giống vậy.
:::

::: lean thm:fol-isomorphism-invariance
:::

Chứng minh dùng mỗi tính chất của $h$ ở một chỗ. Mệnh đề về quan hệ xử lý các ký hiệu quan hệ, tính đơn ánh xử lý $=$, và tính toàn ánh xử lý các lượng từ. Các bài kiểm thử của examples/F2/fol kiểm tra định lý trên cấu trúc $\mathfrak{A}$, được chuyển đi bởi một song ánh của $\{0, 1, 2, 3\}$, cho một danh sách công thức và mọi phép gán.

Định lý là công cụ chính để chỉ ra rằng hai cấu trúc không đẳng cấu: tìm một câu đúng trong cấu trúc này và sai trong cấu trúc kia. @fig:fol-zq-orders cho thấy hai ví dụ với các thứ tự.

::: figure fig:fol-zq-orders {fig=f2-fol-zq-orders width=0.95}
Ba thứ tự được phân biệt bằng câu. $(\mathbb{N}, <)$ có một phần tử nhỏ nhất, còn $(\mathbb{Z}, <)$ thì không, nên câu $\exists x \, \forall y \, \neg (y < x)$ tách chúng ra. $(\mathbb{Z}, <)$ có một khe giữa $0$ và $1$, còn $(\mathbb{Q}, <)$ có một điểm trong mỗi khoảng, nên câu trù mật $\delta$ tách chúng ra.
:::

Vậy $(\mathbb{N}, <)$, $(\mathbb{Z}, <)$ và $(\mathbb{Q}, <)$ không đẳng cấu, dù ba tập có cùng lực lượng, theo F1, Chương 10. Chiều ngược của định lý sai. Các thứ tự $(\mathbb{Q}, <)$ và $(\mathbb{R}, <)$ không đẳng cấu, vì $\mathbb{Q}$ đếm được còn $\mathbb{R}$ thì không, và vì vậy giữa chúng không có song ánh nào cả. Thế nhưng chúng thỏa mãn cùng các câu, như Chương 9 chứng minh. Các câu bậc nhất phân biệt được một số cấu trúc không đẳng cấu, nhưng không phải tất cả.

Trên $n$ phần tử, một cấu trúc cho $\{E\}$ là một trong $2^{n^2}$ quan hệ, và hai quan hệ cho các cấu trúc đẳng cấu khi một hoán vị của các phần tử ánh xạ quan hệ này lên quan hệ kia. Một chương trình thử mỗi hoán vị tìm được $2$, $10$ và $104$ lớp với $n = 1, 2, 3$, và @exr:fol-relations-three tìm ra $104$ bằng tay.

## Dạng chuẩn tiền tố

Các lượng từ của một công thức luôn có thể được chuyển lên đầu.

::: definition def:fol-prenex (Dạng chuẩn tiền tố)
Một công thức ở **dạng chuẩn tiền tố** khi nó là $Q_1 x_1 \, Q_2 x_2 \cdots Q_n x_n \, \theta$, trong đó mỗi $Q_i$ là $\forall$ hoặc $\exists$, các biến $x_1, \dots, x_n$ phân biệt, và $\theta$ không có lượng từ. Xâu $Q_1 x_1 \cdots Q_n x_n$ là *tiền tố*, và $\theta$ là *ma trận*.
:::

::: lean def:fol-prenex
:::

Chẳng hạn, câu trù mật $\delta$ không ở dạng chuẩn tiền tố, còn $\forall x \, \forall y \, \exists z \, (x < y \to (x < z \wedge z < y))$ là một công thức dạng tiền tố tương đương logic với nó. Các bước đưa một công thức về dạng chuẩn tiền tố như sau.

::: lemma lem:fol-prenex-rules (Chuyển lượng từ)
Cho $x$ là một biến với $x \notin \operatorname{FV}(\psi)$. Khi đó mỗi công thức bên trái tương đương logic với công thức bên phải:

1. $\neg \forall x \, \varphi$ và $\exists x \, \neg \varphi$; $\neg \exists x \, \varphi$ và $\forall x \, \neg \varphi$;
2. $\forall x \, \varphi \wedge \psi$ và $\forall x \, (\varphi \wedge \psi)$; $\exists x \, \varphi \wedge \psi$ và $\exists x \, (\varphi \wedge \psi)$; tương tự với $\vee$ thay cho $\wedge$, và với $\psi$ ở bên trái của $\wedge$ hoặc $\vee$;
3. $\forall x \, \varphi \to \psi$ và $\exists x \, (\varphi \to \psi)$; $\exists x \, \varphi \to \psi$ và $\forall x \, (\varphi \to \psi)$;
4. $\psi \to \forall x \, \varphi$ và $\forall x \, (\psi \to \varphi)$; $\psi \to \exists x \, \varphi$ và $\exists x \, (\psi \to \varphi)$.
:::

::: proof
Phần 1 là phần 3 của @prop:fol-valid-examples. Với các phần khác, cố định $\mathfrak{A}$ và $s$, và lưu ý rằng $\psi$ đúng dưới $s(x \mid a)$ đúng khi nó đúng dưới $s$, theo @thm:fol-coincidence, vì $x \notin \operatorname{FV}(\psi)$. Ta chứng minh tương đương thứ nhất của phần 3; các tương đương còn lại tương tự.

Giả sử $\mathfrak{A} \models (\forall x \, \varphi \to \psi)[s]$. Nếu $\varphi$ sai dưới $s(x \mid a)$ với một $a$ nào đó, thì $\varphi \to \psi$ đúng dưới $s(x \mid a)$, và $\exists x \, (\varphi \to \psi)$ đúng. Nếu không, $\forall x \, \varphi$ đúng, nên $\psi$ đúng dưới $s$, và do đó dưới $s(x \mid a)$ với mỗi $a$; chọn một $a \in A$ bất kỳ, phần tử này tồn tại vì $A$ không rỗng. Ngược lại, cho $\varphi \to \psi$ đúng dưới $s(x \mid a)$ với một $a$ nào đó. Nếu $\forall x \, \varphi$ đúng dưới $s$, thì $\varphi$ đúng dưới $s(x \mid a)$, nên $\psi$ đúng dưới $s(x \mid a)$, và do đó dưới $s$.
:::

Quy tắc cho $\forall x \, \varphi \to \psi$ biến $\forall$ thành $\exists$, vì lượng từ nằm trong giả thiết của phép kéo theo, như trong $\neg \forall x \, \varphi \vee \psi$. Một số quy tắc dùng sự kiện miền không rỗng. Trên một miền rỗng, $\forall x \, (\varphi \wedge \psi)$ sẽ đúng còn $\forall x \, \varphi \wedge \psi$ sai khi $\psi$ sai. Đây là một lý do để @def:fol-structure đòi hỏi một miền khác rỗng.

::: theorem thm:fol-prenex (Dạng chuẩn tiền tố)
Mỗi công thức $\varphi$ tương đương logic với một công thức ở dạng chuẩn tiền tố có cùng các biến tự do.
:::

::: proof
Trước hết thay mỗi phần $\psi \leftrightarrow \chi$ bởi $(\psi \to \chi) \wedge (\chi \to \psi)$, công thức tương đương logic với nó theo phần 1 của @prop:fol-valid-examples, và dùng @lem:fol-replacement. Giờ dùng quy nạp theo các công thức không có $\leftrightarrow$. Ở mỗi bước, công thức mới có cùng các biến tự do như công thức cũ.

Một công thức nguyên tử ở dạng chuẩn tiền tố, với tiền tố rỗng. Nếu $\varphi = Q x \, \psi$, và $\psi$ tương đương với công thức dạng tiền tố $\psi^*$, thì $\varphi$ tương đương với $Q x \, \psi^*$ theo @lem:fol-replacement. Nếu biến $x$ xuất hiện trong tiền tố của $\psi^*$, trước hết đổi tên biến ràng buộc bên trong đó theo @prop:fol-renaming; khi đó $Q x \, \psi^*$ ở dạng chuẩn tiền tố. Nếu $\varphi = \neg \psi$ và $\psi$ tương đương với $Q_1 x_1 \cdots Q_n x_n \, \theta$, thì phần 1 của @lem:fol-prenex-rules, áp dụng $n$ lần, chuyển $\neg$ vào trong qua mỗi lượng từ và đổi mỗi $Q_i$.

Cho $\varphi = \psi \circ \chi$ với $\circ$ là một trong $\wedge$, $\vee$ và $\to$, và cho $\psi^*$ và $\chi^*$ là các dạng chuẩn tiền tố của $\psi$ và $\chi$. Theo @prop:fol-renaming, đổi tên các biến ràng buộc của $\psi^*$ và $\chi^*$ thành các biến mới, để không biến ràng buộc nào của công thức này xuất hiện trong công thức kia, và mọi biến ràng buộc đều phân biệt. Giờ cho $\psi^* = Q x \, \psi'$. Khi đó $x \notin \operatorname{FV}(\chi^*)$, nên các phần 2 và 3 của @lem:fol-prenex-rules chuyển $Q x$ lên đầu của $\psi^* \circ \chi^*$, được đổi khi $\circ$ là $\to$. Lặp lại điều này cho mỗi lượng từ của $\psi^*$, và rồi, với phần 2 và phần 4, cho mỗi lượng từ của $\chi^*$. Kết quả ở dạng chuẩn tiền tố.
:::

::: lean thm:fol-prenex
:::

Chứng minh là một thuật toán. @fig:fol-prenex-steps chạy nó trên một công thức.

::: figure fig:fol-prenex-steps {fig=f2-fol-prenex-steps width=0.95}
Dạng chuẩn tiền tố của $\forall x \, R(x, y) \to \neg \exists x \, R(y, x)$, từng bước một. Mỗi dòng tương đương logic với dòng ở trên nó. Các quy tắc, được ghi tên ở bên phải, đẩy $\neg$ vào trong (phần 1) và kéo $\forall x$ ra khỏi giả thiết thành $\exists x$ (phần 3). Rồi chúng đổi tên chữ $x$ ràng buộc thứ hai thành $z$ và kéo $\forall z$ ra khỏi kết luận (phần 4).
:::

Một công thức có nhiều dạng chuẩn tiền tố. Trong @fig:fol-prenex-steps ta có thể kéo $\forall z$ ra trước và được $\forall z \, \exists x \, (R(x, y) \to \neg R(y, z))$. Tiền tố cho một thước đo đầu tiên về độ phức tạp của một công thức. Một công thức dạng tiền tố chỉ có $\forall$ trong tiền tố là *phổ dụng*, và một công thức chỉ có $\exists$ là *tồn tại*. Theo @exr:fol-universal-substructure, một câu phổ dụng đúng trong một cấu trúc thì đúng trong mỗi cấu trúc con.

::: check chk:fol-isomorphism
1. Hãy tìm mọi đẳng cấu từ $(\{0, 1, 2\}, <)$ tới chính nó.
2. Hãy cho một câu đúng trong $(\mathbb{N}, <)$ và sai trong $(\{0, 1, 2, 3\}, <)$, và một câu đúng trong $(\{0, 1, 2, 3\}, <)$ và sai trong $(\mathbb{N}, <)$.
3. Hãy đưa $\exists x \, R(x) \to \exists x \, S(x)$ về dạng chuẩn tiền tố theo hai cách khác nhau.
:::
