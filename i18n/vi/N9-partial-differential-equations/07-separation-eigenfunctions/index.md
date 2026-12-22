---
title: "Phương pháp tách biến và khai triển theo hàm riêng"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/index.md
source_hash: "8a164f57"
translator: agent
reviewed_by: ""
---

Một thanh mảnh đang ấm, và cả hai đầu của nó được nhúng vào nước đá đang tan. Thanh nguội đi như thế nào? @fig:psv-opening cho thấy câu trả lời của chương này. Nhiệt độ lúc đầu là một tổng của các sóng sin. Mỗi sóng giữ hình dạng của nó và chỉ nhỏ dần, sóng ngắn nhỏ đi nhanh hơn nhiều so với sóng dài. Sau một thời gian ngắn, chỉ còn lại sóng dài nhất.

::: figure fig:psv-opening {fig=n9-psv-opening width=0.95}
Một thanh $0 < x < 1$ với hai đầu ở nhiệt độ $0$ và giá trị ban đầu $g = \sin \pi x + \frac35 \sin 2\pi x + \frac25 \sin 3\pi x$. (a) Nghiệm của $u_t = u_{xx}$ tại các thời điểm $t = 0$, $0.01$, $0.03$ và $0.1$. (b) Ba sóng của $g$. (c) Độ lớn của chúng, $e^{-\pi^2 t}$, $\frac35 e^{-4\pi^2 t}$ và $\frac25 e^{-9\pi^2 t}$, theo thời gian.
:::

Cùng ý tưởng đó dùng được cho một cái trống, cho một hình cầu, và cuối cùng cho mọi tập mở bị chặn. Các sóng của một tập là các hàm riêng của toán tử Laplace triệt tiêu trên biên. Chúng chỉ có công thức với một vài hình dạng, nhưng chúng luôn tồn tại. Số lượng của chúng tuân theo một luật đơn giản: các trị riêng cho biết thể tích của tập.

## Mục tiêu

Sau chương này bạn có thể:

- giải phương trình truyền nhiệt và phương trình sóng trên một khoảng bằng chuỗi, và nói rõ dữ kiện được nhận theo nghĩa nào;
- giải các bài toán trên hình chữ nhật, hình tròn và hình cầu bằng các hàm sin, hàm Bessel và hàm điều hòa cầu, và chứng minh rằng các hệ này đầy đủ;
- chứng minh rằng toán tử Laplace trên một tập mở bị chặn có một hệ trực chuẩn đầy đủ gồm các hàm riêng, và các hàm này trơn ở bên trong;
- giải phương trình truyền nhiệt trên một tập như vậy, cùng với tốc độ tắt dần;
- so sánh các trị riêng của những tập khác nhau, và chặn trên chúng bằng các hàm thử nghiệm;
- chứng minh luật Weyl cho số các trị riêng, và tính các trị riêng đầu tiên trên một lưới.

## Kiến thức cần có

Từ N9, bạn cần các hàm điều hòa, tính chất giá trị trung bình, nguyên lý cực đại và bổ đề Weyl (Chương 3). Bạn cũng cần công thức Poisson cho hình cầu (Chương 4) và nguyên lý cực đại cho phương trình truyền nhiệt (Chương 5). Từ N4: bài toán trị riêng trên một khoảng, và các hàm Bessel và Legendre. Từ N7: các hệ trực chuẩn đầy đủ và định lý phổ cho toán tử tự liên hợp compact. Từ N3 và N6: định lý Stone-Weierstrass và định lý Kolmogorov-Riesz, và các lớp trù mật trong $L^2$. Từ N8: định lý Fejér.

Các hàm đều là hàm thực, trừ khi văn bản nói khác. Ta viết $\langle u, v \rangle = \int_U u v \, dx$ và $\lVert u \rVert$ cho tích vô hướng và chuẩn của $L^2(U)$. Các trị riêng được liệt kê theo thứ tự tăng dần, mỗi trị riêng lặp lại số lần bằng số chiều của không gian riêng của nó.
