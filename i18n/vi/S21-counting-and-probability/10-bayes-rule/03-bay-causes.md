---
title: "Nhiều nguyên nhân"
source: content/S21-counting-and-probability/10-bayes-rule/03-bay-causes.md
source_hash: "97b32513"
translator: agent
reviewed_by: ""
---

Trong xét nghiệm y khoa, có hai nguyên nhân cho một kết quả dương tính: bệnh, hoặc một sai lầm của xét nghiệm ở một người khỏe mạnh. Thường có nhiều hơn hai nguyên nhân. Một chiếc điện thoại bị lỗi có thể đến từ một trong ba nhà máy, và một chiếc ô tô có thể ở sau một trong ba cánh cửa. Công thức Bayes áp dụng theo cùng một cách cho mọi phân hoạch.

## Công thức cho một phân hoạch

::: theorem thm:bay-general (Công thức Bayes cho một phân hoạch)
Cho $A_1, A_2, \dots, A_k$ là một phân hoạch của không gian mẫu với $P(A_i) > 0$ với mỗi $i$, và cho $B$ là một biến cố với $P(B) > 0$. Khi đó với mỗi $j$,
$$ P(A_j \mid B) = \frac{P(B \mid A_j) \cdot P(A_j)}{P(B \mid A_1) \cdot P(A_1) + P(B \mid A_2) \cdot P(A_2) + \dots + P(B \mid A_k) \cdot P(A_k)}. $$
:::

::: proof
Theo @thm:cnd-swap, $P(A_j \mid B) \cdot P(B) = P(B \mid A_j) \cdot P(A_j)$. Theo công thức xác suất toàn phần (@thm:cnd-total), $P(B)$ là tổng ở mẫu số. Chia cho $P(B)$.
:::

Công thức của @thm:bay-rule là trường hợp $k = 2$, với phân hoạch $A$ và $A^{c}$. Trong một cây, mỗi $A_i$ là một nhánh của giai đoạn thứ nhất. Tử số là đường đi qua $A_j$ đến $B$, và mẫu số là tổng của tất cả các đường đi kết thúc ở $B$. Các đáp số với $j = 1, \dots, k$ có cùng mẫu số, nên tổng của chúng bằng 1.

::: example ex:bay-phones (Ba nhà máy)
Một cửa hàng bán điện thoại từ ba nhà máy. Nhà máy 1 làm 50% số điện thoại, nhà máy 2 làm 30%, và nhà máy 3 làm 20%. Tỉ lệ điện thoại bị lỗi là 1% với nhà máy 1, 2% với nhà máy 2 và 5% với nhà máy 3. Một khách hàng mang trả lại một chiếc điện thoại bị lỗi. Nhà máy nào có khả năng là nguồn gốc cao nhất?

Các đường đi đến “bị lỗi” có các xác suất
$$ 0.5 \cdot 0.01 = 0.005, \qquad 0.3 \cdot 0.02 = 0.006, \qquad 0.2 \cdot 0.05 = 0.010, $$
với tổng $P(\text{bị lỗi}) = 0.021$. Vì vậy
$$ P(\text{nhà máy } 1 \mid \text{bị lỗi}) = \frac{5}{21}, \qquad P(\text{nhà máy } 2 \mid \text{bị lỗi}) = \frac{6}{21} = \frac{2}{7}, \qquad P(\text{nhà máy } 3 \mid \text{bị lỗi}) = \frac{10}{21}. $$
Nhà máy 3 làm ít điện thoại nhất, nhưng nó là nguồn gốc có khả năng cao nhất của một chiếc điện thoại bị lỗi.
:::

## Ba cánh cửa

Một trò chơi truyền hình có ba cánh cửa đóng. Một chiếc ô tô ở sau một cánh cửa, và một con dê ở sau mỗi cánh cửa còn lại. Bạn chọn cửa 1. Người dẫn chương trình biết ô tô ở đâu. Anh ấy luôn mở một trong hai cửa còn lại có con dê ở phía sau, và anh ấy chọn ngẫu nhiên khi cả hai cửa đó đều giấu một con dê. Giả sử anh ấy mở cửa 3. Sau đó anh ấy cho bạn đổi sang cửa 2. Bạn có nên đổi không?

Nhiều người nói rằng bây giờ hai cánh cửa đang đóng là đồng khả năng. Công thức Bayes nói khác.

::: example ex:bay-doors (Đổi cửa)
Cho $C_i$ là biến cố “ô tô ở sau cửa $i$”, với $P(C_i) = \frac{1}{3}$ với mỗi $i$. Cho $H$ là biến cố “người dẫn chương trình mở cửa 3”. Quy tắc của người dẫn chương trình cho cây của @fig:bay-doors:

- nếu ô tô ở sau cửa 1, anh ấy chọn ngẫu nhiên cửa 2 hoặc cửa 3, nên $P(H \mid C_1) = \frac{1}{2}$;
- nếu ô tô ở sau cửa 2, anh ấy phải mở cửa 3, nên $P(H \mid C_2) = 1$;
- nếu ô tô ở sau cửa 3, anh ấy không thể mở nó, nên $P(H \mid C_3) = 0$.

Mẫu số của @thm:bay-general là $\frac{1}{2} \cdot \frac{1}{3} + 1 \cdot \frac{1}{3} + 0 \cdot \frac{1}{3} = \frac{1}{2}$. Vì vậy
$$ P(C_1 \mid H) = \frac{\frac{1}{6}}{\frac{1}{2}} = \frac{1}{3}, \qquad P(C_2 \mid H) = \frac{\frac{1}{3}}{\frac{1}{2}} = \frac{2}{3}. $$
Nếu bạn đổi sang cửa 2, bạn thắng ô tô với xác suất $\frac{2}{3}$. Nếu bạn giữ cửa 1, bạn thắng với xác suất $\frac{1}{3}$.
:::

::: figure fig:bay-doors {fig=s21-bay-doors width=0.8}
Cây của ba cánh cửa, sau khi bạn chọn cửa 1. Giai đoạn thứ nhất đặt ô tô sau cửa 1, 2 hoặc 3, mỗi cửa với xác suất một phần ba. Giai đoạn thứ hai là cửa mà người dẫn chương trình mở. Hai đường đi kết thúc ở “người dẫn chương trình mở cửa 3” có các xác suất một phần sáu và một phần ba, nên ô tô ở sau cửa 2 thường xuyên gấp đôi so với sau cửa 1.
:::

Một phép đếm cho cùng đáp số. Chơi trò chơi 600 lần. Ô tô ở sau cửa 1 khoảng 200 lần, và người dẫn chương trình mở cửa 3 trong khoảng 100 lần trong số đó. Ô tô ở sau cửa 2 khoảng 200 lần, và người dẫn chương trình mở cửa 3 trong tất cả các lần đó. Vì vậy trong khoảng 300 lần chơi mà người dẫn chương trình mở cửa 3, ô tô ở sau cửa 2 trong khoảng 200 lần.

::: pitfall pit:bay-host (Quy tắc của người dẫn chương trình là quan trọng)
Đáp số $\frac{2}{3}$ dùng quy tắc của người dẫn chương trình: anh ấy biết ô tô ở đâu, và anh ấy luôn cho thấy một con dê. Giả sử thay vào đó một người dẫn chương trình không biết mở ngẫu nhiên cửa 2 hoặc cửa 3, và tình cờ có một con dê ở phía sau. Khi đó $P(H \mid C_1) = \frac{1}{2}$ và $P(H \mid C_2) = \frac{1}{2}$, và bây giờ $P(C_1 \mid H) = P(C_2 \mid H) = \frac{1}{2}$. Cùng một cảnh trên sân khấu có thể có những ý nghĩa khác nhau. Trước khi dùng công thức Bayes, hãy viết ra bằng chứng đã được tạo ra như thế nào.
:::

::: check chk:bay-causes
1. Trong @ex:bay-phones, một chiếc điện thoại không bị lỗi. Tìm xác suất để nó đến từ nhà máy 3.
2. Ba hộp chứa các đồng xu. Hộp 1 có hai đồng xu vàng, hộp 2 có một đồng xu vàng và một đồng xu bạc, và hộp 3 có hai đồng xu bạc. Bạn chọn ngẫu nhiên một hộp và lấy ngẫu nhiên một đồng xu từ hộp đó. Đồng xu là vàng. Tìm xác suất để đồng xu còn lại trong hộp cũng là vàng.
3. Trong trò chơi ba cánh cửa với bốn cánh cửa, bạn chọn cửa 1, và người dẫn chương trình, người biết ô tô ở đâu, mở ngẫu nhiên một trong các cửa 2, 3 và 4 có con dê. Giả sử anh ấy mở cửa 4. Tìm $P(C_1 \mid H)$ và $P(C_2 \mid H)$.
:::
