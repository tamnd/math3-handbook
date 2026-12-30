---
title: "Topos phân loại"
source: content/F10-topos-theory/10-classifying-toposes/06-clto-classifying-topos.md
source_hash: "4fef810b"
translator: agent
reviewed_by: ""
---

Các bó trên site cú pháp tạo thành một topos có một mô hình đặc biệt. Mỗi mô hình trong mỗi topos Grothendieck là một ảnh ngược của mô hình này, theo một cách duy nhất sai khác đẳng cấu. Mục này chứng minh điều đó, và suy ra tính đầy đủ đối với các mô hình trong các topos.

## Định lý

::: theorem thm:clto-classifying-topos (Topos phân loại) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathbb{T}$ là một lý thuyết hình học, và cho $\mathsf{Set}[\mathbb{T}] = \mathsf{Sh}(\mathcal{C}_{\mathbb{T}}, J_{\mathbb{T}})$. Có một mô hình $G_{\mathbb{T}}$ của $\mathbb{T}$ trong $\mathsf{Set}[\mathbb{T}]$ có tính chất sau. Với mỗi topos Grothendieck $\mathcal{E}$, hàm tử
$$ \mathsf{Geom}(\mathcal{E}, \mathsf{Set}[\mathbb{T}]) \to \mathsf{Mod}_{\mathbb{T}}(\mathcal{E}) , \qquad f \mapsto f^\ast G_{\mathbb{T}} , $$
là một tương đương. Nó tự nhiên theo $\mathcal{E}$: với $g \colon \mathcal{F} \to \mathcal{E}$, $(f g)^\ast G_{\mathbb{T}} \cong g^\ast f^\ast G_{\mathbb{T}}$. Mỗi cặp $(\mathcal{B}, N)$ gồm một topos Grothendieck và một mô hình có cùng tính chất đó đều có $\mathcal{B} \simeq \mathsf{Set}[\mathbb{T}]$, qua một tương đương gửi $N$ đến một mô hình đẳng cấu với $G_{\mathbb{T}}$.
:::

Topos $\mathsf{Set}[\mathbb{T}]$ là **topos phân loại** của $\mathbb{T}$, và $G_{\mathbb{T}}$ là **mô hình generic** của nó. Nhiều sách gọi nó là “mô hình phổ dụng”. Trong F8, từ “mô hình phổ dụng” có một nghĩa khác, nên ta giữ từ “generic”. Cấu xạ hình học $f$ với $f^\ast G_{\mathbb{T}} \cong M$ *phân loại* $M$.

::: proof
*Kế hoạch.* Hợp thành ba tương đương: các cấu xạ hình học vào các bó, các hàm tử phẳng liên tục trên một site có các giới hạn hữu hạn, và các mô hình.

Tôpô $J_{\mathbb{T}}$ là dưới chính tắc theo @prop:clto-syntactic-topology, nên phép nhúng Yoneda $\mathsf{y}$ rơi vào $\mathsf{Set}[\mathbb{T}]$, và $\mathbf{a} \mathsf{y} \cong \mathsf{y}$. Theo @thm:gmor-continuous, $f \mapsto f^\ast \mathsf{y}$ là một tương đương $\mathsf{Geom}(\mathcal{E}, \mathsf{Set}[\mathbb{T}]) \simeq \mathsf{Flat}_{J_{\mathbb{T}}}(\mathcal{C}_{\mathbb{T}}, \mathcal{E})$. Giả thiết của định lý đó là một site nhỏ, và $\mathcal{C}_{\mathbb{T}}$ nhỏ theo @lem:clto-normal-form. Theo @thm:gmor-lex-extension, các hàm tử phẳng trên $\mathcal{C}_{\mathbb{T}}$ là các hàm tử bảo toàn các giới hạn hữu hạn, vì $\mathcal{C}_{\mathbb{T}}$ có các giới hạn hữu hạn (@prop:clto-syntactic-structure). Sau đó @thm:clto-models-functors biến chúng thành các mô hình.

Mũi tên đồng nhất của $\mathsf{Set}[\mathbb{T}]$ tương ứng với $\mathsf{y}$, nên $\mathsf{y}$ là một hàm tử liên tục bảo toàn các giới hạn hữu hạn. Cho $G_{\mathbb{T}}$ là mô hình của nó. Khi đó $G_{\mathbb{T}} A = \mathsf{y}\{x \colon A . \top\}$. Với mỗi $f$, mô hình của $f^\ast \mathsf{y}$ có các loại $f^\ast \mathsf{y}\{x \colon A . \top\} = f^\ast(G_{\mathbb{T}} A)$, và điều tương tự đúng với các ký hiệu. Vậy hợp thành của ba tương đương là $f \mapsto f^\ast G_{\mathbb{T}}$. Tính tự nhiên đúng vì $(f g)^\ast \cong g^\ast f^\ast$. Các đẳng cấu này là các đẳng cấu chính tắc, nên chúng thỏa mãn các luật nhất quán.

*Tính duy nhất.* Cho $(\mathcal{B}, N)$ có tính chất đó. Mô hình $G_{\mathbb{T}}$ cho $p \colon \mathsf{Set}[\mathbb{T}] \to \mathcal{B}$ với $p^\ast N \cong G_{\mathbb{T}}$, và $N$ cho $q \colon \mathcal{B} \to \mathsf{Set}[\mathbb{T}]$ với $q^\ast G_{\mathbb{T}} \cong N$. Khi đó $(q p)^\ast G_{\mathbb{T}} \cong p^\ast N \cong G_{\mathbb{T}}$. Hàm tử $f \mapsto f^\ast G_{\mathbb{T}}$ đầy đủ và trung thành. Vậy đẳng cấu $(q p)^\ast G_{\mathbb{T}} \cong 1^\ast G_{\mathbb{T}}$ là ảnh của một đẳng cấu $q p \cong 1$. Theo cùng cách, $p q \cong 1$.
:::

Theo chứng minh của @thm:clto-models-functors, mô hình generic diễn giải mỗi công thức bằng bó biểu diễn được của vật tương ứng:
$$ [\![ \vec{x} . \varphi ]\!]_{G_{\mathbb{T}}} = \mathsf{y}\{\vec{x} . \varphi\} \subseteq \mathsf{y}\{\vec{x} . \top\} . $$
@fig:clto-generic vẽ định lý này. Với lý thuyết rỗng của một loại, topos phân loại vật của Mục 10.1 có cùng tính chất đó. Vậy phần về tính duy nhất cho $\mathsf{Set}[\mathbb{T}] \simeq [\mathsf{FinSet}, \mathsf{Set}]$, với $U$ là mô hình generic. @ex:clto-bare-sort đã tìm thấy $\mathsf{FinSet}^{\mathrm{op}}$ bên trong $\mathcal{C}_{\mathbb{T}}$.

::: figure fig:clto-generic {fig=f10-clto-generic width=0.85}
Tính chất phổ dụng. Topos phân loại $\mathsf{Set}[\mathbb{T}]$ ở trên cùng chứa mô hình generic $G_{\mathbb{T}}$. Ba topos bên dưới, $\mathsf{Set}$, một topos các bó trên một không gian và một topos các $G$-tập, mỗi topos chứa một mô hình $M$. Từ mỗi topos đó có một cấu xạ hình học $f$ đi đến $\mathsf{Set}[\mathbb{T}]$, và $f^\ast G_{\mathbb{T}} \cong M$. Chương trình kiểm tra rằng mỗi mũi tên kết thúc ở ô trên cùng và rằng các nhãn nằm ngoài các mũi tên.
:::

## Tính đầy đủ

::: theorem thm:clto-completeness (Tính đầy đủ đối với các mô hình trong các topos) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathbb{T}$ là một lý thuyết hình học và $\varphi \vdash_{\vec{x}} \psi$ là một dãy suy diễn hình học. Các điều sau tương đương.

1. $\mathbb{T}$ chứng minh được $\varphi \vdash_{\vec{x}} \psi$.
2. Dãy suy diễn là hằng đúng trong mỗi mô hình của $\mathbb{T}$ trong mỗi topos Grothendieck.
3. Dãy suy diễn là hằng đúng trong mô hình generic $G_{\mathbb{T}}$.
:::

::: proof
Từ phần 1 suy ra phần 2 theo @thm:clto-soundness, và từ phần 2 suy ra phần 3. Giả sử phần 3. Khi đó $\mathsf{y}\{\vec{x} . \varphi\} \le \mathsf{y}\{\vec{x} . \psi\}$ trong $\operatorname{Sub}(\mathsf{y}\{\vec{x} . \top\})$. Vậy $\mathsf{y}$ của phép bao hàm của $\varphi$ phân tích qua $\mathsf{y}$ của phép bao hàm của $\psi$. Các bó tạo thành một phạm trù con đầy của các tiền bó, và $\mathsf{y}$ đầy đủ và trung thành (@thm:yon-embedding). Vậy phép bao hàm của $\varphi$ phân tích qua phép bao hàm của $\psi$ trong $\mathcal{C}_{\mathbb{T}}$. Theo phần 2 của @prop:clto-syntactic-structure, điều này nói rằng $\mathbb{T}$ chứng minh được $\varphi \vdash_{\vec{x}} \psi$.
:::

Chứng minh đã dùng hai sự kiện: $J_{\mathbb{T}}$ là dưới chính tắc, nên nghĩa của mỗi công thức là một bó biểu diễn được, và $\mathsf{y}$ đầy đủ và trung thành. Nói chung không có đủ mô hình trong $\mathsf{Set}$. Mục 10.8 cho một lý thuyết phi mâu thuẫn không có mô hình nào trong $\mathsf{Set}$, và chứng minh tính đầy đủ đối với các $\mathsf{Set}$-mô hình của các lý thuyết mạch lạc.

::: check chk:clto-classifying-topos
1. Cho một mô hình $M$ trong $\mathcal{E}$ và một cấu xạ hình học $g \colon \mathcal{F} \to \mathcal{E}$. Cấu xạ hình học nào phân loại $g^\ast M$?
2. Giả sử $\mathbb{T}$ chứng minh được $\top \vdash_{()} \bot$. Chỉ ra rằng $\mathsf{Set}[\mathbb{T}]$ tương đương với topos có một vật.
:::
