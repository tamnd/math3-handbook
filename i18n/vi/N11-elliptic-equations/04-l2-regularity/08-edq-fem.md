---
title: "Cấp hội tụ của phần tử hữu hạn"
source: content/N11-elliptic-equations/04-l2-regularity/08-edq-fem.md
source_hash: "174580f6"
translator: agent
reviewed_by: ""
---

## Cấp hai theo trung bình bình phương

@thm:ewk-fem chặn sai số của phần tử hữu hạn tuyến tính trong chuẩn năng lượng bởi $C h \lVert D^2 u \rVert$, nếu $u \in H^2(U)$. Bây giờ ta biết khi nào điều đó xảy ra. Bảng trong @ex:ewk-square cho thấy bản thân các giá trị hội tụ nhanh hơn, với cấp $h^2$. Lý do là một lần dùng thứ hai của tính chính quy, cho một phương trình khác.

::: theorem thm:edq-l2-error (Sai số trong một đa giác lồi)
Cho $U \subset \mathbb{R}^2$ là một đa giác lồi với một phép tam giác phân $\mathcal{T}$ có kích thước lưới $h$ và có mọi góc ít nhất là $\theta_0$. Cho $f \in L^2(U)$, cho $u \in H_0^1(U)$ là nghiệm yếu của $-\Delta u = f$, và cho $u_\mathcal{T} \in V_\mathcal{T}$ là xấp xỉ phần tử hữu hạn của nó. Khi đó
$$ \lVert \nabla (u - u_\mathcal{T}) \rVert \le C h \, \lVert f \rVert , \qquad \lVert u - u_\mathcal{T} \rVert \le C^2 h^2 \, \lVert f \rVert , $$ {#eq:edq-l2-error}
trong đó $C$ chỉ phụ thuộc vào $\theta_0$.
:::

::: proof
*Năng lượng.* Theo @thm:edq-convex, $\lVert D^2 u \rVert \le \lVert f \rVert$. Thay điều này vào phần 2 của @thm:ewk-fem.

*Trung bình bình phương.* Đặt $e = u - u_\mathcal{T}$, và cho $z \in H_0^1(U)$ là nghiệm yếu của $-\Delta z = e$. Ta lấy chính $e$ làm hàm thử trong phương trình này:
$$ \lVert e \rVert^2 = \int_U \nabla z \cdot \nabla e \, dx = \int_U \nabla (z - z_\mathcal{T}) \cdot \nabla e \, dx \le \lVert \nabla (z - z_\mathcal{T}) \rVert \, \lVert \nabla e \rVert . $$ {#eq:edq-duality}
Ở đây $z_\mathcal{T} \in V_\mathcal{T}$ là xấp xỉ của $z$, và ta có thể trừ nó đi vì $\nabla e$ trực giao với $\nabla v$ với mọi $v \in V_\mathcal{T}$. Áp dụng phần thứ nhất vào $z$ với vế phải $e$, ta chặn được thừa số thứ nhất bởi $C h \lVert e \rVert$. Thừa số thứ hai không vượt quá $C h \lVert f \rVert$. Chia cho $\lVert e \rVert$.
:::

Mẹo này là **đối ngẫu Aubin-Nitsche**: sai số trở thành vế phải của một bài toán mới, và tính chính quy của nghiệm mới cho thêm một thừa số $h$.

## Trong một miền có góc

Cho $U$ là miền hình chữ L, tức là hình vuông $(-1, 1)^2$ bỏ đi phần tư phía dưới bên phải $[0, 1) \times (-1, 0]$. Góc trong của nó ở tại $0$. Ta lấy hàm góc $s$ với $\omega = \frac{3\pi}{2}$ và $\alpha = \frac23$ làm nghiệm chính xác: nó điều hòa trong $U$, và ta cho trước chính các giá trị của nó trên $\partial U$. Vậy ta tính được mọi sai số.

*Một cận dưới.* Cho $T$ là một tam giác của lưới có một đỉnh ở góc, với đường kính $h$. Một hàm tuyến tính không thể bám theo $s$ trên $T$. Bằng phép co giãn $x = hy$, giá trị nhỏ nhất của $\int_T |\nabla (s - l)|^2 \, dx$ theo mọi hàm tuyến tính $l$ là $c h^{2\alpha}$. Thừa số $c > 0$ chỉ phụ thuộc vào hình dạng và vị trí của tam giác $\frac1h T$. Vậy sai số năng lượng có cấp ít nhất là $h^\alpha$, dù phương pháp làm gì trong phần còn lại của miền.

*Một cận trên.* Trên một tam giác cỡ $h$ ở khoảng cách $r \ge h$ tới góc, gradient của sai số nội suy không vượt quá $C h |D^2 s|$, tức là $C h r^{\alpha - 2}$. Tổng các bình phương không vượt quá
$$ C h^2 \int_h^2 r^{2\alpha - 4} \, r \, dr \le C h^2 \, h^{2\alpha - 2} = C h^{2\alpha} . $$ {#eq:edq-mesh-sum}
Các tam giác ở góc cũng đóng góp không quá $C h^{2\alpha}$, do phép co giãn. Vậy cấp trong chuẩn năng lượng là $h^{2/3}$. Bây giờ cả hai thừa số trong @eq:edq-duality đều có cấp này, vì trong $z$ có cùng hàm góc đó. Sai số $e$ không bằng đúng $0$ trên các cạnh ngoài, nhưng $s$ trơn ở đó, và điều này chỉ thêm một số hạng cấp $h^2$. Điều này giải thích cấp $h^{4/3}$ trong $L^2$ mà chương trình cho thấy.

## Các tam giác nhỏ hơn ở góc

Tích phân trong @eq:edq-mesh-sum chỉ ra cách khắc phục: ở gần góc ta cần các tam giác nhỏ hơn. Xuất phát từ một lưới đều, ta dịch chuyển các đỉnh của nó về phía góc. Một đỉnh ở khoảng cách $d$ theo chuẩn cực đại chuyển tới khoảng cách $d^g$ trên cùng tia đó, với một số $g > 1$. Khi đó cỡ của các tam giác ở khoảng cách $r = d^g$ vào khoảng $g h d^{g-1} = g h r^{1 - 1/g}$. Với cỡ này thay cho $h$, tổng các bình phương không vượt quá
$$ C h^2 \int_0^2 r^{2 - 2/g} \, r^{2\alpha - 4} \, r \, dr , $$ {#eq:edq-graded}
và lượng này hữu hạn khi và chỉ khi $\alpha > \frac1g$. Vậy $g > \frac32$ là đủ cho miền hình chữ L, và $g = 2$ là một lựa chọn tốt (@fig:edq-lshape). Số tam giác không thay đổi, và với $g$ cố định, các góc không tiến gần tới $0$. Trong các lưới của chúng tôi với $g = 2$, góc nhỏ nhất vào khoảng $15$ độ.

::: figure fig:edq-lshape {fig=n11-edq-lshape width=0.95}
Hai lưới của miền hình chữ L có cùng số tam giác. (a) Lưới đều với $h = \frac18$ trên các cạnh. (b) Lưới phân cấp với $g = 2$. Tại góc, các cạnh có độ dài $\frac1{64}$, và ở biên ngoài chúng dài gần gấp đôi so với trước.
:::

::: algorithm alg:edq-lshape (Phần tử hữu hạn trên một lưới phân cấp)
Đầu vào: một phép tam giác phân đều của miền hình chữ L, một số $g \ge 1$, và các giá trị biên $s$. Đầu ra: các giá trị tại các đỉnh của nghiệm phần tử hữu hạn của $\Delta u = 0$. Dịch chuyển các đỉnh bằng `Graded`. Bắt đầu với các giá trị của $s$ tại mọi đỉnh, và sửa chúng ở bên trong bằng phương pháp gradient liên hợp, như trong @alg:ewk-fem.
:::

```go file=examples/N11/regularity/regularity.go region=graded
// Graded moves the vertices of a mesh toward the corner 0: a vertex at the
// distance d in the maximum norm moves on its ray to the distance d^g.
func Graded(m fem.Mesh, g float64) fem.Mesh {
    p := make([][2]float64, len(m.P))
    for i, q := range m.P {
        if d := math.Max(math.Abs(q[0]), math.Abs(q[1])); d > 0 {
            s := math.Pow(d, g-1)
            p[i] = [2]float64{q[0] * s, q[1] * s}
        }
    }
    m.P = p
    return m
}
```

::: example ex:edq-rates (Bốn cấp)
Chương trình tính các sai số cho các lưới có $m$ khoảng trên một cạnh độ dài $1$. Các tích phân được tính bằng một công thức cầu phương, nên chữ số cuối có thể sai $1$ hoặc $2$ đơn vị. Các cấp là lôgarit cơ số $2$ của thương hai sai số.

| $m$ | đều, $L^2$ | cấp | năng lượng | cấp | phân cấp, $L^2$ | cấp | năng lượng | cấp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $8$ | $0.00664$ | | $0.1238$ | | $0.00292$ | | $0.0772$ | |
| $16$ | $0.00272$ | $1.29$ | $0.0790$ | $0.65$ | $0.00077$ | $1.92$ | $0.0401$ | $0.95$ |
| $32$ | $0.00110$ | $1.30$ | $0.0502$ | $0.65$ | $0.00020$ | $1.95$ | $0.0205$ | $0.97$ |
| $64$ | $0.00045$ | $1.31$ | $0.0318$ | $0.66$ | $0.00005$ | $1.97$ | $0.0104$ | $0.98$ |

Trên các lưới đều, các cấp tiến tới $\frac43$ và $\frac23$. Trên các lưới phân cấp, chúng tiến tới $2$ và $1$, như trong hình vuông (@fig:edq-rates). Với $m = 64$, lưới phân cấp có sai số trong $L^2$ nhỏ hơn chín lần, với cùng khối lượng tính toán. Để có cùng sai số năng lượng với các lưới đều, $m$ phải lớn gấp khoảng năm lần, vì $5^{2/3} \approx 3$.
:::

::: figure fig:edq-rates {fig=n11-edq-rates width=0.95}
Các sai số theo $h = \frac1m$ trên thang lôgarit. (a) Trong $L^2$, (b) trong chuẩn năng lượng. Các chấm: hình vuông đơn vị với $u = \sin \pi x_1 \sin \pi x_2$. Các vòng tròn: miền hình chữ L với lưới đều. Các ô vuông: miền hình chữ L với lưới phân cấp. Các đường nét đứt có độ dốc $2$ và $\frac43$ trong (a), $1$ và $\frac23$ trong (b).
:::

::: pitfall pit:edq-smooth-data (Dữ liệu trơn và một phương pháp chậm)
Các đa thức bậc cao hơn trên các tam giác không giúp được gì. Trên các lưới đều, chúng cũng có cấp $h^{2/3}$ trong chuẩn năng lượng, vì một đa thức cũng không thể bám theo $r^{2/3}$.
:::

::: check chk:edq-fem
1. Bạn dự đoán các cấp nào với một lưới đều trong một miền có khe, và $g$ nào khôi phục được chúng?
2. Trong chứng minh của @thm:edq-l2-error, tính lồi được dùng hai lần. Ở đâu?
3. Cho vế phải chỉ thuộc $H^{-1}(U)$. Lập luận đối ngẫu vẫn còn cho điều gì về $\lVert u - u_\mathcal{T} \rVert$?
:::
