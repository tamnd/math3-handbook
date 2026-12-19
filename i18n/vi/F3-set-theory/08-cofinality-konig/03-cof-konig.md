---
title: Định lý König
source: content/F3-set-theory/08-cofinality-konig/03-cof-konig.md
source_hash: "9c14bbb2"
translator: agent
reviewed_by: ""
---

Chương 6 đã định nghĩa tổng và tích của một họ bản số (@def:crd-family-sum). Với một họ $(\kappa_i)_{i \in I}$ với $|K_i| = \kappa_i$, tổng $\sum_i \kappa_i$ là lực lượng của hợp rời $\bigcup_i \{i\} \times K_i$, và tích $\prod_i \kappa_i$ là lực lượng của tích $\prod_i K_i$. Định lý König so sánh một tổng với một tích.

::: theorem thm:cof-konig (Định lý König)
Cho $(\kappa_i)_{i \in I}$ và $(\lambda_i)_{i \in I}$ là các họ bản số với $\kappa_i < \lambda_i$ cho mỗi $i \in I$. Khi đó
$$\sum_{i \in I} \kappa_i < \prod_{i \in I} \lambda_i.$$
:::

::: proof
Lấy các tập $K_i$ và $L_i$ với $|K_i| = \kappa_i$ và $|L_i| = \lambda_i$. Đặt $S = \bigcup_i \{i\} \times K_i$ và $P = \prod_i L_i$.

Thứ nhất, không hàm $F : S \to P$ nào là toàn ánh. Cho $F : S \to P$. Với mỗi $i$, tập $D_i = \{F(i, k)(i) : k \in K_i\} \subseteq L_i$ là một ảnh của $K_i$. Vậy $|D_i| \le \kappa_i < \lambda_i$, và $L_i \setminus D_i$ không rỗng. Theo tiên đề chọn, chọn $d(i) \in L_i \setminus D_i$ với mỗi $i$. Khi đó $d \in P$. Với mỗi $(i, k) \in S$, $d(i) \ne F(i, k)(i)$, nên $d \ne F(i, k)$. Vậy $d$ không thuộc tập giá trị của $F$.

Thứ hai, giả sử $g : P \to S$ là một đơn ánh. Mỗi $L_i$ khác rỗng, nên $P$ khác rỗng theo tiên đề chọn. Khi đó $g$ có một nghịch đảo trái (@def:left-inverse), một hàm từ $S$ lên $P$. Điều này sai theo phần thứ nhất. Vậy $|P| \le |S|$ là sai. Theo tiên đề chọn, hai bản số bất kỳ so sánh được (@thm:cho-equivalence), nên $|S| < |P|$.
:::

::: lean thm:cof-konig
:::

Đây là **định lý König**. Chứng minh là một lập luận đường chéo: điểm $d$ khác $F(i, k)$ ở vị trí $i$, giống như tập của Cantor khác $f(x)$ tại $x$. @fig:cof-konig-diagonal cho thấy lập luận cho một họ hữu hạn.

::: figure fig:cof-konig-diagonal {fig=f3-cof-konig-diagonal width=0.6}
Đường chéo của König cho $\kappa = (1, 2, 2)$ và $\lambda = (2, 3, 3)$. Mỗi hàng là ảnh của một phần tử của tổng, một bộ của tích. Các hàng của mảnh $i$ dùng nhiều nhất $\kappa_i$ giá trị trong cột $i$, được tô bóng. Bộ mới $d$ lấy trong cột $i$ một giá trị mà mảnh $i$ không dùng ở đó, nên $d$ khác mỗi hàng.
:::

Định lý Cantor là một trường hợp đặc biệt.

::: proposition prop:cof-cantor-special (Định lý Cantor từ định lý König)
Với mỗi bản số $\kappa$, $\kappa < 2^\kappa$.
:::

::: proof
Cho $I$ là một tập có lực lượng $\kappa$, và đặt $\kappa_i = 1$ và $\lambda_i = 2$ với mỗi $i \in I$. Tổng $\sum_{i \in I} 1$ là lực lượng của $I \times \{0\}$, tức là $\kappa$. Tích $\prod_{i \in I} 2$ là lực lượng của tập các hàm từ $I$ vào $2$, tức là $2^\kappa$ (@def:crd-power). Định lý König cho $\kappa < 2^\kappa$.
:::

::: lean prop:cof-cantor-special
:::

Chứng minh này dùng tiên đề chọn, còn chứng minh của Cantor trong F1 thì không (@cor:card-power-larger). Giả thiết $\kappa_i < \lambda_i$ không thể làm yếu thành $\kappa_i \le \lambda_i$. Với $\kappa = \lambda = (2, 2)$, tổng và tích đều bằng $4$. Với $\kappa_n = \lambda_n = 1$ và $n < \omega$, tổng là $\aleph_0$ còn tích là $1$.

## Họ hữu hạn

Với một họ hữu hạn các số tự nhiên, chứng minh của định lý König là một phép tính. Nó không cần tiên đề chọn, vì mỗi $L_i$ là một tập số có phần tử nhỏ nhất.

::: algorithm alg:cof-konig-finite (Điểm đường chéo của một họ hữu hạn)
Đầu vào: các số tự nhiên $\kappa_i < \lambda_i$ với $i < n$, và một ánh xạ $F$ từ tổng vào tích: với $j < \kappa_i$, $F(i, j)$ là một bộ mà thành phần thứ $k$ nhỏ hơn $\lambda_k$. Đầu ra: một bộ $d$ của tích nằm ngoài tập giá trị của $F$.

Với mỗi $i < n$, đánh dấu các giá trị $F(i, j)(i)$ với $j < \kappa_i$, và gọi $d(i)$ là giá trị nhỏ nhất nhỏ hơn $\lambda_i$ chưa được đánh dấu.
:::

Có nhiều nhất $\kappa_i$ giá trị được đánh dấu, nên $d(i) \le \kappa_i < \lambda_i$.

```go file=examples/F3/cof/cof.go region=konig
// Diagonal takes sizes kappa[i] < lambda[i] and a map f from the disjoint sum of the kappa[i] to the product of
// the lambda[i]: for j < kappa[i], f(i, j) is a tuple whose entry k is below lambda[k]. It returns a tuple of the
// product that f misses: entry i avoids entry i of each of the kappa[i] tuples f(i, j).
func Diagonal(kappa, lambda []int, f func(i, j int) []int) []int {
    d := make([]int, len(kappa))
    for i := range kappa {
        used := make([]bool, lambda[i])
        for j := 0; j < kappa[i]; j++ {
            used[f(i, j)[i]] = true
        }
        v := 0
        for used[v] { // stops below lambda[i], since at most kappa[i] values are used
            v++
        }
        d[i] = v
    }
    return d
}
```

Các kiểm thử chạy thuật toán trên mỗi ánh xạ cho bốn họ nhỏ. Với $\kappa = (1, 2)$ và $\lambda = (2, 3)$, tổng có $3$ phần tử và tích có $6$, nên có $6^3 = 216$ ánh xạ. Trong mỗi trường hợp, bộ $d$ nằm ngoài tập giá trị của ánh xạ. Các kiểm thử cũng kiểm tra 2000 họ và ánh xạ ngẫu nhiên.

::: check chk:cof-konig
1. Cho $\kappa = (1, 1)$ và $\lambda = (2, 2)$, với $F(0, 0) = (0, 1)$ và $F(1, 0) = (0, 0)$. Hãy tìm bộ $d$ của @alg:cof-konig-finite.
2. Hãy tìm tổng và tích với $\kappa = (1, 2, 3)$ và $\lambda = (2, 3, 4)$.
3. Hãy nêu ba chỗ mà chứng minh của @thm:cof-konig dùng tiên đề chọn.
:::
