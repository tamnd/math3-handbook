---
title: "Một bản đồ vô hạn với bốn màu"
source: content/F8-model-theory/02-compactness-uses/01-cpct-opening.md
source_hash: "c07c4621"
translator: agent
reviewed_by: ""
---

Ta cần vài khái niệm về đồ thị. Một *đồ thị* là một tập $V$ các đỉnh cùng với một tập các cạnh, trong đó mỗi cạnh là một cặp $\{v, w\}$ gồm hai đỉnh khác nhau. Với $W \subseteq V$, *đồ thị con cảm sinh* trên $W$ có tập đỉnh là $W$ và có mọi cạnh nối các đỉnh của $W$ với nhau. Cho $k \geq 1$. Một *cách tô $k$ màu* cho mỗi đỉnh một trong các màu $1, \dots, k$, sao cho hai đầu của mỗi cạnh có màu khác nhau.

## Ba đồ thị có quy luật

::: example ex:cpct-grids (Một đường đi và hai lưới)

1. Đường đi vô hạn có các đỉnh là $\mathbb{Z}$ và các cạnh là $\{n, n + 1\}$. Tô các số chẵn bằng màu 1 và các số lẻ bằng màu 2. Đây là một cách tô 2 màu.
2. Lưới vô hạn có các đỉnh là $\mathbb{Z}^2$, và đỉnh $(x, y)$ được nối với $(x + 1, y)$ và với $(x, y + 1)$. Tính chẵn lẻ của $x + y$ là một cách tô 2 màu, vì nó thay đổi dọc theo mỗi cạnh.
3. Thêm một đường chéo vào mỗi ô vuông: nối cả $(x, y)$ với $(x + 1, y + 1)$. Bây giờ ba đỉnh $(0, 0)$, $(1, 0)$ và $(1, 1)$ đôi một được nối với nhau, nên hai màu là không đủ. Số dư của $x + y$ khi chia cho 3 là một cách tô 3 màu, vì dọc theo các cạnh, tổng $x + y$ tăng thêm 1 hoặc 2.
:::

Ở đây một công thức cho ta màu của mỗi đỉnh. Với một đồ thị không có quy luật, ta không thể mong có một công thức. Ta chỉ giả sử rằng các đồ thị con cảm sinh hữu hạn có cách tô màu.

## Từ các mảnh hữu hạn đến toàn bộ

::: theorem thm:cpct-de-bruijn-erdos (De Bruijn và Erdős)
Cho $k \geq 1$, và cho $G$ là một đồ thị với tập đỉnh $V$ tùy ý. Nếu mỗi đồ thị con cảm sinh hữu hạn của $G$ có một cách tô $k$ màu, thì $G$ có một cách tô $k$ màu.
:::

::: proof
Nếu $V$ rỗng thì không có gì để tô. Cho $V$ khác rỗng.

*Bước 1, các ký hiệu mới.* Lấy một hằng $c_v$ cho mỗi đỉnh $v$, và các vị từ một ngôi $P_1, \dots, P_k$. Đọc $P_i(c_v)$ là “đỉnh $v$ có màu $i$”.

*Bước 2, các câu.* Cho $\Sigma$ chứa các câu sau:

- câu $P_1(c_v) \vee \dots \vee P_k(c_v)$ với mỗi đỉnh $v$;
- câu $\neg (P_i(c_v) \wedge P_i(c_w))$ với mỗi cạnh $\{v, w\}$ và mỗi $i \leq k$.

*Bước 3, một phần hữu hạn.* Một phần hữu hạn của $\Sigma$ chỉ chứa các hằng của hữu hạn đỉnh. Cho $W$ là một tập đỉnh hữu hạn, khác rỗng và chứa tất cả các đỉnh ấy.

*Bước 4, một mô hình của phần hữu hạn.* Lấy một cách tô $k$ màu cho đồ thị con cảm sinh trên $W$. Cho miền là $V$, cho $c_v$ có giá trị $v$, và cho $P_i$ là tập các đỉnh trong $W$ có màu $i$. Các câu của phần hữu hạn chỉ nói về các đỉnh trong $W$, và với các đỉnh ấy chúng đúng.

Theo tính compact (@thm:lsk-compactness), tập $\Sigma$ có một mô hình $\mathfrak{M}$. Cho đỉnh $v$ màu $i$ nhỏ nhất có $\mathfrak{M} \models P_i(c_v)$. Theo loại câu thứ nhất, có một $i$ như vậy. Theo loại câu thứ hai, hai đầu của một cạnh không bao giờ nhận cùng một $i$. Vậy đây là một cách tô $k$ màu của $G$.
:::

::: lean thm:cpct-de-bruijn-erdos
:::

Mô hình $\mathfrak{M}$ có thể có những phần tử không phải là đỉnh. Ta chỉ nhìn vào các tên $c_v$, và mỗi đỉnh đều có một tên.

Ngôn ngữ này có $\lvert V \rvert$ hằng, và nó không đếm được nếu $V$ không đếm được. Định lý compact cho phép điều đó.

F2 xét trường hợp đếm được bằng các biến mệnh đề (@ex:psc-four-colors), và @exr:psc-de-bruijn-erdos hỏi về trường hợp tổng quát. Các câu $P_i(c_v)$ làm công việc của các biến ấy. Từ Mục 2.4 trở đi ta cần các câu có lượng từ, và khi đó logic mệnh đề là không đủ.

## Bản đồ

Bây giờ cho $G$ được vẽ trên mặt phẳng không có hai cạnh nào cắt nhau, như trong @fig:cpct-opening. Khi đó mỗi đồ thị con cảm sinh hữu hạn cũng được vẽ mà không có hai cạnh nào cắt nhau. *Định lý bốn màu* nói rằng mỗi đồ thị hữu hạn thuộc loại này có một cách tô 4 màu [@appel1977; @robertson1997]. Định lý ấy có một chứng minh dài với nhiều phần việc do máy tính làm, và ta dùng định lý mà không chứng minh. Với $k = 4$, @thm:cpct-de-bruijn-erdos trả lời câu hỏi ở phần mở đầu: đồ thị vô hạn có một cách tô 4 màu. Không kết quả nào khác của chương này dùng định lý bốn màu.

## Tính hữu hạn được dùng ở đâu

Định lý không còn đúng với vô hạn màu. Cho $V$ không đếm được, và nối mọi cặp đỉnh với nhau. Mỗi đồ thị con cảm sinh hữu hạn tô được bằng các màu trong $\mathbb{N}$. Một cách tô cả đồ thị bằng các màu trong $\mathbb{N}$ sẽ là một đơn ánh từ $V$ vào $\mathbb{N}$, và không có đơn ánh nào như vậy. Chứng minh hỏng ở Bước 2. Điều kiện “đỉnh $v$ có một trong các màu $0, 1, 2, \dots$” sẽ là tuyển của vô hạn công thức, và đó không phải là một câu bậc nhất.

::: check chk:cpct-opening

1. Chứng minh viết ra bao nhiêu câu cho một tam giác và $k = 3$?
2. Trong một mô hình của $\Sigma$, hai vị từ $P_i$ và $P_j$ có nhất thiết phải rời nhau không? Chứng minh xử lý điều này ở chỗ nào?
3. Trong một đồ thị, mỗi đồ thị con cảm sinh hữu hạn có một cách tô 3 màu, nhưng một trong số đó không có cách tô 2 màu. Định lý nói gì về cả đồ thị?
:::
