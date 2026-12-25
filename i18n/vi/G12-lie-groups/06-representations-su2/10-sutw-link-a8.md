---
title: "Các nhóm quay hữu hạn"
source: content/G12-lie-groups/06-representations-su2/10-sutw-link-a8.md
source_hash: "33ed62c4"
translator: agent
reviewed_by: ""
---

Một nhóm hữu hạn $G$ gồm các phép quay tác động lên mỗi $V_{2l}$, và dưới $G$ không gian này có thể tách. A8 có phương pháp cho việc đó: các đặc trưng của các nhóm hữu hạn. Các Mục 6.1 đến 6.9 không dùng mục này.

## Các phép quay của một hình lập phương {#sec:sutw-link-a8-cube link=A8}

Nhóm $G$ gồm các phép quay của một hình lập phương có $24$ phần tử: phép đồng nhất, $6$ phép xoay góc $90^\circ$, $8$ phép xoay góc $120^\circ$, và $3 + 6 = 9$ phép xoay góc $180^\circ$, quanh các trục qua các mặt và qua các cạnh. Theo @eq:sutw-character-so3, các đặc trưng là

| | $0^\circ$ | $90^\circ$ | $120^\circ$ | $180^\circ$ | trung bình của $\chi^2$ |
| --- | --- | --- | --- | --- | --- |
| số phép xoay | $1$ | $6$ | $8$ | $9$ | |
| $V_2$ | $3$ | $1$ | $0$ | $-1$ | $1$ |
| $V_4$ | $5$ | $-1$ | $-1$ | $1$ | $2$ |
| $V_6$ | $7$ | $-1$ | $1$ | $-1$ | $3$ |
| $V_8$ | $9$ | $1$ | $0$ | $1$ | $4$ |

Theo @cor:chor-multiplicity, trung bình của $\chi^2$ là tổng các bình phương của các bội. Với các giá trị $1$, $2$, $3$, tổng này cho biết số các phần, và mọi phần đều khác nhau. Vậy $V_2$, giống như $V_0$, vẫn bất khả quy (@thm:chor-irreducibility), còn $V_4$ có hai phần và $V_6$ có ba phần. Các phần của $V_4 = \mathcal{H}_2$ là không gian sinh bởi $x^2 - y^2$ và $y^2 - z^2$ và không gian sinh bởi $xy$, $yz$ và $zx$, nên $5 = 2 + 3$.

Với $V_8$, giá trị $4$ có thể là bốn phần khác nhau hoặc một phần xuất hiện hai lần. Trung bình của $\chi$ là số chiều của không gian các vectơ được giữ cố định. Với $V_8$, nó là $\frac{1}{24}(9 + 6 + 0 + 9) = 1$, nên một phần có bội $1$, và có bốn phần khác nhau. Vectơ được giữ cố định trong $V_8 = \mathcal{H}_4$ là
$$ x^4 + y^4 + z^4 - \tfrac35(x^2 + y^2 + z^2)^2 , $$ {#eq:sutw-cube}
đa thức điều hòa đầu tiên sau các hằng số có tính đối xứng của hình lập phương (@fig:sutw-cube).

::: figure fig:sutw-cube {fig=g12-sutw-cube width=0.85}
Đa thức điều hòa @eq:sutw-cube trên mặt cầu. Nó dương trên phần tô đậm, quanh sáu hướng của các mặt của hình lập phương. Phải: mặt có khoảng cách đến tâm bằng $1$ cộng với một bội của giá trị đó.
:::

$21$ hệ số của định luật đàn hồi là $V_8 \oplus 2V_4 \oplus 2V_0$ (@exr:sutw-elastic-law). Không gian các vectơ được giữ cố định có số chiều $1 + 0 + 2 = 3$. Vậy một tinh thể có tính đối xứng của một hình lập phương cần ba số, và một vật liệu không có hướng ưu tiên cần hai số.

## Hình hai mươi mặt {#sec:sutw-link-a8-icosahedron link=A8}

Các phép quay của một hình hai mươi mặt tạo thành một nhóm có $60$ phần tử: phép đồng nhất, $12$ phép xoay góc $72^\circ$, $12$ phép góc $144^\circ$, $20$ phép góc $120^\circ$ và $15$ phép góc $180^\circ$. Trung bình của $\chi_{2l}$ cho số chiều của không gian các vectơ được giữ cố định trong $V_{2l}$. Với $l \ge 1$, nó bằng $0$ đến hết $l = 5$, và các không gian đầu tiên có một vectơ được giữ cố định là $V_{12}$, $V_{20}$, $V_{24}$, $V_{30}$, $V_{32}$ và $V_{36}$.

Các $V_m$ lẻ cần các nhóm con của $SU(2)$. Nghịch ảnh trong $SU(2)$ của nhóm của hình lập phương có $48$ phần tử. Nó chứa $-1$, phần tử này tác động lên $V_m$ bởi $(-1)^m$. Vậy với $m$ lẻ, nó không giữ cố định vectơ $v \ne 0$ nào trong $V_m$.

::: check chk:sutw-link-a8
1. Tách $V_4$ dưới nhóm gồm $4$ phép xoay quanh trục $z$ các góc là bội của $90^\circ$.
2. Tính hàng của $V_{10}$ trong bảng của hình lập phương. $V_{10}$ có thể có bao nhiêu phần?
3. Tính trung bình của $\chi_{12}$ trên nhóm của hình hai mươi mặt.
:::
