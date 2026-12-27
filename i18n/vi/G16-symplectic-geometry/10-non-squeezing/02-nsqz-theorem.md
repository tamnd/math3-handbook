---
title: "Định lý và những gì vẫn còn có thể"
source: content/G16-symplectic-geometry/10-non-squeezing/02-nsqz-theorem.md
source_hash: "f0c2fab6"
translator: agent
reviewed_by: ""
---

Mục này phát biểu định lý và các hệ quả đầu tiên của nó. Sau đó mục này chỉ ra hai ánh xạ trông giống như các phản ví dụ, và nói mỗi ánh xạ vi phạm điều gì.

## Phép nhúng symplectic

::: definition def:nsqz-embedding (Phép nhúng symplectic) {lean="none: Mathlib has no symplectic manifolds"}
Cho $U \subseteq \mathbb{R}^{2n}$ là một tập mở và cho $(M, \omega)$ là một đa tạp symplectic có cùng số chiều $2n$. Một **phép nhúng symplectic** của $U$ vào $M$ là một ánh xạ trơn đơn ánh $\varphi \colon U \to M$ với $\varphi^*\omega = \omega_0$.
:::

Ở đây trơn và đơn ánh là đủ. Vì $\varphi^*\omega = \omega_0$, mỗi đạo hàm $d\varphi_x$ là đơn ánh, và do đó là song ánh. Theo @thm:inverse-function, ánh xạ $\varphi$ là ánh xạ mở, và nghịch đảo của nó trên $\varphi(U)$ là trơn. Vậy $\varphi$ là một [[symplectomorphism|vi phôi symplectic]] từ $U$ đến tập mở $\varphi(U)$. Ánh xạ $\varphi$ không nhất thiết mở rộng được lên bao đóng của $U$.

Hình cầu $B^{2n}(r) = \{ |z| < r \}$ và hình trụ $Z(R) = \{ |z_1| < R \}$ là mở, như trong Chương 1.

::: theorem thm:nsqz-gromov (Định lý không nén được của Gromov) {lean="none: Mathlib has no symplectic embeddings, and the proof uses degrees of maps of spheres"}
Cho $n \ge 1$ và $r, R > 0$. Nếu có một phép nhúng symplectic của hình cầu $B^{2n}(r)$ vào hình trụ $Z(R) \subset \mathbb{R}^{2n}$, thì $r \le R$.
:::

::: proof
@sec:nsqz-periodic-orbits suy ra định lý từ sự tồn tại của một quỹ đạo nhanh (@prop:nsqz-periodic-implies). Các mục từ @sec:nsqz-loops đến @sec:nsqz-limit chứng minh rằng quỹ đạo này tồn tại (@thm:nsqz-periodic). @sec:nsqz-curves cho một chứng minh khác, dựa trên một định lý được phát biểu về các mặt cầu chỉnh hình.
:::

Đây là **định lý không nén được**. Cận này là tốt nhất, vì $B^{2n}(R) \subseteq Z(R)$. Với $n = 1$, hình trụ $Z(R)$ là đĩa bán kính $R$, và định lý nói rằng một ánh xạ giữ nguyên diện tích không đặt một đĩa vào trong một đĩa nhỏ hơn. Điều này suy ra từ $\pi r^2 = \operatorname{area}(\varphi(B^2(r))) \le \pi R^2$. Với $n \ge 2$, hình trụ có thể tích vô hạn, và định lý nói lên một điều mà thể tích không thấy được.

## Hình chiếu

*Hình chiếu* của một tập trong $\mathbb{R}^{2n}$ là ảnh của nó qua phép chiếu lên mặt phẳng $(q_1, p_1)$.

::: corollary cor:nsqz-shadow (Hình chiếu của một hình cầu) {lean="none: follows from the non-squeezing theorem, which this library has not stated yet"}
Cho $\varphi \colon B^{2n}(r) \to \mathbb{R}^{2n}$ là một phép nhúng symplectic. Khi đó hình chiếu của $\varphi(B^{2n}(r))$ không nằm trong đĩa nào có diện tích nhỏ hơn $\pi r^2$.
:::

::: proof
Giả sử hình chiếu nằm trong một đĩa có tâm $c$ và bán kính $s < r$. Lấy $s'$ với $s < s' < r$. Phép tịnh tiến theo $-c$ trong mặt phẳng $(q_1, p_1)$ là symplectic. Sau phép tịnh tiến này, hình chiếu nằm trong đĩa mở $|z_1| < s'$. Vậy ta có một phép nhúng symplectic của $B^{2n}(r)$ vào $Z(s')$, và $s' < r$. Điều này mâu thuẫn với @thm:nsqz-gromov.
:::

Vậy tại mỗi thời điểm, đám trạng thái của @sec:nsqz-opening có một hình chiếu không đặt vừa vào một đĩa có bán kính nhỏ hơn $1$. Hệ quả nói về các đĩa chứ không nói về diện tích của hình chiếu. Một con rắn dài có thể có diện tích nhỏ mà vẫn không đặt vừa vào một đĩa nhỏ nào. Thật ra điều này không xảy ra. *Được phát biểu*: diện tích của hình chiếu ít nhất là $\pi r^2$ với mỗi phép nhúng symplectic, và đây là một cách phát biểu lại định lý Gromov [@abbondandolo2013]. Bước đi từ hệ quả đến khẳng định này dùng một phép nhúng của hình chiếu vào mặt phẳng. Phép nhúng này giữ nguyên diện tích và đặt một hình chiếu có diện tích nhỏ vào trong một đĩa nhỏ. Hình chiếu có thể có lỗ, nên phép nhúng này không nhất thiết mở rộng được lên mặt phẳng.

Ta có thể hỏi điều tương tự cho phép chiếu lên không gian $(z_1, \dots, z_k)$ với $1 < k < n$ và cho thể tích $2k$ chiều của nó. Với các ánh xạ symplectic tuyến tính, thể tích của hình chiếu ít nhất bằng thể tích của hình cầu $B^{2k}(r)$. Với các phép nhúng tổng quát, nó có thể nhỏ tùy ý. Cả hai sự kiện nằm trong cùng bài báo đó, và ta không dùng đến chúng.

::: example ex:nsqz-shear (Một hình chiếu dài và mảnh)
Cho $V(q_1, q_2)$ là một hàm trơn trên $\mathbb{R}^2$. Phép trượt
$$ \varphi(q_1, p_1, q_2, p_2) = \Bigl(q_1,\ p_1 + \frac{\partial V}{\partial q_1},\ q_2,\ p_2 + \frac{\partial V}{\partial q_2}\Bigr) $$ {#eq:nsqz-shear}
là dòng của $-V$ tại thời điểm $1$, nên nó là symplectic. Lấy $V = aq_1q_2 + \frac43q_1^3$. Tọa độ $p_1$ mới là $p_1 + aq_2 + 4q_1^2$. Với $q_1$ cố định thỏa mãn $|q_1| < 1$, số $p_1 + aq_2$ chạy trên khoảng gồm mọi $x$ với $x^2 < (1 + a^2)(1 - q_1^2)$. Vậy hình chiếu của $B^4(1)$ là tập
$$ \bigl\{ (q_1, y) : |q_1| < 1,\ |y - 4q_1^2| < \sqrt{(1 + a^2)(1 - q_1^2)} \bigr\} , $$ {#eq:nsqz-shear-shadow}
và diện tích của nó là $\pi\sqrt{1 + a^2}$. Với $a = 0$, hình chiếu là một dải cong đi từ độ cao $-1$ đến hơn $4$, và ở gần $q_1 = .9$ có một đoạn thẳng ngắn hơn $\frac1{10}$ cắt ngang dải từ mép này sang mép kia. Diện tích của nó là $\pi$.

Với mỗi $V$, hình chiếu của hình cầu qua @eq:nsqz-shear có diện tích ít nhất là $\pi$. Các điểm của hình cầu có $q_1$ cố định và $q_2 = 0$ cho một khoảng có độ dài $2\sqrt{1 - q_1^2}$ trong hình chiếu, và tích phân của các độ dài này là $\pi$. Lập luận này không cần định lý nào, nhưng nó dùng dạng đặc biệt của ánh xạ.
:::

Chương trình dưới đây tìm diện tích của một hình chiếu như vậy, theo từng lát, với một hàm $\partial V/\partial q_1$ cho trước. Phép thử so sánh diện tích này với $\pi\sqrt{1 + a^2}$.

```go file=examples/G16/squeezing/squeezing.go region=shadow
// ShadowArea returns the area of the shadow on the (q1, p1) plane of the
// image of the unit ball of R^4 under p1 -> p1 + g(q1, q2).
func ShadowArea(g func(q1, q2 float64) float64, steps int) float64 {
    area, d := 0.0, 2/float64(steps)
    for i := 0; i < steps; i++ {
        q1 := -1 + (float64(i)+0.5)*d
        r := math.Sqrt(1 - q1*q1)
        lo, hi := math.Inf(1), math.Inf(-1)
        for j := 0; j <= steps; j++ {
            a := math.Pi * float64(j) / float64(steps)
            c := g(q1, r*math.Cos(a)) // the slice is an interval
            lo = min(lo, c-r*math.Sin(a))
            hi = max(hi, c+r*math.Sin(a))
        }
        area += (hi - lo) * d
    }
    return area
}
```

::: corollary cor:nsqz-cylinders (Các hình trụ có bán kính khác nhau) {lean="none: follows from the non-squeezing theorem, which this library has not stated yet"}
Nếu $r \ne R$, thì không có vi phôi symplectic nào từ $Z(r)$ đến $Z(R)$.
:::

::: proof
Cho $R < r$; trong trường hợp kia ta lấy ánh xạ nghịch đảo. Hạn chế của một vi phôi symplectic $\varphi \colon Z(r) \to Z(R)$ sẽ là một phép nhúng symplectic của $B^{2n}(r) \subseteq Z(r)$ vào $Z(R)$, trái với @thm:nsqz-gromov.
:::

Với $n \ge 2$, ánh xạ tuyến tính $(z_1, z_2, \dots) \mapsto (cz_1, c^{-1}z_2, \dots)$ với $c = R/r$ biến $Z(r)$ thành $Z(R)$ và giữ nguyên thể tích. Vậy hai hình trụ là như nhau đối với hình học của thể tích, và khác nhau đối với hình học symplectic.

## Hai cách đi vòng qua định lý

::: proposition prop:nsqz-flexible (Các ánh xạ nén được hình cầu) {lean="none: planned for the Lean file of this chapter"}
Cho $n \ge 2$, $r > 0$ và $\varepsilon > 0$.

1. Có một ánh xạ tuyến tính của $\mathbb{R}^{2n}$ có định thức $1$ đưa $B^{2n}(r)$ vào trong $Z(\varepsilon)$.
2. Có một ánh xạ symplectic tuyến tính đưa $B^{2n}(r)$ vào trong hình trụ $\{ q_1^2 + q_2^2 < \varepsilon^2 \}$.
:::

::: proof
Cho $c = \varepsilon/r$. Với phần 1, nhân $q_1$ và $p_1$ với $c$, nhân $q_2$ và $p_2$ với $1/c$, và giữ nguyên các tọa độ khác. Định thức là $c^2c^{-2} = 1$, và $|z_1| < r$ trở thành $|cz_1| < \varepsilon$.

Với phần 2, lấy $(q, p) \mapsto (cq, p/c)$ trong mọi tọa độ. Mỗi số hạng $dq_j \wedge dp_j$ được nhân với $c \cdot c^{-1} = 1$, nên ánh xạ là symplectic. Một điểm của hình cầu có $q_1^2 + q_2^2 < r^2$, và ảnh của nó có $q_1^2 + q_2^2 < c^2r^2 = \varepsilon^2$.
:::

Trong phần 1, ánh xạ không phải là symplectic nếu $c \ne 1$, vì $dq_1 \wedge dp_1$ được nhân với $c^2$. Định lý là một định lý về $\omega_0$ chứ không phải về thể tích. Trong phần 2, ánh xạ là symplectic, nhưng hình trụ là một hình trụ khác. Cả hai hình trụ trong @fig:nsqz-cylinders đều có dạng *đĩa nhân với mặt phẳng*. Trong (a), đĩa nằm trong mặt phẳng $(q_1, p_1)$, trên đó $\omega_0$ là dạng diện tích. Trong (b), nó nằm trong mặt phẳng $(q_1, q_2)$, trên đó $\omega_0$ bằng $0$. Không ánh xạ tuyến tính nào giữ nguyên $\omega_0$ mà đưa một trong hai mặt phẳng này đến mặt phẳng kia.

::: figure fig:nsqz-cylinders {fig=g16-nsqz-cylinders width=0.95}
Hình chiếu của hình cầu $B^4(1)$, màu xanh lam, và của các ảnh của nó qua các ánh xạ symplectic, màu cam. (a) Mặt phẳng $(q_1, p_1)$. Một ánh xạ tuyến tính cho một hình elip có diện tích $\pi$, và không ánh xạ nào cho diện tích nhỏ hơn. (b) Mặt phẳng $(q_1, q_2)$. Ánh xạ $(q, p) \mapsto (cq, p/c)$ với $c = \frac14$ cho một đĩa bán kính $\frac14$.
:::

Với $c = \frac1{10}$, ánh xạ thứ hai là $(q, p) \mapsto (\frac1{10}q, 10p)$. Nó đưa $B^4(1)$ vào trong $\{ q_1^2 + q_2^2 < \frac1{100} \}$. Vậy ta có thể biết rõ cả hai *vị trí* cùng một lúc, nếu ta từ bỏ các động lượng. Ta không thể biết rõ vị trí và động lượng *của cùng một hạt*.

::: pitfall
Điều này nghe giống hệ thức bất định của cơ học lượng tử, nhưng đó không phải là cùng một phát biểu. Định lý nói về một tập các trạng thái cổ điển và về hình chiếu của nó. Nó không có hàm sóng và không có hằng số nào của tự nhiên, và số $\pi r^2$ đến từ đám trạng thái mà ta bắt đầu. Cuốn sách về thông tin lượng tử xét hệ thức bất định.
:::

::: check chk:nsqz-theorem
1. Có một phép nhúng symplectic của $E(3, 7)$ vào $Z(1)$ hay không?
2. Với những $a$ và $b$ nào thì ánh xạ tuyến tính $(q_1, p_1, q_2, p_2) \mapsto (aq_1, bp_1, q_2/a, p_2/b)$ giữ nguyên thể tích, và với những $a$ và $b$ nào thì nó giữ nguyên $\omega_0$?
3. Một hình vuông có cạnh $1.4$, và một hình vuông khác có cạnh $1.9$. @cor:nsqz-shadow loại trừ hình nào trong hai hình đó khỏi vai trò hình chiếu của một ảnh symplectic của $B^4(1)$?
4. Tìm một ánh xạ symplectic tuyến tính đưa $B^4(5)$ vào trong $\{ q_1^2 + p_2^2 < 1 \}$.
:::
