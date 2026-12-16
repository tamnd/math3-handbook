---
title: Vành, iđêan và đồng cấu
source: content/A4-rings/01-rings-ideals/index.md
source_hash: "ddd965b8"
translator: agent
reviewed_by: ""
---

Hãy viết ra bảng nhân của chiếc đồng hồ mười hai giờ, $\mathbb{Z}/12$, như trong @fig:rng-opening. Một số hàng chứa một số $1$: các số $1$, $5$, $7$ và $11$ có nghịch đảo. Các hàng khác chứa một số $0$ ở ngoài cột đầu tiên: $3 \cdot 4 = 0$ và $2 \cdot 6 = 0$, mặc dù không thừa số nào bằng $0$. Mọi hàng khác không đều thuộc một trong hai loại này, và không hàng nào thuộc cả hai. Các số nguyên không có những tích như vậy, và các số hữu tỉ có nghịch đảo cho mọi số khác không. Chiếc đồng hồ nằm giữa hai loại đó.

::: figure fig:rng-opening {fig=a4-rng-opening width=0.75}
Bảng nhân của $\mathbb{Z}/12$. Tiêu đề của các phần tử khả nghịch $1, 5, 7, 11$ có một màu, và tiêu đề của các ước của không $2, 3, 4, 6, 8, 9, 10$ có màu khác. Một ô chứa $0$ được tô đậm, và một ô chứa $1$ được khoanh tròn. Mỗi ô được khoanh tròn nằm trong hàng của một phần tử khả nghịch, và mỗi hàng khác không không có ô khoanh tròn nào thì có một ô đậm ở ngoài cột của $0$.
:::

Một vành là một tập với một phép cộng và một phép nhân tuân theo các quy tắc thông thường của số học, có thể trừ $ab = ba$ và sự tồn tại của nghịch đảo. Các số nguyên, các số nguyên modulo $n$, các đa thức, các ma trận vuông và các hàm số thực đều là vành. A3 nghiên cứu từng phép toán một. Tập sách này nghiên cứu hai phép toán gắn với nhau bởi luật phân phối, và mối liên kết đó cho những hiện tượng mới: các ước của không, các phần tử khả nghịch, và các iđêan, vốn đóng vai trò mà các nhóm con chuẩn tắc đóng đối với nhóm.

Chương này phát biểu các tiên đề và thu thập các ví dụ. Sau đó chương nghiên cứu các phần tử đặc biệt của một vành, các vành con, các ánh xạ giữ cả hai phép toán, và các iđêan. Chương kết thúc bằng một ứng dụng đầu tiên của iđêan: một vành giao hoán là một trường khi và chỉ khi nó không có iđêan nào ngoài hai iđêan hiển nhiên.

## Mục tiêu

Học xong chương này, bạn có thể:

- kiểm tra xem một tập với hai phép toán có phải là một vành không, và suy ra các quy tắc như $0a = 0$ và $(-a)b = -(ab)$ từ các tiên đề;
- tính toán trong $\mathbb{Z}/n$, trong các vành ma trận, trong các vành đa thức, trong $\mathbb{Z}[i]$ và trong các quaternion;
- tìm các phần tử khả nghịch, các ước của không, các phần tử lũy linh và các phần tử lũy đẳng của một vành như $\mathbb{Z}/n$;
- kiểm tra xem một tập con có phải là một vành con hay một iđêan không, và một ánh xạ có phải là một đồng cấu vành không;
- tìm hạt nhân và ảnh của một đồng cấu vành;
- tìm các iđêan của $\mathbb{Z}$ và của $\mathbb{Z}/n$, và lập tổng, tích và giao của hai iđêan;
- quyết định khi nào một vành là một trường từ các iđêan của nó.

## Kiến thức cần có

Từ tập sách đi kèm về chứng minh, bạn cần [[equivalence-relation|quan hệ tương đương]] (Chương 6), [[divides|tính chia hết]], [[greatest-common-divisor|ước chung lớn nhất]] và [[extended-euclidean-algorithm|thuật toán Euclid mở rộng]] (Chương 8), và [[residue-class|lớp đồng dư]] và [[congruence|đồng dư]] (Chương 9). Từ A1 bạn cần [[matrix-product|tích các ma trận]] (Chương 3), [[field|trường]] (Chương 4) và [[determinant]] (Chương 7). Từ A3 bạn cần [[group|nhóm]] và [[abelian-group|nhóm abel]] (Chương 1), [[subgroup|nhóm con]] (Chương 2), [[group-homomorphism|đồng cấu]] cùng với [[group-kernel|hạt nhân]] của chúng (Chương 3), và [[class-equation|phương trình lớp]] (Chương 4) cho một bài tập.
