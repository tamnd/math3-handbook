---
title: "Hệ phi tuyến trơn"
source: content/N11-elliptic-equations/12-elliptic-systems/06-esy-giusti-miranda.md
source_hash: "f010a106"
translator: agent
reviewed_by: ""
---

## Có phải lỗi tại bước nhảy của hệ số không?

Trong ví dụ của De Giorgi, các hệ số có một điểm kỳ dị tại $0$, và nghiệm cũng kỳ dị tại chính điểm đó. Theo @thm:esy-linear, một hệ tuyến tính với hệ số trơn có nghiệm trơn. Nhưng trong các ứng dụng, hệ số phụ thuộc vào nghiệm, như độ dẫn nhiệt phụ thuộc vào nhiệt độ. Khi đó hệ số cũng kém trơn như nghiệm.

Với một phương trình, Chương 9 giải quyết được bài toán này: nghiệm liên tục Hölder, nên các hệ số cũng vậy, và khi đó @thm:esc-divergence áp dụng được. Với hệ, lập luận này không có bước đầu tiên. Cùng năm với bài báo của De Giorgi, Giusti và Miranda tìm ra một hệ cho thấy điều đó [@giustimiranda1968].

::: proposition prop:esy-giusti-miranda (Một hệ trơn có nghiệm kỳ dị)
Cho $n = N \ge 3$, và với $z \in \mathbb{R}^n$ đặt
$$ B(z) = I + \frac{4}{n - 2} \, \frac{z \otimes z}{1 + |z|^2} , \qquad A(z) \xi = \xi + (B(z) : \xi) \, B(z) . $$ {#eq:esy-gm-system}
Các hệ số của $A$ là những hàm trơn và bị chặn của $z$, và $A$ thỏa mãn điều kiện Legendre với $a_0 = 1$. Hàm $u(x) = \frac{x}{|x|}$ thuộc $H^1(B_1; \mathbb{R}^n)$, và nó là một nghiệm yếu của
$$ \operatorname{div} \big( A(u) \nabla u \big) = 0 \qquad \text{trong } B_1 . $$ {#eq:esy-gm-equation}
:::

@exr:esy-giusti-miranda-proof yêu cầu chứng minh mệnh đề này. Đó là phép tính của mục trước với $\gamma = 1$. Tại $z = u(x)$ ta có $|z| = 1$, và do đó $B(u(x)) = I + \frac{2}{n-2} \, \omega \otimes \omega$. Với một ma trận $pI + q \, \omega \otimes \omega$ thay cho $B$, divergence của thông lượng bằng $0$ khi và chỉ khi
$$ 1 + p^2 = (n - 2) \, p q . $$ {#eq:esy-gm-condition}
Khi chọn $p = 1$, ta được $q = \frac{2}{n-2}$. Thừa số $\frac{1}{1 + |z|^2}$ bằng $\frac12$ trên mặt cầu đơn vị, và nó giữ cho các hệ số bị chặn và trơn với mọi $z$ khác. @fig:esy-hedgehog cho thấy nghiệm này.

::: figure fig:esy-hedgehog {fig=n11-esy-hedgehog width=0.95}
Trường $u = \frac{x}{|x|}$. (a) Trên một mặt phẳng qua $0$: mọi mũi tên có độ dài $1$. (b) Thành phần thứ nhất $u^1 = \cos\theta$ trên mặt phẳng này, là hàm của góc $\theta$. Nó nhận cùng các giá trị trên mọi đường tròn nhỏ quanh $0$, nên $u$ không có giới hạn tại $0$.
:::

::: example ex:esy-hedgehog-energy (Năng lượng của con nhím)
Lấy $n = 3$. Theo @eq:esy-dg-gradient với $\gamma = 1$, ta có $\nabla u = \frac1r (I - \omega \otimes \omega)$ và $|\nabla u|^2 = \frac{2}{r^2}$. Vậy
$$ \int_{B_r} |\nabla u|^2 \, dx = \int_0^r \frac{2}{s^2} \, 4\pi s^2 \, ds = 8\pi r . $$ {#eq:esy-hedgehog-energy}
Năng lượng trong hình cầu $B_r$ tiến tới $0$, nhưng chỉ nhanh như $r$. Với một hàm có gradient bị chặn, năng lượng đó không vượt quá $C r^3$.
:::

## Nghiệm kỳ dị tại một điểm, nhưng lý thuyết không hỏng

Trong cả hai ví dụ, nghiệm trơn ở ngoài một điểm. Các điểm xấu có thể lấp đầy một đường, một mặt hay cả một hình cầu không? Mục sau trả lời câu hỏi này cho các hệ có dạng @eq:esy-gm-equation: các điểm xấu tạo thành một tập nhỏ.

Bài báo của Giusti và Miranda xuất phát từ tích phân $\int \big( |\nabla v|^2 + (B(v) : \nabla v)^2 \big) \, dx$. Nếu đạo hàm của nó tại $u$ bằng $0$, thì $u$ thỏa mãn @eq:esy-gm-equation với thêm một số hạng, đến từ đạo hàm của $B(v)$ theo $v$. Với $u = \frac{x}{|x|}$, số hạng này cũng bằng $0$: khi $|z| = 1$, đạo hàm của $B$ tại $z$ theo một hướng $h$ là một tổ hợp của $h \otimes z + z \otimes h$ và $z \otimes z$, và cả hai đều có tích với $I - z \otimes z$ bằng $0$. Vậy một tích phân biến phân trơn có một điểm tới hạn kỳ dị.

@thm:edg-smooth cũng không có kết quả tương tự cho hệ. Các tích phân $\int G(\nabla v) \, dx$ với $G$ trơn và lồi đều có thể có những hàm cực tiểu không trơn. Šverák và Yan tìm được những hàm cực tiểu như vậy mà không liên tục Lipschitz [@sverakyan2002]. Mooney và Savin có các ví dụ khi số chiều nhỏ [@mooneysavin2016].

::: check chk:esy-giusti-miranda
1. Tính $|\nabla u|^2$ với $u = \frac{x}{|x|}$ trong $\mathbb{R}^n$. Với những $n$ nào thì năng lượng trong $B_1$ hữu hạn?
2. Kiểm tra @eq:esy-gm-condition với ma trận $B$ của @prop:esy-giusti-miranda.
3. Tìm một cận trên $a_1$ cho hệ @eq:esy-gm-system đúng với mọi $z$.
:::
