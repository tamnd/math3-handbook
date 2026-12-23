---
title: Tính ánh xạ
source: content/N5-complex-analysis/10-riemann-mapping/08-rmt-computing.md
source_hash: "c34ad439"
translator: agent
reviewed_by: ""
---

Chứng minh trong @sec:rmt-proof tìm ánh xạ Riemann như nghiệm của một bài toán cực trị. Nó không nói cách tìm ánh xạ cực trị. Koebe đã biến chứng minh thành một phép dựng: lặp lại bước căn bậc hai của @prop:rmt-onto, mỗi lần tại điểm biên gần điểm gốc nhất. Mục này mô tả phép lặp của ông, chứng minh rằng nó hội tụ, và chạy nó trên một hình vuông.

## Phép lặp

Cho $U \ne \mathbb{C}$ đơn liên và $a \in U$. Bắt đầu với một ánh xạ đơn ánh $F_0 \colon U \to \mathbb{D}$ với $F_0(a) = 0$, chẳng hạn ánh xạ của @prop:rmt-nonempty. Với một miền bị chặn, một phép tịnh tiến và một phép co giãn là đủ: $F_0(z) = (z - a)/\rho$ với $\rho > \sup_{z \in U} |z - a|$. Mỗi bước thay miền $U_n = F_n(U) \subseteq \mathbb{D}$ bằng một miền $U_{n+1}$ "tròn hơn" khi nhìn từ $0$.

::: algorithm alg:rmt-koebe (Phép lặp Koebe)
1. cho $F_0 \colon U \to \mathbb{D}$ đơn ánh với $F_0(a) = 0$, và một số bước $N$
2. với $n = 0, 1, \dots, N - 1$
3. | đặt $U_n = F_n(U)$, $r_n$ là khoảng cách từ $0$ tới $\mathbb{D} \setminus U_n$, và $c_n \notin U_n$ là một điểm với $|c_n| = r_n$
4. | đặt $s_n$ là một căn bậc hai của $\varphi_{c_n}$ trên $U_n$, và $w_n = s_n(0)$
5. | đặt $F_{n+1} = \varphi_{w_n} \circ s_n \circ F_n$
6. trả về $F_N$, $r_N$ và $|F_N'(a)|$
:::

Điểm $c_n$ tồn tại vì $\mathbb{D} \setminus U_n$ đóng trong $\mathbb{D}$ và khác rỗng (nếu $U_n = \mathbb{D}$ thì ta có thể dừng). Căn bậc hai $s_n$ tồn tại theo @prop:rmt-square-root: ánh xạ $\varphi_{c_n}$ đơn ánh trên $U_n$ và không có không điểm ở đó, vì không điểm duy nhất $c_n$ của nó không thuộc $U_n$.

::: lemma lem:rmt-koebe-step (Một bước) {lean="none: needs the square root branches of the iteration of Koebe, which are not in the module"}
Ánh xạ bước $T_n = \varphi_{w_n} \circ s_n$ đơn ánh trên $U_n$, ánh xạ $U_n$ vào $\mathbb{D}$, giữ cố định $0$, và
$$ |T_n'(0)| = \frac{1 + r_n}{2 \sqrt{r_n}} = 1 + \frac{(1 - \sqrt{r_n})^2}{2 \sqrt{r_n}}. $$ {#eq:rmt-koebe-step}
:::

::: proof
Ba khẳng định đầu suy ra như trong chứng minh của @prop:rmt-onto, với $f$ được thay bằng ánh xạ đồng nhất của $U_n$ và $c$ bằng $c_n$. Chứng minh đó cũng viết ánh xạ đồng nhất dưới dạng $Q \circ T_n$ với $|Q'(0)| = \frac{2 \sqrt{|c|}}{1 + |c|}$ (@eq:rmt-koebe-derivative). Vậy $|T_n'(0)| = 1/|Q'(0)|$, chính là biểu thức thứ nhất. Biểu thức thứ hai là đẳng thức $1 + r = 2 \sqrt{r} + (1 - \sqrt{r})^2$.
:::

Vậy mỗi bước nhân đạo hàm tại $a$ với một thừa số lớn hơn $1$, và thừa số này gần $1$ chỉ khi $r_n$ gần $1$. Bổ đề Schwarz cho các cận hai phía của đạo hàm cần tìm tại mỗi bước.

::: proposition prop:rmt-koebe-bracket (Một khoảng kẹp cho đạo hàm) {lean="none: rests on lem:rmt-koebe-step"}
Cho $f$ là ánh xạ Riemann của $U$ với điểm gốc $a$. Khi đó với mọi $n$
$$ |F_n'(a)| \le f'(a) \le \frac{|F_n'(a)|}{r_n}. $$ {#eq:rmt-koebe-bracket}
:::

::: proof
Ánh xạ $F_n \circ f^{-1}$ đưa $\mathbb{D}$ vào $\mathbb{D}$ và $0$ tới $0$. Theo bổ đề Schwarz (@thm:conf-schwarz-lemma), đạo hàm $F_n'(a)/f'(a)$ của nó tại $0$ có môđun không vượt quá $1$. Đây là bất đẳng thức bên trái. Đĩa $D(0, r_n)$ nằm trong $U_n$, nên $z \mapsto f(F_n^{-1}(r_n z))$ đưa $\mathbb{D}$ vào $\mathbb{D}$ và $0$ tới $0$. Đạo hàm của nó tại $0$ là $r_n f'(a) / F_n'(a)$, và bổ đề Schwarz cho bất đẳng thức bên phải.
:::

::: theorem thm:rmt-koebe-converges (Phép lặp Koebe hội tụ) {lean="none: rests on prop:rmt-koebe-bracket"}
Trong @alg:rmt-koebe, $r_n \to 1$. Cho $\theta_n$ là một acgumen của $F_n'(a)$. Khi đó $e^{-i\theta_n} F_n \to f$ đều địa phương trên $U$, trong đó $f$ là ánh xạ Riemann với điểm gốc $a$.
:::

::: proof
Theo @lem:rmt-koebe-step và quy tắc dây chuyền,
$$ |F_n'(a)| = |F_0'(a)| \prod_{k=0}^{n-1} \left( 1 + \frac{(1 - \sqrt{r_k})^2}{2 \sqrt{r_k}} \right). $$
Các tích riêng phần tăng và không vượt quá $f'(a) / |F_0'(a)|$ theo @eq:rmt-koebe-bracket. Vậy tích hội tụ, và các thừa số của nó dần tới $1$. Vì $2 \sqrt{r_k} \le 2$, ta được $(1 - \sqrt{r_k})^2 \to 0$, nên $r_k \to 1$.

Khi đó cả hai vế của @eq:rmt-koebe-bracket dần tới cùng một giới hạn, nên $|F_n'(a)| \to f'(a)$. Đặt $G_n = e^{-i\theta_n} F_n$. Các ánh xạ này nằm trong họ $\mathcal{S}_a$ của @eq:rmt-family, và $G_n'(a) = |F_n'(a)| \to f'(a)$. Theo @prop:rmt-extremal, một phần tử nào đó của $\mathcal{S}_a$ đạt giá trị lớn nhất $M$ của $|g'(a)|$. Nó là toàn ánh theo @prop:rmt-onto, và sau một phép quay nó bằng $f$ theo @thm:rmt-uniqueness. Vậy $M = f'(a)$.

Giả sử $G_n$ không hội tụ đều địa phương tới $f$. Khi đó có một tập compact $K \subseteq U$, một số $\varepsilon > 0$ và một dãy con với $\sup_K |G_n - f| \ge \varepsilon$. Theo định lý Montel, một dãy con nữa hội tụ đều địa phương tới một $g$ nào đó. Khi đó $g'(a) = M > 0$, nên $g$ không là hằng, và $g \in \mathcal{S}_a$ theo @thm:rmt-injective-limit. Vậy $g$ là cực trị, nó là toàn ánh theo @prop:rmt-onto, và $g = f$ theo @thm:rmt-uniqueness, vì $g'(a) > 0$. Điều này mâu thuẫn với cách chọn dãy con.
:::

Chứng minh cho thấy sự hội tụ nhưng không cho tốc độ. Tổng $\sum_k (1 - \sqrt{r_k})^2$ hữu hạn, và điều này cho phép $1 - r_n$ giảm như $1/n$. Các thí nghiệm dưới đây cho thấy nó thực sự giảm nhanh cỡ này, nên phép lặp chậm.

## Một phiên bản rời rạc

Một chương trình không thể lưu miền $U_n$, nhưng có thể lưu biên của nó. Cho $U$ là phần trong của một đường cong Jordan $\gamma$, sao cho $U_n$ là phần trong của đường cong $F_n \circ \gamma$ theo @thm:rmt-caratheodory. Chương trình giữ các điểm mẫu $\gamma(t_j)$ và ảnh của chúng qua $F_n$. Nó lấy $c_n$ là ảnh gần $0$ nhất.

Căn bậc hai cần được xử lý cẩn thận. Ánh xạ $\varphi_{c_n}$ đưa biên tới một đường cong đóng đi qua $0$, vì $\varphi_{c_n}(c_n) = 0$. Dọc theo đường cong này, từ $c_n$ đi một vòng về lại $c_n$, acgumen có thể được chọn thay đổi liên tục, và một nửa của nó cho acgumen của căn bậc hai. Điều này xác định $s_n$ trên biên sai khác một dấu. Chương trình giữ dấu mà với nó đường cong ảnh quấn quanh điểm $w_n = \sqrt{-c_n}$, vì $s_n(0)$ phải nằm bên trong ảnh. Sau đó nó áp dụng $\varphi_{w_n}$ và nhân đạo hàm với $(1 + r_n)/(2 w_n)$, một số có môđun bằng @eq:rmt-koebe-step.

```go file=examples/N5/riemannmap/riemannmap.go region=koebe
// Step does one step of the iteration.
func (k *Koebe) Step() {
    n := len(k.ts)
    jc, r := 0, math.Inf(1)
    for j := 0; j < n; j++ {
        if a := cmplx.Abs(k.current(j)); a < r {
            jc, r = j, a
        }
    }
    c := k.current(jc)
    // Square root along the boundary arc from c back to c, with a
    // continuous argument; the point c itself goes to 0.
    s := make([]complex128, n)
    theta := 0.0
    var prev complex128
    for i := 1; i < n; i++ {
        j := (jc + i) % n
        z := moebius(c, k.current(j))
        if i == 1 {
            theta = cmplx.Phase(z)
        } else {
            theta += cmplx.Phase(z / prev)
        }
        prev = z
        s[j] = cmplx.Rect(math.Sqrt(cmplx.Abs(z)), theta/2)
    }
    // Of the two branches keep the one whose image contains sqrt(-c).
    w := cmplx.Sqrt(-c)
    if math.Abs(winding(s, w)) < 0.5 {
        for j := range s {
            s[j] = -s[j]
        }
    }
    for j := 0; j < n; j++ {
        k.hist[j] = append(k.hist[j], moebius(w, s[j]))
    }
    k.cs = append(k.cs, c)
    k.ws = append(k.ws, w)
    k.deriv *= complex(1+r, 0) / (2 * w)
    k.refine()
}
```

Mỗi bước kéo các điểm biên về phía đường tròn đơn vị, nhưng không cùng tốc độ: các điểm gần $c_n$ tách xa nhau. Phương thức `refine` chèn thêm các tham số $t$ mới tại những chỗ hai ảnh kề nhau cách nhau quá xa, và tính ảnh của chúng bằng cách lặp lại mọi bước trước đó. Các cận của @eq:rmt-koebe-bracket được lấy từ `Bounds`, với $r_n$ là môđun nhỏ nhất của một ảnh mẫu.

@fig:rmt-koebe-iteration cho thấy phép lặp trên hình vuông $Q = \{ |\operatorname{Re} z| < \frac12, |\operatorname{Im} z| < \frac12 \}$ với $F_0(z) = z$. Sau $40$ bước, ảnh của biên đã gần đường tròn đơn vị, nhưng điểm gần $0$ nhất của nó vẫn ở khoảng cách $0.88$.

::: figure fig:rmt-koebe-iteration {fig=n5-rmt-koebe-iteration width=1}
Phép lặp Koebe trên hình vuông $Q$ với $F_0(z) = z$. Bên trái là hình vuông và ảnh của biên của nó sau $1$ và $2$ bước; bên phải là các ảnh sau $5$, $20$ và $40$ bước. Khoảng cách $r_n$ từ $0$ tới đường cong là $0.5$, $0.510$, $0.533$, $0.645$, $0.802$ và $0.878$ với $n = 0, 1, 2, 5, 20, 40$.
:::

## Hình vuông

Với hình vuông $Q$, ánh xạ Riemann với điểm gốc $0$ được biết dưới dạng tường minh. Theo dạng trên đĩa của công thức Schwarz-Christoffel (@exr:conf-lemniscate), ánh xạ ngược của nó là
$$ G(z) = A \int_0^z \frac{dt}{\sqrt{1 + t^4}}, \qquad A = \frac{1}{\sqrt{2} K}, \qquad K = \int_0^1 \frac{dt}{\sqrt{1 - t^4}} = \frac{\Gamma(\frac14)^2}{4 \sqrt{2 \pi}}. $$ {#eq:rmt-square}
Trên cung $t = e^{i\theta}$, $|\theta| < \frac{\pi}{4}$, ta có $1 + t^4 = 2 \cos(2\theta) \, e^{2i\theta}$, nên $dG = \frac{A i \, d\theta}{\sqrt{2 \cos 2\theta}}$. Vậy $G$ ánh xạ cung này lên một đoạn thẳng đứng, và nhờ tính đối xứng $G(iz) = i G(z)$, lên biên của một hình vuông. @fig:rmt-square cho thấy $G$ biến đổi một lưới tọa độ cực như thế nào. Đạo hàm của ánh xạ Riemann tại $0$ là $f'(0) = 1/G'(0) = \sqrt{2} K = 1.854075$.

::: figure fig:rmt-square {fig=n5-rmt-square width=1}
Ánh xạ Riemann của hình vuông $Q$, tính từ @eq:rmt-square. Bên trái là các đường tròn $|z| = 0.25, 0.5, 0.75, 0.9$ và mười sáu bán kính trong đĩa; bên phải là ảnh của chúng qua $G$. Các bán kính hướng về $e^{i\pi/4} i^k$ đi tới các đường chéo và kết thúc tại các góc.
:::

Bảng dưới đây so sánh phép lặp rời rạc với giá trị này. Nó bắt đầu với $400$ điểm mẫu và làm mịn cho tới khi các ảnh kề nhau cách nhau không quá $0.02$.

| số bước | số điểm mẫu | $r_n$ | cận dưới | cận trên |
| --- | --- | --- | --- | --- |
| $50$ | $686$ | $0.892$ | $1.6995$ | $1.9052$ |
| $100$ | $766$ | $0.943$ | $1.7695$ | $1.8775$ |
| $200$ | $786$ | $0.969$ | $1.8094$ | $1.8666$ |
| $400$ | $788$ | $0.984$ | $1.8312$ | $1.8602$ |

Giá trị $1 - r_n$ giảm một nửa khi số bước tăng gấp đôi, phù hợp với tốc độ $1/n$. Các cận chỉ được bảo đảm sai khác sai số lấy mẫu. Chương trình đo $r_n$ tại các điểm mẫu, và giá trị này lớn hơn khoảng cách thực một chút. Sau $800$ bước, sai số này lộ ra: cận trên $1.8536$ rơi xuống dưới giá trị thực $1.8541$. Với đĩa bán kính $\frac12$ và với đĩa bán kính $\frac12$ tâm $0.2$, các kiểm thử trong `riemannmap_test.go` cho thấy cùng một dáng điệu.

Có những phương pháp nhanh hơn. Với đa giác, các phương pháp Schwarz-Christoffel số giải tìm các tiền đỉnh rồi tính @eq:rmt-square hoặc các công thức tương tự với độ chính xác cao. Một phương pháp hình học dùng các cách xếp đường tròn. Thurston đề xuất xấp xỉ ánh xạ Riemann bằng một ánh xạ giữa hai mẫu gồm các đường tròn tiếp xúc nhau. Rodin và Sullivan đã chứng minh rằng các ánh xạ này hội tụ tới ánh xạ Riemann khi các đường tròn nhỏ dần [@rodinsullivan1987].

::: check chk:rmt-computing
Trong @alg:rmt-koebe, một bước có $r_n = 0.64$. Trong bước này $|F_n'(a)|$ tăng lên theo thừa số nào?
:::
