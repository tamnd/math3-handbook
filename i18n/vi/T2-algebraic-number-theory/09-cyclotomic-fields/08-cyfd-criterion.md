---
title: "Tiêu chuẩn Kummer và các số nguyên tố không chính quy"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/08-cyfd-criterion.md
source_hash: "c5bf1df1"
translator: agent
reviewed_by: ""
---

Định lý của Mục 6 cần các số nguyên tố chính quy, và định nghĩa của một số nguyên tố chính quy cần nhóm lớp của một trường lớn. Với $p = 37$, trường có bậc $36$. Kummer tìm ra một phép thử chỉ dùng các số hữu tỉ. Trong mục này, ta phát biểu nó và dùng nó. Ta cũng mô tả những gì đã biết về trường hợp thứ hai.

## Các số Bernoulli

Các số Bernoulli $B_0, B_1, B_2, \dots$ là các số hữu tỉ với $\frac{z}{e^z - 1} = \sum_{k \geq 0} B_k\frac{z^k}{k!}$. Theo N5, @prop:laur-bernoulli, chúng được cho bởi $B_0 = 1$ và
$$ \sum_{j=0}^{k} \binom{k+1}{j}B_j = 0 \quad \text{với } k \geq 1 . $$ {#eq:cyfd-bernoulli}
Vậy $B_1 = -\frac12$, và $B_k = 0$ với mọi $k \geq 3$ lẻ. Các giá trị tiếp theo là
$$ B_2 = \tfrac16, \quad B_4 = -\tfrac1{30}, \quad B_6 = \tfrac1{42}, \quad B_8 = -\tfrac1{30}, \quad B_{10} = \tfrac5{66}, \quad B_{12} = -\tfrac{691}{2730} . $$

::: theorem thm:cyfd-criterion (Tiêu chuẩn Kummer) {lean="none: tiêu chuẩn Kummer qua các số Bernoulli cần công thức số lớp giải tích cho các trường chia đường tròn, mà Mathlib không có"}
Cho $p$ là một số nguyên tố lẻ. Khi đó $p$ chính quy khi và chỉ khi $p$ không chia hết tử số của số nào trong các số $B_2, B_4, \dots, B_{p-3}$.
:::

Ta phát biểu **tiêu chuẩn Kummer** mà không chứng minh. Chứng minh của nó dùng một công thức cho số lớp của $\mathbb{Q}(\zeta_p)$ đến từ giải tích. Cuốn sách của Washington có chứng minh này [@washington1997], và Chương 10 chứng minh công thức số lớp mà nó dựa vào. Với $p = 3$, danh sách là rỗng, và với $p = 5$, nó chỉ có $B_2 = \frac16$. Vậy tiêu chuẩn khớp với @prop:cyfd-euclidean. Số nguyên tố $691$ chia hết tử số của $B_{12}$, nên $691$ không chính quy.

## Tính toán với tiêu chuẩn

Các tử số tăng nhanh. Tử số của $B_{32}$ là $-7709321041217 = -37 \cdot 683 \cdot 305065927$. Vậy $37$ không chính quy. Với một $p$ lớn hơn, ta không cần các số chính xác. Trong @eq:cyfd-bernoulli, hệ số của $B_k$ là $k + 1$, và với $k \leq p - 3$ nó không chia hết cho $p$. Vậy theo quy nạp $p$ không chia hết mẫu số của $B_k$ nào với $k \leq p - 3$, và ta có thể tính tất cả chúng trong $\mathbb{F}_p$.

::: algorithm alg:cyfd-irregular (Các số nguyên tố không chính quy)
Đầu vào: một số nguyên tố lẻ $p$. Đầu ra: các số chẵn $k \leq p - 3$ mà $p$ chia hết tử số của $B_k$. Số nguyên tố $p$ chính quy khi và chỉ khi danh sách rỗng.

```go file=examples/T2/cyclotomic/cyclotomic.go region=irregular
// BernoulliMod returns the classes of the Bernoulli numbers B_0, ..., B_{p-3}
// modulo the odd prime p. None of them has p in its denominator.
func BernoulliMod(p int64) []int64 {
    inv := make([]int64, p) // inv[a]*a = 1 in F_p
    inv[1] = 1
    for a := int64(2); a < p; a++ {
        inv[a] = (p - p/a) * inv[p%a] % p
    }
    b := make([]int64, p-2)
    b[0] = 1
    for k := int64(1); k <= p-3; k++ {
        sum, c := int64(0), int64(1) // c is the binomial (k+1 over j)
        for j := int64(0); j < k; j++ {
            sum = (sum + c*b[j]) % p
            c = c * (k + 1 - j) % p * inv[j+1] % p
        }
        b[k] = (p - sum) * inv[k+1] % p
    }
    return b
}

// Irregular returns the even k with 2 <= k <= p-3 for which p divides the
// numerator of B_k. By Kummer's criterion p is regular if there is none.
func Irregular(p int64) []int64 {
    var ks []int64
    for k, b := range BernoulliMod(p) {
        if k > 0 && k%2 == 0 && b == 0 {
            ks = append(ks, int64(k))
        }
    }
    return ks
}
```
:::

::: lean alg:cyfd-irregular
:::

Thời gian tỉ lệ với $p^2$. Điều này đủ tốt cho mọi $p$ tới vài nghìn.

::: example ex:cyfd-irregular (Các số nguyên tố không chính quy dưới 200)
Các số nguyên tố không chính quy dưới $200$ là
$$ 37, \quad 59, \quad 67, \quad 101, \quad 103, \quad 131, \quad 149, \quad 157 . $$
Các chỉ số $k$ là $32$, $44$, $58$, $68$, $24$, $22$ và $130$ với bảy số đầu. Số nguyên tố $157$ chia hết hai tử số, của $B_{62}$ và $B_{110}$. Vậy $37$ trong $45$ số nguyên tố lẻ dưới $200$ là chính quy (@fig:cyfd-irregular).
:::

::: figure fig:cyfd-irregular {fig=t2-cyfd-irregular width=0.95}
Các số nguyên tố lẻ dưới $200$. Tám ô tô đậm là các số nguyên tố không chính quy, với các chỉ số $k$ của các số Bernoulli $B_k$ mà chúng chia hết tử số.
:::

Trong $166$ số nguyên tố từ $5$ tới $1000$, có $64$ số không chính quy, khoảng $39$ phần trăm. Một mô hình với các thặng dư ngẫu nhiên khớp với điều này. Số nguyên tố $p$ có $\frac{p-3}{2}$ cơ hội để chia hết một tử số, mỗi cơ hội có xác suất $\frac1p$. Vậy xác suất không lần nào thành công là khoảng $e^{-1/2} = 0.607$ với $p$ lớn. Đây là một phỏng đoán chứ không phải một chứng minh. Người ta thậm chí chưa biết có vô hạn số nguyên tố chính quy hay không. Với các số nguyên tố không chính quy thì có một định lý.

::: theorem thm:cyfd-infinite (Jensen 1915) {lean="none: chứng minh dùng tiêu chuẩn Kummer qua các số Bernoulli, mà Mathlib không có"}
Có vô hạn số nguyên tố không chính quy.
:::

Jensen công bố chứng minh đầu tiên [@jensen1915]. Trong @exr:cyfd-infinitely-many, bạn chứng minh định lý theo cách của Carlitz [@carlitz1954], từ tiêu chuẩn Kummer và hai định lý đã biết về các số Bernoulli được phát biểu ở đó.

## Trường hợp thứ hai

Kummer chứng minh nhiều hơn trường hợp thứ nhất.

::: theorem thm:cyfd-regular-flt (Kummer 1850) {lean="none: Mathlib không có định lý Kummer về phương trình Fermat cho các số nguyên tố chính quy"}
Nếu $p$ là một số nguyên tố chính quy thì không có các số nguyên $x, y, z$ với $x^p + y^p = z^p$ và $xyz \neq 0$.
:::

Ta không chứng minh định lý này ở đây [@kummer1850; @edwards1977]. Nhưng ta có thể nói chứng minh trông như thế nào, vì @thm:cyfd-three là một ví dụ của nó. Cho $p \mid z$. Bây giờ mọi nhân tử $x + \zeta^i y$ chia hết cho $\lambda$, và đúng một trong số đó chia hết cho $\lambda^2$. Sau khi chia cho $\lambda$, các iđêan nguyên tố cùng nhau, và tính chính quy của $p$ cho các số mà lũy thừa bậc $p$ của chúng là các nhân tử, sai khác các đơn vị. Một hệ thức tuyến tính giữa ba nhân tử là một phương trình mới
$$ x_1^p + \varepsilon y_1^p = \varepsilon_1\lambda^{mp}z_1^p $$
với các đơn vị $\varepsilon$ và $\varepsilon_1$ và một số mũ nhỏ hơn của $\lambda$. Để xuống thang, ta cần $\varepsilon$ là một lũy thừa bậc $p$. Phương trình cho thấy $\varepsilon$ đồng dư với một số nguyên modulo $p$. Với $p = 3$, ở chỗ này ta đã dùng $\varepsilon = \pm1$ (@lem:cyfd-unit-three). Với trường hợp tổng quát, Kummer chứng minh khẳng định sau. Nó cũng được gọi là bổ đề Kummer, và nó sâu hơn @lem:cyfd-kummer-units nhiều.

::: theorem thm:cyfd-second-lemma (Các đơn vị là lũy thừa bậc $p$) {lean="none: bổ đề thứ hai của Kummer về đơn vị cần các phương pháp p-adic cho số lớp mà Mathlib không có"}
Cho $p$ là một số nguyên tố chính quy, và cho $u$ là một đơn vị của $\mathbb{Z}[\zeta]$ đồng dư với một số nguyên modulo $p$. Khi đó $u$ là lũy thừa bậc $p$ của một đơn vị.
:::

Khẳng định này được phát biểu mà không chứng minh [@washington1997]. Một chứng minh nghiên cứu mở rộng của $\mathbb{Q}(\zeta)$ bằng một căn bậc $p$ của $u$. Nếu $u$ không phải một lũy thừa bậc $p$ thì đây là một mở rộng không phân nhánh có bậc $p$, và lý thuyết trường các lớp tìm ra một lớp cấp $p$. Với một số nguyên tố không chính quy, trường hợp thứ hai cần những phương pháp khác.

::: check chk:cyfd-criterion
1. Dùng @eq:cyfd-bernoulli modulo $7$ để tính các lớp của $B_2$ và $B_4$ trong $\mathbb{F}_7$. $7$ có chính quy không?
2. Tử số của $B_{16}$ là $-3617$, số đối của một số nguyên tố. Điều này nói gì về số nguyên tố $3617$?
3. Từ các giá trị ở trên, chứng tỏ rằng $11$ và $13$ là chính quy. Bạn cần những $B_k$ nào cho mỗi số?
:::
