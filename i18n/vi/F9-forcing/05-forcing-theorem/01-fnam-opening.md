---
title: "Một tập chưa có ở đây"
source: content/F9-forcing/05-forcing-theorem/01-fnam-opening.md
source_hash: "9e2e3d6d"
translator: agent
reviewed_by: ""
---

Bạn muốn nói về một tập phụ thuộc vào một lựa chọn, và lựa chọn ấy chưa được thực hiện. Hôm nay bạn viết ra được gì?

## Các cặp gồm một phần tử và một điều kiện

Lấy poset forcing gồm ba điều kiện $\mathbb{1}$, $a$ và $b$, trong đó $a$ và $b$ không tương thích (@ex:fpos-three-conditions). Như mọi khi, $p \le q$ nghĩa là $p$ là điều kiện mạnh hơn: nó nói nhiều hơn. Có hai bộ lọc generic,
$$ G_a = \{\mathbb{1}, a\} \qquad \text{và} \qquad G_b = \{\mathbb{1}, b\} . $$
Tập mà ta muốn có chứa $\emptyset$ nếu bộ lọc là $G_a$, và là tập rỗng nếu bộ lọc là $G_b$.

Ta viết một danh sách. Mỗi mục là một cặp: một phần tử và một điều kiện. Cặp $(x, p)$ nói rằng “$x$ là một phần tử nếu $p$ thuộc bộ lọc”. Tập của ta nhận danh sách $\tau = \{(\emptyset, a)\}$. Với bộ lọc $G_a$, mục này được tính, và kết quả là $\{\emptyset\}$. Với $G_b$, mục này không được tính, và kết quả là $\emptyset$.

Các phần tử của tập mới cũng có thể phụ thuộc vào lựa chọn. Vì vậy phần thứ nhất của một mục lại phải là một danh sách như thế. Ta gọi các danh sách này là *tên*: một tên là một tập các cặp gồm một tên và một điều kiện. Câu này nghe như một vòng luẩn quẩn, nhưng thực ra là một phép đệ quy. Tập rỗng là một tên, vì nó không có mục nào. Với tên này ta dựng mục $(\emptyset, a)$, rồi các tên có mục này, rồi tên của các tên.

@fig:fnam-opening cho thấy tên $\sigma = \{(\emptyset, a), (\{(\emptyset, \mathbb{1})\}, b)\}$. Hai mục của tên này có phần thứ nhất là $\emptyset$ và $\{(\emptyset, \mathbb{1})\}$. Phần thứ hai của hình cần thêm một từ nữa. *Giá trị* của một tên đối với một bộ lọc là tập mà ta nhận được khi chỉ tính các mục có điều kiện thuộc bộ lọc, ở mỗi tầng của tên.

## Mọi tên trên tên rỗng

Có bao nhiêu tên chỉ có tên rỗng trong các mục của mình? Các mục có thể có là $(\emptyset, \mathbb{1})$, $(\emptyset, a)$ và $(\emptyset, b)$. Vậy có $2^3 = 8$ tên. Giá trị của mỗi tên này là $\emptyset$ hoặc $\{\emptyset\}$. Giá trị là $\{\emptyset\}$ nếu có ít nhất một mục được tính. Ta viết $0 = \emptyset$ và $1 = \{\emptyset\}$.

| tên | giá trị đối với $G_a$ | giá trị đối với $G_b$ |
|---|---|---|
| $\emptyset$ | 0 | 0 |
| $\{(\emptyset, a)\}$ | 1 | 0 |
| $\{(\emptyset, b)\}$ | 0 | 1 |
| $\{(\emptyset, a), (\emptyset, b)\}$ | 1 | 1 |
| $\{(\emptyset, \mathbb{1})\}$ | 1 | 1 |
| $\{(\emptyset, \mathbb{1}), (\emptyset, a)\}$ | 1 | 1 |
| $\{(\emptyset, \mathbb{1}), (\emptyset, b)\}$ | 1 | 1 |
| $\{(\emptyset, \mathbb{1}), (\emptyset, a), (\emptyset, b)\}$ | 1 | 1 |

Một tên có giá trị $0$ đối với cả hai bộ lọc, một tên có giá trị $1$ chỉ đối với $G_a$, một tên chỉ đối với $G_b$, và năm tên có giá trị $1$ đối với cả hai. Vậy các tên khác nhau có thể có cùng giá trị đối với mỗi bộ lọc. Ở đây có 8 tên, nhưng chỉ có 4 kiểu biểu hiện khác nhau.

## Mô hình nói được gì

Bây giờ cho $M$ là một mô hình bắc cầu đếm được của ZFC chứa các điều kiện này. Một người sống trong $M$ có cả 8 tên và tính được toàn bộ bảng. Người ấy không biết ta lấy bộ lọc nào, và cũng không cần biết.

Với ba điều kiện, đây chỉ là một trò chơi, vì cả hai bộ lọc đều thuộc $M$. Bây giờ lấy poset $\operatorname{Fn}(\omega, 2)$ gồm các hàm bộ phận hữu hạn từ $\omega$ đến $2$. Các bộ lọc generic của poset này *không* thuộc $M$ (@prop:fpos-generic-function). Bên ngoài $M$, ta lấy một bộ lọc như vậy, gọi là $G$. Bộ lọc này cho một số thực mới mà chưa ai trong $M$ từng thấy. Nhưng các tên là các danh sách cặp, và chúng thuộc $M$. Vậy người trong $M$ có thể có một tên của số thực mới mà không tính được giá trị của tên đó.

Người ấy biết gì về một tập mà mình chỉ có tên? Người ấy có thể suy luận với các điều kiện. “Nếu điều kiện $\{(0, 1)\}$ thuộc bộ lọc, thì $0$ là một phần tử của tập mới.” Mục đích của chương này là chỉ ra rằng những câu như thế là đủ. Có ba câu hỏi.

1. Giá trị của mọi tên hợp lại thành một tập $M[G]$. Trong tập này có gì?
2. Người trong $M$ có thể dự đoán những phát biểu nào về $M[G]$, và từ những điều kiện nào?
3. Tập $M[G]$ có phải là một mô hình của ZFC không?

Câu trả lời cho câu hỏi thứ hai là định lý forcing. Người trong $M$ có thể dự đoán *mỗi* phát biểu đúng trong $M[G]$, từ một điều kiện thuộc $G$. Khi đó câu hỏi thứ ba có câu trả lời là “có”.

::: check chk:fnam-opening
1. Tìm giá trị của $\{(\{(\emptyset, a)\}, \mathbb{1})\}$ đối với $G_a$ và đối với $G_b$.
2. Viết một tên trên $\{\mathbb{1}, a, b\}$ có giá trị là $\{1\}$ đối với $G_a$ và $\emptyset$ đối với $G_b$.
3. Có bao nhiêu tên trên tên rỗng đối với poset chỉ có một điều kiện $\mathbb{1}$? Có bao nhiêu tên như vậy đối với một poset có $n$ điều kiện?
:::
