---
title: "Số các mô hình đếm được"
source: content/F8-model-theory/08-omitting-types/07-omty-number.md
source_hash: "ecacfd36"
translator: agent
reviewed_by: ""
---

Gọi $I(T, \aleph_0)$ là số các mô hình vô hạn đếm được của $T$, sai khác một đẳng cấu. Mục 8.6 đã quyết định khi nào số này bằng $1$. Mục 8.5 đã cho $\operatorname{ACF}_0$ với $\aleph_0$ mô hình đếm được. Mục này tìm một lý thuyết có đúng ba mô hình như vậy, và chứng minh rằng không lý thuyết đầy đủ nào có đúng hai.

## Ví dụ của Ehrenfeucht

::: proposition prop:omty-ehrenfeucht (Ba mô hình đếm được)
Cho $\mathcal{L} = \{<, c_0, c_1, c_2, \dots\}$ và cho $T$ là lý thuyết các thứ tự trù mật không có điểm đầu mút cùng với các câu $c_i < c_{i+1}$ với $i \in \mathbb{N}$. Khi đó $T$ đầy đủ và nhỏ, và $I(T, \aleph_0) = 3$. Các mô hình là:

1. mô hình $\mathfrak{M}_a$: đường thẳng hữu tỉ với $c_i = i$, trong đó các hằng là đồng cuối; đây là mô hình nguyên tố;
2. mô hình $\mathfrak{M}_b$: thứ tự $\mathbb{Q} \setminus \{1\}$ với $c_i = 1 - 2^{-i}$, trong đó các hằng bị chặn trên và không có cận trên nhỏ nhất; đây là mô hình bão hòa;
3. mô hình $\mathfrak{M}_c$: đường thẳng hữu tỉ với $c_i = 1 - 2^{-i}$, trong đó các hằng có cận trên nhỏ nhất là $1$; mô hình này không nguyên tố và cũng không bão hòa.
:::

::: proof
*Tính đầy đủ.* Gọi $T_m$ là lý thuyết các thứ tự trù mật không có điểm đầu mút với $c_0 < \dots < c_m$, trong ngôn ngữ có các hằng này. Trong một mô hình đếm được, các hằng cắt thứ tự thành $m + 2$ khoảng mở, và mỗi khoảng là một thứ tự trù mật đếm được không có điểm đầu mút. Theo định lý Cantor (@thm:dfn-cantor), các khoảng của hai mô hình đẳng cấu với nhau từng đôi một theo thứ tự, và các đẳng cấu ấy ghép khớp với nhau cùng với các hằng. Vậy $T_m$ là $\aleph_0$-phạm trù và không có mô hình hữu hạn, nên $T_m$ đầy đủ theo @thm:mstr-vaught. Một câu của $\mathcal{L}$ chỉ nhắc đến hữu hạn hằng, nên có một $T_m \subseteq T$ quyết định câu ấy.

*Ba mô hình.* Cho $\mathfrak{M}$ là một mô hình đếm được, gọi $L$ là tập các phần tử nhỏ hơn một $c_i$ nào đó, và đặt $U = M \setminus L$. Đúng một trong ba trường hợp sau xảy ra: $U = \emptyset$; hoặc $U \neq \emptyset$ và $U$ không có phần tử nhỏ nhất; hoặc $U$ có một phần tử nhỏ nhất $s$. Như trên, các phần của $L$ nằm giữa các hằng là những bản sao của $\mathbb{Q}$. Trong trường hợp thứ hai, $U$ là một thứ tự trù mật đếm được không có điểm đầu mút, và trong trường hợp thứ ba, $U \setminus \{s\}$ cũng vậy. Theo định lý Cantor, hai mô hình thuộc cùng một trường hợp thì đẳng cấu với nhau. Một đẳng cấu bảo toàn các hằng, nên bảo toàn trường hợp. Các mô hình $\mathfrak{M}_a$, $\mathfrak{M}_b$ và $\mathfrak{M}_c$ thuộc ba trường hợp ấy.

*Các kiểu.* Theo @thm:dfn-dlo-qe, một công thức $\varphi(x, c)$ với các hằng tương đương modulo $T$ với một công thức không có lượng từ. Vậy kiểu của một bộ $a$ được xác định bởi thứ tự của các $a_k$ với nhau và bởi vị trí của mỗi $a_k$. Mỗi $a_k$ hoặc bằng một $c_i$ nào đó, hoặc nằm giữa $c_i$ và $c_{i+1}$, hoặc nằm dưới $c_0$, hoặc nằm trên mọi $c_i$. Có đếm được cách chọn như vậy, nên $T$ nhỏ. Nếu mọi $a_k$ đều nằm dưới $c_m$, thì các vị trí đối với $c_0, \dots, c_m$ cho ta mọi vị trí, vì $c_m < c_j$ với $j > m$. Vậy trong $\mathfrak{M}_a$, kiểu của mỗi bộ được một công thức cô lập, và $\mathfrak{M}_a$ là nguyên tử, do đó là nguyên tố theo @thm:omty-prime-atomic.

Kiểu $q(x) = \{c_i < x : i \in \mathbb{N}\}$ được thực hiện trong $\mathfrak{M}_b$ và $\mathfrak{M}_c$, còn $\mathfrak{M}_a$ bỏ qua kiểu này, nên kiểu này không cô lập, và $\mathfrak{M}_b, \mathfrak{M}_c$ không nguyên tố. Trong $\mathfrak{M}_c$, tập $r(x) = q(x) \cup \{x < 1\}$ là một kiểu bộ phận trên $\{1\}$, vì $c_{m+1}$ thỏa mãn các phần hữu hạn của tập này. Mỗi $x < 1$ trong $\mathfrak{M}_c$ nằm dưới một $c_i$ nào đó, nên $\mathfrak{M}_c$ bỏ qua $r$ và không bão hòa. Lý thuyết nhỏ $T$ có một mô hình bão hòa đếm được theo @thm:omty-small, nên mô hình ấy là $\mathfrak{M}_b$.
:::

@fig:omty-ehrenfeucht vẽ ba mô hình này.

::: figure fig:omty-ehrenfeucht {fig=f8-omty-ehrenfeucht width=0.9}
Ba mô hình đếm được của lý thuyết Ehrenfeucht. Trên đường ở trên cùng, các hằng $c_0 < c_1 < \cdots$ đi lên suốt toàn bộ thứ tự. Trên đường ở giữa, các hằng dừng lại dưới một khoảng trống mà phía trên nó còn có các phần tử. Trên đường ở dưới cùng, các hằng có một cận trên nhỏ nhất $s$.
:::

## Số mô hình không bao giờ bằng hai

Chứng minh của định lý sau dùng @cor:omty-not-small trong Mục 8.8 cho các lý thuyết không nhỏ. Chứng minh của hệ quả ấy không dùng định lý này, nên thứ tự của các chứng minh không tạo thành một vòng luẩn quẩn.

::: theorem thm:omty-never-two (Vaught: không bao giờ có đúng hai)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được và cho $T$ là một $\mathcal{L}$-lý thuyết đầy đủ có mô hình vô hạn. Khi đó $I(T, \aleph_0) \neq 2$.
:::

::: proof
Giả sử $I(T, \aleph_0) = 2$. Nếu $T$ không nhỏ, thì $I(T, \aleph_0) = 2^{\aleph_0}$ theo @cor:omty-not-small. Vậy $T$ nhỏ. Lý thuyết này có một mô hình nguyên tố $\mathfrak{M}$ theo @cor:omty-no-prime-many, và một mô hình bão hòa đếm được $\mathfrak{N}$ theo @thm:omty-small. Vì $T$ không phải là $\aleph_0$-phạm trù, ta có $\mathfrak{M} \not\cong \mathfrak{N}$, nên đây chính là hai mô hình đếm được. Theo @thm:omty-ryll-nardzewski, có một $p \in S_n(T)$ không cô lập, và có một $S_m(T)$ vô hạn. Mô hình bão hòa $\mathfrak{N}$ thực hiện $p$ bằng một bộ $a$.

Cho $d = (d_1, \dots, d_n)$ là các hằng mới và đặt $T_a = \operatorname{Th}(\mathfrak{N}, a)$ trong $\mathcal{L}(d)$, trong đó $d$ là tên của $a$. Lý thuyết này đầy đủ và có mô hình vô hạn. Như trong Mục 8.5, $q \mapsto q^\flat$ là một đơn ánh từ $S_k(T_a)$ vào $S_{n+k}(T)$, nên $T_a$ nhỏ. Cho $\mathfrak{K}'$ là một mô hình nguyên tố của $T_a$, và gọi $\mathfrak{K}$ là thu hẹp của $\mathfrak{K}'$ về $\mathcal{L}$, tức là cùng cấu trúc ấy nhưng không có các tên $d$. Khi đó $\mathfrak{K}$ là một mô hình đếm được của $T$, và $\mathfrak{K}$ thực hiện $p$ bằng $d^{\mathfrak{K}'}$. Mô hình nguyên tử $\mathfrak{M}$ bỏ qua $p$, nên $\mathfrak{K} \cong \mathfrak{N}$, và $\mathfrak{K}$ bão hòa.

Khi đó $\mathfrak{K}'$ cũng bão hòa. Thật vậy, cho $A \subseteq K$ là một tập hữu hạn. Một $\mathcal{L}(d)$-công thức trên $A$ là một $\mathcal{L}$-công thức trên $A \cup \{d^{\mathfrak{K}'}_1, \dots, d^{\mathfrak{K}'}_n\}$, nên một $1$-kiểu trên $A$ trong $\mathfrak{K}'$ là một kiểu trên một tập hữu hạn trong $\mathfrak{K}$, và $\mathfrak{K}$ thực hiện kiểu ấy.

Bây giờ ta đếm các kiểu của $T_a$. Mỗi $p' \in S_m(T)$ được thực hiện trong $\mathfrak{N}$ bằng một $c$ nào đó, và kiểu của $c$ trong $(\mathfrak{N}, a)$ chứa $p'$. Vậy $\lvert S_m(T_a) \rvert \geq \lvert S_m(T) \rvert$, và $S_m(T_a)$ vô hạn. Theo @thm:omty-ryll-nardzewski, có một kiểu $q$ của $T_a$ không cô lập. Mô hình nguyên tử $\mathfrak{K}'$ bỏ qua $q$, và mô hình bão hòa $\mathfrak{K}'$ thực hiện $q$ theo @lem:mtyp-one-variable. Đây là một mâu thuẫn.
:::

@fig:omty-never-two cho thấy ba mô hình của chứng minh.

::: figure fig:omty-never-two {fig=f8-omty-never-two width=0.85}
Các mô hình của chứng minh. Mô hình nguyên tố $\mathfrak{M}$ bỏ qua kiểu $p$. Mô hình $\mathfrak{K}$ là nguyên tố trên một bộ $a$ thực hiện $p$, nên $\mathfrak{K}$ thực hiện $p$ và bỏ qua một kiểu $q$ trên $a$. Mô hình bão hòa $\mathfrak{N}$ thực hiện cả hai kiểu. Vậy $\mathfrak{K}$ là mô hình thứ ba.
:::

Với mỗi $n \geq 3$, có một lý thuyết đầy đủ có đúng $n$ mô hình đếm được, nhận được khi ta thay đổi ví dụ của Ehrenfeucht (@exr:omty-exactly-n).

::: check chk:omty-number

1. Trong $\mathfrak{M}_c$, tìm một phần tử có kiểu trên $\emptyset$ không được thực hiện trong $\mathfrak{M}_a$.
2. Trong ba mô hình của @prop:omty-ehrenfeucht, mô hình nào có một phép nhúng sơ cấp vào mô hình nào?
3. Trong chứng minh của @thm:omty-never-two, vì sao $T_a$ đầy đủ?
:::
