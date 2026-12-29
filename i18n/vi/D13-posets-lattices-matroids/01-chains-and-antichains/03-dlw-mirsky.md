---
title: "Định lý Mirsky"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/03-dlw-mirsky.md
source_hash: "c24a8b13"
translator: agent
reviewed_by: ""
---

Bốn phản xích của @eq:dlw-four-antichains không phải là một phép đoán may mắn. Mỗi số có một tầng, tức là số phần tử của một xích dài nhất kết thúc tại nó, và các số thuộc cùng một tầng lập thành một phản xích. Mục này chứng minh rằng các tầng cho một phủ nhỏ nhất bằng phản xích của mỗi tập sắp thứ tự hữu hạn.

::: definition def:dlw-level (Tầng) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn và $x \in P$. *Chiều cao* $h(x)$ của $x$ là số phần tử lớn nhất của một xích của $P$ có phần tử lớn nhất là $x$. Với $k \ge 1$, *tầng* $L_k$ là tập các phần tử $x$ với $h(x) = k$.
:::

Chiều cao của $x$ là chiều cao của tập sắp thứ tự $\{y \in P : y \le x\}$, nên hai cách dùng chữ $h$ khớp với nhau. Xích $\{x\}$ chỉ ra rằng $h(x) \ge 1$, và ta có $h(x) \le h(P)$. Các phần tử của $L_1$ là các phần tử tối tiểu của $P$. Cách dựng này cũng là nội dung của @exr:mob-mirsky trong D2.

::: theorem thm:dlw-mirsky (Định lý Mirsky) {lean="none: Mathlib has no theorem of Mirsky at commit fc4f59e577f; planned for Math3/D13/Ch01Dilworth.lean"}
Cho $P$ là một tập sắp thứ tự hữu hạn. Kích thước nhỏ nhất của một phủ bằng phản xích của $P$ là $h(P)$. Các tầng $L_1, \dots, L_{h(P)}$ là các phản xích khác rỗng, và chúng lập thành một phân hoạch của $P$ thành phản xích.
:::

::: proof
Trước hết, $x < y$ kéo theo $h(x) < h(y)$. Lấy một xích $C$ có $h(x)$ phần tử và có phần tử lớn nhất là $x$. Mỗi phần tử $z$ của $C$ thỏa mãn $z \le x < y$, nên $C \cup \{y\}$ là một xích có $h(x) + 1$ phần tử và có phần tử lớn nhất là $y$. Vậy $h(y) \ge h(x) + 1$.

Vậy mỗi tầng là một phản xích: hai phần tử khác nhau của $L_k$ có cùng chiều cao, nên không phần tử nào nằm dưới phần tử kia. Mỗi phần tử có chiều cao từ $1$ đến $h(P)$, nên các tầng $L_1, \dots, L_{h(P)}$ phủ $P$, và chúng đôi một rời nhau.

Mỗi tầng trong số này khác rỗng. Cho $x_1 < x_2 < \dots < x_h$ là một xích dài nhất, với $h = h(P)$. Xích $x_1, \dots, x_k$ cho $h(x_k) \ge k$. Nếu $h(x_k) > k$, thì có một xích với nhiều hơn $k$ phần tử kết thúc tại $x_k$, và $x_{k+1}, \dots, x_h$ kéo dài nó thành một xích có nhiều hơn $h$ phần tử. Điều này không thể xảy ra, nên $h(x_k) = k$ và $x_k \in L_k$.

Vậy các tầng lập thành một phân hoạch thành phản xích với kích thước $h(P)$. Theo @prop:dlw-easy, không phủ bằng phản xích nào có ít hơn $h(P)$ thành viên. Nếu $P$ rỗng, thì $h(P) = 0$ và họ rỗng là phủ cần tìm.
:::

Đây là **định lý Mirsky**, được L. Mirsky công bố năm 1971 [@mirsky1971]. Chứng minh chỉ dùng mỗi cặp $x < y$ một lần, và các chiều cao rất dễ tính. Lấy từng phần tử một, mỗi phần tử được lấy sau mọi phần tử nằm dưới nó, và gán cho nó chiều cao lớn hơn một đơn vị so với chiều cao lớn nhất ở bên dưới nó. Hàm `Levels` của `examples/D13/chaincover` làm đúng như vậy:

```go file=examples/D13/chaincover/chaincover.go region=levels
h := make([]int, p.N)
done := NewSet(p.N)
for range p.N {
    // take an element whose lower elements are all done; its height is one more than theirs
    for x := range p.N {
        if done.Has(x) {
            continue
        }
        ready, best := true, 0
        for y := range p.N {
            if p.Less(y, x) {
                if !done.Has(y) {
                    ready = false
                    break
                }
                best = max(best, h[y])
            }
        }
        if ready {
            h[x] = best + 1
            done.Add(x)
            break
        }
    }
}
var levels [][]int
for x, k := range h {
    for len(levels) < k {
        levels = append(levels, nil)
    }
    levels[k-1] = append(levels[k-1], x)
}
```

Một tập sắp thứ tự hữu hạn luôn có một phần tử mà mọi phần tử nằm dưới nó đều đã xong, đó là một phần tử tối tiểu trong số các phần tử chưa xong. Vậy mỗi vòng của vòng lặp ngoài cho thêm một phần tử chiều cao của nó.

::: example ex:dlw-ten-levels (Các tầng của các số từ 1 đến 10)
@fig:dlw-levels cho thấy các chiều cao. Số $1$ có chiều cao $1$. Các số nguyên tố $2, 3, 5, 7$ chỉ có $1$ nằm dưới, nên chúng có chiều cao $2$. Mỗi số trong các số $4, 6, 9, 10$ có một số nguyên tố nằm dưới nó và có $1$ nằm dưới số nguyên tố ấy, và không có xích nào dài hơn kết thúc tại chúng, nên chúng có chiều cao $3$. Chỉ có $8$ có chiều cao $4$, với xích $1, 2, 4, 8$. Vậy các tầng là bốn phản xích của @eq:dlw-four-antichains.
:::

::: figure fig:dlw-levels {fig=d13-dlw-levels width=0.7}
Các số từ 1 đến 10 xếp theo tầng. Con số trong khung ở bên trái là chiều cao $h(x)$ của các phần tử trong hàng của nó. Xích $1, 2, 4, 8$ gặp mỗi tầng một lần.
:::

::: pitfall pit:dlw-levels-small (Một tầng không nhất thiết là một phản xích cực đại)
Các tầng của các số từ 1 đến 10 có kích thước $1, 4, 4, 1$, nhưng độ rộng là $5$. Phân hoạch nhỏ nhất thành phản xích là một phát biểu về chiều cao. Nó không nói gì về độ rộng, và không thành viên nào của nó nhất thiết là một phản xích cực đại.
:::

Đảo ngược thứ tự: $x \le^{*} y$ khi $y \le x$. Các xích và các phản xích vẫn như cũ, nên định lý áp dụng cho thứ tự mới cho một phân hoạch nhỏ nhất thứ hai thành phản xích. Các tầng của nó là các tập gồm những phần tử có cùng số phần tử trên một xích dài nhất bắt đầu tại chúng. @exr:dlw-two-level-partitions yêu cầu bạn so sánh hai phân hoạch này.

Cùng với nguyên lý chuồng bồ câu, định lý Mirsky cho một cận của số phần tử của một tập sắp thứ tự theo độ rộng và chiều cao của nó.

::: corollary cor:dlw-chain-or-antichain (Một xích dài hoặc một phản xích lớn) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Cho $r, s \ge 1$ là các số nguyên. Một tập sắp thứ tự hữu hạn có ít nhất $rs + 1$ phần tử có một xích với $r + 1$ phần tử hoặc một phản xích với $s + 1$ phần tử. Tương đương, mỗi tập sắp thứ tự hữu hạn $P$ thỏa mãn $\lvert P \rvert \le w(P) \, h(P)$.
:::

::: proof
Cho $P$ là một tập sắp thứ tự hữu hạn. Theo @thm:dlw-mirsky, $P$ là hợp của $h(P)$ phản xích, mỗi phản xích có nhiều nhất $w(P)$ phần tử. Vậy $\lvert P \rvert \le w(P) \, h(P)$.

Bây giờ cho $\lvert P \rvert \ge rs + 1$, và giả sử $h(P) \le r$. Các tầng đặt các phần tử của $P$ vào nhiều nhất $r$ hộp. Theo nguyên lý chuồng bồ câu tổng quát (@thm:pigeonhole-general), một tầng nào đó có ít nhất $\lceil (rs + 1)/r \rceil = s + 1$ phần tử, và tầng ấy là một phản xích.
:::

Cận này là chặt. Hợp rời của $s$ xích, mỗi xích có $r$ phần tử, có $rs$ phần tử, chiều cao $r$ và độ rộng $s$. Cụm từ “$r + 1$ phần tử” đếm số phần tử, không đếm số bước.

::: check chk:dlw-mirsky

1. Tính các tầng của các ước của $12$ với quan hệ chia hết.
2. Các tầng của một xích có $n$ phần tử là gì, và của một phản xích có $n$ phần tử là gì?
3. Vì sao @cor:dlw-chain-or-antichain cần $rs + 1$ phần tử mà không phải $rs$?
:::
