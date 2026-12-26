---
title: Phân tích giá trị kỳ dị
source: content/C3-numerical-linear-algebra/05-singular-value-decomposition/index.md
source_hash: "24d38734"
translator: agent
reviewed_by: ""
---

@fig:svdc-opening cho thấy các giá trị kỳ dị của một ma trận làm mờ cấp 64. Chúng giảm từ 1 xuống dưới $10^{-16}$, và các giá trị cuối cùng là nhiễu.

::: figure fig:svdc-opening {fig=c3-svdc-opening width=0.9}
Các giá trị kỳ dị của ma trận làm mờ Gauss cấp 64 của @sec:svdc-opening, tính với độ chính xác kép, trên thang lôgarit (các chấm màu nhấn). Các vòng tròn xám là các giá trị kỳ dị của cùng ma trận đó sau khi mỗi phần tử được nhân với $1 + 2^{-53} r$, với $r$ ngẫu nhiên trong $(-1, 1)$. Hai tập này khớp nhau tới 2% cho đến $\sigma_{60}$; xa hơn, một số giá trị khác nhau vài phần trăm hoặc hơn. Đường nét đứt là $64 \varepsilon_{\mathrm{mach}} \sigma_1 \approx 1.4 \cdot 10^{-14}$, có 57 giá trị nằm trên nó.
:::

A1 đã chứng minh rằng mọi ma trận đều có một phân tích giá trị kỳ dị $A = U \Sigma V^{\mathsf T}$, và từ đó đọc ra hạng, các chuẩn và các xấp xỉ tốt nhất có hạng thấp hơn. A1 tính các nhân tử bằng phương pháp Jacobi một phía. Chương này tính chúng theo cách các thư viện vẫn làm, và hỏi các số tính được có nghĩa là gì.

Câu trả lời bắt đầu từ lý thuyết nhiễu: một thay đổi $E$ của ma trận làm mỗi giá trị kỳ dị dịch đi không quá $\lVert E \rVert_2$. Thuật toán của Golub, Kahan và Reinsch đưa ma trận về dạng hai đường chéo, rồi chạy một phép lặp QR không bao giờ lập ra $A^{\mathsf T} A$. Nửa sau của chương dùng SVD như một công cụ. Nó tìm hạng số, xấp xỉ bằng hạng thấp, chỉnh hóa các bài toán đặt không chỉnh và khớp dữ liệu có sai số ở mọi biến.

Các chương trình nằm trong `examples/C3/svd/`.

## Mục tiêu

Sau chương này, bạn có thể:

- chặn sự thay đổi của các giá trị kỳ dị dưới một nhiễu, và nói khi nào các vectơ kỳ dị nhạy cảm;
- đưa một ma trận về dạng hai đường chéo bằng các phép phản xạ và đếm chi phí;
- thực hiện bước QR ẩn trên một ma trận hai đường chéo, chọn phép dịch của nó và quyết định khi nào hạ bậc;
- định nghĩa hạng số theo một dung sai và xấp xỉ một ma trận bằng SVD cắt cụt của nó;
- viết SVD cắt cụt và chỉnh hóa Tikhonov dưới dạng các bộ lọc, kiểm tra điều kiện Picard rời rạc và chọn $\lambda$ bằng đường cong L;
- giải một bài toán bình phương tối thiểu toàn phần từ vectơ kỳ dị phải cuối cùng của $[A, b]$.

## Kiến thức cần có

Từ A1 bạn cần [[svd|phân tích giá trị kỳ dị]] (@thm:svd, @def:svd), [[singular-vectors|các vectơ kỳ dị]] (@def:singular-vectors), các chuẩn tính từ giá trị kỳ dị (@thm:norm-sigma), [[pseudoinverse|giả nghịch đảo]] (@thm:pseudoinverse), định lý Eckart và Young (@thm:eckart-young) và bất đẳng thức Weyl (@lem:weyl-singular). Từ A2 bạn cần định lý Weyl cho ma trận đối xứng (@cor:man-weyl) và thuật toán tìm miền ảnh ngẫu nhiên (@prop:nla-range-exact). Từ C1 bạn cần thuật toán QR với [[wilkinson-shift|phép dịch Wilkinson]] (@def:evc-wilkinson-shift). Từ tập này bạn cần QR Householder (@alg:qrl-householder-qr) và [[givens-rotation|các phép quay Givens]] (@def:qrl-givens).
