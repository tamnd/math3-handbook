---
title: "Phạm trù dẫn xuất"
source: content/A10-homological-algebra/12-derived-categories/02-dcat-definition.md
source_hash: "3c3f4187"
translator: agent
reviewed_by: ""
---

## Thương theo các phức acyclic

Cho $\mathcal{A}$ là một phạm trù abel, và cho $\mathcal{N}$ là phạm trù con đầy gồm các phức acyclic trong $\mathsf{K}(\mathcal{A})$. Nó đóng đối với các phép dịch chuyển và các đẳng cấu. Với một tam giác phân biệt, dãy khớp dài đối đồng điều cho thấy phức thứ ba là acyclic nếu hai phức kia là acyclic. Nó cũng đóng đối với các hạng tử trực tiếp. Vậy $\mathcal{N}$ là một phạm trù con dày. Các cấu xạ mà thương Verdier làm cho khả nghịch là những cấu xạ có nón acyclic, và đó chính là các tựa đẳng cấu (@cor:lexh-cone-qis).

::: definition def:dcat-derived-category (Phạm trù dẫn xuất)
**Phạm trù dẫn xuất** của $\mathcal{A}$ là thương Verdier
$$ \mathsf{D}(\mathcal{A}) = \mathsf{K}(\mathcal{A})/\mathcal{N} , \qquad Q\colon \mathsf{K}(\mathcal{A}) \to \mathsf{D}(\mathcal{A}) . $$ {#eq:dcat-quotient}
Các phạm trù con đầy $\mathsf{D}^+(\mathcal{A})$, $\mathsf{D}^-(\mathcal{A})$ và $\mathsf{D}^b(\mathcal{A})$ gồm các phức có đối đồng điều bị chặn dưới, bị chặn trên, và bị chặn. Với một vành $R$ ta viết $\mathsf{D}(R)$ cho $\mathsf{D}(\mathsf{Mod}_R)$, với các môđun trái.
:::

::: lean def:dcat-derived-category
:::

Một cặp $A \xleftarrow{s} W \xrightarrow{f} B$ với một tựa đẳng cấu $s$ là một **mái** từ $A$ đến $B$, và nó đại diện cho cấu xạ $Q(f)Q(s)^{-1}$. Để hợp thành hai mái, ta bổ sung phần ở giữa thành một hình vuông, như trong @fig:dcat-roof.

::: figure fig:dcat-roof {fig=a10-dcat-roof width=0.95}
Hợp thành của hai mái. Các mũi tên có màu là các tựa đẳng cấu. Hình vuông ở trên tồn tại vì các tựa đẳng cấu trong phạm trù đồng luân có một phép tính phân thức, và nó giao hoán sai khác một đồng luân.
:::

::: proposition prop:dcat-roofs (Các cấu xạ của phạm trù dẫn xuất)
1. Mọi cấu xạ $A \to B$ trong $\mathsf{D}(\mathcal{A})$ là một mái trái $A \leftarrow W \to B$, và cũng là một mái phải $A \to W' \leftarrow B$, trong đó các mũi tên chỉ ngược lại là các tựa đẳng cấu.
2. Với $f\colon A \to B$ trong $\mathsf{K}(\mathcal{A})$, các điều sau tương đương: $Q(f) = 0$; có một tựa đẳng cấu $s$ với $fs = 0$; có một tựa đẳng cấu $t$ với $tf = 0$; $f$ phân tích qua một phức acyclic.
3. Các hàm tử $H^i$ được định nghĩa trên $\mathsf{D}(\mathcal{A})$. Một cấu xạ là một đẳng cấu đúng khi mọi $H^i$ của nó là đẳng cấu, và $Q(X) = 0$ đúng khi $X$ là acyclic.
:::

::: proof
*Phần 1.* Nửa thứ nhất là @thm:tria-fractions. Với nửa thứ hai, dùng $\mathcal{A}^{\mathrm{op}}$. Ta có $\mathsf{K}(\mathcal{A})^{\mathrm{op}} \cong \mathsf{K}(\mathcal{A}^{\mathrm{op}})$, trong đó $X$ đi đến phức có $X^{-i}$ ở bậc $i$, và các phức acyclic tương ứng với các phức acyclic. Vậy các tựa đẳng cấu của $\mathsf{K}(\mathcal{A})$ cũng thỏa mãn các điều kiện của @def:tria-calculus với mọi mũi tên đảo chiều. Cả hai cách dựng đều cho địa phương hóa tại cùng các cấu xạ.

*Phần 2.* Ba điều đầu tương đương theo @thm:tria-fractions, áp dụng cho $\mathcal{A}$ và cho $\mathcal{A}^{\mathrm{op}}$. Nếu $fs = 0$, đặt $s$ vào một tam giác phân biệt $W \xrightarrow{s} A \to N \to W[1]$. Khi đó $N$ là acyclic, và $f$ phân tích qua $N$ theo @prop:tria-long-exact. Nếu $f$ phân tích qua một phức acyclic $N$, thì $Q(f)$ phân tích qua $Q(N) = 0$.

*Phần 3.* $H^i$ gửi các tựa đẳng cấu đến các đẳng cấu, nên nó phân tích qua $Q$. Nếu mọi $H^i(Q(f)Q(s)^{-1})$ là đẳng cấu, thì mọi $H^i(f)$ cũng vậy, nên $Q(f)$ là một đẳng cấu. Khẳng định cuối là @prop:tria-verdier-kernel cho phạm trù con dày $\mathcal{N}$.
:::

::: lean prop:dcat-roofs
:::

Phần 3 cần một cấu xạ. Hai phức có đối đồng điều đẳng cấu không nhất thiết đẳng cấu, vì có thể không có cấu xạ nào cảm sinh các đẳng cấu đó.

## Các tam giác

::: theorem thm:dcat-triangulated (Phạm trù dẫn xuất là phạm trù tam giác)
$\mathsf{D}(\mathcal{A})$ là một phạm trù tam giác, và $Q$ là một hàm tử tam giác. Cho $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ là một dãy khớp ngắn các phức, và cho $\varphi\colon \operatorname{cone}(f) \to C$ và $\pi\colon \operatorname{cone}(f) \to A[1]$ là các cấu xạ $(a, b) \mapsto gb$ và $(a, b) \mapsto a$. Khi đó
$$ A \xrightarrow{f} B \xrightarrow{g} C \xrightarrow{h} A[1], \qquad h = Q(\pi)Q(\varphi)^{-1} , $$ {#eq:dcat-triangle}
là một tam giác phân biệt, tự nhiên theo dãy. Trên đối đồng điều, $H^i(h) = -\delta$.
:::

::: proof
Câu thứ nhất là @thm:tria-verdier-quotient, với phạm trù tam giác $\mathsf{K}(\mathcal{A})$ của @thm:tria-homotopy-category.

Tam giác $A \xrightarrow{f} B \xrightarrow{\iota} \operatorname{cone}(f) \xrightarrow{\pi} A[1]$ là phân biệt trong $\mathsf{K}(\mathcal{A})$, nên ảnh của nó là phân biệt. Theo @prop:lexh-ses-cone, $\varphi$ là một tựa đẳng cấu, và $\varphi\iota = g$. Vậy $(1, 1, Q(\varphi))$ là một đẳng cấu từ ảnh này đến @eq:dcat-triangle. Một cấu xạ của các dãy khớp ngắn cho một cấu xạ của các nón giao hoán với $\varphi$ và $\pi$, nên $h$ là tự nhiên. Theo @eq:lexh-sign, $H^i(h) = H^i(\pi)H^i(\varphi)^{-1} = -\delta$.
:::

::: lean thm:dcat-triangulated
:::

Trong $\mathsf{K}(\mathcal{A})$ một dãy khớp ngắn cho một tam giác nếu nó chẻ ra theo từng bậc, nhưng nói chung thì không. Bây giờ mọi dãy khớp ngắn đều cho một tam giác. Với một phức $X$, @prop:chcx-truncation cho *tam giác cắt cụt*
$$ \tau^{\le n}X \to X \to \tau^{\ge n+1}X \to (\tau^{\le n}X)[1] . $$ {#eq:dcat-truncation}
Các phép cắt cụt gửi các tựa đẳng cấu đến các tựa đẳng cấu, nên chúng là các hàm tử trên $\mathsf{D}(\mathcal{A})$, và @eq:dcat-truncation là tự nhiên. Đặc biệt, mỗi vật của $\mathsf{D}^+(\mathcal{A})$ đẳng cấu với một phức bị chặn dưới, cụ thể là với $\tau^{\ge n}X$ khi $n$ đủ nhỏ. Điều tương tự đúng với $\mathsf{D}^-(\mathcal{A})$ và $\mathsf{D}^b(\mathcal{A})$.

Với các môđun ta còn cần các tổng vô hạn.

::: lemma lem:dcat-coproducts (Tổng trực tiếp) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Tổng trực tiếp của một họ các phức $R$-môđun là đối tích trong $\mathsf{D}(R)$, và tích của các phức là tích ở đó.
:::

::: proof
Cho $X = \bigoplus X_j$ với các phép nhúng $u_j$, và cho $f_j\colon X_j \to Y$ là các mái $X_j \xleftarrow{s_j} W_j \xrightarrow{g_j} Y$. Tổng trực tiếp của các môđun là khớp, nên $\bigoplus s_j$ là một tựa đẳng cấu. Mái $X \leftarrow \bigoplus W_j \to Y$ hạn chế thành $f_j$ với mọi $j$. Bây giờ cho $f\colon X \to Y$ thỏa mãn $fu_j = 0$ với mọi $j$. Viết nó thành một mái phải $X \xrightarrow{g} Y' \leftarrow Y$. Khi đó $Q(gu_j) = 0$, và có các tựa đẳng cấu $t_j\colon V_j \to X_j$ với $gu_jt_j = 0$. Vậy $g \circ \bigoplus t_j = 0$, và $Q(g) = 0$. Chứng minh cho tích cũng như vậy với mọi mũi tên đảo chiều, vì tích của các môđun là khớp.
:::

## Các cấu xạ có lập thành một tập hợp không?

Các mái từ $A$ đến $B$ dùng mọi tựa đẳng cấu $W \to A$, và chúng không lập thành một tập hợp. Vậy trong cách dựng này không có gì nói rằng các cấu xạ $A \to B$ của $\mathsf{D}(\mathcal{A})$ lập thành một tập hợp. Với một $\mathcal{A}$ tổng quát ta giả thiết điều đó, như trong @def:tria-calculus. Trong các trường hợp của cuốn sách này thì điều đó đúng. Hai mục tiếp theo chỉ ra rằng $\operatorname{Hom}(A, B)$ là một tập hợp nếu $B$ nằm trong $\mathsf{D}^+(\mathcal{A})$ và $\mathcal{A}$ có đủ vật nội xạ. @sec:dcat-unbounded cho điều tương tự với mọi phức môđun. Công cụ luôn là mệnh đề sau.

::: proposition prop:dcat-hom (Khi không cần mái)
Cho $P$ là một phức với $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, N) = 0$ với mọi phức acyclic $N$. Khi đó với mọi phức $X$, ánh xạ
$$ Q\colon \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, X) \to \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(P, X) $$ {#eq:dcat-hom}
là song ánh. Tương tự, nếu $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(N, I) = 0$ với mọi phức acyclic $N$, thì $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(X, I) \to \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(X, I)$ là song ánh.
:::

::: proof
Cho $s\colon W \to P$ là một tựa đẳng cấu với nón $N$. Ánh xạ $P \to N$ bằng $0$, nên $1_P$ nâng được thành một $u\colon P \to W$ với $su = 1$ trong $\mathsf{K}(\mathcal{A})$ (@prop:tria-long-exact). Khi đó một mái $(s, f)$ từ $P$ đến $X$ là $Q(f)Q(s)^{-1} = Q(f)Q(u) = Q(fu)$, nên $Q$ là toàn ánh. Nếu $Q(f) = 0$, thì $fs = 0$ với một $s$ như vậy, và $f = fsu = 0$. Khẳng định thứ hai là khẳng định thứ nhất cho $\mathcal{A}^{\mathrm{op}}$.
:::

::: lean prop:dcat-hom
:::

::: check chk:dcat-definition
1. Cho $f\colon A \to B$ là một đơn cấu của các phức. Vật nào là vật thứ ba trong tam giác trên $Q(f)$?
2. Khi nào cấu xạ thứ ba trong tam giác cắt cụt của $X$ bằng $0$ trên đối đồng điều?
3. Cho $\mathcal{A}$ là phạm trù các không gian vectơ trên một trường. Chỉ ra rằng $\mathsf{K}(\mathcal{A}) \to \mathsf{D}(\mathcal{A})$ là một tương đương.
:::
