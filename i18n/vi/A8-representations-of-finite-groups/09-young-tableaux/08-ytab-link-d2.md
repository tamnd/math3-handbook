---
title: "Phân hoạch và bảng trong D1 và D2"
source: content/A8-representations-of-finite-groups/09-young-tableaux/08-ytab-link-d2.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Phân hoạch và bảng trong D1 và D2 {#sec:ytab-d2-link link=D2}

Mục này nối chương với D2, và phần còn lại của sách không phụ thuộc vào nó.

Các đặc trưng bất khả quy của $S_n$ được đánh chỉ số bởi các phân hoạch của $n$. D1, ở Mục 7.5, đếm các phân hoạch này bằng tích Euler $\sum_n p(n)x^n = \prod_{k \ge 1}(1 - x^k)^{-1}$. Vậy $S_n$ có $p(n)$ đặc trưng bất khả quy, và $p(4) = 5$, $p(5) = 7$, $p(6) = 11$ cho kích thước của các bảng đặc trưng ở Chương 8.

Các cách điền của @def:ytab-kostka là các bảng nửa chuẩn của @def:lgv-semistandard-tableau có nội dung $\mu$. D2 đếm mọi bảng nửa chuẩn có hình dạng $\lambda$ với các phần tử không quá $m$ bằng định thức của @thm:lgv-tableau-count. Sắp xếp chúng theo nội dung làm mịn phép đếm này, và các nội dung là phân hoạch cho các số Kostka. Với $\lambda = (2, 1)$ và $m = 2$, hai bảng của D2 có các nội dung $(2, 1)$ và $(1, 2)$, và $K_{(2, 1)(2, 1)} = 1$.

Tương ứng Robinson-Schensted biến @prop:ytab-sum-squares thành một song ánh [@sagan2001, Chapter 3]. Đọc một hoán vị $\sigma$ như từ $\sigma(1)\sigma(2)\cdots\sigma(n)$, và chèn lần lượt từng chữ của nó vào một bảng $P$. Để chèn $x$ vào một hàng, đặt $x$ vào chỗ của phần tử nhỏ nhất lớn hơn $x$, rồi chèn phần tử đó vào hàng tiếp theo. Nếu không có phần tử nào lớn hơn, đặt $x$ vào cuối hàng. Một bảng thứ hai $Q$ ghi lại mỗi bước kết thúc ở ô nào. Khi đó $\sigma \mapsto (P, Q)$ là một song ánh từ $S_n$ lên tập các cặp bảng chuẩn cùng hình dạng. Schensted chứng tỏ rằng hàng đầu tiên của $P$ dài bằng dãy con tăng dài nhất của $\sigma$. Knuth mở rộng ánh xạ này cho các ma trận số nguyên không âm và các cặp bảng nửa chuẩn [@sagan2001, Chapter 4]. Theo quy tắc Young, $\langle \xi^\mu, \xi^\nu \rangle = \sum_\lambda K_{\lambda\mu}K_{\lambda\nu}$, và theo @prop:symr-gram, đó là số ma trận có các tổng hàng $\mu$ và các tổng cột $\nu$. Ánh xạ của Knuth chứng minh đẳng thức này bằng một song ánh.

Theo @prop:ytab-sum-squares, các số $(f^\lambda)^2/n!$ với $\lambda \vdash n$ là các xác suất của một độ đo trên tập các phân hoạch của $n$, gọi là độ đo Plancherel. Đó là phân phối của hình dạng của $P$ khi $\sigma$ ngẫu nhiên đều. Vershik và Kerov [@vershik1977], và cùng lúc đó Logan và Shepp [@logan1977], đã tìm ra hình dạng của một biểu đồ ngẫu nhiên lớn. Vẽ biểu đồ với các ô cạnh $\sqrt{2}$, và xoay nó $45$ độ sao cho góc ngoài của ô $(1, 1)$ nằm ở gốc tọa độ và biểu đồ nằm phía trên các đường $v = |u|$. Thu nhỏ nó theo tỉ lệ $\sqrt{n}$. Khi đó cạnh trên tiến tới đường cong
$$ \Omega(u) = \frac{2}{\pi}\Big(u\arcsin\frac{u}{2} + \sqrt{4 - u^2}\Big) \quad (|u| \le 2), \qquad \Omega(u) = |u| \quad (|u| > 2) . $$
@fig:ytab-limit-shape so sánh một biểu đồ ngẫu nhiên cỡ $1000$ với đường cong này. Hàng đầu tiên có độ dài gần $2\sqrt{n}$, và dãy con tăng dài nhất của một hoán vị ngẫu nhiên cũng vậy.

::: figure fig:ytab-limit-shape {fig=a8-ytab-limit-shape width=0.95}
Hình dạng của $P$ với một hoán vị ngẫu nhiên của $1000$ số, được xoay và thu nhỏ như trong bài, so với đường cong giới hạn $\Omega$ của Vershik, Kerov, Logan và Shepp. Cạnh của biểu đồ luôn nằm sát đường cong.
:::
