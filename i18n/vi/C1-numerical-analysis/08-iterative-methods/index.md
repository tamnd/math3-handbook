---
title: Phương pháp lặp cho hệ tuyến tính
source: content/C1-numerical-analysis/08-iterative-methods/index.md
source_hash: "dab98095"
translator: agent
reviewed_by: ""
---

Đặt một tấm phẳng được đốt nóng lên một lưới $64 \times 64$ điểm và hỏi nhiệt độ tại mỗi điểm. Các phương trình tạo thành một hệ tuyến tính cấp 4,096 với nhiều nhất năm phần tử khác không trên mỗi hàng. @fig:itm-opening cho thấy bốn cách giải hệ này mà không bao giờ phân tích ma trận. Mỗi cách chỉ nhân với ma trận hoặc quét qua lưới. Sau 300 vòng quét, phương pháp Jacobi và phương pháp Gauss-Seidel chưa thu được một chữ số nào. Phương pháp giảm dư liên tiếp thu được 11 chữ số, và phương pháp gradient liên hợp đạt 8 chữ số sau khoảng 120 bước. Cả bốn phương pháp có chi phí mỗi bước gần bằng nhau. Chúng khác nhau ở cách sai số giảm từ bước này sang bước sau, và chương này giải thích vì sao.

::: figure fig:itm-opening {fig=c1-itm-opening width=0.9}
Phần dư tương đối $\lVert b - A x_k \rVert_2 / \lVert b \rVert_2$ của bốn phương pháp trên bài toán mẫu với $64 \times 64$ ẩn và $f = 1$, theo bước $k$. Phương pháp Jacobi (màu xám) và phương pháp Gauss-Seidel (màu đen, nét mảnh) hầu như không thay đổi sau 300 bước. SOR với tham số tốt nhất giảm đều. Phương pháp gradient liên hợp (màu nhấn) lúc đầu tăng lên trên 1 một chút, rồi giảm nhanh nhất.
:::

Chương 7 giải $Ax = b$ bằng phép khử. Với các ma trận thưa lớn sinh ra từ các phương trình vi phân trong hai và ba chiều, phép khử lấp đầy các số không, và các nhân tử không còn vừa bộ nhớ. Một phương pháp lặp dựng một dãy $x_0, x_1, \dots$ hội tụ đến $x$, và dừng khi phần dư nhỏ. Chúng ta nghiên cứu các phương pháp cổ điển (Jacobi, Gauss-Seidel và SOR) như các phép tách của ma trận, rồi xem $Ax = b$ với $A$ đối xứng xác định dương như một bài toán cực tiểu, điều này dẫn đến phương pháp gradient liên hợp và phép tiền điều kiện.

Các chương trình nằm trong `examples/C1/iterative/`, và các chương trình vẽ hình nằm trong `figs/C1/`.

## Mục tiêu

Học xong chương này, bạn có thể:

- lập toán tử Laplace rời rạc trong một và hai chiều, tìm các giá trị riêng và vectơ riêng của nó, và ước lượng số điều kiện của nó;
- viết một phương pháp lặp dưới dạng một phép tách, và xác định sự hội tụ và tốc độ của nó từ bán kính phổ của ma trận lặp;
- chạy các phương pháp Jacobi, Gauss-Seidel và SOR, chứng minh khi nào chúng hội tụ, và chọn tham số giảm dư cho bài toán mẫu;
- giải thích phương pháp đường dốc nhất và phương pháp gradient liên hợp như các phương pháp cực tiểu hóa một hàm bậc hai, và chặn sai số của chúng bằng số điều kiện;
- tiền điều kiện phương pháp gradient liên hợp bằng bộ tiền điều kiện Jacobi hoặc bộ tiền điều kiện Cholesky không đầy đủ, và đếm khối lượng tính toán của mỗi phương pháp trên bài toán mẫu.

## Kiến thức cần có

Từ Chương 6, bạn cần sai phân trung tâm cấp hai và sai số của nó (@prop:qdr-central-error). Từ Chương 7, bạn cần các ma trận băng (@def:dls-band), các ma trận chéo trội ngặt (@def:dls-diagonally-dominant) và [[fill-in|phần tử lấp đầy]] (@def:dls-fill-in). Từ Chương 4, bạn cần các đa thức Chebyshev (@def:bap-chebyshev-t) và độ lớn của chúng bên ngoài $[-1, 1]$ (@eq:bap-chebyshev-outside). Từ A2, bạn cần [[spectral-radius|bán kính phổ]] và công thức Gelfand (@thm:man-gelfand), và [[conjugate-gradient|phương pháp gradient liên hợp]] với tính chất tối ưu của nó (@thm:nla-cg-optimal). Từ A1, bạn cần [[positive-definite|các ma trận xác định dương]] và [[condition-number|số điều kiện]]. Từ N2, bạn cần [[gradient-descent|phương pháp hạ gradient]].
