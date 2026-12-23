---
title: Chồng phổ và độ chính xác
source: content/C1-numerical-analysis/05-trigonometric-fft/02-tgi-aliasing.md
source_hash: "cae20389"
translator: agent
reviewed_by: ""
---

Trong các bộ phim cũ, đôi khi bánh xe ngựa trông như đang quay chậm ngược lại, vì giữa hai hình, bánh xe quay thêm gần đúng một nan hoa. Các mẫu cũng cho cùng hiệu ứng đó. @fig:tgi-aliasing cho thấy $\cos x$ và $\cos 9x$ đi qua cùng 8 điểm.

::: figure fig:tgi-aliasing {fig=c1-tgi-aliasing width=0.95}
Các sóng $\cos x$ (màu đen) và $\cos 9x$ (màu nhấn) trên $[0, 2\pi]$. Tại 8 điểm $x_j = 2\pi j/8$ (các chấm), chúng có cùng giá trị, vì $e^{9ix_j} = e^{ix_j}$. Các mẫu không thể phân biệt hai sóng này.
:::

Vì $9 = 1 + 8$, ta có $e^{9ix_j} = e^{ix_j} \omega^{8j} = e^{ix_j}$. Tổng quát, sóng có tần số $k + mN$ nhận cùng các giá trị tại $N$ điểm như sóng có tần số $k$. Vậy đa thức nội suy của $\cos 9x$ trên 8 điểm là $\cos x$: tần số cao đã mang tên của một tần số thấp. Đây là hiện tượng **chồng phổ**, và nó làm cho $\tilde{c}_k$ gom tất cả các hệ số chính xác có tần số đồng dư với $k$ theo mod $N$.

## Công thức chồng phổ

::: theorem thm:tgi-aliasing (Công thức chồng phổ) {lean="none: Mathlib có chuỗi Fourier, nhưng không có liên hệ của chúng với các hệ số rời rạc của các mẫu"}
Cho $f(x) = \sum_{k \in \mathbb{Z}} c_k e^{ikx}$ với $\sum_k \lvert c_k \rvert < \infty$, và cho $\tilde{c}_k$ là các hệ số rời rạc @eq:tgi-coefficients của các mẫu trên $N$ điểm. Khi đó
$$ \tilde{c}_k = \sum_{m \in \mathbb{Z}} c_{k + mN} . $$ {#eq:tgi-aliasing}
Đa thức nội suy lượng giác $p$ của $f$ thỏa mãn
$$ \lVert f - p \rVert_\infty \le 2 \sum_{\lvert k \rvert \ge N/2} \lvert c_k \rvert . $$ {#eq:tgi-alias-bound}
:::

::: proof
Chuỗi hội tụ tuyệt đối, nên ta có thể đổi thứ tự lấy tổng:
$$ \tilde{c}_k = \frac{1}{N} \sum_{j = 0}^{N - 1} \sum_{l \in \mathbb{Z}} c_l \, \omega^{jl} \omega^{-jk} = \sum_{l \in \mathbb{Z}} c_l \, \frac{1}{N} \sum_{j = 0}^{N - 1} \omega^{j(l - k)} . $$
Tổng bên trong là một tổng hình học. Nó bằng $N$ nếu $l \equiv k \pmod N$, và ngược lại bằng $(\omega^{N(l - k)} - 1)/(\omega^{l - k} - 1) = 0$. Điều này cho @eq:tgi-aliasing.

Với cận, viết $f - p$ thành một chuỗi theo các sóng $e^{ilx}$ và theo dõi từng hệ số chính xác $c_l$. Trước hết lấy $N = 2n + 1$ lẻ. Nếu $\lvert l \rvert \le n$ thì $c_l$ xuất hiện trong $f$ cùng sóng $e^{ilx}$ và trong $\tilde{c}_l$ cùng chính sóng đó, và hai số hạng triệt tiêu nhau. Nếu $\lvert l \rvert > n$ thì $c_l$ xuất hiện một lần trong $f$ và một lần trong $p$, bên trong $\tilde{c}_k$ với $k \equiv l$. Mỗi sóng có môđun 1, nên các số hạng này thêm không quá $2 \lvert c_l \rvert$ vào $\lvert f(x) - p(x) \rvert$. Với $N = 2n$ chẵn, lập luận giống như vậy khi $\lvert l \rvert < n$ và $\lvert l \rvert > n$. Một hệ số với $l \equiv n \pmod N$ xuất hiện trong $\tilde{c}_n$, và $p$ chứa $\tilde{c}_n \cos nx = \tilde{c}_n \cdot \frac{1}{2}(e^{inx} + e^{-inx})$, có môđun không quá $\lvert \tilde{c}_n \rvert$. Vậy một lần nữa $c_l$ thêm không quá $2 \lvert c_l \rvert$. Mọi chỉ số có đóng góp đều có $\lvert l \rvert \ge N/2$.
:::

Vậy đa thức nội suy tốt ngang với phần đuôi của chuỗi Fourier, dù nó chỉ cần các mẫu mà không cần tích phân.

@fig:tgi-coefficients cho thấy các hệ số rời rạc của ba hàm với $N = 64$. Hàm càng trơn thì các hệ số giảm càng nhanh.

::: figure fig:tgi-coefficients {fig=c1-tgi-coefficients width=0.95}
Các hệ số rời rạc $\lvert \tilde{c}_k \rvert$ với $N = 64$ theo $k = 0, \dots, 32$, trên thang lũy thừa của mười: $e^{\sin x}$ (màu đen), $1/(2 - \cos x)$ (màu nhấn) và $\lvert \sin x \rvert$ (các chấm rỗng, chỉ với $k$ chẵn). Các hệ số của $e^{\sin x}$ đạt mức làm tròn gần $10^{-16}$ (nét đứt) khi $k = 14$, các hệ số của $1/(2 - \cos x)$ giảm theo thừa số $2 - \sqrt{3} = 0.268$ mỗi bước, và các hệ số của $\lvert \sin x \rvert$ giảm như $k^{-2}$.
:::

Với $1/(2 - \cos x)$, các hệ số chính xác là $c_k = (2 - \sqrt{3})^{\lvert k \rvert}/\sqrt{3}$, và với $\lvert \sin x \rvert$, chúng là $2/(\pi (1 - k^2))$ với $k$ chẵn. Các hệ số rời rạc khác chúng một lượng bằng phần đuôi được gập lại của @eq:tgi-aliasing.

## Hội tụ cấp số nhân

Tốc độ trong @fig:tgi-coefficients phụ thuộc vào việc hàm còn giải tích đến khoảng cách bao xa từ trục thực. Hàm $1/(2 - \cos z)$ có các cực gần nhất tại nơi $\cos z = 2$, tức là tại $z = \pm i a$ với $a = \log(2 + \sqrt{3}) = 1.317$. Các hệ số của nó giảm như $e^{-a \lvert k \rvert} = (2 - \sqrt{3})^{\lvert k \rvert}$.

::: theorem thm:tgi-geometric (Hội tụ cấp số nhân) {lean="none: chứng minh dời đường lấy tích phân Fourier vào dải giải tích, mà Mathlib không có cho các hệ số Fourier"}
Cho $f$ tuần hoàn chu kỳ $2\pi$ trên $\mathbb{R}$, và giả sử nó mở rộng thành một hàm giải tích trong dải $\lvert \operatorname{Im} z \rvert < a$ với $\lvert f(z) \rvert \le M$ ở đó. Khi đó
$$ \lvert c_k \rvert \le M e^{-a \lvert k \rvert} \qquad (k \in \mathbb{Z}) , $$
và đa thức nội suy lượng giác trên $N$ điểm thỏa mãn
$$ \lVert f - p \rVert_\infty \le \frac{4M \, e^{-aN/2}}{1 - e^{-a}} . $$ {#eq:tgi-geometric}
:::

::: proof
Cận của $c_k$ có được bằng cách dời đường lấy tích phân trong @eq:cip-fourier-coefficient từ khoảng thực $[0, 2\pi]$ sang một đường song song trong dải, theo định lý Cauchy; @exr:tgi-strip thực hiện điều này. Với cận đó, @eq:tgi-alias-bound áp dụng được, và hai phần đuôi $k \ge N/2$ và $k \le -N/2$ cho $\lVert f - p \rVert_\infty \le 4M \sum_{l \ge 0} e^{-a(N/2 + l)}$, đó là @eq:tgi-geometric.
:::

Vậy với một hàm giải tích tuần hoàn, sai số giảm như $e^{-aN/2}$, theo một thừa số cố định với mỗi cặp điểm thêm vào. @fig:tgi-convergence so sánh điều này với một hàm có các điểm gãy.

::: figure fig:tgi-convergence {fig=c1-tgi-convergence width=0.95}
Sai số lớn nhất của đa thức nội suy lượng giác trên $N$ điểm, $N = 4, 6, \dots, 64$, trên thang lũy thừa của mười. Với $1/(2 - \cos x)$ (màu nhấn), nó đi theo đường nét đứt $(2 - \sqrt{3})^{N/2} = e^{-aN/2}$ xuống đến mức làm tròn gần $10^{-15}$, đạt được gần $N = 52$. Với $\lvert \sin x \rvert$ (màu đen), có các điểm gãy tại $0$ và $\pi$, nó chỉ giảm như $1/N$.
:::

Điểm gãy của $\lvert \sin x \rvert$ làm cho $c_k$ giảm như $k^{-2}$, nên phần đuôi trong @eq:tgi-alias-bound có độ lớn $1/N$.

## Công thức hình thang cho hàm tuần hoàn

Hệ số rời rạc thứ không là trung bình của các mẫu, và $2\pi \tilde{c}_0$ là [[trapezoidal-rule|công thức hình thang]] cho $\int_0^{2\pi} f \, dx = 2\pi c_0$. Với một hàm tuần hoàn, hai đầu mút là cùng một điểm, và mọi điểm có trọng số $h = 2\pi/N$. Công thức chồng phổ với $k = 0$ cho ngay sai số của nó.

::: proposition prop:tgi-trapezoid-periodic (Công thức hình thang cho hàm tuần hoàn) {lean="none: chứng minh cần công thức chồng phổ, mà thư viện này chưa phát biểu"}
Đặt $T_N = \frac{2\pi}{N} \sum_{j = 0}^{N - 1} f(x_j)$. Với giả thiết của @thm:tgi-aliasing,
$$ T_N - \int_0^{2\pi} f(x) \, dx = 2\pi \sum_{m \ne 0} c_{mN} . $$
Với giả thiết của @thm:tgi-geometric, $\bigl\lvert T_N - \int_0^{2\pi} f \, dx \bigr\rvert \le 4\pi M/(e^{aN} - 1)$.
:::

::: proof
$T_N = 2\pi \tilde{c}_0 = 2\pi \sum_m c_{mN}$ theo @eq:tgi-aliasing, và số hạng $m = 0$ là tích phân. Với $\lvert c_{mN} \rvert \le M e^{-a \lvert m \rvert N}$, sai số không quá $4\pi M \sum_{m \ge 1} e^{-amN} = 4\pi M/(e^{aN} - 1)$.
:::

So sánh điều này với @thm:trapezoidal-error, định lý cho $O(h^2)$ trên một khoảng. Với $\int_0^{2\pi} dx/(2 - \cos x) = 2\pi/\sqrt{3}$, các sai số với $N = 4, 8, 16$ là $3.8 \cdot 10^{-2}$, $1.9 \cdot 10^{-4}$ và $5.1 \cdot 10^{-9}$, và tại $N = 32$ chỉ còn lại sai số làm tròn. Số hạng $h^2$ trên một khoảng đến từ các đạo hàm tại hai đầu mút, và với một hàm tuần hoàn, nó triệt tiêu. Trefethen và Weideman [@trefethen2014] tổng quan về điều này và nhiều ứng dụng của nó, và Chương 6 quay lại vấn đề này với công thức Euler-Maclaurin.

::: pitfall pit:tgi-not-periodic
Tốc độ cấp số nhân đòi hỏi một hàm tuần hoàn cùng với các đạo hàm của nó. Nếu $f$ trơn trên $[0, 2\pi]$ nhưng $f(0) \ne f(2\pi)$ thì phần mở rộng tuần hoàn của nó có bước nhảy, các hệ số chỉ giảm như $1/k$, và đa thức nội suy vượt quá gần bước nhảy với mọi $N$. Khi đó hãy dùng các điểm Chebyshev như trong @sec:tgi-chebyshev.
:::

::: check chk:tgi-aliasing
1. Trên $N = 8$ điểm, những tần số nào trong $\{-20, \dots, 20\}$ là các bí danh của $k = 3$?
2. Dùng @eq:tgi-aliasing để tìm các hệ số rời rạc của $\cos 9x$ trên 8 điểm.
3. Với $e^{\sin x}$, công thức hình thang với $N = 8$ có sai số $1.3 \cdot 10^{-6}$. Với $N = 12$, sai số vào khoảng bao nhiêu, nếu các hệ số giảm như $1/(2^{k} k!)$?
:::
