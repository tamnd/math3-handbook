---
title: "Dàn Young"
source: content/A8-representations-of-finite-groups/08-symmetric-group/06-symr-lattice.md
source_hash: "7453ea6a"
translator: agent
reviewed_by: ""
---

Các bậc trong các bảng cho đến giờ có một quy luật mà các biểu đồ giải thích được. Gộp tất cả các phân hoạch của mọi $n \ge 0$ lại với nhau, với phân hoạch rỗng $\emptyset$ ứng với $n = 0$. Sắp thứ tự chúng theo quan hệ bao hàm giữa các biểu đồ. Một phân hoạch $\lambda$ của $n$ phủ một phân hoạch $\mu$ của $n - 1$ khi biểu đồ của $\lambda$ là biểu đồ của $\mu$ thêm một ô. Tập được sắp thứ tự này là dàn Young, và @fig:symr-young-lattice vẽ nó đến $n = 5$.

::: figure fig:symr-young-lattice {fig=a8-symr-young-lattice width=0.95}
Dàn Young từ biểu đồ rỗng lên đến bảy phân hoạch của $5$, mỗi $n$ một tầng. Một cạnh nối hai biểu đồ khác nhau một ô. Số bên cạnh mỗi biểu đồ là $f^\lambda$, số đường đi từ biểu đồ rỗng lên đến nó. Số này bằng tổng các số của những biểu đồ ở tầng ngay dưới mà biểu đồ đó phủ.
:::

Gọi $f^\lambda$ là số đường đi $\emptyset = \lambda^{(0)}, \lambda^{(1)}, \dots, \lambda^{(n)} = \lambda$ trong đó mỗi biểu đồ phủ biểu đồ đứng trước nó. Bước cuối của một đường đi thêm một ô vừa là ô cuối hàng vừa là ô cuối cột của nó trong $\lambda$. Vậy $f^\emptyset = 1$ và
$$ f^\lambda = \sum_{\mu} f^\mu , $$
với tổng lấy trên các $\mu$ mà $\lambda$ phủ. Một đường đi chính là một cách điền $1, \dots, n$ vào $\lambda$ sao cho các hàng tăng từ trái sang phải và các cột tăng từ trên xuống dưới. Để có cách điền, ta viết $k$ vào ô được thêm ở bước $k$. Lấy đối xứng mọi biểu đồ của một đường đi qua đường chéo cho một đường đi đến $\lambda'$, nên $f^{\lambda'} = f^\lambda$.

Với $n = 4$, hệ thức truy hồi cho các số $f^\lambda = 1, 3, 2, 3, 1$ ứng với $(4), (3, 1), (2, 2), (2, 1, 1), (1^4)$. Với $n = 5$, nó cho $1, 4, 5, 6, 5, 4, 1$ ứng với $(5), (4, 1), \dots, (1^5)$. Đây là các bậc trong các bảng của $S_4$ và $S_5$. Với $n = 6$, các bậc mà @alg:symr-gram-schmidt tìm được cũng lại là các $f^\lambda$, chẳng hạn $\chi^{(3, 2, 1)}(1) = f^{(3, 2, 1)} = 16$. Chương 9 chứng minh rằng $\chi^\lambda(1) = f^\lambda$ với mọi $\lambda$, và dựng một cơ sở của một môđun có đặc trưng $\chi^\lambda$, được đánh chỉ số bởi các đường đi đến $\lambda$.

Ví dụ, đường đi $\emptyset, (1), (2), (2, 1), (3, 1), (3, 2)$ thêm các ô của nó lần lượt vào hàng thứ nhất, hàng thứ nhất, hàng thứ hai, hàng thứ nhất và hàng thứ hai. Nó cho cách điền có các hàng $1, 2, 4$ và $3, 5$. Mỗi hàng và mỗi cột của cách điền này đều tăng, và mỗi cách điền như vậy của $(3, 2)$ đến từ đúng một đường đi.

Các cạnh của dàn cũng xuất hiện trong các bảng. Thu hẹp các đặc trưng của $S_4$ về nhóm con $S_3$ gồm các hoán vị giữ cố định $4$. Các lớp của $1$, $(1\ 2)$ và $(1\ 2\ 3)$ trong $S_3$ nằm trong các lớp cùng tên trong $S_4$. Vậy $\chi^{(3, 1)} = 3, 1, -1, 0, -1$ thu hẹp thành $3, 1, 0$, tức là $\chi^{(3)} + \chi^{(2, 1)}$. Tương tự, $\chi^{(2, 2)}$ thu hẹp thành $\chi^{(2, 1)}$, và $\chi^{(2, 1, 1)}$ thu hẹp thành $\chi^{(2, 1)} + \chi^{(1^3)}$. Trong mỗi trường hợp, các thành phần là các phân hoạch mà $\lambda$ phủ, mỗi phân hoạch một lần. Chương 9 chứng minh quy tắc này với mọi $n$ trong Mục 9.5, và khi đó hệ thức truy hồi của $f^\lambda$ cho $\chi^\lambda(1) = f^\lambda$ bằng quy nạp theo $n$.

Hai tổng trên tầng $n$ của dàn báo trước các kết quả về sau. Thứ nhất,
$$ \sum_\lambda (f^\lambda)^2 = n! . $$
Với $n = 5$, đây là $1 + 16 + 25 + 36 + 25 + 16 + 1 = 120$. Một khi đã biết $\chi^\lambda(1) = f^\lambda$, đẳng thức này chính là @cor:chor-sum-squares, và Chương 9 cũng chứng minh nó từ dàn trong Mục 9.5. Thứ hai, các tổng $\sum_\lambda f^\lambda$ bằng $1, 2, 4, 10, 26$ với $n = 1, \dots, 5$. Đây là số các hoán vị $\sigma \in S_n$ với $\sigma^2 = 1$. Với $n = 4$, có phép đồng nhất, $6$ phép chuyển vị và $3$ tích của hai phép chuyển vị rời nhau, tổng cộng $10$. Chương 10 chứng minh điều này trong Mục 10.4, cùng với sự kiện từ Chương 9 rằng mỗi biểu diễn bất khả quy của $S_n$ có thể viết bằng các ma trận hữu tỉ.

::: check chk:symr-lattice
1. Tính $f^{(3, 2, 1)}$ từ hệ thức truy hồi và các số ứng với $n = 5$.
2. Liệt kê năm cách điền $(3, 2)$ có các hàng và các cột tăng.
3. Kiểm tra $\sum_\lambda f^\lambda = 26$ với $n = 5$ bằng cách đếm các hoán vị của $\{1, \dots, 5\}$ có bình phương bằng $1$.
:::
