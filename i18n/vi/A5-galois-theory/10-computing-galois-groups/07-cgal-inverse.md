---
title: Bài toán ngược
source: content/A5-galois-theory/10-computing-galois-groups/07-cgal-inverse.md
source_hash: "be17a85e"
translator: agent
reviewed_by: ""
---

Các mục trước bắt đầu với một đa thức và tìm nhóm của nó. **Bài toán Galois ngược** hỏi điều ngược lại: cho một nhóm hữu hạn $G$, có một mở rộng Galois $L/\mathbb{Q}$ với $\operatorname{Gal}(L/\mathbb{Q}) \cong G$ không? Nói cách khác, $G$ có phải là nhóm của một đa thức nào đó trong $\mathbb{Q}[x]$ không? Chưa ai biết câu trả lời cho mọi nhóm hữu hạn. Mục này chứng minh điều đó cho các nhóm abel và điểm qua phần còn lại.

## Các nhóm abel

Các trường chia đường tròn có nhóm abel, và các trường con của chúng cho mọi nhóm abel.

::: theorem thm:cgal-abelian-inverse (Mọi nhóm abel hữu hạn đều xuất hiện trên Q) {lean="none: chứng minh cần số nguyên tố trong cấp số cộng, và được để lại cho một lượt sau"}
Cho $A$ là một nhóm abel hữu hạn. Khi đó có một mở rộng Galois $E/\mathbb{Q}$, nằm trong một trường chia đường tròn, với $\operatorname{Gal}(E/\mathbb{Q}) \cong A$.
:::

::: proof
Theo @thm:fab-structure, $A \cong C_{n_1} \times \dots \times C_{n_r}$ với các $n_j \geq 2$ nào đó. Theo @prop:cycl-primes-1-mod-n, phần 2, với mỗi $j$ có vô hạn số nguyên tố $p \equiv 1 \pmod{n_j}$. Vậy ta có thể chọn các số nguyên tố phân biệt $p_1, \dots, p_r$ với $p_j \equiv 1 \pmod{n_j}$. Đặt $m = p_1 \cdots p_r$ và $G = \operatorname{Gal}(\mathbb{Q}(\zeta_m)/\mathbb{Q})$.

Theo @thm:cycl-galois-group, $G \cong (\mathbb{Z}/m\mathbb{Z})^\times$. Định lý phần dư Trung Hoa (@cor:rcrt-f1) cho một đẳng cấu vành $\mathbb{Z}/m \cong \prod_j \mathbb{Z}/p_j$, và các phần tử khả nghịch của một tích là các tích của các phần tử khả nghịch (@prop:rcrt-units-product). Vậy
$$ G \cong (\mathbb{Z}/p_1)^\times \times \dots \times (\mathbb{Z}/p_r)^\times \cong C_{p_1 - 1} \times \dots \times C_{p_r - 1} , $$
vì mỗi $(\mathbb{Z}/p_j)^\times$ là cyclic (@prop:fab-field-cyclic). Vì $n_j$ chia hết $p_j - 1$, ánh xạ $g \mapsto g^{(p_j - 1)/n_j}$ biến $C_{p_j - 1}$ lên nhóm con cấp $n_j$ của nó, là $C_{n_j}$. Gộp lại, các ánh xạ này cho một toàn cấu $G \to A$. Cho $N$ là hạt nhân của nó và $E$ là trường cố định của $N$. Nhóm $G$ abel, nên $N$ chuẩn tắc, và theo @thm:ftgt-fundamental, phần 3, $E/\mathbb{Q}$ là Galois với nhóm $G/N \cong A$.
:::

::: example ex:cgal-abelian-small (Hai trường hợp nhỏ)
1. Với $A = C_3$, lấy $p = 7$. Nhóm con cấp 2 trong $(\mathbb{Z}/7)^\times$ là $\{\pm 1\}$, và trường cố định của nó là trường con thực $\mathbb{Q}(\zeta_7 + \zeta_7^{-1})$. Đa thức tối tiểu của $2\cos(2\pi/7)$ là $x^3 + x^2 - 2x - 1$, đa thức bậc ba có $\Delta = 49$ của @ex:cgal-cubic-discriminants.
2. Với $A = C_2 \times C_2$, lấy $p_1 = 3$ và $p_2 = 5$. Khi đó $G \cong C_2 \times C_4$, và $E$ là trường cố định của các bình phương. Nó là $\mathbb{Q}(\sqrt{-3}, \sqrt 5)$, vì $\sqrt{-3} \in \mathbb{Q}(\zeta_3)$ và $\sqrt 5 \in \mathbb{Q}(\zeta_5)$ theo @prop:cycl-quadratic-subfield.
:::

Định lý Kronecker-Weber (@thm:cycl-kronecker-weber) bổ sung chiều ngược lại: mọi mở rộng abel của $\mathbb{Q}$ nằm trong một trường chia đường tròn. Vậy mọi mở rộng abel của $\mathbb{Q}$ nằm trong một trường chia đường tròn nào đó, dù không phải lúc nào cũng nằm trong một trong các trường $\mathbb{Q}(\zeta_m)$ với $m$ lẻ và không có ước chính phương mà chứng minh dùng; chẳng hạn $\mathbb{Q}(i)$ thì không.

## Ngoài các nhóm abel

Với các nhóm không abel, không có một nguồn trường đồng loạt như vậy. Công cụ chính là một định lý của Hilbert. Một đa thức $f \in \mathbb{Q}(t)[x]$ có một nhóm Galois trên trường $\mathbb{Q}(t)$ các hàm hữu tỉ. Hilbert chứng tỏ rằng phần lớn các giá trị của $t$ giữ nguyên nhóm đó.

::: proposition prop:cgal-hilbert-irreducibility (Định lý bất khả quy Hilbert) {lean="none: định lý bất khả quy Hilbert không có trong Mathlib, và chứng minh của nó vượt ra ngoài tập này"}
Cho $f \in \mathbb{Q}[t_1, \dots, t_k][x]$ bất khả quy và tách được trên trường $\mathbb{Q}(t_1, \dots, t_k)$, với nhóm $G$. Khi đó có vô hạn $c \in \mathbb{Q}^k$ sao cho $f(c, x)$ bất khả quy trên $\mathbb{Q}$ với nhóm $G$.
:::

Ta không chứng minh nó, và phần ghi chú của chương chỉ đến các chứng minh. Áp dụng nó cho đa thức tổng quát
$$ f = x^n - t_1x^{n-1} + t_2x^{n-2} - \dots + (-1)^nt_n , $$
có các hệ số là các biến mới. Các nghiệm $y_1, \dots, y_n$ của nó thỏa mãn $t_k = e_k(y_1, \dots, y_n)$, và chúng là các biến độc lập. Vậy trường phân rã của nó là $\mathbb{Q}(y_1, \dots, y_n)$. Mọi hoán vị các $y_i$ là một tự đẳng cấu trên $\mathbb{Q}(t)$, và nhóm là $S_n$. Theo định lý Hilbert, $S_n$ là nhóm của một đa thức trong $\mathbb{Q}[x]$ với mọi $n$. Hilbert thu được $A_n$ trong cùng bài báo.

Các kết quả khác cần nhiều công cụ hơn. Shafarevich chứng minh rằng mọi nhóm giải được hữu hạn đều xuất hiện trên $\mathbb{Q}$. Noether hỏi khi nào trường các bất biến của một nhóm tác động lên $\mathbb{Q}(y_1, \dots, y_n)$ tự nó là một trường các hàm hữu tỉ. Khi đúng như vậy, định lý Hilbert cho nhóm đó trên $\mathbb{Q}$, nhưng với một số nhóm câu trả lời là không. Các phương pháp cứng thực hiện được phần lớn các nhóm đơn hữu hạn. Mọi nhóm đơn lẻ tẻ trừ một nhóm, nhóm Mathieu $M_{23}$, đều đã được biết là xuất hiện trên $\mathbb{Q}$ [@malle1999].

## Các nhóm cấp nhiều nhất 8

Mọi nhóm cấp nhiều nhất 8 đều xuất hiện làm nhóm của một đa thức trong tập này. Bảng cho một đa thức với mỗi nhóm.

| cấp | nhóm | đa thức | ở đâu |
| --- | --- | --- | --- |
| 1 | $1$ | $x$ | |
| 2 | $C_2$ | $x^2 + 1$ | |
| 3 | $C_3$ | $x^3 - 3x + 1$ | @ex:cgal-cubic-groups |
| 4 | $C_4$ | $x^4 - 4x^2 + 2$ | @ex:cgal-quartic-groups |
| 4 | $V_4$ | $x^4 + 1$ | @ex:cgal-quartic-groups |
| 5 | $C_5$ | $x^5 + x^4 - 4x^3 - 3x^2 + 3x + 1$ | @ex:cgal-sextic-four |
| 6 | $C_6$ | $\Phi_7$ | @thm:cycl-galois-group |
| 6 | $S_3$ | $x^3 - 2$ | @ex:cgal-cubic-groups |
| 7 | $C_7$ | $x^7 + x^6 - 12x^5 - 7x^4 + 28x^3 + 14x^2 - 9x + 1$ | một chu kỳ Gauss của $\zeta_{29}$ |
| 8 | $C_8$ | $x^8 + x^7 - 7x^6 - 6x^5 + 15x^4 + 10x^3 - 10x^2 - 4x + 1$ | $2\cos(2\pi/17)$ |
| 8 | $C_4 \times C_2$ | $\Phi_{15}$ | @thm:cycl-galois-group |
| 8 | $C_2^3$ | $x^8 - 40x^6 + 352x^4 - 960x^2 + 576$ | $\sqrt 2 + \sqrt 3 + \sqrt 5$ |
| 8 | $D_4$ | $x^4 - 2$ | @prop:ftgt-d4 |
| 8 | $Q_8$ (@def:cos-quaternion) | $x^8 - 24x^6 + 144x^4 - 288x^2 + 144$ | $\sqrt{(2 + \sqrt 2)(3 + \sqrt 3)}$ |

Hàng $C_7$ là đa thức tối tiểu của chu kỳ Gauss $\zeta + \zeta^{12} + \zeta^{17} + \zeta^{28}$ với $\zeta = \zeta_{29}$, tổng trên nhóm con cấp 4 của $(\mathbb{Z}/29)^\times$ (@def:cycl-gauss-period). Trường của nó là trường cố định của nhóm con đó, cyclic bậc 7. Hàng $C_8$ là trường con thực của $\mathbb{Q}(\zeta_{17})$. Hàng $Q_8$ là khó nhất. Trường $\mathbb{Q}(\sqrt{(2 + \sqrt 2)(3 + \sqrt 3)})$ là một ví dụ cổ điển: nó là Galois trên $\mathbb{Q}$, có bậc 8, và nhóm của nó là nhóm quaternion (@exr:cgal-q8).

::: check chk:cgal-inverse
1. Theo dõi chứng minh của @thm:cgal-abelian-inverse với $A = C_5$. Chứng minh dùng số nguyên tố nào và trường chia đường tròn nào?
2. Vì sao chứng minh không thể dùng cùng một số nguyên tố $p$ hai lần, với $A = C_2 \times C_2$?
3. $x^4 + 1$ có phải là một đặc biệt hóa của đa thức bậc bốn tổng quát có nhóm $S_4$ không? Điều này có mâu thuẫn với định lý Hilbert không?
:::
