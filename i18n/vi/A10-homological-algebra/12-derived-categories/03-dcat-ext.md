---
title: "Phạm trù abel ở bên trong"
source: content/A10-homological-algebra/12-derived-categories/03-dcat-ext.md
source_hash: "b904b16a"
translator: agent
reviewed_by: ""
---

## Các vật ở bậc 0

Mỗi vật $A$ của $\mathcal{A}$ là một phức có một số hạng $A$ ở bậc $0$. Phạm trù mới không thay đổi các cấu xạ giữa những vật như vậy.

::: theorem thm:dcat-embedding (Phạm trù abel ở bậc 0)
Hàm tử $\mathcal{A} \to \mathsf{D}(\mathcal{A})$ đặt một vật vào bậc $0$ là đầy và trung thành. Một phức $X$ đẳng cấu với một vật trong ảnh của nó đúng khi $H^i(X) = 0$ với mọi $i \neq 0$, và khi đó $X \cong H^0(X)$.
:::

::: proof
Hàm tử $H^0$ gửi $Q(f)$ đến $f$ với $f\colon A \to B$ trong $\mathcal{A}$. Vậy hàm tử là trung thành. Với phần còn lại, cho $A \xleftarrow{s} W \xrightarrow{g} B$ là một mái. Vì $H^i(W) \cong H^i(A) = 0$ với $i > 0$, phép nhúng $\tau^{\le 0}W \to W$ là một tựa đẳng cấu, và ta có thể thay $W$ bằng $\tau^{\le 0}W$. Vậy cho $W^i = 0$ với $i > 0$. Một cấu xạ từ $W$ đến một vật ở bậc $0$ là một cấu xạ $W^0 \to B$ bằng $0$ trên ảnh của $d^{-1}$. Vậy nó phân tích qua cấu xạ chính tắc $c\colon W \to W^0/\operatorname{im} d^{-1} = H^0(W)$. Cho $s = \bar{s}c$ và $g = \bar{g}c$. Khi đó $\bar{s} = H^0(s)$ là một đẳng cấu của $\mathcal{A}$, và $c$ là một tựa đẳng cấu. Vậy $Q(g)Q(s)^{-1} = Q(\bar{g}\bar{s}^{-1})$, và hàm tử là đầy.

Nếu $H^i(X) = 0$ với $i \neq 0$, thì $X \leftarrow \tau^{\le 0}X \to H^0(X)$ là các tựa đẳng cấu theo @prop:chcx-truncation.
:::

::: lean thm:dcat-embedding
:::

Vậy ta viết $A$ cho một vật và cho phức của nó. Giữa $A$ và một vật đã dịch chuyển $B[n]$ có thể có những cấu xạ mới, và ta đã biết chúng.

## Ext là các cấu xạ

::: theorem thm:dcat-ext (Ext là một nhóm cấu xạ)
Cho $\mathcal{A}$ có đủ vật nội xạ hoặc đủ vật xạ ảnh, và cho $A$ và $B$ là các vật.

1. Với mọi $n$ có một đẳng cấu, tự nhiên theo $A$ và $B$,
$$ \operatorname{Ext}^n(A, B) \cong \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(A, B[n]) , $$ {#eq:dcat-ext}
trong đó vế trái bằng $0$ với $n < 0$. Nếu $\varepsilon\colon P \to A$ là một giải thức xạ ảnh, lớp của $h\colon P \to B[n]$ đi đến $Q(h)Q(\varepsilon)^{-1}$. Nếu $\eta\colon B \to I$ là một giải thức nội xạ, lớp của $g\colon A \to I[n]$ đi đến $Q(\eta[n])^{-1}Q(g)$.
2. Tích Yoneda của $\alpha \in \operatorname{Ext}^p(A, B)$ và $\beta \in \operatorname{Ext}^q(B, C)$ đi đến hợp thành $A \xrightarrow{\alpha} B[p] \xrightarrow{\beta[p]} C[p + q]$.
3. Cho $\xi\colon 0 \to B \to E \to A \to 0$ là khớp, với lớp $c(\xi)$ của Chương 5. Cấu xạ $h\colon A \to B[1]$ của tam giác @eq:dcat-triangle của nó là $-c(\xi)$.
:::

::: proof
*Phần 1.* Cho $P \to A$ là một giải thức xạ ảnh. Theo @cor:resl-complex-projective mọi cấu xạ từ $P$ đến một phức acyclic đều đồng luân với $0$. Vậy @prop:dcat-hom áp dụng được, và cùng với @thm:exto-ext-balance
$$ \operatorname{Ext}^n(A, B) \cong \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, B[n]) \cong \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(P, B[n]) \cong \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(A, B[n]) . $$
Đẳng cấu cuối là phép hợp thành với $Q(\varepsilon)^{-1}$. Với một giải thức nội xạ, ta dùng @lem:resl-acyclic-maps và $\operatorname{Ext}^n(A, B) = \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(A, I[n])$ theo cùng cách. Nếu cả hai giải thức tồn tại, tính cân bằng đồng nhất $h$ với $g$ khi $g\varepsilon$ đồng luân với $\eta[n]h$. Khi đó $Q(\eta[n])^{-1}Q(g) = Q(h)Q(\varepsilon)^{-1}$, nên cả hai quy tắc cho cùng một đẳng cấu. Nó là tự nhiên vì $\varepsilon$ và $\eta$ là tự nhiên sai khác một đồng luân.

*Phần 2.* Cho $P \to A$ và $P' \to B$ là các giải thức xạ ảnh. Tích được định nghĩa bằng một cấu xạ $\tilde{\alpha}\colon P \to P'[p]$ trên $\alpha$ và $\beta\colon P' \to C[q]$, là lớp của $\beta[p]\tilde{\alpha}$. Trong $\mathsf{D}(\mathcal{A})$ các giải thức là các đẳng cấu, và $\tilde{\alpha}$ trở thành $\alpha$. Nếu $\mathcal{A}$ chỉ có đủ vật nội xạ, tích được định nghĩa theo cách đối ngẫu. Lấy các giải thức nội xạ $J$ của $B$ và $I$ của $C$, một cấu xạ $\alpha\colon A \to J[p]$, và một cấu xạ $\tilde{\beta}\colon J \to I[q]$ trên $\beta$. Tích là lớp của $\tilde{\beta}[p]\alpha$, và lập luận cũng như vậy.

*Phần 3.* Cho $\varepsilon\colon P \to A$ là một giải thức xạ ảnh, $i\colon B \to E$ là phép nhúng, và cho $\lambda\colon P_0 \to E$ và $k\colon P_1 \to B$ như trong @lem:exto-class, nên $ik = \lambda d_1$ và $c(\xi) = -[k]$. Cặp $(k, \lambda)$ là một cấu xạ $P \to \operatorname{cone}(i)$. Hợp thành của nó với $\varphi\colon \operatorname{cone}(i) \to A$ là $\varepsilon$, và hợp thành của nó với $\pi\colon \operatorname{cone}(i) \to B[1]$ là $k$. Vậy $h = Q(\pi)Q(\varphi)^{-1} = Q(k)Q(\varepsilon)^{-1}$, tức là $[k] = -c(\xi)$.

Bây giờ cho $\mathcal{A}$ chỉ có đủ vật nội xạ. Cho $\eta\colon B \to I$ và $\eta'\colon A \to K$ là các giải thức nội xạ, và cho $p$ là cấu xạ $E \to A$. Theo @thm:resl-horseshoe, $E$ có một giải thức với các số hạng $I^j \oplus K^j$, vi phân $d(x, y) = (dx + \tau y, dy)$ và cấu xạ đầu tiên $e \mapsto (\mu e, \eta'pe)$, trong đó $\mu i = \eta$. Khi đó $d\mu + \tau\eta'p = 0$. Phần tử nâng $(0, \eta')$ của $1_A$ có đối bờ $\tau\eta'$, nên $c(\xi) = \delta(1_A) = -[g]$, trong đó $g\colon A \to I^1$ thỏa mãn $gp = d\mu$. Các ánh xạ $m(b, e) = \mu e$ trên $\operatorname{cone}(i)$ thỏa mãn $dm + md = \eta[1]\pi - g\varphi$, vì $d$ có dấu $-1$ trong $I[1]$. Vậy $Q(\eta[1])h = Q(g)$, và $h$ là $[g] = -c(\xi)$.
:::

::: lean thm:dcat-ext
:::

Dấu trong phần 3 đến từ thứ tự của các số hạng trong nón. Nó là $-1$ với mọi mở rộng, nên người ta thường bỏ nó đi. Trong cuốn sách này ta giữ nó, và nó phù hợp với $H^i(h) = -\delta$ cho các phức.

::: example ex:dcat-extension (Mở rộng cấp bốn)
Cho $P$ là phức $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ của @eq:dcat-four, với tựa đẳng cấu $\varepsilon\colon P \to \mathbb{Z}/2$, và cho $k\colon P \to \mathbb{Z}/2[1]$ là phép rút gọn modulo $2$ ở bậc $-1$. Mái
$$ \mathbb{Z}/2 \xleftarrow{\ \varepsilon\ } P \xrightarrow{\ k\ } \mathbb{Z}/2[1] $$ {#eq:dcat-roof-z4}
là cấu xạ $h$ của mở rộng $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$. Ở đây $\lambda\colon \mathbb{Z} \to \mathbb{Z}/4$ là phép rút gọn, và $\lambda(2) = 2$ là ảnh của $1$. Một đồng luân từ $k$ đến $0$ sẽ là một đồng cấu $s\colon \mathbb{Z} \to \mathbb{Z}/2$ với $2s = k$ sai khác dấu, và điều này là không thể. Vậy $h \neq 0$, theo @prop:dcat-hom. Nhưng $\mathbb{Z}/2$ và $\mathbb{Z}/2[1]$ có đối đồng điều ở các bậc khác nhau, nên $h$ bằng $0$ trên đối đồng điều. Nón của nó là $\mathbb{Z}/4[1]$, còn nón của cấu xạ không là $(\mathbb{Z}/2 \oplus \mathbb{Z}/2)[1]$ (@fig:dcat-extension).
:::

::: figure fig:dcat-extension {fig=a10-dcat-extension width=0.95}
Một mở rộng như một cấu xạ bậc $1$. Ba số hạng ở hàng trên là dãy khớp, và mũi tên từ $\mathbb{Z}/2$ đến $\mathbb{Z}/2[1]$ khép kín tam giác. Bên dưới là mái chính là mũi tên này, với phép rút gọn modulo $2$ ở các bậc $0$ và $-1$.
:::

Không có cấu xạ nào khác giữa các dịch chuyển của $\mathbb{Z}/2$ ngoài những cấu xạ này. $\operatorname{Hom}_{\mathsf{D}(\mathsf{Ab})}(\mathbb{Z}/2, \mathbb{Z}/2[n])$ có cấp $2$ với $n = 0$ và $n = 1$, và bằng $0$ với mọi $n$ khác. Đặc biệt $h[1]h = 0$, vì $\operatorname{Ext}^2_{\mathbb{Z}} = 0$. Trên vành $\mathbb{Z}/4$, nhóm $\operatorname{Ext}^n(\mathbb{Z}/2, \mathbb{Z}/2)$ có cấp $2$ với mọi $n \geq 0$, và $h[1]h \neq 0$ (@ex:dcat-z4-complex).

Một dãy khớp dài hơn $0 \to B \to X_{n-1} \to \cdots \to X_0 \to A \to 0$ cũng cho một mái $A \leftarrow X' \to B[n]$, trong đó $X'$ là phức $B \to X_{n-1} \to \cdots \to X_0$ với $X_0$ ở bậc $0$. Theo @lem:exto-yoneda-class nó là $\varepsilon_n c(X)$ với $\varepsilon_n = (-1)^{n(n+1)/2}$. Với các tam giác chỉ cần dấu $\varepsilon_1 = -1$.

## Tính các cấu xạ bằng máy

Cho $A$ là một phức bị chặn gồm các nhóm tự do hữu hạn sinh, và cho $B$ là một phức bất kỳ. Theo @prop:dcat-hom và @thm:chcx-hom-cohomology,
$$ \operatorname{Hom}_{\mathsf{D}(\mathsf{Ab})}(A, B[n]) = H^n \operatorname{Hom}^\bullet(A, B) . $$ {#eq:dcat-hom-machine}

::: algorithm alg:dcat-hom (Các cấu xạ giữa các phức nhóm tự do)
Đầu vào: các phức bị chặn $A$ và $B$ gồm các nhóm tự do hữu hạn sinh, cho bằng các ma trận của chúng, và nếu muốn thì thêm một số nguyên tố $\ell$. Đầu ra: nhóm các cấu xạ $A \to B[n]$ trong $\mathsf{D}(\mathsf{Ab})$ với mỗi $n$, hoặc số chiều của nó trong $\mathsf{D}(\mathbb{F}_\ell)$ cho các phức modulo $\ell$.

1. Lập các ma trận của $\operatorname{Hom}^\bullet(A, B)$ từ $df = d_Bf - (-1)^nfd_A$.
2. Trên $\mathbb{Z}$, tìm dạng chuẩn Smith của hai ma trận kề bậc $n$. Từ đó suy ra hạng và phần xoắn của $H^n$, như trong @alg:chcx-cohomology.
3. Trên $\mathbb{F}_\ell$, lấy số ma trận đơn vị cơ sở ở bậc $n$ trừ đi hạng của hai ma trận.
:::

```go file=examples/A10/dcat/dcat.go region=hom
// Morphisms returns the groups Hom(A, B[n]) of the derived category of
// abelian groups, for the degrees n in which they can be nonzero.
func Morphisms(a, b chcx.Complex) (map[int]chcx.Group, error) {
    return chcx.Cohomology(chcx.Hom(a, b))
}

// Dimensions returns the dimensions of the same spaces for the complexes
// modulo the prime p, in the derived category of the field with p elements.
func Dimensions(a, b chcx.Complex, p int64) map[int]int {
    h, dim := chcx.Hom(a, b), make(map[int]int)
    rank := 0 // of the differential into degree n
    for n := h.Low; n <= h.High(); n++ {
        r := chcx.RankMod(h.D(n), p)
        dim[n] = h.Dim(n) - r - rank
        rank = r
    }
    return dim
}
```

Với $A = B = P$ chương trình tìm được $\mathbb{Z}/2$ ở các bậc $0$ và $1$. Phép kiểm thử tính $\operatorname{Ext}^n(M, N)$ theo cách này cho các cặp nhóm hữu hạn sinh, và so sánh với các công thức của Chương 5.

::: check chk:dcat-ext
1. Vì sao mọi cấu xạ $A \to B[-1]$ trong $\mathsf{D}(\mathcal{A})$ đều bằng $0$ với các vật $A$ và $B$ của $\mathcal{A}$?
2. Cấu xạ $A \to B[1]$ nào ứng với một mở rộng chẻ ra?
3. Tìm nhóm các cấu xạ $\mathbb{Z}/6 \to \mathbb{Z}[1]$ trong $\mathsf{D}(\mathsf{Ab})$, và một mở rộng ứng với một phần tử sinh.
:::
