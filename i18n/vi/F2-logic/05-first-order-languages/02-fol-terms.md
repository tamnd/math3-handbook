---
title: Ngôn ngữ và hạng thức
source: content/F2-logic/05-first-order-languages/02-fol-terms.md
source_hash: "f1b9933e"
translator: agent
reviewed_by: ""
---

Một công thức bậc nhất là một xâu ký hiệu, như một công thức mệnh đề. Mục này cố định các ký hiệu và định nghĩa loại xâu thứ nhất, các hạng thức. Một hạng thức gọi tên một đối tượng, như $x + y$ hay $S(0)$ trong số học. Mục sau dựng các công thức từ các hạng thức.

## Ký hiệu và ngôn ngữ

Một số ký hiệu giống nhau trong mọi ngôn ngữ bậc nhất. Đó là các ký hiệu logic. Các ký hiệu còn lại phụ thuộc vào chủ đề: số học cần $0$, $+$ và $<$, còn lý thuyết đồ thị cần một ký hiệu cho quan hệ cạnh.

::: definition def:fol-language (Ngôn ngữ bậc nhất)
Các *ký hiệu logic* là:

1. các biến $v_0, v_1, v_2, \dots$, mỗi biến cho một số tự nhiên;
2. hằng $\bot$, các phép nối $\neg$, $\wedge$, $\vee$, $\to$ và $\leftrightarrow$, và các lượng từ $\forall$ và $\exists$;
3. ký hiệu bằng $=$, và hai dấu ngoặc $($ và $)$.

Một **ngôn ngữ bậc nhất** $\mathcal{L}$ là một tập các ký hiệu khác, rời với các ký hiệu logic, thuộc ba loại:

1. các ký hiệu hằng;
2. các ký hiệu hàm, mỗi ký hiệu có một số tự nhiên $n \geq 1$, gọi là *số ngôi* của nó;
3. các ký hiệu quan hệ, mỗi ký hiệu có một số tự nhiên $n \geq 1$, là số ngôi của nó.

Một **ký hiệu hằng**, một **ký hiệu hàm** và một **ký hiệu quan hệ** là các ký hiệu thuộc ba loại này. Một ký hiệu hàm hay quan hệ có số ngôi $n$ là ký hiệu $n$ ngôi; với số ngôi $1$ hay $2$ nó là ký hiệu một ngôi hay hai ngôi.
:::

::: lean def:fol-language
:::

Ta viết $x$, $y$, $z$, $u$ và $w$ cho các biến, như ta đã viết $p$, $q$ và $r$ cho các biến mệnh đề. Mỗi biến là một ký hiệu. Một ký hiệu hằng sẽ gọi tên một đối tượng, một ký hiệu hàm $n$ ngôi gọi tên một phép toán có $n$ đầu vào, và một ký hiệu quan hệ $n$ ngôi gọi tên một quan hệ giữa $n$ đối tượng. Nhưng bản thân ngôn ngữ không cho nghĩa nào. Nó là một danh sách các ký hiệu cùng số ngôi của chúng, và @sec:fol-structures thêm nghĩa vào.

Ký hiệu bằng là một ký hiệu logic, và nó sẽ luôn có nghĩa là phép bằng nhau. Một ký hiệu quan hệ cũng được gọi là một ký hiệu vị từ, vì một ký hiệu quan hệ một ngôi đại diện cho một vị từ (@def:predicate).

::: example ex:fol-languages (Một số ngôn ngữ)
1. Ngôn ngữ của số học $\mathcal{L}_{\mathrm{ar}} = \{0, S, +, \cdot, <\}$: một ký hiệu hằng $0$, một ký hiệu hàm một ngôi $S$ (cho “hàm kế tiếp”, ánh xạ $n \mapsto n + 1$), các ký hiệu hàm hai ngôi $+$ và $\cdot$, và một ký hiệu quan hệ hai ngôi $<$.
2. Ngôn ngữ của thứ tự $\{<\}$, với một ký hiệu quan hệ hai ngôi.
3. Ngôn ngữ của đồ thị $\{E\}$, với một ký hiệu quan hệ hai ngôi $E$ cho các cạnh.
4. Ngôn ngữ của nhóm $\{e, \cdot\}$, với một ký hiệu hằng $e$ và một ký hiệu hàm hai ngôi $\cdot$.
5. Ngôn ngữ nhỏ $\{c, f, R\}$, với một ký hiệu hằng $c$, một ký hiệu hàm một ngôi $f$ và một ký hiệu quan hệ hai ngôi $R$. Ta dùng nó cho các ví dụ không có nghĩa cố định.
6. Ngôn ngữ rỗng $\varnothing$. Các công thức của nó vẫn có thể dùng $=$.
:::

Một ngôn ngữ có thể vô hạn, chẳng hạn một ngôn ngữ có một ký hiệu hằng $c_r$ cho mỗi số thực $r$. Chương 7 dùng các ngôn ngữ như vậy. Trong chương này không điều gì phụ thuộc vào cỡ của ngôn ngữ.

## Hạng thức

Một hạng thức là một xâu được dựng từ các biến và các ký hiệu hằng bằng các ký hiệu hàm. Dạng chính thức đặt mỗi ký hiệu hàm trước các đối số của nó, không có dấu ngoặc, như ký pháp Ba Lan của @ex:plf-polish đã làm với các phép nối.

::: definition def:fol-term (Hạng thức)
Cho $\mathcal{L}$ là một ngôn ngữ. Một *dãy cấu tạo hạng thức* là một dãy hữu hạn các xâu $\tau_1, \dots, \tau_m$ trong đó mỗi $\tau_k$ là

1. một biến hoặc một ký hiệu hằng của $\mathcal{L}$, hoặc
2. $f \tau_{i_1} \tau_{i_2} \cdots \tau_{i_n}$ với một ký hiệu hàm $n$ ngôi $f$ của $\mathcal{L}$ và các chỉ số $i_1, \dots, i_n < k$.

Một **hạng thức** của $\mathcal{L}$ là xâu cuối cùng của một dãy cấu tạo hạng thức nào đó.
:::

::: lean def:fol-term
:::

Như với công thức, mỗi xâu trong một dãy cấu tạo hạng thức là một hạng thức. Mỗi hạng thức là một biến, một ký hiệu hằng, hoặc $f t_1 \cdots t_n$ với một $f$ có $n$ ngôi và các hạng thức ngắn hơn $t_1, \dots, t_n$. Ngược lại, các xâu này là hạng thức. Vậy tập các hạng thức là tập xâu nhỏ nhất chứa các biến và các ký hiệu hằng và đóng với các ký hiệu hàm. Một hạng thức không có biến là một *hạng thức đóng*.

::: example ex:fol-term (Một hạng thức của số học)
Trong $\mathcal{L}_{\mathrm{ar}}$ xâu $\cdot + x S 0 y$ là một hạng thức, nhờ dãy cấu tạo
$$
x, \quad 0, \quad S0, \quad + x S 0, \quad y, \quad \cdot + x S 0 y .
$$
Trong ký pháp thông thường, hạng thức này là $(x + S(0)) \cdot y$. Các xâu $S 0 0$, $+ x$ và $x y$ không phải là hạng thức: mỗi xâu có số đối số sai so với ký hiệu đầu của nó, hoặc có nhiều hơn một ký hiệu mà không có ký hiệu hàm nào ở đầu.
:::

Dạng chính thức không có dấu ngoặc, nhưng khó đọc. Khi viết về các hạng thức, ta dùng ký pháp thông thường: $f(t_1, \dots, t_n)$ cho $f t_1 \cdots t_n$, và $t_1 + t_2$ và $t_1 \cdot t_2$ cho một ký hiệu hai ngôi không phải là chữ cái, với dấu ngoặc ở nơi cần. Đây là một quy ước về cách ta viết, như việc bỏ các dấu ngoặc ngoài cùng ở Chương 1. Bản thân hạng thức là xâu ở dạng Ba Lan.

## Tính đọc duy nhất của hạng thức

Một hạng thức phải được đọc theo đúng một cách, nếu không giá trị của nó trong một cấu trúc sẽ không được xác định. Chương 1 chứng minh điều này cho công thức bằng cách đếm dấu ngoặc (@thm:plf-unique-readability). Hạng thức không có dấu ngoặc, nên ta đếm số ngôi. Cho mỗi ký hiệu một *trọng số*: một biến và một ký hiệu hằng có trọng số $1$, và một ký hiệu hàm $n$ ngôi có trọng số $1 - n$. Trọng số của một xâu là tổng các trọng số của các ký hiệu của nó.

::: lemma lem:fol-term-weight (Trọng số của hạng thức)
Mỗi hạng thức có trọng số $1$, và mỗi đoạn đầu thực sự khác rỗng của một hạng thức có trọng số không quá $0$.
:::

::: proof
Quy nạp theo hạng thức, như trong @thm:plf-induction-formulas. Một biến hay một ký hiệu hằng có trọng số $1$, và nó không có đoạn đầu thực sự khác rỗng nào. Cho $t = f t_1 \cdots t_n$, và giả sử khẳng định đúng với $t_1, \dots, t_n$. Khi đó $t$ có trọng số $(1 - n) + n \cdot 1 = 1$. Một đoạn đầu thực sự khác rỗng của $t$ là $f t_1 \cdots t_{i - 1} u$ với một $i$ nào đó thỏa $1 \leq i \leq n$ và một đoạn đầu $u$ nào đó của $t_i$, với $u \neq t_n$ khi $i = n$. Nếu $u$ rỗng hoặc là một đoạn đầu thực sự của $t_i$, thì $u$ có trọng số không quá $0$, và đoạn đó có trọng số không quá $(1 - n) + (i - 1) + 0 = i - n \leq 0$. Nếu $u = t_i$, thì $i < n$, và đoạn đó có trọng số $(1 - n) + i \leq 0$.
:::

::: corollary cor:fol-term-no-prefix (Không hạng thức nào mở đầu một hạng thức khác)
Không hạng thức nào là một đoạn đầu thực sự của một hạng thức khác.
:::

::: proof
Một hạng thức có trọng số $1$, và một đoạn đầu thực sự khác rỗng của một hạng thức có trọng số không quá $0$.
:::

::: theorem thm:fol-unique-readability (Tính đọc duy nhất của hạng thức)
Mỗi hạng thức $t$ có đúng một trong các dạng: một biến, một ký hiệu hằng, hoặc $f t_1 \cdots t_n$ với một ký hiệu hàm $n$ ngôi $f$ và các hạng thức $t_1, \dots, t_n$. Trong trường hợp cuối, $f$ và các hạng thức $t_1, \dots, t_n$ được xác định bởi $t$.
:::

::: proof
Ký hiệu đầu tiên của $t$ quyết định dạng, và trong trường hợp cuối nó là $f$. Giả sử $f t_1 \cdots t_n = f u_1 \cdots u_n$ với các hạng thức $t_i$ và $u_i$. Bỏ $f$ đi: các xâu $t_1 \cdots t_n$ và $u_1 \cdots u_n$ bằng nhau. Khi đó một trong hai hạng thức $t_1$ và $u_1$ là một đoạn đầu của hạng thức kia, nên $t_1 = u_1$ theo @cor:fol-term-no-prefix. Bỏ $t_1$ khỏi cả hai xâu và lặp lại lập luận cho $t_2$ và $u_2$, cứ thế cho tới $t_n = u_n$.
:::

::: lean thm:fol-unique-readability
:::

Vậy mỗi hạng thức có một cây cấu tạo, như mỗi công thức mệnh đề có một cây theo @cor:plf-unique-tree. Các lá là các biến và các ký hiệu hằng, và mỗi nút trong là một ký hiệu hàm với một nút con cho mỗi đối số. @fig:fol-term-tree cho thấy cây của hạng thức trong @ex:fol-term.

::: figure fig:fol-term-tree {fig=f2-fol-term-tree width=0.85}
Cây cấu tạo của hạng thức $\cdot + x S 0 y$, tức là $(x + S(0)) \cdot y$. Mỗi nút trong là một ký hiệu hàm, với một nút con cho mỗi đối số. Cạnh mỗi ký hiệu là trọng số của nó, và bảng bên phải liệt kê các ký hiệu của xâu cùng trọng số của chúng và các tổng dồn. Các trọng số của cả xâu cộng lại bằng $1$, và các trọng số của mỗi đoạn đầu thực sự cộng lại không quá $0$.
:::

Tính đọc duy nhất cho phép định nghĩa bằng đệ quy theo hạng thức, với cùng chứng minh như @thm:plf-recursion-formulas. Chẳng hạn, tập $\operatorname{var}(t)$ các biến của một hạng thức $t$ là $\{x\}$ với một biến $x$, là $\varnothing$ với một ký hiệu hằng, và là $\operatorname{var}(t_1) \cup \dots \cup \operatorname{var}(t_n)$ với $f t_1 \cdots t_n$. Giá trị của một hạng thức trong một cấu trúc (@prop:fol-term-value) và phép thế một hạng thức cho một biến (@def:fol-term-substitution) được định nghĩa theo cùng cách.

Một chương trình lưu một hạng thức dưới dạng cây của nó, không phải dưới dạng xâu. Gói examples/F2/fol có một kiểu `Term` gồm một tên biến, hoặc một ký hiệu hàm với một danh sách các hạng thức đối số. Ở đó một ký hiệu hằng là một ký hiệu hàm không có đối số. Hàm `Vars` tính $\operatorname{var}(t)$ bằng phép đệ quy ở trên, và `String` in hạng thức ra theo ký pháp thông thường.

::: check chk:fol-terms
1. Trong $\mathcal{L}_{\mathrm{ar}}$, hãy viết $S(x + S(S(0))) \cdot (y + 0)$ ở dạng Ba Lan, và cho biết trọng số của nó.
2. Xâu nào trong các xâu sau là hạng thức của $\mathcal{L}_{\mathrm{ar}}$: $+ + x y z$, $+ x + y$, $S S S 0$, $\cdot 0$?
3. Một hạng thức có $k$ ký hiệu hàm hai ngôi, không có ký hiệu hàm nào khác, và không có ký hiệu hằng nào. Nó có bao nhiêu biến, tính cả lặp lại?
:::
