---
title: "Phổ rời rạc, phổ cốt yếu và định lý Weyl"
source: content/N12-spectral-theory/08-essential-spectrum/index.md
source_hash: "e48ee1bf"
translator: agent
reviewed_by: ""
---

Giếng thế $-2 \operatorname{sech}^2 x$ giữ một trạng thái liên kết của $-\frac{d^2}{dx^2} + V$, và giếng sâu hơn $-6 \operatorname{sech}^2 x$ giữ hai trạng thái. Phía trên $0$, cả hai toán tử có phổ $[0, \infty)$ của toán tử tự do, như thể các giếng không có ở đó (@fig:essp-opening).

::: figure fig:essp-opening {fig=n12-essp-opening width=0.95}
(a) Giếng $-2 \operatorname{sech}^2 x$ với trị riêng $-1$ và hàm riêng $\operatorname{sech} x$. (b) Giếng $-6 \operatorname{sech}^2 x$ với các trị riêng $-4$ và $-1$ và các hàm riêng $\operatorname{sech}^2 x$ và $\operatorname{sech} x \tanh x$. Mỗi hàm riêng được vẽ ở độ cao của trị riêng của nó; dải tô màu phía trên $0$ là phổ $[0, \infty)$.
:::

Chương này chia phổ của một toán tử tự liên hợp thành một phần rời rạc, gồm các trị riêng cô lập có bội hữu hạn, và một phần cốt yếu. Theo định lý Weyl, phần cốt yếu không thay đổi dưới các nhiễu loạn compact tương đối. Vì vậy một thế giảm dần không làm $[0, \infty)$ dịch chuyển, một thế tăng vô hạn chỉ để lại các trị riêng, và một thế tuần hoàn cho các dải.

## Mục tiêu

Sau chương này bạn có thể:

- tìm phổ rời rạc và phổ cốt yếu của một toán tử từ các phép chiếu phổ của nó hoặc từ các dãy Weyl;
- chứng minh định lý Weyl và áp dụng nó cho $-\Delta + V$ với các thế giảm dần, trong đó có nguyên tử hiđrô;
- chứng minh rằng các thế giam giữ cho giải thức compact, và liên hệ phổ cốt yếu với các toán tử Fredholm;
- tính các dải của các toán tử Jacobi tuần hoàn và của mô hình Kronig-Penney, và các trị riêng của các giếng thế trong những hộp lớn.

## Kiến thức cần có

Từ các Chương 1 đến 7: định lý phổ và giải thức compact (@thm:spub-spectral, @prop:spub-spectrum-support, @thm:spub-compact-resolvent), các dạng đóng (@thm:qfrm-representation, @lem:qfrm-compact-embedding), và các định lý của Kato và Rellich (@thm:krel-kato-rellich, @thm:krel-kato). Từ N7: các toán tử compact và các toán tử Fredholm (@prop:fred-weak-to-norm, @def:fred-operator, @thm:fred-index-stable). Từ N6 và N8: định lý Kolmogorov-Riesz, định lý Plancherel và chuỗi Fourier (@thm:lsp-kolmogorov-riesz, @thm:plch-plancherel, @thm:ltwo-riesz-fischer).

Các quy ước của Chương 7 vẫn được dùng: $\langle x, y \rangle$ tuyến tính theo $y$, $R(z) = (z - A)^{-1}$, $E$ là độ đo giá trị phép chiếu của một toán tử tự liên hợp $A$ và $\mu_x$ là độ đo phổ của $x$. $H_0 = -\Delta$ trên $H^2(\mathbb{R}^n)$ là nhân tử $4\pi^2 |\xi|^2$ của phép biến đổi Fourier $\hat u(\xi) = \int u(x) e^{-2\pi i x \xi} \, dx$.
