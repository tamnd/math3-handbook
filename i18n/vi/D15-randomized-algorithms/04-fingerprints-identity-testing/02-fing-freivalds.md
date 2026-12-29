---
title: "Phép kiểm tra Freivalds"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/02-fing-freivalds.md
source_hash: "8e56c8da"
translator: agent
reviewed_by: ""
---

Cho $R$ là một vành giao hoán, chẳng hạn các số nguyên, các số hữu tỷ hay trường $\mathbb{F}_p$ có $p$ phần tử. Cho $A$, $B$ và $C$ là các ma trận $n \times n$ với các phần tử trong $R$. Ta muốn biết $AB = C$ có đúng không. Mô hình tính toán là máy RAM theo từ của D12, có thêm một đồng xu cân đối, hoặc một số phân phối đều trong $\{1, \dots, k\}$, với chi phí đơn vị. Trong mục này, một phép cộng, một phép trừ, một phép nhân hay một phép so sánh hai phần tử tốn một bước. Phương pháp ở trường học tính $AB$ với $n^3$ phép nhân và $n^2(n - 1)$ phép cộng, rồi so sánh $n^2$ phần tử. Một tích của một ma trận với một vectơ chỉ tốn $n^2$ phép nhân và $n(n - 1)$ phép cộng. Phép kiểm tra Freivalds dùng ba tích như vậy và không dùng tích nào của hai ma trận.

::: algorithm alg:fing-freivalds (Phép kiểm tra Freivalds)
1. cho trước các ma trận $A$, $B$, $C$ cỡ $n \times n$ trên một vành giao hoán $R$
2. chọn $r = (r_1, \dots, r_n)$ trong $\{0, 1\}^n$: mỗi $r_j$ là $0$ hoặc $1$ với xác suất $\frac{1}{2}$, một cách độc lập
3. tính $x = Br$, rồi $y = Ax$, rồi $z = Cr$
4. nếu $y = z$, trả về “$AB = C$”; nếu không, trả về “$AB \ne C$”
:::

Đây là **thuật toán Freivalds** [@freivalds1979]. Dòng 3 tốn $3n^2$ phép nhân và $3n(n - 1)$ phép cộng, và dòng 4 tốn $n$ phép so sánh. Vậy phép kiểm tra mất $O(n^2)$ bước, so với $n^3$ phép nhân cho tích. @fig:fing-freivalds so sánh hai cách.

::: figure fig:fing-freivalds {fig=d15-fing-freivalds width=0.85}
Hai cách kiểm tra $AB = C$. Phía trên: tích $AB$ tốn $n^3$ phép nhân. Phía dưới: phép kiểm tra Freivalds tính $Br$, rồi $A(Br)$, và cả $Cr$, mỗi tích với $n^2$ phép nhân, rồi so sánh hai vectơ.
:::

::: theorem thm:fing-freivalds (Phép kiểm tra Freivalds) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Cho $R$ là một vành giao hoán, cho $A$, $B$, $C$ là các ma trận $n \times n$ trên $R$, và cho $r$ phân phối đều trong $\{0, 1\}^n$. Nếu $AB = C$ thì $A(Br) = Cr$ với mọi $r$. Nếu $AB \ne C$ thì
$$ \mathbb{P}\bigl(A(Br) = Cr\bigr) \le \frac{1}{2} . $$
:::

::: proof
Đặt $D = AB - C$. Tích ma trận có tính kết hợp và phân phối đối với tổng, nên $A(Br) - Cr = (AB)r - Cr = Dr$. Nếu $AB = C$ thì $D = 0$ và $Dr = 0$ với mọi $r$.

Bây giờ cho $AB \ne C$. Khi đó $D$ có một phần tử $d_{ij} \ne 0$. Tọa độ $i$ của $Dr$ là
$$ (Dr)_i = d_{ij} r_j + c , \qquad c = \sum_{k \ne j} d_{ik} r_k . $$
Số $c$ chỉ phụ thuộc vào các tọa độ $r_k$ với $k \ne j$. Chia $2^n$ vectơ của $\{0, 1\}^n$ thành $2^{n-1}$ cặp, trong đó hai vectơ của một cặp chỉ khác nhau ở tọa độ $j$. Hai vectơ của một cặp có cùng $c$. Giả sử cả hai đều có $(Dr)_i = 0$. Vectơ với $r_j = 0$ cho $c = 0$, và khi đó vectơ với $r_j = 1$ cho $d_{ij} = d_{ij} + c = 0$. Điều này mâu thuẫn với $d_{ij} \ne 0$. Vậy trong mỗi cặp có nhiều nhất một vectơ với $Dr = 0$. Do đó nhiều nhất $2^{n-1}$ trong $2^n$ vectơ cho $Dr = 0$, và mỗi vectơ có xác suất $2^{-n}$.
:::

Chứng minh không bao giờ dùng phép chia, nên nó đúng trong mọi vành giao hoán, kể cả một vành có ước của không như $\mathbb{Z}/4$. Chứng minh dùng việc $r_j$ chỉ nhận hai giá trị $0$ và $1$. Với hai giá trị $0$ và $2$ trong $\mathbb{Z}/4$ thì nó hỏng: với $d_{ij} = 2$, cả hai giá trị đều cho $d_{ij} r_j = 0$.

Theo lời của @def:mcut-monte-carlo, phép kiểm tra này là một thuật toán Monte Carlo có sai số một phía. Câu trả lời “$AB \ne C$” luôn đúng, vì một vectơ $r$ với $A(Br) \ne Cr$ chứng minh điều đó. Hãy chỉ nói “$AB = C$” nếu $k$ lần chạy với các vectơ độc lập đều nói như vậy. Khi đó xác suất sai nhiều nhất là $2^{-k}$ khi $AB \ne C$.

::: example ex:fing-freivalds-three (Một phần tử sai)
Cho
$$ A = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 2 & 0 & 1 \end{pmatrix} ,
    \quad B = \begin{pmatrix} 1 & 0 & 2 \\ 3 & 1 & 0 \\
    0 & 2 & 1 \end{pmatrix} ,
    \quad AB = \begin{pmatrix} 7 & 2 & 2 \\ 3 & 7 & 3 \\
    2 & 2 & 5 \end{pmatrix} . $$
Cho $C$ bằng $AB$ trừ tại phần tử $(2, 3)$, ở đó $C$ có $4$ thay vì $3$. Bảng sau liệt kê cả tám vectơ $r$, viết thành hàng.

| $r$ | $Br$ | $A(Br)$ | $Cr$ | trả lời |
| --- | --- | --- | --- | --- |
| $(0, 0, 0)$ | $(0, 0, 0)$ | $(0, 0, 0)$ | $(0, 0, 0)$ | $AB = C$ |
| $(0, 0, 1)$ | $(2, 0, 1)$ | $(2, 3, 5)$ | $(2, 4, 5)$ | $AB \ne C$ |
| $(0, 1, 0)$ | $(0, 1, 2)$ | $(2, 7, 2)$ | $(2, 7, 2)$ | $AB = C$ |
| $(0, 1, 1)$ | $(2, 1, 3)$ | $(4, 10, 7)$ | $(4, 11, 7)$ | $AB \ne C$ |
| $(1, 0, 0)$ | $(1, 3, 0)$ | $(7, 3, 2)$ | $(7, 3, 2)$ | $AB = C$ |
| $(1, 0, 1)$ | $(3, 3, 1)$ | $(9, 6, 7)$ | $(9, 7, 7)$ | $AB \ne C$ |
| $(1, 1, 0)$ | $(1, 4, 2)$ | $(9, 10, 4)$ | $(9, 10, 4)$ | $AB = C$ |
| $(1, 1, 1)$ | $(3, 4, 3)$ | $(11, 13, 9)$ | $(11, 14, 9)$ | $AB \ne C$ |

Ở đây $D = AB - C$ chỉ có một phần tử khác không là $d_{23} = -1$, nên $Dr = 0$ khi và chỉ khi $r_3 = 0$. Phép kiểm tra tìm ra lỗi với bốn vectơ có $r_3 = 1$, nên nó sai với xác suất đúng bằng $\frac{1}{2}$. Cận của @thm:fing-freivalds đạt được.
:::

Chương trình kiểm thử `TestFreivaldsAllTwoByTwo` của gói Go chạy phép kiểm tra này trên cả $16^3 = 4096$ bộ ba ma trận $2 \times 2$ có các phần tử trong $\{0, 1\}$, trên các số nguyên. Với $207$ bộ ba ta có $AB = C$, và cả bốn vectơ đều cho qua. Trong $3889$ bộ ba còn lại, $1612$ bộ qua được với đúng hai trong bốn vectơ và $2277$ bộ với đúng một vectơ, đó là vectơ $r = 0$. Không bộ ba nào với $AB \ne C$ qua được nhiều lần hơn, đúng như @thm:fing-freivalds nói.

```go file=examples/D15/fingerprint/fingerprint.go region=freivalds
// Freivalds returns true when A(Br) = Cr. It uses three products of a matrix and a vector, so about 3n^2
// multiplications, and it never multiplies two matrices.
func Freivalds(a, b, c Mat, r []int64) bool {
    abr := MatVec(a, MatVec(b, r))
    cr := MatVec(c, r)
    for i := range abr {
        if abr[i] != cr[i] {
            return false
        }
    }
    return true
}
```

Cũng phép kiểm tra này dùng được cho các khẳng định khác về tích. Để kiểm tra một ma trận $B$ được cho là nghịch đảo của $A$, hãy so sánh $A(Br)$ với $r$. Đây là phép kiểm tra với $C = I$, và nó tốn hai tích của một ma trận với một vectơ.

::: pitfall pit:fing-freivalds-fixed (Một vectơ cố định)
Một phép kiểm tra với một vectơ cố định, chẳng hạn $r = (1, 1, \dots, 1)$, không phải là một phép kiểm tra tốt. Nó chỉ kiểm tra rằng các tổng theo hàng của $AB$ và của $C$ khớp nhau. Với $C = AB + D$, trong đó $D = \begin{pmatrix} 1 & -1 \\ 0 & 0 \end{pmatrix}$, nó luôn nói “$AB = C$”. Cận của @thm:fing-freivalds đúng với mỗi đầu vào vì $r$ được chọn sau đầu vào, một cách ngẫu nhiên. Không đầu vào nào là xấu với nhiều vectơ.
:::

::: check chk:fing-freivalds

1. Vì sao vectơ $r = 0$ luôn qua được phép kiểm tra?
2. Cần bao nhiêu lần chạy độc lập để xác suất sai nhiều nhất là $10^{-6}$?
3. Đếm số bước của dòng 3 với $n = 1000$, và so sánh với $10^9$ phép nhân của phương pháp ở trường học.
:::
