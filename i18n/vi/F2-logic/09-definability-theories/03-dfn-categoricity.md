---
title: Tính phạm trù và tiêu chuẩn Vaught
source: content/F2-logic/09-definability-theories/03-dfn-categoricity.md
source_hash: "ea5bafd8"
translator: agent
reviewed_by: ""
---

Một lý thuyết có một mô hình vô hạn thì có mô hình ở mỗi cỡ vô hạn (@cor:lsk-no-fixed-size), nên nó không thể mô tả một cấu trúc vô hạn duy nhất sai khác một đẳng cấu. Nó vẫn có thể mô tả các mô hình có một cỡ sai khác một đẳng cấu. Mục này chỉ ra rằng tính chất yếu hơn này đủ để làm cho một lý thuyết đầy đủ.

## Thứ tự tuyến tính trù mật

::: definition def:dfn-dlo (Thứ tự tuyến tính trù mật không có điểm đầu mút)
Cho $\mathcal{L} = \{<\}$. Một **thứ tự tuyến tính trù mật** không có điểm đầu mút là một thứ tự tuyến tính thỏa
$$
\forall x \, \forall y \, (x < y \to \exists z \, (x < z \wedge z < y)) , \qquad \forall x \, \exists y \, (y < x) , \qquad \forall x \, \exists y \, (x < y) .
$$
Câu đầu tiên nói rằng thứ tự là *trù mật*, và hai câu kia nói rằng không có phần tử nhỏ nhất và không có phần tử lớn nhất. Gọi $\mathrm{DLO}$ là lý thuyết được tiên đề hóa bởi ba câu này cùng ba tiên đề của thứ tự tuyến tính.
:::

::: lean def:dfn-dlo
:::

Các số hữu tỉ $(\mathbb{Q}, <)$ và các số thực $(\mathbb{R}, <)$ là các mô hình của $\mathrm{DLO}$, và mỗi khoảng mở của chúng cũng vậy. Thứ tự $(\mathbb{Z}, <)$ không trù mật, vì không số nguyên nào nằm giữa $0$ và $1$. Một mô hình của $\mathrm{DLO}$ là vô hạn: từ một phần tử $a$, các tiên đề cho $b > a$, rồi $c > b$, v.v.

## Định lý Cantor

Chứng minh của định lý tiếp theo dựng một đẳng cấu từ các mảnh hữu hạn. Một *đẳng cấu bộ phận hữu hạn* từ $(A, <)$ tới $(B, <)$ là một ánh xạ $p$ từ một tập hữu hạn $D \subseteq A$ vào $B$ sao cho $a < a'$ kéo theo $p(a) < p(a')$ với mọi $a, a' \in D$. Một $p$ như vậy là đơn ánh, vì trong một thứ tự tuyến tính $a \neq a'$ cho $a < a'$ hoặc $a' < a$.

::: lemma lem:dfn-extension (Một bước tiến lùi)
Cho $(A, <)$ và $(B, <)$ là các mô hình của $\mathrm{DLO}$, và cho $p$ là một đẳng cấu bộ phận hữu hạn từ $A$ tới $B$. Với mỗi $a \in A$ có $b \in B$ sao cho $p \cup \{(a, b)\}$ là một đẳng cấu bộ phận hữu hạn. Với mỗi $b \in B$ có $a \in A$ sao cho $p \cup \{(a, b)\}$ là một đẳng cấu bộ phận hữu hạn.
:::

::: proof
Cho miền xác định của $p$ là $\{c_1, \dots, c_k\}$ với $c_1 < \dots < c_k$, sao cho $p(c_1) < \dots < p(c_k)$. Nếu $a = c_i$ với một $i$ nào đó, đặt $b = p(c_i)$. Nếu không, $a$ nằm trong một trong các khe: dưới $c_1$, giữa $c_i$ và $c_{i + 1}$, hoặc trên $c_k$. Chọn $b$ trong khe tương ứng của $B$: dưới $p(c_1)$, tồn tại vì $B$ không có phần tử nhỏ nhất; nằm hẳn giữa $p(c_i)$ và $p(c_{i + 1})$, tồn tại vì $B$ trù mật; hoặc trên $p(c_k)$. Nếu $k = 0$, $b$ nào cũng được. Khi đó $b$ có cùng vị trí so với các $p(c_i)$ như $a$ so với các $c_i$, nên ánh xạ mở rộng giữ thứ tự. Khẳng định thứ hai suy ra bằng cùng lập luận khi đổi vai trò của $A$ và $B$, áp dụng cho $p^{-1}$.
:::

::: theorem thm:dfn-cantor (Định lý Cantor về các thứ tự trù mật đếm được)
Hai mô hình đếm được bất kỳ của $\mathrm{DLO}$ đẳng cấu với nhau. Vậy mỗi thứ tự tuyến tính trù mật đếm được không có điểm đầu mút đẳng cấu với $(\mathbb{Q}, <)$.
:::

::: proof
Cho $(A, <)$ và $(B, <)$ là các mô hình đếm được. Chúng vô hạn, nên ta có thể liệt kê chúng là $A = \{a_0, a_1, a_2, \dots\}$ và $B = \{b_0, b_1, b_2, \dots\}$. Ta dựng các đẳng cấu bộ phận hữu hạn $p_0 \subseteq p_1 \subseteq p_2 \subseteq \cdots$, bắt đầu với ánh xạ rỗng $p_0$.

- *Tiến.* Ở bước $2n + 1$, gọi $a$ là phần tử đầu tiên trong danh sách của $A$ không nằm trong miền xác định của $p_{2n}$. Theo @lem:dfn-extension, chọn $b$ sao cho $p_{2n + 1} = p_{2n} \cup \{(a, b)\}$ là một đẳng cấu bộ phận hữu hạn.
- *Lùi.* Ở bước $2n + 2$, gọi $b$ là phần tử đầu tiên trong danh sách của $B$ không nằm trong tập giá trị của $p_{2n + 1}$. Chọn $a$ sao cho $p_{2n + 2} = p_{2n + 1} \cup \{(a, b)\}$ là một đẳng cấu bộ phận hữu hạn.

Gọi $p$ là hợp của mọi $p_k$. Nó là một ánh xạ, vì các $p_k$ mở rộng lẫn nhau. Nó giữ thứ tự, vì hai điểm bất kỳ của miền xác định của nó nằm trong miền xác định của một $p_k$ nào đó. Các bước tiến đưa $a_0, \dots, a_n$ vào miền xác định chậm nhất ở bước $2n + 1$, vì mỗi bước tiến lấy phần tử đầu tiên còn thiếu. Vậy miền xác định là $A$, và nhờ các bước lùi, tập giá trị là $B$. Vậy $p$ là một song ánh từ $A$ lên $B$ giữ thứ tự. Ánh xạ ngược của nó cũng giữ thứ tự: nếu $p(a) < p(a')$, thì $a' < a$ và $a' = a$ đều không thể xảy ra. Vậy $p$ là một đẳng cấu.
:::

::: lean thm:dfn-cantor
:::

@fig:dfn-back-and-forth cho thấy một bước tiến và một bước lùi. Phương pháp này được gọi là **phương pháp tiến lùi**. Một chứng minh chỉ dùng các bước tiến cho một ánh xạ xác định trên toàn bộ $A$ và giữ thứ tự, nhưng nó có thể bỏ sót các điểm của $B$. Các bước lùi làm cho ánh xạ là toàn ánh.

::: figure fig:dfn-back-and-forth {fig=f2-dfn-back-and-forth width=0.95}
Hai bước của chứng minh @thm:dfn-cantor, với hai cặp đã được ghép trước đó. Tiến: điểm mới $a$ của $A$ nằm giữa điểm ghép thứ nhất và thứ hai, nên điểm tương ứng $b$ của nó được chọn giữa các điểm tương ứng của chúng trong $B$, điều này làm được vì $B$ trù mật. Lùi: điểm mới $b'$ của $B$ nằm trên mọi điểm đã ghép, nên điểm tương ứng $a'$ của nó được chọn trên mọi điểm đã ghép của $A$, điều này làm được vì $A$ không có phần tử lớn nhất.
:::

## Lý thuyết phạm trù

::: definition def:dfn-categorical (Lý thuyết phạm trù)
Cho $K$ là một tập vô hạn. Một lý thuyết $T$ là một **lý thuyết phạm trù** ở cỡ của $K$ khi $T$ có một mô hình mà miền của nó song ánh với $K$, và hai mô hình như vậy bất kỳ đều đẳng cấu với nhau. Nó là *phạm trù đếm được* khi điều này đúng với $K = \mathbb{N}$.
:::

::: lean def:dfn-categorical
:::

Theo @thm:dfn-cantor, $\mathrm{DLO}$ là phạm trù đếm được. Nó không phạm trù ở cỡ của $\mathbb{R}$. Các thứ tự $(\mathbb{R}, <)$ và $\mathbb{R} \setminus \{0\}$ với thứ tự thông thường đều là mô hình, và cả hai đều có cỡ của $\mathbb{R}$. Trong $(\mathbb{R}, <)$, mỗi tập không rỗng có cận trên thì có cận trên nhỏ nhất. Trong thứ tự thứ hai, tập các số âm có cận trên $1$ nhưng không có cận trên nhỏ nhất. Một đẳng cấu giữ các cận trên nhỏ nhất, nên hai thứ tự này không đẳng cấu với nhau.

::: theorem thm:dfn-vaught (Tiêu chuẩn Vaught)
Cho $\mathcal{L}$ đếm được, và cho $T$ là một lý thuyết trong $\mathcal{L}$ có một mô hình, không có mô hình hữu hạn, và phạm trù ở cỡ của một tập vô hạn $K$ nào đó. Khi đó $T$ đầy đủ.
:::

::: proof
Giả sử $T$ không đầy đủ. Khi đó có một câu $\sigma$ với $T \not\models \sigma$ và $T \not\models \neg \sigma$. Vậy $T \cup \{\neg \sigma\}$ và $T \cup \{\sigma\}$ đều có mô hình, và các mô hình này vô hạn, vì $T$ không có mô hình hữu hạn. Theo @cor:lsk-no-fixed-size, mỗi lý thuyết trong hai lý thuyết này có một mô hình mà miền của nó song ánh với $K$. Cả hai mô hình đều là mô hình của $T$, nên chúng đẳng cấu với nhau. Nhưng một mô hình thỏa $\sigma$ còn mô hình kia thì không, điều này mâu thuẫn với @thm:fol-isomorphism-invariance.
:::

::: lean thm:dfn-vaught
:::

::: proposition prop:dfn-dlo-complete (DLO là đầy đủ)
Lý thuyết $\mathrm{DLO}$ là đầy đủ. Vậy $\operatorname{Th}(\mathbb{Q}, <) = \operatorname{Th}(\mathbb{R}, <) = \mathrm{DLO}$, và $(\mathbb{Q}, <) \equiv (\mathbb{R}, <)$.
:::

::: proof
Lý thuyết $\mathrm{DLO}$ có mô hình $(\mathbb{Q}, <)$, nó không có mô hình hữu hạn, và nó phạm trù đếm được theo @thm:dfn-cantor. Theo @thm:dfn-vaught, nó đầy đủ. Phần còn lại suy ra từ @prop:dfn-complete-iff-equivalent.
:::

::: lean prop:dfn-dlo-complete
:::

Vậy các câu của $\{<\}$ đúng trong $(\mathbb{Q}, <)$ đúng là những câu suy ra từ sáu tiên đề. Để quyết định $(\mathbb{Q}, <)$ có thỏa $\sigma$ hay không, ta có thể nhìn vào một mô hình bất kỳ của $\mathrm{DLO}$, ở cỡ bất kỳ. @sec:dfn-quantifier-elimination cho một chứng minh thứ hai của @prop:dfn-dlo-complete, chứng minh này còn cho một thuật toán.

## Trường đóng đại số

Cùng tiêu chuẩn đó áp dụng được cho các trường. Ta phát biểu phần đại số mà không chứng minh. Nó cần các cơ sở siêu việt của lý thuyết trường, mà các tập về đại số sẽ trình bày.

::: proposition prop:dfn-acf-complete (ACF là đầy đủ)
Cho $p$ là $0$ hoặc một số nguyên tố. Hai trường đóng đại số bất kỳ có đặc số $p$ mà miền của chúng song ánh với một tập không đếm được thì đẳng cấu với nhau. Vậy $\mathrm{ACF}_p$ phạm trù ở mỗi cỡ không đếm được, và $\mathrm{ACF}_p$ đầy đủ.
:::

::: proof
Ta lấy khẳng định thứ nhất từ đại số. Với khẳng định thứ hai, $\mathrm{ACF}_p$ có một mô hình: với $p = 0$ là trường $\mathbb{C}$, và với $p$ nguyên tố là một bao đóng đại số của $\mathbb{F}_p$. Nó không có mô hình hữu hạn. Nếu $K = \{c_1, \dots, c_n\}$ là một trường hữu hạn, thì đa thức $(x - c_1) \cdots (x - c_n) + 1$ nhận giá trị $1$ tại mỗi phần tử, nên nó không có nghiệm trong $K$. Ngôn ngữ $\mathcal{L}_{\mathrm{ring}}$ đếm được. Theo @thm:dfn-vaught, $\mathrm{ACF}_p$ đầy đủ.
:::

::: lean prop:dfn-acf-complete
:::

$\mathrm{ACF}_0$ không phạm trù đếm được. Trường các số phức là nghiệm của các đa thức với hệ số hữu tỉ là đếm được và đóng đại số. Một bao đóng đại số của trường các hàm hữu tỉ $\mathbb{Q}(t)$ cũng đếm được, và nó chứa phần tử $t$, phần tử này không là nghiệm của đa thức nào như vậy. Một đẳng cấu trường là ánh xạ đồng nhất trên $\mathbb{Q}$, nên nó giữ tính chất này, và hai trường đó không đẳng cấu với nhau.

::: check chk:dfn-categoricity
1. Tìm hai phần tử của $(\mathbb{Z}, <)$ mà không có gì nằm giữa chúng. Tiên đề nào của $\mathrm{DLO}$ không đúng?
2. $(\mathbb{Q}, <)$ và các số hữu tỉ trong khoảng $(0, 1)$ với thứ tự của chúng có đẳng cấu với nhau không?
3. Cho $\mathcal{L} = \emptyset$, với dấu bằng là ký hiệu duy nhất, và $T = \operatorname{Cn}(\emptyset)$. Chứng minh rằng $T$ phạm trù ở mỗi cỡ vô hạn nhưng không đầy đủ. Giả thiết nào của @thm:dfn-vaught không đúng?
:::
