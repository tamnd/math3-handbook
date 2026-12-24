---
title: "Tóm tắt"
source: content/N7-functional-analysis/11-banach-algebras/summary.md
source_hash: "a1448e4f"
translator: agent
reviewed_by: ""
---

- Các chuỗi Fourier hội tụ tuyệt đối tạo thành đại số Wiener $W$, và $\lVert f g \rVert_W \le \lVert f \rVert_W \lVert g \rVert_W$ (@eq:gelf-product). Các hệ số của $1/(2 + \cos t)$ là $(-r)^{|n|} / \sqrt3$ với $r = 2 - \sqrt3$ (@eq:gelf-two-plus-cos).
- Một đại số Banach có một phép nhân với $\lVert a b \rVert \le \lVert a \rVert \lVert b \rVert$ (@def:gelf-banach-algebra). Các phần tử khả nghịch của nó tạo thành một tập mở (@prop:gelf-units-open). Mỗi phổ đều compact và khác rỗng (@prop:gelf-spectrum), với công thức Gelfand cho $r(a)$ (@prop:gelf-radius). Một đại số chia Banach là $\mathbb{C}$ (@thm:gelf-mazur).
- Các đặc trưng có chuẩn $1$ (@lem:gelf-character-norm). Hạt nhân của chúng là các iđêan tối đại, và $a$ khả nghịch đúng khi không đặc trưng nào triệt tiêu tại $a$ (@prop:gelf-maximal). Không gian đặc trưng là compact (@thm:gelf-compact-space). Với $C(K)$, nó là $K$ (@prop:gelf-ck-characters), với $\ell^1(\mathbb{Z})$ nó là đường tròn (@prop:gelf-l1-characters), và với $\ell^1(\mathbb{N})$ và $\mathcal{A}(\mathbb{D})$ nó là đĩa đóng (@prop:gelf-disc).
- Biến đổi Gelfand là một đồng cấu vào $C(\Delta(A))$, $\hat{a}$ có miền giá trị $\sigma(a)$, và $\lVert \hat{a} \rVert_\infty = r(a)$ (@thm:gelf-transform). Với $\ell^1(\mathbb{Z})$, nó là chuỗi Fourier, và điều này cho bổ đề Wiener (@thm:gelf-wiener). Các hệ số của $1/f$ được tính bằng FFT (@alg:gelf-inverse).
- Trong một C*-đại số, $\lVert a^* a \rVert = \lVert a \rVert^2$ (@def:gelf-c-star). Các phần tử tự liên hợp có phổ thực, và $r(a) = \lVert a \rVert$ với $a$ chuẩn tắc (@prop:gelf-self-adjoint-real). Một C*-đại số giao hoán có đơn vị là $C(\Delta(A))$ (@thm:gelf-naimark).
- Với một toán tử chuẩn tắc $T \in B(H)$, có đúng một ánh xạ đẳng cự $f \mapsto f(T)$ từ $C(\sigma(T))$ lên $C^*(T)$ bảo toàn các phép toán và biến $z$ thành $T$ (@thm:gelf-functional-calculus). Nó thỏa mãn $\sigma(f(T)) = f(\sigma(T))$ (@prop:gelf-spectral-mapping). Nó cho căn bậc hai của một toán tử dương và phân tích cực (@prop:gelf-square-root).
- Với $g \in C[0, 1]$, ta có $M_g = g(M)$ và $\sigma(M_g) = g([0, 1])$ (@cor:gelf-multiplication). Các đặc trưng của $L^1(\mathbb{R})$ là các giá trị của biến đổi Fourier. Định lý Tauber của Wiener, cùng với $\zeta(1 + i t) \ne 0$, cho định lý số nguyên tố.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W$ | đại số Wiener của các chuỗi Fourier hội tụ tuyệt đối | @sec:gelf-examples |
| $\ell^1(\mathbb{Z})$ | các dãy khả tổng trên $\mathbb{Z}$, với phép nhân tích chập | @sec:gelf-algebras |
| $\mathcal{A}(\mathbb{D})$ | đại số đĩa | @sec:gelf-algebras |
| $\mathbb{T}$ | nhóm đường tròn gồm các số phức có môđun 1 | @sec:gelf-algebras |
| $\Delta(A)$ | không gian đặc trưng của một đại số Banach giao hoán $A$ | @sec:gelf-characters |
| $\hat{a}$ | biến đổi Gelfand của $a$ | @sec:gelf-transform |
| $a^*$ | phép đối hợp của một đại số Banach có phép đối hợp áp dụng cho $a$ | @sec:gelf-c-star |
| $C^*(T)$ | $C^*$-đại số sinh bởi $T$ | @sec:gelf-c-star |
| $f(T)$ | phép tính hàm liên tục của một toán tử chuẩn tắc $T$ | @sec:gelf-functional-calculus |
| $\sqrt{T}$ | căn bậc hai dương của một toán tử dương $T$ | @sec:gelf-functional-calculus |
