---
title: "Giống của một đường cong kỳ dị"
source: content/G7-algebraic-varieties/09-blowing-up/06-blw-genus.md
source_hash: "632c91c6"
translator: agent
reviewed_by: ""
---

## Hiệu chỉnh một công thức

Một đường cong phẳng trơn bậc $d$ có giống $(d - 1)(d - 2)/2$ (@thm:cdiv-plane-genus).

::: definition def:blw-genus (Giống hình học) {lean="none: Mathlib has no smooth projective model of a plane curve with its genus, so the geometric genus has no statement there"}
**Giống hình học của đường cong phẳng** bất khả quy là giống của mô hình xạ ảnh trơn của nó.
:::

Mỗi điểm kỳ dị làm giảm giống, và lượng giảm do các điểm vô cùng gần xác định.

::: theorem thm:blw-genus (Giống của một đường cong phẳng kỳ dị) {lean="none: Mathlib has no geometric genus of a plane curve and no infinitely near points, so this genus formula has no statement there"}
Cho $\operatorname{char} k = 0$, và cho $F$ là một đường cong bất khả quy bậc $d$ trong $\mathbb{P}^2$. Giống hình học của nó là
$$ g = \frac{(d - 1)(d - 2)}{2} - \sum_q \frac{m_q(m_q - 1)}{2} , $$ {#eq:blw-genus}
trong đó $q$ chạy qua các điểm kỳ dị của $F$ và các điểm vô cùng gần của chúng, và $m_q = m_q(F)$.
:::

Theo @thm:blw-resolution tổng này là $\sum_p\delta(p)$ lấy trên các điểm kỳ dị $p$.

::: proof
Với $d = 1$ đường cong là một đường thẳng và $g = 0$. Cho $d \ge 2$, và gọi $\nu : C' \to V(F)$ là phép giải kỳ dị. Ta chọn tọa độ sao cho không có điểm kỳ dị nào nằm trên đường thẳng $z = 0$. Đặt $f = F(x, y, 1)$. Vì $F$ bất khả quy có bậc ít nhất $2$ và $\operatorname{char} k = 0$, các đạo hàm $f_x$ và $f_y$ khác $0$ trên đường cong. Vậy
$$ \omega = \frac{dx}{f_y} = -\frac{dy}{f_x} $$
là một vi phân hữu tỉ khác không trên $C'$. Ta tính bậc của ước của nó.

*Các điểm trơn.* Chứng minh của @prop:cdiv-plane-differentials chỉ dùng đến việc điểm đang xét là trơn trên $F$. Vậy $\omega$ có cấp $0$ tại các điểm trơn trong mặt phẳng afin. Tại một điểm $P$ có $z = 0$, cấp của nó là $(d - 3)i_P(F, z)$. Theo định lý Bézout các cấp này có tổng $(d - 3)d$.

*Hai quy tắc.* Cho $h$ là một phương trình bất khả quy của đường cong trong một mặt phẳng nào đó với các tọa độ $x, y$, và viết $\omega_h = dx/h_y = -dy/h_x$. Một phép đổi tọa độ afin nhân $\omega_h$ với một hằng số. Thật vậy, nếu $x = \alpha x' + \beta y'$ và $y = \gamma x' + \varepsilon y'$ với định thức $D$ thì
$$ D\,dx' = \varepsilon\,dx - \beta\,dy = (\varepsilon h_y + \beta h_x)\,\omega_h = h_{y'}\,\omega_h . $$
Bây giờ cho gốc tọa độ có bội $m$, và cho $h(x, xy_1) = x^mh_1(x, y_1)$. Đạo hàm theo $y_1$ cho $xh_y = x^m(h_1)_{y_1}$, và do đó
$$ \omega_h = \frac{dx}{h_y} = x^{-(m - 1)}\,\frac{dx}{(h_1)_{y_1}} = x^{-(m - 1)}\,\omega_{h_1} . $$ {#eq:blw-omega}

*Các điểm kỳ dị.* Cho $p$ là một điểm kỳ dị. Ta nổ $p$ rồi nổ các điểm kỳ dị $q$ nằm trên nó, cho đến khi đường cong trơn. Tại mỗi $q$ ta chọn tọa độ sao cho $x_q = 0$ không phải là tiếp tuyến. Tại một điểm $P$ của $C'$ nằm trên $p$, vi phân cuối cùng có cấp $0$. Vậy theo @eq:blw-omega
$$ \operatorname{ord}_P\omega = -\sum_q (m_q - 1)\operatorname{ord}_Px_q , $$
trong đó $q$ chạy qua các điểm đã được nổ của xích nằm dưới $P$. Bây giờ ta lấy tổng trên mọi $P$ nằm trên $p$. Theo phần 4 của @lem:blw-ring, dùng cho $q$ và mọi điểm sau đó, $\sum_P\operatorname{ord}_Px_q$ là số chiều của $\mathcal{O}_q/x_q\mathcal{O}_q$. Số chiều này là $m_q$, vì $x_q = 0$ không phải là tiếp tuyến tại $q$. Vậy các điểm nằm trên $p$ đóng góp $-\sum_q m_q(m_q - 1)$.

*Bậc.* Trong đặc số $0$ ước của $\omega$ là một ước chính tắc (@prop:cdiv-canonical), và bậc của nó là $2g - 2$ (@cor:cdiv-canonical-degree). Do đó
$$ 2g - 2 = d(d - 3) - \sum_q m_q(m_q - 1) , $$
và $d(d - 3) + 2 = (d - 1)(d - 2)$ cho công thức.
:::

Đặc số $0$ được dùng cho các đạo hàm và cho bước cuối. Một đường cong giống $0$ đẳng cấu với $\mathbb{P}^1$ (@prop:cdiv-low-genus). Vậy $F$ hữu tỉ khi và chỉ khi tổng trong @eq:blw-genus là $(d - 1)(d - 2)/2$.

::: example ex:blw-genus (Ba đường cong)
Cho $\operatorname{char} k = 0$. Hai đường cong đầu bất khả quy, vì $x^5$ và $x^5 - 1$ không phải là bình phương trong $k(x)$.

1. Đường cong $y^2z^3 = x^5$. Tại $[0 : 0 : 1]$ phương trình là $y^2 = x^5$, với các bội $2, 2$ rồi $1$. Tại $[0 : 1 : 0]$ phương trình là $z^3 = x^5$. Đây là điểm bội ba của @ex:blw-e8, với các bội $3, 2$ rồi $1$ (@fig:blw-near). Vậy $g = 6 - (1 + 1 + 3 + 1) = 0$. Thật vậy, $t \mapsto [t^2 : t^5 : 1]$ mô tả đường cong này.
2. Đường cong $y^2z^3 = x^5 - z^5$. Đường cong afin $y^2 = x^5 - 1$ là trơn. Tại $[0 : 1 : 0]$ ta có $z^3 = x^5 - z^5$. Tiếp tuyến là $z = 0$, và $z = xz_1$ cho $z_1^3 = x^2 - x^2z_1^5$, một điểm kép với phần thấp nhất $-x^2$. Bước tiếp theo cho một điểm trơn. Vậy $g = 6 - (3 + 1) = 2$.
3. Đường cong $x^2y^2 + y^2z^2 + z^2x^2 = 0$. Xem như một đa thức theo $z$, vế trái là $(x^2 + y^2)z^2 + x^2y^2$. Nó bất khả quy, vì $-(x^2 + y^2)$ không phải là bình phương trong $k(x, y)$. Điểm $[0 : 0 : 1]$ có phần thấp nhất $x^2 + y^2$, nên nó là một điểm nút. Theo tính đối xứng, hai điểm tọa độ kia cũng là điểm nút. Vậy $g \le 3 - 3 = 0$, và không có điểm kỳ dị nào khác.
:::

::: figure fig:blw-near {fig=g7-blw-near width=0.85}
Các điểm kỳ dị của đường cong $y^2z^3 = x^5$ và các điểm vô cùng gần của chúng. Số trong mỗi vòng tròn là bội $m$, và số ở phía trên vòng tròn là $m(m - 1)/2$. Tổng là $6 = (5 - 1)(5 - 2)/2$.
:::

## Cách tính

Ta có thể tính được cây các điểm trong @fig:blw-near bằng một thuật toán. Một nghiệm đơn của $f_m(1, y_1)$ cho một điểm trơn (@prop:blw-strict), nên chỉ các nghiệm bội là quan trọng.

::: algorithm alg:blw-resolve (Bội của các điểm vô cùng gần)
*Đầu vào:* $f \in k[x, y]$ không có nhân tử bội, $f(0, 0) = 0$. *Đầu ra:* bội $m$ của gốc tọa độ, và cùng các dữ liệu đó cho mỗi điểm vô cùng gần có thể kỳ dị.

1. Tìm bội $m$ và phần thấp nhất $f_m$. Nếu $m = 1$ thì dừng.
2. Với mỗi nghiệm bội $c$ của $f_m(1, y_1)$, chia $f(x, x(c + v))$ cho $x^m$, và áp dụng thuật toán cho kết quả, một đa thức theo $x$ và $v$.
3. Nếu $x^2$ chia hết $f_m$, chia $f(x_1y, y)$ cho $y^m$, và áp dụng thuật toán cho kết quả.
:::

```go file=examples/G7/blowup/blowup.go region=resolve
m, low := f.Lowest()
node := &Node{Mult: m}
if m <= 1 {
    return node, nil
}
roots, err := low.MultipleRoots() // directions y = cx
if err != nil {
    return nil, err
}
for _, c := range roots {
    next, err := Resolve(f.Chart(c, m))
    if err != nil {
        return nil, err
    }
    node.Near = append(node.Near, next)
}
if low.VerticalOrder() >= 2 { // the direction x = 0
    next, err := Resolve(f.Swap().Chart(new(big.Rat), m))
    if err != nil {
        return nil, err
    }
    node.Near = append(node.Near, next)
}
return node, nil
```

Quá trình dừng lại theo @thm:blw-resolution. Chương trình làm việc với các số hữu tỉ, và dừng với một thông báo lỗi nếu có một nghiệm bội không hữu tỉ.

::: algorithm alg:blw-genus (Giống của một đường cong phẳng bất khả quy)
*Đầu vào:* một dạng bất khả quy $F$ bậc $d$ trên một trường có đặc số $0$, và danh sách các điểm kỳ dị của nó. *Đầu ra:* giống hình học.

1. Bắt đầu với $g = (d - 1)(d - 2)/2$.
2. Với mỗi điểm kỳ dị, dời nó về gốc tọa độ của một mặt phẳng afin, và áp dụng @alg:blw-resolve.
3. Với mỗi bội $m$ trong kết quả, trừ $m(m - 1)/2$ khỏi $g$.
:::

::: check chk:blw-genus
1. Trong cả ba câu hỏi, cho $\operatorname{char} k = 0$. Một đường bậc bốn bất khả quy có một điểm kiểu $A_3$ và không có điểm kỳ dị nào khác. Giống hình học của nó là bao nhiêu?
2. Vì sao một đường bậc bốn bất khả quy không thể có một điểm bội ba và một điểm kép? Hãy nêu hai lý do.
3. Tìm giống hình học của $y^2z = x^3$ bằng @eq:blw-genus.
:::
