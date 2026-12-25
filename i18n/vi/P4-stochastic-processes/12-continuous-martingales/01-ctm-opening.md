---
title: "Phá sản trong thời gian liên tục"
source: content/P4-stochastic-processes/12-continuous-martingales/01-ctm-opening.md
source_hash: "8210c078"
translator: agent
reviewed_by: ""
---

Một công ty nhỏ có số vốn là $2$ đơn vị. Vốn của nó lên xuống một cách ngẫu nhiên, và tính trung bình nó mất nửa đơn vị trong mỗi đơn vị thời gian. Người chủ bán công ty nếu vốn đạt $3$, và đóng cửa công ty nếu vốn xuống đến $0$. Xác suất để công ty được bán là bao nhiêu, và trung bình công ty tồn tại được bao lâu?

Cho $B$ là một chuyển động Brown và
$$ X_t = B_t + \mu t , \qquad \tau = \inf\{t \ge 0 : X_t \notin (-b, a)\} . $$ {#eq:ctm-opening}
Mức thay đổi của vốn là $X_t$ với độ trôi $\mu = -\frac12$. Công ty được bán nếu $X$ đến $a = 1$ trước $-b = -2$. Vậy ta cần tìm $\mathbb{P}(X_\tau = a)$ và $\mathbb{E}[\tau]$.

Với $\mu = 0$, câu trả lời nằm trong @prop:brown-exit. Việc bán có xác suất $\frac{b}{a+b} = \frac23$, và thời gian trung bình là $ab = 2$. Các khoản lỗ hẳn phải làm cho việc bán ít khả năng hơn. Khó đoán hơn là ít hơn bao nhiêu, và thời gian trung bình thay đổi theo hướng nào (@fig:ctm-opening).

::: figure fig:ctm-opening {fig=p4-ctm-opening width=1.0}
Sáu quỹ đạo mô phỏng của $X_t = B_t - \frac12 t$ cho đến khi thoát khỏi $(-2, 1)$, từ hạt giống numpy $7$, trên một lưới có bước lưới $\frac{1}{500}$. Đường nét đứt là độ trôi. Các điểm được đánh dấu là các điểm cuối: hai quỹ đạo kết thúc tại mức $1$ và bốn quỹ đạo tại $-2$.
:::

Một bước ngẫu nhiên cho ta một dự đoán. Cho $\frac a\delta$ và $\frac b\delta$ là các số nguyên, và xét một bước ngẫu nhiên đi một bước $\pm \delta$ sau mỗi khoảng thời gian $\delta^2$, đi lên với xác suất $\frac12 (1 + \mu \delta)$. Các bước của nó có trung bình $\mu \delta^2$, nên nó có độ trôi $\mu$ trên mỗi đơn vị thời gian, và phương sai trên mỗi đơn vị thời gian của nó gần bằng $1$. Theo @prop:gamblers-ruin với $\rho = \frac{1 - \mu \delta}{1 + \mu \delta}$, nó đến $a$ trước $-b$ với xác suất
$$ \frac{1 - \rho^{b/\delta}}{1 - \rho^{(a+b)/\delta}} \longrightarrow \frac{1 - e^{-2 \mu b}}{1 - e^{-2 \mu (a + b)}} \qquad (\delta \to 0) , $$ {#eq:ctm-walk-guess}
vì $\rho^{1/\delta} \to e^{-2\mu}$. Với công ty này, giá trị đó là $\frac{1 - e^2}{1 - e^3} = 0.3348$. Các khoản lỗ làm xác suất bán giảm đi một nửa. Dự đoán này không phải là một chứng minh, vì ta chưa chỉ ra rằng bước ngẫu nhiên và thời điểm thoát của nó tiến tới $X$ và $\tau$.

Một chương trình có thể kiểm tra dự đoán này. Nó đi từ $x$ đến $y$ trong một bước thời gian $h$. Nó không được chỉ nhìn vào hai giá trị này, vì ở giữa bước, quỹ đạo có thể rời khoảng rồi quay lại.

::: algorithm alg:ctm-exit (Thoát khỏi một khoảng)
Khi biết các giá trị $x, y < a$ ở hai đầu một bước có độ dài $h$, quỹ đạo đến $a$ trên đường đi với xác suất $e^{-2(a - x)(a - y)/h}$. @ex:ctm-bridge chứng minh điều này. Hàm `Crosses` dùng nó.

```go file=examples/P4/ctmart/ctmart.go region=exit
// Exit follows B(t) + mu t in steps of length h until it leaves (-b, a). It
// returns the end of the last step, and whether the path left at a.
func Exit(rng *rand.Rand, mu, a, b, h float64) (t float64, top bool) {
    for x := 0.0; ; {
        y := x + mu*h + math.Sqrt(h)*rng.NormFloat64()
        t += h
        if y >= a || y > -b && Crosses(rng, x, y, a, h) {
            return t, true
        }
        if y <= -b || Crosses(rng, -x, -y, b, h) {
            return t, false
        }
        x = y
    }
}
```
:::

::: lean alg:ctm-exit
:::

Với $h = \frac{1}{50}$ và hạt giống $2$, tỉ lệ các lần bán trong $40000$ lần chạy là $0.3305$, và thời gian trung bình là $2.0091$. Với $a = b = 1$ và $\mu = 0$, khi các giá trị chính xác là $\frac12$ và $1$, hạt giống $1$ cho $0.5013$ và $1.0057$. Trong mỗi lần chạy, thời gian tính được dài hơn giá trị đúng một lượng nhỏ hơn $h$. Ở đây, xác suất để một bước vượt qua cả hai đầu mút là không đáng kể.

Vậy thời gian trung bình vẫn gần bằng $2$. @prop:ctm-wald cho cả hai số một cách chính xác. Chứng minh dừng hai martingale tại $\tau$, và chương này xây dựng lý thuyết cho việc đó. Sau đó chương hỏi quỹ đạo làm gì sau một thời điểm ngẫu nhiên, và phản xạ quỹ đạo tại một thời điểm như vậy. Điều này cho phân phối của cực đại, của các thời điểm chạm mức và của không điểm cuối cùng.

::: check chk:ctm-opening
1. @eq:ctm-walk-guess cho giá trị nào với $a = b = 1$ và $\mu = 1$?
2. Giả sử công ty không đóng cửa mà cũng không được bán. Giới hạn nào của @eq:ctm-walk-guess cho xác suất để $X$ đến mức $1$ tại một thời điểm nào đó?
3. Một chương trình chỉ nhìn vào các thời điểm lưới. Tính trung bình, thời điểm thoát mà nó tìm được là quá lớn hay quá nhỏ?
:::
