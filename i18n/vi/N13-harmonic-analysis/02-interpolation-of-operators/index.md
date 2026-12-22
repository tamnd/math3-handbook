---
title: "Phép nội suy: các định lý Riesz-Thorin và Marcinkiewicz"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/index.md
source_hash: "0918885f"
translator: agent
reviewed_by: ""
---

Biến đổi Fourier có hai cận mà ta có ngay, không cần tốn công. Với $f \in L^1(\mathbb{R}^n)$, tích phân cho $\lVert \hat f \rVert_\infty \le \lVert f \rVert_1$. Với $f \in L^2(\mathbb{R}^n)$, định lý Plancherel cho $\lVert \hat f \rVert_2 = \lVert f \rVert_2$. Phép biến đổi làm gì trên $L^{4/3}(\mathbb{R}^n)$, không gian nằm giữa hai không gian này?

Lấy khối $f = 1_{[-1/2, 1/2]}$ trên đường thẳng. Nó có $\lVert f \rVert_{4/3} = 1$. Biến đổi của nó là $\frac{\sin \pi\xi}{\pi\xi}$, và $\int \big( \frac{\sin \pi\xi}{\pi\xi} \big)^4 d\xi = \frac23$, nên $\lVert \hat f \rVert_4 = (\frac23)^{1/4} = 0.9036$, nhỏ hơn $\lVert f \rVert_{4/3}$. Bất đẳng thức Hausdorff-Young của N8 (@thm:plch-hausdorff-young) nói rằng $\lVert \hat f \rVert_4 \le \lVert f \rVert_{4/3}$ với mọi $f$. N8 đã dùng nó mà không chứng minh. Chương này chứng minh nó từ hai cận trên. Trong @fig:hip-opening mỗi cận là một điểm của một hình vuông, và hai điểm đã biết cho cả đoạn thẳng giữa chúng.

::: figure fig:hip-opening {fig=n13-hip-opening width=0.62}
Cận $\lVert \hat f \rVert_q \le C \lVert f \rVert_p$ được vẽ thành điểm $(\frac1p, \frac1q)$. Hai điểm đã biết là $L^1 \to L^\infty$ tại $(1, 0)$ và $L^2 \to L^2$ tại $(\frac12, \frac12)$. Định lý của Riesz và Thorin cho mọi điểm của đoạn thẳng. Trung điểm $(\frac34, \frac14)$ của nó là $L^{4/3} \to L^4$.
:::

Phương pháp này dùng được cho mỗi toán tử tuyến tính có hai cận như vậy. Một dạng thứ hai dùng được cho các toán tử không tuyến tính, như hàm cực đại.

## Mục tiêu

Sau chương này bạn có thể:

- đọc từ một biểu đồ kiểu xem những cận nào suy ra từ hai cận khác;
- chứng minh định lý ba đường thẳng, và nói nó cho phép độ tăng nào;
- chứng minh định lý của Riesz và Thorin, và suy ra bất đẳng thức Hausdorff-Young cùng bất đẳng thức Young cho tích chập;
- chặn một toán tử bằng tiêu chuẩn Schur, và tìm chuẩn chính xác với nhân $\frac{1}{x + y}$;
- chứng minh định lý Marcinkiewicz, và nói hằng số của nó tăng thế nào ở gần các đầu mút;
- làm việc với bản sắp xếp lại giảm và với các không gian Lorentz;
- chứng minh bất đẳng thức của Hardy, Littlewood và Sobolev;
- nội suy một họ toán tử phụ thuộc vào một số phức;
- tính chuẩn của một ma trận từ $\ell^p$ đến $\ell^q$.

## Kiến thức cần có

Từ Chương 1 bạn cần hàm phân phối $d_f$ (@def:hmx-distribution) và $L^p$ yếu (@def:hmx-weak-lp). Từ N6 bạn cần bất đẳng thức Hölder (@thm:lsp-holder), tính trù mật của các hàm đơn giản (@thm:lsp-dense), công thức bánh nhiều tầng (@prop:fub-layer-cake), định lý Tonelli (@thm:fub-tonelli) và hàm cực đại (@prop:ldiff-maximal-lp). Từ N5 bạn cần nguyên lý môđun cực đại (@cor:cif-maximum-boundary) và tích phân của @prop:res-keyhole. Từ N8 bạn cần định lý Plancherel (@thm:plch-plancherel).

Mọi hàm đều có giá trị phức, trừ khi ta nói rõ là thực. Một hàm đơn giản chỉ nhận hữu hạn giá trị. Ta viết $S(\mu)$ cho không gian các hàm đơn giản triệt tiêu ở ngoài một tập có độ đo $\mu$ hữu hạn. Số $p'$ là số mũ liên hợp của $p$, với $1' = \infty$ và $\infty' = 1$, và $\frac{1}{\infty} = 0$.
