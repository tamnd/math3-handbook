---
title: "Tính đầy đủ"
source: content/G7-algebraic-varieties/12-spaces-with-functions/05-vspc-complete.md
source_hash: "00a151d4"
translator: agent
reviewed_by: ""
---

## Đa tạp đầy đủ

Định nghĩa của Chương 3 chỉ cần đến các tích, nên nó dùng được cho mọi đa tạp. Một đa tạp $X$ là *đầy đủ* nếu với mọi đa tạp $Y$ phép chiếu $X \times Y \to Y$ gửi các tập đóng thành các tập đóng. Chỉ cần thử với các đa tạp afin $Y$: một tập con của $Y$ là đóng nếu giao của nó với mỗi tập của một phủ mở afin là đóng trong tập đó. Vậy với $X$ tựa xạ ảnh đây là định nghĩa cũ, và các đa tạp xạ ảnh là đầy đủ (@thm:mrat-complete).

::: proposition prop:vspc-complete (Ảnh của các đa tạp đầy đủ) {lean="none: Mathlib has no complete varieties as spaces with functions, so their closed subsets and images have no statement there"}
Cho $X$ là một đa tạp đầy đủ.

1. Mọi tập con đóng của $X$ là đầy đủ.
2. Nếu $\varphi : X \to Y$ là một cấu xạ vào một đa tạp $Y$ thì $\varphi(X)$ là đóng trong $Y$, và $\varphi(X)$ là đầy đủ.
3. Nếu $X$ bất khả quy thì mọi hàm chính quy trên $X$ là hằng.
:::

::: proof
1. Nếu $Z$ là đóng trong $X$ thì một tập con đóng của $Z \times Y$ là đóng trong $X \times Y$.
2. Tập $\varphi(X)$ là ảnh của đồ thị của $\varphi$ dưới phép chiếu $X \times Y \to Y$. Đồ thị là đóng theo @prop:vspc-separated, nên ảnh của nó là đóng. Cho $T$ là một đa tạp và $C \subseteq \varphi(X) \times T$ là đóng. Nghịch ảnh của $C$ trong $X \times T$ là đóng, và nó có cùng ảnh trong $T$ như $C$. Vậy ảnh này là đóng.
3. Một hàm chính quy là một cấu xạ $X \to \mathbb{A}^1 \subseteq \mathbb{P}^1$. Theo phần 2 ảnh của nó là đóng trong $\mathbb{P}^1$. Ảnh này bất khả quy và không chứa $\infty$, nên nó là một điểm.
:::

## Các đa tạp cách các đa tạp xạ ảnh bao xa?

Heisuke Hironaka đã tìm ra các đa tạp trơn đầy đủ có số chiều $3$ mà không phải là xạ ảnh, và @exr:vspc-hironaka xây dựng một đa tạp như thế bằng phép dán. Nhưng hai định lý mà ta không chứng minh nói rằng sự khác biệt không lớn.

*Bổ đề Chow* [@hartshorne1977, Exercise II.4.10]. Cho $X$ là một đa tạp đầy đủ bất khả quy. Có một đa tạp xạ ảnh bất khả quy $X'$ và một cấu xạ toàn ánh $X' \to X$, sao cho cấu xạ này là một đẳng cấu trên một tập con mở khác rỗng của $X$.

*Định lý Nagata* [@nagata1962b]. Mọi đa tạp đều đẳng cấu với một tập con mở của một đa tạp đầy đủ.

Với các đường cong trơn thì không có khác biệt nào cả.

::: proposition prop:vspc-curves (Các đường cong trơn đầy đủ là xạ ảnh) {lean="none: Mathlib has no complete varieties as spaces with functions and no smooth projective curves as such varieties, so this statement is not there"}
Cho $C$ là một đa tạp trơn bất khả quy đầy đủ có số chiều $1$. Khi đó $C$ đẳng cấu với một đường cong xạ ảnh trơn.
:::

::: proof
Đặt $K = k(C)$. Đây là một trường hữu hạn sinh có bậc siêu việt $1$ trên $k$. Theo @thm:cdiv-model có một đường cong xạ ảnh trơn $C'$ với $k(C') \cong K$. Ta coi đẳng cấu này là một đẳng thức.

*Một cấu xạ $\varphi : C \to C'$.* Cho $U_1, \dots, U_r$ là các tập mở afin khác rỗng phủ $C$. Mỗi $U_i$ là bất khả quy, trơn và có số chiều $1$, và $k(U_i) = K = k(C')$. Theo @thm:mrat-function-fields, đẳng thức giữa các trường ứng với một ánh xạ song hữu tỉ $U_i \dashrightarrow C'$, và theo @prop:cdiv-extend ánh xạ này là một cấu xạ $\varphi_i : U_i \to C'$. Trên $U_i \cap U_j$ các cấu xạ $\varphi_i$ và $\varphi_j$ ứng với cùng một đồng cấu trường, nên chúng trùng nhau trên một tập mở khác rỗng. Vì $C'$ là tách, chúng trùng nhau trên $U_i \cap U_j$. Gộp lại, chúng cho một cấu xạ $\varphi : C \to C'$. Ảnh của nó là trù mật, và là đóng theo @prop:vspc-complete, nên $\varphi$ là toàn ánh.

*Các vành địa phương.* Cho $p \in C$ và $q = \varphi(p)$. Khi đó $\mathcal{O}_{C',q} \subseteq \mathcal{O}_{C,p} \subsetneq K$. Vành $\mathcal{O}_{C',q}$ là một vành định giá rời rạc của $K$. Bước cuối trong chứng minh của @prop:cdiv-points cho thấy không có vành nào nằm ngặt giữa một vành định giá rời rạc và trường của nó. Vậy $\mathcal{O}_{C,p} = \mathcal{O}_{C',q}$.

*Một ánh xạ ngược địa phương.* Cho $U$ là một lân cận mở afin của $p$, và cho $a_1, \dots, a_n$ sinh ra vành $k[U]$. Các hàm này nằm trong $\mathcal{O}_{C,p} = \mathcal{O}_{C',q}$, nên chúng chính quy trên một lân cận mở $W$ của $q$. Chúng thỏa mãn các phương trình của $U$, vì điều này có thể được thử trong $K$. Vậy chúng xác định một cấu xạ $\beta : W \to U \subseteq C$. Một phần tử của $k[U]$ triệt tiêu tại $\beta(q)$ khi và chỉ khi nó thuộc iđêan tối đại của $\mathcal{O}_{C',q} = \mathcal{O}_{C,p}$, và điều này nghĩa là nó triệt tiêu tại $p$. Do đó $\beta(q) = p$. Các cấu xạ $\varphi \circ \beta$ và $\mathrm{id}_W$ ứng với ánh xạ đồng nhất của $K$, nên chúng trùng nhau trên một tập mở khác rỗng, và khi đó trùng nhau trên $W$.

*Kết thúc.* Giả sử $\varphi(p) = \varphi(p') = q$, và cho $\beta$ và $\beta'$ là các ánh xạ ngược địa phương với $\beta(q) = p$ và $\beta'(q) = p'$. Gần $q$ cả hai ứng với ánh xạ đồng nhất của $K$, nên chúng trùng nhau trên một tập mở khác rỗng. Vì $C$ là tách, chúng trùng nhau gần $q$, và $p = \beta(q) = \beta'(q) = p'$. Vậy $\varphi$ là song ánh. Ánh xạ ngược của nó là $\beta$ gần mỗi điểm $q$, và $\beta$ là một cấu xạ.
:::

Cả hai điều kiện trên $C$ đều đã được dùng. Với đường thẳng $\mathbb{A}^1$, vốn không đầy đủ, $\varphi$ là phép nhúng vào $\mathbb{P}^1$. Nếu ta dán hai bản sao của $\mathbb{P}^1$ bên ngoài một điểm thì ta được một tiền đa tạp trơn có một ánh xạ lên $\mathbb{P}^1$, và hai điểm được gửi đến cùng một điểm.

::: check chk:vspc-complete
1. Cho $X$ là một đa tạp đầy đủ mà cũng là afin và bất khả quy. Chứng tỏ rằng $X$ là một điểm.
2. Cho $X$ và $Y$ là các đa tạp đầy đủ. Chứng tỏ rằng $X \times Y$ là đầy đủ.
3. Cho $C$ là một đường cong trơn bất khả quy đầy đủ và $p \in C$. Vì sao có một hàm không hằng $f \in k(C)$ chính quy trên $C \setminus \{ p \}$?
:::
