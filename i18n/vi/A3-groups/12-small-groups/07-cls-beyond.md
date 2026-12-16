---
title: Vượt quá 15
source: content/A3-groups/12-small-groups/07-cls-beyond.md
source_hash: "303a1fad"
translator: agent
reviewed_by: ""
---

Cấp 16 có mười bốn nhóm, và @fig:cls-counts cho thấy số nhóm cấp $n$ nhảy vọt tại các lũy thừa của 2 như thế nào. Mục này phát biểu những điều đã biết về các cấp $p^3$ và 16, và về các cấp lớn hơn. Mục này cũng chỉ ra chỗ phân bố cấp không còn đủ.

::: figure fig:cls-counts {fig=a3-cls-counts width=0.95}
Số nhóm cấp $n$ với $n = 1, \dots, 32$. Phần dưới màu xanh lam của mỗi cột đếm các nhóm abel, theo @prop:fab-count-p-power, và phần trên màu cam đếm các nhóm còn lại. Các cột cao nằm ở $n = 16$ (14 nhóm), $n = 24$ (15 nhóm) và $n = 32$ (51 nhóm).
:::

## Cấp p lập phương

Với $p = 2$, @thm:cls-order-eight đã tìm ra năm nhóm cấp $p^3$: ba nhóm abel, $D_4$ và $Q_8$. Số đếm là như nhau với mọi số nguyên tố.

::: proposition prop:cls-p-cubed (Các nhóm cấp p lập phương)
Cho $p$ là một số nguyên tố. Sai khác đẳng cấu, có đúng năm nhóm cấp $p^3$. Ba nhóm là abel: $\mathbb{Z}/p^3$, $\mathbb{Z}/p^2 \times \mathbb{Z}/p$ và $(\mathbb{Z}/p)^3$. Với $p = 2$ hai nhóm còn lại là $D_4$ và $Q_8$. Với $p$ lẻ, một nhóm là nhóm $U_3(\mathbb{F}_p)$ các ma trận tam giác đơn vị $3 \times 3$, trong đó mọi phần tử khác $e$ đều có cấp $p$. Nhóm còn lại là tích nửa trực tiếp $\mathbb{Z}/p^2 \rtimes_\varphi \mathbb{Z}/p$ với $\varphi_1(x) = (1 + p) x$, nhóm này có các phần tử cấp $p^2$.
:::

Ta không chứng minh điều này ở đây. Phần abel là @prop:fab-count-p-power với $p(3) = 3$. Nhóm ma trận là nhóm của @exr:act-heisenberg và @def:syl-unitriangular. Hölder đã xác định các nhóm cấp $p^3$ năm 1893, cùng với các cấp $p^4$, $p q^2$ và $p q r$ [@holder1893]. @exr:cls-p-cubed phác thảo chứng minh với $p$ lẻ.

## Cấp 16

Mười bốn nhóm cấp 16 gồm năm nhóm abel $\mathbb{Z}/16$, $\mathbb{Z}/8 \times \mathbb{Z}/2$, $\mathbb{Z}/4 \times \mathbb{Z}/4$, $\mathbb{Z}/4 \times (\mathbb{Z}/2)^2$ và $(\mathbb{Z}/2)^4$, mỗi nhóm ứng với một phân hoạch của 4. Trong số các nhóm còn lại có $D_4 \times \mathbb{Z}/2$, $Q_8 \times \mathbb{Z}/2$, và ba tích $\mathbb{Z}/8 \rtimes \mathbb{Z}/2$ không abel của Chương 7, một trong số đó là $D_8$. Một nhóm nữa cho thấy phân bố cấp không còn đủ ở cấp này.

::: example ex:cls-sixteen (Hai nhóm có cùng phân bố)
Cho $G = \mathbb{Z}/4 \rtimes_\varphi \mathbb{Z}/4$ với $\varphi_1(x) = -x$. Viết $x = (1, 0)$ và $y = (0, 1)$, khi đó $y x y^{-1} = x^{-1}$ và mọi phần tử có dạng $x^i y^j$.

1. Nếu $j$ lẻ, thì $(x^i y^j)^2 = x^i x^{-i} y^{2j} = y^2$, nên 8 phần tử $x^i y^j$ với $j$ lẻ có cấp 4.
2. Phần tử $y^2$ tác động như ánh xạ đồng nhất, nên 8 phần tử $x^i y^j$ với $j$ chẵn tạo thành một nhóm con đẳng cấu với $\mathbb{Z}/4 \times \mathbb{Z}/2$. Nhóm con này có ba phần tử cấp 2 và bốn phần tử cấp 4.

Vậy $G$ có phân bố $1{:}1 \ 2{:}3 \ 4{:}12$. Nhóm abel $\mathbb{Z}/4 \times \mathbb{Z}/4$ có cùng phân bố: một phần tử có cấp không quá 2 đúng khi cả hai thành phần nằm trong $\{0, 2\}$. Nhưng $\mathbb{Z}/4 \times \mathbb{Z}/4$ là abel còn $G$ thì không, nên chúng không đẳng cấu. Tâm của $G$ là $\{e, x^2, y^2, x^2 y^2\}$, còn tâm của $\mathbb{Z}/4 \times \mathbb{Z}/4$ có đủ 16 phần tử.
:::

Vậy @prop:cls-profiles-differ không còn đúng ở cấp 16, cấp đầu tiên sau phạm vi của bảng. Các phép thử của gói `smallgroups` kiểm tra ví dụ này: chúng tìm ra cùng một phân bố và các tâm khác nhau. Để phân biệt các nhóm ở các cấp lớn hơn, bạn thêm các bất biến khác, chẳng hạn tâm, số nhóm con, hay phân bố của các nhóm thương. Phép kiểm tra của @alg:cls-isomorphic giải quyết từng trường hợp riêng lẻ.

## Các cấp lớn hơn

Số nhóm tăng nhanh tại các lũy thừa của 2. Có 51 nhóm cấp 32, 267 nhóm cấp 64, 2328 nhóm cấp 128, 56092 nhóm cấp 256 và 10494213 nhóm cấp 512. Với cấp 1024 số nhóm vào khoảng $4.9 \cdot 10^{10}$. Các giá trị này là dãy A000001 của On-Line Encyclopedia of Integer Sequences.

Besche, Eick và O'Brien đã dựng các nhóm của mọi cấp tới 2000 bằng máy tính [@besche2002]. Kết quả của họ là thư viện các nhóm nhỏ của các hệ đại số máy tính GAP và Magma, thư viện này liệt kê các nhóm của mỗi cấp tới 2000 trừ cấp 1024. Trong các hệ này bạn có thể yêu cầu các nhóm cấp 24 và nhận được cả 15 nhóm.

::: check chk:cls-beyond
1. Có bao nhiêu nhóm abel cấp 32? Cấp 24?
2. Trong $\mathbb{Z}/4 \rtimes \mathbb{Z}/4$ như ở @ex:cls-sixteen, chứng minh rằng $x$ và $y$ không giao hoán.
3. Chứng minh rằng $1 + p$ có cấp $p$ trong $U(p^2)$, bằng cách khai triển $(1 + p)^k$ theo định lý nhị thức.
:::
