---
title: "Bài tập"
source: content/N8-fourier-analysis/11-uncertainty/exercises.md
source_hash: "d87bb349"
translator: agent
reviewed_by: ""
---

::: exercise exr:uncp-moved {level=1}
Cho $f(x) = e^{10\pi i x} e^{-\pi (x - 3)^2}$. Tìm các trung bình và các độ phân tán của $f$ và $\hat f$. So sánh hai vế của @eq:uncp-heisenberg và của @eq:uncp-heisenberg-spread.
:::

::: exercise exr:uncp-box {level=1}
Tính biến đổi của $\mathbf{1}_{[-1, 1]}$. Chứng tỏ rằng nó mở rộng được thành một hàm nguyên, và tìm kiểu mũ và các không điểm của nó.
:::

::: exercise exr:uncp-evens {level=1}
Tìm giá của các hàm chỉ thị của $\{0, 2, 4, 6\}$ và của $\{0, 1\}$ trong $\mathbb{Z}/8\mathbb{Z}$ và của các biến đổi của chúng. So sánh các tích với $8$.
:::

::: exercise exr:uncp-triangle {level=2}
Cho $f(x) = \max(0, 1 - |x|)$. Chứng tỏ rằng $\Delta(f) \Delta(\hat f) = \sqrt{\frac65} \cdot \frac{1}{4\pi}$.
:::

::: exercise exr:uncp-hermite-spread {level=2}
Chứng tỏ rằng $\Delta(h_n) \, \Delta(\hat h_n) = \frac{2n + 1}{4\pi}$. Viết $x h_n$ và $h_n'$ theo $C h_n$ và $D h_n$.
:::

::: exercise exr:uncp-type {level=2}
1. Cho $F$ và $G$ có các kiểu mũ $\sigma$ và $\tau$. Chứng tỏ rằng $FG$ có kiểu $\sigma + \tau$, và $F'$ có kiểu $\sigma$.
2. Cho $n \ge 1$. Tìm $M$ nhỏ nhất mà biến đổi của $\big( \frac{\sin \pi x}{\pi x} \big)^n$ bằng $0$ ngoài $[-M, M]$.
:::

::: exercise exr:uncp-dimension {level=2}
Cho $f \in \mathcal{S}(\mathbb{R}^n)$. Chứng tỏ rằng $n \lVert f \rVert_2^2 \le 4\pi \, \lVert |x| f \rVert_2 \, \lVert |\xi| \hat f \rVert_2$, và $e^{-\pi |x|^2}$ cho dấu bằng.
:::

::: exercise exr:uncp-recovery {level=2}
Một tín hiệu $f$ trên $\mathbb{Z}/12\mathbb{Z}$ có nhiều nhất $2$ giá trị khác không.

1. Chứng tỏ rằng $f$ được xác định bởi $\hat f$ nếu hai giá trị bất kỳ của $\hat f$ bị mất.
2. Tìm hai tín hiệu như vậy có các biến đổi chỉ khác nhau tại $k = 0, 4, 8$.
:::

::: exercise exr:uncp-window {level=2}
Cho $f(t) = e^{i\pi c t^2}$ với $c > 0$, và cho $g(t) = (2a)^{1/4} e^{-\pi a t^2}$. Tìm $|V_g f|^2$. Với $a$ nào dải quanh đường thẳng $\xi = cx$ hẹp nhất?
:::

::: exercise exr:uncp-heisenberg-hermite {level=3}
Bài này chứng minh một dạng mạnh hơn của @thm:uncp-heisenberg. Cho $m \ge 0$, và cho $f \in \mathcal{S}(\mathbb{R})$ trực giao với $h_0, \dots, h_{m-1}$. Chứng tỏ rằng $\lVert xf \rVert^2 + \lVert \xi \hat f \rVert^2 \ge \frac{2m + 1}{2\pi} \lVert f \rVert^2$. Khi nào có dấu bằng?
:::

::: exercise exr:uncp-donoho-equality {level=3}
Chứng tỏ phần đảo của @prop:uncp-subgroups: nếu trong @thm:uncp-donoho-stark có dấu bằng, thì $f$ là một bội của một trong các hàm trong mệnh đề.
:::

::: exercise exr:uncp-benedicks {level=3}
Benedicks làm mạnh thêm @prop:uncp-compact-support [@benedicks1985]. Cho $f \in L^1(\mathbb{R})$, và cho $\{f \ne 0\}$ và $\{\hat f \ne 0\}$ có độ đo hữu hạn. Chứng tỏ rằng $f = 0$ hầu khắp nơi.

1. Đưa về trường hợp $\{f \ne 0\}$ có độ đo nhỏ hơn $1$.
2. Với hầu hết mọi $\xi$, chứng tỏ rằng $x \mapsto \sum_{k} f(x + k) e^{-2\pi i (x + k) \xi}$ là một đa thức lượng giác bằng $0$ trên một tập có độ đo dương.
:::

::: exercise exr:uncp-bernstein {level=3}
Chứng minh một dạng của @thm:uncp-paley-wiener không dùng giải tích phức. Cho $f \in L^2(\mathbb{R})$ và $M > 0$. Chứng tỏ rằng $\hat f = 0$ hầu khắp nơi ngoài $[-M, M]$ khi và chỉ khi $\xi^k \hat f \in L^2(\mathbb{R})$ và $\lVert \xi^k \hat f \rVert \le M^k \lVert f \rVert$ với mọi $k \ge 1$. Điều kiện này nói gì về các đạo hàm của $f$?
:::

::: exercise exr:uncp-half-plane {level=3}
Cho $F$ có kiểu mũ $\tau$, với $|F(x)| \le 1$ với $x \in \mathbb{R}$. Chứng tỏ rằng $|F(x + iy)| \le e^{\tau |y|}$ với mọi $x, y$ thực.
:::

::: exercise exr:uncp-hardy-polynomial {level=4 source=hardy1933}
Bài báo của Hardy cho phép các thừa số đa thức. Cho $m \ge 0$ là một số nguyên, và cho $|f(x)| \le K (1 + |x|)^m e^{-\pi x^2}$ và $|\hat f(\xi)| \le K (1 + |\xi|)^m e^{-\pi \xi^2}$. Chứng tỏ rằng $f$ hầu khắp nơi là một đa thức bậc nhiều nhất $m$ nhân với $e^{-\pi x^2}$.
:::

::: exercise exr:uncp-half-line {level=4 source=paleywiener1934}
Cuốn sách của Paley và Wiener xét một nửa đường thẳng. Cho $f \in L^2(\mathbb{R})$. Chứng tỏ rằng $\hat f = 0$ hầu khắp nơi trên $(-\infty, 0)$ khi và chỉ khi có một hàm chỉnh hình $F$ trên nửa mặt phẳng trên với $\sup_{y > 0} \int |F(x + iy)|^2 \, dx < \infty$ và $F(\cdot + iy) \to f$ trong $L^2(\mathbb{R})$ khi $y \to 0$.
:::

::: exercise exr:uncp-compute {level=2 compute=true}
Tính $\Delta(f) \Delta(\hat f)$ bằng @alg:uncp-spreads cho hàm Gauss, $e^{-|x|}$, hàm tam giác của @exr:uncp-triangle và $h_1$. So sánh mỗi giá trị với $\frac{1}{4\pi} = 0.0795775$.
:::

::: exercise exr:uncp-lean {level=2 lean=true}
Phát biểu trong Lean rằng với $\operatorname{Re} b > 0$ biến đổi của $e^{-\pi b x^2}$ là $b^{-1/2} e^{-\pi \xi^2 / b}$. Chứng minh nó từ Mathlib.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một cái trống không có cao độ rõ ràng còn một cây sáo thì có. Dùng @eq:uncp-tone.
- Thảo luận với nhóm của bạn: nguyên lý nào của chương này nói về các trung bình, nguyên lý nào về vô cực, và nguyên lý nào về giá?
- Dạy lại ý chính của Mục 11.3 bằng lời của bạn: vì sao một trị riêng nhỏ nhất cho một bất đẳng thức cho một tích?
- Dự án: ghi âm một giai điệu, tính phổ đồ của nó với một cửa sổ ngắn và với một cửa sổ dài, và đánh dấu những gì mỗi bức tranh cho thấy rõ hơn.
