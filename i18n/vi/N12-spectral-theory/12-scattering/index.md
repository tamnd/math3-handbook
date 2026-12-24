---
title: "Lý thuyết tán xạ và các toán tử sóng"
source: content/N12-spectral-theory/12-scattering/index.md
source_hash: "5de0e785"
translator: agent
reviewed_by: ""
---

Cho một bó sóng đi tới một giếng thế. Một phần của nó đi qua, một phần quay lại, và khi thời gian lớn cả hai phần chuyển động như những bó sóng tự do (@fig:scat-opening). Chương này so sánh chuyển động $e^{-itH}$ với chuyển động tự do $e^{-itH_0}$ khi $|t|$ lớn. Phép so sánh cho ta các toán tử sóng và toán tử tán xạ. Trong một chiều, nó còn cho các hệ số truyền qua và phản xạ, là những đại lượng tính được.

::: figure fig:scat-opening {fig=n12-scat-opening width=0.95}
Mật độ $|\psi(x, t)|^2$ của một bó sóng có số sóng trung bình $0.4$, xuất phát tại $x = -48$, dưới tác động của $H = -\frac{d^2}{dx^2} - \operatorname{sech}^2 x$, tại $t = 0, 30, 60, 90, 120$ (từ dưới lên trên). Giếng thế được vẽ ở dưới cùng. Tại $t = 120$, khối lượng $0.736$ nằm bên phải giếng và khối lượng $0.264$ nằm bên trái.
:::

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa các toán tử sóng và chứng minh rằng chúng bện $H$ với $H_0$;
- dùng phương pháp Cook để chứng minh rằng chúng tồn tại, chẳng hạn với $V \in L^2(\mathbb{R}^3)$;
- phát biểu tính đầy đủ tiệm cận và các định lý chính về nó;
- tính các hệ số truyền qua và phản xạ của các tương tác điểm, các giếng vuông và giếng $\operatorname{sech}^2$;
- tìm các cộng hưởng dưới dạng các cực điểm của $t(k)$, và tính các hệ số bằng các ma trận truyền.

## Kiến thức cần có

Từ các Chương 3 đến 5: các không gian con phổ $\mathcal{H}_{ac}$ và $\mathcal{H}_{pp}$ (@def:spbd-spectral-types), toán tử Laplace dưới dạng nhân tử (@prop:spub-laplacian), định lý Stone và định lý RAGE (@thm:ston-stone, @thm:ston-rage). Từ Chương 7: định lý Kato-Rellich (@thm:krel-kato-rellich) và tương tác điểm (@prop:krel-delta). Từ N8: nhân Schrödinger và cận phân tán của nó (@prop:fpde-dispersion).

Như trước đây, $\langle x, y \rangle$ tuyến tính theo $y$, và $-\Delta$ là nhân tử $4\pi^2 |\xi|^2$. Ta đặt $H_0 = -\Delta$ trên $H^2(\mathbb{R}^n)$, nên $u(t) = e^{-itH_0} f$ là nghiệm của $i u_t + \Delta u = 0$. Trong một chiều, một sóng phẳng là $e^{ikx}$, và nó có năng lượng $k^2$.
