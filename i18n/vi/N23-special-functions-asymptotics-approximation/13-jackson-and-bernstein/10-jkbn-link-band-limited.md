---
title: "Liên kết: các hàm có phổ bị chặn"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/10-jkbn-link-band-limited.md
source_hash: "78bf65fc"
translator: agent
reviewed_by: ""
---

## Đạo hàm viết thành một tổng các giá trị {#sec:jkbn-link-line link=N13}

Mục này cần N13. Một đa thức lượng giác bậc $n$ là một tổng của các sóng $e^{ikt}$ với $|k| \le n$. Trên $\mathbb{R}$, các sóng $e^{2\pi i x \xi}$ với mọi số thực $\xi$ trong $[-R, R]$ thay cho các sóng đó. Bậc có ý nghĩa của tần số lớn nhất, và $n$ tương ứng với $2\pi R$. N13 chứng minh một [[bernstein-inequality-band|bất đẳng thức Bernstein]] cho các hàm như vậy với một hằng số nào đó (@prop:hlp-bernstein). Công thức M. Riesz cũng có một dạng trên đường thẳng, và dạng này cho hằng số tốt nhất đối với chuẩn max.

::: proposition prop:jkbn-line (Bất đẳng thức Bernstein trên đường thẳng) {lean="none: Mathlib không có bất đẳng thức như vậy; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $R > 0$ và $\sigma = 2\pi R$, cho $g \in L^1([-R, R])$, và đặt $f(x) = \int_{-R}^R g(\xi) \, e^{2\pi i x \xi} \, d\xi$. Khi đó với mọi số thực $x$
$$ f'(x) = \frac{4\sigma}{\pi^2} \sum_{k \in \mathbb{Z}} \frac{(-1)^k}{(2k+1)^2} \, f \Big( x + \frac{(2k+1)\pi}{2\sigma} \Big) , $$ {#eq:jkbn-line}
và $\lVert f' \rVert_\infty \le 2\pi R \, \lVert f \rVert_\infty$.
:::

::: proof
Sóng tam giác có chu kỳ $4\sigma$ và bằng $u$ khi $|u| \le \sigma$ có chuỗi Fourier
$$ u = \frac{8\sigma}{\pi^2} \sum_{k=0}^\infty \frac{(-1)^k}{(2k+1)^2} \sin \frac{(2k+1) \pi u}{2\sigma} \qquad (|u| \le \sigma) . $$
Ta viết hàm sin bằng hai hàm mũ và ghép các số hạng ứng với $k$ và $-k-1$:
$$ iu = \frac{4\sigma}{\pi^2} \sum_{k \in \mathbb{Z}} \frac{(-1)^k}{(2k+1)^2} \, e^{iu (2k+1) \pi / (2\sigma)} \qquad (|u| \le \sigma) . $$
Ta đặt $u = 2\pi\xi$, nhân với $g(\xi) e^{2\pi i x \xi}$ rồi lấy tích phân trên $[-R, R]$. Chuỗi hội tụ đều theo $\xi$, nên ta có thể lấy tích phân từng số hạng. Vế trái là $f'(x)$. Tổng các giá trị tuyệt đối của các thừa số là $\frac{4\sigma}{\pi^2} \cdot 2 \cdot \frac{\pi^2}{8} = \sigma$, và từ đó có cận.
:::

Cũng chứng minh này dùng được nếu $f$ là một tổng hữu hạn các sóng $c_\xi e^{2\pi i x \xi}$ với $|\xi| \le R$. Với $f(x) = \sin 2\pi R x$ thì có dấu bằng. Đối với một đa thức lượng giác bậc $n$ ta có $R = \frac{n}{2\pi}$, và cận là $n \lVert T \rVert$ như trong @thm:jkbn-bernstein. Khi đó các điểm $\frac{(2k+1)\pi}{2n}$ trong @eq:jkbn-line là các điểm $t_k$ của @eq:jkbn-riesz, lặp lại với chu kỳ $2\pi$.

::: example ex:jkbn-sound (Một tín hiệu âm thanh)
Giả sử một tín hiệu không có tần số nào trên $R = 4000$ Hz và các giá trị của nó luôn nằm trong $[-1, 1]$. Khi đó tín hiệu thay đổi nhiều nhất là $2\pi R = 25133$ mỗi giây. Trong $\frac{1}{100000}$ giây, tín hiệu thay đổi nhiều nhất là $0.252$.
:::

Lý thuyết xấp xỉ cũng có một phiên bản trên đường thẳng. Ở đó các hàm có phổ trong $[-R, R]$ thay cho $\mathcal{T}_n$, và các khối của @lem:jkbn-blocks trở thành các mảnh của Littlewood và Paley trong N13. Không phần nào về sau phụ thuộc vào mục này.

::: check chk:jkbn-link
1. Trong @eq:jkbn-line, hai giá trị nào của $f$ có các thừa số lớn nhất, và các thừa số này lớn bao nhiêu?
2. Đại lượng nào thay cho tổng $\sum w_k = n$ của @thm:jkbn-riesz?
:::
