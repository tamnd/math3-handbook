---
title: "Các lượng từ có cận ngắn"
source: content/F13-proof-theory/09-bounded-arithmetic/05-barm-formulas.md
source_hash: "2b1272d9"
translator: agent
reviewed_by: ""
---

Số 99999 có phải là hợp số không? Nếu ai đó cho bạn các số 123 và 813, bạn nhân chúng với nhau và biết câu trả lời. Tìm ra 123 mà không có ai giúp thì khó hơn. Đây là hình ảnh của NP: một câu trả lời “có” có một nhân chứng ngắn, và nhân chứng ấy dễ kiểm tra. Trong mục này ta viết các điều kiện như vậy thành các công thức, và đếm các lượng từ để xem một điều kiện có thể khó đến mức nào.

## Ngôn ngữ

Từ đây trở đi, ngôn ngữ của ta có một ký hiệu cho mỗi định nghĩa trong $\mathcal{C}$ của @def:barm-bounded-recursion. Vậy có một ký hiệu cho mỗi hàm cơ sở, và khi ta đã có các ký hiệu của $g$, $h$ và $k$ thì có một ký hiệu cho hàm được tạo ra từ chúng. Hai ký hiệu quan hệ là $=$ và $\le$, và $x < y$ nghĩa là $\neg \, y \le x$. Theo định lý Cobham, có các ký hiệu cho $+$, cho $\cdot$ và cho số dư $\mathrm{rem}(x, y)$ của $x$ khi chia cho $y$, với $\mathrm{rem}(x, 0) = x$. Giá trị của mỗi hạng thức là một hàm thuộc $\mathsf{FP}$, vì $\mathsf{FP}$ đóng đối với phép hợp.

Ngôn ngữ này lớn. Trong ngôn ngữ này, những gì dễ tính thì không cần lượng từ. Đồ thị $y = f(x)$ của *mỗi* hàm thuộc $\mathsf{FP}$ là một công thức nguyên tử. Một công thức không có lượng từ (open formula) định nghĩa một tập thuộc P, theo phần 2 của @cor:barm-tools. Và mỗi tập thuộc P được định nghĩa bởi một công thức không có lượng từ $f(x) = \bar{1}$.

## Đếm các lượng từ bị chặn

Phần còn lại là các lượng từ. Một lượng từ không có cận có thể đòi hỏi một nhân chứng dài tùy ý, và khi đó không chương trình nào xét hết được mọi ứng viên. Vì vậy ta chỉ cho phép các cận là hạng thức.

::: definition def:barm-sigma-b (Các lớp $\Sigma^b_i$ và $\Pi^b_i$) {lean="none: Mathlib không có các lớp công thức bị chặn cho ngôn ngữ này"}
Các công thức thuộc $\Sigma^b_0 = \Pi^b_0$ là các công thức không có lượng từ. Với $i \ge 0$:

1. một công thức thuộc $\Sigma^b_{i + 1}$ nếu nó thuộc $\Sigma^b_i$ hoặc thuộc $\Pi^b_i$, hoặc nếu nó là $\exists y \le t \; B$ với $B$ thuộc $\Pi^b_i$;
2. một công thức thuộc $\Pi^b_{i + 1}$ nếu nó thuộc $\Sigma^b_i$ hoặc thuộc $\Pi^b_i$, hoặc nếu nó là $\forall y \le t \; B$ với $B$ thuộc $\Sigma^b_i$.

Ở đây $t$ là một hạng thức mà $y$ không xuất hiện trong đó. Như thường lệ, $\exists y \le t \, B$ nghĩa là $\exists y \, (y \le t \wedge B)$, và $\forall y \le t \, B$ nghĩa là $\forall y \, (y \le t \rightarrow B)$.
:::

Vậy mỗi công thức $\Sigma^b_1$ có nhiều nhất một lượng từ, mỗi công thức $\Sigma^b_2$ có nhiều nhất hai lượng từ, và hai loại lượng từ luân phiên nhau. Nếu ta đẩy phép phủ định vào bên trong thì $\neg A$ thuộc $\Pi^b_i$ khi và chỉ khi $A$ thuộc $\Sigma^b_i$.

::: example ex:barm-composite (Hợp số và căn bậc hai)
Số $x$ là hợp số nếu nó có một ước khác 1 và khác $x$. Đây là công thức $\Sigma^b_1$
$$ \exists y \le x \; \bigl( \bar{1} < y \; \wedge \; y < x \; \wedge \; \mathrm{rem}(x, y) = 0 \bigr) . $$ {#eq:barm-composite}
Với $x = 99999$, số 123 là một nhân chứng, vì $99999 = 123 \cdot 813$. Căn bậc hai của $x$ cho một công thức $\Sigma^b_1$ khác:
$$ A(x) \; := \; \exists y \le x \;\, R(x, y) , \qquad R(x, y) \; := \; y \cdot y \le x \; \wedge \; x < S(y) \cdot S(y) . $$ {#eq:barm-root}
Ở đây mỗi $x$ có một nhân chứng, và có đúng một. Với 99999, nhân chứng là 316, vì $316^2 = 99856$ và $317^2 = 100489$.
:::

::: remark rem:barm-buss-language (Ngôn ngữ của Buss)
S. Buss làm việc với ít ký hiệu: $0$, $S$, $+$, $\cdot$, $\lfloor x / 2 \rfloor$, $|x|$, $\#$ và $\le$. Trong ngôn ngữ ấy, một đồ thị như $y = \mathrm{rem}(x, z)$ cần một công thức có lượng từ. Vì lý do này, ông có một loại lượng từ thứ hai, với cận có dạng $|t|$. Lượng từ loại này chạy qua nhiều nhất $|t| + 1$ số, và người ta không đếm nó. Ta không cần loại này: theo phần 3 của @cor:barm-tools, giá trị chân lý của $\exists u \le |t| \, B$ với $B$ không có lượng từ được tính bởi một hàm có ký hiệu trong ngôn ngữ của ta.

Xét như các tập công thức, các lớp của ta lớn hơn, vì các hạng thức của ta nói được nhiều hơn. Nhưng với $i \ge 1$, các tập số mà ta định nghĩa được là như nhau trong cả hai ngôn ngữ [@buss1998fragments, Mục 1.3.6]. Với $i = 0$, ta không khẳng định gì về ngôn ngữ của ông.
:::

## Các tập thuộc NP

Một tập $A$ gồm các số thuộc NP nếu tập các từ nhị phân của các phần tử của $A$ thuộc NP (@def:pnp-np). Vậy có một máy $V$ làm việc trong thời gian đa thức và một đa thức $p$ sao cho $x \in A$ khi và chỉ khi $V$ chấp nhận $x$ cùng với một từ $v$ nào đó có nhiều nhất $p(|x|)$ ký hiệu.

::: theorem thm:barm-np ($\Sigma^b_1$ là NP) {lean="none: Mathlib không có các lớp được định nghĩa bằng thời gian"}
Các tập được định nghĩa bởi một công thức $\Sigma^b_1$ có một biến tự do chính là các tập số thuộc $\mathrm{NP}$.
:::

::: proof
*Từ công thức đến máy.* Một công thức không có lượng từ định nghĩa một tập thuộc P, và một tập như vậy thuộc NP. Bây giờ giả sử công thức là $\exists y \le t(x) \, B(x, y)$ với $B$ không có lượng từ. Máy $V$ nhận $x$ và một từ $v$. Nó kiểm tra rằng $v$ là từ nhị phân của một số $y$, rằng $y \le t(x)$, và rằng $B(x, y)$ đúng. Việc này mất thời gian đa thức. Từ của một số $y \le t(x)$ có nhiều nhất $|t(x)|$ ký hiệu, và số này không vượt quá một đa thức theo $|x|$, vì giá trị của $t$ là một hàm thuộc $\mathsf{FP}$.

*Từ máy đến công thức.* Cho $V$ và $p$ ứng với $A$. Một từ $v$ có thể bắt đầu bằng 0, nên nó không phải lúc nào cũng là từ nhị phân của một số. Ta đặt một chữ số 1 vào trước. Khi đó $1v$ là từ nhị phân của một số $y \ge 1$, và mỗi số $y \ge 1$ đến từ đúng một từ $v$. Đặt $f(x, y)$ bằng 1 nếu $y \ge 1$ và $V$ chấp nhận $x$ cùng với từ $v$ của $y$, và bằng 0 trong các trường hợp còn lại. Hàm này thuộc $\mathsf{FP}$, nên nó có một ký hiệu. Nếu $v$ có nhiều nhất $p(|x|)$ ký hiệu thì $y$ có nhiều nhất $p(|x|) + 1$ chữ số. Theo @prop:barm-growth, có một hạng thức $t(x)$ lớn hơn mọi số như vậy. Mặt khác, nếu $y \le t(x)$ thì $v$ có thể dài hơn $p(|x|)$. Vì vậy ta đòi hỏi thêm $|y| \le p(|x|) + 1$, và đây là một công thức không có lượng từ. Khi đó
$$ x \in A \quad \text{khi và chỉ khi} \quad \exists y \le t(x) \; \bigl( f(x, y) = \bar{1} \wedge |y| \le p(|x|) + \bar{1} \bigr) . $$
:::

Vậy @eq:barm-composite đặt tập các hợp số vào NP. Thật ra tập này thuộc P, theo phép thử của M. Agrawal, N. Kayal và N. Saxena [@agrawal2004], nhưng công thức không cho thấy điều đó. Công thức chỉ cho một cận trên.

Các lớp tiếp theo cũng có tính chất như vậy. Hệ phân cấp đa thức có các mức $\Sigma_i^p$ và $\Pi_i^p$, với $i$ lượng từ luân phiên nhau trên các từ có độ dài đa thức đứng trước một tập thuộc P (@def:phie-hierarchy). Với cách mã hóa trong chứng minh trên, một công thức thuộc $\Sigma^b_i$ có một biến tự do định nghĩa một tập thuộc $\Sigma_i^p$, và mọi tập thuộc $\Sigma_i^p$ đều được định nghĩa theo cách này, với mỗi $i \ge 1$. Mối liên hệ này giữa các lượng từ bị chặn và hệ phân cấp bắt nguồn từ L. Stockmeyer và C. Wrathall [@stockmeyer1976; @wrathall1976]. @fig:barm-formulas đặt hai cái thang cạnh nhau.

::: figure fig:barm-formulas {fig=f13-barm-formulas width=0.95}
Các lớp công thức ở bên trái, và các tập mà chúng định nghĩa ở bên phải. Một đường đi lên nghĩa là lớp ở dưới được chứa trong lớp ở trên. Chưa ai biết liệu có quan hệ bao hàm nào ở bên phải là bao hàm thực sự hay không.
:::

Vậy một câu hỏi về P và NP trở thành một câu hỏi về các công thức: có phải mỗi công thức $\Sigma^b_1$ đều tương đương với một công thức không có lượng từ không? Trong mục sau, ta đặt một câu hỏi tương tự về các chứng minh.

::: check chk:barm-formulas

1. Công thức $\exists y \le x \, \forall z \le y \; \mathrm{rem}(x, z + \bar{2}) \ne 0$ thuộc lớp nào, và phủ định của nó thuộc lớp nào?
2. Vì sao chứng minh của @thm:barm-np đặt một chữ số 1 vào trước $v$?
3. Viết “$x$ là một tổng của hai số chính phương” thành một công thức $\Sigma^b_1$ có một lượng từ. Số dư và căn bậc hai nguyên có ký hiệu.
:::
