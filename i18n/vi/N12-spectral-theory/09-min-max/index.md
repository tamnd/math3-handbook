---
title: "Nguyên lý min-max"
source: content/N12-spectral-theory/09-min-max/index.md
source_hash: "dd242942"
translator: agent
reviewed_by: ""
---

Trị riêng nhỏ nhất của $-\frac{d^2}{dx^2} + x^4$ là $1.0603620905$, và người ta không biết công thức nào cho số này. Mọi hàm $u$ trong miền xác định của dạng cho cận trên $q(u)/\lVert u \rVert^2$, và hàm Gauss tốt nhất cho $1.0817$ (@fig:mmax-opening). Chương này biến những dự đoán như thế thành các định lý: cận trên cho mọi trị riêng ở dưới phổ cốt yếu, các cận dưới, và cách so sánh các toán tử có dạng được sắp thứ tự.

::: figure fig:mmax-opening {fig=n12-mmax-opening width=0.95}
(a) Thương Rayleigh $E(a) = \frac{a}{2} + \frac{3}{4a^2}$ của hàm Gauss $e^{-ax^2/2}$ đối với $-\frac{d^2}{dx^2} + x^4$, vẽ theo $a$, với giá trị nhỏ nhất $\frac34 \cdot 3^{1/3}$ tại $a = 3^{1/3}$ nằm trên giá trị đúng $1.0604$ (nét đứt). (b) Cũng như vậy cho nguyên tử hiđrô, $\frac{3a}{2} - 2\sqrt{a/\pi}$, với giá trị nhỏ nhất $-\frac{2}{3\pi}$ nằm trên năng lượng trạng thái cơ bản $-\frac14$ (nét đứt).
:::

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu và chứng minh nguyên lý min-max cho các toán tử tự liên hợp bị chặn dưới, và dùng nó với một lõi của dạng;
- so sánh các trị riêng của các dạng được sắp thứ tự và của các miền lồng nhau, và đếm trị riêng bằng bổ đề Glazman;
- chặn hàm đếm của một miền bằng phép kẹp Dirichlet-Neumann;
- tính các cận trên bằng phương pháp Rayleigh-Ritz và các cận dưới bằng bất đẳng thức Temple;
- xác định xem một thế có trạng thái liên kết hay không, và có bao nhiêu.

## Kiến thức cần có

Từ các Chương 4 đến 7: định lý phổ (@thm:spub-spectral, @prop:spub-integral) và định lý biểu diễn cho các dạng đóng (@thm:qfrm-representation). Ngoài ra còn có các toán tử Laplace Dirichlet và Neumann trên một hình hộp (@def:qfrm-dirichlet-laplacian, @ex:qfrm-box, @prop:qfrm-neumann-box), định lý KLMN và bất đẳng thức Hardy (@thm:krel-klmn, @thm:krel-hardy). Từ Chương 8: phổ cốt yếu (@def:essp-essential, @prop:essp-characterization, @thm:essp-schrodinger). Từ N7: nguyên lý min-max cho các toán tử compact (@thm:cst-min-max). Từ N8: phép biến đổi của $e^{-|x|}$ (@ex:ftr-four) và định lý Plancherel (@thm:plch-plancherel).

Các quy ước của Chương 8 vẫn được dùng: $\langle x, y \rangle$ tuyến tính theo $y$, $E$ và $\mu_x$ là các độ đo phổ của $A$ và của $x$, và $H_0 = -\Delta$ là nhân tử $4\pi^2 |\xi|^2$. Với $A$ bị chặn dưới, $q$ là dạng đóng của nó và $Q(A)$ là miền xác định của dạng ấy (@thm:qfrm-representation).
