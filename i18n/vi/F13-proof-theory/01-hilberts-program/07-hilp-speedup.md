---
title: "Chứng minh ngắn nhờ các phương tiện lý tưởng"
source: content/F13-proof-theory/01-hilberts-program/07-hilp-speedup.md
source_hash: "2dfa1f8b"
translator: agent
reviewed_by: ""
---

Giả sử một phương pháp lý tưởng không chứng minh thêm được điều gì mới về một mệnh đề thực nào đó. Khi ấy phương pháp đó có vô ích không? Hilbert ca ngợi các phần tử lý tưởng còn vì một lý do khác: chúng làm cho các chứng minh ngắn đi. Trong mục này ta phát biểu chính xác điều đó. Một câu có thể có chứng minh trong $\mathsf{PA}$, và chứng minh ngắn nhất có thể dài hơn mức mà một cận tính được bất kỳ cho phép, trong khi thêm một tiên đề nữa thì có một chứng minh ngắn.

## Chứng minh ngắn nhất dài bao nhiêu?

Ta đo một chứng minh bằng mã của nó. Một cách đo khác, chẳng hạn số ký hiệu, sẽ thay đổi các con số chứ không thay đổi định lý, vì ta cho phép so sánh bằng mọi hàm tính được.

Gọi $\mathsf{PA}^{+}$ là lý thuyết $\mathsf{PA}$ với $\mathrm{Con}_{\mathsf{PA}}$, trong bản dịch sang ngôn ngữ của $\mathsf{PA}$, làm một tiên đề bổ sung. Theo @thm:hilp-second, nó chứng minh nhiều câu hơn $\mathsf{PA}$. Ta xét các câu mà cả hai lý thuyết đều chứng minh. Ta nói tới **sự rút ngắn chứng minh** khi một lý thuyết thứ hai có những chứng minh ngắn hơn nhiều cho một số định lý của lý thuyết thứ nhất.

Ý tưởng là một câu nói rằng “tôi không có chứng minh ngắn”. Nếu $\mathsf{PA}$ có một chứng minh ngắn của câu này thì câu này sai, và $\mathsf{PA}$ thấy được điều đó bằng một phép kiểm tra hữu hạn. Khi ấy $\mathsf{PA}$ sẽ mâu thuẫn. Vậy câu này đúng. Bản thân lập luận này ngắn, và nó dùng giả thiết $\mathsf{PA}$ phi mâu thuẫn. Nó là một chứng minh trong $\mathsf{PA}^{+}$. Trong $\mathsf{PA}$ cũng có một chứng minh, nhưng ta phải xem qua mọi chứng minh ngắn để thấy rằng không chứng minh nào trong đó kết thúc bằng câu này.

::: theorem thm:hilp-speedup (Rút ngắn chứng minh nhờ một khẳng định về tính phi mâu thuẫn) {lean="none: Mathlib không có phép số học hóa các chứng minh"}
Cho $f \colon \mathbb{N} \to \mathbb{N}$ là một hàm tính được. Có một câu $A$ và một số $p$ sao cho

1. số $p$ là mã của một chứng minh của $A$ trong $\mathsf{PA}^{+}$;
2. lý thuyết $\mathsf{PA}$ chứng minh $A$;
3. không chứng minh nào của $A$ trong $\mathsf{PA}$ có mã nhỏ hơn hoặc bằng $f(p)$.
:::

::: proof
Câu này phải biết $p$, mà $p$ lại là một chứng minh của câu này. Ta tránh vòng tròn đó như sau. Ta lập một câu $L(\bar{n})$ cho mỗi chương trình $n$, và chọn chương trình ở cuối.

*Công thức.* Gọi $\varphi_x$ là hàm mà chương trình $x$ tính. Theo @thm:murec-normal-form, “$s$ là mã của một tính toán dừng của chương trình $x$ trên đầu vào $x$” là một quan hệ đệ quy nguyên thủy, và đầu ra là một hàm đệ quy nguyên thủy $U(s)$. Cho $H(x, s)$ nói rằng $s$ là số nhỏ nhất có tính chất này. Ta viết $H$ không dùng lượng từ, như trong @sec:hilp-pra. Vậy với mỗi $x$, nhiều nhất một $s$ thỏa mãn $H(x, s)$, và $\mathsf{PRA}$ chứng minh điều này. Ta dùng @lem:hilp-diagonal với hàm $\operatorname{tr}$, như trong chứng minh của @thm:hilp-second. Theo @def:hilp-contains-pra, $\mathsf{PRA}$ chứng minh rằng $\operatorname{tr}$ đưa $\ulcorner L(\dot{x}) \urcorner$ tới $\ulcorner L^{\circ}(\dot{x}) \urcorner$. Vì vậy có một công thức $L(x)$ của $\mathsf{PRA}$ sao cho
$$ \mathsf{PRA} \vdash L(x) \leftrightarrow \forall s \, \forall q \, \bigl( H(x, s) \wedge q \le U(s) \rightarrow \neg \mathrm{Prf}_{\mathsf{PA}}(q, \ulcorner L^{\circ}(\dot{x}) \urcorner) \bigr) . $$ {#eq:hilp-speedup-formula}
Câu $L(\bar{n})$ nói: “nếu chương trình $n$ dừng trên đầu vào $n$ với đầu ra $b$ thì không chứng minh nào của tôi trong $\mathsf{PA}$ có mã nhỏ hơn hoặc bằng $b$.”

*Một chứng minh trong $\mathsf{PA}^{+}$ cho mọi $x$.* Ta chỉ ra rằng
$$ \mathsf{PRA} \vdash \mathrm{Con}_{\mathsf{PA}} \rightarrow L(x) . $$ {#eq:hilp-speedup-con}
Ta làm việc trong $\mathsf{PRA}$ và giả sử $L(x)$ sai. Khi đó có $s$ và $q$ với $H(x, s)$, $q \le U(s)$ và $\mathrm{Prf}_{\mathsf{PA}}(q, \ulcorner L^{\circ}(\dot{x}) \urcorner)$. Hội $C(x, s, q)$ của ba khẳng định này không có lượng từ. Theo @eq:hilp-sigma-complete, $\mathsf{PA}$ chứng minh $C^{\circ}(\dot{x}, \dot{s}, \dot{q})$. Theo @eq:hilp-speedup-formula, $C(x, s, q) \rightarrow \neg L(x)$ là một định lý của $\mathsf{PRA}$, nên $\mathsf{PA}$ chứng minh $\neg L^{\circ}(\dot{x})$ theo @lem:hilp-operations. Nhưng $q$ là một chứng minh của $L^{\circ}(\dot{x})$ trong $\mathsf{PA}$. Vậy $\mathsf{PA}$ chứng minh $\bot$, và $\mathrm{Con}_{\mathsf{PA}}$ sai.

Bản dịch của @eq:hilp-speedup-con là một định lý của $\mathsf{PA}$. Do đó $\mathsf{PA}^{+}$ chứng minh $\forall x \, L^{\circ}(x)$. Lấy một chứng minh như vậy và thêm một bước ${\forall}\mathrm{E}$ với số hạng số của $n$. Gọi $h(n)$ là mã của kết quả. Hàm $h$ đệ quy nguyên thủy, và $h(n)$ là một chứng minh của $L^{\circ}(\bar{n})$ trong $\mathsf{PA}^{+}$.

*Chọn chương trình.* Hàm $n \mapsto f(h(n))$ tính được. Gọi $e$ là một chương trình tính hàm này, đặt $A$ là $L^{\circ}(\bar{e})$, và đặt $p = h(e)$. Khi đó $p$ là một chứng minh của $A$ trong $\mathsf{PA}^{+}$, và chương trình $e$ dừng trên đầu vào $e$ với đầu ra
$$ \varphi_e(e) = f(h(e)) = f(p) . $$

*Không có chứng minh ngắn.* Giả sử $q \le f(p)$ là mã của một chứng minh của $A$ trong $\mathsf{PA}$. Gọi $s$ là số thỏa mãn $H(e, s)$, nên $U(s) = f(p)$. Khi đó $C(\bar{e}, \bar{s}, \bar{q})$ đúng, và $\mathsf{PRA}$ chứng minh câu này theo @lem:hilp-computes. Vì vậy $\mathsf{PRA}$ chứng minh $\neg L(\bar{e})$, và $\mathsf{PA}$ chứng minh $\neg A$. Khi đó $\mathsf{PA}$ mâu thuẫn. Nhưng $\mathsf{PA}$ phi mâu thuẫn, nên không có $q$ nào như vậy.

*Một chứng minh dài.* Theo bước vừa rồi, $\neg \mathrm{Prf}_{\mathsf{PA}}(\bar{q}, \overline{\ulcorner A \urcorner})$ đúng với mỗi $q$ trong hữu hạn số $q \le f(p)$. Lý thuyết $\mathsf{PRA}$ chứng minh các câu này, và chứng minh $H(\bar{e}, \bar{s})$ và $U(\bar{s}) = \overline{f(p)}$. Nó cũng chứng minh rằng không $s$ nào khác thỏa mãn $H(\bar{e}, s)$. Theo @eq:hilp-speedup-formula, $\mathsf{PRA}$ chứng minh $L(\bar{e})$, và do đó $\mathsf{PA}$ chứng minh $A$.
:::

Hàm $f$ có thể tăng nhanh tùy ý, miễn là nó tính được. Lý thuyết $\mathsf{PA}$ không cần chứng minh rằng chương trình cho $f$ luôn dừng. Chứng minh trên chỉ dùng việc nó dừng trên một đầu vào, và đó là một tính toán hữu hạn.

::: example ex:hilp-speedup-tower (Câu ứng với $f(p) = 2^p$)
Với $f(p) = 2^p$, câu $A$ nói rằng nó không có chứng minh nào trong $\mathsf{PA}$ có mã nhỏ hơn hoặc bằng $2^p$. Ở đây $p$ không phải là một biến mà là một số cố định, đó là mã của một chứng minh của $A$ trong $\mathsf{PA}^{+}$. Người tin vào $\mathrm{Con}_{\mathsf{PA}}$ cần một chứng minh có mã $p$. Người chỉ tin vào $\mathsf{PA}$ cần một chứng minh có mã lớn hơn $2^p$.

Có những hàm tăng nhanh hơn. Các tháp được định nghĩa bởi $2_0 = 1$ và $2_{k + 1} = 2^{2_k}$. Vậy $2_1 = 2$ và $2_2 = 4$, rồi $2_3 = 16$ và $2_4 = 65536$. Hàm $f(p) = 2_p$ tính được. Vì vậy, với một câu nào đó và mã $p$ của nó, mỗi chứng minh trong $\mathsf{PA}$ có mã lớn hơn một tháp gồm $p$ số hai (@fig:hilp-speedup). Không máy tính nào chứa nổi nó. Tuy vậy, theo định lý, một chứng minh như thế tồn tại.
:::

::: figure fig:hilp-speedup {fig=f13-hilp-speedup width=1.0}
Mã của hai chứng minh trên một thang chia theo các tháp. Các vạch trên đường thẳng là các tháp $2_0, 2_1, 2_2, \dots$, cách đều nhau, nên một bước sang phải đưa $x$ tới $2^x$. Mã $p$ của chứng minh trong $\mathsf{PA}$ với $\mathrm{Con}_{\mathsf{PA}}$ ở bên trái. Với $f(p) = 2_p$, không chứng minh nào trong $\mathsf{PA}$ có mã từ đầu trái đến vạch $2_p$, và chứng minh ngắn nhất nằm ở đâu đó bên phải vạch này.
:::

Định lý không chỉ nói về $\mathsf{PA}$. Chứng minh dùng được cho mỗi lý thuyết phi mâu thuẫn $T$ chứa $\mathsf{PRA}$ và có danh sách tiên đề đệ quy nguyên thủy. Ehrenfeucht và Mycielski đưa ra một lý do tổng quát [@ehrenfeuchtmycielski1971]: nếu $T$ với tiên đề $\neg B$ không quyết định được thì tiên đề $B$ rút ngắn các chứng minh của một số định lý của $T$ nhiều hơn mọi hàm tính được cho trước. Như vậy một mệnh đề thực có thể chứng minh được bằng các phương pháp hữu hạn về nguyên tắc, và bằng các phương pháp lý tưởng trong thực tế.

Chương 2 có một sự rút ngắn thuộc loại khác. Ở đó lý thuyết vẫn như cũ, và một quy tắc, phép cắt, làm các chứng minh ngắn đi cỡ một tháp.

::: check chk:hilp-speedup

1. Câu $L(\bar{n})$ có đúng không nếu chương trình $n$ không dừng trên đầu vào $n$?
2. Chứng minh dùng @thm:hilp-provable-completeness ở chỗ nào, và chỉ dùng @lem:hilp-computes ở chỗ nào?
3. Vì sao định lý không mâu thuẫn với việc $\mathsf{PA}$ chứng minh $A$?
:::
