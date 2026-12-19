---
title: Thuật toán QR
source: content/C3-numerical-linear-algebra/07-qr-algorithm/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

@fig:qra-opening chạy thuật toán QR trên toán tử Laplace rời rạc cấp 6 và theo dõi phần tử dưới đường chéo cuối cùng của nó. Không có dịch chuyển, phần tử này giảm theo một thừa số cố định ở mỗi bước. Với phép dịch Wilkinson, nó đạt $10^{-17}$ sau bốn bước.

::: figure fig:qra-opening {fig=c3-qra-opening width=0.9}
Độ lớn của $a_{65}$ trong lặp QR trên toán tử Laplace rời rạc cấp 6. Xám: không dịch chuyển, thừa số 0.263 mỗi bước. Nét đứt: dịch chuyển Rayleigh, dừng lại ở 0.45. Màu nhấn: phép dịch Wilkinson, với $3.7 \cdot 10^{-6}$ sau ba bước và $4.6 \cdot 10^{-17}$ sau bốn bước.
:::

Thuật toán QR tìm mọi trị riêng của một ma trận đầy trong khoảng $10 n^{3}$ flop. Thực chất nó là phép lặp đồng thời được ngụy trang. Ba ý tưởng làm cho nó nhanh: dạng Hessenberg làm mỗi bước chỉ tốn $O(n^{2})$, các dịch chuyển làm nó hội tụ bậc hai hoặc nhanh hơn, và dịch chuyển kép Francis giữ ma trận thực vẫn là thực. Với ma trận đối xứng, chia để trị là phương pháp thứ hai.

Các chương trình nằm trong `examples/C3/hqr/`.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích thuật toán QR như phép lặp đồng thời và phép lặp nghịch đảo;
- rút gọn một ma trận về dạng Hessenberg và đếm chi phí;
- thực hiện một bước QR bằng các phép quay, và dùng định lý Q ẩn để thực hiện nó một cách ẩn;
- chứng minh sự hội tụ bậc hai của dịch chuyển Rayleigh và chọn phép dịch Wilkinson;
- chạy bước dịch chuyển kép Francis cùng phép hạ bậc và các dịch chuyển ngoại lệ;
- đọc các trị riêng và vectơ riêng từ một dạng Schur thực, và tìm nghiệm của đa thức;
- giải một bài toán ba đường chéo đối xứng bằng QR, phép chia đôi hoặc chia để trị.

## Kiến thức cần có

Từ A2, Chương 14, bạn cần [[hessenberg-matrix|ma trận Hessenberg]] (@def:nla-hessenberg, @thm:nla-hessenberg) và bước QR (@thm:nla-qr-step). Từ C1, Chương 9, bạn cần [[simultaneous-iteration|phép lặp đồng thời]] (@thm:evc-qr-simultaneous), [[wilkinson-shift|phép dịch Wilkinson]] (@def:evc-wilkinson-shift) và [[sturm-sequence|dãy Sturm]] (@thm:evc-sturm-count). Từ Chương 4 bạn cần [[householder-reflection|phép phản xạ]], [[givens-rotation|phép quay]] và tính ổn định ngược của chúng (@thm:qrl-householder-stable).
