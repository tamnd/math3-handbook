---
title: Hai cách dựng các số thực
source: content/N1-calculus/01-real-numbers/08-constructions-of-r.md
source_hash: "6d763585"
translator: agent
reviewed_by: ""
---

@def:reals-real-numbers chấp nhận sự tồn tại của một trường sắp thứ tự đầy đủ mà không chứng minh. Mục này chỉ ra rằng ta không cần chấp nhận như vậy: có thể dựng một trường sắp thứ tự đầy đủ từ $\mathbb{Q}$, và trường đó là duy nhất. Ta trình bày sơ lược hai cách dựng cổ điển. Mỗi cách cần vài trang để kiểm tra đầy đủ, và phần bài tập dẫn bạn đi qua một trong hai cách. Không phần nào về sau trong tập sách phụ thuộc vào mục này.

## Lát cắt Dedekind

Richard Dedekind tìm ra cách dựng của ông năm 1858, khi ông dạy giải tích ở Zurich và không thể giải thích cho sinh viên vì sao đường thẳng là đầy đủ. Ông công bố nó năm 1872 [@dedekind1872]. Ý tưởng là: ta biết một số thực khi ta biết những số hữu tỉ nào nằm dưới nó. Vậy hãy định nghĩa số thực là chính tập các số hữu tỉ đó.

::: definition def:reals-dedekind-cut (Lát cắt Dedekind)
Một **lát cắt Dedekind** là một tập con $\alpha$ của $\mathbb{Q}$ sao cho:

1. $\alpha$ khác rỗng và $\alpha \neq \mathbb{Q}$;
2. nếu $p \in \alpha$ và $q < p$ là số hữu tỉ thì $q \in \alpha$;
3. $\alpha$ không có phần tử lớn nhất.
:::

::: lean def:reals-dedekind-cut
:::

Một lát cắt là một tia các số hữu tỉ đi xuống tới $-\infty$, mở ở phía trên. Mỗi số hữu tỉ $r$ cho lát cắt $r^* = \{ q \in \mathbb{Q} : q < r \}$. Tập
$$ \sqrt{2}^{\,*} = \{ q \in \mathbb{Q} : q \le 0 \text{ hoặc } q^2 < 2 \} $$
cũng là một lát cắt, theo @prop:reals-rationals-gap, và nó không có dạng $r^*$ nào: các số hữu tỉ nằm trên nó không có phần tử nhỏ nhất. @fig:reals-dedekind-cut vẽ cả hai loại.

::: figure fig:reals-dedekind-cut {fig=n1-dedekind-cut width=1}
Hai lát cắt Dedekind. (a) Lát cắt $r^*$ của số hữu tỉ $r = 3/2$: các số hữu tỉ nhỏ hơn $3/2$, và phía trên chúng là phần còn lại, với $3/2$ là phần tử nhỏ nhất của phần còn lại. (b) Lát cắt của $\sqrt{2}$: các số hữu tỉ $q \le 0$ hoặc có $q^2 < 2$. Ở đây không phần nào có đầu mút trong $\mathbb{Q}$; chính lát cắt lấp đầy lỗ hổng.
:::

Gọi $\mathbb{R}$ là tập mọi lát cắt. Thứ tự là quan hệ bao hàm: $\alpha < \beta$ khi $\alpha$ là một tập con thực sự của $\beta$. Lúc này tính đầy đủ gần như có sẵn. Cho $A$ là một tập khác rỗng các lát cắt, bị chặn trên bởi một lát cắt $\beta$. Khi đó hợp $\gamma$ của mọi lát cắt trong $A$ là một lát cắt, nó chứa mỗi $\alpha \in A$, và nó nằm trong mỗi cận trên. Vậy $\gamma = \sup A$. Tổng là $\alpha + \beta = \{ p + q : p \in \alpha, q \in \beta \}$. Tích cần cẩn thận với dấu. Với các lát cắt dương, đó là tập các tích $pq$ với $p \in \alpha$, $q \in \beta$ và $p, q > 0$, cùng với mọi số hữu tỉ $\le 0$. Công việc nằm ở chỗ kiểm tra mười một tiên đề của @def:reals-ordered-field, trước hết là sự tồn tại của phần tử đối và phần tử nghịch đảo. Rudin trình bày mọi bước [@rudin1976, Chapter 1, appendix], và @exr:reals-dedekind đi theo ông.

## Dãy Cauchy

Georg Cantor và Charles Méray, vào năm 1872 và 1869, chọn một cách nhìn tự nhiên khác: một số thực là cái mà một dãy số hữu tỉ tiến dần tới. Một dãy như $1, 1.4, 1.41, 1.414, \dots$ có các số hạng tiến lại gần nhau, dù không có giới hạn hữu tỉ nào. Chương 3 gọi những dãy như vậy là dãy Cauchy. Khi đó một số thực được định nghĩa là một lớp các dãy Cauchy số hữu tỉ, trong đó hai dãy thuộc cùng một lớp khi hiệu của chúng dần tới 0. Các phép toán được làm theo từng số hạng, và tính đầy đủ trở thành định lý nói rằng mỗi dãy Cauchy của các số mới này có giới hạn.

Cách dựng này cần nhiều bước chuẩn bị hơn cách của Dedekind, nhưng nó mở rộng được sang các bối cảnh khác, như các số $p$-adic của lý thuyết số và phép làm đầy một không gian mêtric trong các tập sau. Thư viện Lean Mathlib, mà phần hình thức của cuốn sách dùng, dựng các số thực theo cách này.

## Một trường, sai khác một phép đổi tên

Hai cách dựng cho những đối tượng khác nhau: một lát cắt là một tập số hữu tỉ, một lớp dãy là một tập các dãy. Nhưng chúng cho cùng một trường sắp thứ tự về mọi mặt quan trọng.

::: proposition prop:reals-unique-field (Tính duy nhất của trường sắp thứ tự đầy đủ)
Cho $F$ và $G$ là các trường sắp thứ tự đầy đủ. Có đúng một song ánh $\phi : F \to G$ sao cho $\phi(x + y) = \phi(x) + \phi(y)$, $\phi(xy) = \phi(x)\phi(y)$, và $x < y$ kéo theo $\phi(x) < \phi(y)$.
:::

::: proof
Ta trình bày sơ lược; @exr:reals-unique-outline điền vào một số phần. Mỗi trường sắp thứ tự chứa một bản sao của $\mathbb{Q}$ (@ex:reals-no-order). Một ánh xạ $\phi$ như trong mệnh đề phải đưa $1$ thành $1$, nên nó đưa $1 + 1$ thành $1 + 1$. Cuối cùng nó đưa mỗi số hữu tỉ $p/q$ của $F$ thành số hữu tỉ $p/q$ của $G$. Cả hai trường đều có tính chất Archimedes, theo chứng minh của @thm:reals-archimedean, nên với mỗi $x \in F$, tập $\{ q \in \mathbb{Q} : q < x \}$ có cận trên đúng trong $F$ là $x$, theo @thm:reals-rationals-dense. Một ánh xạ $\phi$ bảo toàn thứ tự phải đưa $x$ thành cận trên đúng trong $G$ của cùng các số hữu tỉ đó. Vậy $\phi$ là duy nhất. Để chứng minh sự tồn tại, định nghĩa $\phi(x)$ theo cách này, rồi kiểm tra rằng nó là một song ánh bảo toàn tổng, tích và thứ tự.
:::

::: lean prop:reals-unique-field
:::

Vậy ta chọn cách dựng nào cũng được, hay không chọn cách nào cũng không sao. Hai trường sắp thứ tự đầy đủ bất kỳ là bản sao của nhau, và mọi định lý của chúng đều khớp nhau. Đó là lý do phần còn lại của tập sách làm việc từ các tiên đề.

::: check chk:constructions-of-r
1. $\{ q \in \mathbb{Q} : q \le 1 \}$ có phải là một lát cắt Dedekind không? Nếu có quy tắc bị vi phạm thì đó là quy tắc nào?
2. Tổng $r^* + s^*$ của hai lát cắt hữu tỉ là lát cắt nào?
3. Trong chứng minh của @prop:reals-unique-field, tính trù mật của các số hữu tỉ được dùng ở đâu?
:::
