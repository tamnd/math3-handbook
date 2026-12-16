---
title: Định lý Tarski
source: content/F2-logic/11-incompleteness/05-inc-tarski.md
source_hash: "14163455"
translator: agent
reviewed_by: ""
---

Chương 5 định nghĩa chân lý trong một cấu trúc bằng đệ quy theo công thức (@def:fol-satisfaction). Định nghĩa đó được viết trong siêu ngôn ngữ. Liệu chính ngôn ngữ $\mathcal{L}_A$ có định nghĩa được chân lý trong $\mathfrak{N}$, thông qua các số Gödel, không? Đặt
$$ \mathrm{Tr} = \{ \ulcorner \sigma \urcorner : \sigma \text{ là một câu của } \mathcal{L}_A \text{ và } \mathfrak{N} \models \sigma \} . $$
Câu hỏi là $\mathrm{Tr}$ có phải một tập định nghĩa được của $\mathfrak{N}$ (@def:dfn-definable) hay không.

::: theorem thm:inc-tarski (Định lý Tarski)
Tập $\mathrm{Tr}$ không định nghĩa được trong $\mathfrak{N}$: không có công thức $\mathrm{True}(y)$ nào của $\mathcal{L}_A$ sao cho $\mathfrak{N} \models \mathrm{True}[n]$ khi và chỉ khi $n \in \mathrm{Tr}$, với mỗi $n$.
:::

::: proof
Giả sử $\mathrm{True}(y)$ định nghĩa $\mathrm{Tr}$. Áp dụng bổ đề đường chéo (@thm:inc-diagonal) cho $\neg \mathrm{True}(y)$. Ta được một câu $\lambda$ với
$$ \mathsf{Q} \vdash \lambda \leftrightarrow \neg \mathrm{True}(\overline{\ulcorner \lambda \urcorner}) . $$
Mỗi tiên đề của $\mathsf{Q}$ đúng trong $\mathfrak{N}$, nên theo tính đúng đắn (@thm:fnd-soundness) mệnh đề tương đương này đúng trong $\mathfrak{N}$. Giá trị của số hạng số $\overline{\ulcorner \lambda \urcorner}$ trong $\mathfrak{N}$ là $\ulcorner \lambda \urcorner$. Vậy
$$ \mathfrak{N} \models \lambda \iff \mathfrak{N} \not\models \mathrm{True}[\ulcorner \lambda \urcorner] \iff \ulcorner \lambda \urcorner \notin \mathrm{Tr} \iff \mathfrak{N} \not\models \lambda , $$
trong đó bước thứ hai dùng việc $\mathrm{True}$ định nghĩa $\mathrm{Tr}$, và bước thứ ba dùng định nghĩa của $\mathrm{Tr}$. Đây là một mâu thuẫn.
:::

Câu $\lambda$ nói “tôi không đúng”. Đó là nghịch lý kẻ nói dối, “câu này sai”, được làm cho chính xác bằng các số Gödel (@fig:inc-tarski). Trong ngôn ngữ tự nhiên, nghịch lý cho thấy không thể dùng từ “đúng” một cách thiếu cẩn thận. Trong số học, lập luận là một chứng minh, và nó cho thấy công thức $\mathrm{True}$ không tồn tại. Kết quả này được gọi là **tính không định nghĩa được của chân lý**.

::: figure fig:inc-tarski {fig=f2-inc-tarski width=0.95}
Câu kẻ nói dối. Bổ đề đường chéo, áp dụng cho $\neg \mathrm{True}(y)$, cho một câu $\lambda$ tương đương với $\neg \mathrm{True}(\overline{\ulcorner \lambda \urcorner})$. Nếu $\lambda$ đúng, thì số của nó không thuộc $\mathrm{Tr}$, nên $\lambda$ sai; nếu $\lambda$ sai, thì số của nó thuộc $\mathrm{Tr}$, nên $\lambda$ đúng. Vậy không có công thức $\mathrm{True}$ nào định nghĩa $\mathrm{Tr}$.
:::

Chứng minh chỉ dùng bổ đề đường chéo và tính đúng đắn của $\mathsf{Q}$ trong $\mathfrak{N}$. Vậy nó đúng với mỗi cấu trúc mà trong đó có điểm bất động. Chân lý cho một ngôn ngữ có thể được định nghĩa trong một ngôn ngữ mạnh hơn, như siêu ngôn ngữ làm trong @def:fol-satisfaction, nhưng không thể trong chính ngôn ngữ đó.

Định lý Tarski đã cho một dạng của tính bất toàn. Mỗi tập được biểu diễn trong $\mathsf{Q}$ đều được cùng công thức đó định nghĩa trong $\mathfrak{N}$. Vậy $\mathrm{Tr}$ không biểu diễn được, và theo @prop:inc-representability không chương trình nào quyết định được nó. Cho $T$ là một lý thuyết có tập tiên đề quyết định được và các tiên đề đều đúng trong $\mathfrak{N}$. Tập các số Gödel của những câu mà $T$ chứng minh được là định nghĩa được trong $\mathfrak{N}$, bằng một công thức dựng từ công thức $\mathrm{Prf}_T$ của @sec:inc-statements. Theo tính đúng đắn, tập đó chứa trong $\mathrm{Tr}$, và nó không bằng $\mathrm{Tr}$. Vậy có một câu đúng nào đó không phải là định lý của $T$. @sec:inc-statements tìm ra một câu như vậy và bỏ giả thiết rằng $T$ đúng trong $\mathfrak{N}$.

::: check chk:inc-tarski
1. Chứng minh của @thm:inc-tarski dùng ở đâu việc $\mathfrak{N}$ là một mô hình của $\mathsf{Q}$?
2. Tập các số Gödel của những câu bị chặn đúng là quyết định được, theo @alg:pa-delta-zero. Vì sao điều này không mâu thuẫn với @thm:inc-tarski?
3. Cho $X$ là tập các số Gödel của những câu sai trong $\mathfrak{N}$. $X$ có định nghĩa được trong $\mathfrak{N}$ không?
:::
