---
title: "Các dạng cho ta các không gian cực"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/03-shlt-forms.md
source_hash: "8681f845"
translator: agent
reviewed_by: ""
---

Lưới của @sec:shlt-opening là tập các không điểm của một dạng toàn phương. Trong mục này, ta chỉ ra rằng điều tương tự đúng cho ba họ lớn các dạng, và rằng mỗi dạng trong các họ đó cho một không gian cực theo tiên đề. Chứng minh tiên đề một hoặc tất cả chỉ là một dòng đại số tuyến tính.

## Ba loại dạng

Giả sử $V$ là một không gian vectơ có số chiều hữu hạn $m$ trên một trường $F$. Ta dùng ba loại dạng.

- (a) Một [[alternating-form|dạng thay phiên]] không suy biến $B$ trên $V$ (@def:form-alternating). Không suy biến nghĩa là không có $x \ne 0$ nào có $B(x, y) = 0$ với mọi $y \in V$.
- (b) Một dạng Hermite không suy biến. Ở đây $\sigma$ là một tự đẳng cấu của trường $F$ với $\sigma \ne 1$ và $\sigma^2 = 1$. Một dạng Hermite đối với $\sigma$ là một ánh xạ $B : V \times V \to F$ tuyến tính theo biến thứ hai và thỏa $B(y, x) = \sigma(B(x, y))$ với mọi $x, y$. Khi đó $B(\alpha x, y) = \sigma(\alpha) B(x, y)$, nên $B$ cộng tính theo biến thứ nhất nhưng không tuyến tính theo biến đó. Không suy biến có cùng nghĩa như trong (a).
- (c) Một [[quadratic-form-field|dạng toàn phương]] $Q$ trên $V$ (@def:form-quadratic-field) với dạng song tuyến tính $B(x, y) = Q(x + y) - Q(x) - Q(y)$, sao cho không có $x \ne 0$ nào có $Q(x) = 0$ và $B(x, y) = 0$ với mọi $y \in V$.

Trong đặc số $2$, dạng $B$ của trường hợp (c) có thể suy biến. Khi đó điều kiện nói rằng $Q$ không có không điểm nào khác $0$ trên tập các vectơ $x$ với $B(x, V) = 0$. Các dạng Hermite của A2 là các dạng trên $\mathbb{C}$ với phép liên hợp phức làm $\sigma$. Trên $\mathbb{F}_{q}$ với $q = s^2$, ánh xạ $\sigma(\alpha) = \alpha^s$ là một tự đẳng cấu cấp $2$ (@thm:ffld-galois-cyclic), và $B(x, y) = \sum_i \sigma(x_i) y_i$ là một dạng Hermite không suy biến trên $\mathbb{F}_q^m$.

Trong cả ba trường hợp, $B(x, y) = 0$ khi và chỉ khi $B(y, x) = 0$. Trong trường hợp (a), điều này là do $B(y, x) = -B(x, y)$, và trong trường hợp (c), dạng $B$ đối xứng. Với một không gian con $U$ của $V$, ta viết $U^\perp$ để chỉ tập các vectơ $v$ sao cho $B(u, v) = 0$ với mọi $u \in U$.

Một vectơ $x$ là kỳ dị nếu $B(x, x) = 0$ trong các trường hợp (a) và (b), và nếu $Q(x) = 0$ trong trường hợp (c). Vậy trong trường hợp (a), mỗi vectơ đều kỳ dị. Một không gian con $U$ là hoàn toàn kỳ dị nếu $B(u, u') = 0$ với mọi $u, u' \in U$ trong các trường hợp (a) và (b), và nếu $Q(u) = 0$ với mọi $u \in U$ trong trường hợp (c). Trong trường hợp (c), điều này kéo theo $B(u, u') = 0$ với mọi $u, u' \in U$. Mỗi vectơ của một không gian con hoàn toàn kỳ dị đều kỳ dị. Các điểm của một không gian con hoàn toàn kỳ dị được gọi là các điểm kỳ dị. Gọi $r$ là số chiều lớn nhất của một không gian con hoàn toàn kỳ dị. Trong chương này, ta luôn giả thiết $r \ge 2$.

Với hai vectơ kỳ dị $x$ và $y$, ta thường dùng sự kiện sau. Không gian con sinh bởi $x$ và $y$ là hoàn toàn kỳ dị khi và chỉ khi $B(x, y) = 0$. Trong trường hợp (c), đây là công thức
$$ Q(\alpha x + \beta y) = \alpha^2 Q(x) + \beta^2 Q(y) + \alpha \beta B(x, y) = \alpha \beta B(x, y), $$
và trong các trường hợp (a) và (b), sự kiện này suy ra từ $B(y, x) = 0 \iff B(x, y) = 0$. Ngoài ra $B(x, x) = 0$ với mỗi $x$ kỳ dị, vì trong trường hợp (c), $B(x, x) = 2 Q(x)$.

::: theorem thm:shlt-forms (Các dạng cho ta các không gian cực) {lean="none: this library has not stated it yet"}
Giả sử $V$, $F$ và dạng là như trong (a), (b) hoặc (c), với $r \ge 2$. Lấy các không gian con hoàn toàn kỳ dị có số chiều $1$ làm các điểm, và các không gian con hoàn toàn kỳ dị có số chiều $2$ làm các đường thẳng, mỗi không gian con được xem là tập các điểm của nó. Khi đó:

1. đây là một không gian cực theo tiên đề;
2. hai điểm kỳ dị $\langle x \rangle$ và $\langle y \rangle$ cộng tuyến khi và chỉ khi $B(x, y) = 0$;
3. các không gian con kỳ dị của không gian cực này là các tập điểm của các không gian con hoàn toàn kỳ dị của $V$, và hạng của không gian cực này là $r$.
:::

::: proof
Các tập điểm của hai không gian con khác nhau có số chiều $2$ là khác nhau, và hai điểm khác nhau nằm trong đúng một không gian con có số chiều $2$. Vậy ta có một không gian tuyến tính bộ phận. Có một đường thẳng, vì $r \ge 2$. Mỗi đường thẳng có $|F| + 1 \ge 3$ điểm, và đây là P1.

Phần 2 là sự kiện ở trên, cùng với $B(x, x) = 0$ cho trường hợp $\langle x \rangle = \langle y \rangle$.

Với P2, giả sử $p = \langle x \rangle$ là một điểm và $L$ là đường thẳng của không gian con hoàn toàn kỳ dị $U$, với $p \notin L$. Ánh xạ $f : U \to F$ với $f(y) = B(x, y)$ là tuyến tính. Hạt nhân của ánh xạ này là $U$, hoặc có số chiều $1$, vì $\dim U = 2$. Theo phần 2, trong trường hợp thứ nhất, $p$ cộng tuyến với mọi điểm của $L$, và trong trường hợp thứ hai, $p$ cộng tuyến với đúng một điểm của $L$.

Với P3, giả sử $p = \langle x \rangle$ là một điểm. Khi đó $x \ne 0$ là kỳ dị, nên có một vectơ $w$ với $B(x, w) \ne 0$. Trong các trường hợp (a) và (b), đây là tính không suy biến, và trong trường hợp (c), đây là điều kiện về $Q$. Ta nhân $w$ với một vô hướng sao cho $B(x, w) = 1$. Ta tìm $\alpha \in F$ sao cho $y = w + \alpha x$ là kỳ dị. Vì $B(x, x) = 0$, mỗi $y$ như vậy có $B(x, y) = 1$, nên $y \ne 0$, và điểm $\langle y \rangle$ không cộng tuyến với $p$.

- Trong trường hợp (a), lấy $\alpha = 0$.
- Trong trường hợp (c), ta có $Q(w + \alpha x) = Q(w) + \alpha^2 Q(x) + \alpha B(w, x) = Q(w) + \alpha$. Lấy $\alpha = -Q(w)$.
- Trong trường hợp (b), ta có $B(w, x) = \sigma(1) = 1$, nên $B(y, y) = B(w, w) + \alpha + \sigma(\alpha)$. Gọi $F_0$ là trường con gồm các phần tử $\beta$ với $\sigma(\beta) = \beta$. Giá trị $B(w, w) = \sigma(B(w, w))$ nằm trong $F_0$. Vết $\operatorname{Tr}(\alpha) = \alpha + \sigma(\alpha)$ là một ánh xạ $F_0$-tuyến tính từ $F$ vào $F_0$. Ánh xạ này khác $0$: nếu không, $\operatorname{Tr}(1) = 2 = 0$, nên $F$ có đặc số $2$, và khi đó $\sigma(\alpha) = -\alpha = \alpha$ với mọi $\alpha$, trái với $\sigma \ne 1$. Một ánh xạ tuyến tính khác $0$ vào không gian $F_0$ có số chiều $1$ trên $F_0$ là toàn ánh. Vậy có một $\alpha$ với $\operatorname{Tr}(\alpha) = -B(w, w)$.

Với phần 3, giả sử $U$ là một không gian con hoàn toàn kỳ dị. Các điểm của $U$ là kỳ dị, hai điểm bất kỳ trong số đó cộng tuyến theo phần 2, và một đường thẳng có hai điểm trong $U$ nằm trong $U$. Vậy tập các điểm của $U$ là một không gian con kỳ dị. Ngược lại, giả sử $S$ là một không gian con kỳ dị, và gọi $U$ là không gian sinh bởi các vectơ của các điểm của $S$. Với các vectơ $x_1, \dots, x_k$ của các điểm của $S$, ta có $B(x_i, x_j) = 0$ theo phần 2. Trong các trường hợp (a) và (b), điều này cho $B(U, U) = 0$. Trong trường hợp (c), điều này cho
$$ Q(x_1 + \dots + x_k) = \textstyle\sum_i Q(x_i) + \sum_{i < j} B(x_i, x_j) = 0, $$
và vì các vô hướng có thể gộp vào các $x_i$, điều này nghĩa là $Q(U) = 0$. Vậy $U$ là hoàn toàn kỳ dị. Ta chứng minh bằng quy nạp theo $k$ rằng mỗi điểm $\langle x_1 + \dots + x_k \rangle$ nằm trong $S$. Đặt $z = x_1 + \dots + x_{k - 1}$. Nếu $z = 0$, hoặc nếu $\langle z \rangle = \langle x_k \rangle$, thì không có gì phải chứng minh. Nếu không, $\langle z \rangle$ và $\langle x_k \rangle$ là hai điểm khác nhau của $S$, và $\langle z + x_k \rangle$ nằm trên đường thẳng đi qua hai điểm đó. Đường thẳng này nằm trong $S$. Vậy $S$ là tập các điểm của $U$.

Một không gian con hoàn toàn kỳ dị được sinh bởi các điểm của nó, nên tương ứng giữa các không gian con kỳ dị và các không gian con hoàn toàn kỳ dị bảo toàn quan hệ bao hàm theo cả hai chiều. Một dãy gồm $n$ không gian con kỳ dị khác rỗng đôi một khác nhau cho các không gian con hoàn toàn kỳ dị có số chiều $1 \le d_1 < \dots < d_n \le r$, nên $n \le r$. Một không gian con hoàn toàn kỳ dị có số chiều $r$ chứa một dãy các không gian con có số chiều $1, 2, \dots, r$, và các không gian con này là hoàn toàn kỳ dị. Vậy hạng là $r$.
:::

Chứng minh P2 là sự kiện rằng một dạng tuyến tính trên một mặt phẳng triệt tiêu trên một đường thẳng của mặt phẳng đó hoặc trên toàn bộ mặt phẳng đó. Một bài tập yêu cầu bạn chứng minh điều này trong Lean. Chương trình kiểm tra các tiên đề bằng hàm dưới đây. Chương trình dựng mọi điểm kỳ dị và mọi đường thẳng cho mỗi họ trong sáu họ của @sec:shlt-counts với hạng $2$ và $q \le 4$, và cho bốn họ trên $\mathbb{F}_2$ với hạng $3$. Chương trình không tìm thấy lỗi nào.

```go file=examples/G25/polar/polar.go region=oneorall
// Axioms returns nil if g is a polar space in the sense of the chapter: each line has at least three points, two
// points lie on at most one line, a point p off a line L is collinear with one point or with all points of L, and
// no point is collinear with all points.
func Axioms(g Geometry) error {
    col := make([][]bool, g.Points)
    for p := range col {
        col[p] = make([]bool, g.Points)
        col[p][p] = true
    }
    for _, l := range g.Lines {
        if len(l) < 3 {
            return fmt.Errorf("a line with %d points", len(l))
        }
        for _, a := range l {
            for _, b := range l {
                if a != b && col[a][b] {
                    return fmt.Errorf("the points %d and %d lie on two lines", a, b)
                }
            }
        }
        for _, a := range l {
            for _, b := range l {
                col[a][b] = true
            }
        }
    }
    for i, l := range g.Lines {
        for p := range g.Points {
            if slices.Contains(l, p) {
                continue
            }
            k := 0
            for _, a := range l {
                if col[p][a] {
                    k++
                }
            }
            if k != 1 && k != len(l) {
                return fmt.Errorf("the point %d is collinear with %d points of line %d", p, k, i)
            }
        }
    }
    for p := range g.Points {
        if !slices.Contains(col[p], false) {
            return fmt.Errorf("the point %d is collinear with all points", p)
        }
    }
    return nil
}
```

## Ví dụ

::: example ex:shlt-doily (Mười lăm điểm từ sáu ký hiệu)
Các tập con có số phần tử chẵn của $\{1, 2, 3, 4, 5, 6\}$ tạo thành một không gian vectơ $E$ có số chiều $5$ trên $\mathbb{F}_2$, với hiệu đối xứng làm phép cộng. Đặt $J = \{1, \dots, 6\}$, và đặt $V = E / \{\emptyset, J\}$, có số chiều $4$. Vậy mỗi vectơ khác $0$ của $V$ là một cặp gồm một tập hai phần tử $\{a, b\}$ và phần bù của nó, và ta đặt tên cho vectơ đó bằng cặp $ab$. Có $15$ cặp. Gọi $B(X, Y)$ là số phần tử của $X \cap Y$, modulo $2$. Ánh xạ này song tuyến tính trên $E$, và $B(X, J)$ là số phần tử của $X$, là một số chẵn. Vậy $B$ được xác định trên $V$. Dạng này thay phiên, vì $B(X, X) = 0$. Dạng này không suy biến: nếu $B(X, Y) = 0$ với mọi cặp $Y$, thì với mỗi cặp, $X$ chứa cả hai phần tử của cặp đó hoặc không chứa phần tử nào của cặp đó, nên $X = \emptyset$ hoặc $X = J$.

Vậy ta ở trong trường hợp (a), và cả $15$ điểm đều kỳ dị. Hai cặp khác nhau có chung một phần tử hoặc không có phần tử chung nào, nên $ab$ và $cd$ cộng tuyến khi và chỉ khi hai cặp này rời nhau. Điểm thứ ba của đường thẳng là $ab + cd$, tức là phần bù của $\{a, b, c, d\}$, là cặp $ef$ gồm hai phần tử còn lại. Vậy các đường thẳng là $15$ cách chia $\{1, \dots, 6\}$ thành ba cặp, như $\{12, 34, 56\}$. Mỗi đường thẳng có ba điểm, và mỗi điểm nằm trên ba đường thẳng: $12$ nằm trên các đường thẳng với $\{34, 56\}$, $\{35, 46\}$ và $\{36, 45\}$. Vậy $s = t = 2$ trong @ex:shlt-small, và có $15$ điểm. @fig:shlt-doily cho thấy không gian cực này. Theo @thm:form-symplectic-basis, mỗi dạng thay phiên không suy biến trên $\mathbb{F}_2^4$ có một cơ sở với cùng ma trận, nên đây là không gian cực của mỗi dạng đó.
:::

::: figure fig:shlt-doily {fig=g25-shlt-doily width=0.62}
Không gian cực của dạng thay phiên trên $\mathbb{F}_2^4$, với $15$ điểm và $15$ đường thẳng của không gian cực đó. Điểm $ab$ là cặp $\{a, b\}$ của @ex:shlt-doily, và mỗi đường thẳng được vẽ là một đoạn thẳng hoặc một cung đi qua ba điểm của đường thẳng đó. Hai điểm cộng tuyến khi và chỉ khi hai cặp rời nhau.
:::

::: example ex:shlt-hermitian-surface (Một mặt Hermite)
Lấy $q = 4$, nên $s = 2$ và $\sigma(\alpha) = \alpha^2$ trên $\mathbb{F}_4$. Dạng $B(x, y) = \sum_{i = 1}^{4} x_i^2 y_i$ trên $\mathbb{F}_4^4$ là dạng Hermite, và $B(x, x) = \sum_i x_i^3$. Mỗi $x_i^3$ bằng $0$ hoặc $1$, nên $x$ là kỳ dị khi và chỉ khi số tọa độ $x_i \ne 0$ là số chẵn. Chương trình tìm được $45$ điểm kỳ dị và $27$ đường thẳng, với $5$ điểm trên mỗi đường thẳng. Vậy có $27 \cdot 5 = 135$ cặp gồm một điểm và một đường thẳng đi qua điểm đó, và trung bình có $135 / 45 = 3$ đường thẳng đi qua một điểm. @sec:shlt-counts chỉ ra rằng hạng là $2$ và rằng các số này suy ra từ một công thức.
:::

## Những gì không có trong danh sách

Danh sách bỏ qua các dạng song tuyến tính đối xứng trong đặc số $2$. Lấy $B(x, y) = x_1 y_1 + x_2 y_2 + x_3 y_3 + x_4 y_4$ trên $\mathbb{F}_2^4$. Dạng này đối xứng và không suy biến. Vì $x_i^2 = x_i$, vectơ $x$ có $B(x, x) = 0$ khi và chỉ khi $x$ có một số chẵn tọa độ bằng $1$. Có $7$ vectơ như vậy khác $0$, và $B = 0$ trên không gian con $\langle 1111, 1100 \rangle$. Nhưng $B(1111, x) = 0$ với mỗi $x$ có $B(x, x) = 0$. Vậy nếu ta lấy các điểm $\langle x \rangle$ với $B(x, x) = 0$ và các không gian con có số chiều $2$ mà trên đó $B$ triệt tiêu, thì điểm $\langle 1111 \rangle$ cộng tuyến với mọi điểm, và P3 sai. Trong đặc số $2$, ánh xạ $x \mapsto B(x, x)$ là cộng tính, nên các vectơ với $B(x, x) = 0$ luôn tạo thành một không gian con, và trên không gian con đó, $B$ là thay phiên. Vậy các dạng này không cho gì mới.

Trường hợp (c) cho phép $B$ suy biến trong đặc số $2$. Đặt $Q(x) = x_0^2 + x_1 y_1 + x_2 y_2$ trên $\mathbb{F}_2^5$, với các tọa độ $x_0, x_1, y_1, x_2, y_2$. Khi đó $B(x, x') = x_1 y_1' + x_1' y_1 + x_2 y_2' + x_2' y_2$, vì $2 x_0 x_0' = 0$. Vectơ $x \ne 0$ duy nhất với $B(x, V) = 0$ là $e_0 = (1, 0, 0, 0, 0)$, và $Q(e_0) = 1$. Vậy điều kiện của (c) được thỏa. Chương trình tìm được $15$ điểm kỳ dị và $15$ đường thẳng, là các số của @ex:shlt-doily. Một bài tập chỉ ra rằng đây không phải là ngẫu nhiên.

## Hai loại khẳng định

Từ đây trở đi, ta có hai loại đối tượng. @sec:shlt-singular và @sec:shlt-maximal nói về các không gian cực theo tiên đề. Các chứng minh của hai mục đó chỉ dùng các tiên đề P1, P2 và P3, hạng hữu hạn và các kết quả về không gian xạ ảnh tổng hợp của Chương 3. @sec:shlt-counts và @sec:shlt-klein nói về các không gian cực của các dạng, và các chứng minh của hai mục đó dùng đại số tuyến tính. Theo phần 3 của @thm:shlt-forms, hạng của không gian cực của một dạng là $r$, số chiều lớn nhất của một không gian con hoàn toàn kỳ dị. Một số sách gọi $r$ là chỉ số Witt của dạng.

::: check chk:shlt-forms
1. Trong trường hợp (c) với $Q(x) = x_1 y_1 + x_2 y_2$ trên $F^4$, chứng minh rằng $\langle e_1, e_2 \rangle$ và $\langle e_1, f_2 \rangle$ là các đường thẳng, trong đó $e_i$ và $f_i$ là các vectơ đơn vị của $x_i$ và $y_i$. Hai đường thẳng này có chung điểm nào?
2. Trong @ex:shlt-doily, liệt kê ba đường thẳng đi qua $14$.
3. Trong chứng minh P3 cho $Q(x) = x_1 y_1 + x_2 y_2$, lấy $x = e_1$. Tìm một $y$ kỳ dị với $B(x, y) = 1$.
:::
