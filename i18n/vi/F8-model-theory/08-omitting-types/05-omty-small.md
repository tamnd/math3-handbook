---
title: "Các mô hình bão hòa đếm được"
source: content/F8-model-theory/08-omitting-types/05-omty-small.md
source_hash: "3194275b"
translator: agent
reviewed_by: ""
---

Một mô hình nguyên tố là mô hình đếm được nhỏ nhất. Ở đầu kia, một mô hình bão hòa đếm được là mô hình đếm được lớn nhất: mô hình này là phổ dụng theo @thm:mtyp-homogeneous-universal, nên mỗi mô hình đếm được của lý thuyết có một phép nhúng sơ cấp vào mô hình này. Mục này chỉ ra rằng một mô hình như vậy tồn tại khi và chỉ khi lý thuyết có đếm được kiểu.

::: definition def:omty-small-theory (Lý thuyết nhỏ)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được. Một $\mathcal{L}$-lý thuyết đầy đủ $T$ là một **lý thuyết nhỏ** nếu $S_n(T)$ đếm được với mỗi $n \geq 1$.
:::

Nghĩa này của từ “nhỏ” không có liên hệ gì với các tập nhỏ trong @def:mtyp-big-model.

Bước đầu tiên là đếm các kiểu trên các tập hữu hạn. Cho $\mathfrak{M} \models T$ và $A = \{a_1, \dots, a_k\} \subseteq M$, và viết $a = (a_1, \dots, a_k)$. Với $p(y) \in S_1(A)$, gọi $p^\flat$ là tập các $\mathcal{L}$-công thức $\psi(x_1, \dots, x_k, y)$ thỏa mãn $\psi(a, y) \in p$. Nếu $c$ thực hiện $p$ trong một mở rộng sơ cấp của $\mathfrak{M}$, thì $p^\flat = \operatorname{tp}(a, c) \in S_{k+1}(T)$. Hai kiểu $p \neq p'$ khác nhau ở một công thức $\psi(a, y)$ nào đó, nên $p^\flat \neq p'^\flat$. Do đó $p \mapsto p^\flat$ là đơn ánh, và $\lvert S_1(A) \rvert \leq \lvert S_{k+1}(T) \rvert$.

::: theorem thm:omty-small (Các mô hình bão hòa đếm được)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được và cho $T$ là một $\mathcal{L}$-lý thuyết đầy đủ có mô hình vô hạn. Khi đó $T$ có một mô hình bão hòa đếm được khi và chỉ khi $T$ nhỏ.
:::

::: proof
Cho $\mathfrak{M}$ là một mô hình bão hòa đếm được. Mô hình này vô hạn và $\aleph_0$-bão hòa. Theo @lem:mtyp-one-variable, $\mathfrak{M}$ thực hiện mỗi kiểu trong $S_n(T)$, với $A = \emptyset$. Một bộ chỉ thực hiện một kiểu đầy đủ, và $M^n$ đếm được, nên $S_n(T)$ đếm được.

Ngược lại, cho $T$ là một lý thuyết nhỏ. Theo @cor:mstr-each-size, $T$ có một mô hình vô hạn đếm được $\mathfrak{M}_0$. Cho $\mathfrak{M}_k$ là một mô hình đếm được. Mô hình này có đếm được tập con hữu hạn, và trên mỗi tập con ấy có đếm được $1$-kiểu, theo phép đếm ở trên. Theo phần 2 của @prop:mtyp-realize, có một mở rộng sơ cấp đếm được $\mathfrak{M}_{k+1}$ của $\mathfrak{M}_k$ thực hiện tất cả các kiểu này. Theo @thm:mstr-elementary-chain, hợp $\mathfrak{M}$ của xích là một mở rộng sơ cấp của mỗi $\mathfrak{M}_k$, và hợp này là vô hạn đếm được.

Cho $A \subseteq M$ là một tập hữu hạn và $p \in S_1(A)$. Khi đó $A \subseteq M_k$ với một $k$ nào đó. Các kiểu trên $A$ không thay đổi khi chuyển sang một mở rộng sơ cấp, như Chương 7 đã nhận xét. Vậy $p$ là một kiểu trên $A$ trong $\mathfrak{M}_k$, nên có một $c \in M_{k+1}$ thực hiện $p$ trong $\mathfrak{M}_{k+1}$, và cả trong $\mathfrak{M}$, vì $\mathfrak{M}_{k+1} \preccurlyeq \mathfrak{M}$. Vậy $\mathfrak{M}$ là $\aleph_0$-bão hòa. Một cấu trúc $\aleph_0$-bão hòa vô hạn đếm được thì bão hòa.
:::

Cho $T$ là một lý thuyết nhỏ có mô hình vô hạn. Theo @cor:omty-no-prime-many, $T$ có một mô hình nguyên tố $\mathfrak{M}_{\mathrm{pr}}$, và theo định lý trên, $T$ có một mô hình bão hòa đếm được $\mathfrak{M}_{\mathrm{sat}}$. Cả hai là duy nhất sai khác một đẳng cấu, theo @thm:omty-prime-atomic và @thm:mtyp-saturated-unique. Vì một mô hình bão hòa là phổ dụng, mỗi mô hình đếm được $\mathfrak{K}$ của $T$ nằm giữa hai mô hình ấy:
$$ \mathfrak{M}_{\mathrm{pr}} \longrightarrow \mathfrak{K} \longrightarrow \mathfrak{M}_{\mathrm{sat}} , $$
trong đó các mũi tên là các phép nhúng sơ cấp. Mục 8.6 chỉ ra rằng hai đầu đẳng cấu với nhau khi và chỉ khi $T$ có một mô hình đếm được duy nhất.

::: example ex:omty-acf-models (Các trường đóng đại số đếm được)
Đặt $T = \operatorname{ACF}_0$. Theo @prop:mtyp-prime-ideals, các $n$-kiểu trên trường nguyên tố $\mathbb{Q}$ của một mô hình tương ứng với các iđêan nguyên tố của $\mathbb{Q}[x_1, \dots, x_n]$. Mỗi số hữu tỉ định nghĩa được không cần tham số, vì $\frac pq$ là nghiệm duy nhất của $qx = p$. Vậy các kiểu này chính là các kiểu trong $S_n(T)$. Mỗi iđêan được sinh bởi hữu hạn đa thức (@thm:noeth-hilbert-basis), và vành đa thức này đếm được, nên $T$ là nhỏ.

Một trường đóng đại số đặc số $0$ được xác định, sai khác một đẳng cấu, bởi bậc siêu việt của trường ấy trên $\mathbb{Q}$ (@prop:aclo-closed-isomorphic). Một trường đếm được như vậy có một cơ sở siêu việt đếm được. Vậy các mô hình đếm được của $T$ là các trường $K_d$, tức là các bao đóng đại số của $\mathbb{Q}(t_1, \dots, t_d)$ với $d = 0, 1, 2, \dots$, và của $\mathbb{Q}(t_1, t_2, \dots)$ với $d = \aleph_0$. Có $\aleph_0$ trường như vậy. Mô hình nguyên tố là $K_0 = \overline{\mathbb{Q}}$, như trong Mục 8.4. Mô hình bão hòa là $K_{\aleph_0}$, vì một trường đóng đại số là bão hòa khi và chỉ khi bậc siêu việt của trường ấy là vô hạn (@prop:mtyp-acf-saturated). Với $d$ hữu hạn, trường $K_d$ bỏ qua kiểu của $d + 1$ phần tử siêu việt độc lập, và với $d \geq 1$, trường này thực hiện kiểu của $d$ phần tử như vậy.
:::

::: check chk:omty-small

1. Chỉ ra rằng số học đúng $\operatorname{Th}(\mathfrak{N})$ không nhỏ. Hãy dùng các tập gồm những số nguyên tố chia hết một phần tử.
2. Tìm mô hình nguyên tố và mô hình bão hòa đếm được của lý thuyết của một tập vô hạn trong ngôn ngữ rỗng.
3. Cho $T$ là một lý thuyết nhỏ có mô hình vô hạn. Vì sao mỗi mô hình đếm được của $T$ là một cấu trúc con sơ cấp của một bản sao của $\mathfrak{M}_{\mathrm{sat}}$?
:::
