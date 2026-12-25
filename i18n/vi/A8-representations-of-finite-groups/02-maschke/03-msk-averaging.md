---
title: "Toán tử lấy trung bình"
source: content/A8-representations-of-finite-groups/02-maschke/03-msk-averaging.md
source_hash: "8d22de62"
translator: agent
reviewed_by: ""
---

Chứng minh định lý Maschke đã lấy trung bình một ánh xạ tuyến tính trên $G$. Phép lấy trung bình đơn giản nhất là trung bình của chính các phần tử của nhóm, một phần tử của $k[G]$.

::: definition def:msk-averaging (Phần tử lấy trung bình và toán tử lấy trung bình)
Giả sử $\operatorname{char} k$ không chia hết $|G|$. **Phần tử lấy trung bình** của $k[G]$ là
$$ e = \frac{1}{|G|} \sum_{g \in G} g . $$
Trên một biểu diễn $V$, nó tác động bằng **toán tử lấy trung bình** $\rho(e) = \frac{1}{|G|}\sum_g \rho(g)$, còn gọi là toán tử Reynolds.
:::

::: lean def:msk-averaging
:::

Phần tử $e$ bằng $N/|G|$, với $N$ của @prop:msk-converse. Nó có ba tính chất.

1. $he = e = eh$ với mọi $h \in G$, vì $hg$ và $gh$ chạy khắp $G$ khi $g$ chạy khắp nhóm. Vậy $e$ giao hoán với mọi phần tử của $k[G]$, và $e$ nằm ở tâm.
2. $e^2 = e$, nên $e$ là một phần tử lũy đẳng (A4, @def:rng-idempotent): $e^2 = \frac{1}{|G|}\sum_h he = \frac{1}{|G|} \cdot |G|e = e$.
3. $\rho(e)$ là một phép chiếu của $V$ lên các vectơ bất biến $V^G$ (@def:rgal-invariants), và là một ánh xạ đan xen. Thật vậy $\rho(h)\rho(e)v = \rho(he)v = \rho(e)v$, nên $\rho(e)$ biến $V$ vào $V^G$. Với $v \in V^G$, mỗi số hạng $\rho(g)v$ bằng $v$, nên $\rho(e)v = v$. Và $\rho(e)$ giao hoán với mỗi $\rho(h)$ vì $e$ nằm ở tâm.

Vậy $V = V^G \oplus \ker\rho(e)$, và cả hai phần đều là biểu diễn con. Đây là định lý Maschke cho biểu diễn con $V^G$, với $\bar{\pi} = \rho(e)$.

::: example ex:msk-permutation-average (Tổng trên quỹ đạo)
Cho $G$ tác động lên một tập hữu hạn $X$, và gọi $V = k^X$ là biểu diễn hoán vị. Với $x \in X$ có quỹ đạo $Gx$ và nhóm con ổn định $G_x$, mỗi $y \in Gx$ bằng $gx$ với đúng $|G_x|$ phần tử $g$. Vậy
$$ \rho(e)e_x = \frac{1}{|G|}\sum_{g} e_{gx} = \frac{|G_x|}{|G|}\sum_{y \in Gx} e_y = \frac{1}{|Gx|}\sum_{y \in Gx} e_y . $$
Các tổng trên quỹ đạo $\sum_{y \in O} e_y$, mỗi tổng cho một quỹ đạo $O$, có giá rời nhau, nên chúng độc lập, và chúng sinh ra ảnh của $\rho(e)$. Do đó $\dim V^G$ là số quỹ đạo.
:::

## Đếm các bất biến bằng vết

Vết của một phép chiếu là hạng của nó. Lấy vết của $\rho(e)$ cho ta một công thức tính $\dim V^G$ theo các số $\operatorname{tr}\rho(g)$.

::: proposition prop:msk-invariants-dim (Số chiều của không gian bất biến)
Cho $k$ có đặc số $0$, và cho $V$ là một biểu diễn của $G$ trên $k$. Khi đó
$$ \dim V^G = \frac{1}{|G|}\sum_{g \in G} \operatorname{tr}\rho(g) . $$ {#eq:msk-invariants-dim}
:::

::: proof
Theo tính chất thứ ba, $\rho(e)$ là một phép chiếu có ảnh $V^G$. Trong một cơ sở gồm một cơ sở của $V^G$ rồi đến một cơ sở của $\ker\rho(e)$, ma trận của nó là ma trận chéo với $\dim V^G$ số một rồi đến các số không. Vậy $\operatorname{tr}\rho(e) = \dim V^G$, như một phần tử của $k$. Vết là tuyến tính, nên $\operatorname{tr}\rho(e) = \frac{1}{|G|}\sum_g \operatorname{tr}\rho(g)$. Trong đặc số $0$, số nguyên $\dim V^G$ được xác định bởi ảnh của nó trong $k$.
:::

::: lean prop:msk-invariants-dim
:::

Trong đặc số $p \nmid |G|$, cùng chứng minh ấy cho công thức dưới dạng một đẳng thức trong $k$, nên nó chỉ cho $\dim V^G$ theo mod $p$. Hàm $g \mapsto \operatorname{tr}\rho(g)$ là đặc trưng của $\rho$, và đây là lần đầu nó xuất hiện trong cuốn sách. Chương 3 chứng minh rằng nó xác định $V$ sai khác một tương đương trên $\mathbb{C}$.

Với một biểu diễn hoán vị, $\operatorname{tr}\rho(g)$ là số $|X^g|$ các điểm mà $g$ giữ nguyên, và $\dim V^G$ là số quỹ đạo theo @ex:msk-permutation-average. Vậy @eq:msk-invariants-dim trở thành
$$ |X/G| = \frac{1}{|G|}\sum_{g \in G} |X^g| , $$
và đây là bổ đề Burnside, A3, @thm:act-burnside.

::: example ex:msk-count-invariants (Các bất biến của tam giác)
Mặt phẳng $V$ của tam giác có các vết $2, -1, -1, 0, 0, 0$ tại $1, r, r^2, s_1, s_2, s_3$. Vết của một tích Kronecker là tích các vết, nên $V \otimes V$ có các vết $4, 1, 1, 0, 0, 0$, và $V \otimes V \otimes V$ có các vết $8, -1, -1, 0, 0, 0$. Theo @eq:msk-invariants-dim,
$$ \dim V^G = \frac{2 - 1 - 1}{6} = 0, \qquad \dim(V \otimes V)^G = \frac{4 + 1 + 1}{6} = 1, \qquad \dim(V^{\otimes 3})^G = \frac{8 - 1 - 1}{6} = 1 . $$
Bất biến trong $V \otimes V$ đến từ tích trong của mặt phẳng, mà mọi phép đối xứng đều giữ nguyên.
:::

Cách đếm tương tự dùng được cho các ánh xạ đan xen. Theo @thm:rgal-hom-invariants, $\operatorname{Hom}_G(V, W) = \operatorname{Hom}(V, W)^G$, và theo @exr:rgal-dual-tensor-hom, vết của $g$ trên $\operatorname{Hom}(V, W)$ là $\operatorname{tr}\sigma(g) \operatorname{tr}\rho(g^{-1})$. Vậy trong đặc số $0$,
$$ \dim\operatorname{Hom}_G(V, W) = \frac{1}{|G|}\sum_{g \in G} \operatorname{tr}\sigma(g)\operatorname{tr}\rho(g^{-1}) . $$ {#eq:msk-hom-dim}
Với mặt phẳng của tam giác, $\dim\operatorname{End}_G(V) = (4 + 1 + 1)/6 = 1$, đúng như bổ đề Schur dự đoán cho một biểu diễn bất khả quy trên $\mathbb{C}$.

## Tính các bất biến

::: algorithm alg:msk-average (Toán tử lấy trung bình)
Đầu vào: các ma trận $\rho(g)$ với mọi $g \in G$, trên $\mathbb{Q}$ hoặc trên $\mathbb{F}_p$ với $p \nmid |G|$. Đầu ra: ma trận của $\rho(e)$.

1. Cộng các ma trận $\rho(g)$ lại.
2. Nhân tổng với $1/|G|$.
3. Trả về kết quả. Các cột của nó sinh ra $V^G$, và sau đó `Rank` cho $\dim V^G$ bằng phép khử hàng.
:::

Đầu ra đúng nhờ ba tính chất của $e$. Chi phí là $|G|n^2$ phép cộng và một lần khử hàng.

```go file=examples/A8/maschke/maschke.go region=average
e := zeros(n, n)
for _, M := range mats {
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            e[i][j].Add(e[i][j], big.NewRat(int64(M[i][j]), 1))
        }
    }
}
for i := range e {
    for j := range e[i] {
        e[i][j] = norm(e[i][j].Mul(e[i][j], c), p)
    }
}
```

Các phép kiểm thử dựng các ma trận của $V$, $V \otimes V$ và $V^{\otimes 3}$ cho mặt phẳng của tam giác bằng tích Kronecker, và tìm được các hạng $0, 1, 1$. Trên $\mathbb{F}_5$ và $\mathbb{F}_7$, ma trận lấy trung bình của mặt phẳng cũng có hạng $0$. Với $6$ cạnh của tứ diện, hạng bằng $1$. Các phép kiểm thử cũng lấy trung bình các ma trận $g \mapsto \rho(g) \otimes \rho(g^{-1})^{\mathsf{T}}$ trên $\operatorname{Hom}(V, V)$ cho các cạnh, và tìm được $\dim\operatorname{End}_G(V) = 3$, điều mà @sec:msk-isotypic giải thích.

::: check chk:msk-averaging
1. Tìm $\rho(e)$ cho biểu diễn dấu của $S_3$, với $\operatorname{char} k = 0$.
2. Cho $S_4$ tác động lên $12$ cặp $(i, P)$, trong đó $i \in \{1, 2, 3, 4\}$ và $P$ là một trong $3$ cách chia $\{1, 2, 3, 4\}$ thành hai cặp. Tại $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ và $(1\ 2\ 3\ 4)$, số cặp được giữ nguyên lần lượt là $12$, $2$, $0$, $0$ và $0$. Có bao nhiêu quỹ đạo?
3. Vì sao $\rho(e) = 0$ với mọi biểu diễn bất khả quy không tầm thường trên $\mathbb{C}$?
:::
