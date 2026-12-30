---
title: "Bài tập"
source: content/F10-topos-theory/10-classifying-toposes/exercises.md
source_hash: "61c2eb9a"
translator: agent
reviewed_by: ""
---

::: exercise exr:clto-graph {level=1}
Một đồ thị có hai loại $V$ và $E$ và hai ký hiệu hàm $s, t \colon E \to V$. Viết một lý thuyết hình học mà các mô hình trong $\mathsf{Set}$ là các đồ thị trong đó mỗi đỉnh là một đầu mút của một cạnh nào đó. Lý thuyết đó dùng mảnh nào của @fig:clto-fragments? Chỉ ra rằng tích của hai đồ thị như vậy, với $(G \times H)V = GV \times HV$ và $(G \times H)E = GE \times HE$, không nhất thiết là một đồ thị như vậy.
:::

::: exercise exr:clto-injective {level=1}
Các câu $\forall x \, \forall y \, (f(x) = f(y) \to x = y)$ và $\forall x \, \exists y \, (R(x, y) \wedge \forall z \, (R(x, z) \to z = y))$ không phải là các công thức hình học. Với mỗi câu, hãy cho các dãy suy diễn hình học có cùng các mô hình trong $\mathsf{Set}$.
:::

::: exercise exr:clto-empty-sort {level=1}
Cho $\mathbb{T}$ có một loại, không có ký hiệu nào, và có tiên đề $\top \vdash_{x} \bot$. Tìm $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E})$ với mỗi topos $\mathcal{E}$, và chỉ ra rằng $\mathsf{Set}$ phân loại $\mathbb{T}$. So sánh với tiên đề $\top \vdash_{()} \bot$.
:::

::: exercise exr:clto-sierpinski {level=1 source=butzjohnstone1997}
Cho $\mathbb{T}$ không có loại nào, có một chữ mệnh đề $p$ và không có tiên đề nào. Tìm site cú pháp của nó, và chỉ ra rằng $\mathsf{Set}[\mathbb{T}]$ là *topos Sierpiński* $\mathsf{Set}^{\to}$, có các vật là các ánh xạ $X_1 \to X_0$ giữa các tập và các mũi tên là các hình vuông giao hoán. Các điểm của nó là gì?
:::

::: exercise exr:clto-fields {level=2}
Lý thuyết các trường có các tiên đề của vành giao hoán, $0 = 1 \vdash_{()} \bot$ và $\top \vdash_{x} x = 0 \vee \exists y \, (x y = 1)$. Cho $X$ là một không gian.

1. Chỉ ra rằng một vành $R$ trong $\mathsf{Sh}(X)$ là một mô hình khi và chỉ khi nó có hai tính chất. Thứ nhất, $R(V) \ne 0$ với mỗi tập mở khác rỗng $V$. Thứ hai, với mỗi lát cắt $s \in R(V)$, tập $V$ được phủ bởi các tập mở $W \subseteq V$ mà trên đó $s$ là $0$ hoặc là một phần tử khả nghịch.
2. Cho $X$ liên thông và khác rỗng. Chỉ ra rằng $R(X)$ là một trường với mỗi mô hình $R$.
3. Chỉ ra rằng vành địa phương $\mathcal{C}_{\mathbb{R}}$ của @ex:clto-continuous-functions không phải là một mô hình.
:::

::: exercise exr:clto-groups {level=2}
Theo @thm:clto-algebraic, $[\mathsf{Grp}_{\mathrm{fp}}, \mathsf{Set}]$ phân loại các nhóm. Tìm vật con $[\![ x . x x = e ]\!]$ của nhóm generic $U$, và chỉ ra rằng nó là một hàm tử biểu diễn được. Chỉ ra rằng $\top \vdash_{x, y} x y = y x$ và $\top \vdash_{x} \bigvee_{n \ge 1} x^n = e$ không hằng đúng trong $U$.
:::

::: exercise exr:clto-orders {level=2}
Cho $\mathbb{T}_{\le}$ là lý thuyết các thứ tự tuyến tính của Mục 10.2. Cho $\mathbb{T}_{<}$ có một quan hệ $<$ và các tiên đề $x < x \vdash_{x} \bot$, $x < y \wedge y < z \vdash_{x, y, z} x < z$ và $\top \vdash_{x, y} x < y \vee x = y \vee y < x$.

1. Chỉ ra rằng trên mỗi tập, các mô hình của hai lý thuyết tương ứng một đối một với nhau.
2. Chỉ ra rằng $\mathbb{T}_{\le}$ và $\mathbb{T}_{<}$ không tương đương Morita.
3. Thêm vào $\mathbb{T}_{\le}$ một quan hệ $\#$ với $x \# x \vdash_{x} \bot$ và $\top \vdash_{x, y} x = y \vee x \# y$. Chỉ ra rằng lý thuyết mới tương đương Morita với $\mathbb{T}_{<}$.
:::

::: exercise exr:clto-torsion {level=2}
Cho $X$ là tập $\mathbb{N}$ với tôpô rời rạc, và cho $G$ là bó nhóm với $G(V) = \prod_{n \in V} \mathbb{Z}/(n + 1)$. Chỉ ra rằng $G$ là một mô hình của lý thuyết các nhóm xoắn, và rằng nhóm $G(X)$ có một phần tử có cấp vô hạn.
:::

::: exercise exr:clto-not-provable {level=2}
Thêm một chữ mệnh đề $q$ vào lý thuyết của @ex:clto-onto-reals, và thay mỗi tiên đề $\varphi \vdash \psi$ bằng $q \wedge \varphi \vdash \psi$. Chỉ ra rằng lý thuyết mới có các mô hình trong $\mathsf{Set}$, rằng $q \vdash \bot$ hằng đúng trong mỗi mô hình đó, và rằng lý thuyết không chứng minh được $q \vdash \bot$. Suy ra rằng topos phân loại của nó không có đủ điểm.
:::

::: exercise exr:clto-germs {level=2}
Cho $X$ là một không gian và $x \in X$. Dùng điểm $x$ của $\mathsf{Sh}(X)$ để chỉ ra rằng vành các mầm tại $x$ của các hàm thực liên tục là vành địa phương, và tìm các phần tử không khả nghịch của nó. Chỉ ra rằng vành $\mathcal{C}(\mathbb{R})$ các hàm liên tục trên đường thẳng không phải là vành địa phương.
:::

::: exercise exr:clto-lean-frame {level=2 lean=true}
Trong một khung $L$, mỗi chữ $p$ của một tập $P$ có một giá trị $w(p) \in L$, và mỗi công thức hình học của logic mệnh đề có một giá trị. Trong Lean với Mathlib, chứng minh rằng với mỗi công thức có một họ $(S_i)_{i \in I}$ các tập hữu hạn các chữ sao cho giá trị của công thức là $\bigvee_i \bigwedge_{p \in S_i} w(p)$, với mỗi khung và mỗi $w$. Đây là @lem:clto-normal-form khi không có loại.
:::

::: exercise exr:clto-pairs {level=3}
Cho $\mathbb{T}$ có một loại, một quan hệ một ngôi $U$ và không có tiên đề nào, nên một mô hình là một vật cùng với một vật con. Cho $\mathsf{Pair}$ là phạm trù có các vật là các cặp $([n], S)$ với $S \subseteq [n]$, và các mũi tên là các ánh xạ $f$ với $f(S) \subseteq S'$.

1. Chỉ ra rằng $[\mathsf{Pair}, \mathsf{Set}]$ phân loại $\mathbb{T}$, với mô hình generic $([n], S) \mapsto S \subseteq [n]$.
2. Chỉ ra rằng vật con generic không có phần bù, mặc dù trong mỗi mô hình trong $\mathsf{Set}$, vật con đó có phần bù.
:::

::: exercise exr:clto-compactness {level=3}
Cho $\mathbb{T}$ là một lý thuyết mạch lạc.

1. Chỉ ra rằng nếu mỗi tập con hữu hạn của $\mathbb{T}$ có một mô hình trong $\mathsf{Set}$, thì $\mathbb{T}$ có một mô hình trong $\mathsf{Set}$.
2. Cho $\mathbb{T}$ có một loại, và giả sử với mỗi $n$ nó có một mô hình trong $\mathsf{Set}$ có ít nhất $n$ phần tử. Chỉ ra rằng nó có một mô hình vô hạn trong $\mathsf{Set}$.
:::

::: exercise exr:clto-dlo {level=3}
Cho $\mathsf{O}$ là phạm trù có các vật là các thứ tự hữu hạn $[n] = \{1 < \dots < n\}$, $n \ge 0$, và các mũi tên là các ánh xạ tăng ngặt. Lý thuyết các thứ tự trù mật không có đầu mút có một quan hệ $<$, ba tiên đề của $\mathbb{T}_{<}$ trong @exr:clto-orders, và các tiên đề $\top \vdash_{()} \exists x \, \top$, $\top \vdash_{x} \exists y \, (y < x)$, $\top \vdash_{x} \exists y \, (x < y)$ và $x < y \vdash_{x, y} \exists z \, (x < z \wedge z < y)$.

1. Chỉ ra rằng $\mathsf{O}^{\mathrm{op}}$ thỏa mãn điều kiện hình vuông, nên nó có tôpô nguyên tử.
2. Chỉ ra rằng các điểm của $\mathsf{Sh}(\mathsf{O}^{\mathrm{op}}, J_{\mathrm{at}})$ là các mô hình của lý thuyết này trong $\mathsf{Set}$.
3. Chỉ ra rằng hai điểm bất kỳ có các mô hình đếm được thì đẳng cấu với nhau.
:::

::: exercise exr:clto-add-letter {level=4 source=breiner2014}
Cho $\mathbb{T}$ là một lý thuyết hình học trên $\Sigma$, và cho $\mathbb{T}[p]$ là lý thuyết có được từ $\mathbb{T}$ bằng cách thêm một chữ mệnh đề $p$ và không thêm tiên đề mới nào. Đặt $\mathcal{E} = \mathsf{Set}[\mathbb{T}]$, và cho $\mathcal{E}^{\to}$ là phạm trù các mũi tên $X_1 \to X_0$ của $\mathcal{E}$. Chứng minh rằng $\mathcal{E}^{\to}$ phân loại $\mathbb{T}[p]$, theo bốn bước.

1. Chỉ ra rằng $\mathsf{Mod}_{\mathbb{T}[p]}(\mathcal{F}) \simeq \mathsf{Mod}_{\mathbb{T}}(\mathcal{F}) \times \operatorname{Sub}_{\mathcal{F}}(1)$.
2. Cho $\mathsf{2}$ là tập sắp thứ tự bộ phận $\{0 < 1\}$ và $\mathcal{D} = \mathcal{C}_{\mathbb{T}} \times \mathsf{2}$. Một sàng $S$ trên $(c, k)$ phủ nếu các mũi tên $g$ với $(g, 1_k) \in S$ tạo thành một sàng thuộc $J_{\mathbb{T}}(c)$. Chỉ ra rằng đây là một tôpô $K$, và rằng $\mathsf{Sh}(\mathcal{D}, K) \simeq \mathcal{E}^{\to}$.
3. Chỉ ra rằng $\mathcal{D}$ có các giới hạn hữu hạn. Cho $A \colon \mathcal{D} \to \mathcal{F}$ là một hàm tử bảo toàn chúng, và cho $t$ là vật cuối của $\mathcal{C}_{\mathbb{T}}$. Chỉ ra rằng $A$ được cho bởi hàm tử $c \mapsto A(c, 1)$ và vật con $A(t, 0)$ của $1$.
4. Kết luận bằng @thm:gmor-continuous, và chỉ ra rằng $\mathcal{E}^{\to}$ là tích của $\mathcal{E}$ với topos Sierpiński: các cấu xạ hình học vào nó là các cặp cấu xạ hình học vào hai topos đó.
:::
