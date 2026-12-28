---
title: "Lý thuyết một định nghĩa quy nạp"
source: content/F13-proof-theory/12-beyond-predicativity/02-impd-inductive.md
source_hash: "677dbaf4"
translator: agent
reviewed_by: ""
---

Tin đồn và trò chơi có cùng một dạng. Có một tập gồm những thứ có thể là phần tử, và có một bước nhận một tập rồi cho ra những thứ được đưa vào khi toàn bộ tập ấy đã có mặt.

## Các toán tử và các giai đoạn của chúng

::: definition def:impd-inductive-definition (Định nghĩa quy nạp) {lean="none: dự kiến nối với điểm bất động nhỏ nhất của một ánh xạ đơn điệu trong Mathlib"}
Cho $S$ là một tập hợp. Một **định nghĩa quy nạp** trên $S$ là một toán tử $\Phi$ từ các tập con của $S$ đến các tập con của $S$ có tính *đơn điệu*: nếu $X \subseteq Y$ thì $\Phi(X) \subseteq \Phi(Y)$. Một tập $X \subseteq S$ là *đóng* nếu $\Phi(X) \subseteq X$, và là một *điểm bất động* nếu $\Phi(X) = X$. Bằng đệ quy theo các số thứ tự, ta đặt
$$ I^{<\alpha} = \bigcup_{\beta < \alpha} I^{\beta} , \qquad I^{\alpha} = \Phi(I^{<\alpha}) . $$ {#eq:impd-stages}
*Giai đoạn* của $x$ là số thứ tự $\alpha$ nhỏ nhất với $x \in I^{\alpha}$, nếu có một số như vậy.
:::

Toán tử @eq:impd-rumor là một [[inductive-definition|định nghĩa quy nạp]] trên các số nguyên dương. Ở đây $I^{<0} = \emptyset$, $I^0 = \{1\}$ và $I^1 = \{1, 2, 4\}$. Với trò chơi, gọi $\Phi(X)$ là tập mọi vị trí mà mỗi nước đi từ đó đều dẫn vào $X$. Khi đó $I^{<\omega}$ là tập mọi số tự nhiên, và $I^{\omega}$ có thêm phần tử *nói*.

::: proposition prop:impd-stages (Hai cách nhìn khớp với nhau) {lean="none: dự kiến nối với một định lý của Mathlib về việc đạt tới điểm bất động nhỏ nhất bằng các giai đoạn"}
Cho $\Phi$ là một định nghĩa quy nạp trên $S$.

1. Nếu $\beta < \alpha$ thì $I^{\beta} \subseteq I^{\alpha}$.
2. Có một số thứ tự $\alpha$ với $I^{\alpha} = I^{<\alpha}$.
3. Với một $\alpha$ như vậy, tập $I = I^{<\alpha}$ là đóng, và là tập con của mỗi tập đóng. Nó cũng là điểm bất động nhỏ nhất của $\Phi$. Mọi $I^{\beta}$ đều là tập con của $I$.
:::

::: proof
Chứng minh này nằm trong lý thuyết tập hợp.

*Phần 1.* Nếu $\beta < \alpha$ thì $I^{<\beta} \subseteq I^{<\alpha}$, vì hợp thứ hai có nhiều tập hơn. Toán tử $\Phi$ đơn điệu, nên $I^{\beta} \subseteq I^{\alpha}$. Từ đó suy ra $I^{<\alpha} \subseteq I^{\alpha}$ với mọi $\alpha$.

*Phần 2.* Giả sử không có $\alpha$ nào như vậy. Khi đó mỗi tập $N_{\alpha} = I^{\alpha} \setminus I^{<\alpha}$ có một phần tử. Với $\beta < \alpha$, hai tập $N_{\beta}$ và $N_{\alpha}$ không có phần tử chung, vì $N_{\beta} \subseteq I^{<\alpha}$. Vậy $\alpha \mapsto N_{\alpha}$ sẽ là một đơn ánh từ mọi số thứ tự vào tập mọi tập con của $S$. Điều này không thể xảy ra, theo @thm:crd-hartogs.

*Phần 3.* Ta có $\Phi(I) = I^{\alpha} = I$, nên $I$ là một điểm bất động, và nó đóng. Bây giờ cho $X$ là một tập đóng bất kỳ. Ta chỉ ra $I^{\beta} \subseteq X$ bằng quy nạp theo $\beta$. Nếu điều này đúng với mọi số thứ tự nhỏ hơn $\beta$ thì $I^{<\beta} \subseteq X$, và
$$ I^{\beta} = \Phi(I^{<\beta}) \subseteq \Phi(X) \subseteq X . $$
Vậy $I \subseteq X$. Một điểm bất động là một tập đóng, nên $I$ là điểm bất động nhỏ nhất. Với $X = I$, ta được $I^{\beta} \subseteq I$ với mọi $\beta$.
:::

Ta gọi $I$ là tập mà $\Phi$ *định nghĩa*. Nó là giao của mọi tập đóng, như trong @eq:impd-outside. Nếu $S$ là tập các số tự nhiên thì có thể chọn số thứ tự trong phần 2 là đếm được (@exr:impd-countable).

## Phần mà ta đạt tới được

Trò chơi cho ta định nghĩa quy nạp hữu ích nhất. Cho $\sqsubset$ là một quan hệ trên $S$, và gọi $\Phi(X)$ là tập mọi $x$ sao cho mỗi $y \sqsubset x$ đều thuộc $X$. Tập mà $\Phi$ định nghĩa là **phần đạt tới được** của $\sqsubset$. Trong một trò chơi, $y \sqsubset x$ có nghĩa là có một nước đi dẫn từ $x$ đến $y$. Các phần tử của [[accessible-part|phần đạt tới được]] là những phần tử mà từ đó ta không thể đi xuống mãi mãi (@exr:impd-accessible).

::: example ex:impd-accessible (Một thứ tự có một nhánh giảm vô hạn)
Hãy sắp các số tự nhiên như sau: trước hết là mọi số chẵn theo thứ tự thông thường, và sau chúng là mọi số lẻ theo thứ tự ngược lại.
$$ 0 \sqsubset 2 \sqsubset 4 \sqsubset \cdots \qquad \cdots \sqsubset 5 \sqsubset 3 \sqsubset 1 $$
Số $2k$ có giai đoạn $k$. Sau những vòng này, không có gì mới được đưa vào. Mỗi số lẻ $x$ có phần tử đứng trước là số lẻ $x + 2$, nên không phải mọi phần tử đứng trước $x$ đều là số chẵn. Vậy tập các số chẵn là đóng, và nó là phần đạt tới được (@fig:impd-accessible). Nhánh $1, 3, 5, \dots$ giảm mãi mãi.
:::

::: figure fig:impd-accessible {fig=f13-impd-accessible width=0.95}
Thứ tự của ví dụ. Các số chẵn được đưa vào từng số một, với các giai đoạn $0, 1, 2, \dots$. Không số lẻ nào được đưa vào, vì ở dưới nó luôn có một số lẻ khác.
:::

## Các tiên đề

Bây giờ ta muốn có một lý thuyết nói về những tập như vậy. Một toán tử trên các tập số tự nhiên được cho bởi một công thức. Cho $A(P, x)$ là một công thức của ngôn ngữ số học có thêm một ký hiệu mới $P$ cho một tập hợp và không có biến tự do nào ngoài $x$. Công thức này cho ta toán tử đưa một tập $X$ đến tập mọi $n$ sao cho $A(X, n)$ đúng. Ta gọi $A$ là *dương* nếu $\neg P(t)$ không xuất hiện trong nó, với bất kỳ $t$ nào, khi nó ở dạng chuẩn phủ định (@def:focl-negation-normal-form). Khi đó toán tử là đơn điệu. Nếu ta làm cho $P$ lớn hơn thì không literal $P(t)$ nào chuyển từ đúng sang sai, và $\wedge$, $\vee$, $\forall$ và $\exists$ giữ tính chất này.

Tin đồn được cho bởi công thức dương
$$ x = 1 \; \vee \; \exists y \, \bigl( P(y) \wedge x = 2y \bigr) \; \vee \; \exists y \, \bigl( P(y) \wedge x = 3y + 1 \bigr) , $$ {#eq:impd-rumor-formula}
và phần đạt tới được của $\sqsubset$ được cho bởi $\forall y \, ( y \not\sqsubset x \vee P(y) )$, nếu $\sqsubset$ được cho bởi một công thức.

::: definition def:impd-id1 (Lý thuyết $\mathsf{ID}_1$) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Ngôn ngữ của $\mathsf{ID}_1$ có các ký hiệu của $\mathcal{L}_A(X)$ (@def:gent-pax) và một ký hiệu mới $I_A$ cho mỗi công thức dương $A(P, x)$ của $\mathcal{L}_A$ có thêm $P$. **Lý thuyết một định nghĩa quy nạp** $\mathsf{ID}_1$ có các tiên đề của $\mathsf{Q}$ và tiên đề quy nạp cho mỗi công thức của ngôn ngữ mới. Với mỗi $A$ và mỗi công thức $F(x)$ của ngôn ngữ mới, nó có các tiên đề
$$ \forall x \, \bigl( A(I_A, x) \rightarrow I_A(x) \bigr) , $$ {#eq:impd-id-closed}
$$ \forall x \, \bigl( A(F, x) \rightarrow F(x) \bigr) \rightarrow \forall x \, \bigl( I_A(x) \rightarrow F(x) \bigr) . $$ {#eq:impd-id-least}
Ở đây $A(F, x)$ là công thức $A$ với $F(t)$ ở chỗ của mỗi $P(t)$. Công thức $F$ có thể có thêm các biến tự do khác.
:::

Tiên đề thứ nhất nói rằng $I_A$ là đóng. Tiên đề thứ hai nói rằng $I_A$ là tập đóng nhỏ nhất, trong chừng mực mà ngôn ngữ nói được điều này: $I_A$ là tập con của mỗi tập đóng có một công thức $F$. Các toán tử là những công thức không có $X$ và không có các ký hiệu $I_B$. Vậy bên trong một toán tử không có điểm bất động nào được dùng, và đó là chữ “một” trong tên của [[theory-id1|lý thuyết một định nghĩa quy nạp]]. Nhưng $F$ có thể chứa mọi ký hiệu, kể cả chính $I_A$. Đây là chỗ mà vòng luẩn quẩn của @sec:impd-opening đi vào lý thuyết.

Nếu $I_A$ là tập mà $A$ định nghĩa thì mọi tiên đề đều đúng, theo @prop:impd-stages, với mỗi tập $M$ ở chỗ của $X$. Vậy nói về [[proof-theoretic-ordinal|số thứ tự chứng minh]] của $\mathsf{ID}_1$ là có nghĩa. Trong @def:gent-proof-theoretic-ordinal, ta chỉ phải cho phép thêm các ký hiệu $I_A$, với ý nghĩa này.

::: example ex:impd-id1-uses (Ba cách dùng lược đồ)
*Một điểm bất động.* Lý thuyết $\mathsf{ID}_1$ chứng minh $I_A(x) \rightarrow A(I_A, x)$. Hãy lấy chính $A(I_A, x)$ làm $F(x)$. Theo @eq:impd-id-closed, $F(x)$ kéo theo $I_A(x)$. Vì $A$ dương, $A(F, x)$ kéo theo $A(I_A, x)$, và đó là $F(x)$. Vậy $F$ là đóng, và @eq:impd-id-least cho ta khẳng định này.

*Một chứng minh từ bên ngoài.* Với tin đồn, hãy lấy công thức $x \neq 3 \wedge x \neq 5 \wedge x \neq 10$ làm $F(x)$. Công thức này là đóng, như ta đã thấy trong @sec:impd-opening. Vậy $\mathsf{ID}_1$ chứng minh rằng 10 không thuộc tập ấy.

*Quy nạp siêu hạn.* Cho $\mathrm{Acc}$ là ký hiệu cho phần đạt tới được của một quan hệ $\sqsubset$. Khi đó $A(F, x)$ nói rằng $F$ đúng với mọi $y \sqsubset x$. Vậy tiền đề của @eq:impd-id-least là công thức $\mathrm{Prog}_\sqsubset(F)$ của @eq:gent-ti, và tiên đề trở thành
$$ \mathrm{Prog}_\sqsubset(F) \rightarrow \forall x \, \bigl( \mathrm{Acc}(x) \rightarrow F(x) \bigr) . $$ {#eq:impd-acc-induction}
:::

Đây là sức mạnh của $\mathsf{ID}_1$. Trong $\mathsf{PA}(X)$, mỗi lần ta chứng minh quy nạp siêu hạn cho một công thức, và một thứ tự dài hơn cần một công thức phức tạp hơn. Ở đây một tập chung làm việc này cho tất cả các công thức $F$ cùng một lúc. Nếu $\mathsf{ID}_1$ chứng minh rằng một số thuộc $\mathrm{Acc}$ thì nó chứng minh quy nạp đến số này cho mỗi công thức của ngôn ngữ của nó, kể cả cho các công thức nói về $\mathrm{Acc}$. Trong @sec:impd-lower, ta dùng điều này để đi lên, nhưng trước hết ta cần có tên cho những số thứ tự lớn.

::: check chk:impd-inductive

1. Đối với tin đồn, những số nào thuộc $I^{<3}$, và những số nào thuộc $I^3$ nhưng không thuộc $I^{<3}$?
2. Cho $y \sqsubset x$ có nghĩa là $y$ là một ước thực sự của $x$, với các số nguyên dương. Phần đạt tới được là gì, và giai đoạn của 12 là bao nhiêu?
3. Đối với toán tử của tin đồn, tiên đề nào của $\mathsf{ID}_1$ sẽ sai nếu $I_A$ là tập mọi số? Hãy nêu một công thức $F$.
:::
