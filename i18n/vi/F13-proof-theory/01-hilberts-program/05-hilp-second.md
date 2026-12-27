---
title: "Định lý thứ hai của Gödel nói gì"
source: content/F13-proof-theory/01-hilberts-program/05-hilp-second.md
source_hash: "2583629e"
translator: agent
reviewed_by: ""
---

Cho $T$ là một lý thuyết đủ mạnh cho mục đích của Hilbert, chẳng hạn một hệ hình thức cho toàn bộ toán học. Nếu các chứng minh hữu hạn luận là các chứng minh của $\mathsf{PRA}$ thì $T$ chứa chúng. Vì vậy, nếu có một chứng minh hữu hạn luận của $\mathrm{Con}_T$ thì chính $T$ chứng minh $\mathrm{Con}_T$. Gödel chỉ ra rằng điều này chỉ có thể xảy ra khi $T$ có mâu thuẫn.

## Định lý

F2 đã chứng minh định lý bất toàn thứ hai cho các lý thuyết chứa $\mathsf{PA}$, từ ba điều kiện suy dẫn được (@thm:inc-second). Bây giờ ta có các điều kiện này trong $\mathsf{PRA}$. Ta lặp lại lập luận, vì ta muốn thấy mỗi bước diễn ra trong lý thuyết nào, và lập luận dùng được cho những lý thuyết nào.

Thứ nhất là danh sách các tiên đề. Giả sử tập các mã của các tiên đề của $T$ là c.e. và khác rỗng. Khi đó tập này là tập giá trị của một hàm *đệ quy nguyên thủy* $\alpha$. Thật vậy, cho chương trình $e$ dừng khi và chỉ khi đầu vào là mã của một tiên đề, và gọi $a_0$ là một trong các mã đó. Đặt $\alpha(\langle a, s \rangle) = a$ nếu $s$ là mã của một tính toán dừng của $e$ trên $a$, và $\alpha = a_0$ trong mọi trường hợp khác. Một hàm đệ quy nguyên thủy kiểm tra được rằng “$s$ là mã của một tính toán” (@thm:murec-normal-form). Vậy điều kiện về danh sách đệ quy nguyên thủy trong @cor:hilp-derivability không làm mất gì.

Thứ hai là bổ đề đường chéo. Trong $\mathsf{PRA}$, bổ đề này có một chứng minh ngắn, vì phép thế là một ký hiệu hàm.

::: lemma lem:hilp-diagonal (Bổ đề đường chéo trong $\mathsf{PRA}$) {lean="none: Mathlib không có phép số học hóa các chứng minh"}
Với mỗi công thức $\psi(y, x)$ của $\mathsf{PRA}$, có một công thức $\sigma(x)$ sao cho
$$ \mathsf{PRA} \vdash \sigma(x) \leftrightarrow \psi \bigl( \ulcorner \sigma(\dot{x}) \urcorner, x \bigr) . $$
Biến $x$ có thể vắng mặt, và khi đó $\sigma$ là một câu với $\mathsf{PRA} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$.
:::

::: proof
Cho $u$ là mã của một công thức với các biến tự do $z$ và $x$. Đặt số hạng số của $u$ vào chỗ của $z$ và số hạng số của $x$ vào chỗ của biến $x$, và gọi $d(u, x)$ là mã của kết quả. Hàm này đệ quy nguyên thủy. Gọi $m$ là mã của công thức $\psi(d(z, x), x)$, và gọi $\sigma(x)$ là $\psi(d(\bar{m}, x), x)$. Theo định nghĩa của $d$, giá trị $d(m, x)$ là mã của công thức $\psi(d(\bar{m}, x), x)$ với số hạng số của $x$ ở chỗ của $x$. Đó là $\ulcorner \sigma(\dot{x}) \urcorner$. Lý thuyết $\mathsf{PRA}$ chứng minh $d(\bar{m}, x) = \ulcorner \sigma(\dot{x}) \urcorner$, vì cả hai vế đặt $\operatorname{num}(x)$ vào cùng một xâu cố định. Vậy $\sigma(x)$ tương đương với $\psi(\ulcorner \sigma(\dot{x}) \urcorner, x)$.
:::

::: theorem thm:hilp-second (Định lý bất toàn thứ hai) {lean="none: Mathlib không có phép số học hóa các chứng minh"}
Cho $T$ là một lý thuyết phi mâu thuẫn chứa $\mathsf{PRA}$, với một tập tiên đề c.e. Gọi $\mathrm{Con}_T$ là câu @eq:hilp-box được lập từ một danh sách đệ quy nguyên thủy các tiên đề của $T$. Khi đó $T$ không chứng minh $\mathrm{Con}_T^{\circ}$.
:::

::: proof
Ta viết $\Box$ thay cho $\Box_T$. Gọi $\operatorname{tr}$ là hàm đưa mã của $A$ tới mã của $A^{\circ}$. Hàm này đệ quy nguyên thủy theo @def:hilp-contains-pra. Áp dụng @lem:hilp-diagonal cho công thức $\neg \exists p \, \mathrm{Prf}_T(p, \operatorname{tr}(y))$. Vì $\mathsf{PRA}$ tính được $\operatorname{tr}$ (@lem:hilp-computes), có một câu $G$ của $\mathsf{PRA}$ sao cho
$$ \mathsf{PRA} \vdash G \leftrightarrow \neg \Box G . $$ {#eq:hilp-godel-sentence}
Kế hoạch là chỉ ra trong $\mathsf{PRA}$ rằng $\mathrm{Con}_T$ kéo theo $G$. Khi đó một chứng minh của $\mathrm{Con}_T^{\circ}$ trong $T$ sẽ cho một chứng minh của $G^{\circ}$ trong $T$, và $T$ sẽ tự bác bỏ mình.

*Bước 1.* Công thức $G \rightarrow (\Box G \rightarrow \bot)$ là một định lý của $\mathsf{PRA}$, nên bản dịch của nó là một định lý của $T$. Theo điều kiện thứ nhất của @cor:hilp-derivability, $\mathsf{PRA}$ chứng minh $\Box (G \rightarrow (\Box G \rightarrow \bot))$. Dùng điều kiện thứ hai hai lần, ta được
$$ \mathsf{PRA} \vdash \Box G \rightarrow (\Box \Box G \rightarrow \Box \bot) . $$

*Bước 2.* Điều kiện thứ ba cho $\mathsf{PRA} \vdash \Box G \rightarrow \Box \Box G$. Cùng với Bước 1, ta có $\mathsf{PRA} \vdash \Box G \rightarrow \Box \bot$. Điều này chính là $\mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow \neg \Box G$, và theo @eq:hilp-godel-sentence
$$ \mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow G . $$ {#eq:hilp-con-implies-g}

*Bước 3.* Giả sử $T \vdash \mathrm{Con}_T^{\circ}$. Theo @eq:hilp-con-implies-g và điều kiện thứ hai của @def:hilp-contains-pra, $T \vdash G^{\circ}$. Khi đó $\mathsf{PRA} \vdash \Box G$ theo điều kiện suy dẫn được thứ nhất, và do đó $\mathsf{PRA} \vdash \neg G$ theo @eq:hilp-godel-sentence. Vậy $T \vdash \neg G^{\circ}$, và $T$ mâu thuẫn, trái với giả thiết.
:::

@fig:hilp-second cho thấy các bước này. Chỉ có bước cuối rời khỏi $\mathsf{PRA}$. Chứng minh còn cho nhiều hơn những gì định lý phát biểu. Theo @eq:hilp-con-implies-g, câu “nếu $T$ phi mâu thuẫn thì $T$ không chứng minh $G^{\circ}$” là một định lý của $\mathsf{PRA}$. Lý thuyết $\mathsf{PRA}$ còn đi thêm được một bước. Nó chứng minh $\Box (\mathrm{Con}_T \rightarrow G)$ theo điều kiện thứ nhất, và do đó chứng minh $\Box \mathrm{Con}_T \rightarrow \Box G$ theo điều kiện thứ hai. Cùng với $\mathrm{Con}_T \rightarrow \neg \Box G$, ta được $\mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow \neg \Box \mathrm{Con}_T$, tức là chính định lý này. Như vậy các phương pháp hữu hạn của chính Hilbert chứng minh được trở ngại đó.

::: figure fig:hilp-second {fig=f13-hilp-second width=1.0}
Chứng minh của định lý thứ hai. Khung trên là $\mathsf{PRA}$. Từ $\Box G$, một mũi tên đi tới $\Box \Box G$ theo điều kiện thứ ba, và một mũi tên khác dùng tương đương cho $G$. Kết hợp lại, ta được $\Box \bot$. Lấy phản đảo, ta được $\mathrm{Con}_T$ kéo theo $G$. Khung dưới là $T$. Nếu $T$ chứng minh $\mathrm{Con}_T$ thì nó chứng minh $G$, và khi đó cũng chứng minh $\neg G$.
:::

## Ý nghĩa đối với chương trình Hilbert

Ta áp dụng định lý cho $T = \mathsf{PRA}$, cho $\mathsf{PA}$, và cho một hệ của lý thuyết tập hợp có các ký hiệu cho $0$ và cho số kế tiếp. Trong lý thuyết tập hợp, các biến chạy trên mọi tập. Vì vậy, đặt $S(x)$ là số kế tiếp nếu $x$ là một số thứ tự hữu hạn, và là $S(0)$ nếu $x$ không phải là số thứ tự hữu hạn. Phép dịch đọc mỗi tập không phải là số thứ tự hữu hạn thành 0, cả ở hai vế của một đẳng thức. Khi đó các luật của $\mathsf{PRA}$ đúng cho mọi tập. Nếu các lý thuyết này phi mâu thuẫn thì không lý thuyết nào trong số đó chứng minh tính phi mâu thuẫn của chính mình. Vì vậy $\mathsf{PRA}$ không chứng minh $\mathrm{Con}_{\mathsf{PA}}$: nếu $\mathsf{PRA}$ chứng minh được câu này thì $\mathsf{PA}$ cũng sẽ chứng minh được. Nếu luận đề Tait đúng thì không có chứng minh hữu hạn luận nào rằng $\mathsf{PA}$ phi mâu thuẫn, và cũng không có chứng minh như thế cho bất kỳ lý thuyết nào chứa $\mathsf{PA}$. Điều này chấm dứt chương trình Hilbert ở dạng ban đầu.

Có ba điều không được khẳng định ở đây.

- Định lý không nói rằng $\mathsf{PA}$ có thể mâu thuẫn. Ta biết rằng $\mathsf{PA}$ phi mâu thuẫn, vì các số tự nhiên là một mô hình của nó. Chứng minh ấy dùng tập vô hạn $\mathbb{N}$ và tính đúng của mọi công thức, và $\mathsf{PRA}$ không làm được điều này.
- Định lý không nói rằng mọi chứng minh của $\mathrm{Con}_{\mathsf{PA}}$ đều vô giá trị. Một chứng minh như vậy phải dùng một điều mà $\mathsf{PA}$ không chứng minh, và câu hỏi là điều gì. Ở Chương 4, đó sẽ là một nguyên lý quy nạp duy nhất, tới số thứ tự $\varepsilon_0$, và mọi phần khác của chứng minh sẽ là hữu hạn luận (Mục 4.8).
- Định lý nói về một công thức $\mathrm{Con}_T$ cụ thể, được lập từ phép kiểm tra các chứng minh theo cách của @eq:hilp-prf. Nếu có người viết phép kiểm tra theo cách khác thì ta phải xem xét lại.

## Công thức có vai trò quan trọng

Rosser thay đổi khái niệm chứng minh [@rosser1936]. Một chứng minh của $A$ là *bị phá* nếu có một chứng minh của $\neg A$ với mã nhỏ hơn hoặc bằng mã của nó. Gọi $\operatorname{neg}(a)$ là mã của $\neg A$ khi $a = \ulcorner A \urcorner$, và đặt
$$ \mathrm{Prf}^{R}(p, a) = \mathrm{Prf}_{\mathsf{PA}}(p, a) \wedge \forall q \le p \; \neg \mathrm{Prf}_{\mathsf{PA}}(q, \operatorname{neg}(a)) , \qquad \mathrm{Prov}^{R}(a) = \exists p \; \mathrm{Prf}^{R}(p, a) . $$ {#eq:hilp-rosser}
Hãy hình dung một cái máy liệt kê mọi chứng minh của $\mathsf{PA}$ theo thứ tự các mã và chờ một chứng minh của $A$ hoặc của $\neg A$. Khi đó $\mathrm{Prov}^{R}$ đúng nếu $A$ đến trước (@fig:hilp-rosser).

::: figure fig:hilp-rosser {fig=f13-hilp-rosser width=1.0}
Phép tìm kiếm của Rosser. Các chứng minh của $\mathsf{PA}$ được liệt kê theo các mã $0, 1, 2, \dots$ của chúng. Phép tìm kiếm dừng ở chứng minh đầu tiên của $A$ hoặc của $\neg A$. Ở hàng trên, $A$ đến trước, và $A$ có một chứng minh Rosser. Ở hàng dưới, $A$ là $0 = 1$. Một chứng minh của $\neg A$ đứng ở vị trí $k$, và $\mathsf{PA}$ kiểm tra rằng không vị trí nào trước $k$ có một chứng minh của $0 = 1$.
:::

Vì $\mathsf{PA}$ phi mâu thuẫn, một định lý $A$ của $\mathsf{PA}$ không có chứng minh bị phá nào cả. Vì vậy $\mathrm{Prov}^{R}(\ulcorner A \urcorner)$ và $\mathrm{Prov}_{\mathsf{PA}}(\ulcorner A \urcorner)$ đúng cho cùng những câu $A$. Hai công thức định nghĩa cùng một tập số. Thế nhưng chúng cư xử khác nhau ở bên trong $\mathsf{PA}$.

::: proposition prop:hilp-rosser-consistency (Tính phi mâu thuẫn theo nghĩa của Rosser) {lean="none: Mathlib không có phép số học hóa các chứng minh"}
Lý thuyết $\mathsf{PRA}$, và do đó $\mathsf{PA}$, chứng minh rằng không có chứng minh Rosser nào của $0 = 1$: $\mathsf{PRA} \vdash \neg \mathrm{Prov}^{R}(\overline{\ulcorner 0 = 1 \urcorner})$.
:::

::: proof
Lý thuyết $\mathsf{PA}$ chứng minh $\neg (0 = 1)$, vì $S(x) \ne 0$ là một tiên đề. Gọi $k$ là mã của một chứng minh như vậy. Vì $\mathsf{PA}$ phi mâu thuẫn, không số nào trong các số $0, 1, \dots, k$ là mã của một chứng minh của $0 = 1$. Đây là hữu hạn công thức đóng, đúng và không có lượng từ, và $\mathsf{PRA}$ chứng minh từng công thức theo @lem:hilp-computes:
$$ \mathrm{Prf}_{\mathsf{PA}}(\bar{k}, \overline{\ulcorner \neg (0 = 1) \urcorner}), \qquad \neg \mathrm{Prf}_{\mathsf{PA}}(\bar{0}, \overline{\ulcorner 0 = 1 \urcorner}), \;\; \dots, \;\; \neg \mathrm{Prf}_{\mathsf{PA}}(\bar{k}, \overline{\ulcorner 0 = 1 \urcorner}) . $$
Bây giờ ta làm việc trong $\mathsf{PRA}$ và giả sử $p$ là một chứng minh Rosser của $0 = 1$. Nếu $p \le \bar{k}$ thì $p$ là một trong $\bar{0}, \dots, \bar{k}$, và không số nào trong đó là một chứng minh của $0 = 1$. Nếu $\bar{k} < p$ thì $q = \bar{k}$ là một chứng minh của $\neg (0 = 1)$ với $q \le p$, nên $p$ bị phá. Cả hai trường hợp đều không thể xảy ra.
:::

Kết quả này không mâu thuẫn với @thm:hilp-second. Nó cho thấy các điều kiện suy dẫn được là những giả thiết thực sự. Điều kiện thứ nhất đúng cho $\mathrm{Prov}^{R}$: nếu $m$ là mã của một chứng minh của $A$ trong $\mathsf{PA}$ thì không $q \le m$ nào là một chứng minh của $\neg A$, và $\mathsf{PRA}$ kiểm tra điều này. Nếu điều kiện thứ hai và điều kiện thứ ba cũng đúng thì chứng minh của định lý sẽ dùng được cho $\mathrm{Prov}^{R}$, và $\mathsf{PA}$ sẽ không chứng minh khẳng định về tính phi mâu thuẫn trong mệnh đề trên. Vì vậy ít nhất một trong hai điều kiện này không đúng. Chứng minh của chúng tôi không nói là điều kiện nào. Câu trả lời có thể phụ thuộc vào các chi tiết của phép mã hóa. Có những phiên bản của $\mathrm{Prov}^{R}$ mà điều kiện thứ hai đúng, và có những phiên bản mà điều kiện thứ ba đúng [@arai1990].

Bài học là một khẳng định về tính phi mâu thuẫn không chỉ là một sự kiện đúng về các số. Nó là một công thức, và công thức ấy phải nói đúng điều ta muốn nói. Mệnh đề “$p$ là một chứng minh” được kiểm tra từng bước dọc theo danh sách các tiên đề, và $\mathsf{PRA}$ theo dõi được sự kiểm tra này. Mệnh đề “$p$ là một chứng minh, và nó không bị phá” là một khái niệm khác. Việc hai khái niệm có cùng ngoại diên là một hệ quả của tính phi mâu thuẫn, chính là điều mà ta muốn chứng minh. @exr:hilp-strange-axioms có một ví dụ thứ hai, trong đó mánh khóe nằm ở danh sách các tiên đề. Ví dụ này bắt nguồn từ Feferman [@feferman1960].

::: check chk:hilp-second

1. Bước nào trong chứng minh của @thm:hilp-second dùng giả thiết $T$ phi mâu thuẫn?
2. Giả sử $\mathsf{PA}$ phi mâu thuẫn. Lý thuyết $\mathsf{PA}$ cùng với tiên đề mới $\neg \mathrm{Con}_{\mathsf{PA}}$ có phi mâu thuẫn hay không?
3. Trong chứng minh của @prop:hilp-rosser-consistency, ta dùng sự kiện nào về $\mathsf{PA}$ mà chính $\mathsf{PA}$ không chứng minh?
:::
