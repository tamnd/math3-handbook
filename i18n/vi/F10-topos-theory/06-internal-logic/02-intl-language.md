---
title: "Một ngôn ngữ cho mỗi topos"
source: content/F10-topos-theory/06-internal-logic/02-intl-language.md
source_hash: "89093cb2"
translator: agent
reviewed_by: ""
---

Trong các tập hợp, công thức “có $y$ với $(x, y) \in R$” chỉ tập các $x$ có một phần tử tương ứng. Trong một topos ta muốn điều tương tự: một công thức có các biến tự do chỉ một vật con của một tích. Mục này cố định ngôn ngữ và nghĩa của nó. Trong suốt mục này, $\mathcal{E}$ là một topos.

## Kiểu, hạng thức và công thức

::: definition def:intl-language (Ngôn ngữ nội tại) {lean="none: chương này không có liên kết với Lean"}
**Ngôn ngữ nội tại của topos** $\mathcal{E}$ được dựng theo ba bước.

1. *Kiểu.* Mỗi vật của $\mathcal{E}$ là một kiểu, và $1$ cùng $\Omega$ cũng vậy. Nếu $A$ và $B$ là các kiểu, thì $A \times B$ và $PA$ là các kiểu. Mỗi kiểu chỉ một vật của $\mathcal{E}$, với các tích cho $\times$, các vật tập lũy thừa cho $P$, và $\Omega = P1$. Ta viết vật đó bằng cùng một chữ cái.
2. *Hạng thức.* Với mỗi kiểu có vô hạn biến $x \colon A$. Nếu $\sigma \colon A$ là một hạng thức và $f \colon A \to B$ là một mũi tên của $\mathcal{E}$, thì $f(\sigma) \colon B$ là một hạng thức. Ngoài ra có hạng thức $* \colon 1$, các cặp $\langle \sigma, \tau \rangle \colon A \times B$, các phép chiếu $\pi_1 \sigma$ và $\pi_2 \sigma$, và với mỗi công thức $\phi$ có hạng thức $\{ y \colon B \mid \phi \} \colon PB$.
3. *Công thức.* Các công thức nguyên tử là $\top$, $\bot$, $\sigma = \tau$ với các hạng thức cùng kiểu, và $\sigma \in \tau$ với $\sigma \colon B$ và $\tau \colon PB$. Nếu $\phi$ và $\psi$ là các công thức, thì $\phi \wedge \psi$, $\phi \vee \psi$, $\phi \Rightarrow \psi$, $\exists y \colon B \, \phi$ và $\forall y \colon B \, \phi$ cũng vậy.
:::

Ta viết $\neg \phi$ thay cho $\phi \Rightarrow \bot$, và $\phi \Leftrightarrow \psi$ thay cho $(\phi \Rightarrow \psi) \wedge (\psi \Rightarrow \phi)$. Vì $\Omega = P1$, một hạng thức $\sigma \colon \Omega$ cho công thức $* \in \sigma$, mà ta viết là $\sigma$. Các biến tự do và các biến ràng buộc như trong F2 (@def:fol-term). Điểm mới là mỗi công thức đi kèm một danh sách các biến.

Một *ngữ cảnh* là một danh sách $\vec{x} = (x_1 \colon A_1, \dots, x_n \colon A_n)$ gồm các biến phân biệt. Một **công thức trong ngữ cảnh** là một công thức $\phi$ cùng một ngữ cảnh $\vec{x}$ chứa mọi biến tự do của nó. Ta viết $\vec{x} . \phi$. Danh sách có thể chứa các biến không xuất hiện trong $\phi$, và nó có thể rỗng. Viết $[\![ \vec{x} ]\!] = A_1 \times \dots \times A_n$, với $[\![ () ]\!] = 1$.

## Nghĩa của một công thức

Ta cần các lượng từ theo một mũi tên $f \colon X \to Y$. Các ảnh cho $\exists_f \colon \operatorname{Sub}(X) \to \operatorname{Sub}(Y)$ với $\exists_f \dashv f^{-1}$, theo (I1) của @sec:etop-images. Với liên hợp phải, cho $\Pi_f$ là liên hợp phải của $f^* \colon \mathcal{E}/Y \to \mathcal{E}/X$ (@thm:etop-pullback-functor). Một liên hợp phải bảo toàn các giới hạn (@thm:adj-preserves-limits), nên nó bảo toàn các đơn cấu và vật cuối. Do đó $\Pi_f$ gửi một đơn cấu $A \rightarrowtail X$, một vật của $\mathcal{E}/X$, đến một đơn cấu vào $1_Y$, tức là đến một vật con $\forall_f(A)$ của $Y$. Với $B \in \operatorname{Sub}(Y)$, các ánh xạ $B \to \forall_f(A)$ trên $Y$ tương ứng với các ánh xạ $f^* B \to A$ trên $X$. Trong mỗi trường hợp có nhiều nhất một ánh xạ, vì cả hai đích đều là đơn cấu. Vậy
$$ B \leq \forall_f(A) \quad \Longleftrightarrow \quad f^{-1}(B) \leq A . $$

::: definition def:intl-interpretation (Phép diễn giải) {lean="none: chương này không có liên kết với Lean"}
Cho $\vec{x}$ là một ngữ cảnh với $X = [\![ \vec{x} ]\!]$. Bằng đệ quy, một hạng thức $\sigma \colon B$ trong ngữ cảnh $\vec{x}$ nhận một mũi tên $[\![ \vec{x} . \sigma ]\!] \colon X \to B$, và một công thức trong ngữ cảnh nhận một vật con $[\![ \vec{x} . \phi ]\!] \in \operatorname{Sub}(X)$.

1. $x_i$ cho phép chiếu $\pi_i$. $f(\sigma)$ cho $f [\![ \sigma ]\!]$, và $*$ cho $!_X$. Các cặp và các phép chiếu cho các cặp và các phép chiếu của các mũi tên.
2. $\{ y \colon B \mid \phi \}$ cho tên $X \to PB$ của quan hệ $[\![ \vec{x}, y . \phi ]\!] \rightarrowtail X \times B$ (@def:etop-topos).
3. $\top$ cho $X$, và $\bot$ cho $0$. $\sigma = \tau$ cho bộ cân bằng của $[\![ \sigma ]\!]$ và $[\![ \tau ]\!]$. $\sigma \in \tau$ cho $([\![ \tau ]\!], [\![ \sigma ]\!])^{-1} (\in_B)$, vì $\in_B \rightarrowtail PB \times B$.
4. $\wedge$, $\vee$ và $\Rightarrow$ cho các phép toán của đại số Heyting $\operatorname{Sub}(X)$ (@prop:etop-internal-heyting).
5. $\exists y \colon B \, \phi$ cho $\exists_\pi [\![ \vec{x}, y . \phi ]\!]$, và $\forall y \colon B \, \phi$ cho $\forall_\pi [\![ \vec{x}, y . \phi ]\!]$, trong đó $\pi \colon X \times B \to X$ là phép chiếu. Nếu $y$ đã có trong $\vec{x}$, trước hết ta đổi tên biến ràng buộc $y$.
:::

Với một vật con $A \rightarrowtail B$ có tên $\alpha \colon 1 \to PB$, ta viết $\sigma \in A$ thay cho $\sigma \in \alpha(*)$. Khi đó $[\![ y \colon B . \, y \in A ]\!] = (\alpha \times 1_B)^{-1}(\in_B) = A$, theo định nghĩa của tên.

Một *câu* là một công thức trong ngữ cảnh rỗng. Nghĩa của nó là một vật con của $1$, gọi là *giá trị chân lý* của nó. Câu là *hằng đúng* nếu vật con này là toàn bộ $1$. Một công thức trong ngữ cảnh $\vec{x} . \phi$ là hằng đúng nếu $[\![ \vec{x} . \phi ]\!] = [\![ \vec{x} ]\!]$.

::: example ex:intl-sets-shadows (Lượng từ trong các tập hợp)
Trong $\mathsf{Set}$, cho $R \subseteq A \times B$ là nghĩa của $x, y . \phi$. Khi đó $\exists_\pi R$ là tập các $a$ sao cho $(a, b) \in R$ với một $b$ nào đó, tức là bóng của $R$ trên $A$. Còn $\forall_\pi R$ là tập các $a$ có $(a, b) \in R$ với mọi $b$, tức là các điểm mà cả cột của nó nằm trong $R$. @fig:intl-quantifiers vẽ cả hai. Với các tiền bó và các bó, hai tập này là hai tập của @prop:shfs-quantifiers, vì các liên hợp là duy nhất.
:::

::: figure fig:intl-quantifiers {fig=f10-intl-quantifiers width=0.85}
Một tập con $R$ của hình chữ nhật $A \times B$, vẽ thành một miền tô bóng. Dưới nó là bóng $\exists_\pi R$: các điểm của $A$ mà phía trên có một điểm nào đó của $R$. Dưới nữa là tập nhỏ hơn $\forall_\pi R$: các điểm của $A$ mà cả cột của nó nằm trong $R$. Chương trình tính cả hai tập trên một lưới và kiểm tra rằng $\forall_\pi R \subseteq \exists_\pi R$ và rằng mỗi cột của $\forall_\pi R$ là đầy.
:::

## Phép thế

Cho $\phi$ là một công thức trong ngữ cảnh $\vec{x} = (x_1, \dots, x_n)$, và cho $\vec{t} = (t_1, \dots, t_n)$ là các hạng thức trong một ngữ cảnh $\vec{y}$, với $t_i$ có kiểu của $x_i$. Khi đó $\phi[\vec{t} / \vec{x}]$ là công thức trong ngữ cảnh $\vec{y}$ thu được bằng cách thay đồng thời mỗi $x_i$ tự do bởi $t_i$. Trước đó, mỗi biến ràng buộc của $\phi$ được đổi tên thành một biến không có trong $\vec{y}$, để không biến nào của $\vec{t}$ bị bắt. Với các hạng thức cũng vậy. Viết $[\![ \vec{t} ]\!] = ([\![ t_1 ]\!], \dots, [\![ t_n ]\!]) \colon [\![ \vec{y} ]\!] \to [\![ \vec{x} ]\!]$.

Các lượng từ cần một hình vuông Beck-Chevalley cho mọi mũi tên, không chỉ cho các đơn cấu của @lem:etop-beck-chevalley.

::: lemma lem:intl-beck-chevalley (Lượng từ và kéo lùi) {lean="none: chương này không có liên kết với Lean"}
Cho $f \colon X \to Y$ và $g \colon Z \to Y$ là các mũi tên, và cho $P$ là tích thớ của chúng, với $f' \colon P \to Z$ và $g' \colon P \to X$. Khi đó với mỗi $A \in \operatorname{Sub}(X)$:
$$ g^{-1} \exists_f (A) = \exists_{f'} \, g'^{-1} (A) , \qquad g^{-1} \forall_f (A) = \forall_{f'} \, g'^{-1} (A) . $$
:::

::: proof
*Với $\exists$.* Cho $a \colon A \rightarrowtail X$. Theo phần 3 của @lem:etop-epi-stable, $g^{-1} \exists_f(A)$ là ảnh của kéo lùi của $f a$ theo $g$. Kéo lùi $a$ theo $g'$ để được $g'^{-1}(A) \rightarrowtail P$. Theo phép dán các tích thớ, hợp thành $g'^{-1}(A) \to P \to Z$ là kéo lùi của $f a$ theo $g$. Ảnh của nó là $\exists_{f'} g'^{-1}(A)$.

*Với $\forall$.* Cùng hình vuông đó, đọc với $f$ và $g$ đổi vai trò cho nhau, là một kéo lùi của $g$ theo $f$. Cho $B \in \operatorname{Sub}(Z)$. Theo các phép liên hợp và phần thứ nhất cho hình vuông này,
$$ \begin{aligned} B \leq g^{-1} \forall_f (A) & \iff \exists_g B \leq \forall_f A \iff f^{-1} \exists_g B \leq A \\ & \iff \exists_{g'} f'^{-1} B \leq A \iff f'^{-1} B \leq g'^{-1} A \iff B \leq \forall_{f'} g'^{-1} A . \end{aligned} $$
Vì điều này đúng với mỗi $B$, hai vật con bằng nhau.
:::

::: proposition prop:intl-substitution (Phép thế là ảnh ngược) {lean="none: chương này không có liên kết với Lean"}
Với các ký hiệu ở trên, $[\![ \vec{y} . \sigma[\vec{t} / \vec{x}] ]\!] = [\![ \vec{x} . \sigma ]\!] \, [\![ \vec{t} ]\!]$ với mỗi hạng thức $\sigma$ trong ngữ cảnh $\vec{x}$, và
$$ [\![ \vec{y} . \phi[\vec{t} / \vec{x}] ]\!] = [\![ \vec{t} ]\!]^{-1} [\![ \vec{x} . \phi ]\!] . $$
Nói riêng, thêm một biến $z$ vào ngữ cảnh là kéo lùi nghĩa theo phép chiếu, và đổi tên một biến ràng buộc không làm thay đổi nghĩa.
:::

::: proof
*Kế hoạch.* Ta dùng quy nạp theo các hạng thức và các công thức, cho mọi ngữ cảnh và mọi phép thế cùng một lúc. Viết $t = [\![ \vec{t} ]\!] \colon Y \to X$.

Trước hết ta chứng minh khẳng định cho các phép thế biến bởi biến, bao gồm phép đổi tên và phép làm yếu, bằng cùng phép quy nạp đó. Trong trường hợp này, các hạng thức đi qua một lượng từ lại là các biến. Trường hợp tổng quát sau đó dùng trường hợp riêng này cho các hạng thức $t_i$.

*Hạng thức.* Với một biến, $x_i[\vec{t}/\vec{x}] = t_i$, và $\pi_i t = [\![ t_i ]\!]$. Các trường hợp $f(\sigma)$, $*$, các cặp và các phép chiếu suy ra từ các quy tắc cho hợp thành. Với $\{ z \colon B \mid \phi \}$, cho $\rho \colon X \to PB$ là nghĩa của nó. Theo giả thiết quy nạp cho phép thế $(\vec{t}, z)$ vào chỗ $(\vec{x}, z)$, công thức $\phi[\vec{t} / \vec{x}]$ trong ngữ cảnh $\vec{y}, z$ có nghĩa là $(t \times 1_B)^{-1} [\![ \phi ]\!]$. Mà
$$ ((\rho t) \times 1_B)^{-1} (\in_B) = (t \times 1_B)^{-1} (\rho \times 1_B)^{-1} (\in_B) = (t \times 1_B)^{-1} [\![ \phi ]\!] . $$
Các tên là duy nhất, nên $\rho t$ là nghĩa của hạng thức mới.

*Công thức.* Với $\sigma = \tau$, ảnh ngược của một bộ cân bằng theo $t$ là bộ cân bằng của các hợp thành. Trường hợp $\in$ là một hợp thành của các ảnh ngược, và $\top$ được bảo toàn. Các phép nối được $t^{-1}$ bảo toàn, theo phần 3 của @prop:etop-internal-heyting. Với $\exists z \colon B \, \phi$, hình vuông có các cạnh $t \times 1_B$, $t$ và hai phép chiếu là một tích thớ. Vậy theo @lem:intl-beck-chevalley,
$$ [\![ \vec{y} . \exists z \, \phi[\vec{t}/\vec{x}] ]\!] = \exists_{\pi'} (t \times 1_B)^{-1} [\![ \phi ]\!] = t^{-1} \exists_\pi [\![ \phi ]\!] . $$
Trường hợp $\forall$ cũng vậy, với đẳng thức thứ hai của bổ đề.

Với các khẳng định cuối, một biến mới $z$ là phép thế $\vec{x} \mapsto \vec{x}$ từ ngữ cảnh $\vec{x}, z$, có mũi tên là phép chiếu. Một phép đổi tên biến ràng buộc không thay đổi bước nào của phép đệ quy.
:::

::: pitfall
Cùng một công thức trong hai ngữ cảnh có hai nghĩa. Công thức $\top$ có nghĩa là $1$ trong ngữ cảnh rỗng, và là $B$ trong ngữ cảnh $y \colon B$. Câu $\exists y \colon B \, \top$ có nghĩa là ảnh của $B \to 1$. Vậy nghĩa đó có thể là $0$, trong khi $\top$ trong ngữ cảnh $y$ là hằng đúng. Mục 6.4 dựng các quy tắc chứng minh trên sự khác biệt này.
:::

::: check chk:intl-language
1. Trong $\mathsf{Set}$, cho $A = B = \{ 1, 2, 3 \}$ và $R = \{ (a, b) : a \leq b \}$. Tính $\exists_\pi R$ và $\forall_\pi R$ trên $A$.
2. Chỉ ra rằng $[\![ \vec{x} . x_1 = x_1 ]\!]$ là toàn bộ $[\![ \vec{x} ]\!]$.
3. Chỉ ra rằng $\forall_f$ bảo toàn các giao. Liên hợp nào của $f^{-1}$ bảo toàn các hợp?
:::
