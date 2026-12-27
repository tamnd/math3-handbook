---
title: "Điều này nói gì về P và NP"
source: content/F13-proof-theory/09-bounded-arithmetic/08-barm-complexity.md
source_hash: "545e942b"
translator: agent
reviewed_by: ""
---

Định lý nhân chứng đi từ chứng minh đến chương trình. Vậy nếu ta tin rằng không có chương trình nhanh nào cho một bài toán, thì ta cũng biết rằng $\mathsf{S}^1_2$ không có chứng minh cho một mệnh đề nào đó. Mục này áp dụng định lý cho các tập thuộc NP và cho biết những gì đã biết về các lý thuyết ở cao hơn. Mục kết thúc với những câu hỏi mà ngày nay chưa ai trả lời được.

## Khi cả hai câu trả lời đều có nhân chứng ngắn

Một tập thuộc NP có các nhân chứng ngắn cho câu trả lời “có”. Một số tập còn có các nhân chứng ngắn cho câu trả lời “không”. Khi đó có một chương trình nhanh quyết định tập ấy không? Nói chung, người ta chưa biết điều này. Nhưng nếu lý do chứng minh được trong $\mathsf{S}^1_2$ thì có một chương trình như vậy.

::: corollary cor:barm-delta (Chứng minh được là thuộc NP và coNP) {lean="none: dựa trên định lý nhân chứng, mà ở đây chưa có chứng minh bằng Lean"}
Cho $A(x)$ là một công thức $\Sigma^b_1$ và $B(x)$ là một công thức $\Pi^b_1$, không có biến tự do nào khác. Nếu $\mathsf{S}^1_2$ chứng minh $\forall x \, (A(x) \leftrightarrow B(x))$ thì tập mà $A$ định nghĩa thuộc P.
:::

::: proof
Công thức $A(x)$ là $\exists y \le t(x) \, D(x, y)$ và $\neg B(x)$ là $\exists y \le s(x) \, E(x, y)$, với $D$ và $E$ là các công thức không có lượng từ. Lượng từ có thể vắng mặt, và khi đó ta thêm một lượng từ không có tác dụng gì. Lý thuyết $\mathsf{S}^1_2$ chứng minh rằng với mỗi $x$, $A(x)$ đúng hoặc $\neg A(x)$ đúng, và rằng nếu $\neg A(x)$ đúng thì $\neg B(x)$ cũng đúng. Vậy nó chứng minh
$$ \forall x \, \exists w \; \Bigl( \bigl( w \le t(x) \wedge D(x, w) \bigr) \vee \bigl( w \le s(x) \wedge E(x, w) \bigr) \Bigr) . $$
Phần đứng sau $\exists w$ không có lượng từ. Theo @thm:barm-witnessing, một hàm $f$ thuộc $\mathsf{FP}$ tìm ra một số $w$ như vậy. Để quyết định xem $A(x)$ có đúng hay không, hãy tính $w = f(x)$ và thử phần thứ nhất. Nếu phần ấy đúng thì $w$ là một nhân chứng cho $A(x)$. Nếu phần ấy sai thì phần thứ hai đúng, nên $\neg B(x)$ đúng và $A(x)$ sai. Cả hàm lẫn phép thử đều mất thời gian đa thức.
:::

::: example ex:barm-factoring (Các thừa số)
Gọi $F$ là tập các cặp $\langle x, k \rangle$ sao cho $x > 0$ có một ước nguyên tố nhỏ hơn $k$. Một nhân chứng cho câu trả lời “có” là chính ước ấy. Một nhân chứng cho câu trả lời “không” là danh sách mọi ước nguyên tố của $x$: ta kiểm tra rằng chúng là số nguyên tố, rằng tích của chúng, kể cả lặp lại, là $x$, và rằng không có ước nào trong đó nhỏ hơn $k$. Vậy $F$ thuộc NP và thuộc coNP. Một chương trình nhanh cho $F$ sẽ tìm được các thừa số của mỗi số, bằng một phép tìm kiếm $k$ theo từng chữ số.

Chưa ai biết một chương trình như vậy. Lý do mà nhân chứng cho câu trả lời “không” là đúng là một định lý: một số nguyên tố là ước của tích một danh sách các số nguyên tố thì là một trong các số ấy. Đối với ví dụ của ta, định lý này đúng thôi là chưa đủ. Nếu $\mathsf{S}^1_2$ chứng minh được định lý này, và chứng minh được cả rằng mỗi $x > 0$ là tích của một danh sách như vậy, thì theo hệ quả, ta có thể phân tích các số thành thừa số trong thời gian đa thức.
:::

Ta có thể đọc hệ quả này theo cả hai chiều. Nó biến một chứng minh trong một lý thuyết yếu thành một chương trình nhanh. Và nếu một tập thuộc cả NP và coNP mà không thuộc P, thì lý do khiến nó thuộc cả hai lớp cần nhiều hơn $\mathsf{S}^1_2$.

::: pitfall pit:barm-independence (Điều ta chưa chỉ ra)
Định lý có nói rằng $\mathsf{S}^1_2$ không chứng minh $\mathrm{P} = \mathrm{NP}$, hay nói rằng nó không chứng minh $\mathrm{P} \ne \mathrm{NP}$ không? Định lý không nói điều nào trong hai điều ấy. Một chứng minh của $\mathrm{P} = \mathrm{NP}$ trong $\mathsf{S}^1_2$ sẽ dẫn đến một chương trình nhanh cho một tập NP-đầy đủ, và ta không biết rằng không có chương trình nào như vậy. Định lý nối hai điều chưa biết với nhau, và nó không quyết định điều nào trong hai điều ấy.
:::

## Các lý thuyết ở cao hơn

Với $i \ge 2$, các hàm được phép đặt câu hỏi. Nhắc lại từ D14 rằng $\Delta^p_{i}$ là lớp các tập được quyết định trong thời gian đa thức với một lời sấm thuộc $\Sigma^p_{i - 1}$ (@def:phie-delta). Hai định lý sau được phát biểu không kèm chứng minh. Chúng nói về các lý thuyết của Buss, và theo @sec:barm-theories, chúng cũng nói về các lý thuyết của ta.

::: theorem thm:barm-higher (Buss) {lean="none: chỉ phát biểu; Mathlib không có các lý thuyết của số học bị chặn"}
Cho $i \ge 1$.

1. Nếu $\mathsf{S}^i_2 \vdash \forall x \, \exists y \, A(x, y)$ với $A$ thuộc $\Sigma^b_i$, thì có một hàm tính được trong thời gian đa thức với một lời sấm thuộc $\Sigma^p_{i - 1}$ tìm ra $y$ từ $x$. Mỗi hàm như vậy đều đến từ một chứng minh trong $\mathsf{S}^i_2$.
2. Hai lý thuyết $\mathsf{S}^{i + 1}_2$ và $\mathsf{T}^i_2$ chứng minh cùng các câu $\forall x \, A(x)$ với $A$ thuộc $\Sigma^b_{i + 1}$.
:::

Phần 1 có chứng minh gần giống như chứng minh định lý của ta [@buss1998fragments, Mục 3.2]. Theo phần 2, hai lý thuyết ấy nhiều nhất chỉ khác nhau ở các câu phức tạp hơn. Chúng có thật sự khác nhau không?

::: theorem thm:barm-collapse (Các lý thuyết bằng nhau và hệ phân cấp) {lean="none: chỉ phát biểu; Mathlib không có các lý thuyết của số học bị chặn"}
Cho $i \ge 1$.

1. (Krajíček, Pudlák và Takeuti) Nếu $\mathsf{T}^i_2 = \mathsf{S}^{i + 1}_2$ thì $\Sigma^p_{i + 2} = \Pi^p_{i + 2}$. Khi đó hệ phân cấp đa thức sụp đổ xuống mức này.
2. (Krajíček) Nếu $\mathsf{S}^i_2 = \mathsf{T}^i_2$ thì mỗi tập thuộc $\Delta^p_{i + 1}$ được quyết định trong thời gian đa thức với $O(\log n)$ câu hỏi cho một lời sấm thuộc $\Sigma^p_i$, trong đó $n$ là độ dài của đầu vào.
:::

Các nguồn là [@krajicek1991] và [@krajicek1993, Hệ quả 2.2]. Trong phần 1, một điều còn mạnh hơn cũng đúng: S. Buss và D. Zambella đã chỉ ra rằng khi đó $\mathsf{T}^i_2$ chứng minh sự sụp đổ, và rằng $\mathsf{T}^i_2$ bằng toàn bộ hợp $\mathsf{S}_2$ [@buss1995a; @zambella1996]. Trong phần 2, kết luận với $i = 1$ là $\mathrm{P}^{\mathrm{NP}}$ bằng $\mathrm{P}^{\mathrm{NP}[\log]}$ (@def:phie-few). Người ta chưa biết đẳng thức này có đúng hay không, và cũng chưa biết nó có làm cho hệ phân cấp sụp đổ hay không. Vậy hai loại bước trong cái thang @eq:barm-ladder có các điều kiện khác nhau.

Nếu ta thêm một ký hiệu $\alpha$ cho một tập mà các tiên đề không nói gì về nó, thì câu hỏi thứ hai có câu trả lời: $\mathsf{S}^i_2(\alpha)$ và $\mathsf{T}^i_2(\alpha)$ khác nhau với mọi $i \ge 1$ [@krajicek1993, Hệ quả 3.14]. Chứng minh tìm ra một lời sấm mà đối với nó, hai lớp tập ấy khác nhau.

## Các chứng minh ngắn trong logic mệnh đề

Giả sử $\mathsf{S}^1_2$ chứng minh $\forall x \, B(x)$ với $B$ không có lượng từ. Với mỗi độ dài $n$, mệnh đề “$B(x)$ đúng với mọi $x$ có $n$ chữ số” viết được thành một công thức của logic mệnh đề. Công thức ấy có một biến cho mỗi chữ số và thêm các biến cho các bước của phép tính, và nó là một hằng đúng. Trong hệ *Frege mở rộng*, một chứng minh trong logic mệnh đề còn được phép đưa vào một biến mới làm cách viết tắt của một công thức. Năm 1975, S. Cook chứng minh rằng các hằng đúng như vậy có các chứng minh với độ dài không vượt quá một đa thức theo $n$, nếu mệnh đề là một đẳng thức chứng minh được trong lý thuyết $\mathsf{PV}$ của ông [@cook1975]. Ông dùng phép hợp giải mở rộng, và hai hệ này chỉ khác nhau nhiều nhất một đa thức. Theo một định lý của Buss, $\mathsf{S}^1_2$ không chứng minh được nhiều câu $\forall x \, B(x)$ hơn $\mathsf{PV}$ [@buss1998fragments, Mục 3.3.1], nên các định lý của $\mathsf{S}^1_2$ cũng có các chứng minh ngắn. Để chỉ ra rằng $\mathsf{S}^1_2$ *không* chứng minh một câu đúng $\forall x \, B(x)$ nào đó, chỉ cần chỉ ra rằng các hằng đúng của câu ấy cần các chứng minh dài. “Dài” nghĩa là dài hơn mỗi đa thức theo $n$. Chưa ai biết một cận dưới nào như vậy cho bất kỳ hằng đúng nào (tháng 12 năm 2026). Cuốn sách dự kiến D24 nói về độ dài của các chứng minh trong logic mệnh đề.

## Các câu hỏi còn mở

Đây là tình trạng vào tháng 12 năm 2026. Ta không biết câu trả lời nào đã qua phản biện cho bất kỳ câu hỏi nào trong số này.

- Đẳng thức $\mathrm{P} = \mathrm{NP}$ có đúng không? Hệ phân cấp đa thức có sụp đổ không?
- Đẳng thức $\mathsf{S}^i_2 = \mathsf{T}^i_2$ có đúng với một $i \ge 1$ nào đó không? Đẳng thức $\mathsf{T}^i_2 = \mathsf{S}^{i + 1}_2$ có đúng với một $i \ge 1$ nào đó không?
- Hữu hạn tiên đề có thể cho được hợp $\mathsf{S}_2$ trong ngôn ngữ của Buss, ngôn ngữ chỉ có ít ký hiệu, hay không? Điều này đúng khi và chỉ khi lý thuyết $\mathsf{S}_2$ ấy chứng minh rằng hệ phân cấp sụp đổ [@buss1995a]. (Trong ngôn ngữ của ta, câu trả lời là “không”, vì một lý do đơn giản: có vô hạn ký hiệu, và mỗi ký hiệu cần một tiên đề.)
- Lý thuyết $\mathsf{I}\Delta_0$ có chứng minh rằng có vô hạn số nguyên tố không? J. Paris, A. Wilkie và A. Woods đã chứng minh điều đó với thêm tiên đề nói rằng $x^{\log x}$ tồn tại với mọi $x$, một tiên đề mạnh bằng ký hiệu $\#$ [@pariswilkiewoods1988].

::: check chk:barm-complexity

1. Bước nào trong chứng minh của @cor:barm-delta hỏng nếu ta chỉ biết rằng $\forall x \, (A(x) \leftrightarrow B(x))$ đúng?
2. Giả sử hệ phân cấp đa thức không sụp đổ. Khi đó những quan hệ bao hàm nào trong @eq:barm-ladder là bao hàm thực sự?
3. Nếu $\mathrm{P} = \mathrm{NP}$ thì có suy ra được $\mathsf{S}^1_2 = \mathsf{T}^1_2$ không?
:::
