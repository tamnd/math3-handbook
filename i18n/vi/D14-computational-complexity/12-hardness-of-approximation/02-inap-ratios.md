---
title: "Tỉ số và sơ đồ"
source: content/D14-computational-complexity/12-hardness-of-approximation/02-inap-ratios.md
source_hash: "4a7c6abe"
translator: agent
reviewed_by: ""
---

## Các bài toán có giá trị

::: definition def:inap-ratio (Bài toán tối ưu NP, tỉ số xấp xỉ, sơ đồ) {lean="none: thư viện này không có các bài toán tối ưu với cận thời gian"}
Một [[optimization-problem-np|**bài toán tối ưu NP**]] gồm

- một tập các thể hiện có thể nhận biết được trong thời gian đa thức,
- với mỗi thể hiện $x$, một tập các *nghiệm chấp nhận được*, tập này không rỗng. Độ dài của các nghiệm nhiều nhất là một đa thức cố định theo $|x|$, và một thuật toán thời gian đa thức quyết định xem một từ có phải là nghiệm chấp nhận được của $x$ hay không,
- một giá trị nguyên $c(x, y) \geq 0$ cho mỗi nghiệm chấp nhận được $y$, tính được trong thời gian đa thức,
- từ “cực đại hóa” hoặc từ “cực tiểu hóa”.

Giá trị tối ưu $\mathrm{opt}(x)$ là giá trị lớn nhất, hoặc nhỏ nhất, của một nghiệm chấp nhận được. Một [[approximation-algorithm|**thuật toán xấp xỉ**]] là một thuật toán thời gian đa thức tìm được một nghiệm chấp nhận được $y$ cho mỗi thể hiện $x$. Thuật toán có [[approximation-ratio|**tỉ số xấp xỉ**]] $\rho$ nếu với mọi $x$
$$
c(x, y) \leq \rho \cdot \mathrm{opt}(x) \ \text{(cực tiểu hóa, } \rho \geq 1\text{)}, \qquad c(x, y) \geq \rho \cdot \mathrm{opt}(x) \ \text{(cực đại hóa, } 0 < \rho \leq 1\text{)}.
$$
Tỉ số cũng có thể là một hàm của thể hiện, chẳng hạn của số $n$ các thành phố. Một [[polynomial-time-approximation-scheme|**sơ đồ xấp xỉ thời gian đa thức**]] là một thuật toán với đầu vào là $x$ và một số hữu tỉ $\varepsilon \in (0, 1)$. Sơ đồ có tỉ số $1 + \varepsilon$ đối với một bài toán cực tiểu hóa và $1 - \varepsilon$ đối với một bài toán cực đại hóa. Với mỗi $\varepsilon$ cố định, thời gian chạy của sơ đồ nhiều nhất là một đa thức theo $|x|$.
:::

Có hữu hạn nghiệm, nên giá trị tối ưu tồn tại. Nếu giá trị tối ưu của một bài toán cực tiểu hóa là $0$, thì một thuật toán với tỉ số bất kỳ phải tìm được một nghiệm tốt nhất.

Đa thức của một sơ đồ có thể thay đổi theo $\varepsilon$. Thời gian $n^{1/\varepsilon}$ là được phép, tuy khi đó sai số một phần trăm tốn $n^{100}$. Sơ đồ tiếp theo tốt hơn nhiều: thời gian của sơ đồ này là một đa thức theo $|x|$ và theo $1/\varepsilon$. C7 gọi một sơ đồ như vậy là sơ đồ xấp xỉ thời gian đa thức đầy đủ.

## Bài toán cái túi: làm tròn các giá trị

Theo @thm:dyp-knapsack, một bảng tìm được cách xếp tốt nhất trong thời gian $O(nW)$ với sức chứa $W$. Thời gian này không phải là đa thức, vì $W$ chỉ có khoảng $\log_2 W$ chữ số. Ta dùng một bảng theo các *giá trị* và trước hết làm cho các giá trị nhỏ đi. Một thay đổi nhỏ của mọi giá trị chỉ làm giá trị tốt nhất thay đổi một ít.

::: proposition prop:inap-knapsack (Một sơ đồ cho bài toán cái túi) {lean="none: thư viện này không có các bài toán tối ưu với cận thời gian"}
Bài toán cái túi có một sơ đồ cần nhiều nhất $(n+1)(n^2/\varepsilon + 1)$ mục của một bảng. Thời gian chạy của sơ đồ nhiều nhất là một đa thức theo độ dài của đầu vào và theo $1/\varepsilon$.
:::

::: proof
*Bảng.* Gọi các trọng lượng là $w_i \geq 1$, các giá trị là $v_i \geq 0$, và đặt $V = \sum_i v_i$. Với $0 \leq i \leq n$ và $0 \leq p \leq V$, gọi $L(i, p)$ là trọng lượng nhỏ nhất của một tập con của $i$ đồ vật đầu tiên có giá trị đúng bằng $p$, hoặc $\infty$ nếu không có tập con nào như vậy. Khi đó $L(0, 0) = 0$, $L(0, p) = \infty$ với $p > 0$, và với $i \geq 1$
$$
L(i, p) = \min\bigl(L(i - 1, p),\ w_i + L(i - 1, p - v_i)\bigr),
$$
trong đó số hạng thứ hai được bỏ đi nếu $p < v_i$. Số $p$ lớn nhất có $L(n, p) \leq W$ là giá trị tối ưu, và việc đi ngược qua bảng tìm được một tập. Như vậy ta được một cách xếp tốt nhất với khoảng $n(V + 1)$ mục.

*Làm tròn.* Bỏ đi mọi đồ vật có $w_i > W$, vì các đồ vật này không thuộc tập chấp nhận được nào. Gọi $n$ là số đồ vật còn lại. Nếu không còn đồ vật nào, hoặc nếu mọi giá trị đều là $0$, thì tập rỗng là một cách xếp tốt nhất. Trong trường hợp còn lại, gọi $v_{\max} > 0$ là giá trị lớn nhất và đặt
$$
K = \frac{\varepsilon v_{\max}}{n}, \qquad v_i' = \lfloor v_i / K \rfloor .
$$
Dùng bảng để tìm một tập tốt nhất $S$ đối với các giá trị $v_i'$, và đưa ra $S$. Tập này chấp nhận được, vì các trọng lượng không thay đổi.

*Sai số.* Ta có $K v_i' \leq v_i < K v_i' + K$. Gọi $O$ là một tập tốt nhất đối với các giá trị $v_i$. Khi đó
$$
\sum_{i \in S} v_i \geq K \sum_{i \in S} v_i' \geq K \sum_{i \in O} v_i' \geq \sum_{i \in O} v_i - nK = \mathrm{opt} - \varepsilon v_{\max} \geq (1 - \varepsilon)\, \mathrm{opt} .
$$
Bước thứ hai đúng vì $S$ là tốt nhất đối với các giá trị $v_i'$. Bước cuối cùng đúng vì riêng đồ vật có giá trị $v_{\max}$ xếp vừa vào túi, nên $\mathrm{opt} \geq v_{\max}$.

*Thời gian.* Mỗi $v_i'$ nhiều nhất là $n/\varepsilon$, nên tổng các $v_i'$ nhiều nhất là $n^2/\varepsilon$. Bảng có nhiều nhất $(n+1)(n^2/\varepsilon + 1)$ mục. Mỗi mục là một số có độ dài nhiều nhất bằng độ dài của $\sum_i w_i$.
:::

::: example ex:inap-knapsack (Bốn đồ vật)
Lấy các cặp trọng lượng và giá trị $(3, 297)$, $(4, 401)$, $(5, 498)$, $(6, 612)$, sức chứa $W = 10$ và $\varepsilon = \frac12$. Tập tốt nhất gồm các đồ vật $2$ và $4$, có trọng lượng $10$ và giá trị $1013$. Ở đây $K = \frac12 \cdot 612/4 = 76.5$, và các giá trị làm tròn là $3, 5, 6, 8$. Tập tốt nhất đối với các giá trị này vẫn là $\{2, 4\}$, với giá trị làm tròn $13$. Bảng có $23$ cột thay vì $1809$ cột. Lời bảo đảm chỉ là một nửa giá trị tối ưu, tức là $506.5$. Kết quả lại chính là giá trị tối ưu (@fig:inap-rounding).
:::

::: figure fig:inap-rounding {fig=d14-inap-rounding width=0.95}
Bốn giá trị của @ex:inap-knapsack trên thang chia theo $K = 76.5$. Mỗi giá trị lùi xuống bội gần nhất của $K$, nên mất ít hơn $K$.
:::

Hàm `Scheme` làm tròn bằng các số nguyên. Sai số là `a/b`, nên giá trị làm tròn là $\lfloor v \cdot bn/(a \cdot v_{\max}) \rfloor$. Hàm `Best` điền bảng của chứng minh và trả về các chỉ số của một tập tốt nhất.

```go file=examples/D14/approx/approx.go region=scheme
// Scheme returns a set of items of weight at most capacity. Its value is at least 1 - a/b times the
// largest value. The value v of an item becomes the integer part of v/scale for scale = (a/b)*top/n.
func Scheme(weights, values []int, capacity, a, b int) []int {
    var items, light, small []int // the items that fit, with weights and rounded values
    top := 0
    for i, w := range weights {
        if w <= capacity {
            items, light = append(items, i), append(light, w)
            top = max(top, values[i])
        }
    }
    if top == 0 {
        return nil
    }
    for _, i := range items {
        small = append(small, values[i]*b*len(items)/(a*top))
    }
    chosen := Best(light, small, capacity)
    for j, k := range chosen {
        chosen[j] = items[k]
    }
    return chosen
}
```

## Lộ trình: không bảo đảm được gì

::: proposition prop:inap-tsp (Không có tỉ số nào cho các khoảng cách tùy ý) {lean="none: thư viện này không có các bài toán tối ưu với cận thời gian"}
Cho $\rho(n) \geq 1$ là một số nguyên tính được từ $n$ trong thời gian đa thức theo $n$. Nếu $\mathrm{P} \neq \mathrm{NP}$, thì không thuật toán xấp xỉ nào cho bài toán người du lịch với các khoảng cách tùy ý có tỉ số $\rho(n)$ đối với $n$ thành phố.
:::

::: proof
Giả sử $A$ là một thuật toán như vậy. Ta quyết định trong thời gian đa thức xem một đồ thị $G$ có $n$ đỉnh có chu trình Hamilton hay không. Đây là một bài toán $\mathrm{NP}$-đầy đủ (@prop:ckl-undirected). Với $n \leq 2$, câu trả lời là “không”. Với $n \geq 3$, các thành phố là các đỉnh, với các khoảng cách
$$
d(u, v) = 1 \ \text{ nếu } uv \text{ là một cạnh}, \qquad d(u, v) = n\rho(n) + 1 \ \text{ nếu không.}
$$
Các số này có độ dài đa thức. Nếu $G$ có một chu trình Hamilton, thì giá trị tối ưu là $n$, và $A$ tìm được một lộ trình có độ dài nhiều nhất là $n\rho(n)$. Nếu $G$ không có chu trình Hamilton, thì mỗi lộ trình dùng một cặp không phải là cạnh, nên có độ dài ít nhất là $n\rho(n) + 1$. Vậy độ dài của lộ trình mà $A$ tìm được cho ta câu trả lời.
:::

Thừa số $\rho(n) = 2^n$ là được phép: số này có $n + 1$ chữ số nhị phân. Với $n = 5$ và thừa số $100$, các khoảng cách là $1$ và $501$. Một đồ thị có chu trình Hamilton có một lộ trình độ dài $5$. Nếu đồ thị không có chu trình Hamilton, thì mỗi lộ trình có độ dài ít nhất là $505$.

Chứng minh tạo ra những khoảng cách vi phạm bất đẳng thức tam giác: đường đi qua một thành phố thứ ba có thể ngắn hơn đường đi thẳng. Nếu bất đẳng thức tam giác đúng, thì có thể đạt tỉ số $\frac32$ (@exr:inap-metric-tsp).

Chứng minh này có một dạng mà ta sẽ còn dùng nhiều lần. Phép quy dẫn đưa “có” tới một giá trị tối ưu nhỏ và “không” tới một giá trị tối ưu lớn, và *không có thể hiện nào nằm ở giữa*. Khoảng cách càng rộng thì càng loại trừ được nhiều thuật toán.

::: check chk:inap-ratios
1. Trong @ex:inap-knapsack, $\varepsilon$ phải nhỏ đến mức nào để @prop:inap-knapsack bảo đảm một tập có giá trị $1013$? Mọi giá trị đều là số nguyên.
2. Vì sao trước hết sơ đồ bỏ đi các đồ vật nặng hơn $W$? Nếu không làm vậy, bước nào của chứng minh sẽ sai?
3. Bài toán “tìm một chu trình Hamilton có độ dài nhỏ nhất trong một đồ thị với độ dài trên các cạnh” có phải là một bài toán tối ưu NP theo nghĩa của @def:inap-ratio hay không?
:::
