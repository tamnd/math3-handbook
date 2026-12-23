---
title: "Phép tính hàm và định lý Stone"
source: content/N12-spectral-theory/05-stone-theorem/index.md
source_hash: "c250d17c"
translator: agent
reviewed_by: ""
---

N8 giải phương trình nhiệt và phương trình Schrödinger tự do bằng các nhân tử $e^{-4\pi^2 t |\xi|^2}$ và $e^{-4\pi^2 i t |\xi|^2}$. Theo Chương 4, đó là $e^{-tH}$ và $e^{-itH}$ với $H = -\Delta$. Các toán tử thứ hai lập thành một nhóm unita, và dưới tác động của nó một hàm Gauss trải rộng ra trong khi chuẩn của nó giữ nguyên (@fig:ston-opening).

::: figure fig:ston-opening {fig=n12-ston-opening width=0.95}
(a) Mật độ $|e^{-itH} u|^2$ với $u = e^{-\pi x^2}$ và $H = -\frac{d^2}{dx^2}$ tại $t = 0$, $0.1$, $0.2$ và $0.4$. (b) Diện tích $\lVert e^{-itH} u \rVert^2 = 1/\sqrt 2$ không đổi, trong khi độ rộng tăng gần như tuyến tính.
:::

Sau phép tính hàm cho các hàm không bị chặn, định lý Stone chứng tỏ rằng mọi nhóm unita liên tục mạnh là $e^{itA}$ với đúng một toán tử tự liên hợp $A$. Vậy các toán tử tự liên hợp, các độ đo giá trị phép chiếu và các nhóm unita xác định lẫn nhau. Các mục sau tìm các lõi, liên hệ dáng điệu của $e^{-itA} x$ khi thời gian dài với loại phổ của $x$, và xấp xỉ $e^{it(A + B)}$ bằng các tích, từ đó có phương pháp tách bước.

## Mục tiêu

Sau chương này bạn có thể:

- dùng phép tính hàm của một toán tử tự liên hợp không bị chặn: hợp các hàm, lấy giới hạn, tìm phổ bằng ánh xạ phổ, và lập $A^s$ và $e^{-tA}$;
- nhận ra một nhóm unita liên tục mạnh, tìm toán tử sinh của nó, và chứng minh định lý Stone;
- chứng minh rằng một không gian con trù mật và bất biến của miền xác định là một lõi, và áp dụng điều này cho các phép tịnh tiến, các phép co giãn và $-\Delta$;
- liên hệ dáng điệu của $e^{-itA} x$ khi thời gian dài với độ đo phổ của $x$, bằng định lý Wiener và định lý RAGE;
- chứng minh công thức tích Trotter và tính các nghiệm của phương trình Schrödinger bằng các bước tách Lie và Strang.

## Kiến thức cần có

Từ Chương 4: định lý phổ và phép tính hàm (@thm:spub-spectral, @prop:spub-integral, @lem:spub-image), cùng với toán tử Laplace, động lượng và dao động tử (@prop:spub-laplacian, @ex:spub-momentum, @prop:spub-oscillator). Từ các Chương 1 đến 3: lõi, tiêu chuẩn tự liên hợp và các không gian con phổ (@def:ubd-core, @thm:sadj-basic-criterion, @thm:spbd-spectral-subspaces). Từ N8: phương trình nhiệt và phương trình Schrödinger (@thm:fpde-heat, @thm:fpde-schrodinger). Từ N7: định lý Banach-Steinhaus (@thm:omap-banach-steinhaus) và các toán tử compact (@prop:fred-finite-rank-limit).

$\mathcal{H}$ là một không gian Hilbert phức với tích trong $\langle x, y \rangle$, tuyến tính theo $y$. $A$ là một toán tử tự liên hợp với độ đo giá trị phép chiếu $E$, các độ đo phổ $\mu_x$ và giải thức $R(z) = (z - A)^{-1}$. Một nhóm unita được viết là $U(t) = e^{itA}$ với toán tử sinh $A$, và sự tiến hóa lượng tử theo thời gian của một toán tử Hamilton $H$ là $e^{-itH}$. Phép biến đổi Fourier là $\hat u(\xi) = \int u(x) e^{-2\pi i x \xi} \, dx$.
