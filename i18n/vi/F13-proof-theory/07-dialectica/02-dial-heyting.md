---
title: "Số học Heyting"
source: content/F13-proof-theory/07-dialectica/02-dial-heyting.md
source_hash: "c5377bbc"
translator: agent
reviewed_by: ""
---

Để so sánh các chứng minh có bằng chứng với các chứng minh không có bằng chứng, ta cần hai lý thuyết chỉ khác nhau ở một điểm. Các tiên đề về số trong hai lý thuyết là như nhau. Logic thì khác nhau: một lý thuyết được phép lập luận bằng phản chứng, còn lý thuyết kia thì không.

## Lý thuyết

Ta dùng ngôn ngữ của $\mathsf{PRA}$ trong @def:hilp-pra. Ngôn ngữ này có dấu đẳng thức, $0$, $S$, và một ký hiệu hàm cho mỗi định nghĩa của một hàm đệ quy nguyên thủy. Vậy $+$, $\cdot$ và phép trừ $\mathbin{\dot -}$ đều có mặt, và cũng có một ký hiệu cho số dư của phép chia cho 2. Các phép nối là $\wedge$, $\vee$, $\rightarrow$ và $\bot$, các lượng từ là $\forall$ và $\exists$, và $\neg A$ là cách viết của $A \rightarrow \bot$. Như trước đây, $x \le y$ là đẳng thức $x \mathbin{\dot -} y = 0$.

::: definition def:dial-heyting-arithmetic (Số học Heyting) {lean="none: Mathlib không có số học trực giác"}
**Số học Heyting** $\mathsf{HA}$ là hệ suy diễn tự nhiên sau đây trong ngôn ngữ của $\mathsf{PRA}$.

1. *Logic.* Chín quy tắc trực giác cho các phép nối (@def:pnd-intuitionistic), các quy tắc cho lượng từ (@def:fnd-forall-rules, @def:fnd-exists-rules) và các quy tắc cho đẳng thức (@def:fnd-equality-rules).
2. *Tiên đề.* Các công thức $S(x) = 0 \rightarrow \bot$, $S(x) = S(y) \rightarrow x = y$ và các đẳng thức định nghĩa của mọi ký hiệu hàm, với các hạng thức tùy ý ở chỗ của các biến.
3. *Quy nạp.* Từ một phép suy dẫn của $A(0)$ và một phép suy dẫn của $A(S(x))$ được phép dùng giả thiết mở $A(x)$, suy ra $A(t)$ với hạng thức $t$ tùy ý. Giả thiết $A(x)$ được rút bỏ. Biến $x$ không được xuất hiện tự do trong các giả thiết mở khác.

Ta viết $\Gamma \vdash_{\mathsf{HA}} A$ nếu có một phép suy dẫn của $A$ với các giả thiết mở thuộc tập hữu hạn $\Gamma$, và viết $\mathsf{HA} \vdash A$ nếu $\Gamma$ rỗng.
:::

Trong chương này, $\mathsf{PA}$ là cùng hệ ấy có thêm quy tắc RAA, quy tắc suy ra $A$ từ một phép suy dẫn của $\bot$ được phép dùng $\neg A$. Lý thuyết này có nhiều ký hiệu hàm hơn lý thuyết của @def:pa-peano-arithmetic. Việc đó không làm thay đổi gì đối với các câu trong ngôn ngữ cũ. Lý thuyết cũ chứng minh rằng mỗi ký hiệu mới đại diện cho một hàm thỏa mãn đúng các đẳng thức cần có (xem phần bàn luận sau @def:hilp-contains-pra). Vậy có thể đọc mỗi ký hiệu mới như một cách viết tắt. Trong ngôn ngữ mới, một công thức bị chặn tương đương với một đẳng thức, và mỗi câu $\Pi_2$ có dạng $\forall x \, \exists y \, P(x, y)$ với $P$ không có lượng từ.

Quy tắc quy nạp cho ta tiên đề quen thuộc $A(0) \wedge \forall x \, (A(x) \rightarrow A(S(x))) \rightarrow \forall x \, A(x)$, và tiên đề này cho lại quy tắc ấy. Ta thích dùng quy tắc hơn, vì các chứng minh dưới đây đi qua một phép suy dẫn theo từng quy tắc một.

Lý thuyết $\mathsf{HA}$ mất điều gì? Nó không có luật tổng quát $A \vee \neg A$. Nhưng một luật không đúng cho tất cả các công thức cùng một lúc vẫn có thể đúng cho các công thức đơn giản.

::: lemma lem:dial-decidable (Các công thức không có lượng từ) {lean="none: Mathlib không có số học trực giác"}
Cho $P$ là một công thức không có lượng từ. Khi đó $\mathsf{HA} \vdash P \vee \neg P$. Vậy $\mathsf{HA}$ chứng minh $\neg \neg P \rightarrow P$, và mọi luật cổ điển cho các công thức không có lượng từ đều đúng trong $\mathsf{HA}$.
:::

::: proof
Với một đẳng thức, đây là @exr:dial-equality-decidable. Hai phép quy nạp là đủ, và lời giải của bài tập ấy chỉ dùng @def:dial-heyting-arithmetic. Công thức $\bot$ bị bác bỏ, vì $\bot \rightarrow \bot$ suy dẫn được. Nếu $P$ và $Q$ đều đã được quyết định thì $P \wedge Q$, $P \vee Q$ và $P \rightarrow Q$ cũng vậy: có bốn trường hợp, và trong mỗi trường hợp, bảng chân trị là một phép suy dẫn trực giác. Chẳng hạn, từ $\neg P$ ta được $P \rightarrow Q$ nhờ quy tắc cho $\bot$.

Nếu có $P \vee \neg P$ và cũng có $\neg \neg P$ thì trường hợp thứ hai cho ta $\bot$, và do đó ta có $P$.
:::

Bổ đề này là một mệnh đề về bằng chứng. Một chương trình có thể tính hai vế của một đẳng thức rồi so sánh chúng. Khi có một lượng từ thì việc này không còn làm được nữa, và trong @sec:dial-realizability ta sẽ thấy rằng khi ấy luật không đúng.

## Các chứng minh cổ điển trong trang phục trực giác

Mục 3.7 của F7 có một phép dịch logic mệnh đề cổ điển sang logic trực giác (@def:cuho-negative). Ta mở rộng phép dịch này cho số học. Công thức $A^N$ có được từ $A$ theo các mệnh đề
$$ \begin{aligned} (t = u)^N &= (t = u) , & (A \wedge B)^N &= A^N \wedge B^N , & (A \vee B)^N &= \neg (\neg A^N \wedge \neg B^N) , \\ \bot^N &= \bot , & (A \rightarrow B)^N &= A^N \rightarrow B^N , & (\exists x \, A)^N &= \neg \forall x \, \neg A^N , \\ & & (\forall x \, A)^N &= \forall x \, A^N . & & \end{aligned} $$ {#eq:dial-negative}
Trong F7, trước mỗi nguyên tử có hai dấu phủ định. Ở đây ta có thể bỏ chúng đi, vì một đẳng thức $P$ tương đương với $\neg \neg P$ trong $\mathsf{HA}$. Mệnh đề mới cho $\exists$ đi theo mệnh đề cho $\vee$. Nó không khẳng định rằng có một nhân chứng. Nó chỉ khẳng định rằng không phải mọi số đều thất bại.

::: example ex:dial-even-negative (Chẵn hoặc lẻ)
Câu sẽ đi cùng ta suốt cả chương nói rằng mỗi số là chẵn hoặc lẻ:
$$ E = \forall x \, \bigl( \exists y \, (x = 2y) \vee \exists y \, (x = 2y + 1) \bigr) . $$ {#eq:dial-even}
Đi từ trong ra ngoài, các mệnh đề cho ta
$$ E^N = \forall x \, \neg \bigl( \neg \neg \forall y \, \neg (x = 2y) \wedge \neg \neg \forall y \, \neg (x = 2y + 1) \bigr) . $$
Trong bổ đề dưới đây, ta thấy rằng $\neg \neg \forall y \, \neg P$ tương đương với $\forall y \, \neg P$. Vậy $E^N$ nói rằng: không có $x$ nào mà ở cả hai vế, mọi $y$ đều thất bại. Bằng chứng cho $E$ là một vế cùng với một số $y$. Phép dịch đã bỏ mất cả hai thứ này.
:::

::: lemma lem:dial-stable (Các công thức đã dịch là ổn định) {lean="none: Mathlib không có số học trực giác"}
Với mỗi công thức $A$, ta có $\mathsf{HA} \vdash \neg \neg A^N \rightarrow A^N$.
:::

::: proof
Ta quy nạp theo $A$. Với các đẳng thức, đây là @lem:dial-decidable. Với $\bot$, $\wedge$, $\rightarrow$ và $\vee$, chứng minh của @lem:cuho-stable dùng được mà không phải thay đổi gì. Công thức $(\exists x \, A)^N$ là một phủ định, và $\neg \neg \neg C \rightarrow \neg C$ đúng trong logic trực giác. Với $(\forall x \, A)^N = \forall x \, A^N$, giả sử $\neg \neg \forall x \, A^N$. Nếu $\neg A^N$ thì $\neg \forall x \, A^N$, và đây là một mâu thuẫn. Vậy $\neg \neg A^N$, và theo giả thiết quy nạp ta có $A^N$. Biến $x$ không tự do trong giả thiết, nên ta được phép kết luận $\forall x \, A^N$.
:::

::: theorem thm:dial-negative (Phép dịch âm) {lean="none: Mathlib không có số học trực giác"}

1. Ta có $\Gamma \vdash_{\mathsf{PA}} A$ khi và chỉ khi $\Gamma^N \vdash_{\mathsf{HA}} A^N$, trong đó $\Gamma^N$ là tập mọi $B^N$ với $B$ thuộc $\Gamma$.
2. Nếu $\vee$ và $\exists$ không xuất hiện trong $A$ thì $\mathsf{PA} \vdash A$ khi và chỉ khi $\mathsf{HA} \vdash A$.
3. Nếu một trong hai lý thuyết $\mathsf{PA}$ và $\mathsf{HA}$ chứng minh $\bot$ thì lý thuyết kia cũng vậy.
:::

::: proof
*Phần 1, từ trái sang phải.* Ta quy nạp theo phép suy dẫn trong $\mathsf{PA}$ và xét quy tắc cuối. Một giả thiết mở chuyển thành bản dịch của nó. Các quy tắc cho $\wedge$ và $\rightarrow$, quy tắc cho $\bot$ và hai quy tắc cho $\forall$ chuyển thành chính các quy tắc ấy, vì phép dịch giữ nguyên các ký hiệu này và $A(t)^N$ là $A^N(t)$. Hai quy tắc cho đẳng thức cũng vậy. Các tiên đề không chứa $\vee$ và cũng không chứa $\exists$, nên chúng là bản dịch của chính chúng. Quy tắc quy nạp chuyển thành quy tắc quy nạp cho công thức $A^N$. Các quy tắc cho $\vee$ và quy tắc RAA được xét trong chứng minh của @prop:cuho-double-negation. Khi thay @lem:cuho-stable bằng @lem:dial-stable, chứng minh ấy cũng dùng được ở đây. Còn lại hai quy tắc.

- *Đưa vào $\exists$.* Ta có $A^N(t)$ và cần $\neg \forall x \, \neg A^N(x)$. Giả sử $\forall x \, \neg A^N(x)$. Khi đó $\neg A^N(t)$, và đây là một mâu thuẫn.
- *Loại bỏ $\exists$.* Ta có $\neg \forall x \, \neg A^N(x)$, và một phép suy dẫn của $C^N$ từ $A^N(x)$ cùng với các giả thiết khác mà trong đó $x$ không tự do. Giả sử $\neg C^N$. Khi đó $A^N(x)$ dẫn đến một mâu thuẫn, nên $\neg A^N(x)$. Biến $x$ không tự do trong giả thiết mở nào, và do đó $\forall x \, \neg A^N(x)$. Điều này mâu thuẫn với tiền đề thứ nhất. Ta đã chỉ ra $\neg \neg C^N$, và $C^N$ suy ra từ đó, theo @lem:dial-stable.

*Phần 1, từ phải sang trái.* Mỗi phép suy dẫn trong $\mathsf{HA}$ là một phép suy dẫn trong $\mathsf{PA}$. Và trong $\mathsf{PA}$, mỗi công thức $A$ tương đương với $A^N$, vì các mệnh đề chỉ dùng các phép tương đương cổ điển giữa $\vee$ và $\neg (\neg \cdot \wedge \neg \cdot)$, giữa $\exists$ và $\neg \forall \neg$.

*Phần 2.* Nếu $\vee$ và $\exists$ không xuất hiện trong $A$ thì $A^N = A$. *Phần 3* là phần 2 với $A = \bot$.
:::

Định lý này là của Gödel và của Gentzen, hai người tìm ra nó một cách độc lập năm 1933. Nó có hai hệ quả. Thứ nhất, $\mathsf{HA}$ không phải là một lý thuyết an toàn hơn $\mathsf{PA}$. Nếu một trong hai lý thuyết phi mâu thuẫn thì lý thuyết kia cũng vậy, và để thấy điều này ta không cần số thứ tự nào. Chứng minh của định lý là một thủ tục biến đổi một phép suy dẫn theo từng dòng, nên ngay $\mathsf{PRA}$ đã chứng minh rằng hai mệnh đề về tính phi mâu thuẫn tương đương với nhau. Thứ hai, mọi định lý của $\mathsf{PA}$ có dạng $\forall \vec{x} \, P$ với $P$ không có lượng từ đều là định lý của $\mathsf{HA}$: hãy thay mỗi $P \vee Q$ ở bên trong bằng $\neg (\neg P \wedge \neg Q)$, và @lem:dial-decidable cho phép làm điều này. Nói riêng, $\mathsf{HA}$ chứng minh mọi định lý không có lượng từ của $\mathsf{PRA}$, chẳng hạn mọi luật của $+$, $\cdot$ và $\le$.

@fig:dial-translations cho thấy con đường ở phía trước ta.

::: figure fig:dial-translations {fig=f13-dial-translations width=0.95}
Các lý thuyết của chương này và những con đường giữa chúng. Phép dịch âm dẫn từ $\mathsf{PA}$ đến $\mathsf{HA}$. Phép dịch Friedman dẫn từ $\mathsf{HA}$ đến chính $\mathsf{HA}$. Từ đó, ba cách đọc bằng chứng dẫn đến các chương trình và đến các hạng thức của Hệ T.
:::

Điều mà định lý không cho ta là một nhân chứng. Từ một chứng minh của $\exists y \, P(y)$ trong $\mathsf{PA}$, ta được một chứng minh của $\neg \forall y \, \neg P(y)$ trong $\mathsf{HA}$, và đây là một mệnh đề không có bằng chứng. @sec:dial-friedman đem nhân chứng trở lại.

::: check chk:dial-heyting

1. Dịch $\exists x \, \forall y \, (f(x) \le f(y))$ theo @eq:dial-negative. Hãy nói bằng lời kết quả khẳng định điều gì.
2. Quy tắc nào của $\mathsf{PA}$ là quy tắc duy nhất không có trong $\mathsf{HA}$? Chứng minh của @thm:dial-negative xét quy tắc này ở chỗ nào?
3. Lý thuyết $\mathsf{HA}$ chứng minh $\neg \neg (A \vee \neg A)$ với mỗi công thức $A$. Vì sao điều này không mâu thuẫn với việc có những công thức $A$ mà $\mathsf{HA}$ không chứng minh $A \vee \neg A$?
:::
