---
title: "Một mặt có diện tích nhỏ nhất"
source: content/G16-symplectic-geometry/09-holomorphic-curves/01-jhol-opening.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Cho $S$ là mặt $w = z^2$ trên đĩa $|z| \le 1$. Ta viết nó dưới dạng ảnh của $u(z) = (z, z^2)$. Mục này tính diện tích của nó theo ba cách. Cách thứ nhất dùng mêtric, cách thứ hai không dùng, và cách thứ ba chỉ nhìn vào biên.

## Ba phép tính

**Thứ nhất.** Cho $z = s + it$. Các đạo hàm riêng của $u$ là $u_s = (1, 2z)$ và $u_t = (i, 2iz)$, nên $u_t = iu_s$. Các vectơ $v$ và $iv$ trực giao và có cùng độ dài. Vậy một hình vuông nhỏ của đĩa được biến thành một hình vuông nhỏ, có diện tích lớn hơn theo thừa số $|u_s|^2 = 1 + 4|z|^2$. Do đó
$$ \operatorname{area}(S) = \int_{|z| < 1} (1 + 4|z|^2) \, ds \, dt = \pi + 2\pi = 3\pi . $$ {#eq:jhol-parabola-area}

**Thứ hai.** Lấy tích phân dạng $\omega_0 = dq_1 \wedge dp_1 + dq_2 \wedge dp_2$ trên $S$. Số hạng thứ nhất cho diện tích của hình chiếu của $S$ trên mặt phẳng của $z$, bằng $\pi$. Số hạng thứ hai cho diện tích của hình chiếu trên mặt phẳng của $w$. Hình chiếu này là đĩa đơn vị, và $z \mapsto z^2$ phủ nó hai lần, nên số hạng này là $2\pi$. Tổng lại là $3\pi$, và không độ dài nào đã được đo.

Đây không phải là ngẫu nhiên. Ta có $\omega_0(u_s, u_t) = \omega_0(u_s, iu_s) = |u_s|^2$, và đây là thừa số của phép tính thứ nhất.

**Thứ ba.** Dạng $\omega_0$ là đạo hàm của $\alpha = \frac12\sum_k (q_k \, dp_k - p_k \, dq_k)$. Theo định lý Stokes, tích phân bằng tích phân của $\alpha$ trên đường cong biên $\theta \mapsto (e^{i\theta}, e^{2i\theta})$. Trên một đường tròn $re^{ik\theta}$, dạng $\frac12(q \, dp - p \, dq)$ là $\frac12kr^2 \, d\theta$. Vậy tích phân là $\int_0^{2\pi} \frac12(1 + 2) \, d\theta = 3\pi$.

Phép tính thứ ba nói nhiều hơn hai phép tính đầu. Đường cong biên xác định $\int \omega_0$, nên *mỗi* mặt compact định hướng có đường cong biên này đều có $\int \omega_0 = 3\pi$. Với $S$, số này là diện tích. Ta chứng minh trong @sec:jhol-minimal rằng với một mặt tùy ý, nó nhiều nhất bằng diện tích. Điều này cho khẳng định đã hứa ở phần mở đầu: mỗi mặt compact định hướng khác có cùng biên đều có diện tích ít nhất là $3\pi$.

Các phép tính này cũng dùng được cho đồ thị của $z^k$ trên đĩa đơn vị, với mỗi số nguyên $k \ge 1$. Diện tích là
$$ \int_{|z| < 1} (1 + k^2|z|^{2k - 2}) \, ds \, dt = (1 + k)\pi . $$ {#eq:jhol-graph-area}

Chương trình dưới đây lấy tích phân của $|u'|^2$ trên một hình vành khăn $a < |z| < b$. Phép kiểm tra của nó tìm được $(1 + k)\pi$ với $k \le 6$, với sai số đến $10^{-6}$. Hàm `norm2` là tổng các bình phương $|u_j'|^2$, và `circle` lấy tích phân trên một đường tròn.

```go file=examples/G16/curves/curves.go region=curve
// Curve is a map u from the complex plane to C^n. It returns u(z) and the derivative u'(z).
type Curve func(z complex128) (u, du []complex128)

// Area is the integral of u*omega_0 over the ring a < |z| < b. The density of a holomorphic curve is |u'|^2.
func Area(u Curve, a, b float64) float64 {
    density := func(z complex128) float64 {
        _, du := u(z)
        return norm2(du)
    }
    return simpson(a, b, steps, func(r float64) float64 { return r * circle(r, density) })
}
```

## Những gì đã được dùng

Một màng xà phòng cũng có diện tích nhỏ nhất, nhưng chỉ trong số các mặt ở gần nó. Một mặt khác có cùng biên, ở xa màng, có thể có diện tích nhỏ hơn. Với $S$, không mặt compact định hướng nào tốt hơn, dù ở gần hay ở xa. Tính chất nào của $z^2$ gây ra điều này?

Ta không dùng việc $z^2$ là một đa thức, và thậm chí không dùng việc $z$ và $w$ là các tọa độ phức. Ta đã dùng việc mỗi mặt phẳng tiếp xúc của $S$ cùng với một vectơ $v$ cũng chứa vectơ $iv$, và việc $\omega_0(v, iv) = |v|^2$. Hai sự kiện này chỉ nói về từng điểm một. Vậy chúng có nghĩa trên một đa tạp $M$ với một dạng symplectic $\omega$ nếu mỗi không gian tiếp xúc có một ánh xạ tuyến tính $J$ với $J^2 = -1$ và nếu $\omega(v, Jv)$ là bình phương của một độ dài. Ta cần một $J$ như vậy trong mỗi không gian tiếp xúc, và nó phải phụ thuộc trơn vào điểm. Ta không cần tọa độ phức trên $M$.

Cái giá phải trả là phương trình $u_t = Ju_s$ không còn tuyến tính, vì $J$ phụ thuộc vào điểm $u(s, t)$. Nói chung các chuỗi lũy thừa không giải được nó. Điều còn lại là mối liên hệ giữa diện tích và dạng symplectic, và nó đủ mạnh cho các kết quả của chương này.

::: check chk:jhol-opening
1. Tìm diện tích của đồ thị của $z^k$ trên đĩa $|z| < R$.
2. Cho $S'$ là đồ thị của $\bar z^2$ trên đĩa đơn vị, với hướng của đĩa. Tìm diện tích của nó và $\int_{S'} \omega_0$. Vì sao hai số này khác nhau?
3. @eq:jhol-parabola-area có cho diện tích của phần của mặt $w = z^2$ nằm trong hình cầu đơn vị của $\mathbb{C}^2$ không?
:::
