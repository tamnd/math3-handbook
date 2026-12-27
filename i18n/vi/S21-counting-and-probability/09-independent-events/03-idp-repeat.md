---
title: "Các phép thử lặp lại"
source: content/S21-counting-and-probability/09-independent-events/03-idp-repeat.md
source_hash: "5030476d"
translator: agent
reviewed_by: ""
---

Hầu hết các ứng dụng của tính độc lập liên quan đến hơn hai biến cố: mười lần tung một đồng xu, bốn lần gieo một con xúc xắc, một trăm bộ phận của một cỗ máy. Mục này mở rộng định nghĩa cho nhiều biến cố, rồi giải bài toán của de Méré.

## Ba biến cố trở lên

Với ba biến cố, kiểm tra từng cặp là chưa đủ. Ví dụ tiếp theo chỉ ra lý do.

::: example ex:idp-pairwise (Các cặp là chưa đủ)
Tung hai đồng xu cân đối. Cho $A$ là “đồng xu thứ nhất ra mặt ngửa”, $B$ là “đồng xu thứ hai ra mặt ngửa”, và $C$ là “hai đồng xu ra hai mặt khác nhau”. Bốn kết quả HH, HT, TH, TT là đồng khả năng, nên
$$ \begin{gathered} P(A) = P(B) = P(C) = \tfrac{1}{2}, \\ P(A \cap B) = P(\{\text{HH}\}) = \tfrac{1}{4}, \quad P(A \cap C) = P(\{\text{HT}\}) = \tfrac{1}{4}, \quad P(B \cap C) = P(\{\text{TH}\}) = \tfrac{1}{4}. \end{gathered} $$
Vì vậy mỗi cặp là độc lập. Nhưng $A \cap B \cap C = \emptyset$: nếu cả hai đồng xu đều ra mặt ngửa, chúng không khác nhau. Vì vậy $P(A \cap B \cap C) = 0$, chứ không phải $\frac{1}{8}$. Nếu ta biết $A$ và $B$, ta biết rằng $C$ đã không xảy ra.
:::

Vì vậy với ba biến cố, ta yêu cầu quy tắc tích đúng cho mỗi cặp và cũng đúng cho cả ba biến cố cùng nhau. Với $n$ biến cố, ta yêu cầu nó đúng cho mọi nhóm từ hai biến cố trở lên.

::: definition def:idp-mutual (Các biến cố độc lập toàn phần) {lean="none: the school form of ProbabilityTheory.iIndepSet for finitely many events"}
Các biến cố $A_1, A_2, \ldots, A_n$ là độc lập toàn phần khi, với mọi cách chọn hai biến cố trở lên trong số đó, xác suất để mọi biến cố được chọn cùng xảy ra bằng tích các xác suất của chúng. Với ba biến cố $A$, $B$, $C$, điều này có nghĩa là bốn đẳng thức:
$$ \begin{gathered} P(A \cap B) = P(A) P(B), \quad P(A \cap C) = P(A) P(C), \quad P(B \cap C) = P(B) P(C), \\ P(A \cap B \cap C) = P(A) P(B) P(C). \end{gathered} $$
:::

Trong sách này, “độc lập” cho hơn hai biến cố luôn có nghĩa là độc lập toàn phần.

## Các phép thử độc lập

Một [[trial|phép thử]] là một lần lặp lại một thí nghiệm: một lần tung, một lần gieo, một cú sút. Trong một mô hình tốt của các lần gieo lặp lại, mỗi lần gieo không phụ thuộc vào các lần khác.

::: definition def:idp-trials (Các phép thử độc lập) {lean="none: a finite product of probability spaces, ProbabilityTheory.iIndepFun of the coordinates"}
Một dãy phép thử là một dãy **các phép thử độc lập** khi mọi danh sách biến cố $A_1, A_2, \ldots, A_n$, trong đó $A_i$ chỉ phụ thuộc vào phép thử thứ $i$, là độc lập toàn phần. Khi đó
$$ P(A_1 \cap A_2 \cap \cdots \cap A_n) = P(A_1) \cdot P(A_2) \cdots P(A_n). $$
:::

Với một mô hình hữu hạn, điều này khớp với phép đếm. Bốn lần gieo một con xúc xắc có $6^4 = 1296$ kết quả đồng khả năng (Chương 7). Các kết quả không có mặt 6 là các dãy bốn số từ 1 đến 5, nên có $5^4 = 625$ kết quả như vậy, và $\frac{625}{1296} = \left(\frac{5}{6}\right)^4$. Quy tắc tích cho các phép thử cho cùng đáp số với ít công sức hơn.

## Ít nhất một

Câu hỏi thường gặp nhất về các phép thử là: xác suất có ít nhất một lần thành công là bao nhiêu? Cách trực tiếp phải cộng nhiều trường hợp. Dùng phần bù thì nhanh.

::: theorem thm:idp-at-least-one (Ít nhất một lần thành công)
Trong $n$ phép thử độc lập, mỗi phép thử có xác suất thành công $p$, xác suất có ít nhất một lần thành công là
$$ 1 - (1 - p)^n. $$
:::

::: proof
Phần bù của “ít nhất một lần thành công” là “không có lần thành công nào”, tức là thất bại ở mọi phép thử. Mỗi lần thất bại có xác suất $1 - p$. Do tính độc lập, xác suất của $n$ lần thất bại là $(1 - p)^n$. Lấy 1 trừ đi số đó.
:::

::: example ex:idp-de-mere (Bài toán của de Méré)
Một con xúc xắc, bốn lần gieo: $p = \frac{1}{6}$, nên xác suất có ít nhất một mặt 6 là
$$ 1 - \left(\tfrac{5}{6}\right)^4 = 1 - \tfrac{625}{1296} = \tfrac{671}{1296} \approx 0.518. $$
Kết quả này khớp với @ex:eql-four-rolls. Hai con xúc xắc, 24 lần gieo: hai mặt 6 có xác suất $p = \frac{1}{36}$, nên
$$ 1 - \left(\tfrac{35}{36}\right)^{24} \approx 1 - 0.509 = 0.491. $$
Ván cược thứ nhất có lợi và ván cược thứ hai bất lợi. Với 25 lần gieo hai con xúc xắc, xác suất là $1 - \left(\frac{35}{36}\right)^{25} \approx 0.506$, nên 25 là số lần gieo nhỏ nhất làm cho ván cược thứ hai có lợi.
:::

Tỉ lệ thức của de Méré sai vì $1 - (1 - p)^n$ không tỉ lệ với $n$. Với $n$ nhỏ, nó gần bằng $np$, nhưng nó không bao giờ lớn hơn $np$, và nó không bao giờ vượt quá 1. @fig:idp-opening cho thấy các đường cong uốn cong như thế nào.

## Cây cho các phép thử

Một cây cho thấy các kết quả của một vài phép thử. Mỗi tầng là một phép thử, và do tính độc lập, xác suất trên các nhánh là như nhau ở mọi tầng.

::: example ex:idp-three-shots (Ba cú sút)
Một cầu thủ đá phạt đền thành công với xác suất $p = 0.8$, độc lập ở mỗi cú sút, và sút ba lần (@fig:idp-trials). Viết $q = 1 - p = 0.2$. Đúng một bàn thắng xảy ra trên ba đường đi: GMM, MGM và MMG. Mỗi đường đi có xác suất $p q^2 = 0.8 \cdot 0.04 = 0.032$. Vì vậy
$$ P(\text{đúng một bàn thắng}) = 3 p q^2 = 0.096. $$
:::

::: figure fig:idp-trials {fig=s21-idp-trials width=0.8}
Một cây cho ba cú sút độc lập, với ghi bàn G có xác suất $p$ và sút trượt M có xác suất $q = 1 - p$. Xác suất của một đường đi là tích các nhánh của nó. Ba đường đi có đúng một bàn thắng được đánh dấu. Mỗi đường đi có xác suất $p q^2$.
:::

Cây có tám đường đi. Chương 12 đếm các đường đi có $k$ lần thành công trong $n$ phép thử bằng một hệ số nhị thức.

::: pitfall pit:idp-due (Ngụy biện của người chơi cờ bạc)
Một đồng xu cân đối ra mặt ngửa năm lần liên tiếp. Nhiều người cảm thấy rằng bây giờ “đến lượt” mặt sấp. Nhưng các phép thử là độc lập, nên xác suất ra mặt sấp ở lần tung tiếp theo vẫn là $\frac{1}{2}$. Một [[streak|chuỗi kết quả liên tiếp]] không thay đổi đồng xu. Cảm giác ngược lại, rằng chuỗi sẽ tiếp tục, cũng sai vì cùng lý do. Các chuỗi dài gồm các kết quả giống nhau xuất hiện thường xuyên hơn mọi người nghĩ: trong 100 lần tung một đồng xu cân đối, xác suất có một chuỗi từ 5 mặt giống nhau trở lên là khoảng 0.97.
:::

::: check chk:idp-repeat
1. Tung một đồng xu cân đối 6 lần. Tìm xác suất có ít nhất một mặt ngửa.
2. Gieo một con xúc xắc 3 lần. Tìm xác suất để cả ba lần đều ra số chẵn, và xác suất để đúng một lần ra mặt 6.
3. Ba biến cố đôi một độc lập. Bạn có thể nói rằng chúng độc lập toàn phần không?
:::
