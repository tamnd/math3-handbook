---
title: "Định lý Maschke"
source: content/A8-representations-of-finite-groups/02-maschke/02-msk-maschke.md
source_hash: "f58fa3ae"
translator: agent
reviewed_by: ""
---

Phép đổi chỗ của @sec:msk-opening tách được vì ta có thể chia cho $|C_2| = 2$. Cùng phép chia ấy dùng được cho mọi nhóm hữu hạn có cấp khả nghịch trong $k$. Đây là **định lý Maschke**, cột mốc đầu tiên của cuốn sách.

::: theorem thm:msk-maschke (Định lý Maschke)
Cho $G$ là một nhóm hữu hạn và $k$ là một trường có đặc số không chia hết $|G|$. Cho $V$ là một biểu diễn của $G$ trên $k$ và $W$ là một biểu diễn con của $V$. Khi đó $W$ có một phần bù bất biến. Vậy mọi biểu diễn của $G$ trên $k$ đều hoàn toàn khả quy.
:::

::: proof
Vì $\operatorname{char} k$ không chia hết $|G|$, phần tử $|G| = 1 + \dots + 1$ của $k$ khác $0$, và $1/|G|$ tồn tại trong $k$. Chọn một phần bù bất kỳ $U_0$ của $W$ như một không gian vectơ, và gọi $\pi$ là phép chiếu lên $W$ dọc theo $U_0$. Đặt
$$ \bar{\pi} = \frac{1}{|G|} \sum_{g \in G} \rho(g)\,\pi\,\rho(g)^{-1} . $$ {#eq:msk-average-projection}
Thứ nhất, ảnh của $\bar{\pi}$ nằm trong $W$, vì $\pi$ có ảnh trong $W$ và mỗi $\rho(g)$ biến $W$ vào $W$. Thứ hai, lấy $w \in W$. Khi đó $\rho(g)^{-1}w \in W$, nên $\pi\rho(g)^{-1}w = \rho(g)^{-1}w$, và mỗi số hạng của tổng biến $w$ thành $w$. Vậy $\bar{\pi}w = \frac{1}{|G|} \cdot |G|w = w$. Do đó $\bar{\pi}$ là một phép chiếu lên $W$. Thứ ba, với $h \in G$,
$$ \rho(h)\,\bar{\pi}\,\rho(h)^{-1} = \frac{1}{|G|} \sum_{g \in G} \rho(hg)\,\pi\,\rho(hg)^{-1} = \bar{\pi} , $$
vì $hg$ chạy khắp $G$ khi $g$ chạy khắp nhóm. Vậy $\bar{\pi}$ là một ánh xạ đan xen, và $U = \ker\bar{\pi}$ là một biểu diễn con theo @prop:rgal-kernel-image. Mỗi $v \in V$ bằng $\bar{\pi}v + (v - \bar{\pi}v)$, với phần thứ nhất trong $W$ và phần thứ hai trong $U$, và $W \cap U = 0$ vì $\bar{\pi}$ là ánh xạ đồng nhất trên $W$. Vậy $V = W \oplus U$.

Với khẳng định cuối, ta quy nạp theo $\dim V$. Nếu $V = 0$, nó là tổng rỗng. Ngược lại, gọi $W$ là một biểu diễn con khác không có số chiều nhỏ nhất, và nó bất khả quy. Khi đó $V = W \oplus U$ với $\dim U < \dim V$, và theo giả thiết quy nạp $U$ là tổng trực tiếp của các biểu diễn con bất khả quy.
:::

::: lean thm:msk-maschke
:::

Trong ngôn ngữ môđun, đây là bước mà A6, @exr:ssm-maschke1899, đưa ra: lấy trung bình một phép chiếu làm cho nó $k[G]$-tuyến tính. Định lý này giữ lời hứa của A6 rằng cuốn sách này sẽ chứng minh định lý Maschke.

::: example ex:msk-s3-line (Một phần bù trong $k^3$)
Cho $S_3$ hoán vị các tọa độ của $k^3$, với $\operatorname{char} k \ne 2, 3$, và gọi $W$ là đường thẳng của $(1, 1, 1)$. Lấy $\pi(x) = x_1(1, 1, 1)$, phép chiếu lên $W$ dọc theo không gian sinh bởi $e_2$ và $e_3$. Vì $\rho(g)^{-1}x$ có tọa độ thứ nhất là $x_{g(1)}$, và $\rho(g)$ giữ nguyên $(1, 1, 1)$, liên hợp $\rho(g)\pi\rho(g)^{-1}$ biến $x$ thành $x_{g(1)}(1, 1, 1)$. Khi $g$ chạy khắp $S_3$, $g(1)$ nhận mỗi giá trị $1, 2, 3$ đúng hai lần. Vậy
$$ \bar{\pi}(x) = \frac{x_1 + x_2 + x_3}{3}\,(1, 1, 1), $$
và phần bù $\ker\bar{\pi}$ là mặt phẳng $x_1 + x_2 + x_3 = 0$, tức biểu diễn chuẩn $V_0$. Cùng phép tính ấy cho $S_n$ cho ra phần bù $V_0$ của đường thẳng của $(1, \dots, 1)$ mỗi khi $\operatorname{char} k$ không chia hết $n$.
:::

Không gian con $W$ phải bất biến. Nếu không, trung bình của một phép chiếu lên $W$ vẫn là một ánh xạ đan xen, nhưng nó có thể không phải là một phép chiếu.

::: pitfall
Cho $C_4 = \langle R \rangle$ tác động lên $\mathbb{R}^2$ bởi phép quay $R$ một góc $90^\circ$, và gọi $\pi = \begin{pmatrix} 1 & -1 \\ 0 & 0 \end{pmatrix}$ là phép chiếu lên trục $x$ dọc theo đường thẳng của $(1, 1)$. Trục $x$ không bất biến. Bốn liên hợp $R^j\pi R^{-j}$ lần lượt là các phép chiếu lên trục $x$ và trục $y$ (@fig:msk-average), và trung bình của chúng là $\tfrac{1}{2}(I + R)$. Nó giao hoán với $R$, nhưng nó quay mặt phẳng một góc $45^\circ$ và co mặt phẳng theo hệ số $1/\sqrt{2}$, nên nó không phải là một phép chiếu. Thật vậy, trên $\mathbb{R}$ mặt phẳng này không có đường thẳng bất biến nào cả.
:::

::: figure fig:msk-average {fig=a8-msk-average width=0.95}
Phép chiếu $\pi$ lên trục $x$ dọc theo đường thẳng của $(1, 1)$, và các liên hợp của nó bởi các phép quay $R$, $R^2$, $R^3$ của $C_4$. Mỗi khung cho thấy đường thẳng ảnh, đường thẳng hạt nhân (nét đứt) và một vectơ $v$ cùng ảnh của nó. Khung cuối cho thấy trung bình $\bar{\pi} = \tfrac{1}{2}(I + R)$, ánh xạ này quay $v$ một góc $45^\circ$ và không phải là một phép chiếu.
:::

## Tính một phần bù

::: algorithm alg:msk-complement (Phần bù bất biến bằng cách lấy trung bình)
Đầu vào: các ma trận $\rho(g)$ của một biểu diễn của $G$ trên $k^n$ với mọi $g \in G$, trong đó $k = \mathbb{Q}$ hoặc $k = \mathbb{F}_p$ với $p \nmid |G|$, và một cơ sở $w_1, \dots, w_m$ của một biểu diễn con $W$. Đầu ra: một cơ sở của một phần bù bất biến của $W$.

1. Bổ sung các vectơ cơ sở chuẩn vào $w_1, \dots, w_m$ để được một cơ sở của $k^n$, và gọi $B$ là ma trận có các cột này.
2. Đặt $\pi = B D B^{-1}$, trong đó $D$ là ma trận chéo với $m$ số một rồi đến các số không.
3. Đặt $\bar{\pi} = \frac{1}{|G|}\sum_g \rho(g)\pi\rho(g^{-1})$.
4. Trả về một cơ sở của không gian null của $\bar{\pi}$, tìm bằng phép khử hàng.
:::

Ma trận $\pi$ là phép chiếu lên $W$ dọc theo các vectơ chuẩn được thêm vào, nên chứng minh của @thm:msk-maschke cho thấy đầu ra sinh ra một phần bù bất biến. Chi phí là $2|G|$ tích của các ma trận cỡ $n \times n$. Chương trình làm việc với phân số chính xác, và khi $p > 0$ nó rút gọn mỗi phần tử theo mod $p$.

```go file=examples/A8/maschke/maschke.go region=complement
cols := [][]int{}
cols = append(cols, W...)
for j := 0; j < n && len(cols) < n; j++ {
    e := make([]int, n)
    e[j] = 1
    try := append(append([][]int{}, cols...), e)
    if Rank(FromInt(fingroup.Mat(try), p), p) == len(try) {
        cols = try
    }
}
B := zeros(n, n) // the columns of B are the new basis
for j, v := range cols {
    for i := range v {
        B[i][j] = norm(big.NewRat(int64(v[i]), 1), p)
    }
}
Binv := inverse(B, p)
D := zeros(n, n) // the projection onto W in the new basis
for i := range W {
    D[i][i].SetInt64(1)
}
pi := Mul(Mul(B, D, p), Binv, p)
bar, err := Conjugate(G, mats, pi, p)
if err != nil {
    return nil, err
}
```

Các phép kiểm thử chạy nó trên ba trường hợp. Với $S_4$ trên $\mathbb{Q}^4$ và $W$ là đường thẳng của $(1, 1, 1, 1)$, đầu ra là ba vectơ độc lập có tổng tọa độ bằng $0$, một cơ sở của $V_0$. Với phép đổi chỗ, đầu ra là đường thẳng của $(1, -1)$. Với phép trượt trên $\mathbb{F}_2$, nó trả về lỗi "the characteristic divides $|G|$".

## Đại số nhóm nửa đơn

::: corollary cor:msk-semisimple (Đại số nhóm là nửa đơn)
Nếu $\operatorname{char} k$ không chia hết $|G|$, thì $k[G]$ là một vành nửa đơn. Vậy mọi $k[G]$-môđun đều nửa đơn và xạ ảnh.
:::

::: proof
Biểu diễn chính quy là $k[G]$ xem như môđun trên chính nó, và nó có số chiều hữu hạn $|G|$. Theo @thm:msk-maschke, nó là tổng trực tiếp của các môđun con đơn, nên $k[G]$ là một vành nửa đơn (A6, @def:ssm-semisimple-ring). Phần còn lại là A6, @thm:ssm-ring-modules.
:::

::: lean cor:msk-semisimple
:::

Điều kiện về đặc số không thể bỏ đi, với bất kỳ nhóm nào.

::: proposition prop:msk-converse (Mệnh đề đảo của định lý Maschke) {lean="none: chứng minh cần một module con của module chính quy không có phần bù trong đặc số p, phần này dài và được để lại cho một lượt sau"}
Nếu $\operatorname{char} k$ chia hết $|G|$, thì $k[G]$ không nửa đơn. Phần tử $N = \sum_{g \in G} g$ sinh ra một biểu diễn con $kN$ của biểu diễn chính quy, và biểu diễn con này không có phần bù bất biến, và $N^2 = 0$.
:::

::: proof
Với $h \in G$, $hN = \sum_g hg = N$, nên $kN$ là một iđêan trái, và mỗi $g \in G$ tác động lên nó như ánh xạ đồng nhất. Ngoài ra $N^2 = \sum_h hN = |G|N = 0$, vì $|G| = 0$ trong $k$. Giả sử $k[G] = kN \oplus L$ với một iđêan trái $L$. Viết $1 = cN + l$ với $c \in k$ và $l \in L$. Nhân bên trái với $N$: $N = cN^2 + Nl = Nl$. Vì $L$ là một iđêan trái, $Nl \in L$, nên $N \in kN \cap L = 0$. Nhưng $N \neq 0$, vì các hệ số của nó đều bằng $1$. Vậy $kN$ không có phần bù, và $k[G]$ không nửa đơn theo A6, @thm:ssm-equivalent.
:::

Với $C_2$ trên $\mathbb{F}_2$, biểu diễn chính quy trong cơ sở $1 + g, 1$ có ma trận $A$ của phép trượt, và $N = 1 + g$ là vectơ $e_1$ sinh ra đường thẳng bất biến của nó (@fig:msk-converse). Đây là A6, @prop:ssm-f2-c2.

::: figure fig:msk-converse {fig=a8-msk-converse width=0.85}
Phần tử $N = 1 + g$ của $\mathbb{F}_2[C_2]$ tác động bằng phép nhân trái lên bốn phần tử $0, 1, g, 1 + g$. Nó biến $1$ và $g$ thành $1 + g$, và biến $1 + g$ thành $0$. Ảnh và hạt nhân của nó là cùng một đường thẳng, nên $N^2 = 0$.
:::

::: check chk:msk-maschke
1. Chứng minh của @thm:msk-maschke dùng việc $W$ bất biến ở đâu?
2. Cho $G = C_3$ tác động lên $\mathbb{F}_2^3$ bởi phép dịch vòng. Đường thẳng của $(1, 1, 1)$ có phần bù bất biến không?
3. Trong $\mathbb{F}_3[S_3]$, $N^2$ bằng gì, và $kN$ mang biểu diễn nào của $S_3$?
:::
