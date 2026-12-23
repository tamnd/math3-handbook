---
title: Định lý thứ hai và định lý Löb
source: content/F5-computability/09-incompleteness-theorems/06-ginc-second.md
source_hash: "ad53030d"
translator: agent
reviewed_by: ""
---

Định lý bất toàn thứ hai của F2 (@thm:inc-second) nói rằng một lý thuyết phi mâu thuẫn $T \supseteq \mathsf{PA}$ có tập tiên đề quyết định được thì không chứng minh được $\mathrm{Con}_T$. Chứng minh của nó dùng các điều kiện suy dẫn được, mà F2 chỉ phát biểu (@prop:inc-derivability-conditions), giống như F2 đã phát biểu định lý Rosser (@cor:inc-rosser) mà @sec:ginc-halting đã chứng minh. Mục này giải thích các điều kiện đó từ đâu mà có và suy ra định lý Löb, mà định lý thứ hai là một trường hợp riêng.

Cho $T$ là một lý thuyết như vậy. Quan hệ “$x$ mã hóa một phép suy dẫn của câu $y$ từ $T$” là quyết định được, và cho $\mathrm{Prf}_T(x, y)$ là công thức mà chứng minh của @thm:ginc-representability dựng cho nó. Viết $\Box \varphi$ thay cho $\mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$ (@def:inc-provability-predicate). Vậy $\mathrm{Con}_T$ là $\neg \Box \bot$.

::: proposition prop:ginc-derivability (Các điều kiện suy dẫn được) {lean="none: Mathlib không có hệ chứng minh cho logic bậc nhất"}
Với mọi câu $\varphi$ và $\psi$:

- D1: nếu $T \vdash \varphi$ thì $T \vdash \Box \varphi$;
- D2: $T \vdash \Box (\varphi \to \psi) \to (\Box \varphi \to \Box \psi)$;
- D3: $T \vdash \Box \varphi \to \Box \Box \varphi$.

Đây là @prop:inc-derivability-conditions cho công thức $\mathrm{Prf}_T$ này. D1 đúng với mọi công thức biểu diễn quan hệ đó trong $\mathsf{Q}$. D2 và D3 có thể sai với các công thức khác như vậy, và chương này phát biểu chúng kèm tài liệu tham khảo.
:::

::: proof
Với D1, cho $n$ mã hóa một phép suy dẫn của $\varphi$ từ $T$. Khi đó $\mathsf{Q} \vdash \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner \varphi \urcorner})$, vì $\mathrm{Prf}_T$ biểu diễn quan hệ đó, và ${\exists}\mathrm{I}$ cho $\mathsf{Q} \vdash \Box \varphi$. D2 và D3 được chứng minh trong [@hilbertbernays1939; @smith2013].
:::

D2 nói rằng $T$ biết modus ponens: hai phép suy dẫn, của $\varphi \to \psi$ và của $\varphi$, ghép lại thành một phép suy dẫn của $\psi$. Chứng minh của nó cần $\mathsf{PA}$ để kiểm chứng rằng mã của phép suy dẫn ghép được tính đúng.

D3 dựa trên tính $\Sigma_1$-đầy đủ được hình thức hóa: $\mathsf{PA} \vdash \sigma \to \Box \sigma$ với mọi câu $\Sigma_1$ $\sigma$. Đó là chứng minh của @thm:ginc-sigma-one-complete được thực hiện bên trong $\mathsf{PA}$, bằng quy nạp theo công thức bị chặn, và $\mathsf{Q}$ không đủ cho việc này. Công thức $\psi$ của @thm:ginc-representability, như đã viết, không phải là $\Sigma_1$, vì $z \preceq w$ giấu một lượng từ $\exists v$ không bị chặn dưới dấu $\to$. Nhưng $\mathsf{PA} \vdash z \preceq w \leftrightarrow z < S(w)$. Với điều này, và với $u < S(z)$ để chặn $\forall u$, $\mathsf{PA}$ chứng minh $\Box \varphi$ tương đương với một câu $\Sigma_1$ $\sigma$. Tính đầy đủ được hình thức hóa cho $\sigma$, cùng với D1 và D2 để chuyển qua lại giữa $\sigma$ và $\Box \varphi$ dưới $\Box$, cho D3. @fig:ginc-derivability cho thấy mỗi điều kiện chuyển cái gì.

::: figure fig:ginc-derivability {fig=f5-ginc-derivability width=1.0}
Các điều kiện suy dẫn được. D1 biến một định lý của $T$ thành một định lý về $T$. D2 là modus ponens dưới $\Box$. D3 là D1 được chứng minh bên trong $T$: từ $\Box \varphi$, mà $\mathsf{PA}$ chứng minh tương đương với một câu $\Sigma_1$, $T$ suy ra $\Box \Box \varphi$.
:::

## Định lý Löb

Henkin đặt câu hỏi về một câu $H$ với $T \vdash H \leftrightarrow \Box H$, câu nói rằng “Tôi chứng minh được”. Bổ đề đường chéo cho những câu như vậy. Câu trả lời của Löb là $T$ chứng minh được chúng, và **định lý Löb** còn nói nhiều hơn [@lob1955].

::: theorem thm:ginc-lob (Định lý Löb) {lean="none: Mathlib không có hệ chứng minh cho logic bậc nhất"}
Cho $T$ là một lý thuyết trong $\mathcal{L}_A$ chứa $\mathsf{PA}$ và có tập tiên đề quyết định được, và cho $\varphi$ là một câu. Nếu $T \vdash \Box \varphi \to \varphi$ thì $T \vdash \varphi$.
:::

::: proof
Theo bổ đề đường chéo (@thm:inc-diagonal) áp dụng cho $\mathrm{Prov}_T(y) \to \varphi$, có một câu $L$ với $T \vdash L \leftrightarrow (\Box L \to \varphi)$. Từ $T \vdash L \to (\Box L \to \varphi)$, dùng D1 một lần và D2 hai lần, ta được
$$ T \vdash \Box L \to (\Box \Box L \to \Box \varphi) . $$
Cùng với D3, $T \vdash \Box L \to \Box \varphi$. Theo giả thiết, $T \vdash \Box L \to \varphi$, và do đó $T \vdash L$ theo cách chọn $L$. Khi đó D1 cho $T \vdash \Box L$, và do đó $T \vdash \varphi$.
:::

@fig:ginc-lob trình bày các bước. Với $\varphi = \bot$, định lý Löb nói: nếu $T \vdash \neg \Box \bot$ thì $T \vdash \bot$. Vậy một lý thuyết phi mâu thuẫn $T$ không chứng minh được $\mathrm{Con}_T$, đó chính là định lý thứ hai. Chứng minh này hoàn toàn không dùng @thm:inc-first.

::: figure fig:ginc-lob {fig=f5-ginc-lob width=1.0}
Chứng minh của định lý Löb. Bổ đề đường chéo cho $L$, câu nói rằng “nếu tôi chứng minh được thì $\varphi$”. Các điều kiện suy dẫn được cho thấy $\Box L \to \Box \varphi$, giả thiết biến nó thành $\Box L \to \varphi$, tức là $L$. D1 cho $\Box L$, và modus ponens cho $\varphi$.
:::

Định lý Löb cũng cho biết $T$ nghĩ gì về tính đúng đắn của chính nó. Câu $\Box \varphi \to \varphi$ nói rằng “nếu $T$ chứng minh $\varphi$ thì $\varphi$”. Theo định lý, $T$ chỉ chứng minh câu đó với những $\varphi$ mà $T$ vốn đã chứng minh được. Vậy $T$ không thể chứng minh tính đúng đắn của chính nó, dù chỉ cho một câu không chứng minh được.

::: check chk:ginc-second
1. $\mathrm{Con}_T$ là một câu $\Sigma_1$ hay một câu $\Pi_1$?
2. $T$ có chứng minh câu $H$ trong câu hỏi của Henkin không?
3. Chứng minh của Löb dùng điều kiện nào trong D1, D2, D3 nhiều hơn một lần?
:::
