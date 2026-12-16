---
title: "Giải một phương trình: phương pháp chia đôi, phương pháp Newton và điểm bất động"
source: content/C1-numerical-analysis/02-nonlinear-equations/index.md
source_hash: "6ca4219c"
translator: agent
reviewed_by: ""
---

Năm 1669, Newton giải $x^3 - 2x - 5 = 0$ bằng một phương pháp mà, ở dạng hiện đại, thay đường cong bằng tiếp tuyến của nó ở mỗi bước. @fig:nle-opening so sánh phương pháp của ông với phương pháp chia đôi trên cùng phương trình đó.

::: figure fig:nle-opening {fig=c1-nle-opening width=0.9}
Phương pháp Newton và phương pháp chia đôi trên $x^3 - 2x - 5 = 0$. Các tiếp tuyến từ $x_0 = 3$ cho $x_1 = 2.36$ và $x_3 = 2.0951$, cách nghiệm $p = 2.0945515$ không quá $6 \cdot 10^{-4}$. Sau bốn lần chia đôi, các đoạn của phương pháp chia đôi vẫn có độ dài $0.0625$.
:::

Phương pháp chia đôi an toàn nhưng chậm; phương pháp Newton nhanh khi ở gần nghiệm và có thể thất bại khi ở xa nghiệm. Chương này đo tốc độ của các phương pháp như vậy bằng bậc của chúng, và xây dựng các phương pháp vừa an toàn vừa nhanh. Chương trình bày phương pháp dây cung, phép lặp điểm bất động với phép tăng tốc Aitken, phương pháp Newton và phương pháp cát tuyến, và phương pháp Brent, lựa chọn chuẩn trong các thư viện. Hai mục cuối tìm nghiệm của đa thức và giải hệ phương trình.

Mọi lần chạy đều dùng phương trình của Newton khi có thể, với nghiệm $p = 2.0945514815423265$ trong độ chính xác kép. Các chương trình nằm trong `examples/C1/roots/`.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm một nghiệm bằng phương pháp chia đôi, phương pháp dây cung và phương pháp Illinois, và chọn một phép thử dừng;
- tìm bậc và hằng số sai số tiệm cận của một phép lặp điểm bất động từ các đạo hàm của ánh xạ lặp;
- tăng tốc một phép lặp tuyến tính bằng quá trình $\Delta^2$ của Aitken và phương pháp Steffensen;
- chứng minh sự hội tụ bậc hai địa phương của phương pháp Newton, và xử lý một nghiệm bội;
- chứng minh rằng phương pháp cát tuyến có bậc $\phi = (1 + \sqrt{5})/2$, và so sánh chi phí của nó với phương pháp Newton;
- giải thích cách phương pháp Brent kết hợp phương pháp chia đôi, phương pháp cát tuyến và nội suy bậc hai ngược;
- tìm các nghiệm của một đa thức bằng phương pháp Newton với phép hạ bậc theo một thứ tự ổn định;
- giải một hệ phương trình phi tuyến bằng phương pháp Newton, và chặn sai số của nó.

## Kiến thức cần có

Từ N1, bạn cần [[bisection-method|phương pháp chia đôi]] cùng tốc độ của nó và giới hạn của nó trong số học dấu phẩy động (@prop:bisection-rate, @prop:num-bisection-rounding), [[order-of-convergence|bậc hội tụ]] (@def:order-of-convergence), [[contraction|ánh xạ co]] và [[fixed-point|điểm bất động]] của chúng (@thm:contraction-fixed-point), và [[newton-method|phương pháp Newton]] (@thm:newton-quadratic). Từ N2, bạn cần [[jacobian-matrix|ma trận Jacobi]] và [[mean-value-inequality|bất đẳng thức giá trị trung bình]]. Từ Chương 1, bạn cần lược đồ Horner (@sec:flp-horner) và điều kiện của một nghiệm (@eq:flp-root-shift).
