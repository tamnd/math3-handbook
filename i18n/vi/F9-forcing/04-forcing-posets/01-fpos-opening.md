---
title: "Một tập con mới của ω"
source: content/F9-forcing/04-forcing-posets/01-fpos-opening.md
source_hash: "eed61ec3"
translator: agent
reviewed_by: ""
---

Có người đưa cho bạn một danh sách $a_0, a_1, a_2, \dots$ các tập con của $\omega$. Bạn muốn có một tập $b \subseteq \omega$ không nằm trong danh sách.

## Năm tập và tập thứ sáu

Giả sử danh sách bắt đầu như sau:
$$ a_0 = \emptyset, \quad a_1 = \omega, \quad a_2 = \{0, 2, 4, \dots\}, \quad a_3 = \{2, 3, 5, 7, \dots\}, \quad a_4 = \{0, 1, 4, 9, \dots\} . $$
Ta dựng $b$ từ các mẩu hữu hạn. Một *mẩu* là một tập hữu hạn các quyết định có dạng “$k$ thuộc $b$” hoặc “$k$ không thuộc $b$”. Ta viết một mẩu dưới dạng một hàm hữu hạn $p$ với các giá trị 0 và 1. Giá trị $p(k) = 1$ nói rằng $k \in b$, và $p(k) = 0$ nói rằng $k \notin b$. Nếu $p$ không có giá trị tại $k$ thì chưa có gì được quyết định về $k$.

Ta bắt đầu với mẩu rỗng $p_0 = \emptyset$. Bây giờ ta đi qua danh sách, và mỗi lần ta quyết định càng ít càng tốt.

- Yêu cầu $b \ne a_0$. Ta quyết định $0 \in b$. Mẩu nhận được là $p_1 = \{(0, 1)\}$.
- Yêu cầu $b \ne a_1$. Ta quyết định $1 \notin b$. Mẩu nhận được là $p_2 = \{(0, 1), (1, 0)\}$.
- Yêu cầu $b \ne a_2$. Tập các số chẵn chứa 0 và không chứa 1, giống như mẩu của ta. Vậy ta cần một quyết định mới, và ta chọn $2 \notin b$. Mẩu nhận được là $p_3 = \{(0, 1), (1, 0), (2, 0)\}$.
- Yêu cầu $b \ne a_3$. Số 0 thuộc $b$ và không phải là số nguyên tố. Ta không phải làm gì.
- Yêu cầu $b \ne a_4$. Số 1 là số chính phương và không thuộc $b$. Lần này ta cũng không phải làm gì.

Đây là các hàng của @fig:fpos-opening. Sau năm bước ta biết ba giá trị của $b$. Dù sau này ta quyết định thế nào về $3, 4, 5, \dots$, tập $b$ vẫn khác năm tập đầu tiên của danh sách. Nếu tiếp tục như vậy, ta đáp ứng yêu cầu “$b \ne a_n$” với mỗi $n$. Các mẩu lớn dần, và cùng nhau chúng cho một tập $b$ không nằm trong danh sách. (Nếu có một $k$ không bao giờ được quyết định thì ta để $k$ ở ngoài $b$.)

Đây là lập luận đường chéo của Cantor với nhiều tự do hơn: với mỗi yêu cầu, ta dùng một số bất kỳ còn tự do.

## Yêu cầu là gì?

Phương pháp này cũng dùng được cho các yêu cầu khác. Ví dụ:

- tập $b$ có một phần tử lớn hơn 1000;
- tập $b$ chứa 100 số liên tiếp;
- trong các số nhỏ hơn $m$, hơn 90 phần trăm thuộc $b$, với một $m \ge 1000$ nào đó.

Mỗi yêu cầu này có thể được đáp ứng bằng một mẩu hữu hạn, và *có thể đáp ứng nó từ mỗi mẩu mà ta đã có*. Lấy yêu cầu thứ ba và một mẩu chỉ quyết định về các số nhỏ hơn $k$. Ta để các số nhỏ hơn $k$ chưa được quyết định ở ngoài $b$, rồi ta quyết định $n \in b$ với $n = k, k + 1, \dots, m - 1$. Tỉ lệ các phần tử của $b$ trong các số nhỏ hơn $m$ ít nhất là $(m - k)/m$. Với $m = 10 k + 1000$, tỉ lệ này lớn hơn $9/10$.

Hãy so sánh với mong muốn “$0 \in b$”. Mong muốn này có thể được đáp ứng bằng một mẩu, nhưng không phải từ mỗi mẩu: sau quyết định $0 \notin b$ thì không còn cách nào nữa. Còn mong muốn “$b$ hữu hạn” không bao giờ được đáp ứng bằng một mẩu, vì mỗi mẩu vẫn còn có thể lớn thêm. Ta không gọi hai mong muốn này là yêu cầu. Vậy một yêu cầu được cho bởi một tập $D$ các mẩu có tính chất sau: mỗi mẩu $p$ có một mở rộng $q \supseteq p$ với $q \in D$. Tập $b$ đáp ứng yêu cầu $D$ nếu có một mẩu thuộc $D$ mà mọi quyết định của nó đều đúng với $b$.

## Có bao nhiêu yêu cầu?

Nếu các yêu cầu tạo thành một danh sách $D_0, D_1, D_2, \dots$ thì có một tập $b$ đáp ứng tất cả. Bước thứ $n$ lo cho $D_n$.

Một tập không thể đáp ứng *mọi* yêu cầu. Cho $b$ là một tập bất kỳ, và đặt $D_b$ là tập các mẩu không khớp với $b$ ở một vị trí nào đó. Mỗi mẩu $p$ có một mở rộng thuộc $D_b$: lấy một số $k$ mà $p$ không quyết định, và quyết định về $k$ ngược với $b$. Vậy $D_b$ là một yêu cầu, và $b$ không đáp ứng yêu cầu này. Mỗi tập đều thất bại trước yêu cầu phải khác chính nó.

Bây giờ cho $M$ là một mô hình bắc cầu đếm được của ZFC, theo nghĩa của Mục 1.7. Chỉ có đếm được yêu cầu là phần tử của $M$, vì $M$ đếm được. Vậy có một tập $b$ đáp ứng mỗi yêu cầu của $M$. Với mỗi $a \in M$ thỏa mãn $a \subseteq \omega$, yêu cầu $D_a$ thuộc $M$, vì $M$ định nghĩa được yêu cầu này từ $a$. Vậy $b \ne a$, và $b$ là một tập số tự nhiên không thuộc $M$.

Tập $b$ trông như thế nào? Ta không thể nêu tên một phần tử nào của $b$, vì phép dựng phụ thuộc vào một danh sách mọi yêu cầu của $M$. Nhưng ta biết nhiều điều về $b$. Tập $b$ chứa 100 số liên tiếp, và cũng chứa một triệu số liên tiếp, vì đây là các yêu cầu của $M$. Cùng lý do đó, có một triệu số liên tiếp không thuộc $b$. Với vô hạn số $m$, hơn 99 phần trăm các số nhỏ hơn $m$ thuộc $b$. Với vô hạn số $m$ khác, ít hơn 1 phần trăm các số nhỏ hơn $m$ thuộc $b$. Vậy $b$ không giống kết quả của việc tung đồng xu, khi mà bạn chờ đợi tỉ lệ này ở gần một nửa. Mỗi tính chất mà $M$ mô tả được bằng một yêu cầu là một tính chất của $b$. Theo nghĩa này, $b$ không có nét nào đặc biệt.

::: check chk:fpos-opening
1. Đặt $a_5 = \{0, 5, 10, \dots\}$ là tập tiếp theo của danh sách. Mẩu $p_3$ có đáp ứng yêu cầu $b \ne a_5$ không? Nếu không, hãy cho một mở rộng đáp ứng yêu cầu này.
2. Trong các mong muốn sau, mong muốn nào là yêu cầu: “$5 \notin b$”; “có một bội của 5 không thuộc $b$”; “trong các số nhỏ hơn $m$, tập $b$ chứa nhiều số chẵn hơn số lẻ, với một $m \ge 1$ nào đó”?
3. Giả sử $b$ đáp ứng mỗi yêu cầu là phần tử của $M$. Chỉ ra rằng $b$ chứa vô hạn số nguyên tố.
:::
