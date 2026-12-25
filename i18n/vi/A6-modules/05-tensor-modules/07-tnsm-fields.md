---
title: Tích tensor của các trường
source: content/A6-modules/05-tensor-modules/07-tnsm-fields.md
source_hash: "6bf1eae4"
translator: agent
reviewed_by: ""
---

## Ghép thêm một nghiệm trên một trường lớn hơn

@ex:tnsm-gaussian-mod-p và @prop:tnsm-cc có chung khuôn mẫu dưới đây.

::: theorem thm:tnsm-fields (Tích tensor với một nghiệm được ghép thêm) {lean="none: chứng minh cần một đẳng cấu từ tích tensor với một trường được ghép thêm một nghiệm lên một thương của một vành đa thức, một cách dựng dài mà Lean chưa có"}
Cho $k \subseteq L$ là các trường, $f \in k[x]$ monic bậc $n \geq 1$, và $K = k[x]/(f)$. Giả sử $f = g_1^{e_1} \cdots g_r^{e_r}$ trong $L[x]$, với các $g_i$ đôi một phân biệt, monic và bất khả quy.

1. Có một đẳng cấu $k$-đại số $K \otimes_k L \cong L[x]/(f)$ với $\bar x^j \otimes c \mapsto c\bar x^j$.
2. $L[x]/(f) \cong L[x]/(g_1^{e_1}) \times \dots \times L[x]/(g_r^{e_r})$.
3. $K \otimes_k L$ có một phần tử lũy linh khác không khi và chỉ khi có một $e_i \geq 2$. Nếu mọi $e_i = 1$, nó là tích của $r$ trường $L[x]/(g_i)$, có bậc $\deg g_i$ trên $L$.
:::

::: proof
1. Phần 3 của @thm:tnsm-algebra, áp dụng cho $\bar x \mapsto \bar x$ và cho phép nhúng của $L$, cho ánh xạ $h$ của phần 1. Ánh xạ này $L$-tuyến tính, và nó gửi $L$-cơ sở $\bar x^j \otimes 1$, $j < n$, của $K \otimes_k L$ (@prop:quo-polys-mod-p, @thm:tnsm-free) đến cơ sở $\bar x^j$ của $L[x]/(f)$.

2. Các đa thức monic bất khả quy phân biệt thì nguyên tố cùng nhau, nên các iđêan $(g_i^{e_i})$ đôi một nguyên tố cùng nhau (@def:rcrt-coprime), với tích là $(f)$. Áp dụng @thm:rcrt-crt.

3. Nếu $e_i \geq 2$, lớp của $g_i$ là một phần tử lũy linh khác không trong $L[x]/(g_i^{e_i})$. Nếu mọi $e_i = 1$, các $L[x]/(g_i)$ là các trường (@prop:rquo-irreducible-maximal), và một tích các trường không có phần tử lũy linh khác không.
:::

## Ba ví dụ

::: example ex:tnsm-sqrt2 (Hai bản sao của $\mathbb{Q}(\sqrt 2)$)
Cho $K = L = \mathbb{Q}(\sqrt 2)$, với $f = x^2 - 2 = (x - \sqrt 2)(x + \sqrt 2)$ trên $L$. Định lý cho
$$ \mathbb{Q}(\sqrt 2) \otimes_{\mathbb{Q}} \mathbb{Q}(\sqrt 2) \cong \mathbb{Q}(\sqrt 2) \times \mathbb{Q}(\sqrt 2), \qquad a \otimes b \mapsto (ab, \ \sigma(a)b) , $$
trong đó $\sigma(p + q\sqrt 2) = p - q\sqrt 2$.
:::

::: example ex:tnsm-cube-root (Hai bản sao của $\mathbb{Q}(\sqrt[3]{2})$)
Cho $\alpha = \sqrt[3]{2}$ và $K = L = \mathbb{Q}(\alpha)$. Trên $L$,
$$ x^3 - 2 = (x - \alpha)(x^2 + \alpha x + \alpha^2) . $$
Nhân tử bậc hai bất khả quy trên $L \subseteq \mathbb{R}$, vì các nghiệm $\alpha\omega$ và $\alpha\omega^2$ của nó không thực ($\omega = e^{2\pi i/3}$). Vậy
$$ \mathbb{Q}(\alpha) \otimes_{\mathbb{Q}} \mathbb{Q}(\alpha) \cong \mathbb{Q}(\alpha) \times \mathbb{Q}(\alpha)[x]/(x^2 + \alpha x + \alpha^2) . $$
Nhân tử thứ hai có bậc $6$ trên $\mathbb{Q}$ và chứa các nghiệm $\alpha$ và $\bar x$ của $x^3 - 2$, nên nó là một trường phân rã $\mathbb{Q}(\alpha, \alpha\omega)$.
:::

::: example ex:tnsm-inseparable (Một tích tensor có phần tử lũy linh)
Cho $k = \mathbb{F}_p(t)$ và $K = k(u)$ với $u^p = t$. Trên $K$, ánh xạ Frobenius (@prop:idom-frobenius-hom) cho
$$ x^p - t = x^p - u^p = (x - u)^p . $$
Vậy một nhân tử monic của $x^p - t$ trong $k[x]$ có bậc $0 < j < p$ là $(x - u)^j$, và hệ số $-ju$ của $x^{j-1}$ trong nó nằm trong $k$. Vì $j \neq 0$ trong $\mathbb{F}_p$, ta có $u \in k$, nên $t = (a/b)^p$ với các đa thức $a$ và $b$. Nhưng $\deg(t\,b^p) = 1 + p\deg b$ và $\deg a^p = p \deg a$ khác nhau. Vậy $x^p - t$ bất khả quy trên $k$, và $K = k[x]/(x^p - t)$ có bậc $p$.

Ở đây $r = 1$ và $e_1 = p$, nên $K \otimes_k K \cong K[x]/((x - u)^p)$. Khi đó $\varepsilon = u \otimes 1 - 1 \otimes u$ đi tới lớp khác không của $x - u$, và
$$ \varepsilon^p = u^p \otimes 1 - 1 \otimes u^p = t \otimes 1 - 1 \otimes t = 0 , $$
vì $t \in k$ chuyển được qua dấu tensor. Vậy $K \otimes_k K$ không phải là một tích các trường. @fig:tnsm-inseparable cho thấy các lũy thừa của $\varepsilon$.
:::

::: figure fig:tnsm-inseparable {fig=a6-tnsm-inseparable width=0.9}
Các lũy thừa của $\varepsilon = u \otimes 1 - 1 \otimes u$ trong $K \otimes_k K$ với $K = \mathbb{F}_p(t)(u)$, $u^p = t$, và $p = 2, 3, 5$. Mỗi mũi tên là phép nhân với $\varepsilon$. Các lũy thừa $1, \varepsilon, \dots, \varepsilon^{p-1}$ là một cơ sở của $K \otimes_k K \cong K[x]/((x - u)^p)$ trên $K$, và bước tiếp theo đi tới $0$.
:::

## Tính các nhân tử

Với các trường số, chỉ cần một phép phân tích trên $\mathbb{Q}$. Cho $C(f)$ và $C(g)$ là các ma trận đồng hành của $f$ và $g$ (@def:rcf-companion), có đa thức đặc trưng là $f$ và $g$ (@thm:rcf-cyclic-companion).

::: lemma lem:tnsm-kronecker-sum (Một phần tử sinh cho $K \otimes L$) {lean="none: chứng minh cần công thức nghiệm cho kết thức và một cách chọn làm cho một đa thức không có nhân tử bình phương, một lập luận dài mà Lean chưa có"}
Cho $f, g \in \mathbb{Q}[x]$ monic và bất khả quy, có bậc $m$ và $n$, với các nghiệm phức $\alpha_1, \dots, \alpha_m$ và $\beta_1, \dots, \beta_n$. Cho $K = \mathbb{Q}[x]/(f)$, $L = \mathbb{Q}[y]/(g)$ và $s \in \mathbb{Q}$. Cho $h$ là đa thức đặc trưng của $C(f) \otimes I_n + s\, I_m \otimes C(g)$:
$$ h(t) = \det\bigl(tI_{mn} - C(f) \otimes I_n - s\, I_m \otimes C(g)\bigr) = \prod_{i=1}^m \prod_{j=1}^n (t - \alpha_i - s\beta_j) . $$ {#eq:tnsm-kronecker-sum}
Nếu $h$ không có nghiệm bội thì $\mathbb{Q}[t]/(h) \cong K \otimes_{\mathbb{Q}} L$ qua $t \mapsto \tau = \bar x \otimes 1 + s(1 \otimes \bar y)$. Điều này đúng với mọi $s$ trừ hữu hạn giá trị.
:::

::: proof
Ma trận có các phần tử hữu tỉ, nên $h \in \mathbb{Q}[t]$. Theo @prop:tp-kronecker-eigen, áp dụng cho $C(f)$ và $s\,C(g)$, các trị riêng của nó tính cả bội là các tổng $\gamma_{ij} = \alpha_i + s\beta_j$, như trong @eq:tnsm-kronecker-sum.

Cho $\theta : \mathbb{Q}[t] \to A = K \otimes_{\mathbb{Q}} L$, có số chiều $mn$, gửi $t$ đến $\tau$. Vì $\dim A$ hữu hạn, $\ker \theta = (p_0)$ với một đa thức monic $p_0$. Phần 3 của @thm:tnsm-algebra ghép phép lấy giá trị tại $\alpha_i$ trên $K$ và tại $\beta_j$ trên $L$ thành $\chi_{ij} : A \to \mathbb{C}$, với $\chi_{ij}(\tau) = \gamma_{ij}$. Vậy $p_0(\gamma_{ij}) = \chi_{ij}(p_0(\tau)) = 0$ với $mn$ nghiệm phân biệt của $h$, và $h$ chia hết $p_0$. Nhưng $\mathbb{Q}[t]/(p_0)$ nhúng vào $A$, nên $\deg p_0 \leq mn$. Do đó $p_0 = h$, và $\theta$ là toàn ánh lên $A$.

Các đa thức bất khả quy trên $\mathbb{Q}$ có các nghiệm phân biệt, vì chúng nguyên tố cùng nhau với đạo hàm của chúng. Vậy $\gamma_{ij} = \gamma_{kl}$ với $(i, j) \neq (k, l)$ buộc $j \neq l$ và $s = (\alpha_k - \alpha_i)/(\beta_j - \beta_l)$. Điều này loại đi hữu hạn giá trị $s$.
:::

Vậy $K \otimes_{\mathbb{Q}} L \cong \prod_i \mathbb{Q}[t]/(h_i)$ với $h_i$ chạy qua các nhân tử monic bất khả quy của $h$ (@thm:rcrt-crt). Khi $f, g \in \mathbb{Z}[x]$ và $s \in \mathbb{Z}$, ta có $h \in \mathbb{Z}[t]$. Theo bổ đề Gauss (@thm:pring-gauss-lemma) ở dạng @prop:pring-irreducible-over-fraction-field, các nhân tử monic của nó trong $\mathbb{Q}[t]$ có hệ số nguyên. Vậy ta có thể tìm mỗi $h_i$ từ các nghiệm xấp xỉ rồi kiểm tra nó một cách chính xác.

::: algorithm alg:tnsm-fields (Các nhân tử của một tích tensor của các trường số) {lean="none: chứng minh rằng phương pháp đúng dựa vào tích tensor của các trường và bổ đề phần tử sinh của chương này, mà Lean chưa có"}
Đầu vào: các đa thức monic bất khả quy $f, g \in \mathbb{Z}[x]$ bậc $m$ và $n$. Đầu ra: các nhân tử monic bất khả quy $h_1, \dots, h_r$ của $h$, với $\mathbb{Q}[x]/(f) \otimes_{\mathbb{Q}} \mathbb{Q}[y]/(g) \cong \prod_i \mathbb{Q}[t]/(h_i)$.

1. với $s = 1, 2, 3, \dots$
2. | tính chính xác $h$, đa thức đặc trưng của $C(f) \otimes I_n + s\, I_m \otimes C(g)$
3. | dừng khi $\gcd(h, h') = 1$
4. tính xấp xỉ $mn$ nghiệm phức của $h$
5. với $d = 1, 2, \dots, mn$, và với mỗi tập $S$ gồm $d$ nghiệm chưa được dùng
6. | làm tròn các hệ số của $\prod_{\gamma \in S}(t - \gamma)$ thành số nguyên, được $q$
7. | nếu $q$ chia hết $h$ một cách chính xác trong $\mathbb{Z}[t]$, xuất $q$, đánh dấu các nghiệm trong $S$ là đã dùng, và thay $h$ bằng $h/q$
8. dừng khi $h = 1$
:::

Mỗi $q$ đều bất khả quy, vì một nhân tử thực sự sẽ đến từ một tập nhỏ hơn, đã được tìm thấy trước đó. Một $q$ sai sẽ không qua được phép chia chính xác ở bước 7, nên nó không bao giờ được xuất ra. Hàm `FieldFactors(f, g []int64)` trong `examples/A6/tensor` làm theo các bước này. Nó dựng ma trận của bước 2 bằng tích Kronecker của `examples/A2/tensor` và tính chính xác đa thức đặc trưng của ma trận đó:

```go file=examples/A6/tensor/tensor.go region=norm
X, Y := companion(f), companion(g)
A := a2.Kron(X, identity(len(g)-1))
B := a2.Kron(identity(len(f)-1), Y)
n := len(A)
m := make([][]*big.Rat, n)
for i := range m {
    m[i] = make([]*big.Rat, n)
    for j := range m[i] {
        m[i][j] = new(big.Rat).SetInt64(int64(A[i][j]) + s*int64(B[i][j]))
    }
}
return charPoly(m)
```

::: example ex:tnsm-field-factors (Thuật toán trên hai ví dụ)
Với $f = g = x^2 - 2$, $s = 1$ cho $h = t^2(t^2 - 8)$, có nghiệm kép $0$. Độ dịch $s = 2$ cho
$$ h = t^4 - 20t^2 + 36 = (t^2 - 2)(t^2 - 18) , $$
hai trường bậc $2$, như trong @ex:tnsm-sqrt2.

Với $f = g = x^3 - 2$, $s = 1$ lại thất bại, vì $\alpha_i + \alpha_j = \alpha_j + \alpha_i$. Với $s = 2$,
$$ h = t^9 - 54t^6 + 108t^3 - 5832 = (t^3 - 54)(t^6 + 108) . $$
@fig:tnsm-fields cho thấy các nghiệm: $t^3 - 54$ cho $\mathbb{Q}(\alpha)$, và $t^6 + 108$ cho trường bậc $6$ trong @ex:tnsm-cube-root.
:::

::: figure fig:tnsm-fields {fig=a6-tnsm-fields width=0.9}
(a) Các nghiệm $\alpha_1 = \sqrt[3]{2}$, $\alpha_2$ và $\alpha_3$ của $x^3 - 2$. (b) Chín nghiệm $\alpha_i + 2\alpha_j$ của $h$ với $s = 2$. Ba số $3\alpha_i$ trên đường tròn ngoài là các nghiệm của $t^3 - 54$, nhân tử $\mathbb{Q}(\sqrt[3]{2})$. Sáu số với $i \neq j$ trên đường tròn trong là các nghiệm của $t^6 + 108$, nhân tử bậc $6$.
:::

::: check chk:tnsm-fields
1. Hãy mô tả $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{R}$ bằng @thm:tnsm-fields.
2. Vì sao $\mathbb{Q}(\sqrt 2) \otimes_{\mathbb{Q}} \mathbb{Q}(\sqrt 3)$ không có phần tử lũy đẳng nào khác $0$ và $1$?
3. Cho $f = g$ có bậc $m \geq 2$. Vì sao độ dịch $s = -1$ không bao giờ cho một đa thức $h$ có các nghiệm phân biệt?
:::
