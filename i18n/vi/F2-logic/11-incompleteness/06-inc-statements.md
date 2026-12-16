---
title: Các định lý bất toàn
source: content/F2-logic/11-incompleteness/06-inc-statements.md
source_hash: "eb3d5896"
translator: agent
reviewed_by: ""
---

Trong mục này $T$ là một lý thuyết trong $\mathcal{L}_A$ có hai tính chất. Thứ nhất, $T$ chứa $\mathsf{Q}$: mỗi tiên đề của $\mathsf{Q}$ là một định lý của $T$. Thứ hai, tập tiên đề của $T$ quyết định được. Cả $\mathsf{Q}$ và $\mathsf{PA}$ đều có các tính chất này. Theo @prop:inc-derivation-check và phần 2 của @prop:inc-representability, có một công thức biểu diễn các phép suy dẫn từ $T$ trong $\mathsf{Q}$.

::: definition def:inc-provability-predicate (Vị từ khả chứng, $\omega$-phi mâu thuẫn)
1. Cho $\mathrm{Prf}_T(x, y)$ là một công thức biểu diễn trong $\mathsf{Q}$ tập các cặp $(n, m)$ sao cho $n$ mã hóa một phép suy dẫn của câu có số Gödel $m$, với mọi giả thiết mở đều thuộc $T$. **Vị từ khả chứng** của $T$ là công thức $\mathrm{Prov}_T(y) = \exists x \, \mathrm{Prf}_T(x, y)$.
2. Lý thuyết $T$ là *$\omega$-phi mâu thuẫn* khi không có công thức $\varphi(x)$ nào sao cho $T \vdash \exists x \, \varphi(x)$ và $T \vdash \neg \varphi(\bar{n})$ với mỗi $n \in \mathbb{N}$.
:::

Với mỗi câu $\sigma$, $T \vdash \sigma$ khi và chỉ khi có một phép suy dẫn của $\sigma$ từ $T$, và do đó khi và chỉ khi $\mathfrak{N} \models \mathrm{Prov}_T[\ulcorner \sigma \urcorner]$. Chính lý thuyết $T$ thấy được một phần của điều này:

- nếu $T \vdash \sigma$, thì $\mathsf{Q} \vdash \mathrm{Prov}_T(\overline{\ulcorner \sigma \urcorner})$: cho $n$ là mã của một phép suy dẫn của $\sigma$, để $\mathsf{Q} \vdash \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner \sigma \urcorner})$, rồi áp dụng ${\exists}\mathrm{I}$;
- nếu $T \nvdash \sigma$, thì $\mathsf{Q} \vdash \neg \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner \sigma \urcorner})$ với mỗi $n \in \mathbb{N}$, vì không $n$ nào mã hóa một phép suy dẫn của $\sigma$.

Mục thứ hai không cho $\mathsf{Q} \vdash \neg \mathrm{Prov}_T(\overline{\ulcorner \sigma \urcorner})$. Nó cho một chứng minh cho mỗi $n$, và $\omega$-phi mâu thuẫn là điều kiện ngăn $T$ chứng minh câu tồn tại ngược lại. Một lý thuyết $\omega$-phi mâu thuẫn thì phi mâu thuẫn: một lý thuyết mâu thuẫn chứng minh $\exists x \, (x = x)$ và mỗi $\neg (\bar{n} = \bar{n})$. Mỗi lý thuyết có các tiên đề đúng trong $\mathfrak{N}$ đều $\omega$-phi mâu thuẫn, theo tính đúng đắn: nếu $T \vdash \exists x \, \varphi(x)$, thì $\mathfrak{N} \models \varphi[n]$ với một $n$ nào đó, và khi đó $T \nvdash \neg \varphi(\bar{n})$.

## Định lý thứ nhất

Bổ đề đường chéo, áp dụng cho công thức $\neg \mathrm{Prov}_T(y)$, cho một câu $G_T$ với
$$ \mathsf{Q} \vdash G_T \leftrightarrow \neg \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner}) . $$
Câu $G_T$ nói “tôi không chứng minh được trong $T$”. Đó là câu kẻ nói dối của @sec:inc-tarski, với tính chứng minh được thay cho chân lý. Chân lý không định nghĩa được, nên lập luận kẻ nói dối dẫn tới một mâu thuẫn. Tính chứng minh được thì định nghĩa được, nên cùng lập luận đó cho một câu mà $T$ không quyết định được.

::: theorem thm:inc-first (Định lý bất toàn thứ nhất của Gödel)
Cho $T$ là một lý thuyết trong $\mathcal{L}_A$ chứa $\mathsf{Q}$ và có tập tiên đề quyết định được.

1. Nếu $T$ phi mâu thuẫn, thì $T \nvdash G_T$, và $\mathfrak{N} \models G_T$.
2. Nếu $T$ là $\omega$-phi mâu thuẫn, thì $T \nvdash \neg G_T$.

Vậy một lý thuyết $\omega$-phi mâu thuẫn thuộc loại này không đầy đủ.
:::

::: proof
Vì $T$ chứa $\mathsf{Q}$, $T \vdash G_T \leftrightarrow \neg \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$.

1. Giả sử $T \vdash G_T$. Theo mục thứ nhất ở trên, $\mathsf{Q} \vdash \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$, nên $T$ chứng minh được câu này. Từ $T \vdash G_T$ và mệnh đề tương đương, $T \vdash \neg \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$. Vậy $T$ mâu thuẫn. Bây giờ cho $T$ phi mâu thuẫn. Khi đó $T \nvdash G_T$, nên theo mục thứ hai $\mathsf{Q} \vdash \neg \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner G_T \urcorner})$ với mỗi $n$. Các câu này đúng trong $\mathfrak{N}$, vì $\mathfrak{N} \models \mathsf{Q}$, và mỗi phần tử của $\mathbb{N}$ là giá trị của một số hạng số. Vậy $\mathfrak{N} \models \neg \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$, và $\mathfrak{N} \models G_T$ theo mệnh đề tương đương và tính đúng đắn.
2. Giả sử $T \vdash \neg G_T$. Lý thuyết $T$ phi mâu thuẫn, nên $T \nvdash G_T$ theo phần 1, và $T \vdash \neg \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner G_T \urcorner})$ với mỗi $n$. Từ $T \vdash \neg G_T$ và mệnh đề tương đương, $T \vdash \exists x \, \mathrm{Prf}_T(x, \overline{\ulcorner G_T \urcorner})$. Với $\varphi(x) = \mathrm{Prf}_T(x, \overline{\ulcorner G_T \urcorner})$, điều này cho thấy $T$ không $\omega$-phi mâu thuẫn.
:::

Kết quả này là **định lý bất toàn** thứ nhất. @fig:inc-goedel-sentence vẽ hai trường hợp của chứng minh. Lý thuyết $\mathsf{PA}$ đúng trong $\mathfrak{N}$, nên nó $\omega$-phi mâu thuẫn, và $G_{\mathsf{PA}}$ là một câu đúng của số học mà $\mathsf{PA}$ không quyết định được. Điều tương tự đúng với mỗi mở rộng của $\mathsf{PA}$ bằng các tiên đề đúng, miễn là tập tiên đề vẫn quyết định được.

::: figure fig:inc-goedel-sentence {fig=f2-inc-goedel-sentence width=0.95}
Hai trường hợp của @thm:inc-first. Bên trái: một phép suy dẫn của $G_T$ có một mã $n$, nên $T$ chứng minh $\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$ và cả phủ định của nó, và $T$ mâu thuẫn. Bên phải: một phép suy dẫn của $\neg G_T$ làm $T$ chứng minh $\exists x \, \mathrm{Prf}_T(x, \overline{\ulcorner G_T \urcorner})$, trong khi $T$ bác bỏ $\mathrm{Prf}_T(\bar{n}, \overline{\ulcorner G_T \urcorner})$ với mỗi $n$, và $T$ không $\omega$-phi mâu thuẫn.
:::

Chứng minh dùng một kết quả chỉ được phát biểu, @prop:inc-representability, cho các công thức $\mathrm{Diag}$ và $\mathrm{Prf}_T$. Mọi thứ khác được chứng minh trong chương này. Phần 2 cần $\omega$-phi mâu thuẫn, và một thay đổi ở câu sẽ bỏ được điều kiện này. Cho $\mathrm{Neg}(y, w)$ là một công thức biểu diễn trong $\mathsf{Q}$ hàm tính được $\ulcorner \varphi \urcorner \mapsto \ulcorner \neg \varphi \urcorner$, và cho $z \leq x$ là viết tắt của $\exists v \, (v + z = x)$. Bổ đề đường chéo cho một câu $R_T$ với
$$ \mathsf{Q} \vdash R_T \leftrightarrow \forall x \, \Bigl( \mathrm{Prf}_T(x, \overline{\ulcorner R_T \urcorner}) \to \exists z \, \bigl( z \leq x \wedge \exists w \, (\mathrm{Neg}(\overline{\ulcorner R_T \urcorner}, w) \wedge \mathrm{Prf}_T(z, w)) \bigr) \Bigr) . $$
Nó nói “nếu tôi chứng minh được, thì phủ định của tôi có một chứng minh với mã không lớn hơn”. J. Barkley Rosser tìm ra câu này [@rosser1936].

::: corollary cor:inc-rosser (Định lý Rosser, phát biểu)
Cho $T$ là một lý thuyết phi mâu thuẫn trong $\mathcal{L}_A$ chứa $\mathsf{Q}$ và có tập tiên đề quyết định được. Khi đó $T \nvdash R_T$ và $T \nvdash \neg R_T$. Vậy $T$ không đầy đủ.
:::

Chứng minh đi theo chứng minh của @thm:inc-first, và việc so sánh các mã thay cho $\omega$-phi mâu thuẫn. @exr:inc-rosser yêu cầu chứng minh này.

## Định lý thứ hai

Tính phi mâu thuẫn của $T$ là một phát biểu về các phép suy dẫn, nên nó có một câu số học. Số của công thức $\bot$ là $\ulcorner \bot \urcorner = 4$ theo @ex:inc-codes. Đặt
$$ \mathrm{Con}_T = \neg \mathrm{Prov}_T(\bar{4}) , $$
câu này nói “không phép suy dẫn nào từ $T$ kết thúc bằng $\bot$”. Nó đúng trong $\mathfrak{N}$ khi và chỉ khi $T$ phi mâu thuẫn. Định lý thứ hai nói rằng $T$ không chứng minh được $\mathrm{Con}_T$. Chứng minh của nó hình thức hóa phần 1 của định lý thứ nhất bên trong $T$, và việc này cần ba sự kiện về $\mathrm{Prov}_T$.

::: proposition prop:inc-derivability-conditions (Các điều kiện suy dẫn được, phát biểu)
Cho $T$ là một lý thuyết trong $\mathcal{L}_A$ chứa $\mathsf{PA}$ và có tập tiên đề quyết định được. Có một công thức $\mathrm{Prf}_T$ như trong @def:inc-provability-predicate sao cho với mọi câu $\varphi$ và $\psi$:

- D1: nếu $T \vdash \varphi$, thì $T \vdash \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$;
- D2: $T \vdash \mathrm{Prov}_T(\overline{\ulcorner \varphi \to \psi \urcorner}) \to \bigl( \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}) \to \mathrm{Prov}_T(\overline{\ulcorner \psi \urcorner}) \bigr)$;
- D3: $T \vdash \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}) \to \mathrm{Prov}_T(\overline{\ulcorner \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}) \urcorner})$.
:::

D1 là mục thứ nhất ở trên, với mọi cách chọn $\mathrm{Prf}_T$. D2 nói rằng $T$ biết quy tắc ${\to}\mathrm{E}$: nó ghép hai phép suy dẫn thành một. D3 nói rằng $T$ biết D1, và đây là phần khó. Câu $\mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$ tương đương với một câu $\Sigma_1$, và chứng minh của D3 thực hiện bên trong $\mathsf{PA}$ lập luận của @sec:pa-proves rằng $\mathsf{Q}$ chứng minh mọi câu $\Sigma_1$ đúng. D2 và D3 đúng với công thức $\mathrm{Prf}_T$ mà chứng minh của @prop:inc-representability dựng từ chương trình của @prop:inc-derivation-check, và chúng có thể sai với những công thức khác biểu diễn cùng tập đó. [@smith2013] bàn về ba điều kiện và các chứng minh của chúng.

::: theorem thm:inc-second (Định lý bất toàn thứ hai của Gödel)
Cho $T$ là một lý thuyết phi mâu thuẫn trong $\mathcal{L}_A$ chứa $\mathsf{PA}$ và có tập tiên đề quyết định được, với $\mathrm{Prf}_T$ như trong @prop:inc-derivability-conditions. Khi đó $T \nvdash \mathrm{Con}_T$.
:::

::: proof
Viết $P$ cho câu $\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$, để $T \vdash G_T \leftrightarrow \neg P$. Ta chỉ ra $T \vdash P \to \mathrm{Prov}_T(\bar{4})$. Từ $T \vdash G_T \to \neg P$ ta có $T \vdash G_T \to (P \to \bot)$ theo các quy tắc của Chương 3. D1 cho $T \vdash \mathrm{Prov}_T(\overline{\ulcorner G_T \to (P \to \bot) \urcorner})$, và D2, dùng hai lần, cho
$$ T \vdash P \to \bigl( \mathrm{Prov}_T(\overline{\ulcorner P \urcorner}) \to \mathrm{Prov}_T(\bar{4}) \bigr) . $$
D3 với $\varphi = G_T$ cho $T \vdash P \to \mathrm{Prov}_T(\overline{\ulcorner P \urcorner})$. Gộp cả hai lại cho $T \vdash P \to \mathrm{Prov}_T(\bar{4})$. Lấy phản đảo: $T \vdash \mathrm{Con}_T \to \neg P$, và do đó $T \vdash \mathrm{Con}_T \to G_T$. Nếu $T \vdash \mathrm{Con}_T$, thì $T \vdash G_T$, và điều này mâu thuẫn với phần 1 của @thm:inc-first.
:::

Chứng minh này chính là phần 1 của định lý thứ nhất, “nếu $T$ phi mâu thuẫn, thì $T \nvdash G_T$”, được thực hiện bên trong $T$. Vì $G_T$ nói rằng nó không chứng minh được, điều này cho $T \vdash \mathrm{Con}_T \to G_T$, và $\mathrm{Con}_T$ không thể là một định lý. Đặc biệt $\mathsf{PA}$ không chứng minh $\mathrm{Con}_{\mathsf{PA}}$, và lý thuyết $\mathsf{PA} \cup \{\neg \mathrm{Con}_{\mathsf{PA}}\}$ là phi mâu thuẫn.

::: check chk:inc-statements
1. Chỉ ra rằng $\mathsf{PA} \nvdash \neg G_{\mathsf{PA}}$ suy ra từ phần 2 của @thm:inc-first.
2. Lý thuyết $T = \mathsf{Q} \cup \{G_{\mathsf{Q}}\}$ chứa $\mathsf{Q}$ và có tập tiên đề quyết định được, và $T \vdash G_{\mathsf{Q}}$. Áp dụng @thm:inc-first cho $T$. $T$ không quyết định được câu nào?
3. Cho $T$ mâu thuẫn. Chỉ ra rằng $T \vdash G_T$ và $T \vdash \mathrm{Con}_T$. Giả thiết nào của hai định lý loại trừ trường hợp này?
:::
