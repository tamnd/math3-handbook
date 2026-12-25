---
title: "Tóm tắt"
source: content/N16-ergodic-theory/01-measure-preserving/summary.md
source_hash: "f296f5c9"
translator: agent
reviewed_by: ""
---

- Một ánh xạ $T$ bảo toàn $\mu$ nếu $\mu(T^{-1}A) = \mu(A)$ với mọi $A$ đo được. Chỉ cần kiểm tra một π-hệ hoặc các tích phân của các hàm.
- Một ánh xạ của xuyến bảo toàn $m$ khi và chỉ khi $\det A \ne 0$, và khi đó nó khả nghịch khi và chỉ khi $\lvert \det A \rvert = 1$. Chứng minh dùng các hệ số Fourier.
- Phép dịch bảo toàn phân phối của một xích Markov khi và chỉ khi phân phối ban đầu là dừng. Các chữ số nhị phân biến phép dịch của đồng xu thành ánh xạ nhân đôi.
- Độ đo $\rho \, dm$ bất biến khi và chỉ khi $\mathcal{L}\rho = \rho$.
- Các tích lệch bảo toàn độ đo tích. Mỗi hệ chuẩn là một nhân tử của một hệ khả nghịch, mở rộng tự nhiên của nó.
- Toán tử $U_T$ luôn là một phép đẳng cự. Nó là unita nếu $T$ khả nghịch, và trên các không gian chuẩn thì chỉ khi đó.
- Một hệ là ergodic nếu các tập bất biến có độ đo $0$ hoặc $1$. Một cách tương đương: các nghiệm của $f \circ T = f$ là hằng.
- Các phép quay vô tỉ, ánh xạ nhân đôi và các phép dịch Bernoulli là ergodic.
- Các quỹ đạo chính xác cần các số nguyên modulo một số lẻ lớn. Phương pháp Ulam tìm các mật độ từ một ma trận ngẫu nhiên.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T_*\mu$ | ảnh của $\mu$ qua $T$ | @sec:mps-systems |
| $R_\alpha$ | phép quay hoặc phép tịnh tiến theo $\alpha$ | @sec:mps-torus |
| $e_k$ | sóng $e^{2 \pi i \, k \cdot x}$ | @sec:mps-torus |
| $\Sigma_k$, $\Sigma_k^{\pm}$ | các dãy một phía và hai phía của $k$ ký hiệu | @sec:mps-shifts |
| $[w]$ | tập trụ của từ $w$ | @sec:mps-shifts |
| $\mathcal{L}$ | toán tử chuyển | @sec:mps-density |
| $\widehat{T}$ | mở rộng tự nhiên của $T$ | @sec:mps-constructions |
| $U_T$ | toán tử Koopman, $f \mapsto f \circ T$ | @sec:mps-koopman |
