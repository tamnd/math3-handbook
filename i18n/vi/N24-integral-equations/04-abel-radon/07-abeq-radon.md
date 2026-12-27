---
title: "Công thức Radon"
source: content/N24-integral-equations/04-abel-radon/07-abeq-radon.md
source_hash: "a2ee30b5"
translator: agent
reviewed_by: ""
---

Bây giờ cho $f$ là một hàm trơn bất kỳ trên mặt phẳng, và cho $x$ là một điểm. Có thể tìm $f(x)$ từ các tích phân của $f$ trên các đường thẳng không? Johann Radon trả lời câu hỏi này năm 1917 nhờ thêm một ý tưởng: quay $f$ quanh $x$ và lấy trung bình. Trung bình này là một hàm xuyên tâm với tâm $x$, và giá trị của nó ở tâm vẫn là $f(x)$.

Với một hàm $f$ liên tục có giá compact, đặt
$$ F_x(q) = \frac{1}{2\pi} \int_0^{2\pi} Rf(\varphi, x \cdot \theta + q) \, d\varphi , \qquad q \ge 0 . $$ {#eq:abeq-tangent-mean}
Đường thẳng có các tham số $\varphi$ và $x \cdot \theta + q$ vuông góc với $\theta$ và đi qua $x + q\theta$. Vậy đường thẳng này tiếp xúc với đường tròn tâm $x$ bán kính $q$, và $F_x(q)$ là trung bình của các tích phân trên mọi đường thẳng ở khoảng cách $q$ đến $x$ (@fig:abeq-tangents).

::: figure fig:abeq-tangents {fig=n24-abeq-tangents width=0.62}
Các đường thẳng ở cùng một khoảng cách $q$ đến điểm $x$. Số $F_x(q)$ là trung bình của các tích phân của $f$ trên mọi đường thẳng như vậy. Miền tô đậm là tập mà trên đó $f$ khác 0.
:::

::: theorem thm:abeq-radon (Công thức nghịch đảo Radon) {lean="none: Mathlib không có biến đổi Radon"}
Cho $f \in C^2(\mathbb{R}^2)$ có giá compact. Với mọi $x \in \mathbb{R}^2$, hàm $F_x$ thuộc $C^1[0, \infty)$, và
$$ f(x) = - \frac1\pi \int_0^\infty \frac{F_x'(q)}{q} \, dq . $$ {#eq:abeq-radon}
Tích phân này hội tụ tuyệt đối.
:::

Đây là **công thức nghịch đảo Radon**. Chứng minh chỉ dùng điều kiện $f$ thuộc $C^1$.

::: proof
Gọi $M(r) = \frac{1}{2\pi} \int_0^{2\pi} f \big( x + r (\cos \psi, \sin \psi) \big) \, d\psi$ là trung bình của $f$ trên đường tròn tâm $x$ bán kính $r$. Ta được phép lấy đạo hàm dưới dấu tích phân, vì các đạo hàm của $f$ liên tục và có giá compact. Vậy $M \in C^1[0, \infty)$, $M(0) = f(x)$, và $M(r) = 0$ với $r$ lớn.

Ta khẳng định rằng $F_x$ là biến đổi theo đường thẳng của $M$. Các điểm của đường thẳng trong @eq:abeq-tangent-mean là $x + q\theta + t\theta^\perp$ với $t \in \mathbb{R}$. Ta có $q\theta + t\theta^\perp = r \big( \cos(\varphi + \psi), \sin(\varphi + \psi) \big)$ với $r = \sqrt{q^2 + t^2}$ và một góc $\psi$ phụ thuộc vào $q$ và $t$ nhưng không phụ thuộc vào $\varphi$. Hàm $f$ bị chặn và có giá compact, nên định lý Fubini cho
$$ F_x(q) = \int_{-\infty}^\infty \frac{1}{2\pi} \int_0^{2\pi} f \big( x + r (\cos(\varphi + \psi), \sin(\varphi + \psi)) \big) \, d\varphi \, dt = \int_{-\infty}^\infty M \big( \sqrt{q^2 + t^2} \big) \, dt . $$
Trong tích phân bên trong, ta đã thay $\varphi + \psi$ bằng $\varphi$. Ta được phép làm như vậy với một hàm có chu kỳ $2\pi$. Vậy $F_x$ là biến đổi theo đường thẳng của $M$. Theo phần 1 của @thm:abeq-radial-inversion, hàm $F_x$ thuộc $C^1[0, \infty)$, và $\frac{F_x'(q)}{q}$ khả tích. Theo @eq:abeq-center, $M(0) = -\frac1\pi \int_0^\infty \frac{F_x'(q)}{q} \, dq$.
:::

Công thức cho biết cách tính. Lấy trung bình trên mọi đường thẳng ở mỗi khoảng cách $q$ đến $x$, rồi cộng các độ giảm của trung bình này từ $q$ đến $q + dq$ với trọng số $\frac{1}{\pi q}$. Khi tính bằng số, đây là một tổng ngắn.

::: algorithm alg:abeq-radon (Giá trị tại một điểm)
Đầu vào: `mean[j]`, trung bình $F_x(jd)$ với $j = 0, 1, \dots$ và một bước $d$. Phần tử cuối cùng phải bằng 0. Đầu ra: một xấp xỉ của $f(x)$. Trên mỗi bước, thừa số $\frac1q$ được thay bằng giá trị của nó ở điểm giữa. Đó là hàm `Radon` của `examples/N24/abel`, và `Tangents` tính các trung bình.

```go file=examples/N24/abel/abel.go region=radon
sum := 0.0
for j := 0; j+1 < len(mean); j++ {
    q := (float64(j) + 0.5) * d
    sum -= (mean[j+1] - mean[j]) / q
}
return sum / math.Pi
```
:::

::: example ex:abeq-radon-point (Một điểm không phải là tâm)
Cho $f(x) = (1 - |x|^2)^3$ với $|x| \le 1$ và bằng 0 ở ngoài. Hàm này thuộc $C^2$, và $Rf(\varphi, p) = \frac{32}{35} (1 - p^2)^{7/2}$ với $|p| \le 1$ theo @eq:abeq-radial-powers. Ta tính $f$ tại $x = (\frac12, 0)$, ở đó giá trị chính xác là $(\frac34)^3 = 0.421875$. Đường thẳng có góc $\varphi$ và ở khoảng cách $q$ đến $x$ có $p = \frac12 \cos \varphi + q$. Các trung bình như sau.

| $q$ | 0 | 0.25 | 0.5 | 0.75 | 1 | 1.25 | 1.5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $F_x(q)$ | 0.5985 | 0.5468 | 0.4120 | 0.2300 | 0.0754 | 0.0074 | 0 |

Với các bước $d = 0.1$, $0.05$ và $0.025$, chương trình cho $0.420940$, $0.421641$ và $0.421816$. Trong tổng cuối cùng, các đường thẳng có $q < \frac12$ chỉ đóng góp $0.2494$ trong giá trị $0.4218$. Phần còn lại đến từ các đường thẳng cách xa $x$ hơn.
:::

::: example ex:abeq-interior (Các đường thẳng ở gần một điểm không đủ)
Cho $0 < \varepsilon < b$. Có một hàm xuyên tâm $f$ trong $C^1(\mathbb{R}^2)$ với $f(x) = 0$ khi $|x| \ge b$, sao cho tích phân trên mỗi đường thẳng ở khoảng cách nhỏ hơn $\varepsilon$ đến 0 bằng 0, mà vẫn có $f(0) \ne 0$.

Để tìm hàm này, ta chọn biến đổi theo đường thẳng trước. Cho $F \ge 0$ là một hàm trong $C^2[0, \infty)$, dương với $\varepsilon < p < b$ và bằng 0 ở những chỗ khác, chẳng hạn $F(p) = (p - \varepsilon)^3 (b - p)^3$ trên khoảng đó. Theo biến $t$ của @eq:abeq-outside, $G$ thuộc $C^2[0, b^2]$, và $G$ cùng với $G'$ bằng 0 tại 0. Theo @cor:abeq-smooth-data, hàm $u = \frac{1}{\sqrt\pi} J^{1/2} G'$ thỏa mãn phương trình Abel với vế phải $G$. Vì $G'(0) = 0$, ta có $G' = J^1 G''$ và $u = \frac{1}{\sqrt\pi} J^1 J^{1/2} G''$, nên $u \in C^1[0, b^2]$ và $u(0) = u'(0) = 0$. Đặt $f(x) = u(b^2 - |x|^2)$ với $|x| \le b$ và $f(x) = 0$ ở ngoài. Đây là một hàm trong $C^1(\mathbb{R}^2)$, và biến đổi theo đường thẳng của nó là $F$. Theo @eq:abeq-center và tích phân từng phần,
$$ f(0) = - \frac1\pi \int_\varepsilon^b \frac{F'(p)}{p} \, dp = - \frac1\pi \int_\varepsilon^b \frac{F(p)}{p^2} \, dp < 0 . $$

Trong y học, đây là bài toán miền trong: các tia đi qua một vùng nhỏ của cơ thể không xác định mật độ trong vùng này. Cũng cần đến các tia không đi qua vùng đó.
:::

::: check chk:abeq-radon
1. Dùng @eq:abeq-center cho $f(x) = e^{-\pi |x|^2}$ và tính $f(0)$ từ biến đổi theo đường thẳng của hàm này. Hàm này không có giá compact, nhưng công thức cũng đúng với nó.
2. Cho $f(x) = 0$ với $|x| \ge b$. Với những $q$ nào thì chắc chắn $F_x(q) = 0$?
3. Cho $f$ là hàm bằng 1 trên hình tròn $|x| < 1$ và bằng 0 ở ngoài, và cho $|x| > 1$. Khi đó $f(x) = 0$. $F_x'(q)$ có giữ nguyên một dấu không? Vì sao tích phân trong @eq:abeq-radon có thể bằng 0?
:::
