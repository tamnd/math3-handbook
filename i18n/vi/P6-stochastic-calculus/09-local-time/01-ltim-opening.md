---
title: "Thời gian ở tại một điểm"
source: content/P6-stochastic-calculus/09-local-time/01-ltim-opening.md
source_hash: "40f847b1"
translator: agent
reviewed_by: ""
---

Cho $B$ là một chuyển động Brown xuất phát từ $0$. Với $\varepsilon > 0$, đặt
$$ L^{\varepsilon}_t = \frac{1}{2 \varepsilon} \int_0^t \mathbf{1}\{\lvert B_s \rvert < \varepsilon\} \, ds , $$ {#eq:ltim-band}
là thời gian ở trong dải $(-\varepsilon, \varepsilon)$ cho đến $t$, chia cho độ rộng của dải. Theo định lý Fubini (@thm:fub-fubini), $\mathbb{E} \int_0^1 \mathbf{1}\{B_s = 0\} \, ds = \int_0^1 \mathbb{P}(B_s = 0) \, ds = 0$, nên quỹ đạo không ở tại chính mức $0$ một chút thời gian nào. Tuy vậy, thời gian ở trong dải chia cho độ rộng của dải vẫn có thể có giới hạn. Trung bình của nó là
$$ \mathbb{E} L^{\varepsilon}_1 = \int_0^1 \frac{\mathbb{P}(\lvert B_s \rvert < \varepsilon)}{2 \varepsilon} \, ds . $$
Mật độ $p_s$ của $B_s$ lớn nhất tại $0$, nên hàm dưới dấu tích phân không quá $p_s(0) = (2 \pi s)^{-1/2}$, và nó dần tới $p_s(0)$ khi $\varepsilon \to 0$. Theo hội tụ bị trội (@thm:mct-dominated),
$$ \mathbb{E} L^{\varepsilon}_1 \to \int_0^1 \frac{ds}{\sqrt{2 \pi s}} = \frac{2}{\sqrt{2 \pi}} = \sqrt{2/\pi} = 0.7979 . $$
Với $\varepsilon = 0.1$, $0.03$ và $0.01$, các trung bình là $0.7492$, $0.7830$ và $0.7929$; gói `examples/P6/localtime` tính chúng bằng công thức Simpson. Ước lượng này chệch về phía thấp, khoảng $\varepsilon/2$ khi $\varepsilon$ nhỏ, vì dải cũng tính cả thời gian ở gần các mức $a \ne 0$, nơi quỹ đạo ở ít thời gian hơn.

::: example ex:ltim-one-path (Ba dải trên một quỹ đạo)
Gói này sinh một quỹ đạo trên $[0, 1]$ với $2^{16}$ bước. Quỹ đạo kết thúc tại $B_1 = -0.0741$ và trải trên đoạn $[-1.1316, 0.5862]$. Ước lượng @eq:ltim-band tại $t = 1$ là $1.0691$ với $\varepsilon = 0.1$, $0.7680$ với $\varepsilon = 0.03$ và $0.7591$ với $\varepsilon = 0.01$. Công thức Tanaka của Mục 9.2 cho giá trị $0.7582$ của giới hạn trên cùng quỹ đạo đó. @fig:ltim-occupation cho thấy dải này và ba ước lượng như các hàm của $t$. Chúng chỉ tăng khi quỹ đạo ở trong dải, và các ước lượng của những dải hẹp bám sát giới hạn.
:::

::: figure fig:ltim-occupation {fig=p6-ltim-occupation width=0.95 panels=2}
(a) Quỹ đạo của @ex:ltim-one-path, với dải $\lvert x \rvert < 0.1$ được tô màu. (b) Các ước lượng @eq:ltim-band như các hàm của $t$ với $\varepsilon = 0.1$ (nét đứt), $0.03$ (nét chấm) và $0.01$ (nét gạch chấm), và thời gian địa phương theo công thức Tanaka (nét liền). Tại $t = 1$ chúng bằng $1.0691$, $0.7680$, $0.7591$ và $0.7582$.
:::

::: algorithm alg:ltim-occupation (Ước lượng bằng thời gian lưu trú)
Hàm `Occupation` nhận một quỹ đạo $x_0, \ldots, x_n$ với bước $h$, đếm các điểm trong số $x_0, \ldots, x_{n-1}$ nằm trong dải quanh $a$, và trả về $h/(2\varepsilon)$ nhân với số điểm đếm được.

```go file=examples/P6/localtime/localtime.go region=occupation
for k := 0; k+1 < len(x); k++ {
    if math.Abs(x[k]-a) < eps {
        count++
    }
}
```
:::

Vì sao giới hạn phải tồn tại, và nó là gì? Công thức Itô (@thm:itof-ito) cần một hàm thuộc $C^2$, còn $\lvert x \rvert$ có một điểm gãy tại $0$. Đạo hàm bậc hai của nó bằng $0$ ở ngoài điểm $0$, và theo nghĩa phân bố thì bằng $2 \delta_0$, hai lần khối lượng đơn vị tại $0$. Nếu công thức Itô đúng với đạo hàm bậc hai này thì ta sẽ có
$$ \lvert B_t \rvert = \int_0^t \operatorname{sgn}(B_s) \, dB_s + \frac12 \int_0^t 2 \delta_0(B_s) \, ds , $$
và số hạng cuối sẽ là giới hạn của @eq:ltim-band, vì $(2\varepsilon)^{-1} \mathbf{1}\{\lvert x \rvert < \varepsilon\}$ dần tới $\delta_0$. Mục 9.2 chứng minh điều này, trong đó $\int_0^t \delta_0(B_s) \, ds$ được thay bằng một quá trình tăng $L^0_t$. Hàm dưới dấu tích phân $\operatorname{sgn}(B)$ bị chặn, nên tích phân là một martingale có trung bình $0$ (@cor:itoi-isometry), và
$$ \mathbb{E} L^0_1 = \mathbb{E} \lvert B_1 \rvert = \sqrt{2/\pi} = 0.7979 , $$ {#eq:ltim-mean-one}
đúng là giới hạn của các trung bình ở trên. Nếu không có $L^0$ thì theo công thức, $\lvert B \rvert \ge 0$ sẽ là một martingale xuất phát từ $0$, và do đó bằng $0$.

::: check chk:ltim-opening
1. Vì sao $\mathbb{E} L^{\varepsilon}_1 < \sqrt{2/\pi}$ với mọi $\varepsilon > 0$?
2. Dùng tính co giãn $(B_{ct})_t \overset{d}{=} (\sqrt c \, B_t)_t$ để chứng tỏ rằng $L^{\varepsilon}_{c}$ có cùng phân phối với $\sqrt c \, L^{\varepsilon/\sqrt c}_1$. Giới hạn của $\mathbb{E} L^{\varepsilon}_4$ khi $\varepsilon \to 0$ là bao nhiêu?
:::
