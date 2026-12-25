---
title: "Phương pháp năng lượng và tính duy nhất"
source: content/N9-partial-differential-equations/08-energy-methods/index.md
source_hash: "508ea2ea"
translator: agent
reviewed_by: ""
---

Một thanh nóng và một dây căng bắt đầu với cùng một hình dạng, và hai đầu của cả hai đều được giữ ở $0$. Thanh nguội đi và quên hình dạng ban đầu. Dây dao động, và nếu không có ma sát thì nó dao động mãi mãi. Một con số duy nhất phân biệt hai trường hợp này. Với thanh, đó là tích phân của $u^2$, và số này giảm. Với dây, đó là tổng của động năng và năng lượng đàn hồi, và số này không đổi (@fig:pne-opening).

::: figure fig:pne-opening {fig=n9-pne-opening width=0.75}
Hai năng lượng trên khoảng $(0, 1)$ với giá trị $0$ tại hai đầu, mỗi năng lượng được chia cho giá trị của nó tại $t = 0$. Giá trị ban đầu là $g(x) = \sin \pi x + \frac12 \sin 3\pi x$. Phương trình truyền nhiệt $u_t = u_{xx}$ cho $\frac12 \int_0^1 u^2 \, dx$, còn phương trình sóng $u_{tt} = u_{xx}$ với $u_t = 0$ tại $t = 0$ cho $\frac12 \int_0^1 (u_t^2 + u_x^2) \, dx$.
:::

Ta có thể theo dõi một tích phân như vậy chỉ nhờ phương trình, khi chưa biết công thức nào cho $u$. Một nghiệm với dữ kiện $0$ có năng lượng $0$, nên nó bằng $0$. Do đó bài toán có nhiều nhất một nghiệm. Chương này dùng ý tưởng đó cho cả ba phương trình mẫu, và luôn theo cùng một cách: nhân, lấy tích phân từng phần, rồi nhìn dấu.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh tính duy nhất cho các bài toán Dirichlet, Neumann và Robin, và cho nhiệt và sóng trên một tập bị chặn;
- tìm hàm có tích phân Dirichlet nhỏ nhất, và nói khi nào không có hàm như vậy;
- chứng minh rằng sóng có tốc độ hữu hạn trong mọi số chiều, và rằng bài toán Cauchy trong $\mathbb{R}^3$ đặt chỉnh;
- chặn tốc độ suy giảm của nhiệt và của sóng tắt dần, và chứng minh rằng quá khứ của một dòng nhiệt là duy nhất;
- tìm năng lượng mà một lược đồ sai phân bảo toàn hoặc làm mất đi.

## Kiến thức cần có

Từ cuốn sách này: nguyên lý cực đại cho hàm điều hòa (Chương 3), công thức Kirchhoff và lược đồ nhảy cóc (Chương 6). Cũng từ cuốn sách này: không gian năng lượng và các trị riêng của toán tử Laplace (Chương 7). Các Mục 8.1, 8.4 và 8.5 không dùng Chương 7. Từ N6: phép lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative). Từ N7: định lý Riesz-Fréchet (@thm:hilb-riesz-frechet).

Trong chương này, $U$ là một tập con mở của $\mathbb{R}^n$, $n \ge 1$. Khi ta dùng pháp tuyến đơn vị hướng ra ngoài $\nu$ hoặc một tích phân trên $\partial U$, thì $U$ bị chặn và $\partial U$ trơn. Với $n = 1$, điều này có nghĩa là tập đó là hợp của hữu hạn khoảng, đôi một cách nhau một đoạn có độ dài dương. Khi đó tích phân trên $\partial U$ là một tổng theo các đầu mút. Câu *lớp $C^k$ trên $\bar U$* có nghĩa là: lớp $C^k$ trên một tập mở chứa $\bar U$. Với $\bar U \times [0, T]$ và $\bar U \times (0, T]$, ta lấy một tập con mở của $\mathbb{R}^{n+1}$ theo cùng cách đó. Định lý divergence @eq:plp-divergence đúng cho các hàm như vậy. Với $\mathbb{R}^n \times [0, T]$, và với $\Omega \times [0, T]$ trong đó $\Omega$ mở, ta theo quy ước của Chương 6. Theo quy ước đó, các đạo hàm khi $0 < t < T$ thác triển được thành các hàm liên tục khi $0 \le t \le T$. Các hàm đều là hàm thực, còn $\lVert \cdot \rVert$ và $\langle \cdot, \cdot \rangle$ là chuẩn và tích trong của $L^2(U)$.
