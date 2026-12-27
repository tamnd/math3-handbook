---
title: "Dạng diện tích và dạng thể tích"
source: content/G16-symplectic-geometry/02-darboux-moser/06-darb-volume.md
source_hash: "f3a1d26b"
translator: agent
reviewed_by: ""
---

Moser viết bài báo của ông cho các dạng thể tích. Phương pháp dễ hơn ở đó, vì một đoạn thẳng giữa hai dạng thể tích dương gồm các dạng thể tích dương. Không cần cắt gì thành các mảnh ngắn.

::: theorem thm:darb-moser-volume (Định lý Moser về các dạng thể tích) {lean="none: Mathlib has no integration of forms on manifolds"}
Cho $M$ là một đa tạp đóng liên thông được định hướng có số chiều $m \ge 1$. Cho $\mu_0$ và $\mu_1$ là hai dạng thể tích trên $M$ dương đối với định hướng này. Nếu $\int_M \mu_0 = \int_M \mu_1$, thì có một phép đẳng luân $\psi_t$ của $M$ với $\psi_1^*\mu_1 = \mu_0$.
:::

::: proof
Cho $\mu_t = (1 - t)\mu_0 + t\mu_1$. Trên một cơ sở dương của một không gian tiếp xúc, cả $\mu_0$ và $\mu_1$ đều dương. Vậy $\mu_t$ là một dạng thể tích với $0 \le t \le 1$, và vì $M$ compact, điều đó cũng đúng với $t$ trong một khoảng mở lớn hơn một chút. Một $m$-dạng là đóng, vì không có $(m+1)$-dạng nào trên $M$. Dạng $\mu_1 - \mu_0$ có tích phân $0$, nên $\mu_1 - \mu_0 = d\beta$ với một $(m-1)$-dạng $\beta$ theo @thm:drc-top-cohomology. Cho $X_t$ là trường với $i_{X_t}\mu_t = -\beta$. Vì $M$ compact, dòng của nó là một phép đẳng luân $\psi_t$ (sự kiện 3 của @sec:darb-moser), và $\psi_t^*\mu_t = \mu_0$ theo @lem:darb-moser-equation.
:::

Ở đây phép đẳng luân thỏa mãn phương trình tại mọi thời điểm. Bước nói rằng $\mu_1 - \mu_0$ khớp là chỗ duy nhất mà tổng thể tích tham gia vào. G4 đã phát biểu bước này cùng với một nguồn [@lee2013, Chapter 17]. Với $T^2$, với các mặt cầu và với các mặt đóng định hướng được, ở đó có một chứng minh.

Điều đảo lại cũng đúng: nếu $\psi$ giữ nguyên định hướng và $\psi^*\mu_1 = \mu_0$, thì các tích phân bằng nhau. Vậy một dạng thể tích trên một đa tạp đóng liên thông được định hướng có đúng một bất biến, là tổng thể tích của nó.

::: corollary cor:darb-surfaces (Dạng diện tích trên các mặt) {lean="none: Mathlib has no integration of forms on manifolds"}
Cho $(M, \omega)$ và $(M', \omega')$ là các mặt đóng liên thông với các dạng diện tích, mỗi mặt mang định hướng của dạng của nó. Có một vi phôi symplectic từ $M$ đến $M'$ khi và chỉ khi có một vi phôi từ $M$ đến $M'$ giữ nguyên định hướng và $\int_M \omega = \int_{M'} \omega'$.
:::

::: proof
Một vi phôi symplectic giữ nguyên các định hướng và các diện tích (@thm:stk-integral-well-defined). Với chiều đảo lại, cho $f \colon M \to M'$ là một vi phôi giữ nguyên định hướng. Khi đó $\omega$ và $f^*\omega'$ là hai dạng diện tích dương trên $M$ có cùng tích phân. Theo @thm:darb-moser-volume có một vi phôi $\psi$ của $M$ với $\psi^*(f^*\omega') = \omega$. Vậy $f \circ \psi$ là một vi phôi symplectic.
:::

Phân loại các mặt làm bức tranh trở nên trọn vẹn. Mỗi mặt đóng liên thông định hướng được vi phôi với mặt cầu có $g$ quai với một $g \ge 0$, và nó có một vi phôi đảo ngược định hướng. Cả hai sự kiện được phát biểu ở đây, xem [@hirsch1976, Chapter 9]. Vậy một mặt đóng liên thông với một dạng diện tích được mô tả, sai khác một vi phôi symplectic, bởi hai số, là giống $g$ và tổng diện tích $A > 0$. Danh sách này là phân loại của mọi đa tạp symplectic đóng liên thông có số chiều $2$.

::: example ex:darb-ellipsoid (Một ellipsoid và một mặt cầu)
Cho $c > 0$, và cho $M$ là ellipsoid $x^2 + y^2 + z^2/c^2 = 1$ với dạng diện tích mà $\mathbb{R}^3$ cho. Ánh xạ $(x, y, z) \mapsto (x, y, cz)$ là một vi phôi từ $S^2$ đến $M$, và nó giữ nguyên định hướng của pháp tuyến ngoài. Vậy có một vi phôi symplectic từ $M$ đến mặt cầu tròn có cùng tổng diện tích. Điều này sai với các mêtric: một ánh xạ giữ nguyên khoảng cách không thể đưa ellipsoid đến một mặt cầu, trừ khi $c = 1$. Với ellipsoid, ánh xạ này là tường minh. Cho $S(z)$ là diện tích của phần của $M$ ở dưới độ cao $z$. Khi đó gửi điểm có kinh độ $\theta$ và độ cao $z$ tới điểm của mặt cầu bán kính $R$ có cùng kinh độ và có độ cao $S(z)/(2\pi R) - R$.
:::

Với $n \ge 2$, tổng thể tích không phải là bất biến duy nhất của một dạng symplectic. @ex:darb-s2xs2 có các dạng với cùng thể tích $ab$ và các cặp $a, b$ khác nhau. Ngay trên $\mathbb{R}^{2n}$, các ánh xạ tuyến tính của @sec:slin-opening cho thấy giữ nguyên thể tích là yếu hơn nhiều so với giữ nguyên dạng.

Có một phiên bản cho một miền có biên. Nó đòi hỏi một ánh xạ của một hình vuông có định thức Jacobi cho trước và không dời biên. Khi đó phần việc nằm ở cách chọn nguyên hàm, vốn phải bằng không ở gần biên. @exr:darb-square dựng nó bằng tay, và @exr:darb-boundary cho thấy lớp của hiệu phải được lấy với giá compact.

Máy tính có thể đi theo dòng. Hàm dưới đây thực hiện các bước của phương pháp Runge-Kutta cổ điển với một mật độ $f$ trên hình vuông đơn vị. Đường là $\mu_t = (f + t(1 - f))\,dx \wedge dy$, và $\beta = a\,dy - b\,dx$ là một nguyên hàm của $(1 - f)\,dx \wedge dy$. Vậy trường là $-(a, b)/(f + t(1 - f))$, và dòng tại thời điểm $1$ có định thức $f$.

```go file=examples/G16/moser/moser.go region=flow
// Map returns the image of (x, y) under Moser's flow at the time 1,
// computed with n steps of the classical Runge-Kutta method.
func Map(f, a, b Func, x, y float64, n int) (float64, float64) {
    field := func(t, x, y float64) (float64, float64) {
        m := f(x, y) + t*(1-f(x, y))
        return -a(x, y) / m, -b(x, y) / m
    }
    h := 1 / float64(n)
    for k := 0; k < n; k++ {
        t := float64(k) * h
        u1, v1 := field(t, x, y)
        u2, v2 := field(t+h/2, x+h/2*u1, y+h/2*v1)
        u3, v3 := field(t+h/2, x+h/2*u2, y+h/2*v2)
        u4, v4 := field(t+h, x+h*u3, y+h*v3)
        x += h / 6 * (u1 + 2*u2 + 2*u3 + u4)
        y += h / 6 * (v1 + 2*v2 + 2*v3 + v4)
    }
    return x, y
}
```

::: check chk:darb-volume
1. Cho một vi phôi từ xuyến $\mathbb{R}^2/\mathbb{Z}^2$ với dạng $dx \wedge dy$ đến xuyến $\mathbb{R}^2/(2\mathbb{Z} \times \frac12\mathbb{Z})$ với dạng $dx \wedge dy$ giữ nguyên các dạng.
2. Có vi phôi symplectic nào từ $(S^2, \sigma)$ đến $(S^2, -\sigma)$ không?
3. Vì sao chứng minh của @thm:darb-moser-volume không dùng được cho hai dạng symplectic trên một $4$-đa tạp đóng có cùng lớp?
:::
