---
title: Dạng chính tắc hữu tỉ
source: content/A2-advanced-linear-algebra/07-rational-form/05-rcf-rational-form.md
source_hash: "bb4fdb0f"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh rằng các nhân tử bất biến quyết định sự đồng dạng. Chứng minh đọc môđun $V_A$ từ ma trận $xI - A$. Không gian $F[x]^n$ gồm các cột $n$ đa thức là một môđun trên $F[x]$, với tích của một đa thức và một cột được tính theo từng phần tử. Nó là một không gian vectơ trên $F$ có số chiều vô hạn, với cơ sở $x^k e_i$.

::: lemma lem:rcf-presentation (Một trình bày của $V_A$) {lean="none: Mathlib có môđun trên F[x] cho bởi một toán tử, nhưng không có trình bày này bằng ma trận x I trừ A"}
Cho $A$ là ma trận cỡ $n \times n$ trên $F$, và định nghĩa $\varphi: F[x]^n \to F^n$ bởi
$$ \varphi(f_1, \dots, f_n) = f_1(A) e_1 + \dots + f_n(A) e_n . $$
Khi đó $\varphi$ tuyến tính và toàn ánh, $\varphi(x f) = A \varphi(f)$, và hạt nhân của $\varphi$ là $(xI - A) F[x]^n$, tập các cột $(xI - A) g$ với $g$ trong $F[x]^n$. Vậy $V_A$ đẳng cấu, như một môđun, với thương $F[x]^n / (xI - A) F[x]^n$.
:::

::: proof
Tính tuyến tính và $\varphi(xf) = A\varphi(f)$ là rõ ràng, và các cột hằng được ánh xạ lên $F^n$. Cột $j$ của $xI - A$ là $x e_j - \sum_i a_{ij} e_i$, và $\varphi$ ánh xạ nó tới $A e_j - \sum_i a_{ij} e_i = 0$. Vì $\varphi(xf) = A\varphi(f)$, $\varphi$ cũng triệt tiêu mọi bội đa thức của các cột này, nên $(xI - A)F[x]^n \subseteq \ker \varphi$.

Với chiều ngược lại, cho $K = (xI - A)F[x]^n$. Theo môđulô $K$, ta có thể thay $x e_j$ bằng cột hằng $\sum_i a_{ij} e_i$. Lặp lại điều này với số hạng bậc cao nhất. Khi đó mỗi $f$ đồng dư môđulô $K$ với một cột hằng $c$, và $\varphi(f) = \varphi(c) = c$. Vậy nếu $\varphi(f) = 0$ thì $c = 0$ và $f$ nằm trong $K$. Định lý đẳng cấu thứ nhất (@thm:quo-first-isomorphism) cho phép đẳng cấu, và nó tôn trọng $x$ vì $\varphi$ cũng vậy.
:::

Vậy ma trận $xI - A$ mô tả môđun: $F[x]^n$ cho các phần tử sinh $e_1, \dots, e_n$, và các cột của $xI - A$ cho các quan hệ giữa chúng. Các phép biến đổi sơ cấp thay đổi các phần tử sinh và các quan hệ, nhưng không thay đổi môđun.

::: definition def:rcf-rational-form (Dạng chính tắc hữu tỉ)
Một ma trận ở **dạng chính tắc hữu tỉ** nếu nó là $C(d_1) \oplus C(d_2) \oplus \dots \oplus C(d_s)$, với $d_1, \dots, d_s$ chuẩn hóa bậc ít nhất $1$ và $d_1 \mid d_2 \mid \dots \mid d_s$.
:::

::: lean def:rcf-rational-form
:::

::: theorem thm:rcf-rational-form (Dạng chính tắc hữu tỉ) {lean="none: Mathlib có định lý cấu trúc cho các môđun xoắn hữu hạn sinh trên một miền iđêan chính, nhưng không có các nhân tử bất biến của một ma trận hay dạng chính tắc hữu tỉ"}
Cho $A$ là ma trận cỡ $n \times n$ trên $F$, với các nhân tử bất biến $d_1 \mid \dots \mid d_s$. Khi đó $A$ đồng dạng với $C(d_1) \oplus \dots \oplus C(d_s)$, và không đồng dạng với ma trận nào khác ở dạng chính tắc hữu tỉ. Hơn nữa $m_A = d_s$ và $\chi_A = d_1 \cdots d_s$.
:::

::: proof
Cho $P(xI - A)Q = D = \operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$. Ánh xạ $f \mapsto Pf$ là một đẳng cấu môđun từ $F[x]^n$ lên chính nó, với ánh xạ ngược $f \mapsto P^{-1} f$. Nó ánh xạ $(xI - A)F[x]^n$ lên $P(xI - A)F[x]^n = P(xI - A)Q F[x]^n = D F[x]^n$, vì $Q$ ánh xạ $F[x]^n$ lên chính nó. Vậy theo @lem:rcf-presentation,
$$ V_A \cong F[x]^n / D F[x]^n . $$
Các cột $Dg$ là những cột có phần tử thứ $i$ là một bội của phần tử thứ $i$ trên đường chéo của $D$. Vậy thương tách theo từng phần tử thành tổng trực tiếp của các thương $F[x]/(1) = 0$ và $F[x]/(d_i)$. Theo @prop:quo-polys-mod-p, $F[x]/(d_i)$ có cơ sở $1, x, \dots, x^{k-1}$ với $k = \deg d_i$. Phép nhân với $x$ ánh xạ mỗi vectơ cơ sở tới vectơ kế tiếp, và ánh xạ $x^{k-1}$ tới $x^k$, bằng $-a_0 - a_1 x - \dots - a_{k-1} x^{k-1}$ môđulô $d_i$. Vậy ma trận của nó là $C(d_i)$, và
$$ V_A \cong V_{C(d_1)} \oplus \dots \oplus V_{C(d_s)} = V_R, \qquad R = C(d_1) \oplus \dots \oplus C(d_s). $$
Theo phần 3 của @prop:rcf-dictionary, $A$ đồng dạng với $R$.

Nếu $A$ cũng đồng dạng với $C(e_1) \oplus \dots \oplus C(e_t)$ ở dạng chính tắc hữu tỉ, thì theo @prop:rcf-similar-same và @prop:rcf-block-companion, các nhân tử bất biến của $A$ là $e_1, \dots, e_t$. Vậy $t = s$ và $e_i = d_i$.

Công thức tích là @eq:rcf-product. Đa thức tối tiểu của một ma trận chéo khối là bội chung nhỏ nhất của các đa thức tối tiểu của các khối. Theo @thm:rcf-cyclic-companion, các khối có $m = d_i$. Bội chung nhỏ nhất của $d_1 \mid \dots \mid d_s$ là $d_s$.
:::

Vậy các nhân tử bất biến là một danh sách đầy đủ các bất biến của sự đồng dạng, và dạng chính tắc hữu tỉ là một ma trận được chọn trong mỗi lớp đồng dạng.

::: theorem thm:rcf-similarity (Phép kiểm tra đồng dạng) {lean="none: Mathlib không có các nhân tử bất biến của một ma trận, cũng không có dạng chính tắc hữu tỉ"}
Với các ma trận $A$ và $B$ cỡ $n \times n$ trên $F$, các điều sau tương đương:

1. $A$ và $B$ đồng dạng;
2. $xI - A \approx xI - B$ trên $F[x]$;
3. $A$ và $B$ có cùng các nhân tử bất biến;
4. $A$ và $B$ có cùng dạng chính tắc hữu tỉ.
:::

::: proof
1 suy ra 2 theo @prop:rcf-similar-same. 2 suy ra 3 theo tính duy nhất của dạng Smith, và 3 suy ra 4 theo định nghĩa. Nếu 4 đúng, $A$ và $B$ đồng dạng với cùng một ma trận, nên đồng dạng với nhau (A1, @prop:similar-equivalence).
:::

::: corollary cor:rcf-cyclic-test (Toán tử cyclic) {lean="none: Mathlib không có các nhân tử bất biến của một toán tử, và chứng minh cần dạng chính tắc hữu tỉ"}
Một toán tử $T$ là cyclic khi và chỉ khi $m_T = \chi_T$, tức là khi $T$ có một nhân tử bất biến.
:::

::: proof
Nếu $T$ có một nhân tử bất biến $d_1$ thì $T$ có ma trận $C(d_1)$ trong một cơ sở nào đó, nên $e_1$ của cơ sở đó là một vectơ cyclic. Nếu $T$ cyclic thì $m_T = \chi_T$ theo @thm:rcf-cyclic-companion. Nếu $m_T = \chi_T$ thì $d_s = d_1 \cdots d_s$, nên $s = 1$.
:::

::: example ex:rcf-rational-jordan (Một dạng chính tắc hữu tỉ)
$J = J_2(2) \oplus J_1(2)$ có các nhân tử bất biến $x - 2$ và $(x - 2)^2 = x^2 - 4x + 4$ (@ex:rcf-invariant-jordan). Vậy
$$ J \sim C(x - 2) \oplus C(x^2 - 4x + 4) = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 0 & -4 \\ 0 & 1 & 4 \end{bmatrix}. $$
Nó không cyclic: $m_J = (x - 2)^2$ và $\chi_J = (x - 2)^3$.
:::

Các thuật toán ngắn gọn khi đã có dạng Smith. Dạng chính tắc hữu tỉ đặt các ma trận đồng hành của các nhân tử bất biến trên đường chéo.

::: algorithm alg:rcf-rational-form (Dạng chính tắc hữu tỉ)
1. tính dạng Smith của $xI - A$ theo @alg:rcf-smith
2. giữ các phần tử trên đường chéo có bậc ít nhất $1$: các nhân tử bất biến
3. trả về ma trận chéo khối gồm các ma trận đồng hành của chúng
:::

```go file=examples/A2/smith/smith.go region=rational
var blocks []minpoly.Matrix
for _, f := range InvariantFactors(a) {
    blocks = append(blocks, Companion(f))
}
return BlockDiagonal(blocks)
```

Phép kiểm tra đồng dạng so sánh hai danh sách đa thức. Nó không bao giờ tìm ra một ma trận $S$ với $B = SAS^{-1}$. Để tìm một ma trận như vậy, tính $S_A$ và $S_B$ với $S_A^{-1} A S_A = R = S_B^{-1} B S_B$, từ các vectơ cyclic như trong @ex:rcf-cyclic-three. Khi đó $S = S_B S_A^{-1}$.

::: algorithm alg:rcf-similarity-test (Phép kiểm tra đồng dạng)
1. nếu các cỡ khác nhau, trả về false
2. tính các nhân tử bất biến của $A$ và của $B$
3. trả về true khi và chỉ khi hai danh sách bằng nhau
:::

```go file=examples/A2/smith/smith.go region=similar
if len(a) != len(b) {
    return false
}
fa, fb := InvariantFactors(a), InvariantFactors(b)
if len(fa) != len(fb) {
    return false
}
for i := range fa {
    if !poly.Equal(fa[i], fb[i]) {
        return false
    }
}
return true
```

::: pitfall pit:rcf-same-min-char (Cùng m và cùng chi là chưa đủ)
Với $n \leq 3$, $m_A$ và $\chi_A$ quyết định các nhân tử bất biến, nên chúng quyết định sự đồng dạng. Từ $n = 4$ trở đi thì không. Các ma trận $J_2(0) \oplus J_2(0)$ và $J_2(0) \oplus J_1(0) \oplus J_1(0)$ đều có $m = x^2$ và $\chi = x^4$. Các nhân tử bất biến của chúng là $x^2, x^2$ và $x, x, x^2$.
:::

::: check chk:rcf-rational-form
Tìm các nhân tử bất biến và dạng chính tắc hữu tỉ của $\operatorname{diag}(1, 1, 2)$. Nó có cyclic không?
:::
