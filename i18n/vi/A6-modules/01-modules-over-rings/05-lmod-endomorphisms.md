---
title: Vành tự đồng cấu
source: content/A6-modules/01-modules-over-rings/05-lmod-endomorphisms.md
source_hash: "0a426ee5"
translator: agent
reviewed_by: ""
---

Các đồng cấu từ một môđun vào chính nó có thể cộng và hợp thành với nhau, nên chúng tạo thành một vành. Vành này là công cụ hữu ích nhất của chương. Nó biến vành thành một vành ma trận, nó tìm ra các hạng tử trực tiếp của một môđun, và nó đo một môđun có bao nhiêu tính đối xứng.

## Vành các tự đồng cấu

::: definition def:lmod-endomorphism-ring (Vành tự đồng cấu)
Cho $M$ là một $R$-môđun trái. **Vành tự đồng cấu** $\operatorname{End}_R(M)$ là tập $\operatorname{Hom}_R(M, M)$ với phép cộng $(\varphi + \psi)(m) = \varphi(m) + \psi(m)$ và phép nhân $\varphi\psi = \varphi \circ \psi$.
:::

::: lean def:lmod-endomorphism-ring
:::

Hợp thành của hai đồng cấu là một đồng cấu, và phép hợp thành có tính kết hợp và phân phối đối với phép cộng, nên $\operatorname{End}_R(M)$ là một vành với phần tử đơn vị $\mathrm{id}_M$. Môđun $M$ là một môđun trái trên $\operatorname{End}_R(M)$ với $\varphi \cdot m = \varphi(m)$, và điều kiện $\varphi(rm) = r\varphi(m)$ nói rằng hai tác động giao hoán với nhau.

Với $R = k$ và $M = k^n$, vành $\operatorname{End}_k(k^n)$ là $M_n(k)$. Với $R = k[x]$ và $M$ là môđun của một ma trận $A$, một tự đồng cấu là một ma trận $X$ với $XA = AX$, nên $\operatorname{End}_{k[x]}(M)$ là tâm hóa tử của $A$. Trong @sec:lmod-concrete ta đã đếm số chiều của nó với các $A$ nhỏ; @alg:lmod-commutant tìm một cơ sở của tâm hóa tử của một danh sách ma trận bất kỳ.

::: algorithm alg:lmod-commutant (Tâm hóa tử của một danh sách ma trận) {lean="none: thư viện này có hệ tuyến tính, nhưng không có phép khử hàng và cơ sở"}
Đầu vào: các ma trận $A_1, \dots, A_s$ cỡ $n \times n$ trên một trường $k$. Đầu ra: một cơ sở của $\{X : XA_i = A_iX \text{ với mọi } i\}$.

1. Viết $X$ với $n^2$ phần tử chưa biết. Mỗi phương trình $XA_i - A_iX = 0$ cho $n^2$ phương trình tuyến tính theo các ẩn.
2. Đặt cả $sn^2$ phương trình vào một ma trận và đưa nó về dạng bậc thang rút gọn.
3. Trả về một vectơ cơ sở của không gian null cho mỗi ẩn tự do, viết thành một ma trận $n \times n$.
:::

```go file=examples/A6/modules/modules.go region=commutant
var eqs [][]E
for _, a := range mats {
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            // (XA - AX)_{ij} = sum_k X_{ik} A_{kj} - A_{ik} X_{kj}
            row := make([]E, n*n)
            for t := range row {
                row[t] = f.Zero()
            }
            for k := 0; k < n; k++ {
                row[i*n+k] = f.Add(row[i*n+k], a[k][j])
                row[k*n+j] = f.Add(row[k*n+j], f.Neg(a[i][k]))
            }
            eqs = append(eqs, row)
        }
    }
}
vecs := NullSpace(f, eqs, n*n)
```

Chi phí là một lần khử Gauss trên $sn^2$ hàng và $n^2$ cột. Các phép thử của gói kiểm tra các số chiều đã tìm trong @sec:lmod-concrete. Đó là $4$ với ma trận đơn vị cỡ $2$, $2$ với một ma trận lũy linh $N \neq 0$ cỡ $2$, $5$ với $\operatorname{diag}(1, 1, 2)$, và $1$ với cặp $E_{12}$, $E_{21}$.

## Các tự đồng cấu của chính vành

$\operatorname{End}_R(R)$ là gì, với môđun trái ${}_R R$? Một đồng cấu $\varphi$ được xác định bởi $a = \varphi(1)$, vì $\varphi(r) = \varphi(r \cdot 1) = r\varphi(1) = ra$. Vậy mọi tự đồng cấu là một phép nhân bên phải $\rho_a : r \mapsto ra$, và mỗi $\rho_a$ là một đồng cấu, vì $\rho_a(sr) = sra = s\rho_a(r)$. Bây giờ ta hợp thành: $\rho_a\rho_b(r) = rba = \rho_{ba}(r)$. Thứ tự bị đảo ngược. @fig:lmod-endomorphism vẽ trường hợp $R = \mathbb{Z}/6$.

::: theorem thm:lmod-end-of-r (Các tự đồng cấu của vành)
Ánh xạ $R^{\mathrm{op}} \to \operatorname{End}_R({}_R R)$, $a \mapsto \rho_a$ với $\rho_a(r) = ra$, là một đẳng cấu vành.
:::

::: proof
Đoạn văn ở trên cho thấy ánh xạ này là toàn ánh, và nó là đơn ánh vì $\rho_a(1) = a$. Nó cộng tính, và $\rho_{a * b} = \rho_{ba} = \rho_a\rho_b$, nên nó là một đồng cấu vành từ $R^{\mathrm{op}}$.
:::

::: lean thm:lmod-end-of-r
:::

::: figure fig:lmod-endomorphism {fig=a6-lmod-endomorphism width=0.9}
Các tự đồng cấu của ${}_R R$ với $R = \mathbb{Z}/6$, vẽ trên chiếc đồng hồ 6 điểm. Bên trái: tác động trái của $r = 5$, đổi chỗ $1$ với $5$ và đổi chỗ $2$ với $4$. Bên phải: một tự đồng cấu được xác định bởi ảnh $a$ của $1$, và nó là phép nhân bên phải với $a$; các mũi tên chỉ $\rho_2$. Làm $\rho_a$ rồi làm $\rho_b$ là phép nhân bên phải với $ab$, đọc từ bên phải, tức là tích $b * a$ của vành đối.
:::

Với một vành giao hoán thì $R^{\mathrm{op}} = R$, và định lý nói rằng $\operatorname{End}_R(R) = R$, điều mà A4 đã dùng dưới dạng @prop:modh-hom-from-r. Cùng lập luận đó áp dụng cho một môđun tự do cho ta các ma trận.

::: theorem thm:lmod-end-free (Các tự đồng cấu của một môđun tự do)
Với $n \geq 1$, $\operatorname{End}_R(R^n) \cong M_n(R^{\mathrm{op}})$.
:::

::: proof
Cho $e_1, \dots, e_n$ là cơ sở chính tắc, và viết các phần tử của $R^n$ thành hàng $(r_1, \dots, r_n) = \sum r_i e_i$. Một tự đồng cấu $\varphi$ được xác định bởi các hàng $\varphi(e_i) = \sum_j a_{ij} e_j$, vì $\varphi(\sum r_i e_i) = \sum_i r_i\varphi(e_i)$. Vậy $\varphi$ là $r \mapsto rA$, hàng $r$ nhân với ma trận $A = (a_{ij})$, và mọi $A \in M_n(R)$ cho một tự đồng cấu theo cách này. Nếu $\varphi$ là $r \mapsto rA$ và $\psi$ là $r \mapsto rB$, thì $\varphi\psi$ là $r \mapsto rBA$. Vậy $\operatorname{End}_R(R^n)$ là $M_n(R)$ với tích bị đảo ngược, tức là $M_n(R)^{\mathrm{op}}$. Cuối cùng, phép chuyển vị là một đẳng cấu $M_n(R)^{\mathrm{op}} \to M_n(R^{\mathrm{op}})$: phần tử $(i, j)$ của $(BA)^{\mathsf{T}}$ là $\sum_k b_{jk}a_{ki} = \sum_k a_{ki} * b_{jk}$, và đó là phần tử $(i, j)$ của tích của $A^{\mathsf{T}}$ và $B^{\mathsf{T}}$ trong $M_n(R^{\mathrm{op}})$.
:::

::: lean thm:lmod-end-free
:::

Với $n = 1$ đây là @thm:lmod-end-of-r. Với $R = k$ là một trường, đây là đẳng cấu quen thuộc $\operatorname{End}_k(k^n) \cong M_n(k)$.

## Phần tử lũy đẳng và hạng tử trực tiếp

Một phần tử $e$ của một vành là lũy đẳng nếu $e^2 = e$ (A4, @def:rng-idempotent). Trong $\operatorname{End}_R(M)$, các phần tử lũy đẳng là các phép chiếu, và chúng tìm ra các hạng tử trực tiếp (@fig:lmod-idempotent-summand).

::: theorem thm:lmod-summands-idempotents (Hạng tử trực tiếp và phần tử lũy đẳng)
Cho $M$ là một $R$-môđun trái.

1. Nếu $e \in \operatorname{End}_R(M)$ lũy đẳng, thì $M = eM \oplus (1 - e)M$, và $(1 - e)M = \ker e$.
2. Nếu $M = N \oplus K$, thì phép chiếu $e$ lên $N$ dọc theo $K$ là một phần tử lũy đẳng của $\operatorname{End}_R(M)$ với $eM = N$ và $\ker e = K$.
3. Hai cách xây dựng này ngược nhau. Vậy các phân tích $M = N \oplus K$ tương ứng một đối một với các phần tử lũy đẳng của $\operatorname{End}_R(M)$.
:::

::: proof
1. Các tập $eM$ và $(1 - e)M$ là ảnh của các đồng cấu $e$ và $1 - e$, nên chúng là các môđun con. Mỗi $m$ bằng $em + (1 - e)m$, nên $M = eM + (1 - e)M$. Nếu $m = ex = (1 - e)y$, thì $m = ex = e^2 x = e(1 - e)y = (e - e^2)y = 0$. Vậy tổng này là trực tiếp. Cuối cùng, $e(1 - e) = 0$ cho $(1 - e)M \subseteq \ker e$, và $m \in \ker e$ cho $m = (1 - e)m$.
2. Phép chiếu $e(n + k) = n$ là một đồng cấu, và $e^2 = e$ vì $e(n) = n$ với $n \in N$. Ảnh của nó là $N$ và hạt nhân của nó là $K$.
3. Xuất phát từ $e$, phần 1 cho cặp $(eM, \ker e)$, và phép chiếu lên $eM$ dọc theo $\ker e$ lại là $e$. Xuất phát từ $(N, K)$, phần 2 cho $e$ với $eM = N$ và $\ker e = K$.
:::

::: lean thm:lmod-summands-idempotents
:::

::: figure fig:lmod-idempotent-summand {fig=a6-lmod-idempotent-summand width=0.85}
Phần tử lũy đẳng $e = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$ tác động lên $\mathbb{R}^2$. Ảnh của nó là đường thẳng $\mathbb{R}e_1$, hạt nhân của nó là đường thẳng sinh bởi $(1, -1)$, và mỗi vectơ $m$ là tổng của $em$ trên đường thẳng thứ nhất và $(1 - e)m$ trên đường thẳng thứ hai.
:::

Trên $R = k$, mọi không gian con là một hạng tử trực tiếp, và có nhiều phần tử lũy đẳng. Với các môđun khác, các phần tử lũy đẳng có thể ít, và khi đó môđun có ít hạng tử trực tiếp.

::: example ex:lmod-few-idempotents (Môđun không có hạng tử trực tiếp)
1. Một ánh xạ $\mathbb{Z}$-tuyến tính của $\mathbb{Z}/4$ cũng là $\mathbb{Z}/4$-tuyến tính, vì tác động của $\mathbb{Z}/4$ đến từ tác động của $\mathbb{Z}$. Vậy $\operatorname{End}_\mathbb{Z}(\mathbb{Z}/4) = \operatorname{End}_{\mathbb{Z}/4}(\mathbb{Z}/4) \cong \mathbb{Z}/4$ theo @thm:lmod-end-of-r, và các phần tử lũy đẳng duy nhất của nó là $0$ và $1$. Vậy $\mathbb{Z}/4$ không là tổng trực tiếp của hai môđun con khác không. Tương tự, $\operatorname{End}_\mathbb{Z}(\mathbb{Z}/6) \cong \mathbb{Z}/6$, vành này có các phần tử lũy đẳng $0, 1, 3, 4$, và $\mathbb{Z}/6 = 3\mathbb{Z}/6 \oplus 4\mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$.
2. $k[x]$-môđun của ma trận lũy linh $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ có tâm hóa tử $\{aI + bN\}$. Các phần tử lũy đẳng của nó thỏa mãn $(aI + bN)^2 = a^2I + 2abN = aI + bN$, nên $a \in \{0, 1\}$ và $b = 0$. Môđun này không có hạng tử trực tiếp nào ngoài $0$ và chính nó, như @sec:lmod-concrete đã thấy từ ba môđun con của nó.
:::

Một môđun khác không và không có hạng tử trực tiếp nào ngoài $0$ và chính nó được gọi là không phân tích được. Chương 9 chứng minh rằng mọi môđun có độ dài hữu hạn là tổng trực tiếp của các môđun không phân tích được, và các hạng tử là duy nhất sai khác đẳng cấu và thứ tự (định lý Krull-Schmidt). Chứng minh đó dựa trên @thm:lmod-summands-idempotents.

## Tâm hóa tử

Vành tự đồng cấu cho một vành thứ hai tác động lên $M$, và hai tác động giao hoán với nhau. Với một tập $S$ gồm các ma trận $n \times n$ trên $k$, tâm hóa tử $S' = \{X : XA = AX \text{ với mọi } A \in S\}$ chính là [[centralizer]] của $S$ trong $M_n(k)$. Nó là vành tự đồng cấu của $k^n$ xem như một môđun trên đại số sinh bởi $S$. Làm cách xây dựng này hai lần, ta được tâm hóa tử kép $S''$, và nó chứa $S$. Chương 13 chứng minh rằng $S'' = S$ khi $S$ là một đại số con đơn của $M_n(k)$ chứa ma trận đơn vị, và @exr:lmod-double-commutant tính một trường hợp trong đó $S$ không đơn.

::: check chk:lmod-endomorphisms
1. Tìm $\operatorname{End}_\mathbb{Z}(\mathbb{Z}/12)$ và các phần tử lũy đẳng của nó.
2. Với cấu trúc vành, $\operatorname{End}_{M_2(k)}(M_2(k))$ là gì?
3. Tìm các phần tử lũy đẳng của tâm hóa tử của $\operatorname{diag}(1, 1, 2)$.
:::
