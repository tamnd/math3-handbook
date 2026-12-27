---
title: "Giải thức"
source: content/N15-several-complex-variables/09-coherent-sheaves/08-ochr-syzygies.md
source_hash: "3b00bd99"
translator: agent
reviewed_by: ""
---

Một môđun hữu hạn sinh $M$ trên $\mathcal{O}_n$ có các phần tử sinh, các phần tử sinh có các quan hệ, và các quan hệ lại tạo thành một môđun hữu hạn sinh. Ta có thể tiếp tục, và điều này cho một dãy khớp

$$ \cdots \longrightarrow F_2 \xrightarrow{\ d_2\ } F_1 \xrightarrow{\ d_1\ } F_0 \longrightarrow M \longrightarrow 0 , \qquad F_i = \mathcal{O}_n^{p_i} , $$ {#eq:ochr-free-resolution}

gọi là một *giải thức tự do* của $M$. Ta chỉ ra rằng nó dừng sau $n$ bước nếu mỗi danh sách phần tử sinh là ngắn nhất có thể. Lý do là có một cách thứ hai để tính các số $p_i$, bằng một giải thức của $\mathbb{C}$ thay cho giải thức của $M$.

*Giải thức của $\mathbb{C}$.* Ta xem $\mathbb{C} = \mathcal{O}_n/\mathfrak{m}_n$ là một môđun. Vành $\mathcal{O}_n/(z_1, \dots, z_i) \cong \mathcal{O}_{n - i}$ không có ước của không, và $z_{i + 1}$ khác $0$ trong vành này. Vậy phép nhân với $z_{i + 1}$ là đơn ánh trên vành này với $i = 0, \dots, n - 1$: các tọa độ tạo thành một *dãy chính quy*. Theo @thm:exto-koszul-regular, [[koszul-complex|phức Koszul]] $K(z_1, \dots, z_n)$ là một giải thức tự do của $\mathbb{C}$. Môđun bậc $i$ của phức này có hạng $\binom{n}{i}$, nên độ dài của nó là $n$. Với $n = 2$, đó là

$$ 0 \longrightarrow \mathcal{O}_2 \xrightarrow{\ \binom{-w}{z}\ } \mathcal{O}_2^2 \xrightarrow{\ (z, \, w)\ } \mathcal{O}_2 \longrightarrow \mathbb{C} \longrightarrow 0 . $$ {#eq:ochr-koszul-two}

@fig:ochr-koszul đếm các đơn thức. Ở bậc $m \ge 1$, môđun bên phải có $m + 1$ đơn thức, môđun ở giữa có $2m$ đơn thức, vì các phần tử $z$ và $w$ của ma trận làm bậc tăng thêm một, và môđun bên trái có $m - 1$ đơn thức. Tổng với dấu là $(m - 1) - 2m + (m + 1) = 0$, đúng như phải có trong một dãy khớp.

::: figure fig:ochr-koszul {fig=n15-ochr-koszul width=1.0 panels=2}
Phức Koszul với $n = 2$. Bên trái: các đơn thức $z^iw^j$. Các bội của $z$ và các bội của $w$ có phần chung là các bội của $zw$. Bên phải: số các đơn thức bậc $m$ trong ba môđun, với $m = 3$.
:::

::: theorem thm:ochr-syzygies (Định lý syzygy của Hilbert cho các mầm) {lean="none: dựa trên thm:exto-tor-balance và thm:exto-koszul-regular"}
Cho $M$ là một môđun hữu hạn sinh trên $\mathcal{O}_n$. Khi đó $M$ có một giải thức tự do
$$ 0 \longrightarrow \mathcal{O}_n^{p_n} \longrightarrow \dots \longrightarrow \mathcal{O}_n^{p_1} \longrightarrow \mathcal{O}_n^{p_0} \longrightarrow M \longrightarrow 0 $$ {#eq:ochr-short-resolution}
có độ dài nhiều nhất là $n$, với $p_i = \dim_{\mathbb{C}} \operatorname{Tor}_i(M, \mathbb{C})$. Với $M = \mathbb{C}$, không có giải thức tự do nào ngắn hơn $n$.
:::

::: proof
*Một giải thức với các danh sách ngắn.* Đặt $p_0 = \dim M/\mathfrak{m}_nM$. Theo @cor:jrad-lift-generators, có một đồng cấu toàn ánh từ $F_0 = \mathcal{O}_n^{p_0}$ lên $M$, và đồng cấu này là đẳng cấu modulo $\mathfrak{m}_n$. Vậy hạt nhân $M_1$ của nó là môđun con của $\mathfrak{m}_nF_0$. Vành này là vành Noether, nên $M_1$ hữu hạn sinh theo @prop:noeth-fg-module. Ta tiếp tục với $M_1$ thay cho $M$, và cứ như vậy. Điều này cho @eq:ochr-free-resolution, trong đó $d_i(F_i) \subseteq \mathfrak{m}_nF_{i - 1}$ với mọi $i \ge 1$.

*Cách thứ nhất để tính Tor.* Trong phức $F_\bullet \otimes \mathbb{C}$, với các môđun $\mathbb{C}^{p_i}$, mọi vi phân đều bằng $0$. Vậy $\operatorname{Tor}_i(M, \mathbb{C}) \cong \mathbb{C}^{p_i}$.

*Cách thứ hai.* Theo @thm:exto-tor-balance, ta có thể dùng một giải thức tự do của $\mathbb{C}$. Với phức Koszul $K$, ta được $\operatorname{Tor}_i(M, \mathbb{C}) \cong H_i(M \otimes K)$. Môđun này bằng $0$ với $i > n$, vì $K$ có độ dài $n$. Do đó $p_i = 0$ với $i > n$.

*Môđun $\mathbb{C}$.* Các phần tử của các ma trận vi phân của $K$ là $0$ và $\pm z_j$. Vậy $\operatorname{Tor}_n(\mathbb{C}, \mathbb{C}) \cong \mathbb{C}^{\binom{n}{n}} = \mathbb{C}$. Từ một giải thức tự do của $\mathbb{C}$ có độ dài nhỏ hơn $n$, ta sẽ được $\operatorname{Tor}_n(\mathbb{C}, \mathbb{C}) = 0$.
:::

Đối với các bó mạch lạc, giải thức tại một điểm cũng là giải thức ở gần điểm đó.

::: corollary cor:ochr-resolution (Giải thức của các bó mạch lạc) {lean="none: dựa trên thm:ochr-syzygies và cor:ochr-calculus"}
Cho $\mathcal{F}$ là một bó mạch lạc trên một đa tạp phức có số chiều $n$. Mỗi điểm $a$ có một lân cận $U$ với một dãy khớp
$$ 0 \longrightarrow \mathcal{O}_U^{p_n} \longrightarrow \dots \longrightarrow \mathcal{O}_U^{p_1} \longrightarrow \mathcal{O}_U^{p_0} \longrightarrow \mathcal{F}|_U \longrightarrow 0 . $$ {#eq:ochr-sheaf-resolution}
:::

::: proof
Ta lấy @eq:ochr-short-resolution với $M = \mathcal{F}_a$. Dãy này có hữu hạn ma trận, các phần tử của chúng chỉnh hình ở gần $a$, và các phần tử sinh của $\mathcal{F}_a$ là các lát cắt ở gần $a$. Vậy ta có các đồng cấu bó trên một lân cận của $a$. Hợp của hai đồng cấu liên tiếp bằng $0$ tại $a$, nên bằng $0$ ở gần $a$. Tại mỗi vị trí, thương của hạt nhân cho ảnh là một bó mạch lạc theo @cor:ochr-calculus. Thớ của bó này tại $a$ bằng $0$. Theo phần 2 của @lem:ochr-near, bó này bằng $0$ ở gần $a$.
:::

::: example ex:ochr-resolution (Iđêan của ba đơn thức)
Cho $I = (z^2, zw, w^2) \subseteq \mathcal{O}_2$. Theo @eq:ochr-triple, các quan hệ của các phần tử sinh được sinh bởi $(w, -z, 0)$ và $(0, w, -z)$. Giữa hai quan hệ này không có quan hệ nào: từ $g \cdot (w, -z, 0) + h \cdot (0, w, -z) = 0$, ta được $g = 0$ và $h = 0$. Vậy
$$ 0 \longrightarrow \mathcal{O}_2^2 \xrightarrow{\ \begin{pmatrix} w & 0 \\ -z & w \\ 0 & -z \end{pmatrix}\ } \mathcal{O}_2^3 \xrightarrow{\ (z^2, \, zw, \, w^2)\ } \mathcal{O}_2 \longrightarrow \mathcal{O}_2/I \longrightarrow 0 $$ {#eq:ochr-three-monomials}
là một giải thức với các hạng $1, 3, 2$. Ba định thức con cỡ 2 của ma trận là $w^2$, $-zw$ và $z^2$, tức là, sai khác dấu, lại chính là các phần tử sinh. Các phần tử của mọi ma trận đều thuộc $\mathfrak{m}_2$. Vậy $\operatorname{Tor}_i(\mathcal{O}_2/I, \mathbb{C})$ có số chiều lần lượt là $1$, $3$, $2$ với $i = 0, 1, 2$.

*Các con số một lần nữa.* Chương trình đếm các quan hệ ở mỗi bậc bằng đại số tuyến tính. Các tích của các phần tử sinh với 2 đơn thức bậc 1 cho $3 \cdot 2 = 6$ vectơ, viết theo 4 đơn thức bậc 3. Hạng là 4, nên có $6 - 4 = 2$ quan hệ tuyến tính. Chương trình không tìm thấy quan hệ mới nào ở các bậc đến 6.
:::

Trong chương trình, một quan hệ bậc $e$ là một vectơ gồm các đa thức thuần nhất. Hàm sau đây đếm các quan hệ không phải là tổ hợp của các quan hệ có bậc nhỏ hơn.

```go file=examples/N15/syzygies/syzygies.go region=betti
// Syzygies finds generators of the relations between the vectors g[i] of
// degree deg[i], in n variables and in all degrees up to max.
func Syzygies(n int, g []Vec, deg []int, max int) (rel []Vec, rdeg []int) {
    for d := 0; d <= max; d++ {
        old := &Space{} // the multiples of the relations of smaller degree
        for i, r := range rel {
            for _, m := range Monomials(n, d-rdeg[i]) {
                old.Add(r.Times(m), Vec{})
            }
        }
        all, _ := Kernel(n, g, deg, d)
        for _, r := range all {
            if old.Add(r, Vec{}) {
                rel, rdeg = append(rel, r), append(rdeg, d)
            }
        }
    }
    return rel, rdeg
}
```

Ở ngoài gốc tọa độ, bó $\mathcal{O}/\mathcal{I}$ với các phần tử sinh ở trên bằng $0$, và các hạng thỏa mãn $1 - 3 + 2 = 0$. Nói chung, tổng $p_0 - p_1 + p_2 - \dots$ là hạng của $\mathcal{F}$ tại các điểm mà ở đó nó tự do địa phương.

::: check chk:ochr-syzygies
1. Cho $f \in \mathcal{O}_n$ với $f \ne 0$ và $f(0) = 0$. Tìm giải thức của $\mathcal{O}_n/(f)$ và các số $p_i$.
2. Với $n = 1$, định lý nói rằng các quan hệ của hữu hạn mầm thuộc $\mathcal{O}_1$ tạo thành một môđun tự do. Vì sao điều này đúng mà không cần định lý?
:::
