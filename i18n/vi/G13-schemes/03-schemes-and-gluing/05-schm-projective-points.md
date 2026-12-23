---
title: "Các ánh xạ đến không gian xạ ảnh"
source: content/G13-schemes/03-schemes-and-gluing/05-schm-projective-points.md
source_hash: "e155f0b8"
translator: agent
reviewed_by: ""
---

## Các vectơ unimodular

Một điểm của $\mathbb{P}^n$ trên một trường là một vectơ khác không, sai khác một nhân tử. Trên một vành, điều kiện “khác không” là quá yếu. Vectơ $(2, 0)$ trên $\mathbb{Z}$ khác không, nhưng trên $\mathbb{F}_2$ nó trở thành $0$ và không chỉ ra điểm nào ở đó. Điều kiện đúng đòi hỏi một vectơ khác không tại mọi iđêan nguyên tố.

Một vectơ $a = (a_0, \dots, a_n) \in B^{n+1}$ trên một vành $B$ là *unimodular* nếu iđêan $(a_0, \dots, a_n)$ là $B$. Một cách tương đương, với mỗi iđêan nguyên tố $\mathfrak{p}$ của $B$, có một $a_i$ nào đó không nằm trong $\mathfrak{p}$. Vậy $a$ là unimodular khi và chỉ khi $\operatorname{Spec} B = D(a_0) \cup \dots \cup D(a_n)$.

::: lemma lem:schm-vector-map (Cấu xạ của một vectơ unimodular) {lean="none: phát biểu dùng không gian xạ ảnh trên một vành như một lược đồ, mà Mathlib không có"}
Cho $B$ là một vành.

1. Với một vectơ unimodular $a \in B^{n+1}$, có đúng một cấu xạ $[a] : \operatorname{Spec} B \to \mathbb{P}^n_{\mathbb{Z}}$ gửi $D(a_i)$ vào $U_i$ bằng đồng cấu $x_j/x_i \mapsto a_j/a_i$, với mọi $i$. Nghịch ảnh của $U_i$ là $D(a_i)$.
2. Ta có $[a] = [b]$ khi và chỉ khi $b = va$ với một phần tử khả nghịch $v \in B^\times$.
3. Một cấu xạ $h : \operatorname{Spec} B \to \mathbb{P}^n_{\mathbb{Z}}$ có ảnh nằm trong một $U_i$ nào đó thì có dạng $[a]$ với $a_i = 1$.
:::

::: proof
1. Công thức cho một cấu xạ $h_i : D(a_i) \to U_i$, vì vành của $U_i$ là một vành đa thức theo các $x_j/x_i$ với $j \ne i$. Trên $D(a_i) \cap D(a_j) = D(a_ia_j)$, hàm $x_j/x_i$ được gửi đến phần tử khả nghịch $a_j/a_i$. Vậy $h_i$ gửi tập này vào $U_{ij}$, và ở đó $h_i$ và $h_j$ được cho bởi cùng một đồng cấu $x_l/x_m \mapsto a_l/a_m$. Theo @prop:lrs-glue-morphisms, các $h_i$ dán thành một cấu xạ. Một điểm của $D(a_j)$ được gửi vào $U_{ji} = D(x_i/x_j)$ khi và chỉ khi $a_i/a_j$ khác $0$ tại điểm đó. Vậy nghịch ảnh của $U_i$ là $D(a_i)$.
2. Nếu $b = va$ thì $D(b_i) = D(a_i)$ và $b_j/b_i = a_j/a_i$, nên $[b] = [a]$. Ngược lại, cho $[a] = [b]$. Các nghịch ảnh của $U_i$ bằng nhau, nên $D(a_i) = D(b_i)$, và $v_i = b_i/a_i$ là một phần tử khả nghịch trên tập này. Trên $D(a_i) \cap D(a_j)$ ta có $a_j/a_i = b_j/b_i$, nên $v_i = v_j$. Các $D(a_i)$ phủ $\operatorname{Spec} B$, nên các $v_i$ dán thành một phần tử khả nghịch $v \in B^\times$. Với mỗi $j$, phương trình $b_j = va_j$ đúng trên mỗi $D(a_i)$, vì ở đó $b_j = (a_j/a_i)b_i = a_jv_i$. Vậy nó đúng trong $B$.
3. Cấu xạ đến $U_i$ là một đồng cấu vành. Gọi $a_j$ là ảnh của $x_j/x_i$, với $a_i = 1$.
:::

## Các điểm với giá trị trong một vành địa phương

::: theorem thm:schm-local-points (Các điểm của không gian xạ ảnh trên một vành địa phương) {lean="none: phát biểu dùng không gian xạ ảnh trên một vành như một lược đồ, mà Mathlib không có"}
Cho $R$ là một vành địa phương. Ánh xạ $a \mapsto [a]$ cảm sinh một song ánh
$$ \{ \text{các vectơ unimodular trong } R^{n+1} \} / R^\times \ \longrightarrow \ \mathbb{P}^n_{\mathbb{Z}}(R) , $$ {#eq:schm-local-points}
và một vectơ là unimodular khi và chỉ khi ít nhất một thành phần của nó khả nghịch. Cho $B = R_1 \times \dots \times R_m$ là một tích hữu hạn của các vành địa phương. Khi đó ánh xạ từ các vectơ unimodular trong $B^{n+1}$, sai khác các phần tử khả nghịch, đến $\mathbb{P}^n_{\mathbb{Z}}(B)$ cũng là một song ánh, và
$$ \mathbb{P}^n_{\mathbb{Z}}(B) = \mathbb{P}^n_{\mathbb{Z}}(R_1) \times \dots \times \mathbb{P}^n_{\mathbb{Z}}(R_m) . $$ {#eq:schm-product-points}
:::

::: proof
Ánh xạ được xác định tốt và là đơn ánh theo phần 2 của @lem:schm-vector-map. Để thấy nó là toàn ánh, cho $h : \operatorname{Spec} R \to \mathbb{P}^n_{\mathbb{Z}}$ là một cấu xạ. Điểm đóng của $\operatorname{Spec} R$ được gửi vào một $U_i$ nào đó. Theo @eq:schm-local-in-affine, toàn bộ $\operatorname{Spec} R$ được gửi vào $U_i$, và $h = [a]$ theo phần 3 của bổ đề. Nếu không có $a_i$ nào khả nghịch thì mọi $a_i$ nằm trong iđêan tối đại, và $a$ không phải là unimodular. Nếu $a_i$ khả nghịch thì $a$ là unimodular.

Đối với tích, $\operatorname{Spec} B$ là hợp rời của các tập mở $\operatorname{Spec} R_i$ (@exr:aff-product, phần 1). Vậy một cấu xạ trên $\operatorname{Spec} B$ là một họ các cấu xạ trên các $\operatorname{Spec} R_i$, và đây là @eq:schm-product-points. Một vectơ trên $B$ là một họ các vectơ trên các $R_i$. Nó là unimodular khi và chỉ khi tất cả các vectơ đó là unimodular. Nó là tích của một vectơ khác với một phần tử khả nghịch khi và chỉ khi điều này đúng với mỗi $i$.
:::

Trên một vành $B$ tổng quát, ánh xạ vẫn là đơn ánh, nhưng nó có thể không phải là toàn ánh. Một cấu xạ $h : \operatorname{Spec} B \to \mathbb{P}^n_{\mathbb{Z}}$ cho một phủ gồm các tập mở $V_i = h^{-1}(U_i)$ và một vectơ $a^{(i)}$ trên mỗi tập đó. Trên $V_i \cap V_j$, hai trong số các vectơ này sai khác nhau một phần tử khả nghịch $v_{ij}$. Để được một vectơ trên cả $\operatorname{Spec} B$, ta cần các phần tử khả nghịch $v_i$ trên $V_i$ với $v_{ij} = v_j/v_i$, và có thể không có họ nào như vậy. Trong @exr:schm-class-group bạn tìm một cấu xạ như vậy với $B = \mathbb{Z}[\sqrt{-5}]$. Lý do là một iđêan không phải là iđêan chính. Chương 9 mô tả mọi cấu xạ đến $\mathbb{P}^n$ bằng các phân thớ đường.

::: example ex:schm-integer-points (Các điểm nguyên và các điểm hữu tỉ)
Một cấu xạ $h : \operatorname{Spec}\mathbb{Z} \to \mathbb{P}^n_{\mathbb{Z}}$ cho một điểm của $\mathbb{P}^n_{\mathbb{Z}}(\mathbb{Q})$ bằng phép hợp thành với $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$. Ta chứng tỏ rằng
$$ \mathbb{P}^n_{\mathbb{Z}}(\mathbb{Z}) \to \mathbb{P}^n_{\mathbb{Z}}(\mathbb{Q}) $$
là một song ánh. Một điểm ở bên phải là một vectơ hữu tỉ khác không, sai khác một nhân tử. Ta nhân nó với một mẫu số chung và chia cho ước chung lớn nhất. Điều này cho một vectơ $a$ gồm các số nguyên có ước chung lớn nhất bằng $1$, duy nhất sai khác một dấu. Nó là unimodular trên $\mathbb{Z}$, nên $[a]$ là một nghịch ảnh.

Cho $h$ và $h'$ là hai cấu xạ có cùng điểm hữu tỉ, và cho $p$ là một số nguyên tố. Trên vành địa phương $\mathbb{Z}_{(p)}$, chúng là $[b]$ và $[b']$ với $b' = vb$ và $v \in \mathbb{Q}^\times$. Mỗi vectơ trong hai vectơ này đều có một thành phần khả nghịch trong $\mathbb{Z}_{(p)}$, nên $v$ và $v^{-1}$ nằm trong $\mathbb{Z}_{(p)}$. Vậy $h$ và $h'$ trùng nhau trên $\operatorname{Spec}\mathbb{Z}_{(p)}$. Nói riêng, chúng gửi $(p)$ đến cùng một điểm, nằm trong một mảnh $U_i$. Trên một tập mở cơ bản $D(f)$ đủ nhỏ quanh $(p)$, cả hai là các đồng cấu từ vành của $U_i$ đến $\mathbb{Z}_f \subseteq \mathbb{Q}$. Chúng trùng nhau trong $\mathbb{Q}$, nên chúng bằng nhau. Theo @prop:lrs-glue-morphisms ta có $h = h'$.
:::

Vậy mỗi điểm hữu tỉ của $\mathbb{P}^n$ là một đường đi trên toàn bộ $\operatorname{Spec}\mathbb{Z}$, như trong @fig:schm-opening. Điều này sai đối với đường thẳng afin: số $3/5$ thuộc $\mathbb{A}^1_{\mathbb{Z}}(\mathbb{Q})$ mà không thuộc $\mathbb{A}^1_{\mathbb{Z}}(\mathbb{Z})$. Chương 6 gọi tính chất này của $\mathbb{P}^n$ là *riêng*.

## Đếm trên các vành hữu hạn

::: proposition prop:schm-counts (Các điểm trên một vành hữu hạn) {lean="none: phát biểu dùng không gian xạ ảnh trên một vành như một lược đồ, mà Mathlib không có"}
Với một số nguyên tố $p$ và $e \ge 1$,
$$ |\mathbb{P}^n_{\mathbb{Z}}(\mathbb{Z}/p^e)| = p^{(e-1)n} (1 + p + \dots + p^n) . $$ {#eq:schm-count}
Với $m \ge 1$, số $|\mathbb{P}^n_{\mathbb{Z}}(\mathbb{Z}/m)|$ là tích của các số này trên các lũy thừa nguyên tố trong phân tích của $m$.
:::

::: proof
Vành $\mathbb{Z}/p^e$ là vành địa phương với iđêan tối đại $(p)$, và iđêan này có $p^{e-1}$ phần tử. Một vectơ không phải là unimodular khi và chỉ khi mọi thành phần của nó nằm trong $(p)$. Vậy có $p^{e(n+1)} - p^{(e-1)(n+1)} = p^{(e-1)(n+1)}(p^{n+1} - 1)$ vectơ unimodular. Một phần tử khả nghịch $v$ với $va = a$ là $1$, vì một thành phần nào đó của $a$ khả nghịch. Vậy mỗi lớp có số phần tử bằng số các phần tử khả nghịch, tức là $p^{e-1}(p - 1)$. Thương là @eq:schm-count. Phát biểu cuối suy ra từ định lý phần dư Trung Hoa (@thm:rcrt-crt) và @eq:schm-product-points. Với $m = 1$ tích là rỗng, và lược đồ rỗng có một cấu xạ đến $\mathbb{P}^n_{\mathbb{Z}}$.
:::

::: example ex:schm-counts (Sáu, mười hai, hai mươi tư và chín mươi mốt điểm)
1. Đường thẳng $\mathbb{P}^1$ có $2 \cdot 3 = 6$ điểm trên $\mathbb{Z}/4$. Đó là $(1 : 0)$, $(1 : 1)$, $(1 : 2)$, $(1 : 3)$, $(0 : 1)$ và $(2 : 1)$. Mỗi điểm trong ba điểm trên $\mathbb{F}_2$ là thu gọn của hai điểm trong số đó.
2. Trên $\mathbb{Z}/6$ nó có $3 \cdot 4 = 12$ điểm (@fig:schm-unimodular). Vectơ $(2 : 3)$ là một trong số đó, và không thành phần nào của nó khả nghịch. Vậy trên một vành không phải là vành địa phương, một điểm không nhất thiết nằm trọn trong một mảnh $U_i$.
3. Trên $\mathbb{Z}/12$ nó có $6 \cdot 4 = 24$ điểm.
4. Mặt phẳng $\mathbb{P}^2$ có $7 \cdot 13 = 91$ điểm trên $\mathbb{Z}/6$.
:::

::: figure fig:schm-unimodular {fig=g13-schm-unimodular width=0.95}
Cả 12 điểm của $\mathbb{P}^1$ trên $\mathbb{Z}/6$, xếp thành một lưới theo 3 điểm trên $\mathbb{F}_2$ và 4 điểm trên $\mathbb{F}_3$. Mỗi ô cho thấy một vectơ unimodular. Các ô được đánh dấu là các điểm mà không thành phần nào của vectơ khả nghịch.
:::

::: check chk:schm-projective-points
1. Liệt kê các điểm của $\mathbb{P}^1$ trên $\mathbb{Z}/6$ thu gọn thành $(0 : 1)$ trên $\mathbb{F}_2$.
2. Trong số các vectơ $(6, 10, 15)$, $(2, 4)$ và $(0, -1)$ trên $\mathbb{Z}$, những vectơ nào là unimodular?
3. Cho $K$ là một trường và $a \in K^2$ là một vectơ khác không. Với $K = \mathbb{Q}$ và $a = (5, 3)$, điểm nào của lược đồ $\mathbb{P}^1_{\mathbb{Z}}$ là ảnh của $[a]$? Nó có phải là một điểm đóng không?
4. Mặt phẳng $\mathbb{P}^2$ có bao nhiêu điểm trên $\mathbb{Z}/4$, và bao nhiêu điểm trong số đó thu gọn thành một điểm cho trước trên $\mathbb{F}_2$?
:::
