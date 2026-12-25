---
title: "Thời gian trên quỹ đạo"
source: content/C8-classical-mechanics/01-newton-two-body/08-nwtn-kepler-equation.md
source_hash: "0e40e0be"
translator: agent
reviewed_by: ""
---

@thm:nwtn-kepler-orbit cho hình dạng của quỹ đạo nhưng không cho thời gian. Vị trí tại một thời điểm cho trước cần thêm một góc nữa và một phương trình mà phương pháp Newton giải được [@goldsteinpoolesafko2002, Ch. 3].

## Dị thường tâm sai

Lấy một quỹ đạo elip với $M > 0$, bán trục lớn $a$, tâm sai $0 \le e < 1$ và $b = a\sqrt{1 - e^2}$. Quay các trục sao cho $\mathbf{M}$ chỉ theo $\mathbf{e}_3$ và $\mathbf{A}$ theo $\mathbf{e}_1$. Gọi $t_0$ là một thời điểm mà điểm ở gần tâm nhất. Nếu $e = 0$, thì $\mathbf{A} = \mathbf{0}$; hãy lấy $t_0$ bất kỳ và quay $\mathbf{e}_1$ theo hướng $\mathbf{x}(t_0)$. Theo @cor:nwtn-orbit-from-a, điểm gần nhất là $(a(1 - e), 0)$ và điểm xa nhất là $(-a(1 + e), 0)$, nên quỹ đạo là
$$ \frac{(x + ae)^2}{a^2} + \frac{y^2}{b^2} = 1 . $$
Mỗi điểm của nó có thể viết là $x = a(\cos u - e)$, $y = b\sin u$. Dọc theo chuyển động có đúng một hàm liên tục $u(t)$ có tính chất này và $u(t_0) = 0$. Nó là dị thường tâm sai, và $u$ thuộc lớp $C^1$, như chứng minh tiếp theo cho thấy.

::: proposition prop:nwtn-kepler-equation (Phương trình Kepler)
Cho $n = \sqrt{k/(ma^3)}$. Khi đó dọc theo chuyển động
$$ n(t - t_0) = u - e\sin u , $$ {#eq:nwtn-kepler-equation}
và khoảng cách là $r = a(1 - e\cos u)$. Chu kỳ là $T = 2\pi/n$.
:::

::: proof
Gần mỗi giá trị của nó, $u$ là một hàm $C^1$ của $y = b\sin u$ ở nơi $\cos u \ne 0$, và của $x = a(\cos u - e)$ ở nơi $\sin u \ne 0$. Vậy $u$ là một hàm $C^1$ của $t$. Khoảng cách là
$$ r^2 = a^2(\cos u - e)^2 + a^2(1 - e^2)\sin^2 u = a^2(1 - 2e\cos u + e^2\cos^2 u) = a^2(1 - e\cos u)^2 . $$
Thành phần thứ ba của $\mathbf{x} \times \mathbf{x}'$ là $xy' - yx'$, và $\mathbf{M} = M\mathbf{e}_3$. Với $x' = -a\sin u \, u'$ và $y' = b\cos u \, u'$,
$$ \frac{M}{m} = xy' - yx' = ab\bigl((\cos u - e)\cos u + \sin^2 u\bigr) u' = ab(1 - e\cos u) \, u' . $$
Theo @thm:nwtn-kepler-orbit, $M^2/(mk) = p = a(1 - e^2) = b^2/a$, nên $M/m = b\sqrt{k/(ma)}$, và
$$ (1 - e\cos u) \, u' = \sqrt{\frac{k}{ma^3}} = n . $$
Lấy tích phân từ $t_0$ đến $t$ với $u(t_0) = 0$. Ta được @eq:nwtn-kepler-equation. Khi $u$ tăng $2\pi$, điểm chạy một vòng quanh đường elip, và $t$ tăng $2\pi/n$.
:::

::: lean prop:nwtn-kepler-equation
:::

Công thức $T = 2\pi/n = 2\pi\sqrt{ma^3/k}$ là một chứng minh thứ hai của định luật thứ ba của Kepler, @prop:nwtn-third-law. Số $n$ là chuyển động trung bình. Góc $\ell = n(t - t_0)$, gọi là dị thường trung bình, tăng đều theo thời gian. Ta gọi $u - e\sin u = \ell$ là **phương trình Kepler**. Nó biến thời gian thành dị thường tâm sai, và $u$ cho điểm $(a(\cos u - e), b\sin u)$.

## Một nghiệm cho mỗi thời điểm

::: proposition prop:nwtn-kepler-unique (Phương trình Kepler có một nghiệm)
Cho $0 \le e < 1$. Với mỗi $\ell \in \mathbb{R}$, phương trình $u - e\sin u = \ell$ có đúng một nghiệm $u(\ell)$. Nếu $0 \le \ell \le \pi$, thì $0 \le u(\ell) \le \pi$. Ngoài ra $u(-\ell) = -u(\ell)$ và $u(\ell + 2\pi) = u(\ell) + 2\pi$.
:::

::: proof
Đặt $g(u) = u - e\sin u$. Khi đó $g'(u) = 1 - e\cos u \ge 1 - e > 0$, nên $g$ tăng ngặt và có nhiều nhất một điểm với $g(u) = \ell$. Ngoài ra $g(u) \ge u - e$ và $g(u) \le u + e$, nên $g(u) \to \pm\infty$ khi $u \to \pm\infty$, và theo định lý giá trị trung gian $g$ nhận giá trị $\ell$. Nếu $0 \le \ell \le \pi$, thì $g(0) = 0 \le \ell$ và $g(\pi) = \pi \ge \ell$, nên nghiệm nằm trong $[0, \pi]$. Cuối cùng $g(-u) = -g(u)$ và $g(u + 2\pi) = g(u) + 2\pi$, và tính duy nhất cho hai khẳng định cuối.
:::

::: lean prop:nwtn-kepler-unique
:::

## Phương pháp Newton

Hàm $f(u) = u - e\sin u - \ell$ tăng và có $f'' = e\sin u \ge 0$ trên $[0, \pi]$, nên nó lồi ở đó. Với một hàm lồi tăng, [[newton-method|phương pháp Newton]] xuất phát ở bên phải của nghiệm không bao giờ vượt quá nghiệm. Điều này cho một thuật toán an toàn.

::: algorithm alg:nwtn-kepler-equation (Phương trình Kepler bằng phương pháp Newton)
1. đầu vào: $0 \le e < 1$ và $\ell \in \mathbb{R}$
2. đặt $j$ là số nguyên gần $\ell/(2\pi)$ nhất và $\ell \leftarrow \ell - 2\pi j$, sao cho $\lvert\ell\rvert \le \pi$
3. đặt $s = 1$, và nếu $\ell < 0$, đặt $s = -1$ và $\ell \leftarrow -\ell$
4. đặt $u = \pi$
5. lặp lại nhiều nhất 50 lần:
6. $\quad$ đặt $\delta = (u - e\sin u - \ell)/(1 - e\cos u)$ và $u \leftarrow u - \delta$
7. $\quad$ nếu $\lvert\delta\rvert \le 10^{-15}(1 + u)$, dừng vòng lặp
8. trả về $2\pi j + s u$
:::

Các bước 2 và 3 dùng @prop:nwtn-kepler-unique để đưa $\ell$ vào $[0, \pi]$. Các giá trị lặp của bước 6 giảm về nghiệm $u^*$: cho $u_i \ge u^*$ trong $[0, \pi]$, sao cho $f(u_i) \ge 0$ và $u_{i+1} = u_i - f(u_i)/f'(u_i) \le u_i$. Tính lồi trên $[u^*, u_i]$ cho $0 = f(u^*) \ge f(u_i) + f'(u_i)(u^* - u_i) = f'(u_i)(u^* - u_{i+1})$, nên $u_{i+1} \ge u^*$. Một dãy giảm bị chặn dưới thì hội tụ, và giới hạn $L$ của nó có $L = L - f(L)/f'(L)$, nên $f(L) = 0$ và $L = u^*$. Gần nghiệm, sự hội tụ là bậc hai, vì $f' \ge 1 - e > 0$. Hàm `SolveKepler` của gói `kepler` thực hiện các bước 2 đến 8.

```go file=examples/C8/kepler/kepler.go region=kepler
k := math.Round(l / (2 * math.Pi))
l -= 2 * math.Pi * k
sign := 1.0
if l < 0 {
    sign, l = -1, -l
}
u := math.Pi
for i := 0; i < 50; i++ {
    du := (u - e*math.Sin(u) - l) / (1 - e*math.Cos(u))
    u -= du
    if math.Abs(du) <= 1e-15*(1+u) {
        break
    }
}
return 2*math.Pi*k + sign*u
```

::: example ex:nwtn-kepler-quarter (Một phần tư chu kỳ trên quỹ đạo xuyên suốt)
Trên quỹ đạo xuyên suốt, $e = 0.44$ và $n = 2\pi/T = 0.419066$. Tại $t = T/4$, dị thường trung bình là $\ell = \pi/2$. Phương pháp Newton từ $u_0 = \pi$ cho các giá trị lặp
$$ 2.050762, \quad 1.976225, \quad 1.975289, \quad 1.975289 , $$
với sai số dưới $2 \times 10^{-7}$ sau ba bước. Vòng lặp dừng ở lượt thứ sáu, với $\delta = 0$. Điểm là
$$ x = a(\cos u - e) = -1.488487 , \qquad y = b\sin u = 1.474163 , \qquad r = a(1 - e\cos u) = 2.094934 . $$
Trong một phần tư chu kỳ, góc $\theta = 2.361029$ đã vượt qua $3\pi/4$, vì điểm chuyển động nhanh ở gần tâm.
:::

Phép lặp điểm bất động $u \leftarrow \ell + e\sin u$ là một ánh xạ co với hệ số $e$ theo @exr:nwtn-kepler-contraction, nên nó hội tụ, nhưng chỉ tuyến tính. Trên cùng ví dụ, nó cho $2.010796$, $1.968887$, $1.976390$, $1.975098$ từ $u_0 = \ell$.

::: pitfall pit:nwtn-kepler-start (Một điểm xuất phát xấu cho phương pháp Newton)
Phương pháp Newton xuất phát tại $u_0 = \ell$ có thể thất bại khi $e$ gần 1. Với $e = 0.99$ và $\ell = 0.1$, đạo hàm $1 - e\cos u_0$ là $0.015$, và bước thứ nhất nhảy đến $6.71$, bước thứ hai đến $-55.3$. Điểm xuất phát $u_0 = \pi$ của @alg:nwtn-kepler-equation đạt đến nghiệm $0.8317$ trong năm bước.
:::

::: check chk:nwtn-kepler-equation
1. Hãy giải phương trình Kepler với $\ell = \pi$ và $e$ bất kỳ. Điểm ở đâu?
2. Với $e = 0.44$, $u$ là bao nhiêu tại $\ell = -\pi/2$? Tại $\ell = 5\pi/2$?
3. Hãy chỉ ra rằng tại thời điểm $t_0 + T/2$, điểm ở điểm xa nhất của quỹ đạo.
:::
