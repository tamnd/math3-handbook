---
title: "Đạo hàm và sự hội tụ"
source: content/N7-functional-analysis/12-schwartz-distributions/06-lcvx-derivatives.md
source_hash: "8617103d"
translator: agent
reviewed_by: ""
---

Tích phân từng phần chuyển một đạo hàm sang hàm thử, kèm theo một dấu. Với một phân bố, đây chính là định nghĩa.

::: definition def:lcvx-derivative (Đạo hàm của một phân bố)
Cho $u \in \mathcal{D}'(\Omega)$, và cho $\alpha$ là một đa chỉ số. Khi đó **đạo hàm của phân bố** $u$ cấp $\alpha$ là
$$ \langle \partial^\alpha u , \varphi \rangle = (-1)^{|\alpha|} \langle u , \partial^\alpha \varphi \rangle \qquad (\varphi \in C_c^\infty(\Omega)) . $$ {#eq:lcvx-derivative}
:::

::: lean def:lcvx-derivative
:::

Nếu $|\langle u, \varphi \rangle| \le C p_m(\varphi)$ trên $\mathcal{D}_K$ thì $|\langle \partial^\alpha u, \varphi \rangle| \le C p_{m + |\alpha|}(\varphi)$ ở đó. Vậy mỗi phân bố có đạo hàm mọi cấp, và $\partial^\alpha \partial^\beta u = \partial^{\alpha + \beta} u$. Nếu $g \in C^k(\Omega)$ và $|\alpha| \le k$ thì $\partial^\alpha u_g = u_{\partial^\alpha g}$, theo tích phân từng phần và định lý Fubini.

Trên $\mathbb{R}$, $\langle \delta', \varphi \rangle = - \varphi'(0)$, và nói chung $\langle \partial^\alpha \delta, \varphi \rangle = (-1)^{|\alpha|} \partial^\alpha \varphi(0)$. Vậy theo @prop:lcvx-point-support, một phân bố có giá tại $0$ là một tổng hữu hạn $\sum_{|\alpha| \le m} (-1)^{|\alpha|} c_\alpha \, \partial^\alpha \delta$.

## Bước nhảy, điểm gãy và lôgarit

Cho $H = \mathbf{1}_{(0, \infty)}$ là hàm Heaviside trên $\mathbb{R}$.

::: proposition prop:lcvx-heaviside (Ba đạo hàm trên đường thẳng)
1. $H' = \delta$.
2. $\big( \frac12 |x| \big)' = \frac12 \operatorname{sign} x$ và $\big( \frac12 |x| \big)'' = \delta$.
3. $(\log |x|)' = \operatorname{pv} \frac{1}{x}$.
:::

::: proof
Phần 1. $\langle H', \varphi \rangle = - \int_0^\infty \varphi'(x) \, dx = \varphi(0)$.

Phần 2. Tích phân từng phần trên mỗi nửa đường thẳng. Các số hạng biên triệt tiêu, tại $0$ là nhờ nhân tử $x$:
$$ - \int_0^\infty \frac{x}{2} \varphi'(x) \, dx = \int_0^\infty \frac12 \varphi(x) \, dx , \qquad - \int_{-\infty}^0 \frac{-x}{2} \varphi'(x) \, dx = - \int_{-\infty}^0 \frac12 \varphi(x) \, dx . $$
Vậy $(\frac12 |x|)' = \frac12 \operatorname{sign} x = H - \frac12$, và phần 1 cho $(\frac12 |x|)'' = H' = \delta$.

Phần 3. Hàm $\log |x|$ khả tích địa phương, nên theo hội tụ bị trội
$$ \langle (\log |x|)', \varphi \rangle = - \int \log |x| \, \varphi'(x) \, dx = - \lim_{\varepsilon \to 0} \int_{|x| \ge \varepsilon} \log |x| \, \varphi'(x) \, dx . $$
Tích phân từng phần trên $[\varepsilon, \infty)$ và trên $(-\infty, -\varepsilon]$ cho
$$ - \int_{|x| \ge \varepsilon} \log |x| \, \varphi'(x) \, dx = \log \varepsilon \, \big( \varphi(\varepsilon) - \varphi(-\varepsilon) \big) + \int_{|x| \ge \varepsilon} \frac{\varphi(x)}{x} \, dx . $$
Số hạng thứ nhất không vượt quá $2 \varepsilon |\log \varepsilon| \sup |\varphi'|$, và đại lượng này tiến tới $0$. Số hạng thứ hai tiến tới $\langle \operatorname{pv} \frac1x, \varphi \rangle$.
:::

::: lean prop:lcvx-heaviside
:::

Phần 2 lại là @eq:lcvx-corner. Đạo hàm thấy một bước nhảy như một delta, và thấy một điểm gãy như một bước nhảy của đạo hàm (@exr:lcvx-jump).

## Phép nhân với hàm trơn

Cho $a \in C^\infty(\Omega)$ và $u \in \mathcal{D}'(\Omega)$. Tích của chúng là
$$ \langle a u , \varphi \rangle = \langle u , a \varphi \rangle . $$
Nó là một phân bố, vì $p_m(a \varphi) \le c \, p_m(\varphi)$ trên $\mathcal{D}_K$ theo quy tắc Leibniz. Với $u = u_g$, nó là $a g$. Quy tắc Leibniz đúng:
$$ \langle \partial_j (a u), \varphi \rangle = - \langle u, a \, \partial_j \varphi \rangle = - \langle u, \partial_j (a \varphi) - (\partial_j a) \varphi \rangle = \langle a \, \partial_j u + (\partial_j a) u , \varphi \rangle . $$
Với delta, $a \delta = a(0) \delta$. Hai phân bố nói chung không có tích: $(n \mathbf{1}_{[0, 1/n]})^2$ không có giới hạn.

## Sự hội tụ của các phân bố

Một dãy $u_j \in \mathcal{D}'(\Omega)$ hội tụ tới $u$ nếu $\langle u_j, \varphi \rangle \to \langle u, \varphi \rangle$ với mỗi hàm thử $\varphi$. Đây là **sự hội tụ của các phân bố**. Hai điều sau làm cho nó dễ dùng.

1. Nếu $u_j \to u$ thì $\partial^\alpha u_j \to \partial^\alpha u$ với mỗi $\alpha$, theo @eq:lcvx-derivative với $\partial^\alpha \varphi$ thay cho $\varphi$.
2. Nếu $\langle u_j, \varphi \rangle$ hội tụ với mỗi $\varphi$ thì các giới hạn xác định một phân bố, theo phần 2 của @thm:lcvx-frechet-baire trên mỗi không gian Fréchet $\mathcal{D}_K$, với $Y = \mathbb{C}$.

Vậy có thể lấy đạo hàm từng số hạng của một chuỗi phân bố hội tụ, không cần điều kiện hội tụ đều nào.

::: proposition prop:lcvx-limits (Hai giới hạn)
Trên $\mathbb{R}$, khi $n \to \infty$:

1. $\sin(n x) \to 0$ trong $\mathcal{D}'(\mathbb{R})$;
2. $n \mathbf{1}_{[0, 1/n]} \to \delta$ trong $\mathcal{D}'(\mathbb{R})$.
:::

::: proof
Phần 1. Tích phân từng phần cho
$$ \Big| \int \sin(n x) \, \varphi(x) \, dx \Big| = \Big| \frac1n \int \cos(n x) \, \varphi'(x) \, dx \Big| \le \frac1n \int |\varphi'| \, dx , $$
và nó tiến tới $0$.

Phần 2. Vì $n \int_0^{1/n} dx = 1$,
$$ \Big| n \int_0^{1/n} \varphi(x) \, dx - \varphi(0) \Big| \le n \int_0^{1/n} |\varphi(x) - \varphi(0)| \, dx \le \sup_{0 \le x \le 1/n} |\varphi(x) - \varphi(0)| , $$
và nó tiến tới $0$ vì $\varphi$ liên tục.
:::

::: lean prop:lcvx-limits
:::

@fig:lcvx-delta minh họa phần 2 và các hàm Gauss có độ rộng co lại (@exr:lcvx-approx-identity). @fig:lcvx-sin minh họa phần 1: $\sin(n x)$ chỉ hội tụ tại các bội của $\pi$, vậy mà các giá trị ghép cặp tiến tới $0$.

::: figure fig:lcvx-delta {fig=n7-lcvx-delta width=0.95}
Trái: các hàm $n \mathbf{1}_{[0, 1/n]}$ với $n = 1$, $4$ và $16$, mỗi hàm có diện tích $1$. Phải: các hàm Gauss $e^{-x^2/(2 s^2)} / (s \sqrt{2 \pi})$ với $s = 1$, $0.3$ và $0.1$.
:::

::: figure fig:lcvx-sin {fig=n7-lcvx-sin width=0.95}
Trái: tích $\sin(20 x) \, \varphi(x)$ với một hàm thử $\varphi$, cùng $\pm \varphi$ là các đường bao nét đứt. Phải: giá trị ghép cặp $\int \sin(n x) \, \varphi(x) \, dx$ với $n = 1, \dots, 30$.
:::

## Lược Dirac

Các delta tại các điểm $2 \pi k$, $k \in \mathbb{Z}$, cộng lại thành một phân bố $\sum_k \delta_{2 \pi k}$, vì một hàm thử chỉ gặp hữu hạn điểm trong số đó. Nó là một giới hạn của các đa thức lượng giác:
$$ \frac{1}{2 \pi} \sum_{|k| \le N} e^{i k x} \to \sum_{k \in \mathbb{Z}} \delta_{2 \pi k} \qquad \text{trong } \mathcal{D}'(\mathbb{R}) \text{ khi } N \to \infty . $$ {#eq:lcvx-comb}
Ta phát biểu điều này mà không chứng minh. Khi ghép cặp với $\varphi$, nó là công thức tổng Poisson $\sum_k \varphi(2 \pi k) = \frac{1}{2 \pi} \sum_k \int \varphi(x) e^{i k x} \, dx$, được N8 chứng minh. @fig:lcvx-comb cho thấy các tổng riêng. Chúng lớn dần tại các điểm $2 \pi k$ và dao động ở giữa các điểm đó.

::: figure fig:lcvx-comb {fig=n7-lcvx-comb width=0.95}
Các tổng riêng $\frac{1}{2 \pi} \sum_{|k| \le N} e^{i k x}$ với $N = 3$ và $N = 10$ trên $[-8, 8]$. Các đỉnh tại $0$ và $\pm 2 \pi$ có chiều cao $(2 N + 1)/(2 \pi)$.
:::

::: check chk:lcvx-derivatives
1. Tính $\langle \delta'', \varphi \rangle$ và $\langle x \delta'', \varphi \rangle$. Viết $x \delta''$ qua $\delta'$.
2. Tìm đạo hàm cấp hai của $|x|$ trên $\mathbb{R}$ theo nghĩa phân bố.
3. Dãy $\cos(n x)$ có hội tụ trong $\mathcal{D}'(\mathbb{R})$ không? Dãy $n \cos(n x)$ thì sao?
:::
