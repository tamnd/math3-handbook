---
title: "Tính ảnh bằng máy, và định lý chính Zariski"
source: content/G13-schemes/05-properties-of-morphisms/09-mph-computing.md
source_hash: "f375d849"
translator: agent
reviewed_by: ""
---

## Một bước của phép khử

Một cấu xạ giữa các lược đồ afin kiểu hữu hạn trên một trường $k$ là một phép chiếu. Cho $X = \operatorname{Spec} k[x_1, \dots, x_n]/I_0$, và cho $f : X \to \mathbb{A}^m_k$ được cho bởi các đa thức $f_1, \dots, f_m$. Cho $I \subseteq k[x, y] = k[x_1, \dots, x_n, y_1, \dots, y_m]$ được sinh bởi $I_0$ và mọi $y_i - f_i$. Khi đó $k[x, y]/I \cong k[x]/I_0$, và $f$ trở thành phép chiếu $\pi : V(I) \to \operatorname{Spec} k[y]$. Vậy ta muốn tìm $\pi(V(I))$ với một iđêan $I$ của $k[x, y]$.

Phép khử tìm được bao đóng của ảnh, và nó để ngỏ câu hỏi những điểm nào của bao đóng nằm trong ảnh. Các hệ số cao nhất của [[groebner-basis|cơ sở Gröbner]] cho biết nhiều hơn. Với một đa thức $g \in k[x, y]$ có chứa một $x_i$ nào đó, gọi $c_g \in k[y]$ là hệ số của đơn thức lớn nhất theo $x$.

::: proposition prop:mph-image-step (Các hệ số cao nhất và ảnh) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $I \ne (1)$ là một iđêan của $k[x, y]$, và cho $G$ là cơ sở Gröbner rút gọn của nó theo thứ tự từ điển với $x_1 > \dots > x_n > y_1 > \dots > y_m$. Cho $G' = G \cap k[y]$, cho $J = (G') \subseteq k[y]$, và cho $h$ là tích của các $c_g$ với $g \in G \setminus G'$. Khi đó
$$ V(J) \cap D(h) \subseteq \pi(V(I)) \subseteq V(J) . $$ {#eq:mph-image-step}
Không $c_g$ nào nằm trong $I$.
:::

::: proof
Theo @thm:grob-elimination, $J = I \cap k[y]$, và $G'$ là một cơ sở Gröbner của $J$. Điều này cho bao hàm thứ hai. Cho $A = k[y]/J$ và $B = k[x, y]/I$. Cho $M$ là tập các đơn thức theo $x$ không chia hết cho $x$-đơn thức lớn nhất của bất kỳ $g \in G \setminus G'$ nào. Không đơn thức lớn nhất nào trong số này là $1$, nên $1 \in M$. Ta chứng tỏ rằng $B_h$ là một $A_h$-môđun tự do với cơ sở $M$. Khi đó $B \otimes_{k[y]} \kappa(P) \ne 0$ với mỗi điểm $P \in V(J) \cap D(h)$, và đây là bao hàm thứ nhất.

*Tập $M$ là một tập sinh.* Trong $B_h$ mỗi $c_g$ là một phần tử khả nghịch. Vậy $g = 0$ viết một bội của $x$-đơn thức lớn nhất của nó thành một tổ hợp của các đơn thức nhỏ hơn. Thứ tự từ điển là một thứ tự tốt, nên quá trình này kết thúc.

*Tập $M$ là độc lập.* Một hệ thức trên $A_h$, nhân với một lũy thừa của $h$, cho $F = \sum_\alpha c_\alpha x^\alpha \in I$ với $c_\alpha \in k[y]$ và $x^\alpha \in M$. Thay mỗi $c_\alpha$ bằng dư của nó trong phép chia cho $G'$. Điều này làm $F$ thay đổi một phần tử của $I$. Nếu $F \ne 0$ thì đơn thức cao nhất của nó là $y^\beta x^\alpha$, trong đó $y^\beta$ là đơn thức cao nhất của $c_\alpha$, và nó chia hết cho đơn thức cao nhất của một $g \in G$ nào đó. Với $g \in G'$, điều này mâu thuẫn với việc $c_\alpha$ là một dư. Với $g \notin G'$, nó mâu thuẫn với $x^\alpha \in M$. Vậy $F = 0$, và mọi $c_\alpha$ cũ đều nằm trong $J$.

*Khẳng định cuối.* Cơ sở là rút gọn, nên không hạng tử nào của $g$ chia hết cho đơn thức cao nhất của một phần tử khác. Vậy $c_g$ là dư của chính nó trong phép chia cho $G'$. Nó khác $0$, nên $c_g \notin J$.
:::

Trên $D(h)$ ta biết câu trả lời. Trên phần còn lại, một $c_g$ triệt tiêu, và ta thêm nó vào iđêan. Đây là phép quy nạp của @thm:mph-chevalley, với các tập tường minh.

::: algorithm alg:mph-image (Ảnh của một ánh xạ afin)
*Đầu vào:* các phần tử sinh của một iđêan $I$ của $k[x, y]$. *Đầu ra:* các tập đóng địa phương với hợp là $\pi(V(I))$.

1. Tính cơ sở Gröbner rút gọn $G$ của $I$. Nếu $G = \{1\}$, không trả về gì.
2. Tìm $G'$ và các $c_g$ như trong @prop:mph-image-step. Đưa ra tập các điểm mà tại đó $G'$ triệt tiêu và không $c_g$ nào triệt tiêu.
3. Với mỗi $c_g$ không phải hằng số, áp dụng thuật toán cho $I + (c_g)$, và đưa ra những gì nó trả về.
:::

*Vì sao thuật toán đúng.* Cho $P \in \pi(V(I))$. Nếu không $c_g$ nào triệt tiêu tại $P$ thì $P$ nằm trong tập của bước 2. Nếu không, nó nằm trong ảnh của $V(I + (c_g))$ với một $g$ nào đó. Thuật toán kết thúc: nếu không, hãy lấy một iđêan tối đại trong số những iđêan mà với chúng thuật toán không kết thúc. Mọi iđêan của bước 3 đều lớn hơn, nên với chúng thuật toán kết thúc, mâu thuẫn.

```go file=examples/G13/images/images.go region=image
// Image returns pieces with the union f(V(fs)), where f is the projection to the coordinates after the first n.
func Image(n int, fs []groebner.Poly) []Piece {
    g := groebner.Order(groebner.Lex).Reduced(fs)
    var p Piece
    for _, f := range g {
        c := leading(n, f)
        switch {
        case constant(f[0].E): // the ideal is (1)
            return nil
        case constant(f[0].E[:n]): // f has no x
            p.Closed = append(p.Closed, f)
        case !constant(c[0].E):
            p.Open = append(p.Open, c)
        }
    }
    out := []Piece{p}
    for _, c := range p.Open {
        out = append(out, Image(n, append(slices.Clone(g), c))...)
    }
    return out
}
```

Với $(x, y) \mapsto (x, xy)$, iđêan là $(u - x, v - xy)$. Cơ sở Gröbner là $\{x - u,\ yu - v\}$ với các hệ số cao nhất $1$ và $u$. Vậy tập thứ nhất là $D(u)$. Lần gọi thứ hai có cơ sở $\{x, u, v\}$, và cho $V(u, v)$. Đây là @eq:mph-opening-image.

Chương trình tính trên $\mathbb{Q}$, và với $\mathbb{F}_p$ ta rút gọn các mảnh modulo $p$. Điều này đúng với mọi $p$ trừ hữu hạn số, vì hữu hạn cơ sở Gröbner ấy rút gọn thành các cơ sở Gröbner modulo hầu hết mọi $p$. Với các số nguyên tố trong @sec:mph-opening và trong @exr:mph-count-images, phép đếm các cặp xác nhận điều đó.

## Đếm bằng máy

Các số $N_d$ của các điểm đóng được suy ra từ số các điểm có giá trị trong các trường hữu hạn.

::: algorithm alg:mph-closed-points (Các điểm đóng theo từng bậc)
*Đầu vào:* các số $|X(\mathbb{F}_{q^i})|$ với $i = 1, \dots, n$. *Đầu ra:* $N_1, \dots, N_n$.

1. Với $i = 1, \dots, n$, lấy $|X(\mathbb{F}_{q^i})|$ trừ đi mọi $d\,N_d$ với $d \mid i$ và $d < i$, rồi chia cho $i$. Kết quả là $N_i$.
:::

Đây là @eq:mph-count, giải theo $N_i$. Với đường thẳng trên $\mathbb{F}_2$, chương trình so sánh kết quả với một danh sách mọi đa thức bất khả quy, và cả hai cho $2, 1, 2, 3, 6$. Với đường tròn trên $\mathbb{F}_7$, nó duyệt qua mọi cặp trên các trường có $7$, $49$ và $343$ phần tử. Nó tìm được $8$, $48$ và $344$ nghiệm, nên $N_1, N_2, N_3 = 8, 20, 112$.

## Các cấu xạ tựa hữu hạn là phần mở của các cấu xạ hữu hạn

Hypebol trên đường thẳng là tựa hữu hạn và không hữu hạn. Nhưng nó là một mảnh mở của một cấu xạ hữu hạn, cấu xạ đồng nhất của đường thẳng. Có phải mọi cấu xạ tựa hữu hạn đều thuộc loại này không? Câu trả lời là một dạng tổng quát của một định lý của Zariski. Nó cần $f$ là *tách*. Chương 6 định nghĩa từ này. Nó loại trừ những lược đồ như đường thẳng có hai gốc tọa độ.

::: theorem thm:mph-zariski (Định lý chính Zariski) {lean="none: Mathlib có định lý chính của Zariski ở một dạng địa phương, nhưng không có sự phân tích thành một phép nhúng mở và một cấu xạ hữu hạn"}
Cho $Y$ là một lược đồ Noether và $f : X \to Y$ là một cấu xạ tựa hữu hạn tách. Khi đó có một phép nhúng mở $j : X \to \overline{X}$ và một cấu xạ hữu hạn $g : \overline{X} \to Y$ với $f = g \circ j$.
:::

Ta không chứng minh **định lý chính Zariski** trong chương này. Đó là [@grothendieck1966, Theorem 8.12.6]. Vậy một cấu xạ tựa hữu hạn tách gần với một cấu xạ hữu hạn như một tập mở gần với toàn bộ không gian. Các ví dụ hữu hạn là @exr:mph-bijective và các phép chuẩn hóa của mục trước.

::: check chk:mph-computing
1. Áp dụng @alg:mph-image bằng tay cho phép bao hàm của hypebol, $I = (xu - 1)$ trong $k[x, u]$.
2. Tập nào được @alg:mph-image tìm ra đầu tiên với $(x, y) \mapsto (x, x^2y)$?
3. Cho $X$ là đường thẳng bỏ đi điểm $1$, với cấu xạ đến đường cong có điểm nút của @ex:mph-cusp-node, với $2 \ne 0$ trong $k$. Chứng tỏ rằng nó là song ánh. Tìm $\overline{X}$ trong @thm:mph-zariski.
4. Dùng @alg:mph-closed-points để tìm $N_4$ cho mặt phẳng trên $\mathbb{F}_2$.
:::
