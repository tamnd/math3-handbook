---
title: "Lý thuyết nhiễu loạn: định lý Kato-Rellich và các họ giải tích"
source: content/N12-spectral-theory/07-perturbation-theory/index.md
source_hash: "f6ce2397"
translator: agent
reviewed_by: ""
---

Toán tử Hamilton của nguyên tử hiđrô là $-\Delta - 1/|x|$ trong $L^2(\mathbb{R}^3)$. Thế này không bị chặn, nên phần của Chương 2 về nhiễu loạn bị chặn không áp dụng được. Nhưng ở gần điểm kỳ dị, động năng còn lớn hơn nữa (@fig:krel-opening).

::: figure fig:krel-opening {fig=n12-krel-opening width=0.95}
(a) Thế $V(x) = -1/|x|$, năng lượng $-\frac14$ của trạng thái cơ bản và mật độ $4\pi r^2 |\psi|^2 / \lVert \psi \rVert^2$ của trạng thái cơ bản $\psi = e^{-r/2}$, với $r = |x|$. (b) Động năng $\lVert \nabla u \rVert^2$ và thế năng $\langle u, V u \rangle$ của hàm Gauss $u = e^{-r^2/2s^2}$ với $\lVert u \rVert = 1$, theo độ rộng $s$. Khi $s \to 0$, đại lượng thứ nhất tăng như $s^{-2}$ còn đại lượng thứ hai chỉ tăng như $s^{-1}$.
:::

Chương này làm cho sự so sánh đó trở nên chính xác. Một nhiễu loạn nhỏ so với $A$ giữ nguyên tính tự liên hợp, miền xác định và tính bị chặn dưới; các dạng cho phép những thế kỳ dị hơn. Một trị riêng cô lập của $A + \beta B$ thay đổi một cách giải tích theo $\beta$, nhưng với dao động tử phi điều hòa thì chuỗi của nó phân kỳ. Hai kiểu hội tụ của các giải thức cho biết phổ thay đổi thế nào khi qua giới hạn.

## Mục tiêu

Sau chương này bạn có thể:

- tính các cận tương đối, và chứng minh định lý Kato-Rellich và định lý Kato về $-\Delta + V$;
- định nghĩa các toán tử $-\Delta + V$ như các tổng dạng bằng định lý KLMN, với bất đẳng thức Hardy và thế delta;
- dùng các phép chiếu Riesz để chứng minh rằng các trị riêng cô lập là ổn định và rằng một trị riêng đơn của một họ giải tích kiểu (A) là giải tích;
- tính các số hạng đầu tiên của chuỗi Rayleigh-Schrödinger, và giải thích vì sao chuỗi của dao động tử phi điều hòa phân kỳ;
- liên hệ hội tụ theo chuẩn và hội tụ mạnh của giải thức với sự hội tụ của phổ, và tính các trị riêng trong cơ sở Hermite.

## Kiến thức cần có

Từ các Chương 1 đến 6: các lõi, tiêu chuẩn cho tính tự liên hợp, giải thức và dao động tử (@def:ubd-core, @thm:sadj-basic-criterion, @thm:ubd-resolvent-analytic, @ex:sadj-oscillator), định lý phổ cùng với giải thức compact (@thm:spub-spectral, @thm:spub-compact-resolvent), và các dạng đóng (@thm:qfrm-representation). Từ N8: các không gian Sobolev và định lý nghịch đảo Fourier (@thm:tdis-sobolev-embedding, @thm:ftr-inversion). Từ N7 và N5: định lý Banach-Steinhaus và định lý Cauchy (@thm:omap-banach-steinhaus, @thm:cint-general).

Tích trong $\langle x, y \rangle$ của $\mathcal{H}$ tuyến tính theo $y$. Giải thức của một toán tử đóng $A$ là $R(z) = (z - A)^{-1}$ với $z \in \rho(A)$, và một toán tử tự liên hợp $A$ có độ đo giá trị phép chiếu $E$ và các độ đo phổ $\mu_x$. $H_0 = -\Delta$ trên $H^2(\mathbb{R}^n)$. Phép biến đổi Fourier là $\hat u(\xi) = \int u(x) e^{-2\pi i x \xi} \, dx$, nên $H_0$ là nhân tử $4\pi^2 |\xi|^2$. Dao động tử là $-\frac{d^2}{dx^2} + x^2$, với các hàm Hermite $g_n$ và các trị riêng $2n + 1$ (@ex:sadj-oscillator).
