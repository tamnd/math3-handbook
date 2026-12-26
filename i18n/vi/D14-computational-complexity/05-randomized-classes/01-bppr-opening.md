---
title: "Kiểm tra một tích"
source: content/D14-computational-complexity/05-randomized-classes/01-bppr-opening.md
source_hash: "414d3eca"
translator: agent
reviewed_by: ""
---

Một chương trình đã nhân hai ma trận $A$ và $B$ có $n$ hàng và $n$ cột. Chương trình nói rằng tích là $C$. Bạn kiểm tra điều đó như thế nào? Bạn có thể nhân lại. Phương pháp thông thường cần $n^3$ phép nhân số, tức là $10^9$ phép nhân với $n = 1000$.

Năm 1979, R. Freivalds đưa ra một phép kiểm tra dùng đồng xu [@freivalds1979]. Tung $n$ đồng xu để được một vectơ $r$ có các phần tử $0$ và $1$. Tính $Br$, rồi $A(Br)$, rồi $Cr$. Trả lời “có” nếu $A(Br) = Cr$, và “không” nếu $A(Br) \neq Cr$. Phép kiểm tra này không bao giờ tính $AB$.

::: proposition prop:bppr-freivalds (Phép kiểm tra Freivalds) {lean="none: Mathlib chưa có mô hình cho chi phí, và cũng chưa có cận này cho xác suất sai"}
Cho $A$, $B$, $C$ là các ma trận nguyên cỡ $n \times n$, và cho $r \in \{0, 1\}^n$ có phân phối đều.

1. Nếu $AB = C$, thì $A(Br) = Cr$ với mọi $r$.
2. Nếu $AB \neq C$, thì $\Pr[A(Br) \neq Cr] \geq \frac12$.
3. Phép kiểm tra dùng không quá $3n^2$ phép nhân số.
:::

::: proof
Phần 1 đúng vì $A(Br) = (AB)r$. Với Phần 3, mỗi tích trong ba tích của một ma trận với một vectơ cần $n^2$ phép nhân.

Với Phần 2, đặt $D = AB - C$ và giả sử $D_{ij} \neq 0$. Phần tử thứ $i$ của $A(Br) - Cr = Dr$ là
$$ (Dr)_i = D_{ij} r_j + \sum_{l \neq j} D_{il} r_l . $$
Hãy tung đồng xu $r_j$ sau cùng. Khi các đồng xu khác đã rơi, tổng ở vế phải là cố định. Hai giá trị của $r_j$ cho hai giá trị khác nhau của $(Dr)_i$, nên nhiều nhất một trong hai giá trị này là $0$. Vậy $(Dr)_i \neq 0$ với xác suất ít nhất là $\frac12$.
:::

Với $n = 1000$, đó là ba triệu phép nhân thay cho $10^9$ phép nhân. Phần 2 đúng với mọi ma trận sai $C$, kể cả một ma trận do đối thủ chọn, vì các đồng xu được tung sau khi $C$ đã cố định.

::: example ex:bppr-freivalds (Một phần tử sai)
Đặt
$$ A = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 2 & 0 & 1 \end{pmatrix}, \quad B = \begin{pmatrix} 1 & 0 & 2 \\ 3 & 1 & 0 \\ 0 & 4 & 1 \end{pmatrix}, \quad AB = \begin{pmatrix} 7 & 2 & 2 \\ 3 & 13 & 3 \\ 2 & 4 & 5 \end{pmatrix} . $$
Gọi $C$ là ma trận $AB$ với $5$ thay cho số $4$ ở hàng cuối cùng. Khi đó $D = AB - C$ có đúng một phần tử khác $0$, là phần tử $-1$ ở hàng $3$ và cột $2$. Vậy $Dr = (0, 0, -r_2)$. Phép kiểm tra tìm ra lỗi khi và chỉ khi $r$ là một trong bốn vectơ có $r_2 = 1$ (@fig:bppr-freivalds). Vậy không thể cải thiện cận $\frac12$ trong mệnh đề.
:::

::: figure fig:bppr-freivalds {fig=d14-bppr-freivalds width=0.95}
Tám vectơ $r \in \{0, 1\}^3$ là các đỉnh của một hình lập phương. Bên trái là ma trận $C$ của @ex:bppr-freivalds: bốn đỉnh tô đặc tìm ra lỗi, còn bốn đỉnh rỗng thì không. Bên phải là một ma trận có các sai lệch bằng $1$ ở hàng $3$, tại các cột $1$ và $2$: ở đây sáu đỉnh tìm ra lỗi.
:::

Hình thứ hai cho thấy nhiều phần tử sai hơn không phải lúc nào cũng giúp được nhiều. Với các sai lệch $D_{31} = 1$ và $D_{32} = 1$, vectơ $r$ tìm ra lỗi nếu $r_1 + r_2 \neq 0$. Điều kiện này đúng với sáu trong tám vectơ.

Dưới đây là phép kiểm tra dưới dạng chương trình. Hàm `Agree` là phép kiểm tra cho một vectơ, và hàm `Freivalds` lặp lại phép kiểm tra đó.

```go file=examples/D14/random/random.go region=freivalds
// Agree says if A(Br) = Cr. If AB = C, then it is true for each vector r.
func Agree(a, b, c Matrix, r []int64) bool {
    left, right := a.Apply(b.Apply(r)), c.Apply(r)
    for i := range left {
        if left[i] != right[i] {
            return false
        }
    }
    return true
}

// Freivalds makes k tests with random vectors of zeros and ones.
func Freivalds(a, b, c Matrix, k int, rng *rand.Rand) bool {
    r := make([]int64, len(a))
    for range k {
        for j := range r {
            r[j] = rng.Int64N(2)
        }
        if !Agree(a, b, c, r) {
            return false
        }
    }
    return true
}
```

Nếu $C$ sai, thì xác suất để cả $k$ vectơ độc lập đều bỏ sót lỗi không vượt quá $2^{-k}$. Với $k = 30$, xác suất này nhỏ hơn $10^{-9}$. Với $n = 1000$, $30$ phép kiểm tra này dùng $90$ triệu phép nhân, vẫn ít hơn $10^9$ rất nhiều.

Câu trả lời “không” của phép kiểm tra này luôn đúng, còn câu trả lời “có” có thể sai. Các phép kiểm tra khác có thể sai ở cả hai phía. Mục tiếp theo cố định mô hình và các lớp.

::: check chk:bppr-opening
1. Giả sử mọi phần tử của $D = AB - C$ đều bằng $1$, với $n = 3$. Có bao nhiêu vectơ trong tám vectơ không tìm ra lỗi?
2. Vì sao chứng minh của Phần 2 không còn đúng nếu $r$ là một vectơ cố định và $C$ được chọn sau đó?
3. Giả sử các phần tử của $r$ độc lập và có phân phối đều trên $\{0, 1, \dots, 9\}$. Khi đó bạn được cận nào trong Phần 2?
:::
