---
title: "Các hàm trên đường tròn"
source: content/N8-fourier-analysis/01-fourier-series/02-fser-circle.md
source_hash: "29fa7615"
translator: agent
reviewed_by: ""
---

## Đường tròn và độ đo của nó

Đặt $\mathbb{T} = \mathbb{R} / 2\pi\mathbb{Z}$, tức đường thẳng thực trong đó hai số được đồng nhất khi chúng sai khác một bội của $2\pi$. Ánh xạ $\theta \mapsto e^{i \theta}$ đồng nhất $\mathbb{T}$ với nhóm đường tròn $\{z \in \mathbb{C} : |z| = 1\}$ của N6. Một hàm trên $\mathbb{T}$ cũng chính là một [[periodic-function|hàm số tuần hoàn]] trên $\mathbb{R}$ với chu kỳ $2\pi$, và ta dùng cả hai cách nhìn. @fig:fser-circle vẽ một hàm theo cả hai cách.

::: figure fig:fser-circle {fig=n8-fser-circle width=0.9}
Hàm $f(\theta) = 1 + 0.5 \cos \theta + 0.3 \sin 2\theta$. Trái: trên $[-\pi, \pi]$, nơi hai giá trị ở hai đầu bằng nhau, $f(-\pi) = f(\pi) = 0.5$. Phải: trên đường tròn, vẽ thành bán kính $1 + 0.4 f(\theta)$ theo hướng $e^{i \theta}$. Hai đầu mút của khoảng trở thành một điểm của đường tròn.
:::

Một hàm $f$ trên $\mathbb{T}$ là liên tục khi nó liên tục như một hàm tuần hoàn trên $\mathbb{R}$. Với một hàm trên $[-\pi, \pi]$, điều này đòi hỏi tính liên tục trên khoảng và $f(-\pi) = f(\pi)$. Không gian các hàm liên tục trên $\mathbb{T}$ là $C(\mathbb{T})$, với chuẩn $\lVert f \rVert_\infty = \sup |f|$. Một hàm là $C^k$ trên $\mathbb{T}$ khi thác triển tuần hoàn của nó có $k$ đạo hàm liên tục trên $\mathbb{R}$.

Độ đo trên $\mathbb{T}$ là $d\theta / 2\pi$: một tập $E \subseteq [-\pi, \pi)$ có độ đo $m(E)/2\pi$, nên cả đường tròn có độ đo $1$. Theo @prop:rmk-haar-examples, độ dài cung là một độ đo Haar trên nhóm đường tròn (xem @fig:rmk-haar-circle), và độ đo của ta là độ dài cung chia cho $2\pi$. Vì vậy nó bất biến dưới phép quay. Với tích phân, điều này có nghĩa là mọi khoảng độ dài $2\pi$ đều cho cùng một giá trị:
$$ \frac{1}{2\pi} \int_{a}^{a + 2\pi} f(\theta) \, d\theta = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) \, d\theta , \qquad \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta - a) \, d\theta = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) \, d\theta , $$ {#eq:fser-shift}
với $f$ khả tích trên $[-\pi, \pi]$ và được thác triển với chu kỳ $2\pi$. Với đẳng thức thứ nhất, viết $a = 2\pi k + b$ với $-\pi \le b < \pi$, khi đó tích phân chạy trên $[b, b + 2\pi]$. Phần trên $[\pi, b + 2\pi]$ bằng phần trên $[-\pi, b]$, nhờ phép đổi biến $\theta \mapsto \theta - 2\pi$. Đẳng thức thứ hai suy ra từ đẳng thức thứ nhất nhờ phép đổi biến $\theta \mapsto \theta + a$.

## Các không gian $L^p(\mathbb{T})$

Với $1 \le p < \infty$, $L^p(\mathbb{T})$ là không gian các hàm đo được có chu kỳ $2\pi$ và
$$ \lVert f \rVert_p = \Big( \frac{1}{2\pi} \int_{-\pi}^{\pi} |f(\theta)|^p \, d\theta \Big)^{1/p} < \infty , $$
trong đó các hàm bằng nhau hầu khắp nơi được đồng nhất. $L^\infty(\mathbb{T})$ có cận trên cốt yếu. Xem như các không gian hàm trên $[-\pi, \pi]$, chúng chính là các không gian $L^p[-\pi, \pi]$ của N6. Chỉ có chuẩn mang thừa số $\frac{1}{2\pi}$, nên mỗi không gian là một không gian Banach, và $C(\mathbb{T})$ trù mật trong mỗi không gian khi $p < \infty$.

Vì độ đo có khối lượng $1$, các chuẩn tăng theo $p$ (@prop:lsp-inclusions):
$$ \lVert f \rVert_1 \le \lVert f \rVert_2 \le \lVert f \rVert_\infty . $$
Do đó $L^\infty(\mathbb{T}) \subseteq L^2(\mathbb{T}) \subseteq L^1(\mathbb{T})$. Không gian $L^2(\mathbb{T})$ có tích trong $\langle f, g \rangle = \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{f} g$. Theo @thm:hilb-trig-complete, các hàm $e_n(\theta) = e^{i n \theta}$, $n \in \mathbb{Z}$, lập thành một hệ trực chuẩn đầy đủ của nó.

## Phép tịnh tiến

Với $a \in \mathbb{R}$ và $f$ trên $\mathbb{T}$, bản tịnh tiến $f(\theta - a)$ lại là một hàm trên $\mathbb{T}$. Theo @eq:fser-shift, nó có cùng chuẩn trong mỗi $L^p(\mathbb{T})$.

::: lemma lem:fser-translation (Tính liên tục của phép tịnh tiến trên đường tròn) {lean="none: Mathlib has no continuity of translation in Lp of the circle"}
Cho $1 \le p < \infty$ và $f \in L^p(\mathbb{T})$. Khi đó $\lVert f(\cdot - a) - f \rVert_p \to 0$ khi $a \to 0$.
:::

::: proof
Gọi $F$ là hàm bằng hàm tuần hoàn $f$ trên $[-2\pi, 2\pi]$ và bằng $0$ ở ngoài. Khi đó $F \in L^p(\mathbb{R})$, vì $\int |F|^p = 2 \int_{-\pi}^{\pi} |f|^p$. Cho $|a| \le \pi$. Với $\theta \in [-\pi, \pi]$, điểm $\theta - a$ nằm trong $[-2\pi, 2\pi]$, nên $f(\theta - a) = F(\theta - a)$ và $f(\theta) = F(\theta)$. Với $\tau_h F(x) = F(x + h)$ như ở N6,
$$ \lVert f(\cdot - a) - f \rVert_p^p = \frac{1}{2\pi} \int_{-\pi}^{\pi} |F(\theta - a) - F(\theta)|^p \, d\theta \le \frac{1}{2\pi} \lVert \tau_{-a} F - F \rVert_{L^p(\mathbb{R})}^p . $$
Vế phải dần tới $0$ khi $a \to 0$, theo @prop:lsp-translation.
:::

::: pitfall
Bổ đề sai khi $p = \infty$. Gọi $f$ là sóng vuông và cho $0 < a < \pi$. Trên $(0, a)$, bản tịnh tiến $f(\theta - a)$ bằng $-1$ trong khi $f(\theta) = 1$, nên $\lVert f(\cdot - a) - f \rVert_\infty = 2$ với mọi $a$ như vậy.
:::

::: check chk:fser-circle
1. Trong các hàm $\theta^2$, $e^\theta$, $\cos(\theta / 2)$ và $|\sin \theta|$, cho trên $[-\pi, \pi]$, những hàm nào thác triển được thành hàm liên tục trên $\mathbb{T}$?
2. Tìm $\lVert f \rVert_1$, $\lVert f \rVert_2$ và $\lVert f \rVert_\infty$ cho sóng vuông và cho sóng tam giác $|\theta|$.
3. Với sóng vuông và $0 < a < \pi$, tìm $\lVert f(\cdot - a) - f \rVert_1$. Kiểm tra rằng nó dần tới $0$ khi $a \to 0$.
:::
