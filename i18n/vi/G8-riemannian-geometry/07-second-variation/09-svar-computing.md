---
title: "Tính chỉ số và các điểm cắt"
source: content/../../../../../private/tmp/m3w-g3a-e7f2/g8c5/i18n/vi/G8-riemannian-geometry/07-second-variation/09-svar-computing.md
source_hash: "84c4af3d"
translator: agent
reviewed_by: ""
---

## Ma trận của dạng chỉ số

Ta thu hẹp $I$ về các trường tuyến tính trên những đoạn ngắn, và đếm các hướng âm của nó ở đó.

::: algorithm alg:svar-index (Chỉ số của một đường trắc địa)
Đầu vào: hàm ma trận $r(t)$ của $R_\gamma$ trong một khung trực chuẩn song song, một độ dài $L$, và số đoạn $N$.

1. Đặt $h = L/N$. Các trường được xét là các trường liên tục, tuyến tính trên mỗi đoạn $[ih, (i+1)h]$ và bằng $0$ tại $0$ và $L$. Chúng có $(N - 1)(n - 1)$ tọa độ, là các giá trị tại các nút bên trong.
2. Tính ma trận của $I$ trong các tọa độ này. Số hạng $\langle V', W' \rangle$ là hằng trên mỗi đoạn. Lấy tích phân $\langle rV, W \rangle$ bằng công thức Gauss với $3$ điểm.
3. Khử phần dưới đường chéo. Trả về số các phần tử trụ âm. Theo định luật quán tính Sylvester, đó là số các giá trị riêng âm. Nếu một phần tử trụ gần bằng $0$, hãy báo điều đó.
:::

```go file=examples/G8/variation/variation.go region=index

// Index returns the number of negative eigenvalues of the matrix of I on the normal fields that vanish at 0 and at
// length and are linear on each of n equal pieces, in a parallel orthonormal frame. There r(t) is the matrix of R_c.
// The integrals over a piece use the 3 points of Gauss. If a pivot is almost 0, the second value is false.
func Index(r func(t float64) [][]float64, length float64, n int) (int, bool) {
    h, m := length/float64(n), len(r(0))
    a := make([][]float64, (n-1)*m)
    for i := range a {
        a[i] = make([]float64, len(a))
    }
    add := func(p, q, b, c int, v float64) { // the nodes 0 and n carry no field
        if p > 0 && q > 0 && p < n && q < n {
            a[(p-1)*m+b][(q-1)*m+c] += v
        }
    }
    for i := range n {
        for b := range m {
            add(i, i, b, b, 1/h)
            add(i+1, i+1, b, b, 1/h)
            add(i, i+1, b, b, -1/h)
            add(i+1, i, b, b, -1/h)
        }
        for g, x := range []float64{0.5 - math.Sqrt(0.15), 0.5, 0.5 + math.Sqrt(0.15)} {
            w, R, f := h*[]float64{5, 8, 5}[g]/18, r((float64(i)+x)*h), []float64{1 - x, x}
            for k := range 4 {
                for b := range m {
                    for c := range m {
                        add(i+k/2, i+k%2, b, c, -w*f[k/2]*f[k%2]*R[b][c])
                    }
                }
            }
        }
    }
    return negative(a, 2*m, 1e-9/h)
}
```

*Con số này chứng minh điều gì.* Các trường tuyến tính trên từng đoạn là một không gian con của $\mathcal{V}$. Vậy nếu các tích phân chính xác, thì số các giá trị riêng âm là một cận dưới của chỉ số, với mỗi $N$. Nếu $r$ là hằng, công thức Gauss chính xác, và chỉ còn sai số làm tròn. Nói chung các tích phân có một sai số, và con số này là một dấu hiệu ủng hộ. Cận này có thể quá nhỏ.

Trên $S^3$ với $N = 200$, chương trình tìm được $0$, $2$, $4$ và $6$ với các độ dài $3$, $4$, $7$ và $10$, như trong @ex:svar-sphere-index. Giá trị riêng âm đầu tiên xuất hiện tại độ dài $\pi + 3.23 \cdot 10^{-5}$. Với $\mathbb{C}P^2$, trong đó $r$ là hằng và bằng $\operatorname{diag}(4, 1, 1)$, nó tìm được $0, 1, 1, 4, 5$ với các độ dài $1.5, 2, 3, 4, 5$ (@exr:svar-cpn-index).

## Điểm cắt từ một hình quạt các đường trắc địa

Theo @def:svar-cut-point, các điểm của $\gamma_\xi$ sau điểm cắt đúng là các điểm có một đường trắc địa ngắn hơn từ $p$. Trên một mặt, ta có thể tìm một đường như vậy. Một *hình quạt* là một bảng các điểm $\exp_p(s \, u(\beta))$ với nhiều hướng $\beta$ và nhiều thời gian $s$, trong đó $u(\beta)$ là vectơ đơn vị có góc $\beta$.

::: algorithm alg:svar-cut (Điểm cắt trên một mặt)
Đầu vào: hàm $F(\beta, s) = \exp_p(s \, u(\beta))$, hình quạt của nó với bước thời gian $h$, và một hướng $\alpha$.

1. Với một thời gian $t = mh$, tìm một đường trắc địa ngắn hơn đến $q = F(\alpha, t)$. Xét mỗi điểm của hình quạt gần $q$ hơn các điểm kề nó, với khoảng cách không quá $2h$. Từ điểm đó, bắt đầu phương pháp Newton cho $F(\beta, s) = q$. Các phương trình tuyến tính của phương pháp được giải bằng bình phương tối thiểu. Chấp nhận một nghiệm với $s < t$ và $\beta$ không gần $\alpha$.
2. Chia đôi theo $m$ để tìm $m$ đầu tiên có một nghiệm như vậy. Nó ở sau điểm cắt một chút.
3. Từ nghiệm này, bắt đầu phương pháp Newton cho $F(\alpha, c) = F(\beta, c)$ với các ẩn $\beta$ và $c$. Trả về $c$ và $\beta$.
:::

Phương thức `Fan.Cut` trong `examples/G8/variation/cut.go` thực hiện các bước này. Kết quả là một dấu hiệu ủng hộ, không phải là một chứng minh. Nếu hình quạt quá thưa, chương trình có thể bỏ sót một đường trắc địa ngắn hơn, và khi đó $c$ quá lớn. Nó chỉ tìm được các điểm cắt có hai đường trắc địa ngắn nhất khác nhau.

Trên xuyến $\mathbb{R}^2/\mathbb{Z}^2$, ta dùng $72$ hướng và $30$ thời gian cho đến $0.75$. Các khoảng cách cắt theo $144$ hướng khớp với $\frac{1}{2 \max(|\xi_1|, |\xi_2|)}$ với sai số không quá $3 \cdot 10^{-16}$.

## Quỹ tích cắt của một điểm trên một ellipsoid

Ta lấy ellipsoid có các bán trục $1$, $1.2$, $1.5$ và điểm $p = (0.7821, 0.5127, 0.6804)$ của @sec:jac-computing. Một hướng được cho bởi góc của nó trong mặt phẳng tiếp xúc: $0$ là nằm ngang và hướng về phía đông, $\frac{\pi}{2}$ hướng lên trên. Hình quạt có $90$ hướng và $60$ thời gian cho đến $4.2$, và các đường trắc địa được tính với các bước có độ dài $0.05$. Với $20$ hướng cách đều nhau, các khoảng cách cắt đi từ $2.93808$ đến $3.62195$ (@fig:svar-cut-ellipsoid). Mỗi khoảng cách này nhỏ hơn khoảng cách đến điểm liên hợp đầu tiên, ít nhất là $0.0128$. Với hướng $1$, chương trình cho $3.1524465$, và khi dùng nửa bước, kết quả thay đổi ít hơn $3 \cdot 10^{-7}$.

::: figure fig:svar-cut-ellipsoid {fig=g8-svar-cut-ellipsoid width=1.0}
(a) Quỹ tích cắt (nét đậm) của $p$, nhìn từ phía đối diện, bên trong quỹ tích liên hợp với bốn điểm lùi của nó. Hình còn cho thấy hai đường trắc địa có cùng độ dài đến một điểm cắt. (b) Khoảng cách cắt và khoảng cách đến điểm liên hợp đầu tiên như các hàm của hướng. Chúng chạm nhau tại các hướng $1.7209$ và $4.8625$.
:::

Các điểm tính được tạo thành một cung. Hai đường trắc địa đến một điểm cắt có các hướng $\alpha$ và $\beta$ với $\alpha + \beta = 3.4419$ theo modulo $2\pi$, nên chúng đối xứng qua đường thẳng có góc $1.7209$. Với $\alpha = 1.7209$ và với hướng ngược lại, hai đường trở thành một, và điểm cắt là điểm liên hợp đầu tiên, tại các khoảng cách $2.92666$ và $3.45612$. Đây là hai đầu mút của cung. Itoh và Kiyohara đã nghiên cứu một ellipsoid có ba trục khác nhau và một điểm không phải là điểm rốn. Họ chứng minh rằng quỹ tích cắt của điểm đó là một cung của đường cong chính đi qua điểm đối diện $-p$ [@itohkiyohara2004]. Điều này phù hợp với @thm:svar-cut-domain: mặt cầu bỏ đi một cung là một đĩa mở.

::: check chk:svar-computing
1. Trên $S^2$, dùng một trường tuyến tính từng khúc với $N = 2$ đoạn trên $[0, L]$. Với $L$ nào thì nó cho thấy chỉ số ít nhất là $1$?
2. Tại sao @alg:svar-cut thất bại trên mặt cầu tròn?
3. Thuật toán chỉ dùng hình quạt để khởi động phương pháp Newton. Điều gì trục trặc nếu hình quạt có $4$ hướng?
:::
