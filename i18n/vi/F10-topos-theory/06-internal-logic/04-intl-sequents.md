---
title: "Nhiều loại, và các kiểu có thể rỗng"
source: content/F10-topos-theory/06-internal-logic/04-intl-sequents.md
source_hash: "942b6054"
translator: agent
reviewed_by: ""
---

F2 suy dẫn các công thức của một loại, trong một cấu trúc có miền khác rỗng. Một topos có nhiều kiểu, và một kiểu có thể rỗng, hoặc rỗng tại một số giai đoạn, như $\mathsf{y}(0)$ trong @ex:intl-chain-double-negation. Vì vậy ta ghi lại các biến của mỗi bước.

Một **dãy suy diễn trong ngữ cảnh** là một biểu thức $\phi \vdash_{\vec{x}} \psi$, trong đó $\phi$ và $\psi$ là các công thức trong ngữ cảnh $\vec{x}$. Nó *đúng* trong $\mathcal{E}$ nếu $[\![ \vec{x} . \phi ]\!] \leq [\![ \vec{x} . \psi ]\!]$. Một công thức $\vec{x} . \phi$ là hằng đúng khi và chỉ khi $\top \vdash_{\vec{x}} \phi$ đúng.

::: definition def:intl-deduction (Suy diễn trực giác có ngữ cảnh) {lean="none: chương này không có liên kết với Lean"}
Một dãy suy diễn là *suy dẫn được* từ một tập $T$ các dãy suy diễn nếu nó thuộc $T$ hoặc được suy ra bằng các quy tắc sau. Một quy tắc có $\iff$ dùng được theo cả hai chiều. Trong mỗi quy tắc, mọi công thức đều ở trong ngữ cảnh của dãy suy diễn.

1. *Cấu trúc.* $\phi \vdash_{\vec{x}} \phi$. Từ $\phi \vdash_{\vec{x}} \psi$ và $\psi \vdash_{\vec{x}} \chi$ suy ra $\phi \vdash_{\vec{x}} \chi$. Từ $\phi \vdash_{\vec{x}} \psi$ suy ra $\phi[\vec{t}/\vec{x}] \vdash_{\vec{y}} \psi[\vec{t}/\vec{x}]$, với các hạng thức $\vec{t}$ trong ngữ cảnh $\vec{y}$.
2. *Đẳng thức.* $\top \vdash_{x} x = x$, và $(\vec{x} = \vec{y}) \wedge \phi \vdash_{\vec{z}} \phi[\vec{y}/\vec{x}]$, trong đó $\vec{z}$ chứa các biến của $\vec{x}$ và $\vec{y}$.
3. *Phép hội.* $\phi \vdash_{\vec{x}} \top$, $\phi \wedge \psi \vdash_{\vec{x}} \phi$, $\phi \wedge \psi \vdash_{\vec{x}} \psi$. Từ $\phi \vdash_{\vec{x}} \psi$ và $\phi \vdash_{\vec{x}} \chi$ suy ra $\phi \vdash_{\vec{x}} \psi \wedge \chi$.
4. *Phép tuyển.* $\bot \vdash_{\vec{x}} \phi$, $\phi \vdash_{\vec{x}} \phi \vee \psi$, $\psi \vdash_{\vec{x}} \phi \vee \psi$. Từ $\phi \vdash_{\vec{x}} \chi$ và $\psi \vdash_{\vec{x}} \chi$ suy ra $\phi \vee \psi \vdash_{\vec{x}} \chi$.
5. *Phép kéo theo.* $\phi \wedge \psi \vdash_{\vec{x}} \chi$ $\iff$ $\phi \vdash_{\vec{x}} \psi \Rightarrow \chi$.
6. *Lượng từ.* Với một biến $y$ không có trong $\vec{x}$: $\phi \vdash_{\vec{x}, y} \psi$ $\iff$ $\exists y \, \phi \vdash_{\vec{x}} \psi$, và $\psi \vdash_{\vec{x}, y} \phi$ $\iff$ $\psi \vdash_{\vec{x}} \forall y \, \phi$. Ở đây $\psi$ có các biến tự do nằm trong $\vec{x}$.
7. *Hạng thức.* $\top \vdash \pi_1 \langle x, y \rangle = x$, $\top \vdash \pi_2 \langle x, y \rangle = y$, $\top \vdash \langle \pi_1 z, \pi_2 z \rangle = z$ và $\top \vdash_{z \colon 1} z = *$, trong các ngữ cảnh hiển nhiên.
:::

Quy tắc thế với $\vec{t} = \vec{x}$ trong ngữ cảnh $\vec{x}, z$ là *phép làm yếu*: một biến mới có thể đi vào ngữ cảnh. Một biến chỉ rời khỏi ngữ cảnh khi một hạng thức có kiểu của nó được thế vào chỗ nó, hoặc khi quy tắc 6 ràng buộc nó. Các quy tắc cho $\vee$, $\Rightarrow$, $\exists$ và $\forall$ là các quy tắc của F2 dưới dạng dãy suy diễn (@def:pnd-intuitionistic, @def:fnd-forall-rules, @def:fnd-exists-rules), và quy tắc 2 cho các quy tắc về đẳng thức (@def:fnd-equality-rules). Luật bài trung và quy tắc chứng minh gián tiếp không nằm trong số các quy tắc.

## Từ “với mọi” đến “có”

Trong F2, $\forall y \, \phi \to \exists y \, \phi$ là suy dẫn được. Với các ngữ cảnh, ta được ít hơn. Từ $\forall y \, \phi \vdash_{\vec{x}} \forall y \, \phi$, quy tắc 6 cho $\forall y \, \phi \vdash_{\vec{x}, y} \phi$. Từ $\exists y \, \phi \vdash_{\vec{x}} \exists y \, \phi$, nó cho $\phi \vdash_{\vec{x}, y} \exists y \, \phi$. Một phép cắt cho
$$ \forall y \, \phi \vdash_{\vec{x}, y} \exists y \, \phi . $$
Để bỏ $y$, ta cần một hạng thức $t \colon B$ trong ngữ cảnh $\vec{x}$. Khi đó phép thế $t$ vào chỗ $y$ cho $\forall y \, \phi \vdash_{\vec{x}} \exists y \, \phi$. Không có hạng thức thì không thể làm bước này, và ví dụ sau chỉ ra rằng dãy suy diễn có thể không đúng.

::: example ex:intl-empty-sort (Một loại rỗng)
Trong $\mathsf{Set}$, cho $B = \varnothing$, và cho $\phi$ là $\bot$ trong ngữ cảnh $y \colon B$. Câu $\forall y \, \bot$ có nghĩa là $\forall_\pi(\varnothing) = 1$, vì $\pi^{-1}(1) = \varnothing$. Câu $\exists y \, \bot$ có nghĩa là $0$. Vậy $\forall y \, \bot \vdash \exists y \, \bot$ không đúng trong ngữ cảnh rỗng. Trong ngữ cảnh $y \colon B$ nó đúng, vì $[\![ y ]\!] = \varnothing$ chỉ có một vật con.
:::

Điều tương tự xảy ra với $B = \mathsf{y}(0)$ trên một xích, nơi $B$ có phần tử tại một giai đoạn duy nhất. Ở đó, $\exists y \colon B \, \top$ đúng tại giai đoạn $0$ và không đúng tại các giai đoạn khác, và do đó dãy suy diễn $\top \vdash \exists y \, \top$ không đúng, trong khi $\top \vdash_{y} \exists y \, \top$ đúng.

::: pitfall
Một chứng minh trên giấy thường nói “cho $y$ là một phần tử của $B$” và dùng $y$ trong kết luận. Việc này thêm $y$ vào ngữ cảnh. Khi đó một kết luận không có $y$ cần một phần tử của $B$, tức là câu $\exists y \colon B \, \top$ hoặc một hạng thức có kiểu $B$. Quy tắc 6 chỉ bỏ $y$ sau một $\exists$ trong giả thiết.
:::

::: check chk:intl-sequents
1. Suy dẫn $\exists y \, \top \wedge \forall y \, \phi \vdash \exists y \, \phi$, với $\phi$ trong ngữ cảnh $y$.
2. Suy dẫn $\phi \wedge \exists y \, \psi \vdash_{\vec{x}} \exists y \, (\phi \wedge \psi)$, với $\phi$ trong ngữ cảnh $\vec{x}$.
3. Vì sao $\top \vdash_{x \colon B} \exists y \colon B \; y = x$ là suy dẫn được với mỗi kiểu $B$?
:::
