---
title: "Tính các thừa số"
source: content/G12-lie-groups/11-noncompact-groups/09-ncss-computing.md
source_hash: "3a74faf9"
translator: agent
reviewed_by: ""
---

Với $SL(n, \mathbb{R})$, ta tìm được mọi thừa số bằng các phép quay trong hai tọa độ. Một phép quay như vậy bảo toàn độ dài của các cột, nên nó không làm tăng sai số làm tròn.

::: algorithm alg:ncss-factor (Ba phân tích thành thừa số)
**Đầu vào:** $g \in SL(n, \mathbb{R})$. **Đầu ra:** $g = kan$, $g = k_1Dk_2$ với $D$ trong $\overline{A^+}$, và $g = kp$ với $p$ dương.

1. Cho $r = g$ và $q = 1$. Với $j = 1, \dots, n - 1$ và $i = j + 1, \dots, n$, nhân $r$ và $q$ từ bên trái với phép quay của các tọa độ $j$ và $i$ làm cho $r_{ij} = 0$ và $r_{jj} \ge 0$. Cuối cùng $k = q^T$, $a$ là đường chéo của $r$, và $n = a^{-1}r$.
2. Cho $h = g$ và $v = 1$. Trong khi còn hai cột của $h$ không trực giao, nhân $h$ và $v$ từ bên phải với phép quay của hai tọa độ này làm cho chúng trực giao.
3. Sắp xếp các cột của $h$, và các cột của $v$ theo cùng cách đó, sao cho độ dài của các cột của $h$ giảm dần. Các độ dài này là đường chéo của $D$. Cho $k_1$ là $h$ với các cột được đưa về độ dài $1$, và cho $k_2 = v^T$. Nếu $\det k_2 = -1$ thì đổi dấu cột thứ nhất của $k_1$ và hàng thứ nhất của $k_2$.
4. Cho $k = k_1k_2$ và $p = k_2^TDk_2$.
:::

Bước 1 đúng vì tại mọi lúc $qg = r$, và các số $0$ đã có thì vẫn còn. Phần tử cuối cùng $r_{nn}$ dương vì $\det g = 1$. Trong bước 2, tại mọi lúc ta có $h = gv$. Một phép quay làm giảm tổng các bình phương của các tích vô hướng của các cột khác nhau, một lượng là bình phương của tích mà nó làm mất đi. Với một dung sai nhỏ, vài vòng là đủ trong các phép thử.

```go file=examples/G12/decompositions/factor.go region=iwasawa
func Iwasawa(g Matrix) (k Matrix, a []float64, n Matrix) {
    n, q := Mul(g, Identity(len(g))), Identity(len(g)) // always qg = n
    for j := range n {
        for i := j + 1; i < len(n); i++ {
            if s := math.Hypot(n[j][j], n[i][j]); s > 0 {
                cos, sin := n[j][j]/s, n[i][j]/s
                rotate(n[j], n[i], cos, sin)
                rotate(q[j], q[i], cos, sin)
                n[i][j] = 0
            }
        }
        a = append(a, n[j][j])
        for l := range n[j] {
            n[j][l] /= a[j]
        }
    }
    return Transpose(q), a, n
}
```

Hàm `KAK` trong cùng tệp đó làm các bước 2 và 3. Các phép thử lặp lại các số của @ex:ncss-three. Chúng cũng phân tích $1000$ ma trận ngẫu nhiên của $SL(4, \mathbb{R})$ thành thừa số và nhân các thừa số trở lại. Mọi phần tử khớp nhau với sai số không quá $10^{-10}$.

Hoán vị của @thm:ncss-bruhat là một loại kết quả khác. Nó nhảy nếu một phần tử đổi từ $0$ thành $10^{-16}$, nên không được phép làm tròn.

::: algorithm alg:ncss-bruhat (Hoán vị của một ma trận)
**Đầu vào:** một ma trận $g$ có định thức $1$ với các phần tử hữu tỉ. **Đầu ra:** hoán vị $w$ có $g \in BwB$.

1. Tính các hạng $r_{ij}$ của các góc dưới bên trái của $g$ bằng phép khử chính xác.
2. Với mỗi cột $j$, cho $w(j)$ là hàng $i$ mà tại đó @eq:ncss-corners đúng.
:::

Đây là hàm `Permutation` trong tệp `bruhat.go`. Một phép thử kiểm tra rằng $w$ không thay đổi nếu ta nhân $g$ từ cả hai bên với các ma trận tam giác trên.

*Các nghiệm hạn chế.* Với $H \in \mathfrak{a}$, ma trận của $\operatorname{ad} H$ trong một cơ sở trực chuẩn là đối xứng. Các trị riêng của nó là các số $\alpha(H)$ với các bội $m_\alpha$, cùng với $0$. Nếu mọi $\alpha(H)$ khác nhau thì một $H$ là đủ. Với $\mathfrak{su}(3, 2)$ và $t = (1, 4)$, chương trình tìm được các trị riêng dương $1, 4, 3, 5$ có bội $2$ và $2, 8$ có bội $1$. Đó là $t_1$, $t_2$, $t_2 - t_1$, $t_1 + t_2$, $2t_1$ và $2t_2$.

::: check chk:ncss-computing
1. $\operatorname{ad} H$ có các trị riêng nào trong $\mathfrak{su}(3, 2)$ với $t = (1, 2)$? Vì sao $H$ này không cho thấy các nghiệm?
2. Các ma trận $\begin{pmatrix} 1 & 0 \\ \varepsilon & 1 \end{pmatrix}$ hội tụ đến $1$ khi $\varepsilon \to 0$. Điều gì xảy ra với $w$ và với các thừa số $k, a, n$?
:::
