---
title: "Phương trình phi tuyến cấp một và phương trình Hamilton-Jacobi"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/index.md
source_hash: "654f241c"
translator: agent
reviewed_by: ""
---

Một cánh đồng cỏ khô có dạng một hình elip với các bán trục $2$ và $1$. Lửa bùng lên dọc toàn bộ bờ của cánh đồng cùng một lúc. Trời không có gió, và mặt lửa tiến vào trong với tốc độ $1$ theo hướng pháp tuyến của nó. Khi nào lửa tới điểm $x$? Gọi $u(x)$ là thời điểm đó. Ở những nơi hàm $u$ trơn, nó tăng với tốc độ $1$ dọc theo pháp tuyến của mặt lửa, nên $|\nabla u| = 1$. @fig:phj-opening cho thấy các mặt lửa.

::: figure fig:phj-opening {fig=n9-phj-opening width=0.85}
Các mặt sóng xuất phát từ elip $\frac{x^2}{4} + y^2 = 1$ và di chuyển với tốc độ $1$. Các mặt sóng tại các thời điểm $\frac14, \frac12, \frac34$ ở bên trong và tại thời điểm $\frac12$ ở bên ngoài là các đường mảnh. Ở bên ngoài chúng vẫn trơn. Ở bên trong, sau thời điểm $\frac12$ mỗi mặt sóng có hai điểm gãy. Các điểm gãy chạy dọc đoạn thẳng đậm từ $(-\frac32, 0)$ đến $(\frac32, 0)$, và điểm cháy sau cùng là tâm, tại thời điểm $1$.
:::

Phương trình $|\nabla u| = 1$ có cấp một, nhưng nó không tuyến tính theo các đạo hàm. Chương 2 đã giải các phương trình tựa tuyến tính bằng những đường cong mang theo giá trị của $u$. Ở đây các đường cong còn phải mang theo cả độ dốc $\nabla u$, vì chính độ dốc chỉ cho chúng biết phải đi về đâu.

Các điểm gãy như vậy cũng xuất hiện với phương trình $u_t + H(\nabla u) = 0$, phương trình mô tả các mặt sóng chuyển động, các tia sáng và chuyển động của các hệ cơ học. Nếu cho phép có điểm gãy, nhiều hàm thỏa mãn phương trình tại hầu hết mọi điểm, và chỉ một trong số đó là thời điểm lửa tới. Đó là hàm nào? Với $H$ lồi, một công thức dạng cực tiểu cho câu trả lời: lửa đi theo đường ngắn nhất. Các định lý trung tâm của chương chứng minh rằng công thức này giải phương trình tại hầu hết mọi điểm. Chúng cũng chứng minh rằng một chặn một phía cho các sai phân cấp hai của nó làm cho nó duy nhất.

## Mục tiêu

Sau chương này bạn có thể:

- viết hệ đặc trưng của $F(\nabla u, u, x) = 0$, và quyết định xem dữ kiện trên một mặt có xác định một nghiệm trơn gần một điểm hay không;
- dựng các nghiệm mới như bao hình của các nghiệm đã biết;
- tính khoảng cách tới một đường cong trơn và tìm những điểm nơi các pháp tuyến của nó gặp nhau lần đầu;
- tìm thời điểm mà nghiệm trơn của $u_t + H(\nabla u) = 0$ kết thúc;
- tính $L$ từ $H$, và dùng công thức Hopf-Lax để giải bài toán Cauchy với mọi thời điểm;
- giải thích vì sao “tại hầu hết mọi điểm” chưa đủ cho tính duy nhất, và chứng minh tính duy nhất cho các nghiệm nửa lõm;
- tính nghiệm trên một lưới trong thời gian tuyến tính, và tính một hàm khoảng cách bằng các lượt quét.

## Kiến thức cần có

Từ Chương 2 bạn cần hệ đặc trưng và định lý tồn tại địa phương (@def:pfo-characteristic-system, @thm:pfo-local) cùng thời điểm vỡ (@thm:pfo-breaking). Từ N4 bạn cần sự phụ thuộc trơn của nghiệm vào giá trị ban đầu (@cor:dep-ck). Từ N2 bạn cần định lý hàm ẩn và định lý hàm ngược (@thm:implicit-function, @thm:inverse-function) cùng các hàm lồi nhiều biến (@def:convex-function-rn, @prop:ext-convex-tangent).

@sec:phj-hopf-lax và @sec:phj-uniqueness dùng tích phân Lebesgue: định lý Fubini, định lý hội tụ bị trội, và một sự kiện về hàm Lipschitz. Một hàm Lipschitz trên một khoảng thì khả vi hầu khắp nơi và bằng tích phân của đạo hàm của nó (@thm:ldiff-ftc). Hai mục này cũng dùng [[mollifier|các hàm làm trơn]].

Như trước đây, các hàm đều là hàm thực, và $\nabla u$ là gradient chỉ theo các biến không gian. Ký hiệu $D_pF$ là gradient của $F$ theo biến $p$, và $DH$ là gradient của $H$. Một hàm trên $\mathbb{R}^n \times [0, T)$ thuộc lớp $C^1$ hay $C^2$ nếu các đạo hàm của nó tới cấp đó tồn tại và liên tục, với đạo hàm một phía theo $t$ tại $t = 0$. Một hàm $f$ là Lipschitz với hằng số $K$ nếu $|f(x) - f(y)| \le K|x - y|$ với mọi $x, y$ (@def:mcont-lipschitz).
