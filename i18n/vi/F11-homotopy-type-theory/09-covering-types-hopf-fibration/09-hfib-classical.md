---
title: "Ánh xạ cổ điển"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/09-hfib-classical.md
source_hash: "fdad09fe"
translator: agent
reviewed_by: ""
---

Các kiểu trong chương này mang những tên gọi từ tôpô. Mục này cho thấy các không gian đứng sau những tên gọi đó: ánh xạ Hopf từ mặt cầu $3$ chiều tới mặt cầu $2$ chiều, các thớ của nó, và cách chúng móc vào nhau. Không định lý nào của tập này nói về các mặt cầu tôpô, và không chứng minh nào trong đó dựa trên các sự kiện về không gian. Tôpô ở đây giải thích các tên gọi và các hình vẽ, và cho các kết quả để so sánh.

## Ánh xạ và các thớ của nó

Đặt $S^3 := \{(z, w) \in \mathbb{C}^2 : |z|^2 + |w|^2 = 1\}$ và $S^2 := \{(c, t) \in \mathbb{C} \times \mathbb{R} : |c|^2 + t^2 = 1\}$. Đặt
$$ h(z, w) := \bigl(2 z \bar w, \ |z|^2 - |w|^2\bigr) . $$
Với mọi $z, w \in \mathbb{C}$, đẳng thức
$$ |2 z \bar w|^2 + \bigl(|z|^2 - |w|^2\bigr)^2 = \bigl(|z|^2 + |w|^2\bigr)^2 $$ {#eq:hfib-hopf-identity}
đúng, vì cả hai vế khai triển thành $|z|^4 + 2|z|^2|w|^2 + |w|^4$. Vậy $h$ đưa $S^3$ tới $S^2$. Ánh xạ liên tục $h : S^3 \to S^2$ này chính là ánh xạ Hopf của G4. Hopf nghiên cứu nó vào năm 1931 [@hopf1931].

Với $|\lambda| = 1$, ta có $h(\lambda z, \lambda w) = h(z, w)$, vì $\lambda \bar\lambda = 1$. Ngược lại, cho $h(z, w) = h(z', w')$ trên $S^3$. Các thành phần thứ hai cùng với $|z|^2 + |w|^2 = 1$ cho $|z| = |z'|$ và $|w| = |w'|$. Nếu $z \ne 0$, đặt $\lambda := z'/z$, nên $|\lambda| = 1$. Từ $z \bar w = z' \bar w'$ ta được $\bar w' = \bar w / \lambda = \bar\lambda \bar w$, nên $w' = \lambda w$. Nếu $z = 0$ thì $z' = 0$, $|w| = |w'| = 1$, và ta lấy được $\lambda := w'/w$. Vậy mỗi thớ $h^{-1}(c, t)$ là một đường tròn $\{(\lambda z, \lambda w) : |\lambda| = 1\}$. Theo nghĩa này, $h$ là một họ đường tròn trên $S^2$ với không gian toàn phần $S^3$, đúng dạng của @thm:hfib-hopf. Thớ trên $(0, 1)$ là đường tròn gồm các điểm $(\lambda, 0)$.

## Sự móc nối

Hai đường cong kín rời nhau trong $\mathbb{R}^3$ có một số móc nối: số lần một đường cong quấn quanh đường cong kia, có tính dấu. Một công thức cho số này là tích phân kép của Gauss trên hai đường cong. Đây là số móc nối của G9, phát biểu bằng lời. Để nhìn thấy các thớ của $h$ trong $\mathbb{R}^3$, ta bỏ điểm $(0, i)$ khỏi $S^3$ và dùng phép chiếu nổi
$$ (z, w) \mapsto \frac{(\operatorname{Re} z, \ \operatorname{Im} z, \ \operatorname{Re} w)}{1 - \operatorname{Im} w} . $$
Thớ trên $(0, 1)$ trở thành đường tròn đơn vị trong mặt phẳng của hai tọa độ đầu. Thớ trên $(1, 0)$ trở thành một đường tròn đi qua mặt phẳng đó một lần ở bên trong và một lần ở bên ngoài đường tròn đơn vị. Hai đường tròn móc vào nhau một lần, như trong @fig:hfib-linking. Hai thớ bất kỳ của $h$ không đi qua điểm đã bỏ đều móc vào nhau một lần theo nghĩa này, và Hopf đã dùng sự móc nối để chỉ ra rằng $h$ không đồng luân với một ánh xạ hằng.

::: figure fig:hfib-linking {fig=f11-hfib-linking width=0.8}
Hai thớ của ánh xạ Hopf qua phép chiếu nổi. Thớ trên $(0, 1)$ là đường tròn đơn vị trong mặt phẳng nằm ngang. Thớ trên $(1, 0)$ là một đường tròn nghiêng, đi qua hình tròn giới hạn bởi đường tròn thứ nhất đúng một lần. Số móc nối của chúng là $1$.
:::

Chương trình dưới đây tính tổng Gauss cho các đa giác có $400$ điểm trên hai thớ nằm trên $(0, 1)$ và $(1, 0)$. Trên máy kiểm thử của chúng tôi, nó cho $1.000049495$. Khi đổi chiều một thớ, nó cho một giá trị gần $-1$, và với cặp thớ còn lại trong bài kiểm thử, nó cho một giá trị cách $1$ không quá $0.001$. Hai thớ nằm gần nhau cần nhiều điểm hơn. Giống như các mô hình hữu hạn khác trong chương này, phép tính này cho thấy một ví dụ và không chứng minh định lý nào, cả của lý thuyết kiểu lẫn của tôpô.

```go file=examples/F11/coverings/coverings.go region=hopf
// Fibre returns m points of the fiber of h over (c, t), the points (e^(is) z, e^(is) w) for s = 2 pi j / m, sent to
// R^3 by the stereographic projection from the point (0, i) of the 3-sphere.
func Fibre(c complex128, t float64, m int) [][3]float64 {
    z, w := FibrePoint(c, t)
    out := make([][3]float64, m)
    for j := range m {
        l := cmplx.Exp(complex(0, 2*math.Pi*float64(j)/float64(m)))
        a, b := l*z, l*w
        d := 1 - imag(b)
        out[j] = [3]float64{real(a) / d, imag(a) / d, real(b) / d}
    }
    return out
}

// Linking returns the double sum of Gauss for two closed polygons p and q in R^3, with the midpoints and the edge
// vectors of the polygons. For the fibers in the test the error falls by a factor of about 4 when the number of
// points doubles.
func Linking(p, q [][3]float64) float64 {
    sum := 0.0
    for i := range p {
        a0, a1 := p[i], p[(i+1)%len(p)]
        for j := range q {
            b0, b1 := q[j], q[(j+1)%len(q)]
            var r, da, db [3]float64
            for k := range 3 {
                r[k] = (a0[k]+a1[k])/2 - (b0[k]+b1[k])/2
                da[k] = a1[k] - a0[k]
                db[k] = b1[k] - b0[k]
            }
            cross := [3]float64{da[1]*db[2] - da[2]*db[1], da[2]*db[0] - da[0]*db[2], da[0]*db[1] - da[1]*db[0]}
            n := math.Sqrt(r[0]*r[0] + r[1]*r[1] + r[2]*r[2])
            sum += (r[0]*cross[0] + r[1]*cross[1] + r[2]*cross[2]) / (n * n * n)
        }
    }
    return sum / (4 * math.Pi)
}
```

## Bất biến Hopf

G5 cho một chứng minh thứ hai rằng $h$ không đồng luân với một ánh xạ hằng. Ở đó ánh xạ được viết là $h(z_1, z_2) = [z_1 : z_2]$, với giá trị trong $\mathbb{C}P^1$, một không gian đồng phôi với $S^2$. Với một ánh xạ $f : S^3 \to S^2$, bất biến Hopf $H(f)$ của @def:cup-hopf-invariant là một số nguyên, xác định sai khác một dấu, đọc được từ tích cup trong đối đồng điều của đối thớ $C_f$. Theo phần 2 của @prop:cw-projective, $\mathbb{C}P^2$ là $\mathbb{C}P^1$ với một ô $4$ chiều được dán dọc theo $h$. Vậy @thm:cup-hopf-map chỉ ra rằng $C_h$ là $\mathbb{C}P^2$ và $H(h) = \pm 1$, do đó $h$ không đồng luân không. Trong tôpô cổ điển, $\pi_3(S^2) \cong \mathbb{Z}$ với lớp của $h$ là một phần tử sinh, và dãy khớp dài của phân thớ $S^1 \to S^3 \to S^2$ cho $\pi_2(S^2) \cong \mathbb{Z}$ [@hatcher2002, Section 4.2]. @cor:hfib-sphere-groups của chúng ta là cùng phép tính đó cho các kiểu.

## Thêm hai phân thớ

Phép dựng trong @sec:hfib-hopf-construction cần một H-không gian. Trong tôpô, mặt cầu $3$ chiều có một cấu trúc như thế, từ phép nhân của các quaternion đơn vị. Buchholtz và Rijke dựng H-không gian này trên kiểu $S^3$ bằng một phép dựng Cayley-Dickson, và được một họ các mặt cầu $3$ chiều trên $S^4$ với không gian toàn phần $S^7$ [@buchholtzrijke2018]. Buchholtz và Rijke cũng định nghĩa các không gian xạ ảnh thực dưới dạng các kiểu, cùng với một họ trên $\mathbb{R}P^n$ gồm các tập hợp có hai phần tử, với không gian toàn phần là $S^n$ [@buchholtzrijke2017]. Ta phát biểu các kết quả này mà không chứng minh chúng trong tập này.

## So sánh các phủ

Sự phân loại cổ điển ở @thm:covr-classification cần một không gian liên thông đường, liên thông đường địa phương và nửa địa phương đơn liên. Khi đó nó ghép các phủ liên thông, sai khác đẳng cấu, với các lớp liên hợp của các nhóm con của $\pi_1(X, x_0)$. @thm:hfib-coverings chỉ cần một kiểu $0$-liên thông có điểm gốc, và nó ghép mọi phủ với các tập hợp có tác động của $\pi_1$. Theo @ex:hfib-transitive, các phủ liên thông là các phủ có tác động bắc cầu, và các nhóm con ổn định của các tác động bắc cầu cho các nhóm con. Các điều kiện địa phương biến mất, vì một kiểu không có tôpô nào ngoài các đường của nó. Mimram và Oleon hình thức hóa tương ứng Galois này trong lý thuyết kiểu [@mimramoleon2026].

## Phần tiếp theo

Bây giờ ta biết $\pi_1(S^1)$ và $\pi_2(S^2)$, và ta đã đưa $\pi_k(S^2)$ về $\pi_k(S^3)$ với $k \ge 3$. Chương 10 chứng minh định lý Freudenthal, định lý liên kết các nhóm của mọi mặt cầu. Nó cho $\pi_n(S^n) \cong \mathbb{Z}$ với mỗi $n \ge 1$, và cùng với @cor:hfib-sphere-groups, nó cho $\pi_3(S^2) \cong \mathbb{Z}$.

::: check chk:hfib-classical

1. Các điểm $(z, w)$ nào của $S^3$ nằm trên $(0, -1)$?
2. Vì sao giá trị $1.000049495$ không phải là một chứng minh rằng hai thớ móc vào nhau một lần?
3. Giả thiết nào của @thm:covr-classification không có giả thiết tương ứng trong @thm:hfib-coverings?
:::
