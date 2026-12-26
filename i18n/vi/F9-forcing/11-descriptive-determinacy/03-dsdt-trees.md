---
title: "Cây cho các tập giải tích"
source: content/F9-forcing/11-descriptive-determinacy/03-dsdt-trees.md
source_hash: "e9198d70"
translator: agent
reviewed_by: ""
---

Một tập giải tích được cho bởi một cây. Vậy các câu hỏi về tập đó trở thành các câu hỏi về những dãy hữu hạn. Mục này dùng ZF với tiên đề chọn đếm được.

## Cây trên một điểm

Cho $T$ là một cây trên $\omega \times \omega$. Với $x \in \mathcal{N}$, ta chỉ giữ lại những tọa độ thứ hai khớp với $x$:

$$ T_x = \{t \in \omega^{<\omega} : (x \restriction \operatorname{len}(t), \, t) \in T\} . $$ {#eq:dsdt-section-tree}

Đây là một cây trên $\omega$. Một cây được gọi là *bị chặn dưới tốt* nếu nó không có nhánh nào. Điều này cũng có nghĩa là quan hệ “$t$ mở rộng thực sự $s$” trên cây là bị chặn dưới tốt: một chuỗi vô hạn các dãy, mỗi dãy mở rộng dãy trước, chính là một nhánh.

::: lemma lem:dsdt-tree-form (Dạng chuẩn)
Một tập $A \subseteq \mathcal{N}$ là $\Sigma^1_1(a)$ khi và chỉ khi có một cây $T$ trên $\omega \times \omega$ quyết định được từ $a$ sao cho
$$ x \in A \iff T_x \text{ có một nhánh} . $$ {#eq:dsdt-tree-form}
Vậy $A$ là $\Pi^1_1(a)$ khi và chỉ khi có một cây như vậy với tính chất: $x \in A$ khi và chỉ khi $T_x$ bị chặn dưới tốt. Với các lớp chữ đậm, điều tương tự đúng với các cây tùy ý.
:::

::: proof
Một số thực $y$ là một nhánh của $T_x$ khi và chỉ khi $(x \restriction n, y \restriction n) \in T$ với mọi $n$, tức là khi và chỉ khi $(x, y) \in [T]$. Đây chính là @def:dsdt-lightface.
:::

::: example ex:dsdt-trees (Hai cây)
*Một tập đóng.* Cho $F \subseteq \mathcal{C}$ là tập các dãy bit không có hai bit $1$ liên tiếp. Chỉ cần nhìn hữu hạn bit là thấy được một dãy không thuộc $F$, nên $F$ là tập đóng. Cây của $F$ gồm các dãy hữu hạn không có khối $1, 1$. Trên các tầng từ $0$ đến $4$, cây có $1, 2, 3, 5, 8$ đỉnh. Đây là các số Fibonacci: một đỉnh kết thúc bằng $0$ có hai con, và một đỉnh kết thúc bằng $1$ có một con.

*Vô hạn bit $1$.* Tập $P$ trong @ex:dsdt-infinitely-many không phải là tập đóng. Ta cần các nhân chứng. Cho $y$ là một danh sách những vị trí có bit $1$: $y_0 < y_1 < \dots$ và $x(y_i) = 1$ với mọi $i$. Cây $T$ chứa một cặp $(s, t)$ có độ dài $n$ nếu $t_0 < t_1 < \dots < t_{n - 1}$, và $s(t_i) = 1$ với mỗi $i$ mà $t_i < n$. Nếu $x$ có vô hạn bit $1$, thì $T_x$ có một nhánh. Nếu $x$ không có bit $1$ nào sau vị trí $m$, thì $T_x$ không có nhánh $y$ nào, vì $y_{m + 1} > m$ và khẳng định rằng vị trí này có bit $1$ là sai. Nhưng $T_x$ vô hạn. Cây này chứa $(n, n + 1, \dots, 2n - 1)$ với mỗi $n$, vì ở độ dài $n$ các khẳng định này chưa được kiểm tra. Vậy cây trên một điểm nằm ngoài $P$ có thể có các đỉnh dài tùy ý mà vẫn bị chặn dưới tốt.
:::

## Cây bị chặn dưới tốt và thứ tự tốt

Ta có thể biến các cây bị chặn dưới tốt thành các thứ tự tốt. Với $s, t \in \omega^{<\omega}$, đặt $s <_{\mathrm{KB}} t$ nếu $s$ mở rộng thực sự $t$, hoặc nếu $s$ và $t$ khác nhau ở một vị trí $i < \operatorname{len}(s), \operatorname{len}(t)$ nào đó và $s_i < t_i$ ở vị trí đầu tiên như vậy. Đây là *thứ tự Kleene-Brouwer*. Nó là một thứ tự tuyến tính của $\omega^{<\omega}$. Dãy rỗng là phần tử lớn nhất.

::: lemma lem:dsdt-kb (Kleene và Brouwer)
Một cây $T$ trên $\omega$ là bị chặn dưới tốt khi và chỉ khi $<_{\mathrm{KB}}$ là một thứ tự tốt của $T$.
:::

::: proof
Nếu $x$ là một nhánh, thì $x \restriction 0, x \restriction 1, \dots$ là một dãy giảm. Ngược lại, cho $t^0 >_{\mathrm{KB}} t^1 >_{\mathrm{KB}} \dots$ trong $T$. Kể từ $t^1$, các dãy đều khác rỗng, và số hạng đầu tiên của chúng không tăng. Vậy từ một lúc nào đó, số hạng đầu tiên không đổi, gọi nó là $x_0$. Sau lúc này, nhiều nhất một trong các dãy chính là $(x_0)$. Vậy từ một lúc nào đó, các số hạng thứ hai tồn tại, chúng không tăng, và trở thành không đổi, gọi giá trị đó là $x_1$. Ta tiếp tục như vậy. Với mỗi $n$, trừ hữu hạn dãy, mọi dãy $t^i$ đều mở rộng $(x_0, \dots, x_{n - 1})$, nên dãy này thuộc $T$. Vậy $x$ là một nhánh của $T$.
:::

::: proposition prop:dsdt-wo (Mã của các thứ tự tốt)
Với $x \in \mathcal{N}$, cho $m <_x n$ có nghĩa là $x(\langle m, n \rangle) = 1$. Tập
$$ \mathrm{WO} = \{x \in \mathcal{N} : \ <_x \text{ là một thứ tự tốt của } \omega\} $$ {#eq:dsdt-wo}
là $\Pi^1_1$. Mỗi tập số thực đối giải tích là $f^{-1}(\mathrm{WO})$ với một hàm liên tục $f : \mathcal{N} \to \mathcal{N}$ nào đó. Vậy $\mathrm{WO}$ không là tập giải tích, và nó không là tập Borel.
:::

::: proof
Phát biểu “$<_x$ là một thứ tự tuyến tính của $\omega$” là số học. Thứ tự này là một thứ tự tốt nếu hơn nữa với mọi $y \in \mathcal{N}$ có một $n$ sao cho $y(n + 1) <_x y(n)$ là sai. Theo @prop:dsdt-closure, điều này là $\Pi^1_1$.

Cho $A$ là tập đối giải tích, với cây $T$ lấy từ @lem:dsdt-tree-form. Cho $s_0, s_1, \dots$ là một danh sách không lặp của $\omega^{<\omega}$. Với $x \in \mathcal{N}$, ta sắp thứ tự $\omega$ như sau: trước hết là các số $m$ với $s_m \in T_x$, theo thứ tự $<_{\mathrm{KB}}$ của các dãy $s_m$. Sau chúng là mọi số còn lại theo thứ tự thông thường. Cho $f(x)$ là mã của thứ tự này. Đó là một thứ tự tốt khi và chỉ khi $T_x$ bị chặn dưới tốt, tức là khi và chỉ khi $x \in A$. Để tìm một giá trị của $f(x)$, ta chỉ cần hữu hạn số hạng của $x$, nên $f$ liên tục.

Nếu $\mathrm{WO}$ là tập giải tích, thì mỗi tập đối giải tích sẽ là tập giải tích. Nhưng phần bù của tập $D$ trong @thm:dsdt-analytic-not-borel thì không.
:::

Vậy tập tự nhiên này phức tạp đến mức tối đa mà một tập đối giải tích có thể đạt tới.

## Tách

Giữa hai tập giải tích rời nhau luôn có một tập Borel (@fig:dsdt-separation).

::: theorem thm:dsdt-lusin-separation (Định lý tách của Lusin)
Cho $A$ và $B$ là hai tập số thực giải tích rời nhau. Khi đó có một tập Borel $C$ sao cho $A \subseteq C$ và $B \cap C = \emptyset$.
:::

::: proof
Ta nói rằng $C$ *tách* $A'$ khỏi $B'$ nếu $A' \subseteq C$ và $B' \cap C = \emptyset$. Cho $S$ và $T$ là các cây của $A$ và $B$ như trong @lem:dsdt-tree-form. Với $(s, u) \in \omega^{<\omega} \times \omega^{<\omega}$ gồm hai dãy cùng độ dài, cho $A_{s, u}$ là tập các $x \in [s]$ mà có một nhánh $(x, y)$ của $S$ với $u \subseteq y$. Ta định nghĩa $B_{s, u}$ theo cùng cách với $T$.

*Các mẩu.* Giả sử $A' = \bigcup_i A'_i$ và $B' = \bigcup_j B'_j$ là các hợp đếm được, và với mọi $i, j$ có một tập Borel $C_{i, j}$ tách $A'_i$ khỏi $B'_j$. Khi đó $\bigcup_i \bigcap_j C_{i, j}$ tách $A'$ khỏi $B'$. Vậy nếu không có tập Borel nào tách $A'$ khỏi $B'$, thì có một $A'_i$ và một $B'_j$ sao cho không có tập Borel nào tách $A'_i$ khỏi $B'_j$.

*Hai nhánh.* Giả sử không có tập Borel nào tách $A$ khỏi $B$. Ta có $A = A_{\emptyset, \emptyset}$, và $A_{s, u}$ là hợp của các tập $A_{s^\frown k, u^\frown m}$ với $k, m \in \omega$. Điều tương tự đúng với $B$. Vậy từng bước một, ta tìm được $x, y, x', y' \in \mathcal{N}$ sao cho với mỗi $n$, không có tập Borel nào tách $A_{x \restriction n, y \restriction n}$ khỏi $B_{x' \restriction n, y' \restriction n}$. Không mẩu nào trong số này rỗng, vì nếu có thì $\emptyset$ hoặc $\mathcal{N}$ đã tách chúng. Một mẩu $A_{s, u}$ khác rỗng thì có $(s, u) \in S$. Vậy $(x, y)$ là một nhánh của $S$, và $x \in A$. Tương tự, $x' \in B$.

*Kết thúc.* Vì $A \cap B = \emptyset$, ta có $x \ne x'$. Cho $n$ đủ lớn để $x \restriction n \ne x' \restriction n$. Khi đó tập vừa đóng vừa mở $[x \restriction n]$ tách $A_{x \restriction n, y \restriction n}$ khỏi $B_{x' \restriction n, y' \restriction n}$. Đây là một mâu thuẫn.
:::

::: figure fig:dsdt-separation {fig=f9-dsdt-separation width=0.85}
Một tập Borel $C$ (nét đứt) với $A$ nằm trong và $B$ nằm ngoài. Nếu không có một $C$ như vậy, hai dãy mẩu sẽ co lại về hai điểm $x \ne x'$. Nhưng các tập cơ sở rời nhau (nét chấm) tách được các mẩu nhỏ.
:::

::: theorem thm:dsdt-suslin (Định lý Suslin)
Một tập số thực là tập Borel khi và chỉ khi nó vừa là tập giải tích vừa là tập đối giải tích.
:::

::: proof
Một tập Borel là $\boldsymbol{\Delta}^1_1$ theo @prop:dsdt-closure. Cho $A$ và phần bù của $A$ đều là tập giải tích. Một tập Borel $C$ tách $A$ khỏi phần bù của $A$ thì nhận $A$ làm tập con và không chứa điểm nào của phần bù. Vậy $C = A$.
:::

Đây là **định lý Suslin**. Mô tả một tập bằng đếm được bước đi từ dưới lên cũng chính là có hai phép tìm nhân chứng, một cho câu trả lời “có” và một cho câu trả lời “không”. Hãy so sánh với các tập tính được: một tập số là tính được khi và chỉ khi cả tập đó lẫn phần bù của nó đều có thể được liệt kê bằng chương trình.

## Tập hoàn hảo

Một tập $P \subseteq \mathcal{N}$ là *hoàn hảo* nếu nó đóng, khác rỗng và không có điểm cô lập. Một tập số thực có **tính chất tập hoàn hảo** nếu nó đếm được hoặc có một tập con hoàn hảo.

Cho $f : \mathcal{C} \to \mathcal{N}$ là một đơn ánh liên tục. Không gian $\mathcal{C}$ là compact (@thm:tych-cantor-cube). Vậy $f$ là một phép đồng phôi từ $\mathcal{C}$ lên một tập đóng, và tập này là hoàn hảo. Ngược lại, mỗi tập hoàn hảo chứa một ảnh như vậy làm tập con, vì ta có thể chia mỗi mẩu $P \cap [s]$ thành hai mẩu nhỏ hơn, hết lần này đến lần khác. Vậy một tập có một tập con hoàn hảo thì có $2^{\aleph_0}$ phần tử.

::: theorem thm:dsdt-perfect-set (Định lý về tập hoàn hảo)
Mỗi tập số thực giải tích không đếm được có một tập con hoàn hảo.
:::

::: proof
Cho $A$ là tập không đếm được, với một cây $T$ và các mẩu $A_{s, u}$ của chứng minh trên. Một đỉnh $(s, u) \in T$ là *lớn* nếu $A_{s, u}$ không đếm được. Đỉnh rỗng là đỉnh lớn.

*Rẽ đôi.* Cho $(s, u)$ là một đỉnh lớn. Ta chỉ ra rằng có hai đỉnh lớn $(s', u')$ và $(s'', u'')$ cùng độ dài mở rộng nó, với $s' \ne s''$. Chỉ có đếm được đỉnh. Vậy hợp $N$ của mọi mẩu đếm được $A_{t, v}$ là đếm được. Vì $A_{s, u}$ không đếm được, có hai điểm khác nhau $x, x'$ trong $A_{s, u} \setminus N$. Cho $(x, y)$ và $(x', y')$ là hai nhánh của $T$ với $u \subseteq y$ và $u \subseteq y'$. Cho $n > \operatorname{len}(s)$ đủ lớn để $x \restriction n \ne x' \restriction n$. Đỉnh $(x \restriction n, y \restriction n)$ là đỉnh lớn, vì mẩu của nó chứa $x$ và $x \notin N$. Điều tương tự đúng với $(x' \restriction n, y' \restriction n)$.

*Cây hoàn hảo* (@fig:dsdt-perfect). Ta chọn các đỉnh lớn $p_e = (s_e, u_e)$ cho mọi dãy bit hữu hạn $e$. Cho $p_\emptyset$ là đỉnh rỗng. Nếu đã có $p_e$, cho $p_{e^\frown 0}$ và $p_{e^\frown 1}$ là cặp đầu tiên làm $p_e$ rẽ đôi như trên, trong một danh sách cố định của mọi cặp đỉnh. Với $z \in \mathcal{C}$, trong dãy các đỉnh $p_{z \restriction n}$, đỉnh sau mở rộng đỉnh trước, và hợp của chúng là một nhánh $(x, y)$ của $T$. Đặt $f(z) = x$. Vậy $f(z) \in A$. Nếu $z$ và $z'$ khác nhau lần đầu ở vị trí $n$, thì $s_{z \restriction (n + 1)}$ và $s_{z' \restriction (n + 1)}$ là hai dãy khác nhau có cùng độ dài, nên $f(z) \ne f(z')$. Khi biết $n$ bit đầu tiên của $z$, ta biết ít nhất $n$ số hạng của $f(z)$, nên $f$ liên tục. Vậy $f(\mathcal{C})$ là một tập con hoàn hảo của $A$.
:::

::: figure fig:dsdt-perfect {fig=f9-dsdt-perfect width=0.85}
Một cây hoàn hảo trong cái bóng. Mỗi đỉnh lớn rẽ thành hai đỉnh lớn có tọa độ thứ nhất khác nhau. Các đỉnh mảnh có mẩu đếm được, và chứng minh không bao giờ đi vào chúng.
:::

Vậy không có tập giải tích nào là một phản ví dụ cho giả thuyết continuum.

::: check chk:dsdt-trees
1. Hãy vẽ cây của tập đóng $\{x \in \mathcal{C} : x_{n + 1} \ge x_n \text{ với mọi } n\}$ đến tầng $3$. Tầng $n$ có bao nhiêu đỉnh?
2. Hãy sắp xếp các dãy $(0)$, $(0, 5)$, $(1)$, $(0, 2, 7)$ và $\emptyset$ theo thứ tự $<_{\mathrm{KB}}$.
3. Cho $A$ và $B$ là hai tập đối giải tích rời nhau. Bước nào trong chứng minh của @thm:dsdt-lusin-separation không còn đúng cho chúng?
4. Trong chứng minh của @thm:dsdt-perfect-set, ta dùng ở đâu việc hợp đếm được của các tập đếm được là đếm được?
:::
