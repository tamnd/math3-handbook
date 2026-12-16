---
title: Tóm tắt
source: content/S22-statistics/04-normal-curve/summary.md
source_hash: "dcd241a1"
translator: agent
reviewed_by: ""
---

1. Một đường cong mật độ là đồ thị của một hàm số $f \ge 0$ có tổng diện tích dưới nó bằng 1. Diện tích trên một khoảng là tỉ lệ các giá trị thuộc khoảng đó. Chiều cao của đường cong không phải là một tỉ lệ.
2. Diện tích trên một số riêng lẻ bằng 0, nên “nhỏ hơn” và “không quá” cho cùng một tỉ lệ dưới một đường cong mật độ.
3. Một trung vị của đường cong mật độ có diện tích $\frac12$ ở bên trái nó. Một đường cong đối xứng qua $x = c$ có trung vị $c$.
4. Đường cong chuẩn tắc là đồ thị của $\varphi(z) = \frac{1}{\sqrt{2\pi}} e^{-z^2/2}$. Tổng diện tích của nó bằng 1; sự kiện này được dùng mà không chứng minh.
5. Đường cong chuẩn tắc dương, đối xứng qua trục $y$, cao nhất tại 0 với chiều cao $\frac{1}{\sqrt{2\pi}} \approx 0.3989$, và giảm về hai phía.
6. $\Phi(z)$ là diện tích dưới đường cong chuẩn tắc bên trái $z$. Diện tích bên phải $z$ là $1 - \Phi(z)$, diện tích giữa $a$ và $b$ là $\Phi(b) - \Phi(a)$, và $\Phi(-z) = 1 - \Phi(z)$.
7. Đường cong chuẩn có trung bình $\mu$ và độ lệch chuẩn $\sigma$ là đồ thị của $\frac{1}{\sigma}\varphi\left(\frac{x - \mu}{\sigma}\right)$. Đó là đường cong chuẩn tắc được kéo giãn theo chiều ngang với hệ số $\sigma$, nén theo chiều cao với hệ số $\sigma$, và dịch chuyển $\mu$.
8. Dưới đường cong này, diện tích bên trái $x$ là $\Phi\left(\frac{x - \mu}{\sigma}\right)$.
9. Quy tắc 68-95-99,7: khoảng 68%, 95% và 99.7% của một phân phối chuẩn nằm trong phạm vi một, hai và ba độ lệch chuẩn quanh trung bình. Đúng 95% nằm trong phạm vi 1.96 độ lệch chuẩn.
10. Một phân phối nhị thức với $np \ge 10$ và $n(1 - p) \ge 10$ gần với một đường cong chuẩn. Với các số đếm, hãy dùng hiệu chỉnh liên tục: $P(a \le X \le b)$ là diện tích từ $a - \frac12$ đến $b + \frac12$.
11. Một dãy dữ liệu gần chuẩn khi biểu đồ tần số ghép nhóm của nó có một đỉnh và gần đối xứng, và trung bình và trung vị của nó gần nhau. Ngoài ra, khoảng 68% và 95% các giá trị phải nằm trong phạm vi một và hai độ lệch chuẩn quanh trung bình.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varphi(z)$ | chiều cao của đường cong chuẩn tắc tại $z$ | @sec:nor-standard |
| $\Phi(z)$ | diện tích dưới đường cong chuẩn tắc bên trái $z$ | @sec:nor-areas |
| $\mu$ | trung bình của một đường cong chuẩn | @sec:nor-any |
| $\sigma$ | độ lệch chuẩn của một đường cong chuẩn | @sec:nor-any |
