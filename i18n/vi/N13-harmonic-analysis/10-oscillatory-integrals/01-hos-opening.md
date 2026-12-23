---
title: "Những sóng triệt tiêu nhau"
source: content/N13-harmonic-analysis/10-oscillatory-integrals/01-hos-opening.md
source_hash: "592fff43"
translator: agent
reviewed_by: ""
---

## Hai tích phân

Ta so sánh hai pha trên $[-1, 1]$. Pha thứ nhất là $x$:
$$ \int_{-1}^1 e^{i\lambda x} \, dx = \frac{2 \sin\lambda}{\lambda} . $$ {#eq:hos-linear}
Sóng có bước sóng $\frac{2\pi}{\lambda}$ ở mọi nơi, và mỗi sóng trọn vẹn có tích phân $0$. Chỉ còn lại hai đầu của khoảng, và chúng cho độ lớn $\frac1\lambda$.

Với pha $x^2$ đặt $F(u) = \int_0^u e^{it^2} \, dt$. Phép đổi biến $t = \sqrt\lambda \, x$ cho
$$ I(\lambda) = \int_{-1}^1 e^{i\lambda x^2} \, dx = \frac{2}{\sqrt\lambda} \, F(\sqrt\lambda) . $$ {#eq:hos-fresnel}
Vậy ta phải biết $F(u)$ với $u$ lớn. Ta lấy tích phân từng phần, như trong cả chương này. Với $0 < u < v$
$$ \int_u^v e^{it^2} \, dt = \int_u^v \frac{1}{2it} \, \frac{d}{dt} \big( e^{it^2} \big) \, dt = \Big[ \frac{e^{it^2}}{2it} \Big]_u^v + \int_u^v \frac{e^{it^2}}{2it^2} \, dt . $$
Môđun của vế phải không quá $\frac{1}{2u} + \frac{1}{2v} + \frac12 \big( \frac1u - \frac1v \big) = \frac1u$. Vậy $F(v)$ có giới hạn $F(\infty)$ khi $v \to \infty$, và $|F(\infty) - F(u)| \le \frac1u$. Theo @prop:res-fresnel giới hạn đó là $\sqrt{\frac\pi8} \, (1 + i) = \frac{\sqrt\pi}{2} \, e^{i\pi/4}$. Ta đã chứng minh
$$ \big| I(\lambda) - \sqrt{\pi/\lambda} \, e^{i\pi/4} \big| \le \frac2\lambda \qquad (\lambda > 0) . $$ {#eq:hos-fresnel-size}

Độ lớn $\lambda^{-1/2}$ lớn hơn $\frac1\lambda$ rất nhiều. @fig:hos-cancel cho thấy lý do. Tại $x = 0$ pha $x^2$ có đạo hàm $0$, nên ở đó sóng dài. Với $|x| \le \lambda^{-1/2}$ pha $\lambda x^2$ thay đổi không quá $1$. Ra xa hơn, các sóng trở nên ngắn và triệt tiêu nhau.

::: figure fig:hos-cancel {fig=n13-hos-cancel width=0.9}
Phần thực của $e^{i\lambda x^2}$ trên $[-1, 1]$ với $\lambda = 50$. Trong vùng $|x| \le \lambda^{-1/2} = 0.141$ (tô màu) pha thay đổi không quá $1$. Ở ngoài vùng này các sóng dương và các sóng âm triệt tiêu nhau.
:::

::: example ex:hos-size (Các độ lớn)
Với $\lambda = 100$ số hạng chính của @eq:hos-fresnel-size có môđun $\sqrt{\frac{\pi}{100}} = 0.1772$. Tích phân trong @eq:hos-linear có môđun $0.0101$. Với pha $x^k$, trong đó $k \ge 2$, vùng mà $\lambda |x|^k \le 1$ có độ dài $2 \lambda^{-1/k}$, và tích phân có cấp này (@exr:hos-quartic với $k = 4$).
:::

## Những tích phân chỉ hội tụ theo nghĩa giới hạn

Môđun của $e^{it^2}$ là $1$, nên hàm này không khả tích trên $\mathbb{R}$. Số $F(\infty)$ là một *tích phân suy rộng*, tức là giới hạn của các tích phân trên những khoảng hữu hạn. Tương tự
$$ \int_{-\infty}^\infty e^{i\lambda x^2} \, dx = \lim_{u, v \to \infty} \int_{-u}^v e^{i\lambda x^2} \, dx = \sqrt{\pi/\lambda} \, e^{i\pi/4} . $$ {#eq:hos-improper}
Những định lý như định lý hội tụ bị trội không đúng cho các tích phân suy rộng. Vì vậy ta chứng minh trên các khoảng hữu hạn những cận không phụ thuộc vào khoảng, và cuối cùng mới lấy giới hạn. Nếu còn có $\lambda \to \infty$, thì giới hạn theo khoảng được lấy trước, với $\lambda$ cố định.

::: check chk:hos-opening
1. Với những $x$ nào thì pha $\lambda x^2$ khác giá trị của nó tại $x = 1$ không quá $1$, khi $\lambda$ lớn?
2. Dùng @eq:hos-improper để tìm $\int_{-\infty}^\infty e^{i\lambda (x^2 + 2x)} \, dx$ dưới dạng một tích phân suy rộng.
3. Vì sao @eq:hos-fresnel-size không nói gì khi $\lambda$ nhỏ?
:::
