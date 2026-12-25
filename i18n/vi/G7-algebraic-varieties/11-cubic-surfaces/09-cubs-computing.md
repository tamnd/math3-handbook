---
title: "Tìm các đường thẳng"
source: content/G7-algebraic-varieties/11-cubic-surfaces/09-cubs-computing.md
source_hash: "fccf5242"
translator: agent
reviewed_by: ""
---

## Các đường thẳng trên một trường hữu hạn

Cho $S = V(F)$ là một mặt bậc ba trơn có phương trình với các hệ số trong $\mathbb{F}_q$. Một đường thẳng sinh bởi hai điểm trên $\mathbb{F}_q$ được gọi là một *đường thẳng trên $\mathbb{F}_q$*. Theo @thm:grsm-cells có $(q^2 + 1)(q^2 + q + 1)$ đường thẳng như vậy trong không gian, nên với $q$ nhỏ một chương trình có thể thử tất cả.

::: algorithm alg:cubs-lines (Các đường thẳng của một mặt bậc ba trên $\mathbb{F}_q$)
*Đầu vào:* một dạng $F$ bậc $3$ theo bốn biến trên $\mathbb{F}_q$, với $q \ge 3$. *Đầu ra:* mọi đường thẳng trên $\mathbb{F}_q$ mà trên đó $F$ bằng $0$.

1. Với mỗi cách chọn hai cột trụ, duyệt qua các ma trận bậc thang rút gọn với các hàng $u$ và $v$.
2. Tính $F(u)$ và $F(su + v)$ với mọi $s \in \mathbb{F}_q$. Giữ lại đường thẳng nếu cả $q + 1$ giá trị này đều bằng $0$.
:::

Phép thử này đúng: trên đường thẳng, $F$ bằng $0$ hoặc là một dạng bậc $3$ theo hai biến, và một dạng như vậy có nhiều nhất là $3 < q + 1$ không điểm.

```go file=examples/G7/cubic/cubic.go region=lines
// Contains tells whether F is 0 on L. It looks at the points sU + V and U.
// These are at least four points if the field has three or more elements.
func (F Cubic) Contains(f Field, L Line) bool {
    if F.At(f, L.U) != 0 {
        return false
    }
    for s := range f.Q {
        v := L.V
        for i := range v {
            v[i] = f.Add[f.Mul[s][L.U[i]]][v[i]]
        }
        if F.At(f, v) != 0 {
            return false
        }
    }
    return true
}
```

| Mặt | Trường | Đường thẳng | Điểm | Điểm nằm trên ba đường thẳng trên $\mathbb{F}_q$ |
| --- | --- | --- | --- | --- |
| Fermat | $\mathbb{F}_4$ | $27$ | $45$ | $45$ |
| Fermat | $\mathbb{F}_5$ | $3$ | $31$ | $0$ |
| Fermat | $\mathbb{F}_7$ | $27$ | $99$ | $18$ |
| Clebsch | $\mathbb{F}_7$ | $15$ | $85$ | $10$ |
| Clebsch | $\mathbb{F}_{11}$ | $27$ | $199$ | $10$ |
| Cayley | $\mathbb{F}_5$ | $9$ | $41$ | $4$ |
| Cayley | $\mathbb{F}_7$ | $9$ | $71$ | $4$ |

Bảng này cho thấy các đường thẳng phụ thuộc vào trường như thế nào. Mặt Fermat cần các căn bậc ba của $1$. Chúng có trong $\mathbb{F}_4$ và $\mathbb{F}_7$, nhưng $\mathbb{F}_5$ chỉ chứa căn $1$. Mặt Clebsch cần một nghiệm của $\rho^2 + \rho = 1$. Nghiệm đó có trong $\mathbb{F}_{11}$, với $\rho = 3$, nhưng không có trong $\mathbb{F}_7$. Ở các hàng có $27$ đường thẳng, số điểm tuân theo một quy tắc.

::: proposition prop:cubs-points (Các điểm của một mặt có 27 đường thẳng trên trường này) {lean="none: Mathlib has no lines over F_q on cubic surfaces and no count of the points of a blown-up plane, so this count has no statement there"}
Nếu cả $27$ đường thẳng của $S$ là các đường thẳng trên $\mathbb{F}_q$, thì $S$ có đúng $q^2 + 7q + 1$ điểm trên $\mathbb{F}_q$.
:::

::: proof
Cho $l$ là một trong các đường thẳng. Có $q + 1$ mặt phẳng trên $\mathbb{F}_q$ chứa $l$, và mỗi điểm ở ngoài $l$ nằm trong đúng một mặt phẳng trong số đó. Một điểm $p$ của $l$ nằm trên đường conic còn lại của mặt phẳng $H$ khi và chỉ khi $p$ là điểm kỳ dị của thiết diện cắt bởi $H$, tức là khi $H = \mathbb{T}_pS$. Vậy mỗi điểm của $S$ trên $\mathbb{F}_q$ nằm trên đúng một trong $q + 1$ đường conic còn lại, và ta đếm các điểm của các đường conic này.

Theo giả thiết, năm mặt phẳng tiếp xúc tại ba điểm chứa $l$ và các đường thẳng của chúng xác định trên $\mathbb{F}_q$. Mỗi mặt phẳng này cho $2q + 1$ điểm trên hai đường thẳng. Các đường conic khác, $q - 4$ đường tất cả, là bất khả quy. Một đường conic như vậy có $q + 1$ điểm. Với $q$ lẻ đây là @prop:pvar-count-conic. Với $q$ chẵn ta dùng điểm $N = [e : d : b]$ trong chứng minh của @lem:cubs-conic, nơi ba đạo hàm bằng $0$. Nó không nằm trên đường conic. Trên một đường thẳng đi qua $N$ và một điểm khác $[v]$, dạng $q_0$ của đường conic có các giá trị $q_0(sN + tv) = s^2q_0(N) + t^2q_0(v)$. Mỗi phần tử của $\mathbb{F}_q$ có đúng một căn bậc hai trong $\mathbb{F}_q$, nên có đúng một không điểm trên mỗi đường trong $q + 1$ đường thẳng đi qua $N$. Tổng là
$$ 5(2q + 1) + (q - 4)(q + 1) = q^2 + 7q + 1 . $$ {#eq:cubs-points}
:::

Chứng minh này cũng cho thấy rằng $q \ge 4$. Với $q = 4$ cả $45$ điểm đều nằm trên các đường thẳng.

## Đếm trong cấu hình

::: algorithm alg:cubs-config (Các con số của cấu hình)
*Đầu vào:* $27$ lớp @eq:cubs-classes và các số $n$ và $d$. *Đầu ra:* số các tập gồm $n$ đường thẳng sao cho tích của hai đường bất kỳ trong tập bằng $d$.

1. Nếu $n = 0$, trả về $1$.
2. Với mỗi đường thẳng $x$ trong danh sách, gom các đường thẳng $y$ đứng sau nó với $x \cdot y = d$. Đếm các tập gồm $n - 1$ đường thẳng trong danh sách ngắn hơn này theo cùng cách.
3. Trả về tổng của các số này.
:::

```go file=examples/G7/cubic/config.go region=config
// Families counts the sets of n lines in which each two have the product d:
// triangles for n = 3 and d = 1, sixes for n = 6 and d = 0.
func Families(lines []Class, n, d int) int {
    if n == 0 {
        return 1
    }
    count := 0
    for i, x := range lines {
        var rest []Class
        for _, y := range lines[i+1:] {
            if Dot(x, y) == d {
                rest = append(rest, y)
            }
        }
        count += Families(rest, n-1, d)
    }
    return count
}
```

Với $n = 3$ và $d = 1$ kết quả là $45$, số các mặt phẳng tiếp xúc tại ba điểm. Với $d = 0$ ta được $216$ cặp đường chéo nhau khi $n = 2$ và $72$ bộ sáu khi $n = 6$. Với $n = 7$ kết quả là $0$, nên không có bảy đường thẳng nào đôi một chéo nhau. Chương trình cũng sinh ra nhóm của @thm:cubs-group từ ba hoán vị và tìm được $51840$ phần tử.

::: check chk:cubs-computing
1. Vì sao phép thử với $q + 1$ điểm thất bại khi $q = 2$? Hãy cho một dạng.
2. Mặt Fermat có $27$ đường thẳng trên $\mathbb{F}_{13}$. Nó có bao nhiêu điểm trên $\mathbb{F}_{13}$?
3. Mặt Clebsch có $85$ điểm trên $\mathbb{F}_7$, nhưng công thức của @prop:cubs-points cho $99$. Vì sao điều này không mâu thuẫn?
:::
