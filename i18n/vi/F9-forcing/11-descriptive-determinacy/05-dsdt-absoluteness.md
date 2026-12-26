---
title: "Điều mà forcing không thể thay đổi"
source: content/F9-forcing/11-descriptive-determinacy/05-dsdt-absoluteness.md
source_hash: "379c3ed2"
translator: agent
reviewed_by: ""
---

Forcing thay đổi giá trị của $2^{\aleph_0}$. Forcing có thể bác bỏ cả giả thuyết Riemann không? Mục này chỉ ra rằng không thể. Mục này dùng ZF, và nói rõ ở những chỗ dùng tiên đề chọn.

## Một lượng từ trên các số thực

Cho $M$ là một lớp bắc cầu mà trong đó các tiên đề của ZF, trừ tiên đề tập lũy thừa, là đúng, và cho $a \in M$ là một số thực. Khi đó $\omega \in M$. Một phép tính của một chương trình là một đối tượng hữu hạn, nên một người trong $M$ nhận được cùng các kết quả như ta. Các lượng từ trên các số chạy trên cùng một tập $\omega$. Vậy một phát biểu số học về các số thực thuộc $M$ là đúng trong $M$ khi và chỉ khi nó đúng trong $\mathbf{V}$. Đây là trường hợp dễ của tính tuyệt đối (@cor:absm-sigma-one).

Lượng từ “có một số thực $y$” thì khác. Trong $M$, lượng từ này chỉ chạy trên $\mathcal{N} \cap M$, và tập này có thể đếm được. Liệu có khi nào một nhân chứng $y$ nằm ngoài $M$ không?

::: theorem thm:dsdt-mostowski (Mostowski: một lượng từ là tuyệt đối)
Cho $M$ là một lớp bắc cầu mà trong đó các tiên đề của ZF, trừ tiên đề tập lũy thừa, là đúng, và cho $a, x \in M$ là các số thực. Cho $A$ là một tập $\Sigma^1_1(a)$ hoặc một tập $\Pi^1_1(a)$, cho bởi một chương trình. Khi đó “$x \in A$” đúng trong $M$ khi và chỉ khi $x \in A$.
:::

::: proof
Cho $T$ là cây của $A$ (@lem:dsdt-tree-form). Một chương trình quyết định $T_x$ từ $x$ và $a$, nên $T_x \in M$, và $M$ tính ra cùng cây đó. Theo @prop:absm-well-founded, phát biểu “$T_x$ bị chặn dưới tốt” đúng trong $M$ khi và chỉ khi nó đúng trong $\mathbf{V}$. Một cây trên $\omega$ không bị chặn dưới tốt thì có một nhánh: ta luôn lấy số tiếp theo nhỏ nhất sao cho phần còn lại của cây vẫn không bị chặn dưới tốt. Đây là một chứng minh trong ZF không dùng tiên đề tập lũy thừa, nên nó cũng đúng trong $M$. Vậy $T_x$ có một nhánh trong $M$ khi và chỉ khi nó có một nhánh trong $\mathbf{V}$.
:::

Nếu có một nhân chứng $y$ ở đâu đó, thì cũng có một nhân chứng trong $M$. Đó có thể là một nhân chứng khác. Ở đây, và cả trong định lý tiếp theo, chỉ cần một *danh sách hữu hạn* các tiên đề là đủ. Danh sách này chỉ cần gồm những trường hợp của các tiên đề mà hai chứng minh dùng đến (@rem:absm-finite-list).

## Hai lượng từ

Cho $A$ là tập $\Sigma^1_2(a)$. Theo dạng chuẩn của các tập đối giải tích, có một cây $T$ trên $\omega \times \omega \times \omega$ quyết định được từ $a$ với

$$ x \in A \iff \text{có một } y \in \mathcal{N} \text{ sao cho } T_{x, y} \text{ bị chặn dưới tốt} , $$ {#eq:dsdt-sigma-two}

trong đó $T_{x, y}$ là tập các $t$ với $(x \restriction \operatorname{len}(t), y \restriction \operatorname{len}(t), t) \in T$. Tập $T_{x, y}$ là một cây trên $\omega$. Để nói rằng cây này bị chặn dưới tốt, ta lại cần mọi số thực. Mẹo ở đây là dùng một nhân chứng cho cả điều này: một ánh xạ từ cây vào các số thứ tự, cho giá trị nhỏ hơn ở các đỉnh dài hơn. Một ánh xạ như vậy là một dãy số thứ tự. Vậy ta có thể tìm $y$ và ánh xạ này *cùng một lúc* trong một cây (@fig:dsdt-shoenfield).

Cho $t_0, t_1, t_2, \dots$ là một danh sách tính được, không lặp, của $\omega^{<\omega}$, sao cho $\operatorname{len}(t_i) \le i$ với mọi $i$. Cho $\delta \ge 1$ là một số thứ tự. Cây $S^\delta_x$ trên $\omega \times \delta$ chứa một cặp dãy $(u, h)$ có cùng độ dài $n$ nếu

$$ h(i) < h(j) \quad \text{với mọi } i, j < n \text{ sao cho } t_i, t_j \in T_{x, u} \text{ và } t_i \text{ mở rộng thực sự } t_j . $$ {#eq:dsdt-shoenfield-tree}

Ở đây “$t_i \in T_{x, u}$” có nghĩa là $(x \restriction \operatorname{len}(t_i), u \restriction \operatorname{len}(t_i), t_i) \in T$. Cách viết này có nghĩa, vì $\operatorname{len}(t_i) \le i < n$.

::: figure fig:dsdt-shoenfield {fig=f9-dsdt-shoenfield width=0.95}
Cây trên các số thứ tự. Bên trái: một phần hữu hạn của một cây bị chặn dưới tốt $T_{x, y}$, với tên $t_i$ của các đỉnh. Bên phải: cũng các đỉnh đó, vẽ ở độ cao ứng với số thứ tự $h(i)$ của chúng. Một nhánh của $S^\delta_x$ ghi lại $y$ và tất cả các số thứ tự này.
:::

::: lemma lem:dsdt-shoenfield-tree (Các nhánh của cây mới)
1. Nếu $(y, h)$ là một nhánh của $S^\delta_x$, thì $T_{x, y}$ bị chặn dưới tốt.
2. Nếu $T_{x, y}$ bị chặn dưới tốt và mọi hạng của nó đều nhỏ hơn $\delta$, thì có một $h$ sao cho $(y, h)$ là một nhánh của $S^\delta_x$.
:::

::: proof
1. Một nhánh vô hạn của $T_{x, y}$ sẽ cho một dãy vô hạn giảm các số thứ tự $h(i)$.
2. Cho $h(i)$ là hạng của $t_i$ trong $T_{x, y}$, tức là số thứ tự nhỏ nhất lớn hơn hạng của mọi mở rộng thực sự của $t_i$ trong $T_{x, y}$. Nếu $t_i \notin T_{x, y}$, đặt $h(i) = 0$.
:::

::: theorem thm:dsdt-shoenfield (Shoenfield)
Cho $M \subseteq N$ là hai lớp bắc cầu mà trong đó các tiên đề của ZF, trừ tiên đề tập lũy thừa, là đúng. Giả sử mỗi số thứ tự đếm được trong $N$ đều là một phần tử của $M$. Cho $a, x \in M$ là các số thực, và cho $A$ là một tập $\Sigma^1_2(a)$ hoặc một tập $\Pi^1_2(a)$, cho bởi một chương trình. Khi đó “$x \in A$” đúng trong $M$ khi và chỉ khi nó đúng trong $N$.
:::

::: proof
Chỉ cần xét một tập $\Sigma^1_2(a)$ là $A$. Cho $T$ là cây của tập này trong @eq:dsdt-sigma-two.

*Từ $M$ lên $N$.* Cho $y \in M$ là một nhân chứng trong $M$. Vậy “$T_{x, y}$ bị chặn dưới tốt” đúng trong $M$. Theo @prop:absm-well-founded, phát biểu này đúng trong $\mathbf{V}$, và do đó cũng đúng trong $N$. Vậy $y$ là một nhân chứng trong $N$.

*Từ $N$ xuống $M$.* Cho $y \in N$ sao cho $T_{x, y}$ bị chặn dưới tốt. Ta làm việc trong $N$. Các hạng của những đỉnh của $T_{x, y}$ tạo thành một số thứ tự $\delta$: cùng với mỗi hạng, mọi số thứ tự nhỏ hơn cũng xuất hiện như một hạng. (Ta lấy $\delta = 1$ nếu cây rỗng.) Cây này đếm được, nên $\delta$ đếm được trong $N$. Theo @lem:dsdt-shoenfield-tree, cây $S^\delta_x$ có một nhánh.

Theo giả thiết, $\delta \in M$. Vậy $S^\delta_x \in M$, vì $M$ có thể tạo ra tập các dãy hữu hạn này từ $x$, $a$ và $\delta$ với cùng một kết quả. Cây này có một nhánh trong $N$, nên nó không bị chặn dưới tốt. Theo @prop:absm-well-founded, điều này cũng đúng trong $M$. Các đỉnh là những dãy hữu hạn gồm các phần tử của một tập được sắp thứ tự tốt. Vậy trong $M$ ta tìm được một nhánh nếu ta luôn lấy bước tiếp theo nhỏ nhất có thể sao cho phần còn lại của cây vẫn không bị chặn dưới tốt. Cho $(y', h')$ là nhánh này. Khi đó $y' \in M$, và theo @lem:dsdt-shoenfield-tree trong $M$, cây $T_{x, y'}$ bị chặn dưới tốt trong $M$. Vậy $y'$ là một nhân chứng trong $M$.
:::

Kết quả này được gọi là **tính tuyệt đối Shoenfield**. Người trong $M$ không biết $y$. Nhưng người đó có số thứ tự $\delta$, nên có thể tìm trong cây $S^\delta_x$, và tìm được một nhân chứng *khác* là $y'$.

Giả thiết về các số thứ tự đúng trong hai trường hợp mà ta luôn gặp:

- $N = \mathbf{V}$ và $M$ là một mô hình trong, ví dụ $M = \mathbf{L}$;
- $M$ là một mô hình bắc cầu đếm được và $N = M[G]$, vì $M$ và $M[G]$ có cùng các số thứ tự.

Giả thiết này không đúng với một mô hình bắc cầu đếm được $M$ và $N = \mathbf{V}$. Khi đó nửa đầu của chứng minh vẫn đúng, nên các phát biểu $\Sigma^1_2$ đi lên được từ $M$ đến $\mathbf{V}$. Chúng không nhất thiết đi xuống được. Giả sử ZFC có một mô hình bắc cầu đếm được, và cho $M$ là một mô hình như vậy với số thứ tự $M \cap \mathbf{Ord}$ nhỏ nhất có thể. Câu “có một số thực mã hóa một mô hình bị chặn dưới tốt của ZFC với miền $\omega$” là $\Sigma^1_2$ và đúng trong $\mathbf{V}$. Trong $M$, câu này sai: phép co một mô hình như vậy sẽ cho một mô hình bắc cầu đếm được của ZFC trong $M$, và số thứ tự của mô hình này sẽ nhỏ hơn.

## Các hệ quả

::: corollary cor:dsdt-arithmetic (Chứng minh với các tiên đề thêm)
Cho $\psi$ là một câu số học, hoặc một câu $\Sigma^1_2$, hoặc một câu $\Pi^1_2$, không có tham số.

1. Nếu ZFC cùng với $\mathbf{V} = \mathbf{L}$ chứng minh $\psi$, thì ZF chứng minh $\psi$.
2. Nếu ZFC cùng với $\neg \mathrm{CH}$ chứng minh $\psi$, thì ZFC chứng minh $\psi$.
:::

::: proof
1. Các câu của ZFC và $\mathbf{V} = \mathbf{L}$ là những định lý của ZF về $\mathbf{L}$ (@thm:cstr-minimal, @thm:gchl-choice). Vậy ZF chứng minh rằng $\psi$ đúng trong $\mathbf{L}$. Theo @thm:dsdt-shoenfield cho $\mathbf{L}$ và $\mathbf{V}$, ZF chứng minh $\psi$. Với một $\psi$ số học, ta không cần định lý này: $\mathbf{L}$ và $\mathbf{V}$ có cùng các số.
2. Một chứng minh của $\psi$ dùng một danh sách hữu hạn $\Delta$ các tiên đề của ZFC, và $\neg \mathrm{CH}$. Ta làm việc trong ZFC và giả sử $\psi$ sai. Với mỗi danh sách hữu hạn các tiên đề có một mô hình bắc cầu đếm được $M$ mà trong đó các tiên đề này đúng và $\psi$ sai (@cor:absm-ctm-parameters). Nếu danh sách đủ dài, thì có một mở rộng generic $M[G]$ mà trong đó $\Delta$ và $\neg \mathrm{CH}$ đúng (@thm:fnam-zfc, @thm:cnch-not-ch). Vậy $\psi$ đúng trong $M[G]$. Hai mô hình $M$ và $M[G]$ có cùng các số thứ tự. Theo @thm:dsdt-shoenfield, câu $\psi$ đúng trong $M$, và đây là một mâu thuẫn.
:::

Phần 2 áp dụng được theo cùng cách cho các phát biểu khác mà ta có thể làm cho đúng bằng forcing, ví dụ cho tiên đề Martin. Vì GCH đúng trong $\mathbf{L}$ (@thm:gchl-gch), phần 1 cũng loại được GCH khỏi các chứng minh. Và nhiều phát biểu của giải tích là $\Pi^1_2$: chúng nói rằng với mỗi số thực $x$ có một số thực $y$ với một tính chất số học.

::: example ex:dsdt-riemann (Fermat và Riemann)
Định lý Fermat nói rằng $x^n + y^n \ne z^n$ với mọi số nguyên $x, y, z \ge 1$ và $n \ge 3$. Vậy định lý này nói rằng một phép thử tính được không bao giờ thất bại. Đó là một phát biểu số học với một lượng từ “với mọi”.

Giả thuyết Riemann nói về các không điểm phức của một hàm. Nhưng nó cũng tương đương với một phát biểu như vậy. Cho $d(n)$ là tổng các ước của $n$, đặt $H_n = 1 + \tfrac{1}{2} + \dots + \tfrac{1}{n}$, và đặt $R_n = H_n + e^{H_n} \log H_n$. Theo một định lý của Lagarias, giả thuyết Riemann đúng khi và chỉ khi
$$ d(n) \le R_n \quad \text{với mọi } n \ge 1 $$ {#eq:dsdt-riemann}
[@lagarias2002]. Một chương trình tính với mỗi $n$ và $k$ một số hữu tỉ $r_{n, k}$ sao cho $|r_{n, k} - R_n| \le 2^{-k}$. Vậy @eq:dsdt-riemann nói: với mọi $n$ và $k$ ta có $d(n) \le r_{n, k} + 2^{-k}$.

*Điều suy ra được.* Nếu ai đó chứng minh giả thuyết Riemann bằng cách dùng $\mathbf{V} = \mathbf{L}$, hoặc dùng CH, hoặc dùng một bộ lọc generic, thì có một chứng minh trong ZF. Không lập luận forcing nào có thể chỉ ra rằng ZFC không quyết định được giả thuyết này, vì $M$ và $M[G]$ luôn đồng ý với nhau về nó. *Điều không suy ra được.* Ta không biết thêm gì về câu hỏi liệu giả thuyết này có chứng minh được hay không. Nếu nó sai, thì có một $n$ và một $k$ cho thấy điều đó, và ZF chứng minh rằng nó sai.
:::

::: example ex:dsdt-changes (Ba lượng từ là quá nhiều)
Câu “mỗi số thực thuộc $\mathbf{L}$” là $\Pi^1_3$ (@exr:dsdt-real-in-l). Cho $M$ là một mô hình bắc cầu đếm được của ZFC và $\mathbf{V} = \mathbf{L}$. Câu này đúng trong $M$. Cho $G$ là một bộ lọc generic trên $\operatorname{Fn}(\omega, 2)$ đối với $M$. Khi đó $M[G]$ chứa số thực mới của @ex:fnam-cohen-name, và $\mathbf{L}^{M[G]} = \mathbf{L}^M = M$, vì $M$ và $M[G]$ có cùng các số thứ tự. Vậy câu này sai trong $M[G]$. Forcing thay đổi giá trị chân lý của một câu $\Pi^1_3$.
:::

::: check chk:dsdt-absoluteness
1. Phát biểu “$x$ là một dãy tính được” về một số thực $x$: phát biểu này có tuyệt đối với các mô hình bắc cầu của ZF không?
2. Cho $M$ là một mô hình bắc cầu đếm được, và cho $B$ là một tập Borel có một mã trong $M$. Định lý nào nói rằng $M$ và $M[G]$ đồng ý với nhau về phát biểu “$B$ rỗng”?
3. Trong chứng minh của @thm:dsdt-shoenfield, vì sao ta không nói rằng $S^{\omega_1}_x$ là cùng một cây trong $M$ và trong $N$?
4. Trong ZFC, CH có tương đương với một câu $\Pi^1_2$ không, nếu ZFC phi mâu thuẫn?
:::
