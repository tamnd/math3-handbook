---
title: "Tính toán với hàm dưới môđun"
source: content/C7-combinatorial-optimization/09-submodular-functions/09-subm-computing.md
source_hash: "229358ae"
translator: agent
reviewed_by: ""
---

Làm sao đưa một hàm có $2^n$ giá trị cho một chương trình? Ta đưa cho nó một thủ tục trả lời một câu hỏi. Trong gói `examples/C7/submodular`, một hàm là số $n$ cùng với thủ tục này, và mọi giá trị của hàm là số nguyên.

```go file=examples/C7/submodular/function.go region=function
// Function gives an integer for each set of the elements 0, ..., N-1. The set has the elements e with in[e] = true.
type Function struct {
    N     int
    Value func(in []bool) int
}
```

Vectơ tham lam của một thứ tự cần một câu hỏi cho mỗi phần tử, ngoài câu hỏi cho $\emptyset$.

```go file=examples/C7/submodular/base.go region=corner
// Corner gives each element of the order its extra value: the greedy vector of f.
func Corner(f Function, order []int) []int {
    in, x := make([]bool, f.N), make([]int, f.N)
    before := f.Value(in)
    for _, e := range order {
        in[e] = true
        after := f.Value(in)
        x[e], before = after-before, after
    }
    return x
}
```

## Một tập có giá trị nhỏ nhất kèm chứng chỉ

Phương pháp của Mục 9.6 cần một quy tắc dừng. Sau mỗi vòng, ta có hai số: giá trị nhỏ nhất đã thấy cho đến lúc đó, và cận $x^-(E)$ của điểm hiện tại $x$. Nếu chúng cách nhau ít hơn 1 và mọi giá trị đều nguyên, thì giá trị nhỏ nhất đã thấy là giá trị nhỏ nhất của $f$.

Các điểm của phương pháp có phân số. Nhưng có thể viết chúng bằng các số nguyên. Với $\gamma_k = 2/(k + 2)$, điểm $x_k$ là trung bình của $k$ vectơ tham lam đầu tiên với các hệ số $1, 2, \dots, k$. Với $k = 1$, điều này đúng. Và nếu $z_k$ là tổng của các bội này và $T_k = k (k + 1)/2$ là tổng của các hệ số, thì
$$ \frac{z_k + (k + 1) s_k}{T_{k+1}} = \frac{k}{k + 2} \cdot \frac{z_k}{T_k} + \frac{2}{k + 2} \, s_k . $$
Vậy ta giữ vectơ nguyên $z$ và số nguyên $T$, và tính toán không có sai số.

::: algorithm alg:subm-minimum-norm (Tập có giá trị nhỏ nhất kèm chứng chỉ) {lean="none: được các phép thử Go kiểm tra"}
Đầu vào: một hàm dưới môđun $f$ có giá trị nguyên trên các tập con của $E$, với $f(\emptyset) = 0$ và $\lvert E \rvert = n \ge 1$, và một giới hạn $N$.

Đầu ra: một tập $S$ có giá trị nhỏ nhất và một điểm $z/T$ của $B(f)$ chứng minh điều đó, hoặc “chưa xong”.

1. đặt $z = 0$, $T = 0$ và $S = \emptyset$, và lấy một thứ tự bất kỳ của $E$
2. với $j = 1, \dots, N$:
3. | hỏi $f(E_1), \dots, f(E_n)$, tức là các giá trị của các tập đầu của thứ tự, và gọi $s$ là vectơ tham lam
4. | nếu có $f(E_i) < f(S)$, đặt $S$ bằng một tập $E_i$ có giá trị nhỏ nhất
5. | cộng $j \cdot s$ vào $z$ và cộng $j$ vào $T$
6. | nếu $f(S) \cdot T - z^-(E) < T$, trả về $S$ và $z/T$
7. | sắp xếp $E$ sao cho các tọa độ của $z$ tăng dần
8. trả về “chưa xong”
:::

::: proposition prop:subm-rounds (Phương pháp đúng và dừng) {lean="none: được các phép thử Go kiểm tra"}
Cho $\lvert f(S) \rvert \le F$ với mọi $S$, với một số nguyên $F \ge 1$.

1. Nếu @alg:subm-minimum-norm trả về $S$ và $x = z/T$, thì $x \in B(f)$, và $f(S)$ là giá trị nhỏ nhất của $f$.
2. Nó trả về kết quả này sau nhiều nhất $288 n F^2$ vòng, nếu giới hạn $N$ cho phép. Mỗi vòng hỏi $n$ câu hỏi và làm $O(n \log n)$ bước khác, nếu một phép toán với một số nguyên là một bước.
:::

::: proof
*Phần 1.* Vectơ $x$ là một trung bình của các điểm của $B(f)$, nên nó nằm trong $B(f)$. Phép thử nói rằng $f(S) - x^-(E) < 1$. Theo @eq:subm-easy-half, giá trị nhỏ nhất nằm giữa $x^-(E)$ và $f(S)$. Nó là một số nguyên, nên nó là $f(S)$.

*Độ lớn của các điểm.* Với $x \in B(f)$ và mỗi $S$, ta có $x(S) \le F$ và $x(S) = f(E) - x(E \setminus S) \ge -2F$. Vậy các tọa độ dương có tổng nhiều nhất là $F$, và các tọa độ âm có tổng ít nhất là $-2F$. Do đó $\lVert x \rVert \le 3F$, và hai điểm của $B(f)$ cách nhau nhiều nhất $D = 6F$.

*Một khe nhỏ.* Các điểm $x_k = z_k/T_k$ đi theo các bước của Mục 9.6, nhưng $x_1$ là vectơ tham lam của một thứ tự tùy ý. Gọi $\varepsilon_k$ là khe @eq:subm-gap tại $x_k$, và đặt $h_k = \tfrac12 \lVert x_k \rVert^2 - \tfrac12 \lVert x^* \rVert^2$. Vì $\lVert s_k - x_k \rVert \le D$, một bước thỏa mãn
$$ h_{k+1} \le h_k - \gamma_k \varepsilon_k + \tfrac12 \gamma_k^2 D^2 . $$
Với $k = 1$, ta có $h_1 \le \tfrac12 \lVert x_1 \rVert^2 \le \tfrac18 D^2$. Vậy phép quy nạp trong chứng minh của @prop:gdes-frank-wolfe cho $h_k \le \frac{2D^2}{k + 2}$ với mọi $k \ge 1$. Cho $m \ge 1$, và cộng bất đẳng thức của một bước với $k = m, \dots, 2m - 1$. Tổng của các $\gamma_k$ ít nhất là $\frac{2m}{2m + 1}$. Tổng của các $\gamma_k^2$ nhiều nhất là $\sum_k \frac{4}{(k+1)(k+2)} = \frac{4m}{(m+1)(2m+1)}$. Và $h_m \le \frac{2D^2}{m + 1}$. Vậy số $\varepsilon_k$ nhỏ nhất trong khoảng này nhiều nhất là
$$ \frac{2m + 1}{2m} \Bigl( \frac{2D^2}{m + 1} + \frac{2m D^2}{(m + 1)(2m + 1)} \Bigr) = \frac{(3m + 1) D^2}{m (m + 1)} \le \frac{4D^2}{m + 1} . $$

Với $m = 72 n F^2$, khe nhỏ nhất trong khoảng này nhiều nhất là $144 F^2/(m + 1) < 2/n$.

*Phần 2.* Theo @prop:subm-rounding, một tập nào đó của thứ tự tăng dần của $x_k$ này có giá trị nhỏ nhất. Vòng $k + 1 \le 2m$ hỏi về nó. Bây giờ lấy khoảng từ $2m$ đến $4m - 1$. Khoảng này cũng chứa một $x_k$ có khe dưới $2/n$. Cũng theo mệnh đề ấy, $\min f - x_k^-(E) < 1$. Ở vòng $k$, tập $S$ đã là một tập có giá trị nhỏ nhất, nên phép thử ở dòng 6 thành công. Vòng này nhiều nhất là vòng $4m - 1 < 288 n F^2$.
:::

Cận này tăng theo $F^2$, không phải theo số chữ số của $F$. Vậy phương pháp này không phải là một thuật toán đa thức, khác với thuật toán của @prop:subm-polynomial. Nếu $F$ nhiều nhất là một lũy thừa của $n$, thì cận là đa thức theo $n$. Trong nhiều trường hợp, số vòng đủ dùng ít hơn nhiều. Với xưởng, cận là $288 \cdot 3 \cdot 36 = 31104$ vòng, còn phương pháp cần 4 vòng. Đây là thủ tục.

```go file=examples/C7/submodular/minimize.go region=minimize
// Minimize finds a set with the smallest value of a submodular f with f(empty) = 0. It stops when the certificate is
// complete, or after the given number of rounds.
func Minimize(f Function, limit int) (a Answer, proved bool) {
    order := Falling(make([]int, f.N))
    a = Answer{Set: make([]bool, f.N), Sum: make([]int, f.N)}
    for a.Rounds < limit {
        a.Rounds++
        a.Weight += a.Rounds
        in, before := make([]bool, f.N), 0
        for _, e := range order {
            in[e] = true
            after := f.Value(in)
            if after < a.Value {
                a.Value, a.Set = after, slices.Clone(in)
            }
            a.Sum[e] += a.Rounds * (after - before)
            before = after
        }
        if a.Value*a.Weight-Negative(a.Sum) < a.Weight {
            return a, true
        }
        slices.SortStableFunc(order, func(d, e int) int { return a.Sum[d] - a.Sum[e] })
    }
    return a, false
}
```

Các phép thử so sánh nó với một phép tìm kiếm vét cạn khi có nhiều nhất mười hai phần tử, và với các luồng cho các lát cắt lớn hơn (@exr:subm-random-cuts).

## Địa điểm cho các cửa hàng

Một thành phố có mười nhân mười ô phố. Ta đánh số các hàng và các cột từ 0 đến 9. Một cửa hàng phục vụ hình vuông gồm năm nhân năm ô phố quanh nó, chỉ tính phần của hình vuông nằm trong thành phố. Có mười địa điểm còn trống:

| Địa điểm | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cột | 0 | 1 | 4 | 4 | 4 | 5 | 6 | 7 | 8 | 9 |
| Hàng | 4 | 4 | 0 | 4 | 7 | 0 | 2 | 9 | 5 | 3 |

Những địa điểm nào phục vụ nhiều ô phố nhất? Cách chọn tham lam có chương trình ngắn.

```go file=examples/C7/submodular/maximize.go region=choose
// Choose takes k times an element with the largest extra value. It returns the elements and the value after each step.
func Choose(f Function, k int) (chosen, values []int) {
    in, value := make([]bool, f.N), 0
    for range min(k, f.N) {
        best, top := -1, 0
        for e := range f.N {
            if in[e] {
                continue
            }
            in[e] = true
            if v := f.Value(in); best < 0 || v > top {
                best, top = e, v
            }
            in[e] = false
        }
        in[best], value = true, top
        chosen, values = append(chosen, best), append(values, value)
    }
    return chosen, values
}
```

Nó lần lượt lấy các địa điểm 3, 6, 4, 8, 0, 7. Một phép tìm kiếm vét cạn cho các giá trị tốt nhất để so sánh:

| Số cửa hàng | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Cách chọn tham lam | 25 | 41 | 56 | 67 | 77 | 83 |
| Lựa chọn tốt nhất | 25 | 50 | 66 | 77 | 83 | 87 |

Với hai cửa hàng, các địa điểm 4 và 6 phục vụ 50 ô phố mà không có phần chồng lên nhau. Cách chọn tham lam lấy địa điểm 3 ở giữa trước, và khi đó nó không bao giờ có được cặp này. Với sáu cửa hàng, nó đạt $83/87$ giá trị tối ưu, tức là hơn 95 phần trăm. Nó hỏi $10 + 9 + 8 + 7 + 6 + 5 = 45$ câu hỏi, còn số tập gồm sáu địa điểm là 210.

::: check chk:subm-computing
1. Vì sao phép thử ở dòng 6 dùng $z$ và $T$ mà không dùng thương?
2. Một hàm có các giá trị $0, \tfrac12, \tfrac13, \dots$ là phân số. Bạn dùng @alg:subm-minimum-norm như thế nào?
3. Tính các vòng 1 và 2 của thuật toán cho hàm có các giá trị $0, 1, -1, -1$ trên $\emptyset$, 1, 2, 12 và thứ tự đầu tiên 1, 2. Khi nào nó dừng?
4. So sánh cách chọn tham lam với $k = 2$ trong thành phố với cận của @thm:subm-greedy-max.
:::
