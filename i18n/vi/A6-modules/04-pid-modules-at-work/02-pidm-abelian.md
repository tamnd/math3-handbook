---
title: Nhóm abel từ các quan hệ
source: content/A6-modules/04-pid-modules-at-work/02-pidm-abelian.md
source_hash: "818084cb"
translator: agent
reviewed_by: ""
---

## Từ quan hệ đến nhân tử bất biến

Một nhóm abel thường được cho bởi các phần tử sinh và quan hệ. Lấy các phần tử sinh $e_1, e_2$ và các quan hệ
$$ 2e_1 + 2e_2 = 0, \qquad -2e_1 + 4e_2 = 0 . $$
Viết mỗi quan hệ thành một cột các hệ số. Nhóm đó là $G = \mathbb{Z}^2 / A\mathbb{Z}^2$ với
$$ A = \begin{pmatrix} 2 & -2 \\ 2 & 4 \end{pmatrix} , $$
vì các phần tử $a_1e_1 + a_2e_2$ mà các quan hệ buộc phải bằng $0$ chính là các tổ hợp nguyên của các cột. Ở đây $\Delta_1 = 2$ và $\Delta_2 = \det A = 12$, nên dạng chuẩn Smith là $\operatorname{diag}(2, 6)$ và $G \cong \mathbb{Z}/2 \oplus \mathbb{Z}/6$. @fig:pidm-relations vẽ lưới $A\mathbb{Z}^2$ bên trong $\mathbb{Z}^2$. Ô cơ sở của nó có diện tích $|\det A| = 12$, và chứa $12$ điểm của $\mathbb{Z}^2$, mỗi điểm ứng với một phần tử của $G$.

::: figure fig:pidm-relations {fig=a6-pidm-relations width=0.9}
Trái: lưới $\mathbb{Z}^2$, trong đó các điểm của $A\mathbb{Z}^2$ sinh bởi các quan hệ $(2, 2)$ và $(-2, 4)$ được đánh dấu. Ô sinh bởi hai quan hệ được tô màu, và $12$ điểm của nó, tính một góc, là các phần tử của $G = \mathbb{Z}^2 / A\mathbb{Z}^2$. Phải: cũng $12$ phần tử đó xếp thành một bảng $2 \times 6$ ô, tức nhóm $\mathbb{Z}/2 \oplus \mathbb{Z}/6$ mà dạng chuẩn Smith cho ra.
:::

Với một nhóm abel hữu hạn sinh bất kỳ, các bước như sau.

1. Chọn các phần tử sinh $e_1, \dots, e_n$, và viết mỗi quan hệ $\sum_i a_i e_i = 0$ thành một cột $(a_1, \dots, a_n)$. Xếp $k$ cột đó thành một ma trận $A$ cỡ $n \times k$.
2. Tìm dạng chuẩn Smith $\operatorname{diag}(d_1, \dots, d_r, 0, \dots)$ của $A$, với $d_i > 0$.
3. Đọc ra $G \cong \mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_r \oplus \mathbb{Z}^{n - r}$ theo @eq:pidm-presented, và bỏ các hạng tử có $d_i = 1$.

Các $d_i$ còn lại là các nhân tử bất biến của @cor:snf-abelian-groups, và $n - r$ là hạng. Với ba ma trận của @sec:pidm-by-hand, các bước này cho $\mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/12$, rồi $\mathbb{Z}/3$, rồi $\mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/36$. Khi $A$ vuông với $\det A \neq 0$, nhóm là hữu hạn và có cấp $|\det A|$, như trong @prop:fab-index-det.

## Các nhóm abel cấp 360

Theo @cor:snf-abelian-groups, phần 3, một nhóm abel hữu hạn là tổng trực tiếp của các nhóm cyclic có cấp là lũy thừa nguyên tố, và các cấp này được xác định bởi nhóm. Vậy các nhóm abel cấp $p^e$ tương ứng với các phân hoạch của $e$, và với $n = p_1^{e_1} \cdots p_s^{e_s}$, ta chọn một phân hoạch cho mỗi số nguyên tố.

::: proposition prop:pidm-count-360 (Các nhóm abel cấp 360)
Sai khác đẳng cấu, có đúng sáu nhóm abel cấp $360 = 2^3 \cdot 3^2 \cdot 5$. Các nhân tử bất biến của chúng là
$$ [360], \quad [3, 120], \quad [2, 180], \quad [6, 60], \quad [2, 2, 90], \quad [2, 6, 30] , $$
và số phần tử cấp $2$ và cấp $3$ của chúng, theo thứ tự này, là $(1, 2)$, $(1, 8)$, $(3, 2)$, $(3, 8)$, $(7, 2)$ và $(7, 8)$. Vậy hai số này phân biệt được sáu nhóm.
:::

::: proof
Số mũ $3$ của $2$ có ba phân hoạch $3$, $2 + 1$ và $1 + 1 + 1$. Số mũ $2$ của $3$ có hai phân hoạch, $2$ và $1 + 1$, và số mũ $1$ của $5$ có một. Điều này cho $3 \cdot 2 \cdot 1 = 6$ nhóm. Chẳng hạn với các ước sơ cấp $2^2, 2, 3, 3, 5$, @thm:snf-elementary đặt lũy thừa lớn nhất của mỗi số nguyên tố vào nhân tử bất biến cuối cùng và các lũy thừa tiếp theo vào nhân tử đứng trước nó: $d_2 = 4 \cdot 3 \cdot 5 = 60$ và $d_1 = 2 \cdot 3 = 6$. Năm danh sách còn lại có được theo cùng cách.

Trong $\mathbb{Z}/d$, với $p$ nguyên tố, phương trình $px = 0$ có $\gcd(p, d)$ nghiệm: $x$ phải là một bội của $d/\gcd(p, d)$. Trong $G = \mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_t$, các nghiệm là các bộ gồm các nghiệm thành phần, nên có $p^m$ nghiệm, trong đó $m$ là số các $d_i$ chia hết cho $p$. Các phần tử cấp $p$ là các nghiệm này trừ $0$, nên có $p^m - 1$ phần tử như vậy. Với $p = 2$, sáu danh sách có $m = 1, 1, 2, 2, 3, 3$, và với $p = 3$, chúng có $m = 1, 2, 1, 2, 1, 2$.
:::

@fig:pidm-groups-360 trình bày sáu nhóm. Số $m$ trong chứng minh là số phần của phân hoạch ứng với $p$. Vậy số phần tử có cấp nguyên tố chỉ nhìn thấy số phần, và nói chung chúng không phân biệt được các nhóm: $\mathbb{Z}/4 \oplus \mathbb{Z}/4$ và $\mathbb{Z}/2 \oplus \mathbb{Z}/8$ đều có $3$ phần tử cấp $2$. Các nghiệm của $4x = 0$ phân biệt được hai nhóm này: nhóm thứ nhất có $16$ nghiệm và nhóm thứ hai có $8$.

::: figure fig:pidm-groups-360 {fig=a6-pidm-groups-360 width=0.95}
Sáu nhóm abel cấp $360$, theo thứ tự của @prop:pidm-count-360. Mỗi nhóm chọn một phân hoạch của $3$ cho số nguyên tố $2$ và một phân hoạch của $2$ cho số nguyên tố $3$, được vẽ thành các cột ô vuông với phần lớn nhất đứng trước, mỗi số nguyên tố một hàng; số nguyên tố $5$ thêm một ô vào cột đầu tiên. Các nhân tử bất biến là các tích dọc theo các cột. Hai số dưới mỗi nhóm đếm các phần tử cấp $2$ và cấp $3$ của nó.
:::

Nhóm cyclic $\mathbb{Z}/360$ có $\varphi(360) = 360 \cdot \tfrac{1}{2} \cdot \tfrac{2}{3} \cdot \tfrac{4}{5} = 96$ phần tử cấp $360$. Năm nhóm còn lại không có phần tử nào như vậy, vì trong $\mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_t$ mọi phần tử $x$ đều thỏa mãn $d_t x = 0$, và $d_t < 360$ khi $t \geq 2$. Điều này cho một chứng minh khác rằng $\mathbb{Z}/360$ là nhóm cyclic duy nhất trong sáu nhóm.

::: check chk:pidm-abelian
1. Tìm nhóm có các phần tử sinh $e_1, e_2, e_3$ và các quan hệ $2e_1 = 0$, $4e_2 = 0$, $6e_3 = 0$, $e_1 + e_2 + e_3 = 0$.
2. Liệt kê các nhân tử bất biến của các nhóm abel cấp $16$.
3. $\mathbb{Z}/2 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}/30$ có bao nhiêu phần tử cấp $2$, và bao nhiêu phần tử cấp $5$?
:::
