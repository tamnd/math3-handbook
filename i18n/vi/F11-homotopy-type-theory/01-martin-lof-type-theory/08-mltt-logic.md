---
title: "Mệnh đề là kiểu"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/08-mltt-logic.md
source_hash: "77bfda35"
translator: agent
reviewed_by: ""
---

F4 đọc một mệnh đề như một kiểu và một chứng minh như một phần tử của kiểu đó (@sec:typ-propositions). Đây là cách đọc [[propositions-as-types|mệnh đề là kiểu]]. Mục này đưa ra bảng từ điển trong lý thuyết của cuốn sách và dùng nó để chứng minh hai phát biểu. Cả hai chứng minh đều không dùng tiên đề nào.

## Bảng từ điển

Chứng minh một phát biểu là đưa ra một phần tử của kiểu mà bảng từ điển gán cho nó. Định nghĩa phủ định của một kiểu bởi

$$ \neg A := (A \to \mathbf{0}). $$

Vậy một chứng minh của $\neg A$ là một hàm biến mỗi phần tử của $A$ thành một phần tử của kiểu rỗng. Khi đó hàm khử của $\mathbf{0}$ cho một phần tử của một kiểu bất kỳ, nên từ $a : A$ và $u : \neg A$ ta suy ra được bất cứ điều gì.

| Phát biểu | Kiểu |
| --- | --- |
| $A$ và $B$ | $A \times B$ |
| $A$ hoặc $B$ | $A + B$ |
| nếu $A$ thì $B$ | $A \to B$ |
| $A$ khi và chỉ khi $B$ | $(A \to B) \times (B \to A)$ |
| không $A$ | $\neg A$, tức là $A \to \mathbf{0}$ |
| với mọi $x : A$, $P(x)$ | $\Pi(x : A)\, P(x)$ |
| có $x : A$ với $P(x)$ | $\Sigma(x : A)\, P(x)$ |
| đúng | $\mathbf{1}$ |
| sai | $\mathbf{0}$ |
| $a$ bằng $b$ | $a = b$ |

Các quy tắc của các kiểu chính là các quy tắc của lôgic. Một chứng minh của $A \times B$ là một cặp chứng minh. Một chứng minh của $A + B$ là một chứng minh của một bên, kèm theo thông tin đó là bên nào. Một chứng minh của $A \to B$ biến các chứng minh của $A$ thành các chứng minh của $B$. Một chứng minh của $\Pi(x : A)\, P(x)$ cho một chứng minh của $P(x)$ với mỗi $x$. Một chứng minh của $\Sigma(x : A)\, P(x)$ là một cặp $(a, u)$ gồm một điểm $a$ và một chứng minh $u : P(a)$.

Dòng cuối là cách đọc của cuốn sách này, với kiểu đồng nhất của @sec:mltt-identity. Các phần tử của nó là các đường của những chương sau.

Dòng “có” đáng được nói thêm. Một phần tử của $\Sigma(x : A)\, P(x)$ chứa điểm của nó: $\mathrm{pr}_1$ lấy điểm đó ra. Vậy “có” trong bảng từ điển là sự tồn tại kèm dữ liệu. Trong Lean, lượng từ tồn tại là một mệnh đề, và không hàm nào trên các chứng minh của nó trả lại điểm của mỗi chứng minh (@prop:univ-exists-truncated). Hai cách đọc cho những định lý khác nhau, như kết quả tiếp theo cho thấy.

::: example ex:mltt-larger-number (Một số lớn hơn cho mỗi số)
Phát biểu “với mỗi $n : \mathbb{N}$ có một $m$ lớn hơn” cần một thứ tự. Định nghĩa $(n < m) := \Sigma(k : \mathbb{N})\, (n + \mathrm{succ}(k) = m)$. Phát biểu trở thành kiểu $\Pi(n : \mathbb{N})\, \Sigma(m : \mathbb{N})\, (n < m)$. Theo @eq:mltt-nat-rules, $n + \mathrm{succ}(0) \equiv \mathrm{succ}(n + 0) \equiv \mathrm{succ}(n)$, nên $\mathrm{refl}_{\mathrm{succ}(n)} : n + \mathrm{succ}(0) = \mathrm{succ}(n)$ theo quy tắc chuyển đổi. Vậy

$$ \lambda n.\, (\mathrm{succ}(n), (0, \mathrm{refl}_{\mathrm{succ}(n)})) : \Pi(n : \mathbb{N})\, \Sigma(m : \mathbb{N})\, (n < m). $$

Chứng minh này chứa hàm chọn ra số lớn hơn: tại $n$, phép chiếu thứ nhất của chứng minh là $\mathrm{succ}(n)$. Định lý dưới đây biến điều này thành một sự kiện tổng quát.
:::

## Ánh xạ chọn

Cho $A$ là một kiểu, $B$ là một họ trên $A$, và $R(x, y)$ là một họ kiểu với $x : A$ và $y : B(x)$. Từ một chứng minh của “với mỗi $x$ có một $y$ với $R(x, y)$” ta được một hàm chọn $y$ theo $x$. Đây là **phép chọn trong lý thuyết kiểu**.

::: theorem thm:mltt-choice-map (Phép chọn trong lý thuyết kiểu) {lean="none: a statement about the Σ-types of the type theory of the volume; the Lean file of the volume is not yet written"}
Có các ánh xạ

$$ \begin{aligned} \mathrm{ac} &: \textstyle\prod_{x : A} \sum_{y : B(x)} R(x, y) \to \sum_{f : \prod_{x : A} B(x)} \prod_{x : A} R(x, f(x)), \\ \mathrm{back} &: \textstyle\sum_{f : \prod_{x : A} B(x)} \prod_{x : A} R(x, f(x)) \to \prod_{x : A} \sum_{y : B(x)} R(x, y), \end{aligned} $$

cùng với một đường $\mathrm{ac}(\mathrm{back}(w)) = w$ với mỗi $w$, và một đường $\mathrm{back}(\mathrm{ac}(g))(x) = g(x)$ với mỗi $g$ và mỗi $x : A$. Chứng minh không dùng tiên đề nào.
:::

Chứng minh đi theo một kế hoạch ngắn. Một hàm $g$ cho một cặp $g(x)$ tại mỗi $x$. Các phép chiếu thứ nhất của nó lập thành hàm chọn, và các phép chiếu thứ hai lập thành chứng minh rằng cách chọn đó là tốt. Ánh xạ kia ghép hai phần trở lại với nhau. Hai hợp thành tính được nhờ β, η và các phép chiếu, sai khác quy tắc η của các cặp, vốn là một đường.

::: proof
Với $g : \Pi(x : A)\, \Sigma(y : B(x))\, R(x, y)$, đặt $f_g := \lambda x.\, \mathrm{pr}_1(g(x))$ và $\mathrm{ac}(g) := (f_g, \lambda x.\, \mathrm{pr}_2(g(x)))$. Ta kiểm tra kiểu của phần thứ hai. Theo quy tắc của $\mathrm{pr}_2$, $\mathrm{pr}_2(g(x)) : R(x, \mathrm{pr}_1(g(x)))$. Theo β, $f_g(x) \equiv \mathrm{pr}_1(g(x))$. Vậy $\mathrm{pr}_2(g(x)) : R(x, f_g(x))$ theo quy tắc chuyển đổi, và $\lambda x.\, \mathrm{pr}_2(g(x)) : \Pi(x : A)\, R(x, f_g(x))$.

Với $w$ trong kiểu Σ, đặt $\mathrm{back}(w) := \lambda x.\, (\mathrm{pr}_1(w)(x), \mathrm{pr}_2(w)(x))$. Ở đây $\mathrm{pr}_2(w)(x) : R(x, \mathrm{pr}_1(w)(x))$, nên cặp này là một phần tử của $\Sigma(y : B(x))\, R(x, y)$.

Hợp thành thứ nhất. Theo β và các quy tắc của các phép chiếu,

$$ \begin{aligned} \mathrm{ac}(\mathrm{back}(w)) &\equiv (\lambda x.\, \mathrm{pr}_1(w)(x),\ \lambda x.\, \mathrm{pr}_2(w)(x)) \\ &\equiv (\mathrm{pr}_1(w), \mathrm{pr}_2(w)) \quad \text{theo } \eta \text{ cho } \Pi. \end{aligned} $$

Theo @prop:mltt-sigma-eta có một đường $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$. Nghịch đảo của đường này, có được nhờ tính đối xứng trong @sec:mltt-identity, là một đường $\mathrm{ac}(\mathrm{back}(w)) = w$.

Hợp thành thứ hai. Cố định $g$ và $x : A$. Dùng β hai lần và các quy tắc của các phép chiếu, ta được

$$ \mathrm{back}(\mathrm{ac}(g))(x) \equiv (\mathrm{pr}_1(g(x)), \mathrm{pr}_2(g(x))). $$

Theo @prop:mltt-sigma-eta cho phần tử $g(x)$, và theo tính đối xứng, cặp này bằng $g(x)$.

Mỗi bước là một quy tắc của @sec:mltt-pi-sigma, mệnh đề của @sec:mltt-identity, hoặc tính đối xứng, được chứng minh bằng J. Vậy không tiên đề nào được dùng.
:::

Hợp thành thứ hai trùng với ánh xạ đồng nhất tại mỗi điểm. Để biến điều này thành $\mathrm{back}(\mathrm{ac}(g)) = g$, ta cần tính ngoại diên của hàm. Mục 4.4 chứng minh tính ngoại diên của hàm, rồi Mục 4.6 biến hai ánh xạ thành một tương đương giữa các kiểu.

Từ “chọn” có thể gây hiểu lầm. Tiên đề chọn của lý thuyết tập hợp cho một hàm chọn ở nơi ta chỉ biết rằng tồn tại một $y$ nào đó. Ở đây giả thiết $g$ đã cho sẵn một $y$ với mỗi $x$, nên không có gì phải chọn. Trong Lean, giả thiết sẽ là một chứng minh của một mệnh đề với lượng từ tồn tại, và mệnh đề đó giấu đi nhân chứng của nó. Ở đó, cùng bước này cần tiên đề chọn của Lean, mà F7 đã nghiên cứu cùng với định lý [[diaconescu-theorem|Diaconescu]] (@thm:lkern-diaconescu).

## Phủ định kép của luật bài trung

Luật bài trung cho một kiểu $A$ là kiểu $A + \neg A$. Bảng từ điển không chứng minh nó cho mọi kiểu cùng một lúc, và khi có tính đơn trị thì dạng tổng quát này sai (Mục 5.8). Nhưng với mỗi kiểu $A$ riêng lẻ, phủ định của $A + \neg A$ là sai.

::: proposition prop:mltt-double-negation (Không thể bác bỏ luật bài trung) {lean="none: a statement about the type theory of the volume; the Lean file of the volume is not yet written"}
Với mỗi kiểu $A$, kiểu $\neg \neg (A + \neg A)$ có một phần tử:

$$ \lambda h.\, h(\mathrm{inr}(\lambda a.\, h(\mathrm{inl}(a)))) : ((A + \neg A) \to \mathbf{0}) \to \mathbf{0}. $$

Chứng minh không dùng tiên đề nào.
:::

::: proof
Cho $h : (A + \neg A) \to \mathbf{0}$. Với $a : A$, ta có $\mathrm{inl}(a) : A + \neg A$, nên $h(\mathrm{inl}(a)) : \mathbf{0}$. Do đó $\lambda a.\, h(\mathrm{inl}(a)) : A \to \mathbf{0}$, và kiểu này là $\neg A$ theo định nghĩa của $\neg$. Khi đó $\mathrm{inr}(\lambda a.\, h(\mathrm{inl}(a))) : A + \neg A$, và $h$ áp dụng cho nó là một phần tử của $\mathbf{0}$. Quy tắc của λ cho phần tử của $((A + \neg A) \to \mathbf{0}) \to \mathbf{0}$, tức là của $\neg \neg (A + \neg A)$. Hạng thức này chỉ dùng các quy tắc của $\Pi$ và $+$.
:::

Nói bằng lời: một phép bác bỏ $h$ của luật bài trung thì bác bỏ $A$, vì từ $a$ nó dựng $\mathrm{inl}(a)$. Phép bác bỏ $A$ ấy lại chính là một chứng minh của bên phải, $\mathrm{inr}$, mà $h$ cũng bác bỏ.

Nói chung ta không có bước đi từ $\neg\neg B$ tới $B$. Một hàm $\Pi(A : \mathcal{U})\, (\neg \neg A \to A)$ mâu thuẫn với tính đơn trị, như Mục 5.8 chứng minh nhờ phép đổi chỗ của $\mathbf{2}$. Vậy $\Pi(A : \mathcal{U})\, (A + \neg A)$ cũng mâu thuẫn với tính đơn trị, vì từ $A + \neg A$ ta được $\neg \neg A \to A$ nhờ các hàm khử của $+$ và của $\mathbf{0}$.

## Bảng từ điển làm mất điều gì

Bảng từ điển đọc mỗi kiểu như một mệnh đề, và điều này có hai cái giá.

- **Các chứng minh mang thông tin.** Kiểu $\mathbf{2}$ có hai phần tử, nên khi xem như một mệnh đề, nó có hai chứng minh khác nhau. Phát biểu “$A$ hoặc $B$” đúng nhờ một chứng minh nói rõ bên nào đúng. Phát biểu “có $x$” đúng nhờ một chứng minh gọi tên $x$. Một nhà toán học nói “có” thường muốn nói ít hơn thế.
- **Một số phát biểu trở nên quá mạnh.** Lấy một hàm $f : A \to B$ và đọc “$f$ là toàn ánh” thành $\Pi(y : B)\, \Sigma(x : A)\, (f(x) = y)$. Theo @thm:mltt-choice-map, từ đó ta được một hàm $s : B \to A$ với $f(s(y)) = y$ với mỗi $y$, tức một nghịch đảo phải của $f$. Trong lý thuyết tập hợp, phát biểu rằng mỗi toàn ánh có một nghịch đảo phải là tiên đề chọn. Bảng từ điển đã khiến “toàn ánh” có nghĩa là “có nghịch đảo phải”.

Chương 5 định nghĩa các kiểu có tính chất như mệnh đề: hai phần tử bất kỳ của chúng bằng nhau. Sau đó Chương 7 thêm một từ thứ hai cho sự tồn tại. Phép chặt cụt mệnh đề $\lVert A \rVert$ không còn giữ thông tin phần tử nào của $A$ đã được cho. “Tồn tại thuần túy (mere existence) một $x$ với $P(x)$” là kiểu $\lVert \Sigma(x : A)\, P(x) \rVert$, và “$A$ hoặc $B$, theo nghĩa tồn tại thuần túy” là $\lVert A + B \rVert$. Với các từ này, tiên đề chọn là một giả thiết có nội dung thật sự, và cuốn sách không bao giờ lặng lẽ giả thiết nó (@sec:mltt-axioms).

::: check chk:mltt-logic

1. Hãy viết kiểu của “với mỗi $n : \mathbb{N}$ có $m : \mathbb{N}$ với $m + m = n$ hoặc $m + m + 1 = n$”. Một chứng minh của nó cho ta điều gì?
2. Hãy đưa ra một phần tử của $A \to \neg \neg A$ với mỗi kiểu $A$.
3. Trong chứng minh của @thm:mltt-choice-map, quy tắc nào làm cho phần thứ hai của $\mathrm{ac}(g)$ có kiểu đúng, và phần nào của chứng minh cần một đường chứ không phải một phán đoán?
:::
