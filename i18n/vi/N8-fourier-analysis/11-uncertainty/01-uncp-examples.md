---
title: "Hẹp và rộng"
source: content/N8-fourier-analysis/11-uncertainty/01-uncp-examples.md
source_hash: "3b21569e"
translator: agent
reviewed_by: ""
---

## Phép co giãn

Nếu $g(x) = f(\delta x)$ với $\delta > 0$, thì $\hat g(\xi) = \delta^{-1} \hat f(\xi/\delta)$ (@prop:ftr-rules). Vậy phép co giãn làm một bên hẹp lại theo đúng thừa số làm bên kia rộng ra. Với hàm Gauss đây là tích các độ rộng của @fig:uncp-opening. Nhưng một hàm khác có thể hẹp ở cả hai bên. Để loại trừ điều này, ta cần một cận trên mọi hàm.

Độ rộng theo nghĩa chặt chẽ nhất là độ dài của một khoảng mà ở ngoài nó hàm bằng $0$. Với cách đo này không hàm nào hẹp ở cả hai bên, vì một lý do đến từ giải tích phức.

::: proposition prop:uncp-compact-support (Biến đổi của các hàm có giá compact) {lean="none: Mathlib has no entire extension of the transform of a function with compact support"}
Cho $f \in L^1(\mathbb{R})$ bằng $0$ hầu khắp nơi ngoài $[-R, R]$.

1. Hàm
$$ F(z) = \int_{-R}^{R} f(x) \, e^{-2\pi i x z} \, dx \qquad (z \in \mathbb{C}) $$ {#eq:uncp-extension}
là hàm nguyên, bằng $\hat f$ trên $\mathbb{R}$, và thỏa mãn $|F(\xi + i\eta)| \le e^{2\pi R |\eta|} \lVert f \rVert_1$.
2. Nếu $\hat f$ bằng $0$ trên một tập số thực có một điểm tụ, thì $f = 0$ hầu khắp nơi. Vậy với $f \ne 0$ các hàm $f$ và $\hat f$ không thể cùng có giá compact.
:::

::: proof
Với phần 1, khai triển hàm mũ. Với $z$ cố định các tổng riêng của $\sum_k \frac{(-2\pi i x z)^k}{k!} f(x)$ bị chặn bởi $e^{2\pi R |z|} |f(x)|$, và hàm này khả tích. Theo định lý hội tụ bị trội (@thm:mct-dominated),
$$ F(z) = \sum_{k=0}^{\infty} \frac{(-2\pi i)^k}{k!} \Big( \int_{-R}^R x^k f(x) \, dx \Big) z^k . $$
Chuỗi lũy thừa này hội tụ với mọi $z$, nên $F$ là hàm nguyên. Cận suy ra từ $|e^{-2\pi i x (\xi + i\eta)}| = e^{2\pi x \eta}$.

Với phần 2, $F$ bằng $0$ trên một tập có một điểm tụ, nên $F = 0$ (@thm:cif-identity). Khi đó $\hat f = 0$, và $f = 0$ hầu khắp nơi (@cor:ftr-injective).
:::

Một hàm trong $L^2(\mathbb{R})$ có giá compact nằm trong $L^1(\mathbb{R})$ theo bất đẳng thức Cauchy-Schwarz, nên mệnh đề áp dụng được cho nó. Phần thứ nhất đúng một cách tổng quát hơn. Nếu $e^{c|x|} f$ khả tích với mọi $c > 0$, thì tích phân trên $\mathbb{R}$ thay cho $[-R, R]$ là một hàm nguyên, theo cùng chứng minh ấy với cận $e^{2\pi |z| |x|} |f(x)|$. Ta dùng điều này trong Mục 11.4.

## Một âm ngắn

Một âm có tần số $\nu$ kéo dài trong thời gian $T$ là hàm $f(t) = e^{2\pi i \nu t}$ trên $[-\frac T2, \frac T2]$ và $0$ ở ngoài. Biến đổi của hàm hộp (@ex:ftr-four) và quy tắc điều biến cho
$$ \hat f(\xi) = \frac{\sin \pi T (\xi - \nu)}{\pi (\xi - \nu)} . $$ {#eq:uncp-tone}
Đỉnh chính của nó ở $\nu$, giữa các không điểm $\nu - \frac1T$ và $\nu + \frac1T$. Một âm thuần có một tần số, nhưng một âm có kết thúc thì có một dải tần số rộng khoảng $\frac2T$.

::: example ex:uncp-tone (Một âm 440 héc)
Cho $\nu = 440$ Hz. Nếu âm kéo dài một giây, đỉnh trải từ $439$ đến $441$ Hz. Nếu nó kéo dài một phần trăm giây, đỉnh trải từ $340$ đến $540$ Hz. Khoảng này chứa tần số của vài nốt đàn piano ở mỗi phía, và bạn nghe thấy một tiếng tách hơn là một nốt nhạc.
:::

Mục 11.2 và 11.3 đo độ rộng bằng phương sai, và Mục 11.4 đo bằng tốc độ giảm. Mục 11.5 trở lại với giá compact và chứng minh một phần đảo của phần 1. Mục 11.6 xét các nhóm cyclic hữu hạn, và Mục 11.7 xét thời gian và tần số cùng nhau.

::: check chk:uncp-examples
1. Cho $f$ là hàm chỉ thị của $[0, 1]$. $\hat f$ có thể có bao nhiêu không điểm trong một khoảng bị chặn?
2. Một xung radar kéo dài $1$ micrô giây. Đỉnh chính của biến đổi của nó rộng bao nhiêu?
3. Có một $f \ne 0$ trong $L^1(\mathbb{R})$ có giá compact mà $\hat f(\xi) = 0$ với mọi $\xi > 100$ không?
:::
