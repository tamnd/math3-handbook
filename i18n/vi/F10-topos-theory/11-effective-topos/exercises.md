---
title: "Bài tập"
source: content/F10-topos-theory/11-effective-topos/exercises.md
source_hash: "2d11ebf2"
translator: agent
reviewed_by: ""
---

::: exercise exr:eftp-skk {level=1}
Trong một đại số tổ hợp tử bộ phận, hãy chỉ ra rằng $\mathsf{s} \, \mathsf{k} \, c \, a = a$ với mọi $a$ và $c$ sao cho $c \, a \downarrow$. Từ đó suy ra rằng $\mathsf{s} \, \mathsf{k} \, \mathsf{s}$ và $\mathsf{s} \, \mathsf{k} \, (\mathsf{k} \, \mathsf{k})$ tác động như các phần tử đồng nhất, như $\mathsf{i}$. Trong $\mathcal{K}_1$, hãy tìm một $c$ sao cho với mọi $a$, $\mathsf{s} \, \mathsf{k} \, c \, a$ không có giá trị.
:::

::: exercise exr:eftp-and-swap {level=1}
Trong tripos hiện thực hóa, hãy cho các phần tử hiện thực hóa của $\phi \wedge \psi \vdash \psi \wedge \phi$ và của $\phi \vee \psi \vdash \psi \vee \phi$. Hãy kiểm tra rằng mỗi phần tử hiện thực hóa ấy không phụ thuộc vào $\phi$ và $\psi$.
:::

::: exercise exr:eftp-nabla-two {level=1}
Trong $\mathsf{Asm}(\mathbb{A})$, với $\mathbb{A}$ không tầm thường, hãy tìm mọi ánh xạ $\nabla \{0, 1\} \to 2$ và mọi ánh xạ $2 \to \nabla \{0, 1\}$. Hai vật $2$ và $\nabla \{0, 1\}$ có đẳng cấu với nhau không?
:::

::: exercise exr:eftp-per-mod3 {level=1}
Trong $\mathcal{K}_1$, đặt $n \sim m$ khi $n \equiv m \pmod 3$. Chỉ ra rằng $\sim$ là một quan hệ tương đương bộ phận, và rằng tập khiêm tốn của nó đẳng cấu với assembly $X$ có $|X| = \{0, 1, 2\}$ và $E_X(j) = \{ j \}$.
:::

::: exercise exr:eftp-total-commutative {level=2}
Giả sử $\mathbb{A}$ là một đại số tổ hợp tử bộ phận sao cho $a \, b \simeq b \, a$ với mọi $a, b$. Chỉ ra rằng $\mathbb{A}$ có đúng một phần tử.
:::

::: exercise exr:eftp-numerals {level=2}
Giả sử $\mathbb{A}$ không tầm thường. Chỉ ra rằng $\overline{n} \ne \overline{m}$ khi $n \ne m$.
:::

::: exercise exr:eftp-halting {level=2}
Trong $\mathsf{Eff}$, đặt $H = \{ n : n \, n \downarrow \} \subseteq \mathbb{N}$, và đọc $H$ như một quan hệ như trong @prop:eftp-arithmetic. Chỉ ra rằng $\forall n \, (H(n) \vee \neg H(n))$ không có phần tử hiện thực hóa nào. Chỉ ra rằng với mỗi số $n$ riêng lẻ, $H(n) \vee \neg H(n)$ có một phần tử hiện thực hóa.
:::

::: exercise exr:eftp-mono-epi {level=2}
Giả sử $\mathbb{A}$ không tầm thường, và gọi $j \colon N \to \nabla \mathbb{N}$ là ánh xạ có $j(n) = n$. Chỉ ra rằng $j$ là một đơn cấu và là một toàn cấu trong $\mathsf{Asm}(\mathbb{A})$. Chỉ ra rằng $I j$ là một đơn cấu nhưng không là một toàn cấu trong $\mathsf{RT}(\mathbb{A})$.
:::

::: exercise exr:eftp-induction {level=2}
Hãy dùng $\mathsf{r}$ để cho các phần tử theo dõi của phép cộng và của phép nhân $N \times N \to N$. Hãy chứng minh bằng quy nạp rằng chúng là các phần tử theo dõi.
:::

::: exercise exr:eftp-markov {level=2}
Lấy $R \subseteq \mathbb{N}$, và đọc $R$ như một quan hệ như trong @prop:eftp-arithmetic. Chỉ ra rằng dạng sau đây của nguyên lý Markov hằng đúng trong $\mathsf{RT}(\mathbb{A})$:
$$ \forall n \, (R(n) \vee \neg R(n)) \wedge \neg \neg \exists n \, R(n) \Rightarrow \exists n \, R(n) . $$
Hãy viết phần tử hiện thực hóa bằng $\mathsf{z}$. Bước nào trong chứng minh của bạn dùng logic cổ điển?
:::

::: exercise exr:eftp-choice {level=3}
Giả sử $\mathbb{A}$ không tầm thường. Lấy $R \subseteq \mathbb{N} \times \mathbb{N}$, đọc $R$ như một quan hệ như trong @prop:eftp-arithmetic, và giả sử $c$ hiện thực hóa $\forall n \, \exists m \, R(n, m)$.

1. Hãy tìm một ánh xạ $f \colon N \to N$ trong $\mathsf{Asm}(\mathbb{A})$ và một phần tử hiện thực hóa $\forall n \, R(n, f(n))$.
2. Chỉ ra rằng $\mathsf{RT}(\mathbb{A})$ không thỏa mãn tiên đề chọn nội tại.
3. Hãy giải thích vì sao phần 1 không mâu thuẫn với phần 2.
:::

::: exercise exr:eftp-graph-decidable {level=3}
Trong $\mathsf{RT}(\mathcal{P}(\mathbb{N}))$, lấy một tập $A \subseteq \mathbb{N}$ bất kỳ, và đọc $A$ như một quan hệ như trong @prop:eftp-arithmetic. Chỉ ra rằng $\forall n \, (A(n) \vee \neg A(n))$ hằng đúng. Hãy so sánh với @exr:eftp-halting.
:::

::: exercise exr:eftp-exponentials {level=3}
Với các assembly $X$ và $Y$, gọi $|Y^X|$ là tập các ánh xạ $X \to Y$, và gọi $E(f)$ là tập các phần tử theo dõi của $f$. Chỉ ra rằng $Y^X$ là một vật lũy thừa trong $\mathsf{Asm}(\mathbb{A})$. Chỉ ra rằng nếu $Y$ là một tập khiêm tốn thì $Y^X$ là một tập khiêm tốn.
:::

::: exercise exr:eftp-modest-products {level=4 source=hyland1988}
Gọi $J$ là một assembly, và với mỗi $j \in |J|$, gọi $X_j$ là một tập khiêm tốn. Gọi $|P|$ là tập các họ $x = (x_j)_j$, với $x_j \in |X_j|$, sao cho tập sau đây khác rỗng:
$$ E_P(x) = \{ a : a \, b \in E_{X_j}(x_j) \text{ với mọi } j \in |J| \text{ và } b \in E_J(j) \} . $$

1. Chỉ ra rằng $P$ là một tập khiêm tốn.
2. Gọi $Z$ là một assembly. Chỉ ra rằng các ánh xạ $Z \to P$ tương ứng với các họ hàm $g_j \colon |Z| \to |X_j|$ có một phần tử theo dõi chung $c$: $c \, d \, b \in E_{X_j}(g_j z)$ với mọi $z$, mọi $d \in E_Z(z)$, mọi $j$ và mọi $b \in E_J(j)$.
3. Đặt $J = \nabla J_0$ với $J_0 \ne \varnothing$, và đặt $X_j = Y$ với mọi $j$. Chỉ ra rằng $P \cong Y$.
4. Chỉ ra rằng phần 3 không còn đúng với $X_j = \nabla \{0, 1\}$ và $J_0 = \{0, 1\}$. (Ở đây $\nabla \{0, 1\}$ không là một tập khiêm tốn.)
:::

::: exercise exr:eftp-lean {level=2 lean=true}
Trong Lean 4 không có lệnh `import` nào, hãy viết một đại số tổ hợp tử bộ phận dưới dạng một cấu trúc có một phép áp dụng `C → C → Option C` và các tiên đề của @def:eftp-pca. Hãy định nghĩa các biểu thức theo một biến, phép lấy giá trị của chúng và phép trừu tượng hóa $\lambda^*$ với ba quy tắc của Mục 11.2. Hãy chứng minh trường hợp $n = 1$ của @prop:eftp-combinatory-completeness.
:::

## Cùng trao đổi

1. *Giảng lại.* Hãy giải thích cho một người bạn vì sao một phần tử hiện thực hóa của $\phi \vee \psi$ phải cho biết vế nào đúng, và điều này liên quan gì đến các thuật toán.
2. Trong $\mathsf{Eff}$, mỗi ánh xạ $N \to N$ đều tính được, nhưng trong $\mathsf{RT}(\mathcal{P}(\mathbb{N}))$ mỗi hàm đều là một ánh xạ. Phần nào của đại số tạo ra sự khác biệt này?
3. Vì sao các assembly không tạo thành một topos, và $\mathsf{RT}(\mathbb{A})$ thêm vào điều gì để sửa chỗ này?
4. Topos $\mathsf{Eff}$ thỏa mãn nguyên lý Markov nhưng bác bỏ luật bài trung. Nguyên lý nào gần với thực hành của một lập trình viên hơn?
