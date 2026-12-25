---
title: Tính toán trên các số nguyên
source: content/A6-modules/05-tensor-modules/03-tnsm-over-z.md
source_hash: "b518b2ba"
translator: agent
reviewed_by: ""
---

## Nhóm cyclic

Trong mục này, $\otimes$ nghĩa là $\otimes_{\mathbb{Z}}$, và một ánh xạ cân bằng là một ánh xạ cộng tính theo từng biến (trường hợp 3 của @ex:tnsm-balanced). Lập luận cho $\mathbb{Z}/4 \times \mathbb{Z}/6$ trong @sec:tnsm-balanced đúng với hai nhóm cyclic bất kỳ.

::: proposition prop:tnsm-cyclic-groups (Tích tensor của các nhóm cyclic)
Cho $m, n \geq 1$ và $d = \gcd(m, n)$. Khi đó $\mathbb{Z}/m \otimes \mathbb{Z}/n \cong \mathbb{Z}/d$, qua đẳng cấu $a \otimes b \mapsto ab \bmod d$. Nói riêng, $\mathbb{Z}/m \otimes \mathbb{Z}/n = 0$ khi $m$ và $n$ nguyên tố cùng nhau.
:::

::: proof
Ánh xạ $\mu(a, b) = ab \bmod d$ xác định tốt, vì $d$ chia hết $m$ và $n$, và cộng tính theo từng biến. Vậy @thm:tnsm-universal cho $\tilde\mu$ với $\tilde\mu(a \otimes b) = ab \bmod d$, và $\tilde\mu$ là toàn ánh, vì $\tilde\mu(1 \otimes 1) = 1$.

Mỗi tensor thuần có dạng $a \otimes b = ab\,(1 \otimes 1)$, nên $1 \otimes 1$ sinh ra nhóm. Theo Bézout, $d = um + vn$ với $u, v \in \mathbb{Z}$, và
$$ d\,(1 \otimes 1) = u\,(m \otimes 1) + v\,(1 \otimes n) = u\,(0 \otimes 1) + v\,(1 \otimes 0) = 0 . $$
Vậy nhóm có nhiều nhất $d$ phần tử, và toàn ánh $\tilde\mu$ là một song ánh.
:::

::: lean prop:tnsm-cyclic-groups
:::

Trong $\mathbb{Z}/4 \otimes \mathbb{Z}/6$ ta có $d = 2$, nên một tensor thuần $a \otimes b$ bằng $1 \otimes 1$ khi $ab$ lẻ và bằng $0$ trong trường hợp còn lại (@fig:tnsm-cyclic).

::: figure fig:tnsm-cyclic {fig=a6-tnsm-cyclic width=0.95}
Các tensor thuần $a \otimes b$ ứng với $24$ cặp $(a, b)$ trong $\mathbb{Z}/4 \otimes \mathbb{Z}/6$, với $a$ theo hàng và $b$ theo cột. Mỗi tensor bằng $ab\,(1 \otimes 1)$, và $2\,(1 \otimes 1) = 0$, nên sáu ô tô đậm với $a$ và $b$ lẻ là $1 \otimes 1$, còn $18$ ô kia là $0$.
:::

Với các cấp nguyên tố cùng nhau, như trong $\mathbb{Z}/4 \otimes \mathbb{Z}/9$, kết quả là $0$. Ngoài ra $\mathbb{Z} \otimes \mathbb{Z}/n \cong \mathbb{Z}/n$ theo @prop:tnsm-unit, và đó chính là mệnh đề trên khi đọc $\mathbb{Z}$ là $\mathbb{Z}/0$.

## Xoắn và các số hữu tỉ

Trong một nhóm xoắn, mỗi phần tử có cấp hữu hạn (@def:modh-torsion).

::: proposition prop:tnsm-q-torsion (Các số hữu tỉ triệt tiêu xoắn)
Cho $T$ là một nhóm abel xoắn. Khi đó $\mathbb{Q} \otimes T = 0$. Nói riêng, $\mathbb{Q} \otimes \mathbb{Z}/n = 0$ với mỗi $n \geq 1$.
:::

::: proof
Chỉ cần chứng minh $q \otimes t = 0$ với các tensor thuần. Cho $n \geq 1$ với $nt = 0$. Khi đó
$$ q \otimes t = \Bigl(n \cdot \frac{q}{n}\Bigr) \otimes t = \frac{q}{n} \otimes nt = \frac{q}{n} \otimes 0 = 0 . $$
:::

::: lean prop:tnsm-q-torsion
:::

@fig:tnsm-torsion vẽ chuỗi đẳng thức cho $\frac12 \otimes 1$. Chứng minh chỉ dùng điều sau: mỗi phần tử của $\mathbb{Q}$ bằng $n$ lần một phần tử nào đó, với mỗi $n \geq 1$. Vậy nó chứng minh $D \otimes T = 0$ với mọi nhóm $D$ có tính chất này, như $\mathbb{R}$ hay $\mathbb{Q}/\mathbb{Z}$. Chương 7 gọi các nhóm này là nhóm chia được.

::: figure fig:tnsm-torsion {fig=a6-tnsm-torsion width=0.95}
Vì sao $\mathbb{Q} \otimes \mathbb{Z}/n = 0$. Trên: trong $\mathbb{Q} \otimes \mathbb{Z}/3$, tensor $\frac12 \otimes 1$ bằng $0$ sau bốn bước biến đổi. Dưới: cũng các bước đó cho $q \otimes t$ với $nt = 0$, cùng quy tắc mà mỗi bước dùng.
:::

::: example ex:tnsm-q-q (Nhóm $\mathbb{Q} \otimes \mathbb{Q}$)
Phép nhân $\mu(x, y) = xy$ cho $\tilde\mu : \mathbb{Q} \otimes \mathbb{Q} \to \mathbb{Q}$ với $\tilde\mu(x \otimes y) = xy$. Với $y = c/e$, trong đó $c$ và $e \geq 1$ là các số nguyên,
$$ x \otimes \frac{c}{e} = \Bigl(e \cdot \frac{x}{e}\Bigr) \otimes \frac{c}{e} = \frac{x}{e} \otimes c = \frac{cx}{e} \otimes 1 = xy \otimes 1 . $$
Vậy mỗi tensor có dạng $z \otimes 1$ với một $z$ nào đó, và $\psi(z) = z \otimes 1$ là toàn ánh. Vì $\tilde\mu\psi(z) = z$, $\psi$ là một đẳng cấu với nghịch đảo $\tilde\mu$.
:::

Trong $\mathbb{Z} \otimes \mathbb{Z}/3 \cong \mathbb{Z}/3$ thì $1 \otimes 1 \neq 0$, nhưng trong $\mathbb{Q} \otimes \mathbb{Z}/3$ thì $1 \otimes 1 = 0$. Vậy việc $1 \otimes 1$ có bằng $0$ hay không phụ thuộc vào môđun chứa nhân tử thứ nhất $1$, là $\mathbb{Z}$ hay $\mathbb{Q}$, chứ không phụ thuộc vào phần tử $1$.

::: example ex:tnsm-2z (Tensor $2 \otimes 1$)
Trong $\mathbb{Z} \otimes \mathbb{Z}/2$ ta có $2 \otimes 1 = 1 \otimes 2 = 1 \otimes 0 = 0$. Trong $2\mathbb{Z} \otimes \mathbb{Z}/2$, lập luận này không dùng được, vì $1 \notin 2\mathbb{Z}$, và $2 \otimes 1 \neq 0$: ánh xạ $(2k, b) \mapsto kb \bmod 2$ trên $2\mathbb{Z} \times \mathbb{Z}/2$ là cân bằng và biến $(2, 1)$ thành $1$.
:::

Vậy phép nhúng $\iota : 2\mathbb{Z} \to \mathbb{Z}$ là đơn ánh, nhưng $\iota \otimes \mathrm{id}$ biến phần tử khác không $2 \otimes 1$ thành $0$ (@sec:tnsm-right-exact).

## Thương theo một iđêan

@prop:tnsm-cyclic-groups mở rộng từ $\mathbb{Z}/m\mathbb{Z}$ sang mọi vành thương. Với một iđêan hai phía $I$ của $R$ và một $R$-môđun trái $M$, gọi $IM$ là nhóm con sinh bởi các phần tử $am$ với $a \in I$ và $m \in M$. Đây là một môđun con, vì $r(am) = (ra)m$.

::: theorem thm:tnsm-quotient (Tích tensor với một vành thương)
Cho $R$ là một vành, $I$ là một iđêan hai phía và $M$ là một $R$-môđun trái. Khi đó
$$ R/I \otimes_R M \cong M/IM $$
như các $R$-môđun trái, qua đẳng cấu $(r + I) \otimes m \mapsto rm + IM$.
:::

::: proof
Vế trái là một $R$-môđun trái theo @prop:tnsm-bimodule. Ánh xạ $\beta(r + I, m) = rm + IM$ xác định tốt, vì $(r - r')m \in IM$ khi $r - r' \in I$. Nó cân bằng, vì $\beta((r + I)s, m) = rsm + IM = \beta(r + I, sm)$. Vậy @thm:tnsm-universal cho $\varphi$ với $\varphi((r + I) \otimes m) = rm + IM$, và $\varphi$ là $R$-tuyến tính, vì $\varphi(sx) = s\varphi(x)$ với các tensor thuần $x$.

Để có nghịch đảo, đặt $\psi(m) = (1 + I) \otimes m$. Với $a \in I$, $\psi(am) = (a + I) \otimes m = 0$, nên $\psi$ cảm sinh $\bar\psi : M/IM \to R/I \otimes_R M$. Khi đó $\varphi\bar\psi(m + IM) = m + IM$, và $\bar\psi\varphi((r + I) \otimes m) = (1 + I) \otimes rm = (r + I) \otimes m$. Vậy $\bar\psi\varphi$ là ánh xạ đồng nhất trên các tensor thuần, do đó trên toàn bộ.
:::

::: lean thm:tnsm-quotient
:::

Với các iđêan $I$ và $J$ của một vành giao hoán, lấy $M = R/J$ ta được $IM = (I + J)/J$, và do đó $R/I \otimes_R R/J \cong R/(I + J)$ (@thm:modh-isomorphism-theorems). Chẳng hạn, $\mathbb{Q}[x]/(x - 1) \otimes_{\mathbb{Q}[x]} \mathbb{Q}[x]/(x + 1) = 0$, vì $(x + 1) - (x - 1) = 2$ là một phần tử khả nghịch của $\mathbb{Q}[x]$.

## Nhóm abel hữu hạn

Một nhóm abel hữu hạn có dạng $A \cong \mathbb{Z}/a_1 \oplus \dots \oplus \mathbb{Z}/a_s$ với các nhân tử bất biến $1 < a_1 \mid \dots \mid a_s$ (@cor:snf-abelian-groups). Với $B \cong \bigoplus_j \mathbb{Z}/b_j$, @prop:tnsm-cyclic-groups và @prop:tnsm-direct-sums (chứng minh trong @sec:tnsm-right-exact) cho
$$ A \otimes B \cong \bigoplus_{i, j} \mathbb{Z}/\gcd(a_i, b_j) . $$ {#eq:tnsm-groups}

::: algorithm alg:tnsm-groups (Tích tensor của hai nhóm abel hữu hạn) {lean="none: thư viện này chỉ có bước cho hai nhóm xiclic"}
Đầu vào: các nhân tử bất biến $a_1 \mid \dots \mid a_s$ của $A$ và $b_1 \mid \dots \mid b_t$ của $B$. Đầu ra: các nhân tử bất biến của $A \otimes B$.

1. $L \gets$ danh sách các $\gcd(a_i, b_j)$ trên mọi cặp $(i, j)$
2. bỏ các phần tử của $L$ bằng $1$
3. tách mỗi phần tử của $L$ thành các lũy thừa nguyên tố $p^e$
4. với mỗi số nguyên tố $p$: sắp các số mũ của $p$ thành $e_1(p) \geq e_2(p) \geq \dots$
5. $u \gets$ số lượng lớn nhất các số mũ của cùng một số nguyên tố
6. với $k = 1, \dots, u$: $d_{u + 1 - k} \gets \prod_p p^{e_k(p)}$, với $e_k(p) = 0$ khi đã quá cuối danh sách của $p$
7. trả về $d_1 \mid d_2 \mid \dots \mid d_u$

Các bước 4 đến 6 là phần 2 của @thm:snf-elementary. Cấp của $A \otimes B$ là $\prod_{i, j} \gcd(a_i, b_j)$.
:::

Lấy $A = \mathbb{Z}/2 \oplus \mathbb{Z}/12$ và $B = \mathbb{Z}/4 \oplus \mathbb{Z}/18$. Bước 1 cho $L = (2, 2, 4, 6)$. Bước 3 cho $2$, $2$, $2^2$, $2$ và $3$. Các số mũ của $2$ là $2, 1, 1, 1$ và số mũ của $3$ là $1$, nên $u = 4$, $d_4 = 2^2 \cdot 3 = 12$ và $d_3 = d_2 = d_1 = 2$:
$$ (\mathbb{Z}/2 \oplus \mathbb{Z}/12) \otimes (\mathbb{Z}/4 \oplus \mathbb{Z}/18) \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/12, $$
một nhóm cấp $2 \cdot 2 \cdot 4 \cdot 6 = 96$.

Hàm `TensorGroups` trong `examples/A6/tensor` đặt các số $\gcd(a_i, b_j)$ lên đường chéo của một ma trận, và ma trận này trình bày nhóm @eq:tnsm-groups. Hàm đọc các nhân tử bất biến từ dạng chuẩn Smith bằng `StructureOf` của `examples/A4/smith`:

```go file=examples/A6/tensor/tensor.go region=groups
var d []int64
for _, x := range a {
    for _, y := range b {
        d = append(d, gcd(x, y))
    }
}
if len(d) == 0 {
    return nil
}
m := make([][]int64, len(d))
for i := range m {
    m[i] = make([]int64, len(d))
    m[i][i] = d[i]
}
return smith.StructureOf(m).Invariant
```

Các phép thử của gói kiểm tra rằng chương trình cho ra các nhóm đã tìm ở trên. Một phần tự do thêm vào các bản sao của nhóm kia: $\mathbb{Z}^r \otimes B \cong B^r$, theo @thm:tnsm-free.

::: check chk:tnsm-over-z
1. Tìm $\mathbb{Z}/6 \otimes \mathbb{Z}/15$ và cấp của $2 \otimes 5$ trong nhóm đó.
2. Tìm $\mathbb{Q} \otimes \mathbb{Z}$ và $\mathbb{Q} \otimes (\mathbb{Z} \oplus \mathbb{Z}/5)$.
3. Dùng @thm:tnsm-quotient để chứng minh rằng $\mathbb{Z}[x]/(x) \otimes_{\mathbb{Z}[x]} \mathbb{Z}[x]/(x - 2) \cong \mathbb{Z}/2$.
4. Tìm các nhân tử bất biến của $(\mathbb{Z}/2 \oplus \mathbb{Z}/4) \otimes \mathbb{Z}/6$.
:::
