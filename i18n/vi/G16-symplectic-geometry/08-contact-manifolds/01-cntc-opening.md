---
title: "Đỗ xe"
source: content/G16-symplectic-geometry/08-contact-manifolds/01-cntc-opening.md
source_hash: "1f564ca1"
translator: agent
reviewed_by: ""
---

Vị trí của một chiếc giày trượt trên băng có ba tọa độ: điểm $(x, y)$ và góc $\theta$ của lưỡi giày. Vậy không gian các vị trí là $\mathbb{R}^2 \times \mathbb{R}/2\pi\mathbb{Z}$. Chiếc giày có thể lướt dọc theo lưỡi, và nó có thể xoay. Nó không thể trượt ngang. Nó có thể đến được những vị trí nào?

## Các mặt phẳng

Thành phần theo hướng ngang của một vận tốc là tích của nó với vectơ đơn vị $(\sin\theta, -\cos\theta)$, vectơ này chỉ sang bên phải của lưỡi giày. Vậy các vận tốc được phép là hạt nhân của 1-dạng
$$ \alpha = \sin\theta \, dx - \cos\theta \, dy . $$ {#eq:cntc-skate-form}
Tại mỗi vị trí, hạt nhân $\xi$ là một mặt phẳng. Nó được sinh bởi $V = \cos\theta \, \partial_x + \sin\theta \, \partial_y$, tức là lướt với tốc độ $1$, và bởi phép xoay $S = \partial_\theta$.

Nếu một mặt tiếp xúc với $\xi$ tại mỗi điểm của nó thì chiếc giày sẽ là tù nhân của mặt này. Định lý Frobenius quyết định xem có những mặt như vậy hay không. Chúng tồn tại qua mỗi điểm chỉ khi $\alpha \wedge d\alpha = 0$ (@prop:frb-form-criterion). Ở đây $d\alpha = \cos\theta \, d\theta \wedge dx + \sin\theta \, d\theta \wedge dy$, và
$$ \alpha \wedge d\alpha = -dx \wedge dy \wedge d\theta . $$ {#eq:cntc-skate-volume}
Dạng này không bằng không ở bất cứ đâu. Vậy không có mảnh mặt nào tiếp xúc với $\xi$. Trên một mảnh như vậy, cả $\alpha$ và $d\alpha$ sẽ có hạn chế bằng $0$. Nhưng $S$ và $V$ sẽ tiếp xúc với nó, và $d\alpha(S, V) = 1$.

## Đến được mọi nơi

Có một cách đơn giản để đến một vị trí. Xoay lưỡi giày về phía đích, lướt đến đó, rồi xoay lần nữa. Cả ba phần đều được phép. Vậy các mặt phẳng cấm nhiều vận tốc nhưng không cấm vị trí nào.

Một người lái xe đang đỗ xe có ít chỗ hơn. Ta tìm một động tác luôn ở gần điểm xuất phát và chỉ xoay lưỡi giày một chút. Trường $[V, S]$ cho ý tưởng. Trong tọa độ, $[V, S] = -\partial_\theta V = \sin\theta \, \partial_x - \cos\theta \, \partial_y$, đó là vectơ đơn vị chỉ sang bên phải, và nó không nằm trong $\xi$. Theo @prop:vff-bracket-gap, các dòng của hai trường, chạy tới rồi chạy lùi, để lại một độ hở theo hướng của móc của chúng.

Một chiếc giày lướt với tốc độ $1$ và xoay với tốc độ $1$ chuyển động trên một đường tròn có bán kính $1$. Vì thế ta lấy các trường $V + S$ và $V - S$. Cho các dòng của
$$ V + S , \quad V - S , \quad -(V + S) , \quad -(V - S) $$
chạy lần lượt, mỗi dòng trong thời gian $t$. Chiếc giày đi tới trên một cung rẽ trái và một cung rẽ phải, rồi đi lùi trên hai cung nữa. Đó là bốn cung trong @fig:cntc-skate.

Cho chiếc giày bắt đầu tại gốc tọa độ với $\theta = 0$. Ta viết các điểm của mặt phẳng dưới dạng số phức. Cung thứ nhất kết thúc tại $\sin t + i(1 - \cos t)$ với góc $t$. Do tính đối xứng, cung thứ hai nhân đôi vectơ này và đưa góc trở về $0$. Mỗi cung trong hai cung lùi cộng thêm $-\sin t + i(1 - \cos t)$, và góc chạy từ $0$ đến $-t$ rồi trở lại. Vậy chiếc giày kết thúc với $\theta = 0$ tại điểm
$$ 2\big(\sin t + i(1 - \cos t)\big) + 2\big({-\sin t} + i(1 - \cos t)\big) = 4i(1 - \cos t) . $$ {#eq:cntc-sideways}
Đây đúng là dịch ngang, một đoạn $4(1 - \cos t)$ sang trái. Với $t$ nhỏ, đoạn này vào khoảng $2t^2$. Điều này phù hợp với móc: $[V + S, V - S] = -2[V, S]$, tức là hai lần vectơ đơn vị chỉ sang trái.

```go file=examples/G16/contact/contact.go region=skate
// Skate is the position (X, Y) of a skate and the angle Theta of its blade with the x-axis.
type Skate struct{ X, Y, Theta float64 }

// Arc moves the skate for the time t. It glides with the speed v along the blade and turns with the speed w != 0.
func (s Skate) Arc(v, w, t float64) Skate {
    a, b := s.Theta, s.Theta+w*t
    return Skate{s.X + v/w*(math.Sin(b)-math.Sin(a)), s.Y - v/w*(math.Cos(b)-math.Cos(a)), b}
}

// Sideways does four arcs of the radius 1 and the angle t.
func (s Skate) Sideways(t float64) Skate {
    return s.Arc(1, 1, t).Arc(1, -1, t).Arc(-1, -1, t).Arc(-1, 1, t)
}
```

Một phép dịch $\varepsilon^2$ cần các cung có độ dài cỡ $\varepsilon$: từ $4(1 - \cos t) = \varepsilon^2$ ta được $t \approx \varepsilon/\sqrt{2}$, và cả bốn cung có độ dài tổng cộng là $4t \approx 2\sqrt{2}\,\varepsilon$. Với các cung có bán kính $1$ m và một phép dịch $1$ cm, mỗi cung có góc $0.0707$, khoảng $4$ độ, và toàn bộ đường đi dài $28.3$ cm. Một phép dịch $0.1$ mm vẫn cần $2.83$ cm. Hướng ngang để ngỏ, nhưng nó tốn kém.

Một chiếc ô tô không phải là một chiếc giày trượt, vì nó không thể xoay tại chỗ. Không gian các vị trí của nó có tọa độ thứ tư, là góc của hai bánh trước. G4 tìm chuyển động ngang của nó từ hai móc (@prop:frb-parking). Việc các móc là đủ để đến được mọi nơi là định lý Chow, mà G4 phát biểu (@thm:frb-chow).

## Những gì ta giữ lại

Các số $x$, $y$ và $\theta$ đến từ mặt băng, nhưng điều kiện $\alpha \wedge d\alpha \ne 0$ có nghĩa với mỗi 1-dạng trên một đa tạp có số chiều $3$. Nó nói rằng các mặt phẳng xoay dọc theo mỗi đường nằm trong chúng. Phần còn lại của chương nghiên cứu điều kiện này trong mọi số chiều lẻ.

::: check chk:cntc-opening
1. Kiểm tra $d\alpha(S, V) = 1$ và @eq:cntc-skate-volume.
2. Chiếc giày đi bốn cung với $t = \pi/2$. Nó kết thúc ở đâu, và đường đi dài bao nhiêu?
3. Chuyển động đảo chiều sau cung thứ hai. Vì sao tại đó đường đi có một điểm lùi chứ không phải một góc?
:::
