---
title: Các công thức Sigma-một
source: content/F5-computability/09-incompleteness-theorems/01-ginc-sigma-one.md
source_hash: "6ac39967"
translator: agent
reviewed_by: ""
---

F2 đã chứng tỏ rằng $\mathsf{Q}$ quyết định mọi câu bị chặn (@prop:pa-delta-zero-absolute). Thêm một lượng từ $\exists$ không bị chặn trước một công thức bị chặn thì vẫn giữ được một nửa điều này: $\mathsf{Q}$ chứng minh câu đó mỗi khi nó đúng. Nửa này chính là điều mà các chứng minh của chương này dùng tới.

::: definition def:ginc-sigma-one (Công thức $\Sigma_1$)
Một **công thức $\Sigma_1$** của $\mathcal{L}_A$ là một công thức $\exists y_1 \cdots \exists y_n \, \varphi$ với $\varphi$ bị chặn (@def:pa-delta-zero). Một công thức $\Pi_1$ là một công thức có dạng $\forall y_1 \cdots \forall y_n \, \varphi$ với $\varphi$ bị chặn. Một quan hệ $R \subseteq \mathbb{N}^k$ là $\Sigma_1$ khi có một công thức $\Sigma_1$ định nghĩa nó trong $\mathfrak{N}$.
:::

::: lean def:ginc-sigma-one
:::

Phủ định của một công thức $\Sigma_1$ tương đương với một công thức $\Pi_1$. Công thức $\exists a \, \exists b \, (x = a \cdot a + b \cdot b)$ định nghĩa các tổng của hai bình phương. Nó là $\Sigma_1$, và cũng tương đương với một công thức bị chặn, vì $a$ và $b$ không vượt quá $x$. Công thức $\exists x \, (x \cdot x = \overline{49})$ là một câu $\Sigma_1$. @fig:ginc-sigma-one kiểm tra các trường hợp $x = 0, 1, 2, \dots$ của nó cho tới nhân chứng $7$.

::: figure fig:ginc-sigma-one {fig=f5-ginc-sigma-one width=1.0}
Một câu $\Sigma_1$ được kiểm tra bằng một cuộc tìm kiếm. Với $\exists x \, (x \cdot x = \overline{49})$, phần bị chặn $x \cdot x = \overline{49}$ được quyết định với $x = 0, 1, 2, \dots$, và cuộc tìm kiếm dừng tại nhân chứng $7$. Với $\exists x \, (x \cdot x = \overline{50})$, nó không bao giờ dừng.
:::

::: theorem thm:ginc-sigma-one-complete (Tính $\Sigma_1$-đầy đủ) {lean="none: Mathlib không có hệ chứng minh cho logic bậc nhất"}
Mọi câu $\Sigma_1$ đúng trong $\mathfrak{N}$ đều chứng minh được trong $\mathsf{Q}$.
:::

::: proof
Cho $\exists y_1 \cdots \exists y_n \, \varphi$ là một câu đúng, với $\varphi$ bị chặn. Khi đó $\mathfrak{N} \models \varphi[m_1, \dots, m_n]$ với một bộ $m_1, \dots, m_n$ nào đó. Theo @prop:pa-delta-zero-absolute, $\mathsf{Q} \vdash \varphi(\bar{m}_1, \dots, \bar{m}_n)$. Dùng ${\exists}\mathrm{I}$ $n$ lần, ta được $\mathsf{Q} \vdash \exists y_1 \cdots \exists y_n \, \varphi$.
:::

Tính chất này là **tính $\Sigma_1$-đầy đủ**. Vì $\mathfrak{N} \models \mathsf{Q}$, chiều ngược lại cũng đúng: một câu $\Sigma_1$ chứng minh được trong $\mathsf{Q}$ khi và chỉ khi nó đúng. Điều tương tự đúng với mọi lý thuyết phi mâu thuẫn $T \supseteq \mathsf{Q}$ có các định lý đều đúng, chẳng hạn $\mathsf{PA}$.

Với các câu $\Pi_1$ thì không có gì như vậy. Một câu $\Pi_1$ đúng $\forall y \, \varphi(y)$ có vô hạn trường hợp đúng, và mỗi trường hợp có một chứng minh, nhưng các chứng minh này không gộp lại thành một chứng minh. @sec:ginc-halting chứng tỏ rằng mọi lý thuyết phi mâu thuẫn $T \supseteq \mathsf{Q}$ có tập tiên đề c.e. đều bỏ sót một câu đúng nào đó tương đương với một câu $\Pi_1$. Sự bất đối xứng này là sự bất đối xứng của @thm:cenum-complement: các câu $\Sigma_1$ đúng là c.e., còn các phủ định của chúng rồi sẽ hóa ra không là c.e.

Bản thân chứng minh của @thm:ginc-sigma-one-complete là một thuật toán. Một cuộc tìm kiếm qua các bộ $(m_1, \dots, m_n)$ theo thứ tự của phép ghép cặp sẽ tìm ra một nhân chứng, và @alg:pa-delta-zero xác nhận nó. Gói `examples/F5/arith` làm việc này trong `Search`. Với câu $\exists x \, \exists y \, (x \cdot y = \overline{91} \wedge \bar{1} < x \wedge \bar{1} < y)$, nó tới cặp $(13, 7)$ tại mã $217$.

::: check chk:ginc-sigma-one
1. $\forall x < \bar{5} \, \exists y \, (x + y = \bar{5})$ có phải là một công thức $\Sigma_1$ không? Nó có tương đương với một công thức như vậy không?
2. $\mathsf{Q}$ có chứng minh $\exists x \, (S(x) = \bar{3})$ không?
3. Câu $\exists x \, (S(x) = 0)$ là $\Sigma_1$. $\mathsf{Q}$ có chứng minh nó không?
:::
