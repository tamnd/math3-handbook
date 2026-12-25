---
title: Hình ảnh của các hàm phức
source: content/N5-complex-analysis/01-holomorphic/08-hol-pictures.md
source_hash: "d8f68d47"
translator: agent
reviewed_by: ""
---

Đồ thị của một hàm $\mathbb{C} \to \mathbb{C}$ nằm trong một không gian bốn chiều thực, nên ta không vẽ được nó. Có hai cách vẽ khác dùng tốt. Cách thứ nhất vẽ một lưới trong mặt phẳng $z$ và ảnh của nó trong mặt phẳng $w$, như trong @fig:hol-opening. Cách thứ hai vẽ các đường mức của $u = \operatorname{Re} f$ và $v = \operatorname{Im} f$ trong mặt phẳng $z$. Với các hàm chỉnh hình, cả hai hình đều cho thấy các ô vuông nhỏ gần như vẫn vuông, và các đường cong cắt nhau theo góc vuông.

## Ảnh của các lưới

Một đường của lưới là một đoạn $t \mapsto z_0 + t d$, và ảnh của nó là đường cong $t \mapsto f(z_0 + td)$. Với $f(z) = z^2$ và đường thẳng đứng $x = a \neq 0$, ta được $u = a^2 - t^2$ và $v = 2at$, nên ảnh là parabol $u = a^2 - v^2/4a^2$, mở về bên trái. Đường nằm ngang $y = b \neq 0$ biến thành parabol $u = v^2/4b^2 - b^2$, mở về bên phải. Tại ảnh của điểm $a + bi$, hai parabol cắt nhau theo góc vuông, như hai đường thẳng.

Với $f(z) = 1/z$, các ảnh là đường tròn. Viết $w = 1/z$, tức $z = 1/w$, và đặt $w = u + iv$. Đường thẳng $x = a$ với $a \neq 0$ là tập nơi $\operatorname{Re}(1/w) = u/(u^2 + v^2) = a$, tức là $u^2 + v^2 - u/a = 0$. Đây là đường tròn tâm $1/(2a)$ bán kính $1/(2|a|)$, bỏ đi điểm $0$. Tương tự, đường thẳng $y = b$ biến thành đường tròn tâm $-i/(2b)$ đi qua $0$. @fig:hol-inversion cho thấy các ảnh này. Trên mặt cầu Riemann của @sec:hol-riemann-sphere, điểm bị thiếu là ảnh của $\infty$, và @thm:hol-stereographic-circles nói rằng cả đường thẳng lẫn đường tròn đều là đường tròn trên mặt cầu.

::: figure fig:hol-inversion {fig=n5-hol-inversion width=0.85}
(a) Các đường thẳng $x = a$ và $y = b$ với $a, b = \pm\tfrac12, \pm1, \pm2$. (b) Ảnh của chúng qua $z \mapsto 1/z$: các đường tròn qua $0$ với tâm $1/(2a)$ trên trục thực và $-i/(2b)$ trên trục ảo. Đường thẳng $x = \tfrac12$ biến thành đường tròn $|w - 1| = 1$, và đường thẳng $x = 2$ biến thành đường tròn $|w - \tfrac14| = \tfrac14$.
:::

Một chương trình vẽ được các hình như vậy cho bất kỳ ánh xạ nào. Nó lấy mẫu mỗi đường của lưới tại nhiều điểm, biến đổi các mẫu, và nối các ảnh bằng các đoạn thẳng. Gần một điểm mà $f$ không xác định, như $0$ với $1/z$, ảnh của hai mẫu kề nhau có thể nằm cách xa nhau, và đoạn thẳng nối chúng sẽ là một đường giả vắt ngang hình. Chương trình cắt đường gấp khúc tại đó.

::: algorithm alg:hol-grid-image (Ảnh của các đường lưới)
1. cho $f$, một đoạn từ $a$ tới $b$, một số bước $n$ và một cận $J$ cho độ dài của một bước của ảnh
2. với $k = 0, 1, \dots, n$
3. | tính $z = a + (b - a) k / n$ và $w = f(z)$
4. | nếu $w$ không hữu hạn, hoặc điểm cuối của mảnh hiện tại cách $w$ xa hơn $J$, đóng mảnh hiện tại
5. | nếu $w$ hữu hạn, thêm $w$ vào mảnh hiện tại
6. trả về các mảnh có ít nhất hai điểm
:::

Vòng lặp của các bước 2 đến 5 là đoạn mã sau.

```go file=examples/N5/cplx/cplx.go region=sample
for k := 0; k <= n; k++ {
    z := a + (b-a)*complex(float64(k)/float64(n), 0)
    w := f(z)
    if !finite(w) || (len(cur) > 0 && cmplx.Abs(w-cur[len(cur)-1]) > jump) {
        if len(cur) > 1 {
            out = append(out, cur)
        }
        cur = nil
        if !finite(w) {
            continue
        }
    }
    cur = append(cur, w)
}
```

Các phép thử của gói kiểm tra ảnh của $x = 1$ qua $z^2$ và $1/z$, và kiểm tra rằng ảnh của trục ảo qua $1/z$ trả về thành hai mảnh. Gói này cũng ước lượng $u_x$, $u_y$, $v_x$ và $v_y$ bằng các tỉ sai phân trung tâm và báo độ lệch $|u_x - v_y| + |u_y + v_x|$ khỏi @eq:hol-cauchy-riemann. Với bước $10^{-5}$, độ lệch nhỏ hơn $10^{-8}$ với $z^2$, và bằng $2$ với $\bar z$ tại mọi điểm.

## Các đường mức

Hình thứ hai vẽ các đường cong $u = c$ và $v = d$ với nhiều hằng số. Với $f(z) = z^2$, đó là các hypebol $x^2 - y^2 = c$ và $2xy = d$, như trong @fig:hol-level-curves.

::: figure fig:hol-level-curves {fig=n5-hol-level-curves width=0.42}
Các đường mức của $u = x^2 - y^2$ và của $v = 2xy$ với các mức $0$, $\pm\tfrac12$, $\pm1$ và $\pm2$. Xa điểm $0$, mỗi đường $u = c$ cắt mỗi đường $v = d$ theo góc vuông. Tại $0$, nơi đạo hàm $2z$ triệt tiêu, các tập mức $u = 0$ (các đường chéo) và $v = 0$ (các trục) cắt nhau theo góc $\pi/4$.
:::

::: corollary cor:hol-orthogonal-levels (Các đường mức cắt nhau theo góc vuông)
Cho $f = u + iv$ chỉnh hình trên $U$, và cho $a \in U$ với $f'(a) \neq 0$. Khi đó các gradient của $u$ và $v$ tại $a$ trực giao, khác không và có cùng độ dài $|f'(a)|$. Vậy các đường mức của $u$ và $v$ qua $a$ cắt nhau theo góc vuông.
:::

::: proof
Theo @eq:hol-cauchy-riemann, các gradient là $\nabla u = (u_x, u_y)$ và $\nabla v = (v_x, v_y) = (-u_y, u_x)$. Tích vô hướng của chúng bằng $0$, và cả hai có độ dài $\sqrt{u_x^2 + u_y^2} = |f'(a)|$, khác $0$. Theo N2 (@cor:inv-level-set-graph và @prop:tangent-space-kernel), đường mức của một hàm qua một điểm trực giao với gradient của hàm tại đó, nên hai đường mức cắt nhau theo góc vuông.
:::

::: lean cor:hol-orthogonal-levels
:::

Hai hình cho thấy cùng một sự kiện. Một ánh xạ chỉnh hình với $f'(a) \neq 0$ quay mọi hướng tại $a$ cùng một góc, nên nó giữ nguyên góc giữa các đường cong. Chương 9 gọi các ánh xạ như vậy là bảo giác.

::: check chk:hol-pictures
1. Tìm ảnh của đường thẳng $y = x$ qua $z^2$ và qua $1/z$.
2. Tìm các đường mức của $\operatorname{Re}(1/z)$ và $\operatorname{Im}(1/z)$, và kiểm tra rằng chúng cắt nhau theo góc vuông.
3. Chương trình của @alg:hol-grid-image vẽ gì cho ảnh của trục thực qua $1/z$, khi lấy mẫu từ $-1$ tới $1$ với một số chẵn các bước?
:::
