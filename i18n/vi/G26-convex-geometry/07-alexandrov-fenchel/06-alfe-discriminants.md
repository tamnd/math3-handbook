---
title: "Định thức và vĩnh thức"
source: content/G26-convex-geometry/07-alexandrov-fenchel/06-alfe-discriminants.md
source_hash: "1cdba723"
translator: agent
reviewed_by: ""
---

## Các quy tắc cho biệt thức hỗn hợp

Phương pháp của @sec:alfe-proof cũng dùng được cho các biệt thức hỗn hợp của @def:mixv-mixed-discriminant. Ở đây các ma trận nhỏ hơn, và việc xóa một hàng và một cột thay cho các mặt tối đa. Trong mục này, mọi ma trận đều là ma trận thực cỡ $k \times k$, $e_1, \dots, e_k$ là các vectơ đơn vị của $\mathbb{R}^k$, và $A^{(i)}$ là ma trận $A$ bỏ đi hàng $i$ và cột $i$. Với hai chỉ số $i \ne j$, $A^{(ij)}$ là $A$ bỏ đi các hàng và các cột $i$ và $j$.

::: lemma lem:alfe-discriminant-rules (Các quy tắc cho biệt thức hỗn hợp) {lean="none: Mathlib không có biệt thức hỗn hợp"}
Cho $A_1, \dots, A_k$ là các ma trận cỡ $k \times k$.

1. $k! \, D(A_1, \dots, A_k) = \sum_\sigma \det\big[ A_{\sigma(1)} e_1 \,|\, \dots \,|\, A_{\sigma(k)} e_k \big]$, tổng lấy trên mọi hoán vị $\sigma$. Vậy $D$ tuyến tính theo mỗi ma trận.
2. $D(T^{\mathsf T} A_1 T, \dots, T^{\mathsf T} A_k T) = \det(T)^2 \, D(A_1, \dots, A_k)$ với mỗi ma trận $T$ cỡ $k \times k$.
3. Nếu $k \ge 2$, thì $D(e_i e_i^{\mathsf T}, A_2, \dots, A_k) = \frac1k D(A_2^{(i)}, \dots, A_k^{(i)})$.
4. Nếu $A_1, \dots, A_k$ nửa xác định dương, thì $D(A_1, \dots, A_k) \ge 0$. Nếu chúng xác định dương, thì $D(A_1, \dots, A_k) > 0$.
:::

::: proof

1. Cột $j$ của $\sum_i \lambda_i A_i$ là $\sum_i \lambda_i A_i e_j$. Định thức tuyến tính theo mỗi cột (@thm:det-formula), nên $\det(\sum_i \lambda_i A_i)$ là tổng của $\lambda_{i_1} \cdots \lambda_{i_k} \det[A_{i_1} e_1 | \dots | A_{i_k} e_k]$ trên mọi $i_1, \dots, i_k$. Hệ số của $\lambda_1 \cdots \lambda_k$ là tổng trong phần 1. Theo @def:mixv-mixed-discriminant, hệ số này cũng bằng $k! \, D(A_1, \dots, A_k)$, vì có $k!$ danh sách chỉ số cho tích này. Mỗi số hạng tuyến tính theo mỗi $A_i$.
2. Ta có $\det(\sum_i \lambda_i T^{\mathsf T} A_i T) = \det(T)^2 \det(\sum_i \lambda_i A_i)$. So sánh các hệ số.
3. Theo phần 2, một ma trận hoán vị $T$ với $T e_1 = e_i$ đưa khẳng định về trường hợp $i = 1$. Trong $e_1 e_1^{\mathsf T}$, chỉ có cột $1$ khác không, và cột này là $e_1$. Vậy cột $1$ của $\lambda_1 e_1 e_1^{\mathsf T} + \sum_{l \ge 2} \lambda_l A_l$ là $\lambda_1 e_1 + \sum_{l \ge 2} \lambda_l A_l e_1$, và các cột khác không chứa $\lambda_1$. Theo tính tuyến tính theo cột $1$ và @prop:cofactor-expansion, định thức bằng $\lambda_1 \det(\sum_{l \ge 2} \lambda_l A_l^{(1)}) + \det(\sum_{l \ge 2} \lambda_l A_l)$. Hệ số của $\lambda_1 \lambda_2 \cdots \lambda_k$ là $k! \, D(e_1 e_1^{\mathsf T}, A_2, \dots, A_k)$ ở vế trái và $(k - 1)! \, D(A_2^{(1)}, \dots, A_k^{(1)})$ ở vế phải.
4. Trước hết cho $A_i = v_i v_i^{\mathsf T}$. Khi đó $A_{\sigma(j)} e_j = (v_{\sigma(j)})_j \, v_{\sigma(j)}$, và với $V = [v_1 | \dots | v_k]$, phần 1 cho
   $$ k! \, D = \sum_\sigma \operatorname{sgn}(\sigma) \prod_j (v_{\sigma(j)})_j \, \det V = \det(V)^2 \ge 0 . $$
   Theo @thm:spectral-real, một ma trận nửa xác định dương là một tổng $\sum_l \mu_l q_l q_l^{\mathsf T}$ với $\mu_l \ge 0$, nên nó là một tổng của các ma trận $v v^{\mathsf T}$. Theo phần 1, $D(A_1, \dots, A_k)$ là một tổng của các số hạng $\ge 0$. Nếu mọi $A_i$ đều xác định dương, chọn $\varepsilon > 0$ nhỏ hơn mọi trị riêng của chúng. Khi đó $A_i - \varepsilon I$ nửa xác định dương, và khai triển của $D(\varepsilon I + (A_1 - \varepsilon I), \dots)$ cho $D \ge D(\varepsilon I, \dots, \varepsilon I) = \varepsilon^k > 0$.
:::

## Bất đẳng thức Alexandrov cho biệt thức hỗn hợp

Trước hết là một trường hợp bằng số với $k = 2$. Ở đây $2D(A, B) = \det(A + B) - \det A - \det B$. Đặt
$$ X = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix} , \quad Y = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} , \quad Z = \begin{pmatrix} 3 & 1 \\ 1 & 1 \end{pmatrix} . $$
Khi đó $\det(Z + Y) = 6$, nên $D(Z, Y) = (6 - 2 - 1)/2 = 3/2$, và $D(Z, Y)^2 = 9/4 \ge D(Z, Z) D(Y, Y) = 2$. Ma trận $X$ không nửa xác định dương. Ở đây $D(X, Y) = (-3 + 3 - 1)/2 = -1/2$, và $1/4 \ge D(X, X) D(Y, Y) = -3$. Chương trình dưới đây tính các biệt thức hỗn hợp này bằng phân số chính xác, theo tổng đan dấu sau @def:mixv-mixed-discriminant.

```go file=examples/G26/alexandrov/alexandrov.go region=discriminant
// MixedDiscriminant returns D(A_1, ..., A_k) for k integer matrices of size
// k x k, exactly, by k! D = sum over nonempty J of (-1)^(k-|J|) det(sum of
// A_j for j in J).
func MixedDiscriminant(As [][][]int64) *big.Rat {
    k := len(As)
    total := new(big.Int)
    for J := 1; J < 1<<k; J++ {
        S := make([][]*big.Int, k)
        for r := 0; r < k; r++ {
            S[r] = make([]*big.Int, k)
            for c := 0; c < k; c++ {
                S[r][c] = new(big.Int)
            }
        }
        size := 0
        for j := 0; j < k; j++ {
            if J>>j&1 == 1 {
                size++
                for r := 0; r < k; r++ {
                    for c := 0; c < k; c++ {
                        S[r][c].Add(S[r][c], big.NewInt(As[j][r][c]))
                    }
                }
            }
        }
        d := detInt(S)
        if (k-size)%2 == 1 {
            d.Neg(d)
        }
        total.Add(total, d)
    }
    fact := big.NewInt(1)
    for i := 2; i <= k; i++ {
        fact.Mul(fact, big.NewInt(int64(i)))
    }
    return new(big.Rat).SetFrac(total, fact)
}
```

::: theorem thm:alfe-mixed-discriminants (Bất đẳng thức Alexandrov cho biệt thức hỗn hợp) {lean="none: Mathlib không có biệt thức hỗn hợp"}
Cho $k \ge 2$, cho $X$ là một ma trận đối xứng cỡ $k \times k$, và cho $Y, C_3, \dots, C_k$ là các ma trận nửa xác định dương. Khi đó
$$ D(X, Y, C_3, \dots, C_k)^2 \ge D(X, X, C_3, \dots, C_k) \, D(Y, Y, C_3, \dots, C_k) . $$
:::

Kế hoạch của chứng minh có bốn bước.

1. Theo phần 2 của @lem:alfe-discriminant-rules, ta có thể lấy $C_3 = I$, và ta nghiên cứu dạng $Q(X_1, X_2) = D(X_1, X_2, I, C_4, \dots, C_k)$.
2. Một phép quay biến $X$ thành ma trận chéo. Trên các ma trận chéo, $Q$ có một ma trận $M$, và định lý cho $k - 1$ cho $\langle Ax, Ax \rangle_p \ge \langle x, Ax \rangle_p$.
3. Các phần tử ngoài đường chéo của $M$ đều dương, và @lem:alfe-perron với vectơ riêng $(1, \dots, 1)$ cho điều kiện 3 của @lem:alfe-hyperbolic với $w = I$.
4. Khi đó điều kiện 4 cho bất đẳng thức, và một giới hạn cho trường hợp nửa xác định.

::: proof
Ta quy nạp theo $k$. Theo phần 1 của @lem:alfe-discriminant-rules, cả hai vế đều là đa thức theo các phần tử của ma trận. Vậy chỉ cần chứng minh định lý cho $Y, C_3, \dots, C_k$ xác định dương. Trong trường hợp tổng quát, ta thay mỗi ma trận đó bằng chính nó cộng $\varepsilon I$, rồi cho $\varepsilon \to 0$.

*Trường hợp $k = 2$.* Theo @thm:spectral-real, $Y = R \Lambda R^{\mathsf T}$ với $R$ trực giao và $\Lambda$ là ma trận chéo có các phần tử dương. Với $T = R \Lambda^{-1/2}$ ta được $T^{\mathsf T} Y T = I$. Theo phần 2, cả hai vế của bất đẳng thức được nhân với cùng thừa số $\det(T)^4$, nên ta có thể giả thiết $Y = I$. Khi đó $\det(\lambda_1 X + \lambda_2 I) = \lambda_1^2 \det X + \lambda_1 \lambda_2 \operatorname{tr} X + \lambda_2^2$, nên $D(X, I) = \operatorname{tr}(X)/2$ và $D(I, I) = 1$. Với $X$ có các hàng $(a, b)$ và $(b, c)$,
$$ D(X, I)^2 - D(X, X) D(I, I) = \tfrac14 (a + c)^2 - (ac - b^2) = \tfrac14 (a - c)^2 + b^2 \ge 0 . $$

*Bước 1.* Cho $k \ge 3$, và giả thiết định lý đúng cho $k - 1$. Như trong trường hợp $k = 2$, một phép tương đẳng biến $C_3$ thành $I$, và nó giữ cho các ma trận khác xác định dương. Đặt $C' = (C_4, \dots, C_k)$ và $Q(X_1, X_2) = D(X_1, X_2, I, C')$ trên không gian các ma trận đối xứng. Khi đó theo phần 4, $Q(I, I) > 0$ và $Q(Y, Y) > 0$. Ta chứng minh điều kiện 3 của @lem:alfe-hyperbolic với $w = I$, tức là $Q(X, I)^2 \ge Q(X, X) Q(I, I)$. Khi đó điều kiện 4 cho định lý.

*Bước 2.* Viết $X = R \Lambda R^{\mathsf T}$ với $R$ trực giao. Phần 2 với $T = R$ biến $X$ thành $\Lambda$, giữ nguyên $I$, và biến $C'$ thành các ma trận xác định dương. Vậy ta có thể giả thiết $X = \operatorname{diag}(x)$ với một vectơ $x \in \mathbb{R}^k$. Đặt $E_i = e_i e_i^{\mathsf T}$ và $M_{ij} = D(E_i, E_j, I, C')$. Khi đó $Q(\operatorname{diag}(x), \operatorname{diag}(y)) = x^{\mathsf T} M y$. Dùng phần 3 hai lần, ta được
$$ M_{ii} = 0 , \qquad M_{ij} = \frac{D(I^{(ij)}, C'^{(ij)})}{k(k - 1)} > 0 \ \text{ với } i \ne j , $$
trong đó $C'^{(ij)}$ là danh sách các ma trận $C_l^{(ij)}$. Đây là các ma trận con chính của các ma trận xác định dương, nên chúng xác định dương, và phần 4 áp dụng được. Đặt $\mathbf{1} = (1, \dots, 1)$, sao cho $\operatorname{diag}(\mathbf 1) = I$. Khi đó $p_i = (M \mathbf 1)_i = D(E_i, I, I, C') > 0$. Gọi $P$ là ma trận chéo có các phần tử $p_i$, và đặt $A = P^{-1} M$. Khi đó $A \mathbf 1 = \mathbf 1$. Bây giờ
$$ (Mx)_i = D(E_i, \operatorname{diag}(x), I, C') = \tfrac1k D(\operatorname{diag}(x)^{(i)}, I^{(i)}, C'^{(i)}) . $$
Định lý cho $k - 1$ và phần 3 cho
$$ (Mx)_i^2 \ge \tfrac1k D(\operatorname{diag}(x)^{(i)}, \operatorname{diag}(x)^{(i)}, C'^{(i)}) \cdot \tfrac1k D(I^{(i)}, I^{(i)}, C'^{(i)}) = D(E_i, \operatorname{diag}(x), \operatorname{diag}(x), C') \, p_i . $$
Chia cho $p_i$ và cộng theo $i$. Vì $\sum_i E_i = I$, tổng ở vế phải là $D(I, \operatorname{diag}(x), \operatorname{diag}(x), C') = x^{\mathsf T} M x$. Vậy $\langle Ax, Ax \rangle_p \ge \langle x, Ax \rangle_p$, và mỗi trị riêng của $A$ đều $\ge 1$ hoặc $\le 0$.

*Bước 3.* Ma trận $S = P^{-1/2} M P^{-1/2}$ đối xứng và có các phần tử ngoài đường chéo dương, nên nó bất khả quy, và $P^{1/2} \mathbf 1$ là một vectơ riêng dương ứng với trị riêng $1$. Theo @lem:alfe-perron, $1$ là trị riêng lớn nhất, và nó là trị riêng đơn. Vậy $S$ có đúng một trị riêng dương. Theo điều kiện 5 của @lem:alfe-hyperbolic và nhận xét về phép đổi biến sau bổ đề đó, dạng $x^{\mathsf T} M y$ có một hướng dương. Điều kiện 3 với $w = \mathbf 1$ cho $Q(X, I)^2 \ge Q(X, X) Q(I, I)$ với $X = \operatorname{diag}(x)$.

*Bước 4.* Theo Bước 1, điều này chứng minh định lý cho $Y, C_3, \dots, C_k$ xác định dương, và giới hạn cho phần còn lại.
:::

## Vĩnh thức

Với các vectơ $b_1, \dots, b_k \in \mathbb{R}^k$, viết $\operatorname{per}(b_1, \dots, b_k)$ cho vĩnh thức của ma trận có các hàng $b_i$, như trong @prop:mixv-boxes. Định thức của $\sum_i \lambda_i \operatorname{diag}(b_i)$ là $\prod_j (\sum_i \lambda_i b_{ij})$, và hệ số của nó tại $\lambda_1 \cdots \lambda_k$ là vĩnh thức. Vậy
$$ k! \, D(\operatorname{diag}(b_1), \dots, \operatorname{diag}(b_k)) = \operatorname{per}(b_1, \dots, b_k) . $$ {#eq:alfe-per}

::: corollary cor:alfe-permanent (Một bất đẳng thức cho vĩnh thức) {lean="none: Mathlib có Matrix.permanent nhưng không có biệt thức hỗn hợp"}
Cho $b_1, \dots, b_k \in \mathbb{R}^k$, và giả thiết các tọa độ của $b_2, \dots, b_k$ đều $\ge 0$. Khi đó
$$ \operatorname{per}(b_1, b_2, b_3, \dots, b_k)^2 \ge \operatorname{per}(b_1, b_1, b_3, \dots, b_k) \, \operatorname{per}(b_2, b_2, b_3, \dots, b_k) . $$
:::

::: proof
Áp dụng @thm:alfe-mixed-discriminants cho $X = \operatorname{diag}(b_1)$, $Y = \operatorname{diag}(b_2)$ và $C_i = \operatorname{diag}(b_i)$, và dùng @eq:alfe-per. Một ma trận chéo có các phần tử $\ge 0$ thì nửa xác định dương.
:::

Nếu các tọa độ của $b_1$ cũng $\ge 0$, hệ quả suy ra từ @thm:alfe-main cho các hình hộp của @prop:mixv-boxes. Với các hàng $a_1 = (1, 2, 0)$, $a_2 = (3, 1, 1)$ và $a_3 = (2, 0, 5)$, ta được $\operatorname{per}(a_1, a_2, a_3) = 39$, $\operatorname{per}(a_1, a_1, a_3) = 20$ và $\operatorname{per}(a_2, a_2, a_3) = 34$, và $39^2 = 1521 \ge 680$. Chương trình tìm được $39$ và $D(\operatorname{diag}(a_1), \operatorname{diag}(a_2), \operatorname{diag}(a_3)) = 13/2 = 39/3!$.

Một ma trận có các phần tử $\ge 0$ là ma trận ngẫu nhiên kép nếu mỗi hàng và mỗi cột có tổng bằng $1$. Van der Waerden hỏi rằng có phải mỗi ma trận ngẫu nhiên kép cỡ $k \times k$ đều có vĩnh thức ít nhất bằng $k!/k^k$ hay không, với dấu bằng chỉ xảy ra cho ma trận có mọi phần tử bằng $1/k$. Falikman chứng minh cận này năm 1981 [@falikman1981]. Cùng năm đó, Egorychev cho một chứng minh của cận này và của trường hợp dấu bằng bằng bất đẳng thức Alexandrov [@egorychev1981]. Ta lấy các sự kiện này từ [@chanpak2024, Section 10.6] và không mở hai bài báo đó. @exr:alfe-waerden chứng minh các trường hợp $k = 2$ và $k = 3$.

::: check chk:alfe-discriminants

1. Tính $D(I, I, I)$ với $k = 3$ từ phần 1 của @lem:alfe-discriminant-rules, và kiểm tra kết quả bằng $D(A, \dots, A) = \det A$.
2. Dùng phần 3 để tính $D(E_1, E_2, I)$ với $k = 3$.
3. Trong @cor:alfe-permanent, vì sao các tọa độ của $b_1$ có thể có dấu bất kỳ, còn các tọa độ của $b_2$ thì không?
:::
