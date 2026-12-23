---
title: "Toán tử liên hợp, tính tự liên hợp và chỉ số khuyết"
source: content/N12-spectral-theory/02-self-adjointness/index.md
source_hash: "b738b706"
translator: agent
reviewed_by: ""
---

Trong cơ học lượng tử, động lượng của một hạt trên khoảng $[0, 1]$ là toán tử $-i \frac{d}{dx}$ trên $L^2(0, 1)$. Công thức không xác định toán tử: Chương 1 đã chỉ ra rằng miền xác định là một phần của toán tử. Với mọi góc $\theta$, điều kiện $u(1) = e^{i\theta} u(0)$ cho một miền xác định mà trên đó $-i \frac{d}{dx}$ có các trị riêng $\theta + 2\pi k$, $k \in \mathbb{Z}$, và một cơ sở trực chuẩn gồm các hàm riêng (@fig:sadj-opening). Mỗi toán tử này là một ứng viên tốt cho động lượng, và chúng có các phổ khác nhau. Chương này giải thích vì sao có nhiều như vậy, và vì sao trên nửa đường thẳng $[0, \infty)$ thì không có toán tử nào, còn trên toàn đường thẳng thì có đúng một.

::: figure fig:sadj-opening {fig=n12-sadj-opening width=0.85}
Các trị riêng $\theta + 2\pi k$ của $-i \frac{d}{dx}$ với điều kiện $u(1) = e^{i\theta} u(0)$, cho $k = -2, \dots, 1$, khi $\theta$ chạy trên $[0, 2\pi]$. Tại $\theta = 2\pi$ tập các trị riêng lại là tập tại $\theta = 0$. Các chấm đánh dấu trường hợp tuần hoàn $\theta = 0$ và trường hợp phản tuần hoàn $\theta = \pi$.
:::

Công cụ là toán tử liên hợp của một toán tử có miền xác định trù mật. Chỉ những toán tử bằng toán tử liên hợp của mình, kể cả miền xác định, mới có định lý phổ của Chương 4. Một toán tử đối xứng có thể có một mở rộng tự liên hợp, nhiều, hoặc không có. Von Neumann đếm chúng bằng các chỉ số khuyết, và Weyl tìm ra một tiêu chuẩn cho các toán tử Sturm-Liouville trên nửa đường thẳng.

## Mục tiêu

Sau chương này bạn có thể:

- tính toán tử liên hợp của một toán tử cho bởi một công thức và một miền xác định, và dùng đồ thị của nó để quyết định toán tử có đóng hóa được không;
- quyết định một toán tử đối xứng có tự liên hợp hay tự liên hợp cốt yếu không bằng ảnh của $A \pm i$;
- chứng minh tính tự liên hợp của các toán tử nhân, của $-i \frac{d}{dx}$ và $-\Delta$ trên toàn không gian, và của dao động tử;
- tìm các chỉ số khuyết của một toán tử vi phân từ các nghiệm bình phương khả tích của $A^* u = \pm i u$;
- mô tả mọi mở rộng tự liên hợp bằng định lý von Neumann, dưới dạng các điều kiện biên;
- quyết định bằng định lý luân phiên Weyl xem $-\frac{d^2}{dx^2} + q$ trên nửa đường thẳng có cần một điều kiện ở vô cùng không.

## Kiến thức cần có

- Chương 1: các toán tử có miền xác định (@def:ubd-operator), bao đóng và lõi (@def:ubd-closable, @def:ubd-closure, @prop:ubd-closable-criterion, @def:ubd-core, @prop:ubd-laplacian-core), phổ (@def:ubd-spectrum) và các toán tử nhân (@prop:ubd-multiplication-dense, @thm:ubd-multiplication-spectrum).
- N7: các toán tử đóng (@def:omap-closed-operator), @thm:omap-hellinger-toeplitz, @thm:hilb-riesz-frechet, toán tử liên hợp bị chặn (@def:sptr-hilbert-adjoint, @prop:sptr-kernel-range), và, theo @thm:hilb-decomposition, việc $M^{\perp\perp}$ là bao đóng của một không gian con $M$.
- N8: @thm:plch-plancherel, các không gian Sobolev (@def:tdis-sobolev, @prop:tdis-sobolev-integer), @prop:fpde-laplacian-multiplier, @prop:uncp-oscillator và @thm:plch-hermite-basis.
- N3: định lý Picard-Lindelöf (@thm:cmap-picard-lindelof), trong Mục 2.8.

Không gian Hilbert $\mathcal{H}$ là phức, và tích trong $\langle x, y \rangle$ của nó tuyến tính theo $y$ và tuyến tính liên hợp theo $x$, như trong N7. Trên $L^2$, tích trong là $\langle f, g \rangle = \int \overline{f} g$. Một toán tử $A$ có miền xác định $D(A)$, ảnh $\operatorname{ran} A$ và hạt nhân $\ker A$. Ta viết $A \subset B$ khi $B$ là một mở rộng của $A$, và $\bar A$ cho bao đóng. Với $A$ đóng và $z \in \rho(A)$, $R(z) = (z - A)^{-1}$. Phép biến đổi Fourier là $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$. Như trong Chương 1, $H^1(a, b)$ với một khoảng bị chặn là không gian các hàm $u(x) = c + \int_a^x v$ với $v \in L^2(a, b)$, và $u' = v$; $H^2(a, b)$ là không gian các $u \in H^1(a, b)$ với $u' \in H^1(a, b)$.
