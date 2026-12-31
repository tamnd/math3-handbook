---
title: "Cấu trúc con và câu phổ dụng"
source: content/F8-model-theory/02-compactness-uses/04-cpct-universal.md
source_hash: "dadfa3b6"
translator: agent
reviewed_by: ""
---

Các số nguyên nằm bên trong trường các số hữu tỉ. Chúng không tạo thành một trường, vì $2$ không có nghịch đảo. Nhưng tích của hai số nguyên khác $0$ thì khác $0$, như trong mọi trường. Những tính chất nào của một cấu trúc truyền xuống các cấu trúc con của nó?

## Cấu trúc con giữ lại điều gì

Một câu phổ dụng có dạng $\forall x \, \theta(x)$, trong đó $x$ là một bộ biến, có thể rỗng, và $\theta$ không có lượng từ. Nếu câu ấy đúng trong $\mathfrak{N}$ và $\mathfrak{M} \subseteq \mathfrak{N}$, thì nó đúng trong $\mathfrak{M}$ (@exr:fol-universal-substructure). Một *công thức phổ dụng* $\varphi(x) = \forall y \, \theta(x, y)$ cũng có tính chất ấy: nếu $\mathfrak{M} \subseteq \mathfrak{N}$, còn $a$ là một bộ trong $M$ và $\mathfrak{N} \models \varphi(a)$, thì $\mathfrak{M} \models \varphi(a)$. Thật vậy, một phần tử bác bỏ công thức trong $\mathfrak{M}$ cũng thuộc $\mathfrak{N}$. Một câu đòi hỏi sự tồn tại của một phần tử thì có thể sai trong cấu trúc con, như @fig:cpct-universal cho thấy.

::: figure fig:cpct-universal {fig=f8-cpct-universal width=0.9}
Các số nguyên là một cấu trúc con của $(\mathbb{Q}, +, -, 0)$. Ba số nguyên và hệ thức $1 + 2 = 3$ giữa chúng là như nhau trong cả hai cấu trúc. Nghiệm $\frac{1}{2}$ của $y + y = 1$ nằm ngoài $\mathbb{Z}$. Hình vẽ cho thấy một vài trong số vô hạn điểm.
:::

::: definition def:cpct-universal-theory (Lý thuyết phổ dụng)
Một **lý thuyết phổ dụng** là một lý thuyết có cùng các mô hình như một tập câu phổ dụng nào đó. Với một lý thuyết $T$, cho $T_\forall$ là tập mọi câu phổ dụng $\sigma$ có $T \models \sigma$.
:::

::: lean def:cpct-universal-theory
:::

Chẳng hạn, lý thuyết các thứ tự tuyến tính là phổ dụng, còn $\operatorname{DLO}$ thì không, vì $\mathbb{Z}$ với thứ tự của nó là một cấu trúc con của $\mathbb{Q}$. Hai câu phổ dụng gộp lại tương đương với một câu phổ dụng: ta đổi tên các biến và viết mọi lượng từ ra phía trước.

::: theorem thm:cpct-universal-part (Các mô hình của phần phổ dụng)
Cho $T$ là một $\mathcal{L}$-lý thuyết. Một $\mathcal{L}$-cấu trúc $\mathfrak{M}$ là một mô hình của $T_\forall$ khi và chỉ khi $\mathfrak{M}$ là một cấu trúc con của một mô hình của $T$.
:::

::: proof
Một cấu trúc con của một mô hình của $T$ thỏa mãn mọi câu phổ dụng suy ra từ $T$. Ngược lại, cho $\mathfrak{M}$ là một mô hình của $T_\forall$.

*Bước 1, các ký hiệu mới.* Lấy một hằng $c_m$ cho mỗi $m \in M$.

*Bước 2, các câu.* Đặt $\Sigma = T \cup \operatorname{Diag}(\mathfrak{M})$, với sơ đồ nguyên tử của @def:mstr-diagrams.

*Bước 3, một phần hữu hạn.* Hội của hữu hạn câu lấy từ sơ đồ có dạng $\theta(c_m)$, trong đó $m$ là một bộ gồm các phần tử khác nhau của $M$ và $\theta(x)$ không có lượng từ. Ta có $\mathfrak{M} \models \theta(m)$.

*Bước 4, một mô hình của phần hữu hạn.* Ta khẳng định rằng $T \cup \{\theta(c_m)\}$ có một mô hình. Nếu tập này không có mô hình, thì $T \models \neg \theta(c_m)$, nên $T \models \forall x \, \neg \theta(x)$ theo @lem:mstr-new-constants. Câu này thuộc $T_\forall$. Vậy nó đúng trong $\mathfrak{M}$, trái với $\mathfrak{M} \models \theta(m)$.

Theo tính compact, tập $\Sigma$ có một mô hình. Theo @prop:mstr-diagram, sau khi đổi tên các phần tử, thu hẹp của mô hình ấy về $\mathcal{L}$ là một mở rộng của $\mathfrak{M}$, và đó là một mô hình của $T$.
:::

::: lean thm:cpct-universal-part
:::

::: example ex:cpct-domains (Miền nguyên và trường)
Lấy ngôn ngữ $\{+, -, \cdot, 0, 1\}$ và lý thuyết $T$ của các trường. Tiên đề $\forall x \, \exists y \, (x = 0 \vee x \cdot y = 1)$ không phải là phổ dụng. Một cấu trúc con của một trường chứa $0$ và $1$ và đóng đối với $+$, $-$ và $\cdot$, nên nó là một vành con, và nó là một miền nguyên. Mỗi miền nguyên là một vành con của trường các thương của nó (@thm:idom-fraction-field). Vậy các mô hình của $T_\forall$ là các miền nguyên. Các tiên đề của vành giao hoán, câu $0 \neq 1$ và câu $\forall x \, \forall y \, (x \cdot y = 0 \to x = 0 \vee y = 0)$ là phổ dụng, và chúng có cùng các mô hình ấy. Do đó một câu phổ dụng đúng trong mọi trường có thể được chứng minh mà không dùng phép chia. Câu ấy suy ra từ các tiên đề này.
:::

::: example ex:cpct-substructures-q (Các cấu trúc con của nhóm các số hữu tỉ)
Trong ngôn ngữ $\{+, -, 0\}$, các cấu trúc con của $(\mathbb{Q}, +, -, 0)$ là các nhóm con. Nếu không có ký hiệu $-$, thì $\mathbb{N}$ cũng là một cấu trúc con. Hai nhóm con $\mathbb{Z}$ và $\{k / 2^n : k \in \mathbb{Z}, n \in \mathbb{N}\}$ không thỏa mãn câu $\forall x \, \exists y \, (y + y + y = x)$, mà câu này đúng trong $\mathbb{Q}$. Vậy lý thuyết $T$ của $(\mathbb{Q}, +, -, 0)$ không phải là phổ dụng. Những nhóm nào thỏa mãn $T_\forall$?

*Các mô hình của $T_\forall$ đúng là các nhóm abel không xoắn.* Các tiên đề của nhóm abel và các câu $\forall x \, (nx = 0 \to x = 0)$ với $n \geq 1$ là phổ dụng và đúng trong $\mathbb{Q}$. Ngược lại, cho $A$ là một nhóm abel không xoắn, và cho $\forall x \, \theta(x)$ là một câu phổ dụng sai trong $A$, chẳng hạn $A \models \neg \theta(a)$. Câu ấy cũng sai trong nhóm con $H$ sinh bởi các thành phần của $a$. Theo @cor:fab-torsion-free, nhóm $H$ đẳng cấu với $\mathbb{Z}^n$ với một $n$ nào đó, và $\mathbb{Z}^n \subseteq \mathbb{Q}^{n + 1}$. Vậy câu ấy sai trong $\mathbb{Q}^{n + 1}$. Các không gian vectơ khác $0$ trên $\mathbb{Q}$ thỏa mãn cùng các câu (@prop:mstr-spectra). Vậy câu ấy sai trong $\mathbb{Q}$, và nó không thuộc $T_\forall$.
:::

## Chiều ngược lại

Ta biết rằng nếu một lý thuyết là phổ dụng, thì các cấu trúc con của mô hình cũng là mô hình. Bây giờ ta chỉ ra rằng tính chất này xác định dạng của các tiên đề.

::: theorem thm:cpct-los-tarski (Łoś và Tarski)
Cho $T$ là một $\mathcal{L}$-lý thuyết.

1. Lý thuyết $T$ là phổ dụng khi và chỉ khi mỗi cấu trúc con của một mô hình của $T$ là một mô hình của $T$.
2. Cho $\varphi(x)$ là một $\mathcal{L}$-công thức. Hai điều kiện sau tương đương. (a) Nếu $\mathfrak{M} \subseteq \mathfrak{N}$ là các mô hình của $T$ và $a$ là một bộ trong $M$ với $\mathfrak{N} \models \varphi(a)$, thì $\mathfrak{M} \models \varphi(a)$. (b) Có một công thức phổ dụng $\psi(x)$ với $T \models \forall x \, (\varphi(x) \leftrightarrow \psi(x))$.
:::

::: proof
1. Ta đã biết một chiều. Giả sử lớp các mô hình của $T$ đóng đối với cấu trúc con. Theo @thm:cpct-universal-part, mỗi mô hình của $T_\forall$ là một cấu trúc con của một mô hình của $T$, nên nó là một mô hình của $T$. Mỗi mô hình của $T$ là một mô hình của $T_\forall$. Vậy $T$ có cùng các mô hình như $T_\forall$.
2. Từ (b) suy ra (a), vì sự tương đương trong (b) đúng trong cả hai mô hình. Giả sử có (a). Cho $c$ là một bộ hằng mới ứng với $x$. Cho $\Gamma$ là tập các câu $\psi(c)$, trong đó $\psi(x)$ là một $\mathcal{L}$-công thức phổ dụng với $T \models \forall x \, (\varphi(x) \to \psi(x))$. Theo @lem:mstr-new-constants, tập $\Gamma$ là phần phổ dụng của lý thuyết $T \cup \{\varphi(c)\}$ trong ngôn ngữ có thêm $c$.

   Ta khẳng định rằng $T \cup \Gamma \models \varphi(c)$. Cho $\mathfrak{M}$ là một mô hình của $T$ và $a$ là một bộ trong $M$ sao cho $\Gamma$ đúng nếu $c$ có giá trị $a$. Theo @thm:cpct-universal-part, có một mở rộng $\mathfrak{N} \supseteq \mathfrak{M}$ là một mô hình của $T$ với $\mathfrak{N} \models \varphi(a)$. Khi đó (a) cho $\mathfrak{M} \models \varphi(a)$.

   Theo tính compact (@cor:lsk-compactness-consequence), có các câu $\psi_1(c), \dots, \psi_r(c)$ trong $\Gamma$ sao cho $T$ cùng với các câu này kéo theo $\varphi(c)$. Cho $\psi$ là một công thức phổ dụng tương đương với $\psi_1 \wedge \dots \wedge \psi_r$. Với $r = 0$, cho $\psi$ là $\forall y \, (y = y)$. Khi đó $T \models \varphi(c) \leftrightarrow \psi(c)$, và @lem:mstr-new-constants bỏ các hằng đi.
:::

::: lean thm:cpct-los-tarski
:::

Định lý nói về từng lý thuyết $T$ một. Với $T = \emptyset$, định lý nói: một câu truyền từ mỗi cấu trúc xuống mọi cấu trúc con của nó thì tương đương logic với một câu phổ dụng.

Định lý có một dạng đối ngẫu. Một công thức $\varphi$ tương đương modulo $T$ với một công thức tồn tại khi và chỉ khi nó truyền từ mỗi mô hình của $T$ lên mọi mô hình lớn hơn của $T$. Để thấy điều này, ta áp dụng phần 2 cho $\neg \varphi$.

::: check chk:cpct-universal

1. Lý thuyết các nhóm có phổ dụng trong ngôn ngữ $\{\cdot, {}^{-1}, 1\}$ không? Còn trong ngôn ngữ $\{\cdot\}$ thì sao?
2. Các mô hình của $T_\forall$ là những cấu trúc nào nếu $T$ là lý thuyết các tập vô hạn?
3. Cho $T$ đầy đủ, và cho $\mathfrak{M}$ là một mô hình của $T$. Có phải mỗi mô hình của $T_\forall$ đều nhúng được vào một mở rộng sơ cấp của $\mathfrak{M}$ không?
:::
