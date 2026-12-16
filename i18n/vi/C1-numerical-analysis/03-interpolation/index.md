---
title: Nội suy đa thức và hiện tượng Runge
source: content/C1-numerical-analysis/03-interpolation/index.md
source_hash: "9235a144"
translator: agent
reviewed_by: ""
---

Qua $n + 1$ điểm có hoành độ khác nhau có đúng một đa thức bậc không quá $n$. Nếu các điểm nằm trên đồ thị của một hàm trơn, ta mong đa thức này tiến đến hàm số khi $n$ tăng. @fig:itp-opening cho thấy hy vọng này có thể thất bại nặng nề, và việc chọn các điểm quyết định điều đó.

::: figure fig:itp-opening {fig=c1-itp-opening width=0.95}
Hàm Runge $f(x) = 1/(1 + 25 x^2)$ (màu nhấn) và đa thức nội suy bậc 10 của nó (màu đen) trên $[-1, 1]$. Bên trái: trên 11 điểm cách đều, đa thức vọt lên đến $1.96$ ở gần hai đầu, nơi $f$ nhỏ hơn $0.06$. Bên phải: trên 11 điểm Chebyshev, dồn về phía hai đầu, sai số lớn nhất là $0.13$.
:::

Chương này tính các đa thức nội suy theo ba cách và so sánh chúng. Cơ sở đơn thức dẫn đến một ma trận có điều kiện xấu. Công thức trọng tâm và dạng Newton tốn $O(n)$ phép toán cho mỗi điểm sau một bước khởi đầu $O(n^2)$. Sau đó chương này chứng minh công thức sai số, dùng hằng số Lebesgue để đo mức phép nội suy có thể khuếch đại một sai số, và chỉ ra vì sao điểm Chebyshev là an toàn. Chương kết thúc với nội suy Hermite và spline bậc ba.

Các chương trình nằm trong `examples/C1/interp/`, và mỗi hình được vẽ bởi một chương trình trong `figs/C1/` có kiểm tra các con số của hình.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng bài toán nội suy có một nghiệm, và giải thích vì sao ma trận Vandermonde là một cách tồi để tìm nghiệm đó;
- tính giá trị một đa thức nội suy bằng công thức trọng tâm và bằng dạng Newton, và thêm một điểm vào dữ liệu;
- tính các tỉ sai phân và liên hệ chúng với đạo hàm;
- chặn sai số của phép nội suy bằng đạo hàm cấp $n + 1$ và đa thức nút;
- giải thích hiện tượng Runge bằng hằng số Lebesgue, và chọn các điểm tránh được nó;
- dựng một đa thức nội suy Hermite và một spline bậc ba tự nhiên hoặc có ràng buộc đầu mút, và phát biểu tính chất độ cong nhỏ nhất của spline tự nhiên.

## Kiến thức cần có

Từ S17, bạn cần đa thức nội suy và sự tồn tại của nó (@def:rft-interpolating, @thm:rft-interpolation). Từ A2, bạn cần [[lagrange-basis|cơ sở Lagrange]] (@def:dual-lagrange-basis, @prop:dual-lagrange). Từ N1, bạn cần định lý Rolle (@thm:rolle), định lý Taylor (@thm:taylor-lagrange), [[uniform-norm|chuẩn đều]] (@def:uniform-norm) và định lý xấp xỉ Weierstrass (@thm:weierstrass-approximation). Chương 1 cung cấp lược đồ Horner (@def:flp-horner).
