---
title: Phép đẳng luân trong mặt phẳng
source: content/F14-monoidal-categories/03-string-diagrams/05-strd-isotopy.md
source_hash: "be2b8fc0"
translator: agent
reviewed_by: ""
---

Ta vẽ các đường cong, và các hộp ở độ cao bất kỳ. Một hình vẽ như thế có nghĩa gì trước khi có người cắt nó thành các dải? Joyal và Street trả lời câu hỏi này năm 1991. Tập sách không phụ thuộc vào định lý của họ, vì mỗi hình trong tập sách biểu thị một danh sách các tầng.

::: definition def:strd-progressive (Đồ thị phẳng tiến)
Cho $y_0 < y_1$ là các số thực. Một **đồ thị phẳng tiến** trong dải $\mathbb{R} \times [y_0, y_1]$ gồm hữu hạn điểm ở bên trong dải, gọi là các *nút*, và hữu hạn đường cong, gọi là các *cạnh*, sao cho

1. mỗi cạnh có dạng $\{ (x(y), y) : y \in J \}$ với một hàm liên tục $x$ trên một đoạn $J \subseteq [y_0, y_1]$ có độ dài dương;
2. mỗi đầu của một cạnh là một nút hoặc nằm trên một trong hai đường thẳng $y = y_0$ và $y = y_1$;
3. hai cạnh chỉ gặp nhau tại các nút là đầu của cả hai, và không cạnh nào có một nút ở bên trong nó.
:::

Theo điều kiện 1, mỗi sợi luôn đi xuống. Tại một nút, các cạnh đến từ phía trên có một thứ tự từ trái sang phải, và các cạnh đi xuống cũng vậy.

Một *cách gán nhãn* cho đồ thị bằng một bộ ký hiệu $\Sigma$ đặt một chữ trên mỗi cạnh và một hộp trên mỗi nút. Các chữ của các cạnh đến một nút từ phía trên phải lập thành nguồn của hộp tại đó, và các chữ của các cạnh đi xuống phải lập thành đích của nó. Các chữ trên đường phía trên lập thành nguồn $p$ của đồ thị, và các chữ trên đường phía dưới lập thành đích $q$ của nó. Một *phép biến dạng* là một họ các đồ thị tiến có nhãn trong dải, mỗi $t \in [0, 1]$ một đồ thị, trong đó các nút và các cạnh chuyển động liên tục và các nhãn giữ nguyên. @fig:strd-isotopy cho thấy một phép biến dạng.

::: figure fig:strd-isotopy {fig=f14-strd-isotopy width=0.95}
Bên trái và ở giữa: một đồ thị phẳng tiến trước và sau một phép biến dạng. Hộp $g$ chuyển lên trên hộp $f$, và mọi sợi luôn đi xuống. Bên phải: sợi này đi xuống, quay lên, rồi lại đi xuống. Đồ thị này không phải là đồ thị tiến.
:::

::: theorem thm:strd-joyal-street (Joyal và Street 1991)
Cho $\mathcal{C}$ là một phạm trù monoidal ngặt với một phép gán $X$ của $\Sigma$. Mỗi đồ thị phẳng tiến với một cách gán nhãn bằng $\Sigma$ có một giá trị $p(X) \to q(X)$ trong $\mathcal{C}$. Cắt đồ thị bằng các đường nằm ngang thành các dải, sao cho mỗi dải là một hàng các hộp và các sợi cạnh nhau. Khi đó giá trị là hợp thành của các giá trị của các dải, với mỗi cách cắt như thế. Giá trị không thay đổi dưới một phép biến dạng.
:::

Chúng tôi không chứng minh điều này [@joyalstreet1991]. Ý tưởng có ba bước.

- *Cắt.* Một đường nằm ngang ở một độ cao không có nút gặp mỗi cạnh nhiều nhất một lần, theo điều kiện 1, và ta đọc được một từ trên nó. Lấy hữu hạn đường như thế, sao cho mỗi dải là một hàng các hộp và các sợi cạnh nhau. Giá trị của một dải là tích tensor của các phần của nó.
- *So sánh hai cách cắt.* Lấy các đường của cả hai cách cắt cùng một lúc. Chỉ cần thấy rằng thêm một đường không làm thay đổi giá trị, và đó là luật hoán đổi cho một dải.
- *Biến dạng.* Sau một phép biến dạng nhỏ, các đường của cách cắt vẫn tránh mọi nút và gặp cùng những cạnh theo cùng thứ tự. Vậy giá trị giữ nguyên. Đoạn $[0, 1]$ là compact, nên hữu hạn phép biến dạng nhỏ là đủ.

Trong @thm:strd-value, một biểu đồ có các tầng ngay từ đầu. Ở đây, giá trị chỉ phụ thuộc vào các đường cong. Một phép biến dạng có thể thay đổi độ cao của hai hộp, nhưng nó không thể đẩy một hộp qua một sợi. Một hộp chỉ có thể sang phía bên kia của một sợi bằng cách đi vòng qua một đầu của sợi, như $g$ làm trong @ex:strd-cup.

Đồ thị bên phải trong @fig:strd-isotopy không có giá trị nào ở đây. Một sợi quay trở lại cần hai hộp mới và các đẳng thức cho chúng, như trong @sec:strd-functors và Chương 6.
