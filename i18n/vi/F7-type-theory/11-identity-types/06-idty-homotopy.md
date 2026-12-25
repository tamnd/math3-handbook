---
title: Kiểu như không gian
source: content/F7-type-theory/11-identity-types/06-idty-homotopy.md
source_hash: "ad1ffdf3"
translator: agent
reviewed_by: ""
---

Các luật grupoit của Mục 11.3 đúng sai khác các đường, và các đường giữa các đường này có các luật riêng của chúng, ở bậc cao hơn một bậc. Hãy đọc một kiểu như một không gian, một hạng thức như một điểm và một đường như một đường. Khi đó một đường giữa các đường là một đồng luân, như trong @fig:idty-opening, và các bậc cứ tiếp tục không bao giờ dừng. Trong cách đọc này một kiểu là một ∞-grupoit, và mô hình grupoit của Mục 11.4 chỉ giữ lại bậc thứ nhất. Cách đọc này phân loại các kiểu theo bậc mà tại đó các đường của chúng thôi mang thông tin.

::: definition def:idty-contractible (Kiểu co rút được, mệnh đề và tập)
Một kiểu $A$ là một **kiểu co rút được** nếu nó có một hạng thức của
$$ \mathrm{isContr}(A) = \Sigma c{:}A.\,\Pi x{:}A.\,\mathrm{Id}_A(c, x). $$
Nó là một mệnh đề nếu nó có một hạng thức của $\mathrm{isProp}(A) = \Pi x\,y{:}A.\,\mathrm{Id}_A(x, y)$, và là một tập nếu nó có một hạng thức của $\mathrm{isSet}(A) = \Pi x\,y{:}A.\,\mathrm{isProp}(\mathrm{Id}_A(x, y))$.
:::

::: lean def:idty-contractible
:::

Một kiểu co rút được có đúng một điểm sai khác một đường, với tâm $c$ và một đường tới mọi điểm. Một mệnh đề có nhiều nhất một điểm sai khác một đường, nên một mệnh đề có một điểm thì co rút được. Một tập là một kiểu mà các kiểu đồng nhất của nó là các mệnh đề. Vậy $\mathrm{isSet}(A)$ là UIP cho $A$, theo dạng của @def:idty-uip. Đây là ba mức h đầu tiên: $A$ có mức $n + 1$ khi mỗi kiểu đồng nhất $\mathrm{Id}_A(x, y)$ có mức $n$, và các kiểu co rút được có mức 0. @fig:idty-hlevels vẽ ba mức này. Theo định lý Hedberg, `Nat` và `Bool` là các tập, còn vũ trụ của mô hình grupoit thì không.

::: figure fig:idty-hlevels {fig=f7-idty-hlevels width=1.0}
Ba mức h đầu tiên. Một kiểu co rút được là một điểm cùng một đường tới mỗi điểm. Một mệnh đề, chẳng hạn kiểu rỗng hoặc một điểm duy nhất, co rút được ngay khi nó có một điểm. Một tập có thể có nhiều điểm, và giữa hai điểm có nhiều nhất một đường sai khác một đồng luân. Một kiểu nằm ngoài ba mức này, chẳng hạn vũ trụ của mô hình grupoit, có hai vòng khác nhau tại một điểm.
:::

Một hàm giữa các không gian có nghịch đảo sai khác đồng luân là một tương đương. Trong lý thuyết kiểu, nghịch đảo phải đi kèm các đường của nó, và dạng của dữ liệu này là quan trọng.

::: definition def:idty-equivalence (Ánh xạ khả nghịch hai phía và tương đương)
Một hàm $f : A \to B$ là một **ánh xạ khả nghịch hai phía** nếu nó có một hạng thức của
$$ \mathrm{biinv}(f) = (\Sigma g{:}B \to A.\,\Pi x{:}A.\,\mathrm{Id}(g\,(f\,x), x)) \times (\Sigma h{:}B \to A.\,\Pi y{:}B.\,\mathrm{Id}(f\,(h\,y), y)). $$
Kiểu các tương đương là $A \simeq B = \Sigma f{:}A \to B.\,\mathrm{biinv}(f)$.
:::

::: lean def:idty-equivalence
:::

Định nghĩa đòi hỏi một nghịch đảo trái $g$ và một nghịch đảo phải $h$, và hai nghịch đảo này có thể khác nhau. Khi đó $g\,y = g\,(f\,(h\,y)) = h\,y$ qua các đường với mỗi $y$, nên mỗi nghịch đảo là một nghịch đảo hai phía sai khác các đường. Một nghịch đảo duy nhất cùng cả hai đường cho cùng các tương đương, nhưng kiểu của nó nói chung không phải là một mệnh đề. Với tính ngoại diên của hàm, kiểu $\mathrm{biinv}(f)$ là một mệnh đề, nên một tương đương là $f$ cùng một tính chất, không có cấu trúc thêm [@hottbook2013, Chapter 4]. Hàm đồng nhất của $A$ là một tương đương, với $g = h = \mathrm{id}$ và các đường $\mathrm{refl}$.

Lean có khái niệm này dưới dạng cấu trúc `Equiv` của Mathlib, viết là `α ≃ β`, với các trường `toFun`, `invFun`, `left_inv` và `right_inv`: một nghịch đảo cùng cả hai đẳng thức. Vì các đẳng thức là các chứng minh trong `Prop`, việc chọn dạng nào không tạo ra khác biệt ở đó.

## Tiên đề đơn trị

Một đường giữa hai kiểu cho một tương đương. Cho $\mathrm{Type}$ là một vũ trụ. Với $A, B : \mathrm{Type}$, ta định nghĩa
$$ \mathrm{idtoeqv} : \mathrm{Id}_{\mathrm{Type}}(A, B) \to A \simeq B $$
bằng quy nạp đường: tại $\mathrm{refl}_A$ nó cho tương đương đồng nhất của $A$. Sai khác một đường, thành phần thứ nhất của nó tại $p$ là $\mathrm{transport}^{\lambda X.\,X}(p, \cdot)$, hàm mà trong Lean là `cast`.

::: definition def:idty-univalence (Tiên đề đơn trị)
**Tiên đề đơn trị** cho một vũ trụ $\mathrm{Type}$ phát biểu rằng $\mathrm{idtoeqv}$ là một tương đương với mọi $A, B : \mathrm{Type}$. Nghịch đảo của nó được viết là $\mathrm{ua} : A \simeq B \to \mathrm{Id}_{\mathrm{Type}}(A, B)$.
:::

::: lean def:idty-univalence
:::

Vậy tính đơn trị phát biểu $\mathrm{Id}_{\mathrm{Type}}(A, B) \simeq (A \simeq B)$: các đường giữa các kiểu cũng chính là các tương đương. @fig:idty-univalence vẽ hai ánh xạ này. Voevodsky đã đề xuất tiên đề này, và cùng với nó là một lý thuyết kiểu trong đó các cấu trúc tương đương thì bằng nhau và mọi phép dựng đều tôn trọng tương đương.

::: figure fig:idty-univalence {fig=f7-idty-univalence width=1.0}
Tiên đề đơn trị. Bên trái là kiểu các đường từ $A$ tới $B$ trong vũ trụ, bên phải là kiểu các tương đương. Ánh xạ $\mathrm{idtoeqv}$ đi sang phải và gửi $\mathrm{refl}_A$ tới tương đương đồng nhất. Ánh xạ $\mathrm{ua}$ đi sang trái. Hai hợp thành là ánh xạ đồng nhất sai khác các đường. Các chấm biểu diễn trường hợp $A = B = \mathrm{Bool}$, khi đó mỗi bên có hai hạng thức.
:::

Tính đơn trị giải quyết câu hỏi về tính ngoại diên của hàm từ Mục 11.5.

::: theorem thm:idty-ua-funext (Tính đơn trị kéo theo tính ngoại diên của hàm) {lean="none: tiên đề đơn trị là sai trong Lean, nên phát biểu trong Lean là rỗng"}
Trong lý thuyết kiểu Martin-Löf với các kiểu Π, các kiểu Σ, các kiểu đồng nhất và một vũ trụ $\mathrm{Type}$ thỏa mãn tiên đề đơn trị, tính ngoại diên của hàm đúng với mọi hàm $f, g : \Pi x{:}A.\,B\,x$ với $A : \mathrm{Type}$ và $B : A \to \mathrm{Type}$. Chứng minh là của Voevodsky [@hottbook2013, Section 4.9].
:::

Awodey và Warren đã đưa ra cách đọc đồng luân cho các quy tắc: họ diễn giải các kiểu đồng nhất trong một phạm trù mô hình, nơi một đường là một vật đường theo nghĩa của lý thuyết đồng luân [@awodey2009]. Tiên đề đơn trị phi mâu thuẫn với các quy tắc. Voevodsky đã dựng một mô hình trong các tập đơn hình Kan với các vũ trụ đơn trị, được Kapulkin và Lumsdaine viết lại [@kapulkin2021]. Chứng minh của nó dùng lý thuyết tập hợp cổ điển với các bản số không đạt tới được. Cohen, Coquand, Huber và Mörtberg đã đưa ra một lý thuyết kiểu lập phương, với một mô hình trong các tập lập phương trong một siêu lý thuyết kiến thiết [@cohen2018]. Trong lý thuyết đó, tính ngoại diên của hàm và tính đơn trị là các định lý, và một đường là một hàm đi từ một đoạn. **Lý thuyết kiểu đồng luân** là ngành nghiên cứu lý thuyết kiểu của Martin-Löf cùng với tính đơn trị, và về sau cùng với các kiểu quy nạp bậc cao, được đọc theo đồng luân như trong mục này [@hottbook2013].

## Tương đương của các kiểu hữu hạn

Với các kiểu hữu hạn, ta có thể liệt kê các tương đương. Gói `examples/F7/idty` đếm chúng.

::: algorithm alg:idty-equivs (Các tương đương của các kiểu hữu hạn nhỏ)
Đầu vào: các cỡ $n$ và $m$. Đầu ra: các ánh xạ khả nghịch hai phía $\mathrm{Fin}\,n \to \mathrm{Fin}\,m$, cùng số lượng của chúng và số lượng của mọi ánh xạ.

1. Liệt kê $m^n$ ánh xạ $\mathrm{Fin}\,n \to \mathrm{Fin}\,m$ dưới dạng các danh sách giá trị.
2. Với mỗi ánh xạ $f$, tìm trong $n^m$ ánh xạ $g : \mathrm{Fin}\,m \to \mathrm{Fin}\,n$ một nghịch đảo trái, với $g\,(f\,i) = i$ với mỗi $i$, và một nghịch đảo phải, với $f\,(g\,j) = j$ với mỗi $j$.
3. Giữ $f$ khi nó có cả hai.
:::

::: lean alg:idty-equivs
:::

Ví dụ `Example_equivs` in ra bốn ánh xạ $\mathrm{Bool} \to \mathrm{Bool}$, với `false` là 0 và `true` là 1, rồi in các số đếm $k/M$ với $n, m \le 3$:

```text
const false [0 0] left inverse false right inverse false
id          [0 1] left inverse true right inverse true
not         [1 0] left inverse true right inverse true
const true  [1 1] left inverse false right inverse false
n = 0: 1/1 0/1 0/1 0/1
n = 1: 0/0 1/1 0/2 0/3
n = 2: 0/0 0/1 2/4 0/9
n = 3: 0/0 0/1 0/8 6/27
```

Các số đếm là $n!$ trên đường chéo và 0 ngoài đường chéo, như phép thử `TestEquivCounts` kiểm tra tới 4. Vậy $\mathrm{Bool} \simeq \mathrm{Bool}$ có hai phần tử, và theo tính đơn trị, $\mathrm{Id}(\mathrm{Bool}, \mathrm{Bool})$ có hai phần tử sai khác các đường, như trong mô hình grupoit. Mục 11.7 biến điều này thành một chứng minh rằng Lean bác bỏ tính đơn trị.

::: check chk:idty-homotopy
1. Hãy cho tâm và các đường làm cho $\mathrm{Unit}$ co rút được.
2. $\mathrm{idtoeqv}(\mathrm{refl}_{\mathrm{Bool}})$ gửi `true` tới đâu?
:::
