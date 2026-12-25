---
title: "Ext"
source: content/A10-homological-algebra/05-ext-tor/03-exto-ext.md
source_hash: "0b9dc5cc"
translator: agent
reviewed_by: ""
---

## Các hàm tử dẫn xuất của Hom

Cho $\mathcal{A}$ là một phạm trù abel có đủ vật nội xạ, ví dụ các môđun trái trên một vành $R$. Với một vật $M$, hàm tử $\operatorname{Hom}(M, -)$ là khớp trái (@thm:abc-hom-left-exact).

::: definition def:exto-ext (Hàm tử Ext)
**Hàm tử Ext** bậc $i$ là hàm tử dẫn xuất phải của $\operatorname{Hom}(M, -)$:
$$ \operatorname{Ext}_{\mathcal{A}}^i(M, N) = R^i\operatorname{Hom}(M, -)(N) = H^i(\operatorname{Hom}(M, I)) , $$ {#eq:exto-ext}
trong đó $N \to I$ là một giải thức nội xạ. Với các $R$-môđun ta viết $\operatorname{Ext}_R^i(M, N)$.
:::

::: lean def:exto-ext
:::

Vậy $\operatorname{Ext}^0(M, N) = \operatorname{Hom}(M, N)$. Theo @thm:drvf-long-exact một dãy khớp ngắn $0 \to N' \to N \to N'' \to 0$ cho
$$ 0 \to \operatorname{Hom}(M, N') \to \operatorname{Hom}(M, N) \to \operatorname{Hom}(M, N'') \xrightarrow{\ \delta\ } \operatorname{Ext}^1(M, N') \to \operatorname{Ext}^1(M, N) \to \cdots . $$ {#eq:exto-ext-long}
Một cấu xạ $M' \to M$ cho $\operatorname{Hom}(M, I) \to \operatorname{Hom}(M', I)$, nên $\operatorname{Ext}^i$ là một hàm tử phản biến của $M$. Cho $0 \to M' \to M \to M'' \to 0$ là khớp. Mỗi $\operatorname{Hom}(-, I^n)$ là khớp, nên $0 \to \operatorname{Hom}(M'', I) \to \operatorname{Hom}(M, I) \to \operatorname{Hom}(M', I) \to 0$ là một dãy khớp các phức. Nó cho dãy khớp dài thứ hai
$$ 0 \to \operatorname{Hom}(M'', N) \to \operatorname{Hom}(M, N) \to \operatorname{Hom}(M', N) \xrightarrow{\ \delta\ } \operatorname{Ext}^1(M'', N) \to \operatorname{Ext}^1(M, N) \to \cdots . $$ {#eq:exto-ext-long-first}

## Tính cân bằng và dấu

::: theorem thm:exto-ext-balance (Tính cân bằng của Ext) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $N \to I$ là một giải thức nội xạ, và cho $P \to M$ là một giải thức xạ ảnh. Khi đó
$$ \operatorname{Hom}(M, I) \to \operatorname{Hom}^\bullet(P, I) \leftarrow \operatorname{Hom}^\bullet(P, N) $$ {#eq:exto-ext-balance}
là các tựa đẳng cấu. Vậy $\operatorname{Ext}^i(M, N) \cong H^i(\operatorname{Hom}^\bullet(P, N)) = \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, N[i])$ với mọi $i$, tự nhiên theo $M$ và $N$, và các đẳng cấu giao hoán với cả hai cấu xạ $\delta$.
:::

::: proof
Theo @thm:chcx-hom-cohomology các nhóm đối đồng điều ở bậc $i$ là các nhóm lớp đồng luân
$$ \operatorname{Hom}_{\mathsf{K}}(M, I[i]) \to \operatorname{Hom}_{\mathsf{K}}(P, I[i]) \leftarrow \operatorname{Hom}_{\mathsf{K}}(P, N[i]) . $$
Phức $I[i]$ gồm các vật nội xạ và bị chặn dưới, và $P \to M$ là một tựa đẳng cấu. Vậy ánh xạ thứ nhất là song ánh (@prop:resl-qis-hom). Cấu xạ $N[i] \to I[i]$ là một tựa đẳng cấu, và $P$ gồm các vật xạ ảnh và bị chặn trên. Vậy ánh xạ thứ hai là song ánh (@cor:resl-complex-projective).

Các cấu xạ nâng của các cấu xạ của $M$ và $N$ tác động lên cả ba phức, nên các ánh xạ là tự nhiên. Với $\delta$ thứ nhất, chọn các giải thức nội xạ của $N'$, $N$, $N''$ lập thành một dãy khớp các phức (@thm:resl-horseshoe). Với cấu xạ thứ hai, chọn các giải thức xạ ảnh theo cách này. Khi đó @eq:exto-ext-balance trở thành một cặp cấu xạ giữa các dãy khớp ngắn các phức, và @prop:lexh-natural áp dụng được.
:::

Phức $\operatorname{Hom}^\bullet(P, N)$ có các số hạng $\operatorname{Hom}(P_n, N)$, và theo @eq:chcx-hom-complex vi phân của nó là
$$ d(f) = (-1)^{n+1} f d \qquad \text{với } f \in \operatorname{Hom}(P_n, N) . $$ {#eq:exto-ext-sign}
Nhiều cuốn sách bỏ dấu này và dùng $f \mapsto fd$. Các đối chu trình và các đối bờ không đổi, nên các nhóm không đổi. Nhưng các cấu xạ $\delta$ thay đổi. Một đẳng cấu từ phức không có dấu đến phức có dấu là
$$ f \mapsto \varepsilon_n f, \qquad \varepsilon_n = (-1)^{n(n+1)/2} , $$ {#eq:exto-epsilon}
vì $\varepsilon_{n+1} = (-1)^{n+1}\varepsilon_n$. Các dấu $\varepsilon_0, \varepsilon_1, \dots$ là $+, -, -, +, +, -, -, \dots$.

Nếu $\mathcal{A}$ có đủ vật xạ ảnh và không có đủ vật nội xạ, ta định nghĩa $\operatorname{Ext}^i(M, N)$ là $H^i(\operatorname{Hom}^\bullet(P, N))$. Nếu nó có đủ cả hai, định lý nói rằng hai định nghĩa trùng nhau.

::: example ex:exto-opening (Câu hỏi mở đầu)
Giải thức $\mathbb{Z} \xrightarrow{n} \mathbb{Z}$ của $\mathbb{Z}/n$ cho với mọi nhóm abel $B$
$$ \operatorname{Hom}(\mathbb{Z}/n, B) = {}_nB, \qquad \operatorname{Ext}^1(\mathbb{Z}/n, B) = B/nB, \qquad \operatorname{Ext}^i(\mathbb{Z}/n, B) = 0 \ \text{ với } i \geq 2 . $$ {#eq:exto-ext-cyclic}
Vậy $\operatorname{Ext}^1(\mathbb{Z}/4, \mathbb{Z}) = \mathbb{Z}/4$. Trong @eq:exto-ext-long với $M = \mathbb{Z}/4$ và dãy @eq:exto-opening, đối hạt nhân của $\operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}) \to \operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}/6)$ là hạt nhân của $6$ trên $\operatorname{Ext}^1(\mathbb{Z}/4, \mathbb{Z})$. Đây là tập $\{0, 2\}$ trong $\mathbb{Z}/4$.
:::

Với $m, n \geq 1$ đặt $d = \gcd(m, n)$. Theo @prop:exto-tor-z và @eq:exto-ext-cyclic cả bốn nhóm của $\mathbb{Z}/m$ và $\mathbb{Z}/n$ đều đẳng cấu với $\mathbb{Z}/d$: tích tensor, $\operatorname{Tor}_1$, $\operatorname{Hom}$ và $\operatorname{Ext}^1$. Điều tương tự đúng với mọi nhóm abel hữu hạn, vì cả bốn hàm tử giao hoán với các tổng trực tiếp hữu hạn. Nó không đúng với $\mathbb{Z}$.

::: algorithm alg:exto-abelian (Tor và Ext của các nhóm abel hữu hạn sinh)
Đầu vào: các ma trận nguyên có các cột là các quan hệ của $A$ và của $B$. Đầu ra: $A \otimes B$, $\operatorname{Tor}_1(A, B)$, $\operatorname{Hom}(A, B)$ và $\operatorname{Ext}^1(A, B)$.

1. Tìm các hạng tự do $a$, $b$ và các nhân tử bất biến $m_i$ của $A$ và $n_j$ của $B$ từ các dạng chuẩn Smith.
2. Cho $T$ là danh sách mọi $\gcd(m_i, n_j)$, $S_A$ là danh sách $b$ bản sao của mỗi $m_i$, và $S_B$ là danh sách $a$ bản sao của mỗi $n_j$.
3. Trả về các cặp gồm một hạng và một danh sách: $(ab,\ T \cup S_A \cup S_B)$, $(0, T)$, $(ab,\ T \cup S_B)$ và $(0,\ T \cup S_A)$.
:::

```go file=examples/A10/exto/abelian.go region=abelian
// Functors returns A tensor B, Tor_1(A, B), Hom(A, B) and Ext^1(A, B).
func Functors(a, b Group) (tensor, tor, hom, ext Group) {
    var t []int64
    for _, m := range a.Torsion {
        for _, n := range b.Torsion {
            if d := gcd(m, n); d > 1 {
                t = append(t, d)
            }
        }
    }
    sa := slices.Repeat(a.Torsion, b.Rank)
    sb := slices.Repeat(b.Torsion, a.Rank)
    free := a.Rank * b.Rank
    return Group{free, slices.Concat(t, sa, sb)}, Group{0, t},
        Group{free, slices.Concat(t, sb)}, Group{0, slices.Concat(t, sa)}
}
```

Cả bốn hàm tử cộng tính theo cả hai biến, nên trường hợp các nhóm cyclic chứng minh thuật toán.

## Ext và chiều xạ ảnh

::: proposition prop:exto-dimension (Chiều và việc Ext triệt tiêu) {lean="none: thư viện này chưa phát biểu tiêu chuẩn chỉ dùng một bậc"}
Cho $M$ và $N$ là các môđun, và $n \geq 0$.

1. $\operatorname{pd} M \leq n$ đúng khi $\operatorname{Ext}_R^{n+1}(M, X) = 0$ với mọi môđun $X$. Khi đó $\operatorname{Ext}_R^i(M, X) = 0$ với mọi $i > n$.
2. $\operatorname{id} N \leq n$ đúng khi $\operatorname{Ext}_R^{n+1}(X, N) = 0$ với mọi môđun $X$. Khi đó $\operatorname{Ext}_R^i(X, N) = 0$ với mọi $i > n$.
:::

::: proof
Một giải thức xạ ảnh của $M$ có độ dài không quá $n$ cho $\operatorname{Ext}_R^i(M, X) = 0$ với $i > n$, theo @thm:exto-ext-balance. Ngược lại, cho $\operatorname{Ext}_R^{n+1}(M, X) = 0$ với mọi $X$, và cho $\Omega_n$ và $\Omega_{n+1}$ là các syzygy của $M$ trong một giải thức xạ ảnh $P$. Phép dịch chuyển số chiều (@prop:drvf-shifting) cho hàm tử $\operatorname{Hom}(-, X)$ cho $\operatorname{Ext}_R^1(\Omega_n, X) \cong \operatorname{Ext}_R^{n+1}(M, X) = 0$. Lấy $X = \Omega_{n+1}$. Theo @eq:exto-ext-long-first ánh xạ $\operatorname{Hom}(P_n, \Omega_{n+1}) \to \operatorname{Hom}(\Omega_{n+1}, \Omega_{n+1})$ là toàn ánh. Vậy đồng nhất của $\Omega_{n+1}$ mở rộng được lên $P_n$, và $0 \to \Omega_{n+1} \to P_n \to \Omega_n \to 0$ chẻ ra. Do đó $\Omega_n$ là xạ ảnh, và $\operatorname{pd} M \leq n$ theo @thm:resl-syzygy.

Phần 2 là khẳng định đối ngẫu, với một giải thức nội xạ của $N$.
:::

::: corollary cor:exto-pid (Ext trên một miền iđêan chính) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $R$ là một miền iđêan chính. Khi đó $\operatorname{Ext}_R^i(M, N) = 0$ với mọi $i \geq 2$ và mọi môđun, và mỗi môđun con của một môđun xạ ảnh là xạ ảnh.
:::

::: proof
Nhúng $N$ vào một môđun nội xạ $I^0$. Môđun này chia được, nên thương $I^0/N$ của nó chia được, và là nội xạ theo @thm:injf-pid-divisible. Vậy $\operatorname{id} N \leq 1$, điều này cho khẳng định thứ nhất. Cho $K$ là một môđun con của một môđun xạ ảnh $P$. Theo @eq:exto-ext-long-first, $\operatorname{Ext}_R^1(K, X) \cong \operatorname{Ext}_R^2(P/K, X) = 0$ với mọi $X$. Vậy $\operatorname{pd} K \leq 0$.
:::

## Một nhóm Ext lớn

Với một nhóm hữu hạn sinh $A$, nhóm $\operatorname{Ext}^1(A, \mathbb{Z})$ là hữu hạn. Với $\mathbb{Q}$ nó rất lớn.

::: proposition prop:exto-ext-q-z (Ext của các số hữu tỉ và các số nguyên) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Có một dãy khớp $0 \to \mathbb{Q} \to \operatorname{Hom}(\mathbb{Q}, \mathbb{Q}/\mathbb{Z}) \to \operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Q}, \mathbb{Z}) \to 0$. Nhóm $\operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Q}, \mathbb{Z})$ là một không gian vectơ trên $\mathbb{Q}$ có lực lượng continuum. Vậy nó đẳng cấu với nhóm $\mathbb{R}$.
:::

::: proof
Dãy này là @eq:exto-ext-long với giải thức nội xạ $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ của $\mathbb{Z}$, vì $\operatorname{Hom}(\mathbb{Q}, \mathbb{Z}) = 0$ và $\operatorname{Hom}(\mathbb{Q}, \mathbb{Q}) = \mathbb{Q}$. Mỗi số nguyên khác không tác động lên $\mathbb{Q}$ như một đẳng cấu, nên nó tác động như một đẳng cấu lên cả ba nhóm, và chúng là các không gian vectơ trên $\mathbb{Q}$.

Nhóm $\mathbb{Q}$ là hợp của các nhóm $\frac{1}{n!}\mathbb{Z}$. Vậy một đồng cấu $f\colon \mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ là một dãy $x_n = f(1/n!)$ với $(n+1)x_{n+1} = x_n$. Với $x_n$ đã cho có $n + 1$ cách chọn $x_{n+1}$. Vậy các dãy với $x_1 = 0$ lập thành một tập có lực lượng continuum, và mọi dãy cũng vậy, vì $\mathbb{Q}/\mathbb{Z}$ đếm được. Thương theo nhóm đếm được $\mathbb{Q}$ có cùng lực lượng.

Một không gian vectơ trên $\mathbb{Q}$ có một cơ sở có lực lượng vô hạn $\kappa$ thì có $\kappa$ phần tử. Vậy $\operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Q}, \mathbb{Z})$ và $\mathbb{R}$ có các cơ sở cùng lực lượng.
:::

::: check chk:exto-ext
1. Tìm $\operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Z}/12 \oplus \mathbb{Z}, \mathbb{Z}/18)$ và $\operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Z}/18, \mathbb{Z}/12 \oplus \mathbb{Z})$.
2. Tìm $\operatorname{Ext}_{\mathbb{Z}/4}^i(\mathbb{Z}/2, \mathbb{Z}/2)$ và $\operatorname{Ext}_{\mathbb{Z}/4}^i(\mathbb{Z}/2, \mathbb{Z}/4)$ với mọi $i$.
3. Vì sao $\operatorname{Ext}_{\mathbb{Z}}^1(A, D) = 0$ với một nhóm chia được $D$?
:::
