---
title: Phân tích QR và bình phương tối thiểu
source: content/C3-numerical-linear-algebra/04-qr-least-squares/index.md
source_hash: "5ca151df"
translator: agent
reviewed_by: ""
---

A1 đã tính phân tích QR theo hai cách, bằng Gram-Schmidt và bằng các phép phản xạ Householder, và thấy rằng chúng khác nhau về độ chính xác. Chương này đo sự khác biệt đó và chứng minh nó đến từ đâu. Lấy một ma trận có 60 hàng và 12 cột với số điều kiện $10^{6}$. Gram-Schmidt cổ điển trả về một $Q$ có các cột trực giao tới khoảng năm chữ số. Gram-Schmidt cải biên giữ khoảng mười chữ số, còn QR Householder giữ đủ mười sáu chữ số. @fig:qrl-orthogonality cho thấy ba cách hành xử này với mọi số điều kiện từ 10 tới $10^{14}$.

::: figure fig:qrl-orthogonality {fig=c3-qrl-orthogonality width=0.9}
Sự mất tính trực giao $\lVert I - Q^{\mathsf T} Q \rVert_2$ của bốn phương pháp theo $\kappa_2(A)$, với các ma trận có 60 hàng và 12 cột, trên các thang lũy thừa của mười. Gram-Schmidt cổ điển (các chấm màu nhấn) nằm gần hoặc dưới đường $u \kappa^{2}$ và mất hết tính trực giao từ $\kappa = 10^{9}$ trở đi. Gram-Schmidt cải biên (các chấm đen) đi theo $u \kappa$. Gram-Schmidt cổ điển chạy hai lần (các vòng tròn xám) và QR Householder (các hình vuông đen) nằm gần $u$, đường nét đứt.
:::

Chương này nghiên cứu các phép phản xạ và các phép quay, chứng minh rằng QR Householder là ổn định ngược, và từ chứng minh này suy ra cách hành xử của Gram-Schmidt cải biên. Nửa sau xét bài toán bình phương tối thiểu: tính điều kiện của nó, hệ mở rộng, và chọn trụ theo cột cho các ma trận có hạng số thấp.

Các chương trình nằm trong `examples/C3/qr/`.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao Gram-Schmidt cổ điển, Gram-Schmidt cải biên và QR Householder mất tính trực giao với các tốc độ $u \kappa^{2}$, $u \kappa$ và $u$;
- chọn dấu của một vectơ Householder, áp dụng một phép phản xạ mà không lập nó ra, đếm số flop của QR Householder, và dựng dạng WY gọn của một tích các phép phản xạ;
- tính một phép quay Givens mà không bị tràn số, và phân tích một ma trận Hessenberg bằng $n - 1$ phép quay;
- chứng minh rằng QR Householder là ổn định ngược, và rằng Gram-Schmidt cải biên là QR Householder trên một ma trận được độn thêm;
- chặn sự thay đổi của một nghiệm bình phương tối thiểu khi dữ liệu thay đổi, và nói khi nào hệ phương trình chuẩn tốt ngang QR;
- lập và điều chỉnh tỉ lệ hệ mở rộng của một bài toán bình phương tối thiểu;
- dùng QR với chọn trụ theo cột để tìm hạng số, và biết ma trận Kahan mà trên đó phương pháp này thất bại.

## Kiến thức cần có

Từ A1 bạn cần [[qr-factorization|phân tích QR]] (@def:qr-factorization, @thm:qr), [[gram-schmidt|quá trình Gram-Schmidt]] (@alg:gram-schmidt) và [[householder-reflection|phép phản xạ Householder]] (@def:householder-reflection, @prop:orth-householder, @alg:householder-qr). Bạn cũng cần [[normal-equations|hệ phương trình chuẩn]] (@thm:normal-equations), bình phương tối thiểu bằng QR (@thm:least-squares-qr) và độ nhạy của nó theo $b$ (@prop:lsq-sensitivity), và [[pseudoinverse|giả nghịch đảo]] (@thm:pseudoinverse). Từ A2 bạn cần @prop:nla-householder-stable, mệnh đề mà chương này chứng minh. Từ C1 bạn cần điều kiện của hệ phương trình chuẩn (@prop:dls-normal-equations-condition) và sai số ngược của một phép giải tam giác (@thm:dls-triangular-backward). Từ Chương 1 bạn cần [[condition-number|số điều kiện]] và chuẩn 2, và từ Chương 2 mô hình @eq:bks-model và các quy tắc cho $\gamma_n$ (@lem:bks-gamma-rules).
