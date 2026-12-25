---
title: Phức và đồng điều
source: content/A6-modules/02-exact-sequences/07-exsq-homology.md
source_hash: "0571d557"
translator: agent
reviewed_by: ""
---

## Phức xích

Trong một dãy khớp, ảnh của mỗi ánh xạ là hạt nhân của ánh xạ tiếp theo. Thường thì ta chỉ biết ảnh nằm trong hạt nhân, và khoảng cách giữa chúng mang thông tin.

::: definition def:exsq-chain-complex (Phức xích và đồng điều)
Một **phức xích** $C$ gồm các $R$-môđun trái là một dãy các môđun và đồng cấu
$$ \cdots \to C_{k+1} \xrightarrow{d_{k+1}} C_k \xrightarrow{d_k} C_{k-1} \to \cdots $$
với $d_k d_{k+1} = 0$ với mọi $k$. Các ánh xạ $d_k$ là các *ánh xạ biên*. Vì $\operatorname{im} d_{k+1} \subseteq \ker d_k$, ta có thể lập thương
$$ H_k(C) = \ker d_k / \operatorname{im} d_{k+1}, $$ {#eq:exsq-homology}
gọi là **đồng điều của phức** $C$ ở bậc $k$. Một *ánh xạ xích* $f: A \to B$ giữa các phức là một họ các đồng cấu $f_k: A_k \to B_k$ với $d_k f_k = f_{k-1} d_k$ với mọi $k$.
:::

::: lean def:exsq-chain-complex
:::

Một phức là khớp tại $C_k$ khi và chỉ khi $H_k(C) = 0$. Một ánh xạ xích biến $\ker d_k$ vào $\ker d_k$ và $\operatorname{im} d_{k+1}$ vào $\operatorname{im} d_{k+1}$, nên nó cảm sinh một đồng cấu $H_k(f): H_k(A) \to H_k(B)$, với $H_k(f)[x] = [f_k(x)]$. Trong phần lớn các phức dưới đây, $C_k = 0$ với $k < 0$ và với $k$ lớn.

## Đường tròn và tam giác

Các phức đầu tiên đến từ các hình. Lấy tam giác với các đỉnh $v_0, v_1, v_2$, các cạnh $e_{01}, e_{02}, e_{12}$, trong đó $e_{ij}$ đi từ $v_i$ tới $v_j$, và một mặt $f$. Cho $C_0 = \mathbb{Z}^3$ với cơ sở là các đỉnh, $C_1 = \mathbb{Z}^3$ với cơ sở là các cạnh, và $C_2 = \mathbb{Z}$ với cơ sở $f$. Biên của một cạnh là điểm cuối trừ điểm đầu của nó, và biên của mặt là tổng các cạnh của nó, mỗi cạnh mang dấu theo hướng của nó khi đi quanh mặt:
$$ d_1(e_{ij}) = v_j - v_i, \qquad d_2(f) = e_{12} - e_{02} + e_{01}. $$ {#eq:exsq-triangle}
Khi đó $d_1 d_2(f) = (v_2 - v_1) - (v_2 - v_0) + (v_1 - v_0) = 0$, nên đây là một phức. @fig:exsq-triangle cho thấy tam giác và các ma trận của nó. Khi bỏ mặt đi, $C_2 = 0$, và phức này là *đường tròn*: ba cạnh và ba đỉnh của tam giác tạo thành một vòng kín.

::: figure fig:exsq-triangle {fig=a6-exsq-triangle width=0.9}
Tam giác với các đỉnh $v_0, v_1, v_2$, các cạnh $e_{ij}$ đi từ $v_i$ tới $v_j$ với $i < j$, và mặt $f$. Các ma trận biên của nó là $d_1(e_{ij}) = v_j - v_i$ và $d_2(f) = e_{12} - e_{02} + e_{01}$.
:::

::: proposition prop:exsq-circle-homology (Đường tròn và tam giác) {lean="none: đồng điều cần phức xích tế bào của đường tròn và các ánh xạ của nó, mà Lean chưa có"}
Đường tròn có $H_0 \cong \mathbb{Z}$ và $H_1 \cong \mathbb{Z}$, với $H_1$ sinh bởi lớp của vòng $z = e_{01} + e_{12} - e_{02}$. Tam giác đặc có $H_0 \cong \mathbb{Z}$, $H_1 = 0$ và $H_2 = 0$.
:::

::: proof
*Bậc 0.* Ảnh của $d_1$ được sinh bởi $v_1 - v_0$ và $v_2 - v_0$, vì $v_2 - v_1$ là hiệu của chúng. Ánh xạ $\varepsilon: \mathbb{Z}^3 \to \mathbb{Z}$, $\varepsilon(a v_0 + b v_1 + c v_2) = a + b + c$, là toàn ánh và triệt tiêu cả hai phần tử đó. Hạt nhân của nó là $\operatorname{im} d_1$: nếu $a + b + c = 0$ thì $a v_0 + b v_1 + c v_2 = b(v_1 - v_0) + c(v_2 - v_0)$. Vậy $H_0 = \mathbb{Z}^3 / \operatorname{im} d_1 \cong \mathbb{Z}$ trong cả hai phức.

*Bậc 1.* Cho $x = a e_{01} + b e_{02} + c e_{12}$. Khi đó $d_1(x) = -(a + b) v_0 + (a - c) v_1 + (b + c) v_2$, và nó bằng $0$ khi và chỉ khi $c = a$ và $b = -a$. Vậy $\ker d_1 = \mathbb{Z} z$. Với đường tròn, $\operatorname{im} d_2 = 0$ và $H_1 = \mathbb{Z} z \cong \mathbb{Z}$. Với tam giác, $d_2(f) = z$, nên $H_1 = 0$.

*Bậc 2.* Với tam giác, $d_2$ là đơn ánh, nên $H_2 = \ker d_2 = 0$.
:::

Phần tử sinh của $H_1$ của đường tròn là vòng đi quanh nó. Khi ta tô đặc tam giác, vòng này trở thành một biên, và lớp của nó mất đi. Đồng điều đếm các lỗ thủng theo cách này, và G5 Tôpô đại số xây dựng tiếp trên ý tưởng đó.

## Đồng điều từ dạng chuẩn Smith

Trên $\mathbb{Z}$, đồng điều của một phức gồm các môđun tự do hạng hữu hạn có thể đọc ra từ dạng chuẩn Smith của các ma trận của nó (A4, @thm:snf-smith).

::: proposition prop:exsq-homology-smith (Đồng điều từ dạng Smith) {lean="none: chứng minh cần dạng Smith của một ma trận như một tích với các ma trận khả nghịch, mà Mathlib không có"}
Cho $C$ là một phức với $C_k = \mathbb{Z}^{n_k}$, và gọi $r_k$ là hạng của $d_k$. Gọi $s_1, \dots, s_{r_{k+1}}$ là các phần tử khác không trên đường chéo của dạng chuẩn Smith của $d_{k+1}$. Khi đó
$$ H_k(C) \cong \mathbb{Z}^{\,n_k - r_k - r_{k+1}} \oplus \mathbb{Z}/s_1 \oplus \cdots \oplus \mathbb{Z}/s_{r_{k+1}}. $$ {#eq:exsq-homology-smith}
:::

::: proof
Ảnh của $d_k$ là một môđun con của $\mathbb{Z}^{n_{k-1}}$, nên nó tự do (@thm:snf-submodule-free), với hạng $r_k$. Dãy $0 \to \ker d_k \to C_k \to \operatorname{im} d_k \to 0$ kết thúc bằng một môđun tự do, nên nó chẻ ra (@prop:modh-free-splits): $C_k = \ker d_k \oplus W$ với $W \cong \mathbb{Z}^{r_k}$. Vì $\operatorname{im} d_{k+1} \subseteq \ker d_k$,
$$ C_k / \operatorname{im} d_{k+1} \cong H_k(C) \oplus \mathbb{Z}^{r_k}. $$
Dạng chuẩn Smith cho một cơ sở $e_1, \dots, e_{n_k}$ của $C_k$ sao cho $s_1 e_1, \dots, s_{r_{k+1}} e_{r_{k+1}}$ là một cơ sở của $\operatorname{im} d_{k+1}$. Theo @cor:snf-quotient-of-stacked, vế trái là $\mathbb{Z}/s_1 \oplus \cdots \oplus \mathbb{Z}/s_{r_{k+1}} \oplus \mathbb{Z}^{n_k - r_{k+1}}$. Ta so sánh hai vế nhờ @thm:snf-uniqueness. Phần xoắn của $H_k(C)$ là tổng của các $\mathbb{Z}/s_i$, và hạng của nó là $n_k - r_{k+1} - r_k$.
:::

Các phần tử $s_i = 1$ cho các hạng tử bằng không. Số $n_k - r_k - r_{k+1}$ là *số Betti* thứ $k$ của $C$.

::: algorithm alg:exsq-homology (Đồng điều của một phức gồm các ℤ-môđun tự do) {lean="none: chứng minh rằng phương pháp đúng dựa vào đồng điều từ dạng Smith, mà Lean chưa có"}
Đầu vào: các hạng $n_0, \dots, n_t$ và các ma trận nguyên của $d_1, \dots, d_t$, trong đó $d_k$ có $n_{k-1}$ hàng và $n_k$ cột. Đầu ra: số Betti và phần xoắn của mỗi $H_k$.

1. Kiểm tra các kích thước, và kiểm tra rằng $d_{k-1} d_k = 0$ với mỗi $k$.
2. Với mỗi $k$, tính dạng chuẩn Smith của $d_k$. Ghi lại hạng $r_k$ của nó và các phần tử đường chéo lớn hơn $1$ của nó.
3. Với mỗi $k$, trả về số Betti $n_k - r_k - r_{k+1}$, với $r_0 = r_{t+1} = 0$, và các phần tử của $d_{k+1}$ từ bước 2 làm phần xoắn của $H_k$.
:::

Các bước 2 và 3 trong `examples/A6/exact`, gói này gọi dạng chuẩn Smith của `examples/A4/smith`:

```go file=examples/A6/exact/exact.go region=homology
rank := make([]int, top+2) // rank[k] is the rank of d_k
torsion := make([][]int64, top+2)
for k := 1; k <= top; k++ {
    if dims[k] == 0 || dims[k-1] == 0 {
        continue // the zero map has rank 0
    }
    s := smith.Smith(smith.Int{}, smith.Ints(d[k-1]))
    rank[k] = s.Rank
    for _, t := range s.Diagonal() {
        if t.Cmp(big.NewInt(1)) > 0 {
            torsion[k] = append(torsion[k], t.Int64())
        }
    }
}
h := make([]Homology, top+1)
for k := 0; k <= top; k++ {
    h[k] = Homology{Betti: dims[k] - rank[k] - rank[k+1], Torsion: torsion[k+1]}
}
```

Các phép thử chạy với đường tròn, tam giác, và hai phức có một hoặc hai đỉnh: một mặt xuyến, với $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}^2$, $H_2 = \mathbb{Z}$, và một mặt phẳng xạ ảnh, với $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}/2$, $H_2 = 0$. @exr:exsq-compute-homology yêu cầu bạn tính các số này bằng tay. Một cặp ma trận với $d_1 d_2 \neq 0$ bị từ chối.

## Dãy khớp dài

Một dãy khớp ngắn của các phức là một cặp ánh xạ xích $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ sao cho $0 \to A_k \to B_k \to C_k \to 0$ là khớp với mọi $k$.

::: theorem thm:exsq-long-exact (Dãy khớp dài của đồng điều)
Một dãy khớp ngắn của các phức $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ cho một dãy khớp
$$ \cdots \to H_k(A) \to H_k(B) \to H_k(C) \xrightarrow{\ \delta\ } H_{k-1}(A) \to H_{k-1}(B) \to H_{k-1}(C) \to \cdots $$ {#eq:exsq-long-exact}
trong đó các ánh xạ không có tên là $H(f)$ và $H(g)$.
:::

::: proof
Với một phức $X$, ta viết $\bar X_k = X_k / \operatorname{im} d_{k+1}$ và $Z_{k-1} X = \ker d_{k-1}$. Ánh xạ $d_k$ triệt tiêu $\operatorname{im} d_{k+1}$ và có ảnh nằm trong $\ker d_{k-1}$, nên nó cảm sinh $\bar d_k: \bar X_k \to Z_{k-1} X$. Hạt nhân của nó là $\ker d_k / \operatorname{im} d_{k+1} = H_k(X)$, và đối hạt nhân của nó là $\ker d_{k-1} / \operatorname{im} d_k = H_{k-1}(X)$.

Bây giờ ta áp dụng bổ đề con rắn cho biểu đồ có các hàng
$$ \bar A_k \to \bar B_k \to \bar C_k \to 0 \quad \text{và} \quad 0 \to Z_{k-1} A \to Z_{k-1} B \to Z_{k-1} C $$
và các ánh xạ dọc $\bar d_k$. Các hình vuông giao hoán vì $f$ và $g$ là các ánh xạ xích. Hàng trên là khớp. Ánh xạ tới $\bar C_k$ là toàn ánh vì $g_k$ là toàn ánh. Nếu $g(b) \in \operatorname{im} d_{k+1}$, chẳng hạn $g(b) = d(g(b'))$, thì $g(b - d b') = 0$, nên $b - d b' = f(a)$, và lớp của $b$ là ảnh của lớp của $a$. Hàng dưới là khớp. Ánh xạ $f$ là đơn ánh, và nếu $b \in Z_{k-1} B$ có $g(b) = 0$, thì $b = f(a)$ với $f(da) = d f(a) = 0$, nên $da = 0$ và $a \in Z_{k-1} A$.

Theo @thm:exsq-snake, dãy
$$ H_k(A) \to H_k(B) \to H_k(C) \xrightarrow{\delta} H_{k-1}(A) \to H_{k-1}(B) \to H_{k-1}(C) $$
là khớp. Các ánh xạ giữa các hạt nhân và giữa các đối hạt nhân là các ánh xạ cảm sinh bởi $f$ và $g$. Các dãy ứng với $k$ và $k + 1$ chồng lên nhau ở ba số hạng, và gộp lại, chúng cho tính khớp tại mọi vị trí của @eq:exsq-long-exact.
:::

::: lean thm:exsq-long-exact
:::

Bốn bước của @sec:exsq-snake cho ta trực tiếp $\delta$. Với một lớp $[z] \in H_k(C)$, nâng $z$ lên $y \in B_k$, áp dụng $d$, rồi tìm $x \in A_{k-1}$ với $f(x) = d y$; khi đó $\delta[z] = [x]$. Dãy khớp dài là công cụ chính của đồng điều. @exr:exsq-mod-two dùng nó để tính đồng điều modulo $2$, và A10 chứng minh các phiên bản của nó cho Ext và Tor.

::: check chk:exsq-homology
1. Tính đồng điều của phức $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to 0$, với $C_1 = C_0 = \mathbb{Z}$.
2. Một phức có $n_0 = n_1 = n_2 = 2$, $d_1 = 0$ và $d_2 = \operatorname{diag}(2, 0)$. Tìm $H_0$, $H_1$ và $H_2$.
3. Vì sao một dãy khớp ngắn $0 \to A \to B \to C \to 0$, khi đọc như một phức, là một phức có đồng điều bằng không?
:::
