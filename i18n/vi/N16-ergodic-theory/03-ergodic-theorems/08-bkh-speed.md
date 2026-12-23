---
title: "Nhanh đến đâu?"
source: content/N16-ergodic-theory/03-ergodic-theorems/08-bkh-speed.md
source_hash: "c416c77a"
translator: agent
reviewed_by: ""
---

Các định lý ergodic nói rằng $A_N f$ có giới hạn. Chúng không nói $N$ phải lớn đến đâu. Trong mục này hệ là ergodic và $\int f \, d\mu = 0$, nên $A_N f \to 0$.

Theo @prop:bkh-coboundary có một $C$ sao cho $\lVert A_N f \rVert_2 \le \frac CN$ với mọi $N$ khi và chỉ khi $f$ là một đối bờ trong $L^2$. Không hàm nào làm tốt hơn.

::: proposition prop:bkh-best-rate (Không có gì nhanh hơn $\frac1N$)
Nếu $f \in L^2(\mu)$ và $N \lVert A_N f \rVert_2 \to 0$, thì $f = 0$ hầu khắp nơi.
:::

::: proof
Theo @eq:bkh-cocycle $S_{N+1} f = f + (S_N f) \circ T$. Vậy $\lVert f \rVert_2 \le \lVert S_{N+1} f \rVert_2 + \lVert S_N f \rVert_2$, và vế phải dần tới $0$.
:::

Bảng sau cho chuẩn của một hàm cơ bản trong mỗi hệ trong bốn hệ của Chương 1. Ở đây $k \ne 0$, và $e_k$ là sóng $e^{2 \pi i k \cdot x}$.

| Hệ | $f$ | $\lVert A_N f \rVert_2$ |
| --- | --- | --- |
| phép quay theo một số vô tỉ $\alpha$ | $e_k$ | $\frac{\lvert \sin \pi N k \alpha \rvert}{N \lvert \sin \pi k \alpha \rvert}$ |
| ánh xạ nhân đôi | $e_k$ | $\frac{1}{\sqrt N}$ |
| ánh xạ con mèo | $e_k$ | $\frac{1}{\sqrt N}$ |
| phép dịch Bernoulli của $(\frac12, \frac12)$ | $x_0 - \frac12$ | $\frac{1}{2 \sqrt N}$ |

Hàng thứ nhất là một tổng cấp số nhân, như trong @eq:erg-rotation-sum. Trong các hàng còn lại, các hàm $f, f \circ T, f \circ T^2, \dots$ trực giao với nhau và có chuẩn bằng nhau. Vậy $\lVert S_N f \rVert_2^2 = N \lVert f \rVert_2^2$. Với các lần tung đồng xu ta còn biết độ lớn tại hầu mọi điểm, theo luật lôgarit lặp (@prop:slaw-lil), mà P3 phát biểu không chứng minh. Đặt $b_N = \sqrt{\frac{\log \log N}{2N}}$. Khi đó $\lvert A_N f \rvert > (1 - \varepsilon) b_N$ với vô hạn $N$, và $\lvert A_N f \rvert < (1 + \varepsilon) b_N$ kể từ một $N$ nào đó.

@fig:bkh-speed so sánh ba trường hợp.

::: figure fig:bkh-speed {fig=n16-bkh-speed width=0.95}
Sai số $\lvert A_N f \rvert$ trên các thang lôgarit, lấy giá trị lớn nhất với $N \le n < 2N$. Phép quay theo $\frac{\sqrt5 - 1}{2}$ với một khoảng có độ dài $\alpha$ (một đối bờ) và một khoảng có độ dài $\frac12$, và các lần tung đồng xu cân đối. Các đường nét đứt có hệ số góc $-1$ và $-\frac12$.
:::

## Không có tốc độ chung cho mọi hàm

Có một dãy $a_N \to 0$, chậm tùy ý, sao cho $\lvert A_N f \rvert \le C_f \, a_N$ với mọi $f$ hay không? Không. Krengel chứng minh rằng điều này đã sai ngay với các hàm liên tục. Ta phát biểu định lý của ông mà không chứng minh.

::: theorem thm:bkh-krengel (Định lý Krengel, phát biểu không chứng minh)
Cho $T$ là một ánh xạ ergodic khả nghịch của $[0, 1]$ bảo toàn độ đo Lebesgue, và cho $a_N > 0$ với $a_N \to 0$. Khi đó có một hàm liên tục $f : [0, 1] \to \mathbb{R}$ sao cho
$$ \limsup_{N \to \infty} \frac{1}{a_N} \Big\lvert A_N f(x) - \int_0^1 f \, dm \Big\rvert = \infty \qquad \text{với hầu mọi } x . $$
:::

Nguồn là [@krengel1978]. Với một phép quay vô tỉ, có một cách dựng trực tiếp, và giới hạn trên là vô hạn tại mỗi điểm (@exr:bkh-no-rate). Lý do thấy được ngay trong bảng. Nếu $k\alpha$ gần một số nguyên, thì $e_k$ hầu như không đổi dọc theo một quỹ đạo, và $A_N e_k$ ở gần $e_k$ trong một thời gian dài. Một tổng các sóng như vậy với các hệ số nhỏ là một hàm liên tục đến muộn tại vô hạn thời điểm.

Vậy một mệnh đề về tốc độ cần có giả thiết về $f$ và về hệ.

## Mọi tần số có chung một tập không

Lấy $\theta \in \mathbb{R}$ và xét các trung bình với một thừa số quay, $\frac1N \sum_{n<N} e^{2 \pi i n \theta} f(T^n x)$. Chúng đo xem các giá trị dọc theo quỹ đạo có chứa tần số $\theta$ hay không. Với một $\theta$ cố định chúng hội tụ hầu khắp nơi. Muốn thấy điều này, hãy áp dụng @thm:bkh-birkhoff cho $F(x, y) = f(x) \, e^{2 \pi i y}$ trên $X \times \mathbb{T}$ với ánh xạ $(x, y) \mapsto (Tx, y + \theta)$, vốn bảo toàn $\mu \times m$. Thừa số $e^{2 \pi i y}$ đưa được ra ngoài các tổng, và giới hạn tồn tại với hầu mọi $x$. Nhưng mỗi $\theta$ có tập không của riêng nó, và các $\theta$ nhiều không đếm được. Định lý sau loại bỏ trở ngại này. Ta phát biểu nó mà không chứng minh.

::: theorem thm:bkh-wiener-wintner (Định lý Wiener-Wintner, phát biểu không chứng minh)
Cho $f \in L^1(\mu)$. Có một tập $X' \in \mathcal{B}$ với $\mu(X') = 1$ sao cho với mỗi $x \in X'$ và mỗi $\theta \in \mathbb{R}$, các trung bình $\frac1N \sum_{n=0}^{N-1} e^{2 \pi i n \theta} f(T^n x)$ hội tụ.
:::

Nguồn là [@wienerwintner1941]. @exr:bkh-wiener-wintner chứng minh định lý này cho ánh xạ nhân đôi.

::: check chk:bkh-speed
1. Cho $f = e_1 + e_2$ trên đường tròn và $T = R_\alpha$ với $\alpha$ vô tỉ. Khi đó $\lVert A_N f \rVert_2$ dần tới $0$ nhanh đến đâu?
2. Với ánh xạ nhân đôi, cho $f = e_2 - e_1$. Tìm $\lVert A_N f \rVert_2$.
3. Một chương trình cho thấy $\lvert A_N f(x) \rvert < 10^{-3}$ với mọi $N$ từ $10^5$ đến $10^6$. Ta biết gì về $N = 10^7$ nếu $\lvert f \rvert \le 1$?
:::
