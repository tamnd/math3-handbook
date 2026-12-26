---
title: "Độ khó và các phương pháp toàn cục"
source: content/C4-optimization/12-nonconvex/05-ncvx-hard.md
source_hash: "20c23c25"
translator: agent
reviewed_by: ""
---

Các bảo đảm cho tới giờ đều mang tính địa phương. Mục này cho thấy vì sao không có gì mạnh hơn mà lại rẻ, rồi đưa ra hai phương pháp thực sự tìm được cực tiểu toàn cục, với một cái giá.

## Tính cực tiểu địa phương khó quyết định

Một ma trận đối xứng $D$ là đồng dương nếu $x^{\mathsf T} D x \ge 0$ với mọi $x \ge 0$. Mọi ma trận nửa xác định dương đều đồng dương, và mọi ma trận có các phần tử không âm cũng vậy.

::: theorem thm:ncvx-local-min-hard (Murty và Kabadi) {lean="none: Mathlib không có lý thuyết về tính NP-khó"}
Cho $D$ là một ma trận đối xứng cỡ $n \times n$ với các phần tử nguyên. Các bài toán sau là NP-khó:

1. quyết định xem $0$ có là một điểm cực tiểu địa phương của $x^{\mathsf T} D x$ với ràng buộc $x \ge 0$ hay không;
2. quyết định xem $0$ có là một điểm cực tiểu địa phương của đa thức bậc bốn $p(y) = \sum_{i, j} d_{ij} y_i^2 y_j^2$ trên $\mathbb{R}^n$ hay không.
:::

K. G. Murty và S. N. Kabadi đã chứng minh điều này năm 1987 [@murty1987]. Cả hai câu hỏi đều hỏi xem $D$ có đồng dương hay không. Hàm $q(x) = x^{\mathsf T} D x$ có $q(sx) = s^2 q(x)$ với $s > 0$. Vậy $q \ge 0$ gần $0$ trên tập $x \ge 0$ khi và chỉ khi $q \ge 0$ trên toàn bộ tập đó, và $0$ là một điểm cực tiểu địa phương khi và chỉ khi $D$ đồng dương. Với câu hỏi thứ hai, đặt $x_i = y_i^2$: mọi $x \ge 0$ đều có được theo cách này, $p(y) = q(x)$, và $p$ thuần nhất bậc bốn. Phần khó là phép quy dẫn. Từ một trường hợp của bài toán tổng tập con, Murty và Kabadi xây dựng một ma trận $D$ có kích thước đa thức sao cho $D$ không đồng dương khi và chỉ khi trường hợp đó có nghiệm.

Tính đồng dương không phải là một phép kiểm tra trị riêng. Ma trận với các hàng $(0, 1)$ và $(1, 0)$ là đồng dương, vì $x^{\mathsf T} D x = 2 x_1 x_2 \ge 0$ với $x \ge 0$, nhưng các trị riêng của nó là $\pm 1$.

Tại $y = 0$ đa thức $p$ có gradient bằng không và ma trận Hesse bằng không, nên $0$ là một điểm dừng bậc hai. Vậy trừ khi P = NP, không phương pháp nào chạy trong thời gian đa thức theo kích thước dữ liệu có thể chỉ ra điểm dừng bậc hai nào của một đa thức là điểm cực tiểu địa phương.

## Một phương pháp toàn cục một biến

Để chứng nhận một cực tiểu toàn cục, một phương pháp cần một cận cho tốc độ thay đổi của $f$. Cho $f \colon [a, b] \to \mathbb{R}$ thỏa mãn [[lipschitz-condition|điều kiện Lipschitz]] $\lvert f(x) - f(y) \rvert \le L \lvert x - y \rvert$. Khi đó mỗi giá trị $f(x_i)$ cho cận dưới $f(x) \ge f(x_i) - L \lvert x - x_i \rvert$, một hình nón có đỉnh tại $(x_i, f(x_i))$.

::: definition def:ncvx-piyavskii (Thuật toán Piyavskii)
Cho $f$ là L-Lipschitz trên $[a, b]$, và cho $x_1, \dots, x_k$ là các điểm của $[a, b]$. Răng cưa của các điểm này là
$$ \ell_k(x) = \max_{1 \le i \le k} \big( f(x_i) - L \lvert x - x_i \rvert \big) \le f(x) . $$ {#eq:ncvx-sawtooth}
**Thuật toán Piyavskii** tính $f$ tại $a$ và $b$, rồi tại một điểm thấp nhất của răng cưa hiện tại. Nó dừng khi giá trị tốt nhất tìm được nằm trong phạm vi $\varepsilon$ so với giá trị nhỏ nhất của răng cưa.
:::

::: lean def:ncvx-piyavskii
:::

Giá trị nhỏ nhất của $\ell_k$ là một cận dưới của $\min f$, nên khi dừng giá trị tốt nhất nằm trong phạm vi $\varepsilon$ so với $\min f$, một chứng chỉ mà không phương pháp địa phương nào cho được.

Điểm thấp nhất dễ tìm. Sắp xếp các điểm, và cho $x_i < x_{i+1}$ là hai điểm kề nhau với các giá trị $f_i$ và $f_{i+1}$. Trên $[x_i, x_{i+1}]$ các hình nón của hai điểm kề nhau này trội hơn các hình nón khác. Với $j < i$, điều kiện Lipschitz cho $f_j - L(x - x_j) = f_j - L(x_i - x_j) - L(x - x_i) \le f_i - L(x - x_i)$, và các điểm bên phải cũng tương tự. Hai hình nón cắt nhau tại điểm thấp nhất của khoảng:
$$ x = \frac{x_i + x_{i+1}}{2} + \frac{f_i - f_{i+1}}{2L} , \qquad \ell_k(x) = \frac{f_i + f_{i+1}}{2} - \frac{L (x_{i+1} - x_i)}{2} . $$ {#eq:ncvx-sawtooth-min}
Phương pháp so sánh các khoảng bằng công thức thứ hai và chia khoảng có giá trị nhỏ nhất.

::: algorithm alg:ncvx-piyavskii (Thuật toán Piyavskii) {lean="none: thủ tục làm việc với các số dấu phẩy động và một dung sai, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ trên $[a, b]$, một hằng số Lipschitz $L$ và một dung sai $\varepsilon > 0$.
1. tính $f$ tại $a$ và $b$
2. lặp lại:
3. | cho $f_{\mathrm{best}}$ là giá trị nhỏ nhất tìm được, tại điểm $x_{\mathrm{best}}$
4. | tìm khoảng $[x_i, x_{i+1}]$ của các điểm đã sắp xếp có giá trị $\ell$ nhỏ nhất theo @eq:ncvx-sawtooth-min
5. | nếu $f_{\mathrm{best}} - \ell \le \varepsilon$, trả về $x_{\mathrm{best}}$ và $f_{\mathrm{best}}$
6. | tính $f$ tại điểm thấp nhất $x$ của khoảng đó, theo @eq:ncvx-sawtooth-min
:::

Hàm `Piyavskii` giữ các điểm đã sắp xếp cùng với giá trị của chúng:

```go file=examples/C4/nonconvex/nonconvex.go region=piyavskii
xbest, fbest = nodes[0].x, nodes[0].y
for _, q := range nodes {
    if q.y < fbest {
        xbest, fbest = q.x, q.y
    }
}
lower, s := math.Inf(1), 0
for i := 0; i+1 < len(nodes); i++ {
    l := (nodes[i].y+nodes[i+1].y)/2 - L*(nodes[i+1].x-nodes[i].x)/2
    if l < lower {
        lower, s = l, i
    }
}
if fbest-lower <= eps {
    return xbest, fbest, lower, pts
}
x := (nodes[s].x+nodes[s+1].x)/2 + (nodes[s].y-nodes[s+1].y)/(2*L)
nodes = append(nodes, node{x, f(x)})
sort.Slice(nodes, func(i, j int) bool { return nodes[i].x < nodes[j].x })
pts = append(pts, x)
```

@fig:ncvx-piyavskii cho thấy răng cưa trên một hàm có ba cực tiểu địa phương.

::: figure fig:ncvx-piyavskii {fig=c4-ncvx-piyavskii width=1}
Thuật toán Piyavskii trên $f(x) = \sin x + \sin(10x/3)$ trên $[2.7, 7.5]$, với $L = \frac{13}{3}$, sau $3$, $6$ và $12$ lần tính giá trị. Hàm này có ba cực tiểu địa phương và cực tiểu toàn cục $-1.8996$ tại $x = 5.1457$. Mỗi ô cho thấy $f$, răng cưa $\ell_k$ bên dưới nó, và các điểm đã tính. Điểm mới luôn nằm ở răng thấp nhất. Sau $12$ lần tính giá trị, có một điểm nằm trong phạm vi $0.03$ so với điểm cực tiểu.
:::

::: proposition prop:ncvx-piyavskii-count (Số lần tính giá trị của thuật toán Piyavskii) {lean="none: số lần tính giá trị và cận dưới tương ứng cần một lập luận dài về các lần chạy của phương pháp"}
Cho $f$ là L-Lipschitz trên $[a, b]$ và cho $0 < \varepsilon < L(b - a)$.

1. Thuật toán Piyavskii dừng sau ít hơn $L(b - a)/\varepsilon + 1$ lần tính giá trị, với một giá trị nằm trong phạm vi $\varepsilon$ so với $\min f$.
2. Cho một phương pháp chọn mỗi điểm tính giá trị từ các giá trị đã thấy trước đó và trả về giá trị nhỏ nhất tìm được. Nếu nó trả về một giá trị nằm trong phạm vi $\varepsilon$ so với $\min f$ với mọi $f$ L-Lipschitz, thì nó cần ít nhất $L(b - a)/(2\varepsilon)$ lần tính giá trị trên $f = 0$.
:::

Kế hoạch chứng minh như sau, và @exr:ncvx-piyavskii-count-proof yêu cầu các chi tiết.

1. Cho một điểm mới $x$ chia khoảng $[x_i, x_{i+1}]$ tại mức $\ell$. Phương pháp chưa dừng, nên $\ell < f_{\mathrm{best}} - \varepsilon \le f_i - \varepsilon$. Theo @eq:ncvx-sawtooth-min, $L(x - x_i) = f_i - \ell > \varepsilon$, và tương tự $L(x_{i+1} - x) > \varepsilon$. Vậy các điểm kề nhau cách nhau hơn $\varepsilon/L$ một khi điểm thứ ba được thêm vào, và có ít hơn $L(b - a)/\varepsilon + 1$ điểm. Với hai điểm cận này đúng vì $\varepsilon < L(b - a)$.
2. Trên $f = 0$, cho phương pháp tính giá trị tại $m$ điểm. Nếu hai điểm kề nhau cách nhau hơn $2\varepsilon/L$, đặt một hình nón có độ sâu lớn hơn $\varepsilon$ giữa chúng, và bằng không ở chỗ khác. Hàm này là L-Lipschitz và triệt tiêu tại mọi điểm phương pháp đã dùng. Vậy phương pháp dùng cùng các điểm đó trên hàm này và trả về $0$, cao hơn cực tiểu của nó quá $\varepsilon$. Điều tương tự đúng với một khoảng ở đầu mút dài hơn $\varepsilon/L$. Vậy $b - a \le 2m \varepsilon/L$.

Vậy thuật toán Piyavskii là tối ưu sai khác thừa số $2$ trong trường hợp xấu nhất. Trên $f = 0$ với $L = 1$ và $\varepsilon = 10^{-3}$ nó chia đôi mọi khoảng và dừng sau $513$ lần tính giá trị, nằm giữa các cận $500$ và $1001$ (`TestPiyavskiiConstant`). Hầu hết các hàm dễ hơn. Trên $f(x) = \cos(20\pi x) + (x - 0.62)^2$ trên $[0, 1]$, với mười cực tiểu địa phương và $L = 65$, nó cần $139$, $251$ và $483$ lần tính giá trị với $\varepsilon = 10^{-2}$, $10^{-3}$ và $10^{-4}$ (`TestPiyavskiiTen`). Các cận trường hợp xấu nhất $L/(2\varepsilon)$ là $3250$, $32500$ và $325000$, vì phương pháp chỉ làm mịn gần các cực tiểu thấp.

## Lời nguyền số chiều

Với $n$ biến, chi phí của cùng lập luận đó bị nâng lên lũy thừa $n$.

::: proposition prop:ncvx-lower-bound-dimension (Cực tiểu hóa toàn cục cần số lần tính giá trị theo hàm mũ) {lean="none: lập luận đối thủ trên mọi phương pháp cần một cách dựng dài mà Mathlib không có"}
Cho $L > 0$ và $\varepsilon > 0$, và cho $M$ là một số nguyên dương với $M < L/(2\varepsilon)$. Cho một phương pháp tính $f$ tại ít hơn $M^n$ điểm của hình lập phương $[0, 1]^n$ và trả về giá trị tốt nhất tìm được. Khi đó có một hàm $f$ L-Lipschitz trên hình lập phương mà với nó giá trị trả về vượt quá $\min f$ hơn $\varepsilon$.
:::

::: proof
Chạy phương pháp trên $f = 0$. Cắt hình lập phương thành $M^n$ hình lập phương con có cạnh $1/M$. Ít hơn $M^n$ điểm đã được dùng, nên có một hình lập phương con không chứa điểm nào trong số đó ở phần trong của nó. Cho $c$ là tâm của nó, và đặt $f(x) = \min \big( 0, L \lVert x - c \rVert - L/(2M) \big)$. Hàm này là L-Lipschitz và triệt tiêu bên ngoài quả cầu mở bán kính $1/(2M)$ quanh $c$, quả cầu này nằm trong phần trong của hình lập phương con. Vậy $f$ triệt tiêu tại mọi điểm đã dùng trên $f = 0$. Một phương pháp chọn mỗi điểm từ các giá trị đã thấy cho tới lúc đó sẽ dùng cùng các điểm đó trên $f$, và trả về giá trị $0$. Nhưng $\min f = -L/(2M) < -\varepsilon$.
:::

Với $L = 1$, $\varepsilon = 10^{-2}$ và $n = 10$, lấy $M = 49$: không phương pháp nào như vậy có thể hứa hẹn cực tiểu với sai số $10^{-2}$ bằng ít hơn $49^{10} \approx 8.0 \times 10^{16}$ lần tính giá trị. Cùng cái bướu đó đánh bại phương pháp đa khởi đầu, vốn chạy một phương pháp địa phương từ nhiều điểm xuất phát ngẫu nhiên: một điểm xuất phát rơi vào một hình lập phương con cho trước với xác suất $M^{-n}$.

## Nhánh và cận

Một số bài toán có cấu trúc mà một phương pháp toàn cục có thể dùng: một cận dưới rẻ trên mỗi phần của miền. Phương pháp **nhánh và cận** chia miền thành các phần, tức là phân nhánh, và loại bỏ mỗi phần mà cận dưới của nó không tốt hơn điểm tốt nhất tìm được cho tới lúc đó. Răng cưa của Piyavskii là một cận như vậy, và một phép nới lỏng lồi là cận thông dụng trong nhiều biến. A. H. Land và A. G. Doig đề xuất phương pháp này năm 1960 cho các bài toán quy hoạch nguyên, với các bài toán quy hoạch tuyến tính làm các phép nới lỏng [@land1960].

Lấy bài toán quy hoạch nguyên
$$ \text{maximize} \quad 5x_1 + 4x_2 \quad \text{subject to} \quad x_1 + x_2 \le 5 , \quad 10x_1 + 6x_2 \le 45 , \quad x_1, x_2 \ge 0 \text{ integers} . $$ {#eq:ncvx-integer-program}
Tập chấp nhận được của nó là một tập hữu hạn điểm, không lồi. Bỏ điều kiện $x$ nguyên, và kết quả là một [[linear-program|bài toán quy hoạch tuyến tính]] (@def:lpsx-linear-program), phép nới lỏng. Tập chấp nhận được của nó chứa các điểm nguyên, nên với một bài toán cực đại hóa, giá trị tối ưu của nó là một cận trên.

::: algorithm alg:ncvx-branch-bound (Nhánh và cận cho một bài toán quy hoạch nguyên) {lean="none: thủ tục giải các bài toán nới lỏng với số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: một bài toán quy hoạch nguyên cần cực đại hóa, với các cận $\mathrm{lo} \le x \le \mathrm{hi}$ trên các biến của nó.
1. đặt giá trị tốt nhất $v^* = -\infty$ và đặt gốc, không có cận thêm nào, lên một ngăn xếp
2. trong khi ngăn xếp chưa rỗng:
3. | lấy một nút từ ngăn xếp và giải phép nới lỏng của nó, với giá trị $v$ và nghiệm $x$
4. | nếu phép nới lỏng không chấp nhận được, hoặc $v \le v^*$, loại bỏ nút đó
5. | ngược lại, nếu $x$ nguyên, đặt $v^* = v$ và giữ $x$
6. | ngược lại chọn $j$ với $x_j$ không nguyên, và đẩy vào hai nút con $x_j \ge \lceil x_j \rceil$ và $x_j \le \lfloor x_j \rfloor$
7. trả về $x$ đã giữ và $v^*$
:::

Hàm `BranchBound` giải mỗi phép nới lỏng một cách chính xác trên các số hữu tỉ, bằng phương pháp đơn hình hai pha của Chương 5 (@alg:lpsx-two-phase):

```go file=examples/C4/nonconvex/nonconvex.go region=branch-bound
it := stack[len(stack)-1]
stack = stack[:len(stack)-1]
x, v, ok := relax(A, b, c, it.lo, it.hi)
nd := Node{Parent: it.parent, Lo: it.lo, Hi: it.hi, Feas: ok, X: x, Value: v}
id := len(tree)
j := -1
switch {
case !ok:
    nd.Fate = "infeasible"
case value != nil && v.Cmp(value) <= 0:
    nd.Fate = "bound"
default:
    for k := 0; k < n && j < 0; k++ {
        if !x[k].IsInt() {
            j = k
        }
    }
    if j < 0 {
        nd.Fate = "integer"
        best, value = x, v
    } else {
        nd.Fate = "branch"
    }
}
tree = append(tree, nd)
if j >= 0 {
    fl := new(big.Int).Quo(x[j].Num(), x[j].Denom()).Int64() // ⌊x_j⌋, as x_j > 0
    down, up := append([]int64(nil), it.hi...), append([]int64(nil), it.lo...)
    down[j], up[j] = fl, fl+1
    stack = append(stack, item{id, up, it.hi}, item{id, it.lo, down}) // x_j ≤ ⌊v⌋ is popped first
}
```

Trên @eq:ncvx-integer-program cây có năm nút, được vẽ trong @fig:ncvx-branch-bound (`TestBranchBound`). Phép nới lỏng ở gốc có nghiệm $(\frac{15}{4}, \frac54)$ với giá trị $\frac{95}{4}$, nên nó phân nhánh theo $x_1$. Nút con $x_1 \le 3$ cho điểm nguyên $(3, 2)$ với giá trị $23$. Nút con $x_1 \ge 4$ cho $(4, \frac56)$ với giá trị $\frac{70}{3} > 23$, nên nó phân nhánh theo $x_2$. Nút con $x_2 \le 0$ của nó cho $(\frac92, 0)$ với $\frac{45}{2} \le 23$ và bị loại bởi cận, còn nút con $x_2 \ge 1$ của nó thì không chấp nhận được. Nghiệm tối ưu là $(3, 2)$ với giá trị $23$. Làm tròn nghiệm của gốc cho $(4, 1)$, điểm này không chấp nhận được, và điểm nguyên chấp nhận được gần nhất bên dưới nó, $(3, 1)$, có giá trị $19$.

::: figure fig:ncvx-branch-bound {fig=c4-ncvx-branch-bound width=1}
Nhánh và cận trên @eq:ncvx-integer-program. (a) Đa giác của phép nới lỏng, các điểm nguyên của nó, nghiệm tối ưu $(\frac{15}{4}, \frac54)$ của phép nới lỏng, và hai phần $x_1 \le 3$ và $x_1 \ge 4$ của lần phân nhánh đầu tiên. (b) Cây, được duyệt theo chiều sâu với nút con $x_j \le \lfloor x_j \rfloor$ trước. Mỗi nút cho thấy giá trị phép nới lỏng của nó và kết cục của nó: phân nhánh, nguyên, bị loại bởi cận $23$, hoặc vô nghiệm.
:::

Các cận tốt và một thứ tự tốt của các nút quyết định kích thước của cây. Trong trường hợp xấu nhất cây có kích thước mũ.

::: check chk:ncvx-hard
Ma trận với các hàng $(1, -1)$ và $(-1, 1)$ có đồng dương không? Còn ma trận với các hàng $(1, -3)$ và $(-3, 1)$ thì sao? Chạy thuật toán Piyavskii với $L = 2$ trên $f(x) = \lvert x - 0.5 \rvert$ trên $[0, 1]$: tìm răng cưa sau hai lần tính giá trị đầu tiên và điểm thứ ba.
:::
