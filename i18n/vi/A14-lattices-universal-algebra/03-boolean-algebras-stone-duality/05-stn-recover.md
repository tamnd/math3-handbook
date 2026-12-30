---
title: "Dựng lại không gian"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/05-stn-recover.md
source_hash: "b61a7f2e"
translator: agent
reviewed_by: ""
---

@thm:stn-stone-space đi từ một đại số tới một không gian rồi quay lại. Mục này đi từ một không gian tới một đại số rồi quay lại. Với một điểm $x$ của một không gian $X$, đặt
$$ \varepsilon(x) = \{ K \in \operatorname{Clop} X : x \in K \} . $$ {#eq:stn-epsilon}

::: theorem thm:stn-recover (Dựng lại một không gian Boole) {lean="none: Mathlib has TopologicalSpace.Clopens and Profinite at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch03Stone.lean"}
Cho $X$ là một không gian Boole. Với mỗi $x \in X$, tập $\varepsilon(x)$ là một siêu lọc của $\operatorname{Clop} X$, và $\varepsilon$ là một phép đồng phôi từ $X$ lên $S(\operatorname{Clop} X)$. Với mỗi tập vừa mở vừa đóng $K$ của $X$, ảnh $\varepsilon(K)$ là tập cơ sở $\widehat{K}$.
:::

::: proof
Nếu $X = \varnothing$ thì cả hai không gian đều rỗng. Cho $X \ne \varnothing$; khi đó $\varnothing \ne X$ trong $\operatorname{Clop} X$. Tập $\varepsilon(x)$ chứa $X$, nó đóng đối với phép giao và đối với việc chuyển sang các tập vừa mở vừa đóng lớn hơn, và nó không chứa $\varnothing$. Với mỗi tập vừa mở vừa đóng $K$, chỉ có đúng một trong hai tập $K$ và $X \setminus K$ chứa $x$. Vậy $\varepsilon(x)$ là một siêu lọc theo @prop:stn-prime-ultrafilter.

Với một tập vừa mở vừa đóng $K$,
$$ \varepsilon^{-1}(\widehat{K}) = \{ x \in X : K \in \varepsilon(x) \} = K . $$
Vậy nghịch ảnh của mỗi tập mở cơ sở là mở, và $\varepsilon$ liên tục.

*Đơn ánh.* Cho $x \ne y$. Vì $X$ là một không gian Hausdorff, có một tập mở $O$ chứa $x$ và không chứa $y$. Vì $X$ không chiều, có một tập vừa mở vừa đóng $K$ thỏa mãn $x \in K \subseteq O$. Khi đó $K \in \varepsilon(x)$ và $K \notin \varepsilon(y)$.

*Toàn ánh.* Cho $U$ là một siêu lọc của $\operatorname{Clop} X$. Các thành viên của nó là các tập đóng, và giao của hữu hạn thành viên là một thành viên, nên giao đó khác rỗng. Vì $X$ compact, có một điểm $x$ nằm trong mọi thành viên của $U$ (@thm:tcpt-fip). Khi đó $U \subseteq \varepsilon(x)$. Cả hai đều là siêu lọc, nên $U = \varepsilon(x)$.

Vậy $\varepsilon$ là một song ánh liên tục từ không gian compact $X$ lên $S(\operatorname{Clop} X)$, một không gian Hausdorff theo @thm:stn-stone-space. Theo @thm:tcpt-homeomorphism, nó là một phép đồng phôi. Vì $\varepsilon$ là một song ánh, $\varepsilon(K) = \widehat{K}$ suy ra từ $\varepsilon^{-1}(\widehat{K}) = K$.
:::

Chứng minh đã dùng từng phần của định nghĩa không gian Boole. Tính đơn ánh dùng tính chất Hausdorff và cơ sở gồm các tập vừa mở vừa đóng. Tính compact cho cả tính toàn ánh lẫn phép đồng phôi. Không có tính compact thì ánh xạ có thể không là toàn ánh. Với không gian rời rạc $\mathbb{N}$, ta có $\operatorname{Clop} \mathbb{N} = \mathcal{P}(\mathbb{N})$, và $\varepsilon$ là phép nhúng $\mathbb{N}$ vào $\beta \mathbb{N}$ của @ex:stn-beta-n, mà ảnh của nó không đóng.

Hai định lý cùng nói điều sau. Sai khác một phép đồng phôi, các không gian Boole chính là các không gian Stone. Sai khác một phép đẳng cấu, các đại số Boole chính là các đại số $\operatorname{Clop} X$ của các không gian Boole. Ví dụ, tập Cantor đồng phôi với không gian Stone của đại số đếm được $\operatorname{Clop} C$ của @ex:stn-cantor-clopen. Mục tiếp theo chỉ ra rằng các ánh xạ cũng tương ứng với nhau. Khi đó một phép đẳng cấu $\operatorname{Clop} X \cong \operatorname{Clop} Y$ cho một phép đồng phôi $X \cong Y$.

::: check chk:stn-recover

1. Cho $X = \{p, q\}$ là không gian rời rạc. Liệt kê $\operatorname{Clop} X$, và cho biết $\varepsilon(p)$ và $\varepsilon(q)$.
2. Cho $X = \mathbb{N}^*$. Siêu lọc nào của $\operatorname{Clop} \mathbb{N}^*$ là $\varepsilon(\infty)$?
:::
