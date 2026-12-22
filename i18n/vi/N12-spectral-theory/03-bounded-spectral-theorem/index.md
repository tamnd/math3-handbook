---
title: "Định lý phổ cho toán tử tự liên hợp bị chặn"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/index.md
source_hash: "ba48250e"
translator: agent
reviewed_by: ""
---

Một ma trận tự liên hợp là đường chéo trong một cơ sở trực chuẩn gồm các vectơ riêng, và N7 đã mở rộng điều này cho các toán tử tự liên hợp compact (@thm:cst-spectral). Toán tử nhân $M_x$ trên $L^2[0, 1]$ là tự liên hợp và hoàn toàn không có vectơ riêng. Dù vậy, nó đường chéo hết mức mà một toán tử có thể: nó nhân với số $x$ tại mỗi điểm $x$. Toán tử Laplace rời rạc trên $\ell^2(\mathbb{Z})$ cũng không có vectơ riêng, và một chuỗi Fourier biến nó thành một phép nhân (@fig:spbd-opening).

::: figure fig:spbd-opening {fig=n12-spbd-opening width=0.95}
(a) Hàm $2 - 2 \cos \theta$ trên $[-\pi, \pi]$. (b) Biểu đồ tần suất các giá trị của nó tại $20000$ điểm $\theta$ cách đều, so với mật độ arcsin $1 / (\pi \sqrt{\lambda (4 - \lambda)})$. Các giá trị dồn lại ở $0$ và $4$, nơi đồ thị phẳng.
:::

Chương này chứng minh rằng mọi toán tử tự liên hợp bị chặn đều thuộc loại này. Nó mở rộng phép tính hàm liên tục của N7 cho các hàm Borel bị chặn, viết $A = \int \lambda \, dE(\lambda)$ với một độ đo $E$ có các giá trị là phép chiếu trực giao, và chỉ ra rằng $A$ tương đương unita với một toán tử nhân. Sau đó, độ đo phổ của các vectơ chia phổ thành một phần điểm thuần túy, một phần liên tục tuyệt đối và một phần kỳ dị liên tục. Các mục cuối xét các toán tử chuẩn tắc và unita, và tính các độ đo phổ bằng quá trình Lanczos.

## Mục tiêu

Sau chương này bạn có thể:

- tính độ đo phổ của một vectơ, với các ma trận, các toán tử nhân và toán tử Laplace rời rạc;
- định nghĩa $f(A)$ với một hàm Borel bị chặn $f$ và dùng các quy tắc của nó, kể cả các giới hạn mạnh;
- phát biểu và chứng minh định lý phổ ở dạng giá trị phép chiếu và ở dạng nhân;
- tách một không gian Hilbert thành các phần điểm thuần túy, liên tục tuyệt đối và kỳ dị liên tục của một toán tử, và tìm ba phổ tương ứng;
- mở rộng định lý cho các toán tử chuẩn tắc và unita, và tìm bốn phép chiếu phổ của phép biến đổi Fourier;
- tính các mômen và các công thức Gauss của một độ đo phổ bằng quá trình Lanczos.

## Kiến thức cần có

Từ N7 bạn cần phép tính hàm liên tục và các hệ quả của nó (@thm:gelf-functional-calculus, @prop:gelf-spectral-mapping, @prop:gelf-square-root), phổ của một toán tử tự liên hợp và của một toán tử chuẩn tắc (@thm:sptr-self-adjoint, @thm:sptr-normal-radius). Bạn cũng cần toán tử nhân $M$ (@prop:sptr-multiplication) và định lý Riesz-Fréchet (@thm:hilb-riesz-frechet). Từ N6 bạn cần định lý biểu diễn Riesz (@thm:rmk-riesz, @thm:rmk-regular), định lý hội tụ bị trội (@thm:mct-dominated) và phân tích Lebesgue (@thm:radn-lebesgue-decomposition). Từ N8 bạn cần định lý Herglotz (@thm:ltwo-herglotz) và cơ sở Hermite (@thm:plch-hermite-basis, @cor:plch-eigenvalues). Từ N3 bạn cần định lý Stone-Weierstrass (@thm:sw-stone-weierstrass), và từ Chương 1 là phổ của một toán tử nhân (@thm:ubd-multiplication-spectrum).

$\mathcal{H}$ là một không gian Hilbert phức với tích trong $\langle x, y \rangle$, tuyến tính theo $y$. N7 viết $H$ và $T$; ở đây $A$ là một toán tử tự liên hợp bị chặn và $T$ là một toán tử chuẩn tắc bị chặn. Từ @sec:spbd-multiplication trở đi, $\mathcal{H}$ là khả ly.
