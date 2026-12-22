---
title: "Xích theo hai hướng"
source: content/A7-commutative-algebra/03-noetherian-artinian/01-nart-opening.md
source_hash: "ddcc5697"
translator: agent
reviewed_by: ""
---

Trong chương này, các vành đều giao hoán và có đơn vị $1$. A4 gọi một vành là Noether khi mọi xích iđêan tăng đều dừng (A4, @def:noeth-acc). Theo A4, @thm:noeth-equivalent, điều này xảy ra đúng khi mọi tập khác rỗng gồm các iđêan đều có một phần tử tối đại, và cũng đúng khi mọi iđêan đều hữu hạn sinh. A4 gọi một vành là Artin khi mọi xích iđêan giảm đều dừng (A4, @def:noeth-artinian).

Điều kiện Artin còn có một dạng thứ hai, là điều kiện tối tiểu: mọi tập khác rỗng gồm các iđêan đều có một phần tử tối tiểu. Bước từ 1 sang 2 trong chứng minh của A4, @thm:noeth-equivalent, khi đảo chiều mọi bao hàm, cho một chiều. Ngược lại, tập các số hạng của một xích giảm có một phần tử tối tiểu $I_n$, và xích dừng tại $n$. Từ đây ta dùng cả hai dạng mà không nhắc lại, và với môđun cũng vậy.

Vì sao các xích tăng trong $\mathbb{Z}$ lại dừng? Mỗi iđêan có dạng $(a)$ với $a \ge 0$, và khi $a \neq 0$, quan hệ $(a) \subsetneq (b)$ nghĩa là $b$ chia hết $a$ và $b < a$. Vậy một xích tăng thực sự bắt đầu tại $(a) \neq 0$ có số bước không vượt quá số thừa số nguyên tố của $a$, tính cả bội. Một xích bắt đầu tại $(0)$ chuyển sang một iđêan khác không ngay ở bước đầu. Xích giảm thì khác hẳn, vì $(2^n) \supsetneq (2^{n + 1})$ với mọi $n$. Vậy $\mathbb{Z}$ là Noether nhưng không Artin, và $k[x]$ cũng vậy, với xích $(x) \supsetneq (x^2) \supsetneq \cdots$.

Trong $\mathbb{Z}/12$ các iđêan là các $(d)$ với $d$ chạy qua sáu ước của $12$, và $(d) \subseteq (e)$ đúng khi $e \mid d$. Một vành hữu hạn chỉ có hữu hạn iđêan, nên nó thỏa cả hai điều kiện dây chuyền. @fig:nart-lattice-z12 vẽ sáu iđêan này. Mọi xích tối đại đều có độ dài $3$, chẳng hạn
$$ (0) \subsetneq (4) \subsetneq (2) \subsetneq (1) , $$ {#eq:nart-chain-z12}
và có ba xích như vậy. Số $3$ đếm các thừa số nguyên tố của $12 = 2 \cdot 2 \cdot 3$. Theo ngôn ngữ của A6, đó là độ dài của $\mathbb{Z}/12$ như một môđun trên chính nó (A6, @def:flen-length). @sec:nart-akizuki chứng minh rằng mọi vành Artin đều có độ dài hữu hạn theo nghĩa này.

::: figure fig:nart-lattice-z12 {fig=a7-nart-lattice-z12 width=0.5}
Các iđêan của $\mathbb{Z}/12$, iđêan lớn hơn nằm cao hơn. Hai iđêan tối đại $(2)$ và $(3)$ được tô đặc. Mỗi đường đi từ $(0)$ lên $(1)$ có ba bước.
:::

Vành $k[x_1, x_2, \dots]$ các đa thức theo đếm được biến không thỏa điều kiện nào trong hai điều kiện trên. Xích $(x_1) \subsetneq (x_1, x_2) \subsetneq (x_1, x_2, x_3) \subsetneq \cdots$ tăng mãi. Xích $(x_1) \supsetneq (x_1^2) \supsetneq \cdots$ giảm mãi. Trong thương $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$ chỉ có một iđêan nguyên tố. Thế nhưng xích $(x_1) \subsetneq (x_1, x_2) \subsetneq \cdots$ vẫn tăng mãi, và $(x_1, x_2, \dots) \supsetneq (x_2, x_3, \dots) \supsetneq \cdots$ giảm mãi. Vành này sẽ trở lại trong @sec:nart-noetherian và @sec:nart-artinian như một lời cảnh báo.

::: example ex:nart-four (Bốn vành thử)
1. Các vành $\mathbb{Z}$ và $k[x]$: Noether, không Artin, có số chiều $1$.
2. Vành $\mathbb{Z}/12$, vành $k[x]/(x^n)$ và mọi vành hữu hạn: Noether và Artin, có số chiều $0$.
3. Vành $k[x_1, x_2, \dots]$: không thỏa điều kiện nào, có số chiều vô hạn.
4. Vành $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$: không thỏa điều kiện nào, có số chiều $0$.
:::

Quy luật trong danh sách này là định lý của @sec:nart-akizuki. Các vành Artin chính là các vành Noether có số chiều $0$. Vành 4 cho thấy riêng số chiều $0$ mà không có điều kiện Noether thì chưa đủ.

::: check chk:nart-opening
1. Tìm một xích iđêan tăng thực sự của $\mathbb{Z}$ có độ dài $6$ bắt đầu tại $(360)$, và chứng minh rằng không có xích nào dài hơn.
2. Trường $\mathbb{Q}$ có là vành Artin không? Còn $\mathbb{Z}_{(p)}$ thì sao?
3. Vì sao các xích $(x_1) \subsetneq (x_1, x_2) \subsetneq \cdots$ và $(x_1) \supsetneq (x_1^2) \supsetneq \cdots$ không dừng?
:::
