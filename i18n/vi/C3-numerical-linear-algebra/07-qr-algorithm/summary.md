---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/07-qr-algorithm/summary.md
source_hash: "35345ef8"
translator: agent
reviewed_by: ""
---

- Thuật toán QR $A_{k - 1} - s_k I = Q_k R_k$, $A_k = R_k Q_k + s_k I$ là phép lặp đồng thời trên $I$; hàng cuối của nó chạy phép lặp nghịch đảo với dịch chuyển $s_k$ (@sec:qra-subspace).
- Các phép phản xạ rút gọn $A$ về dạng Hessenberg trong $10 n^{3} / 3$ flop, và một ma trận đối xứng về dạng ba đường chéo trong $4 n^{3} / 3$ flop, với sai số ngược nhỏ (@thm:qra-hessenberg-reduction).
- Một bước QR trên ma trận Hessenberg tốn $6 n^{2}$ flop (@prop:qra-step-cost). Theo định lý Q ẩn, cột đầu của $Q$ xác định bước đó với một ma trận không rút gọn (@thm:qra-implicit-q).
- Dịch chuyển Rayleigh hội tụ bậc hai địa phương, và bậc ba với ma trận đối xứng (@thm:qra-rayleigh-quadratic), nhưng nó có thể bị kẹt (@prop:qra-rayleigh-fails). Phép dịch Wilkinson hội tụ với mọi ma trận ba đường chéo đối xứng (@thm:qra-wilkinson-global).
- Bước Francis dùng hai dịch chuyển liên hợp trong số học thực bằng cách đuổi chỗ phình (@def:qra-francis-step, @prop:qra-double-shift-real). Phép hạ bậc chỉ tốn một lần làm tròn (@prop:qra-deflation), và các dịch chuyển ngoại lệ phá vỡ các chu trình.
- Mọi ma trận thực đều có dạng Schur thực (@thm:qra-real-schur). Các vectơ riêng có được bằng phép thế ngược (@alg:qra-schur-vectors), và nghiệm của đa thức là các trị riêng của ma trận đồng hành.
- Phương pháp chia để trị tách một ma trận ba đường chéo thành hai nửa và một thay đổi hạng một, mà các trị riêng của nó là nghiệm của phương trình thế kỷ (@thm:qra-secular). Nó tốn khoảng $4 n^{3} / 3$ flop (@prop:qra-cuppen-cost).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\bar Q_k$ | tích $Q_1 \cdots Q_k$ của các nhân tử trực giao của $k$ bước QR | @sec:qra-subspace |
