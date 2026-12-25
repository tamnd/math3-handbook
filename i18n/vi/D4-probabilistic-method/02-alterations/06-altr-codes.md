---
title: Mã bằng phép xóa
source: content/D4-probabilistic-method/02-alterations/06-altr-codes.md
source_hash: "998503bc"
translator: agent
reviewed_by: ""
---

Một mã nhị phân độ dài $n$ là một tập $C$ các từ trong $\{0, 1\}^n$. Khoảng cách nhỏ nhất của nó là [[hamming-distance|khoảng cách Hamming]] $d_H(u, v)$ nhỏ nhất giữa hai từ phân biệt của $C$. Một mã có khoảng cách nhỏ nhất $d$ sửa được $\lfloor (d - 1)/2 \rfloor$ lỗi: một từ nhận được có nhiều nhất chừng ấy lỗi thì gần từ đã gửi hơn mọi từ khác của $C$. Ta muốn có các mã có nhiều từ và khoảng cách nhỏ nhất lớn. D5 Lý thuyết mã trình bày đầy đủ về mã. Ở đây ta chỉ chứng minh rằng các mã tốt tồn tại, bằng phương pháp xóa.

Với $0 \le r \le n$, đặt
$$ V(n, r) = \sum_{i = 0}^{r} \binom{n}{i} $$
là số các từ có khoảng cách nhiều nhất $r$ tới một từ cố định. Đó là thể tích của quả cầu Hamming bán kính $r$, và nó không phụ thuộc vào tâm.

::: theorem thm:altr-codes (Mã bằng phép xóa)
Cho $1 \le d \le n$. Tồn tại một mã nhị phân độ dài $n$ có khoảng cách nhỏ nhất ít nhất $d$ và có ít nhất
$$ \frac{2^{n - 1}}{V(n, d - 1)} $$
từ.
:::

::: proof
Đặt $V = V(n, d - 1)$ và $q = 1/V$. Đưa mỗi từ của $\{0, 1\}^n$ vào một tập $S$ với xác suất $q$, độc lập với các từ khác. Gọi một cặp $\{u, v\}$ gồm hai từ phân biệt là gần nếu $d_H(u, v) \le d - 1$. Mỗi từ gần với $V - 1$ từ khác, nên có $2^n (V - 1)/2$ cặp gần. Một cặp gần nằm trong $S$ với xác suất $q^2$. Cho $Y$ là số cặp gần nằm trong $S$. Theo tính tuyến tính của kỳ vọng,
$$ \mathbb{E} \bigl[ \lvert S \rvert - Y \bigr] = 2^n q - \frac{2^n (V - 1)}{2} q^2 \ge \frac{2^n}{V} - \frac{2^n}{2V} = \frac{2^{n - 1}}{V} . $$
Cố định một kết cục với $\lvert S \rvert - Y$ ít nhất bằng giá trị trung bình này. Bỏ một từ của mỗi cặp gần trong $S$. Có nhiều nhất $Y$ từ bị bỏ, và không còn cặp gần nào. Do đó các từ còn lại tạo thành một mã có khoảng cách nhỏ nhất ít nhất $d$ và có ít nhất $2^{n - 1}/V$ từ.
:::

::: lean thm:altr-codes
:::

Chứng minh này chính là chứng minh của @thm:altr-independent trên một đồ thị khác. Các từ là các đỉnh, các cặp gần là các cạnh, và mọi đỉnh có bậc $V - 1$. Một cách chọn tham lam cho kết quả tốt hơn gấp 2 lần. Lấy một từ bất kỳ, bỏ mọi từ gần với nó, và lặp lại. Mỗi bước bỏ nhiều nhất $V$ từ, nên có ít nhất $2^n / V$ bước. Đây là cận Gilbert-Varshamov [@gilbert1952].

Một cận trên đến từ các quả cầu. Đặt $t = \lfloor (d - 1)/2 \rfloor$. Các quả cầu bán kính $t$ quanh các từ của một mã có khoảng cách nhỏ nhất $d$ rời nhau, theo bất đẳng thức tam giác cho $d_H$. Do đó mã có nhiều nhất $2^n / V(n, t)$ từ. Đây là cận Hamming.

::: example ex:altr-codes-small (Độ dài 7)
Cho $n = 7$ và $d = 3$, tức là các mã sửa được một lỗi. Ở đây $V(7, 2) = 1 + 7 + 21 = 29$. @thm:altr-codes cho một mã có ít nhất $64/29 \approx 2.2$ từ, tức là 3 từ, và cận tham lam cho $128/29 \approx 4.4$, tức là 5 từ. Cận Hamming là $2^7 / V(7, 1) = 128/8 = 16$, và mã Hamming độ dài 7 đạt cận này. Với các mã ngắn, các cận ngẫu nhiên là kém.
:::

Với các mã dài, bức tranh thay đổi. @fig:altr-codes cho thấy các cận với $n = 20$ trên thang lôgarit. Với các mã có khoảng cách nhỏ nhất là một phần cố định $d = \lambda n$ của độ dài, với $\lambda < 1/2$, cả $\log_2$ của cận từ phép xóa lẫn $\log_2$ của cận Hamming đều tăng tuyến tính theo $n$. Do đó các mã ngẫu nhiên có tốc độ dương, tốc độ là tỷ số của $\log_2 \lvert C \rvert$ và $n$. Chưa có cách dựng tường minh nào cho mã nhị phân đạt được tốc độ này với mọi $\lambda$.

::: figure fig:altr-codes {fig=d4-altr-codes width=1}
Các cận cho mã nhị phân độ dài $n = 20$, dưới dạng $\log_2$ của số từ, theo khoảng cách nhỏ nhất $d$. Đường cong dưới là cận từ phép xóa $2^{19} / V(20, d - 1)$ của @thm:altr-codes, và đường cong trên là cận Hamming $2^{20} / V(20, \lfloor (d - 1)/2 \rfloor)$. Các mã tốt nhất nằm giữa hai đường này.
:::

::: check chk:altr-codes
1. Tính $V(10, 2)$ và cận của @thm:altr-codes với $n = 10$ và $d = 3$.
2. Vì sao một cặp từ gần giống như một cạnh trong chứng minh của @thm:altr-independent?
3. Chứng minh cho gì khi $d = 1$, và mã tốt nhất trong trường hợp này là gì?
:::
