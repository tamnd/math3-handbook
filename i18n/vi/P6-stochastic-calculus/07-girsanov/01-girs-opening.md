---
title: Độ trôi làm thay đổi khả năng xảy ra
source: content/P6-stochastic-calculus/07-girsanov/01-girs-opening.md
source_hash: "ccd430cb"
translator: agent
reviewed_by: ""
---

Cho $B$ là một chuyển động Brown xuất phát từ $0$ và $X_t = B_t - t/2$. Theo @eq:ctm-sup-drift với $\mu = -\frac12$ và $a = 1$,
$$ \mathbb{P}\Big( \sup_{t \ge 0} X_t \ge 1 \Big) = e^{-1} = 0.3679 . $$ {#eq:girs-opening}
P4 chứng minh điều này từ các xác suất thoát của @prop:ctm-wald, bằng định lý dừng tùy chọn cho martingale $e^{-2 \mu X_t}$. Khi không có độ trôi, mức này được đạt tới hầu chắc chắn, do tính hồi quy. Trên $[0, 1]$ hai đáp số gần nhau hơn: $\mathbb{P}(\max_{s \le 1} B_s \ge 1) = 2 \, \mathbb{P}(B_1 > 1) = 2 \cdot 0.1587 = 0.3173$ theo @cor:ctm-maximum, và độ trôi hạ giá trị này xuống $0.1803$ (@exr:girs-max-drift).

Có một cách khác để thấy @eq:girs-opening. Tại một thời điểm cố định $t$, biến $X_t$ có phân phối chuẩn với trung bình $-t/2$ và phương sai $t$, và tỉ số giữa mật độ của nó và mật độ của $B_t$ là
$$ \frac{e^{-(x + t/2)^2/(2t)}}{e^{-x^2/(2t)}} = e^{-x/2 - t/8} . $$
Vậy $\mathbb{E} f(X_t) = \mathbb{E}[f(B_t) \, e^{-B_t/2 - t/8}]$: thêm một độ trôi là đổi các trọng số trên các quỹ đạo của $B$. Mục 7.3 chứng minh rằng cùng trọng số đó dùng được cho cả quỹ đạo trên $[0, t]$. Khi áp dụng tại thời điểm $T_1$ mà $B$ chạm mức $1$ lần đầu, nó cho trọng số $e^{-1/2 - T_1/8}$ trên các quỹ đạo đạt tới $1$, vì $B_{T_1} = 1$. Với biến đổi Laplace $\mathbb{E} e^{-\lambda T_1} = e^{-\sqrt{2 \lambda}}$ của @prop:ctm-first-passage tại $\lambda = \frac18$,
$$ \mathbb{P}\Big( \sup_{t \ge 0} X_t \ge 1 \Big) = \mathbb{E} \, e^{-1/2 - T_1/8} = e^{-1/2} e^{-1/2} = e^{-1} . $$
@fig:girs-reweight cho thấy các trọng số. Một quỹ đạo đạt tới $1$ muộn nhận một trọng số nhỏ, và một quỹ đạo không bao giờ đạt tới $1$ thì không nhận trọng số nào.

::: figure fig:girs-reweight {fig=p6-girs-reweight width=0.95}
(a) Hai mươi quỹ đạo của $B$ không có độ trôi trên $[0, 20]$ và mức $1$. Mỗi quỹ đạo đạt tới $1$ được vẽ càng đậm và càng dày khi trọng số $e^{-1/2 - T_1/8}$ của nó càng lớn, và các quỹ đạo luôn ở dưới $1$ có màu xám nhạt. (b) Trọng số $e^{-1/2 - \tau/8}$ theo thời điểm chạm mức $\tau$, bắt đầu từ $e^{-1/2} = 0.6065$ tại $\tau = 0$, với thời điểm chạm mức của các quỹ đạo trong (a) được đánh dấu trên đường cong.
:::

::: example ex:girs-opening-weights (Hai ước lượng của cùng một xác suất)
Gói `examples/P6/girsanov` ước lượng $\mathbb{P}(\max_{s \le 20} X_s \ge 1)$ theo hai cách. Ước lượng trực tiếp rút $10000$ quỹ đạo của $X$ trên $2000$ bước của $[0, 20]$ và đếm các quỹ đạo đạt tới $1$. Ở mỗi bước đi từ $x$ đến $y$, cả hai đều dưới mức, nó còn quyết định với xác suất $e^{-2 (1 - x)(1 - y)/h}$ của @eq:ctm-bridge xem quỹ đạo có vượt qua $1$ giữa hai điểm lưới hay không, nên phép kiểm tra này là chính xác. Kết quả là $0.3692$ với sai số chuẩn $0.0048$. Giá trị chính xác trên $[0, 20]$ là $0.3667$, và trên mọi thời điểm là $e^{-1} = 0.3679$.

Ước lượng có trọng số rút $10000$ thời điểm chạm mức $T_1 = 1/Z^2$ với $Z$ chuẩn tắc (@prop:ctm-first-passage), hoàn toàn không cần quỹ đạo nào, và lấy trung bình của $e^{-1/2 - T_1/8} \mathbf{1}\{T_1 \le 20\}$. Kết quả là $0.3674$ với sai số chuẩn $0.0022$. Mỗi trọng số không vượt quá $0.6065$, còn một biến chỉ thị bằng $0$ hoặc $1$, nên các trọng số có phương sai nhỏ hơn. Khi bỏ giới hạn $20$, trung bình là $0.3686$ (sai số chuẩn $0.0021$), và với giới hạn $1$, trung bình là $0.1789$ (sai số chuẩn $0.0026$), so với giá trị chính xác $0.1803$.
:::

::: algorithm alg:girs-weights (Trọng số của một thời điểm chạm mức)
Hàm `Weight` biến một giá trị chuẩn tắc $z$ thành thời điểm $a^2/z^2$ mà $B$ chạm mức $a$ lần đầu, và trả về trọng số của thời điểm đó ứng với độ trôi $\mu$.

```go file=examples/P6/girsanov/girsanov.go region=weights
tau := a * a / (z * z)
if tau > T {
    return 0
}
return math.Exp(mu*a - mu*mu*tau/2)
```
:::

Câu hỏi của chương là phân phối của một quỹ đạo thay đổi thế nào khi thêm một độ trôi, và những độ trôi nào có thể thêm được. Với độ trôi hằng $\theta$, trọng số trên $[0, t]$ là $e^{\theta B_t - \theta^2 t/2} = \mathcal{E}(\theta B)_t$, martingale mũ của @prop:itof-exp-bm. Với một độ trôi phụ thuộc vào quỹ đạo, trọng số vẫn là một hàm mũ ngẫu nhiên, và mối nguy là trung bình của nó nhỏ hơn $1$.

::: check chk:girs-opening
1. Hãy chứng tỏ rằng trọng số của độ trôi $\theta$ tại một thời điểm cố định, $e^{\theta x - \theta^2 t/2}$, có tích phân theo mật độ của $B_t$ bằng $1$.
2. Vì sao các trọng số của @ex:girs-opening-weights không cần quỹ đạo nào, trong khi ước lượng trực tiếp cần $2000$ bước trên mỗi quỹ đạo?
:::
