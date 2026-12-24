---
title: "Các họ lớn không chứa hoa hướng dương"
source: content/D7-extremal-combinatorics/07-sunflowers/02-sunf-lower.md
source_hash: "137a512b"
translator: agent
reviewed_by: ""
---

## Tích

Cho $\mathcal{F}$ và $\mathcal{G}$ là các họ sao cho không thành viên nào của $\mathcal{F}$ giao với một thành viên của $\mathcal{G}$. *Tích* của chúng là họ
$$ \mathcal{F} * \mathcal{G} = \{ A \cup B : A \in \mathcal{F}, \; B \in \mathcal{G} \} . $$
Từ $A \cup B$ ta đọc lại được các tập $A$ và $B$, nên tích có $\lvert \mathcal{F} \rvert \, \lvert \mathcal{G} \rvert$ thành viên. Nếu các tập nền của hai họ có điểm chung, trước hết ta đặt tên mới cho các điểm của một họ.

::: proposition prop:sunf-product (Tích không có hoa hướng dương mới)
Cho $r \ge 2$. Cho $\mathcal{F}$ là họ $w_1$-đều và $\mathcal{G}$ là họ $w_2$-đều, cả hai khác rỗng và không chứa hoa hướng dương có $r$ cánh hoa. Giả sử không thành viên nào của $\mathcal{F}$ giao với một thành viên của $\mathcal{G}$. Khi đó $\mathcal{F} * \mathcal{G}$ là một họ $(w_1 + w_2)$-đều không chứa hoa hướng dương có $r$ cánh hoa. Vậy với mọi $w_1, w_2 \ge 0$, ta có
$$ f_r(w_1 + w_2) \ge f_r(w_1) \, f_r(w_2) . $$ {#eq:sunf-product}
:::

::: proof
Giả sử các tập phân biệt $A_1 \cup B_1, \dots, A_r \cup B_r$ tạo thành một hoa hướng dương có lõi $K$. Gọi $K'$ là phần của $K$ nằm trong tập nền của $\mathcal{F}$. Khi đó $A_i \cap A_j = K'$ với mọi $i \ne j$.

Nếu các tập $A_1, \dots, A_r$ phân biệt, chúng sẽ là một hoa hướng dương trong $\mathcal{F}$. Vậy $A_i = A_j$ với $i \ne j$ nào đó, và $K' = A_i$. Mỗi tập $A_l$ chứa $K' = A_i$, vì $K'$ là giao của $A_l$ với một tập khác trong danh sách. Tất cả các tập này có $w_1$ điểm, nên chúng đều bằng nhau. Cũng như vậy, mọi $B_l$ đều bằng nhau. Khi đó các tập $A_l \cup B_l$ không phân biệt, mâu thuẫn.
:::

::: example ex:sunf-thirty-six (36 tập có kích thước 4)
Cho $\mathcal{F}$ là họ gồm sáu cạnh của hai tam giác, và cho $\mathcal{G}$ là một bản sao thứ hai của nó trên sáu điểm mới. @fig:sunf-product trình bày tích dưới dạng một bảng. Tích có $6 \cdot 6 = 36$ thành viên, mỗi thành viên có 4 điểm, trên tổng cộng 12 điểm. Không có ba thành viên nào tạo thành một hoa hướng dương. Các khối có kích thước 2 chỉ cho $2^4 = 16$ tập, và cận trên @eq:sunf-erdos-rado là $4! \cdot 2^4 = 384$.
:::

::: figure fig:sunf-product {fig=d7-sunf-product width=1}
Tích của hai họ. Các hàng ứng với sáu cạnh của hai tam giác trên $1, \dots, 6$, các cột ứng với sáu cạnh của hai tam giác trên $a, \dots, f$. Mỗi ô là một thành viên có bốn điểm. Trong hàng được đánh dấu, mọi thành viên đều chứa tập $12$, và các phần của chúng trong $a, \dots, f$ lại là sáu cạnh đó.
:::

Bằng quy nạp, một họ $w_0$-đều có $m$ thành viên và không chứa hoa hướng dương có $r$ cánh hoa cho $f_r(q w_0) \ge m^q$ với mỗi $q \ge 1$. Vậy con số đáng quan tâm là $m^{1/w_0}$, mức tăng tính theo mỗi điểm. Với ba cánh hoa, các khối cho 2, và hai tam giác cho $\sqrt 6 = 2.449\ldots$

::: pitfall pit:sunf-nonuniform (Mọi thành viên phải có cùng kích thước)
@prop:sunf-product sai với các họ có những thành viên khác kích thước. Cho $\mathcal{F} = \{\emptyset, \{1\}\}$ và $\mathcal{G} = \{\emptyset, \{2\}\}$. Mỗi họ có hai thành viên, nên không họ nào chứa hoa hướng dương có ba cánh hoa. Nhưng tích chứa $\emptyset$, $\{1\}$ và $\{2\}$, và ba tập này tạo thành một hoa hướng dương có lõi rỗng. Trong chứng minh, bước “chứa $A_i$ và có cùng kích thước, nên bằng nó” không còn đúng.
:::

## Bản sao

Cách dựng tiếp theo dùng được cho các họ mà hai thành viên bất kỳ có giao khác rỗng. Chương 6 gọi chúng là các họ giao nhau.

::: proposition prop:sunf-copies (Các bản sao rời nhau)
Cho $r \ge 2$, $w \ge 1$, và cho $\mathcal{F}$ là một họ $w$-đều không chứa hoa hướng dương có $r$ cánh hoa, trong đó hai thành viên bất kỳ có một điểm chung. Khi đó hợp của $r - 1$ bản sao của $\mathcal{F}$ trên các tập nền đôi một rời nhau không chứa hoa hướng dương có $r$ cánh hoa. Vậy $f_r(w) \ge (r-1) \lvert \mathcal{F} \rvert$.
:::

::: proof
Giả sử $r$ thành viên của hợp tạo thành một hoa hướng dương. Hai trong số đó nằm trong cùng một bản sao, và chúng có một điểm chung. Vậy lõi chứa một điểm của bản sao này, và cả $r$ thành viên đều nằm trong bản sao này. Nhưng bản sao này không chứa hoa hướng dương có $r$ cánh hoa.
:::

Hai tam giác là một ví dụ, với $r = 3$ và $\mathcal{F}$ là một tam giác. Với $r$ lẻ lớn hơn, đồ thị đầy đủ trên $r$ điểm thay cho tam giác.

::: example ex:sunf-complete-graphs (Các cặp với $r$ lẻ)
Cho $r \ge 3$ là số lẻ, và lấy hai bản sao rời nhau của đồ thị đầy đủ $K_r$. Mỗi đỉnh có bậc $r - 1$, nên không có $r$ cạnh nào chung một điểm. Mỗi bản sao có không quá $\frac{r-1}{2}$ cạnh đôi một rời nhau, nên không có $r$ cạnh rời nhau. Họ này có $2 \binom r2 = r(r-1)$ thành viên. Vậy $f_r(2) \ge r(r-1)$ với $r$ lẻ. Theo @prop:sunf-product, mức tăng theo mỗi điểm ít nhất là $\sqrt{r(r-1)}$, lớn hơn mức $r - 1$ của các khối.
:::

## Bộ ba

Với các bộ ba và ba cánh hoa, @eq:sunf-product với $w_1 = 2$ và $w_2 = 1$ cho $f_3(3) \ge 6 \cdot 2 = 12$. Có thể được nhiều hơn. Có mười bộ ba trong $[6]$ mà hai bộ ba bất kỳ có giao khác rỗng, và chúng không chứa hoa hướng dương có ba cánh hoa. @exr:sunf-six-points tìm ra chúng. Hai bản sao của chúng trên 12 điểm là một họ có 20 thành viên theo @prop:sunf-copies.

Số này là giá trị thật, tức là $f_3(3) = 20$. H. Abbott và B. Gardner đã chứng minh điều này [@abbottgardner1969], và ta phát biểu nó mà không chứng minh. Mức tăng là $20^{1/3} = 2.714\ldots$, tốt hơn $\sqrt 6$. Abbott, Hanson và Sauer tìm được các họ có mức tăng còn lớn hơn [@abbott1972]: với ba cánh hoa, $f_3(w)^{1/w}$ ít nhất cũng đến gần $\sqrt{10} = 3.162\ldots$ bao nhiêu tùy ý khi $w$ lớn.

::: remark rem:sunf-growth (Giả thuyết dưới dạng một con số)
Cố định $r \ge 2$ và $w_0 \ge 1$. Với $w = q w_0 + s$ và $0 \le s < w_0$, @eq:sunf-product cho $f_r(w)^{1/w} \ge f_r(w_0)^{q/w}$, và $\frac qw \to \frac{1}{w_0}$ khi $w \to \infty$. Vậy $f_r(w)^{1/w}$ tiến đến cận trên đúng của nó, và cận trên đúng này có thể vô hạn. Giả thuyết hoa hướng dương nói rằng giới hạn này hữu hạn với mỗi $r$, và mỗi họ không chứa hoa hướng dương cho một cận dưới của giới hạn.
:::

::: check chk:sunf-lower
1. Tích tốt nhất với $w = 5$ và ba cánh hoa có bao nhiêu thành viên, nếu bạn dùng $f_3(1) = 2$, $f_3(2) = 6$ và $f_3(3) = 20$?
2. Vì sao lõi trong chứng minh của @prop:sunf-copies phải có một điểm? Hãy cho một ví dụ chứng tỏ các bản sao có thể không dùng được nếu hai thành viên của $\mathcal{F}$ rời nhau.
3. Cho $\mathcal{F}$ là họ gồm các cặp $12$, $13$, $23$. Tích $\mathcal{F} * \mathcal{F}'$, với một bản sao $\mathcal{F}'$ trên các điểm mới, có phải là một họ mà hai thành viên bất kỳ có giao khác rỗng không? Hai bản sao của tích này cho cận dưới nào của $f_3(4)$?
:::
