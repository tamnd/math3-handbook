---
title: Nhóm thương
source: content/A3-groups/03-homomorphisms-quotients/04-hom-quotients.md
source_hash: "226555fe"
translator: agent
reviewed_by: ""
---

Hãy viết bảng của $S_3$ với các hàng và các cột được sắp theo các lớp kề của $A_3$, và tô màu mỗi ô theo lớp kề của nó. Bảng chia thành bốn khối, mỗi khối một màu (@fig:hom-coset-blocks). Vậy lớp kề của một tích chỉ phụ thuộc vào các lớp kề của các thừa số, và các khối nhân với nhau như bảng của một nhóm có hai phần tử. Nếu thay vào đó ta sắp theo các lớp kề của $\langle (1\ 2) \rangle$ thì các khối chứa nhiều màu lẫn lộn. Sự khác biệt là tính chuẩn tắc.

::: figure fig:hom-coset-blocks {fig=a3-hom-coset-blocks width=0.95}
Bảng của $S_3$, mỗi ô được tô màu theo lớp kề của nó. Bên trái: khi sắp theo các lớp kề của nhóm con chuẩn tắc $A_3$, bảng chia thành các khối $3 \times 3$ một màu. Bên phải: khi sắp theo các lớp kề trái của $\langle (1\ 2) \rangle$, một nhóm con không chuẩn tắc, nhiều khối $2 \times 2$ chứa hai hoặc ba màu.
:::

## Nhân các lớp kề

Ta muốn nhân hai lớp kề theo quy tắc $(aN)(bN) = abN$. Đây là một quy tắc trên tập thương $G/N$ của quan hệ tương đương ở @prop:cos-cosets-partition. Theo @prop:well-defined-quotient-map, nó là một hàm khi và chỉ khi nó không phụ thuộc vào cách chọn các đại diện $a$ và $b$.

::: proposition prop:hom-quotient-group (Nhóm thương)
Cho $N$ là một nhóm con của $G$, và cho $G/N$ là tập các lớp kề trái của nó.

1. Quy tắc $(aN)(bN) = abN$ xác định tốt khi và chỉ khi $N$ chuẩn tắc.
2. Nếu $N$ chuẩn tắc thì $G/N$ là một nhóm với quy tắc này, với phần tử đơn vị $N = eN$ và với $(aN)^{-1} = a^{-1}N$. Nếu $G$ hữu hạn thì $|G/N| = [G : N] = |G|/|N|$.
:::

::: proof
1. Cho $N$ chuẩn tắc, và cho $a' = an$ và $b' = bm$ là các đại diện khác, với $n$ và $m$ thuộc $N$. Khi đó
$$ a'b' = anbm = ab\,(b^{-1}nb)\,m . $$
Phần tử $b^{-1}nb$ nằm trong $N$ do tính chuẩn tắc, nên $a'b' \in abN$ và $a'b'N = abN$. Ngược lại, giả sử quy tắc xác định tốt. Lấy $g$ thuộc $G$ và $n$ thuộc $N$. Các lớp kề $nN$ và $eN$ bằng nhau, nên $(nN)(g^{-1}N) = (eN)(g^{-1}N)$, tức là $ng^{-1}N = g^{-1}N$. Do đó $g n g^{-1} \in N$, theo phần 3 của @prop:cos-cosets-partition, và $N$ chuẩn tắc theo @prop:hom-normal-test.
2. Các tiên đề suy ra từ các tiên đề của $G$: $(aN)\big((bN)(cN)\big) = a(bc)N = (ab)cN = \big((aN)(bN)\big)(cN)$, $(eN)(aN) = aN = (aN)(eN)$, và $(aN)(a^{-1}N) = eN = (a^{-1}N)(aN)$. Cấp là số lớp kề, và định lý Lagrange (@thm:cos-lagrange) cho $|G|/|N|$.
:::

::: lean prop:hom-quotient-group
:::

::: definition def:hom-quotient-group (Nhóm thương)
Cho $N$ là một nhóm con chuẩn tắc của $G$. Nhóm $G/N$ ở @prop:hom-quotient-group là **nhóm thương** của $G$ theo $N$, đọc là “$G$ modulo $N$”. Ánh xạ $\pi : G \to G/N$, $\pi(a) = aN$, là ánh xạ thương.
:::

::: lean def:hom-quotient-group
:::

Ánh xạ thương là một đồng cấu, vì $\pi(ab) = abN = (aN)(bN)$. Nó là toàn ánh, và hạt nhân của nó là tập các $a$ với $aN = N$, tức là $N$. Cùng với @prop:hom-kernel-normal, điều này cho một mô tả thứ hai của các nhóm con chuẩn tắc: chúng chính là các hạt nhân của các đồng cấu.

Trong một nhóm viết với $+$, các lớp kề là $a + N$, và quy tắc có dạng $(a + N) + (b + N) = (a + b) + N$. Mọi nhóm con của một nhóm abel đều chuẩn tắc, nên mọi nhóm con đều cho một nhóm thương.

## Ví dụ

::: example ex:hom-quotients (Các nhóm thương)
1. Nhóm thương $\mathbb{Z}/n\mathbb{Z}$ của $\mathbb{Z}$ theo $n\mathbb{Z}$ có các lớp kề $a + n\mathbb{Z}$, tức là các lớp đồng dư của F1, với tổng $(a + n\mathbb{Z}) + (b + n\mathbb{Z}) = (a + b) + n\mathbb{Z}$ của @ex:rel-addition-mod-n. Đây là lý do ta viết $\mathbb{Z}/n$ cho các số nguyên modulo $n$.
2. Các phép quay $R = \langle r \rangle$ lập thành một nhóm con chuẩn tắc của $D_n$ với hai lớp kề, các phép quay và các phép phản xạ. Trong $D_n/R$, lớp kề của các phép phản xạ nhân với chính nó là $R$: hai phép phản xạ tạo ra một phép quay. Vậy $D_n/R$ là một nhóm cấp 2.
3. Trong $D_4$, tâm $Z = \{e, r^2\}$ có bốn lớp kề $Z$, $rZ$, $sZ$ và $rsZ$. Bình phương của mỗi lớp kề là $Z$, vì $r^2$, $s^2$ và $(rs)^2$ nằm trong $Z$. Vậy $D_4/Z$ là một nhóm cấp 4 trong đó mọi phần tử là nghịch đảo của chính nó, tức là nhóm bốn Klein. @fig:hom-opening cho thấy bảng của nó dưới dạng các khối của bảng của $D_4$.
4. Nhóm thương $\mathbb{R}/\mathbb{Z}$ có các lớp kề $x + \mathbb{Z}$, mỗi lớp ứng với một $x$ thuộc $[0, 1)$. Phép cộng cộng hai số rồi bỏ phần nguyên: $(0.7 + \mathbb{Z}) + (0.6 + \mathbb{Z}) = 0.3 + \mathbb{Z}$. @fig:hom-circle-quotient quấn đường thẳng lên một đường tròn có độ dài 1 sao cho mỗi lớp kề trở thành một điểm.
5. Nhóm thương của $\mathbb{Z}/12$ modulo $\{0, 4, 8\}$ có bốn lớp kề của @fig:hom-fibres, và lớp kề của 1 sinh ra nó. Vậy nó là một nhóm cyclic cấp 4.
:::

::: figure fig:hom-circle-quotient {fig=a3-hom-circle-quotient width=0.7}
Đường thẳng thực được quấn lên một đường tròn có độ dài 1. Các điểm $0.25$, $1.25$ và $2.25$ của một lớp kề của $\mathbb{Z}$ đi tới cùng một điểm của đường tròn, và các điểm $0.6$, $1.6$ và $2.6$ của một lớp kề khác cũng vậy. Đường tròn là $\mathbb{R}/\mathbb{Z}$.
:::

::: pitfall pit:hom-quotient-not-subgroup (Một nhóm thương không phải là một nhóm con)
Các phần tử của $G/N$ là các tập con của $G$, không phải các phần tử của $G$. Vậy $G/N$ không phải là một nhóm con của $G$. Một nhóm thương cũng có thể có những tính chất mà $G$ không có. $S_3/A_3$ là abel còn $S_3$ thì không. Nhóm thương $\mathbb{Z}/n$ hữu hạn và mọi phần tử của nó có cấp hữu hạn, trong khi $\mathbb{Z}$ không có phần tử nào có cấp hữu hạn ngoài $0$.
:::

## Bảng của một nhóm thương

Một chương trình dựng bảng của $G/N$ từ bảng của $G$. Nó liệt kê các lớp kề của $N$, đánh số chúng, và nhân các phần tử đầu tiên.

::: algorithm alg:hom-quotient-table (Bảng của một nhóm thương)
Đầu vào: bảng của một nhóm hữu hạn $G$ và một nhóm con chuẩn tắc $N$. Đầu ra: các lớp kề của $N$ và bảng của $G/N$.

1. Liệt kê các lớp kề trái $C_0 = N, C_1, \dots, C_{m-1}$, và ghi lại số thứ tự $\mathrm{class}(x)$ của lớp kề chứa mỗi phần tử $x$.
2. Với mỗi cặp $i$, $j$, cho $a$ là phần tử đầu tiên của $C_i$ và $b$ là phần tử đầu tiên của $C_j$.
3. | Đặt ô $(i, j)$ của bảng bằng $\mathrm{class}(ab)$.
:::

```go file=examples/A3/quotient/quotient.go region=quotient
q = make([][]int, len(cosets))
for i, c := range cosets {
    q[i] = make([]int, len(cosets))
    for j, d := range cosets {
        q[i][j] = class[t[c[0]][d[0]]] // (aN)(bN) = abN
    }
}
```

Theo @prop:hom-quotient-group, các phần tử đầu tiên cho cùng kết quả như mọi phần tử khác, vì $N$ chuẩn tắc. Hàm `WellDefined` của gói kiểm tra điều này với mọi cách chọn, và nó khớp với phép kiểm tra tính chuẩn tắc trên mọi nhóm con của $S_3$, $D_4$, $A_4$ và $S_4$. Với $D_4$ và tâm của nó, chương trình trả về bảng của nhóm bốn Klein, như trong @fig:hom-opening.

::: check chk:hom-quotients
1. Hãy viết bảng của $\mathbb{Z}/12$ modulo $\{0, 4, 8\}$.
2. Cấp của $0.75 + \mathbb{Z}$ trong $\mathbb{R}/\mathbb{Z}$ là bao nhiêu? Có phần tử nào có cấp vô hạn không?
3. Trong $Q_8/\{1, -1\}$, hãy tính $(i\{1, -1\})(j\{1, -1\})$ và bình phương của mỗi lớp kề.
:::
