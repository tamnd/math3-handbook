---
title: Bổ đề Yoneda
source: content/F6-category-theory/04-yoneda/03-yon-lemma.md
source_hash: "b37793e4"
translator: agent
reviewed_by: ""
---

Một phép biến đổi tự nhiên đi ra từ một hàm tử Hom trông như một khối dữ liệu lớn: một ánh xạ tại mỗi vật của phạm trù, với một hình vuông cho mỗi cấu xạ. Mục này chỉ ra rằng nó chỉ là một phần tử. Kết quả này là **bổ đề Yoneda**. Chứng minh theo dõi phần tử $1_X$ qua một hình vuông, như trong chứng minh của @thm:yon-cayley.

## Bổ đề

Cho $F$ là một tiền bó trên $\mathcal{C}$, và cho $X$ là một vật. Một phép biến đổi tự nhiên $\alpha \colon \operatorname{Hom}(-, X) \Rightarrow F$ có một thành phần $\alpha_X \colon \operatorname{Hom}(X, X) \to F(X)$, và $\operatorname{Hom}(X, X)$ có một phần tử đặc biệt, $1_X$.

::: theorem thm:yon-lemma (Bổ đề Yoneda)
Cho $\mathcal{C}$ là một phạm trù nhỏ địa phương, cho $F$ là một tiền bó trên $\mathcal{C}$, và cho $X$ là một vật của $\mathcal{C}$.

1. Ánh xạ
$$ \theta \colon \operatorname{Nat}(\operatorname{Hom}(-, X), F) \to F(X) , \qquad \alpha \mapsto \alpha_X(1_X) , $$
là một song ánh. Nghịch đảo của nó biến $x \in F(X)$ thành phép biến đổi $\alpha^x$ với các thành phần $\alpha^x_Y(f) = F(f)(x)$, với $f \colon Y \to X$.
2. Cho $\mathcal{C}$ nhỏ. Khi đó $\theta$ tự nhiên theo $X$ và theo $F$. Với $h \colon X' \to X$, và với một cấu xạ tiền bó $\beta \colon F \Rightarrow G$,
$$ \theta(\alpha \circ \operatorname{Hom}(-, h)) = F(h)(\theta(\alpha)) , \qquad \theta(\beta \circ \alpha) = \beta_X(\theta(\alpha)) . $$
:::

::: lean thm:yon-lemma
:::

Ở đây $\operatorname{Hom}(-, h) \colon \operatorname{Hom}(-, X') \Rightarrow \operatorname{Hom}(-, X)$ là phép biến đổi $g \mapsto h \circ g$. Nó tự nhiên, vì $h \circ (g \circ f) = (h \circ g) \circ f$.

::: proof
Chứng minh gồm năm bước.

1. *$\alpha^x$ tự nhiên.* Cho $x \in F(X)$ và $g \colon Y' \to Y$. Với $f \colon Y \to X$,
$$ F(g)(\alpha^x_Y(f)) = F(g)(F(f)(x)) = F(f \circ g)(x) = \alpha^x_{Y'}(f \circ g) , $$
vì $F$ đảo thứ tự các hợp thành. Vế phải là $\alpha^x_{Y'}$ áp dụng cho $\operatorname{Hom}(g, X)(f)$, nên hình vuông của $g$ giao hoán.
2. *$\theta(\alpha^x) = x$.* Theo định nghĩa, $\theta(\alpha^x) = \alpha^x_X(1_X) = F(1_X)(x) = x$.
3. *Mọi $\alpha$ đều là $\alpha^x$ với $x = \theta(\alpha)$.* Cho $\alpha$ tự nhiên, và cho $f \colon Y \to X$. Hình vuông của $\alpha$ ứng với $f$ nói rằng $\alpha_Y(h \circ f) = F(f)(\alpha_X(h))$ với mọi $h \in \operatorname{Hom}(X, X)$. Lấy $h = 1_X$:
$$ \alpha_Y(f) = F(f)(\alpha_X(1_X)) = F(f)(\theta(\alpha)) = \alpha^{\theta(\alpha)}_Y(f) . $$
4. *$\theta$ là một song ánh.* Bước 2 và bước 3 nói rằng $x \mapsto \alpha^x$ vừa là nghịch đảo phải vừa là nghịch đảo trái của $\theta$.
5. *Tính tự nhiên.* Với $h \colon X' \to X$, phép biến đổi $\alpha \circ \operatorname{Hom}(-, h)$ biến $1_{X'}$ thành $\alpha_{X'}(h)$. Theo bước 3, phần tử này là $F(h)(\theta(\alpha))$. Với $\beta \colon F \Rightarrow G$, phép biến đổi $\beta \circ \alpha$ biến $1_X$ thành $\beta_X(\alpha_X(1_X)) = \beta_X(\theta(\alpha))$.
:::

Bước 3 là toàn bộ ý tưởng, và @fig:yon-lemma vẽ nó. Hình vuông của $\alpha$ ứng với $f$ đưa phần tử $1_X$ tới $f$ ở một phía và tới $\theta(\alpha)$ ở phía kia. Vì hình vuông giao hoán, $\alpha_Y(f)$ được xác định bởi $\theta(\alpha)$. Các phép nhân phải trong chứng minh của @thm:yon-cayley đóng vai trò của các ánh xạ $\operatorname{Hom}(f, X)$.

::: figure fig:yon-lemma {fig=f6-yon-lemma width=0.85}
Hình vuông của chứng minh. Bên trái: hình vuông tự nhiên của $\alpha \colon \operatorname{Hom}(-, X) \Rightarrow F$ ứng với $f \colon Y \to X$. Bên phải: cùng hình vuông đó trên các phần tử. Cấu xạ đồng nhất $1_X$ đi tới $x = \alpha_X(1_X)$ theo cạnh trên và tới $f$ theo cạnh trái đi xuống, nên $\alpha_Y(f) = F(f)(x)$. Chương trình lấy $200$ đồ thị ngẫu nhiên làm tiền bó trên cặp song song, liệt kê mọi phép biến đổi tự nhiên từ $\operatorname{Hom}(-, 0)$ và từ $\operatorname{Hom}(-, 1)$, và kiểm tra đẳng thức này cho từng phép biến đổi.
:::

Hai đẳng thức của phần 2 nói rằng hai hình vuông giao hoán, một hình vuông cho một cấu xạ $h$ và một hình vuông cho một cấu xạ tiền bó $\beta$. @fig:yon-naturality vẽ chúng. Nói cách khác: $\theta$ không phụ thuộc vào cách đặt tên các vật và các tiền bó.

::: figure fig:yon-naturality {fig=f6-yon-naturality width=0.9}
Tính tự nhiên của $\theta$. Bên trái: theo $X$, với $h \colon X' \to X$. Bên phải: theo $F$, với $\beta \colon F \Rightarrow G$. Các ánh xạ thẳng đứng ở bên trái của mỗi hình vuông là phép hợp thành với $\operatorname{Hom}(-, h)$ và với $\beta$. Chương trình kiểm tra cả hai hình vuông cho các đồ thị ngẫu nhiên làm tiền bó trên cặp song song, với $h = u$ và $h = v$, và với $10$ cấu xạ $\beta$ giữa các đồ thị ngẫu nhiên, tìm được bằng một phép tìm kiếm.
:::

## Ví dụ

Bổ đề có một dạng khác trong mỗi phạm trù.

::: example ex:yon-lemma (Bổ đề Yoneda trong bốn phạm trù)
1. *Nhóm.* Cho $\mathcal{C} = \mathsf{B}G$, và cho $F$ là một tác động phải của $G$ trên một tập $Y$, như trong @ex:yon-presheaves. Tiền bó $\operatorname{Hom}(-, \ast)$ là $G$ với phép nhân phải, và một phép biến đổi tự nhiên là một ánh xạ $\sigma \colon G \to Y$ với $\sigma(h g) = \sigma(h) \cdot g$. Bổ đề nói rằng $\sigma$ được xác định bởi $\sigma(1)$, qua $\sigma(g) = \sigma(1) \cdot g$, và mỗi $y \in Y$ cho một ánh xạ như vậy. Với $Y = G$, đây là @thm:yon-cayley.
2. *Tập sắp thứ tự bộ phận.* Cho $P$ là một tập sắp thứ tự bộ phận và $D$ là một tập dưới. Cho $F(y)$ có một phần tử khi $y \in D$, và không có phần tử nào trong trường hợp còn lại. Vì $D$ là một tập dưới, đây là một tiền bó. Một phép biến đổi tự nhiên $\operatorname{Hom}(-, x) \Rightarrow F$ gồm một ánh xạ từ một tập một phần tử vào $F(y)$ với mỗi $y \le x$. Có một phép biến đổi như vậy khi $\mathord{\downarrow} x \subseteq D$, và không có khi ngược lại. Bổ đề nói rằng có một phép biến đổi như vậy đúng khi $x \in D$.
3. *Đồ thị.* Trên cặp song song, $\operatorname{Hom}(-, 0)$ là đồ thị có một đỉnh và không có cạnh nào, và $\operatorname{Hom}(-, 1)$ là đồ thị có một cạnh nối hai đỉnh khác nhau. Một cấu xạ từ đồ thị thứ nhất đến một đồ thị $F$ chọn một đỉnh của $F$. Một cấu xạ từ đồ thị thứ hai chọn một cạnh, cùng với các đầu mút của nó. Bổ đề cũng nói như vậy: $F(0)$ là tập các đỉnh, và $F(1)$ là tập các cạnh.
4. *Tập hợp.* Cho $\mathcal{C} = \mathsf{Set}$ và $F = \mathcal{P}$. Các phép biến đổi tự nhiên $\operatorname{Hom}(-, X) \Rightarrow \mathcal{P}$ tương ứng với các tập con $S \subseteq X$. Phép biến đổi ứng với $S$ biến $f \colon Y \to X$ thành $f^{-1}(S)$.
:::

Trường hợp $F = \operatorname{Hom}(-, Y)$ đủ quan trọng để phát biểu riêng. Nó là nền tảng của mục sau.

::: corollary cor:yon-hom (Phép biến đổi giữa các hàm tử Hom)
Cho $\mathcal{C}$ là một phạm trù nhỏ địa phương. Mỗi phép biến đổi tự nhiên $\alpha \colon \operatorname{Hom}(-, X) \Rightarrow \operatorname{Hom}(-, Y)$ là $\operatorname{Hom}(-, h)$, phép hợp thành với $h$, với đúng một cấu xạ $h \colon X \to Y$, cụ thể là $h = \alpha_X(1_X)$.
:::

::: proof
Theo @thm:yon-lemma, $\alpha = \alpha^h$ với đúng một $h \in \operatorname{Hom}(X, Y)$, cụ thể là $h = \alpha_X(1_X)$. Với $f \colon Z \to X$, $\alpha^h_Z(f) = \operatorname{Hom}(f, Y)(h) = h \circ f$. Vậy $\alpha^h = \operatorname{Hom}(-, h)$.
:::

::: lean cor:yon-hom
:::

## Dạng hiệp biến

Mỗi phát biểu về $\mathcal{C}$ có một phát biểu đối ngẫu về $\mathcal{C}^{\mathrm{op}}$ (@thm:cat-duality). Một hàm tử $G \colon \mathcal{C} \to \mathsf{Set}$ là một tiền bó trên $\mathcal{C}^{\mathrm{op}}$, và $\operatorname{Hom}_{\mathcal{C}^{\mathrm{op}}}(-, A) = \operatorname{Hom}_{\mathcal{C}}(A, -)$. Vậy bổ đề có một dạng thứ hai.

::: corollary cor:yon-covariant (Bổ đề Yoneda hiệp biến)
Cho $\mathcal{C}$ là một phạm trù nhỏ địa phương, cho $G \colon \mathcal{C} \to \mathsf{Set}$ là một hàm tử, và cho $A$ là một vật. Ánh xạ $\alpha \mapsto \alpha_A(1_A)$ là một song ánh từ $\operatorname{Nat}(\operatorname{Hom}(A, -), G)$ lên $G(A)$. Nghịch đảo của nó biến $a \in G(A)$ thành phép biến đổi với các thành phần $f \mapsto G(f)(a)$, với $f \colon A \to Y$.
:::

::: proof
Áp dụng @thm:yon-lemma cho tiền bó $G$ trên $\mathcal{C}^{\mathrm{op}}$ và vật $A$. Một cấu xạ $f \colon A \to Y$ của $\mathcal{C}$ là một cấu xạ $Y \to A$ của $\mathcal{C}^{\mathrm{op}}$, và $G$ biến nó thành $G(f)$.
:::

::: lean cor:yon-covariant
:::

Dạng hiệp biến trả lời một câu hỏi về các phép toán. Cho $U \colon \mathsf{Grp} \to \mathsf{Set}$ là hàm tử quên. Một phép biến đổi tự nhiên $\tau \colon U \Rightarrow U$ là một ánh xạ $\tau_G \colon G \to G$ cho mỗi nhóm, với $\psi(\tau_G(g)) = \tau_{G'}(\psi(g))$ cho mỗi đồng cấu $\psi$. Các ánh xạ $g \mapsto g^n$ là những phép toán như vậy. Còn phép toán nào khác không? Theo @ex:yon-representable, $U \cong \operatorname{Hom}(\mathbb{Z}, -)$. Vậy theo @cor:yon-covariant, các phép toán tương ứng với các phần tử của $U(\mathbb{Z}) = \mathbb{Z}$, và phép toán ứng với $n$ là $g \mapsto g^n$. Mọi phép toán một biến trên tất cả các nhóm, giao hoán với mọi đồng cấu, đều là một lũy thừa.

::: check chk:yon-lemma
1. Với tiền bó $\mathcal{P}$ trên $\mathsf{Set}$ và $X = \{1, 2, 3\}$, hãy viết phép biến đổi $\alpha^S$ với $S = \{1, 2\}$ tại ánh xạ $f \colon \{a, b\} \to X$, $f(a) = 1$, $f(b) = 3$.
2. Cho $F$ là đồ thị có một đỉnh và hai khuyên. Có bao nhiêu cấu xạ đồ thị từ $\operatorname{Hom}(-, 1)$ đến $F$?
3. Theo @cor:yon-covariant, có bao nhiêu phép biến đổi tự nhiên từ hàm tử quên $\mathsf{CRing} \to \mathsf{Set}$ đến chính nó? Hãy mô tả chúng.
:::
