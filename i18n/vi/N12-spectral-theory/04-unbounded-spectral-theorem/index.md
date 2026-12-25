---
title: "Định lý phổ cho toán tử tự liên hợp không bị chặn"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/index.md
source_hash: "f42a74a6"
translator: agent
reviewed_by: ""
---

Các toán tử của vật lý là không bị chặn. Toán tử Laplace $-\Delta$ trên $H^2(\mathbb{R}^n)$, dao động tử $-\frac{d^2}{dx^2} + 4\pi^2 x^2$ và động lượng $-i \frac{d}{dx}$ là tự liên hợp và không bị chặn, nên Chương 3 không áp dụng được cho chúng. Vậy mà phép biến đổi Fourier biến $-\Delta$ thành phép nhân với $4\pi^2 |\xi|^2$ (@prop:sadj-laplacian), và một toán tử nhân là đường chéo hết mức mà một toán tử có thể (@fig:spub-opening).

::: figure fig:spub-opening {fig=n12-spub-opening width=0.95}
(a) Nhân tử $4\pi^2 \xi^2$ của $-\frac{d^2}{dx^2}$. Tập giá trị của nó là $[0, \infty)$, và mỗi mức dương chỉ được nhận tại hai điểm. Khoảng $\Omega = [20, 60]$ trên trục đứng có nghịch ảnh được tô trên trục $\xi$. (b) Nhân tử $\chi_\Omega(4\pi^2 \xi^2)$ của phép chiếu phổ $E(\Omega)$, tức là hàm chỉ thị của nghịch ảnh đó.
:::

Chương này chứng minh rằng mọi toán tử tự liên hợp đều thuộc loại này. Nó lấy tích phân các hàm không bị chặn theo một độ đo giá trị phép chiếu, chứng minh định lý phổ $A = \int \lambda \, dE(\lambda)$ bằng phép biến đổi Cayley của Chương 2, và làm cho $A$ tương đương unita với phép nhân với một hàm thực. Khi đó $f(A)$ được định nghĩa với mọi hàm Borel $f$, với các toán tử nhiệt $e^{-tA}$ và các nhóm unita $e^{-itA}$ là các trường hợp đặc biệt. Các mục sau xét các họ giao hoán, toán tử Laplace, nửa đường thẳng, dao động tử và các toán tử có giải thức compact, và tính $f(-\frac{d^2}{dx^2})$ bằng phép biến đổi Fourier nhanh.

## Mục tiêu

Sau chương này bạn có thể:

- lấy tích phân một hàm Borel không bị chặn theo một độ đo giá trị phép chiếu, và tìm miền xác định của tích phân đó;
- phát biểu và chứng minh định lý phổ cho một toán tử tự liên hợp không bị chặn, ở dạng giá trị phép chiếu và ở dạng nhân;
- định nghĩa $f(A)$ với một hàm Borel $f$, và tính các phép chiếu phổ, các độ đo phổ và toán tử nhiệt của $-\Delta$, của động lượng và của dao động tử;
- quyết định khi nào hai toán tử tự liên hợp không bị chặn giao hoán, và chéo hóa đồng thời một họ giao hoán;
- nhận ra một toán tử có giải thức compact qua các trị riêng của nó;
- tính $f(-\frac{d^2}{dx^2})$ trên một hộp tuần hoàn và trên một khoảng bằng phép biến đổi Fourier nhanh và phép biến đổi sin nhanh.

## Kiến thức cần có

Từ các Chương 1 đến 3 bạn cần phổ của một toán tử nhân (@thm:ubd-multiplication-spectrum), toán tử liên hợp và tính tự liên hợp (@def:sadj-adjoint, @def:sadj-self-adjoint), và phép biến đổi Cayley (@def:sadj-cayley, @prop:sadj-cayley). Bạn cũng cần định lý phổ bị chặn với dạng nhân và trường hợp chuẩn tắc của nó (@thm:spbd-spectral, @thm:spbd-multiplication-form, @thm:spbd-normal). Từ N8 bạn cần định lý Plancherel (@thm:plch-plancherel), hàm Gauss (@thm:ftr-gaussian), toán tử Laplace dưới dạng một nhân tử (@prop:fpde-laplacian-multiplier), nhân nhiệt (@def:fpde-heat-kernel) và cơ sở Hermite (@thm:plch-hermite-basis, @prop:uncp-oscillator). Từ N7 bạn cần định lý phổ cho các toán tử tự liên hợp compact (@thm:cst-spectral) và các toán tử Hilbert-Schmidt (@prop:cst-hs-compact). Từ N6 bạn cần các định lý hội tụ đơn điệu và hội tụ bị trội (@thm:mct-monotone, @thm:mct-dominated).

$\mathcal{H}$ là một không gian Hilbert phức với tích trong $\langle x, y \rangle$, tuyến tính theo $y$. $A$ là một toán tử tự liên hợp với miền xác định $D(A)$, $R(z) = (z - A)^{-1}$ là giải thức của nó, và $\mathcal{F}$ là phép biến đổi Fourier với $\hat u(\xi) = \int u(x) e^{-2\pi i x \xi} \, dx$.
