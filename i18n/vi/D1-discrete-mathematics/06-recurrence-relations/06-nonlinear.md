---
title: Hệ thức truy hồi không tuyến tính
source: content/D1-discrete-mathematics/06-recurrence-relations/06-nonlinear.md
source_hash: "42ead142"
translator: agent
reviewed_by: ""
---

Nhiều hệ thức truy hồi xuất hiện trong phép đếm và trong việc nghiên cứu thuật toán không tuyến tính với hệ số hằng. Không có phương pháp chung cho chúng. Mục này trình bày ba ý tưởng thường có ích: đổi dãy để quy tắc trở thành tuyến tính, đổi chỉ số, và không tin vào một phỏng đoán từ các số hạng đầu.

## Đổi dãy

::: example ex:rec-squaring (Bình phương)
Cho $a_0 = 2$ và $a_{n+1} = a_n^2$. Các số hạng là $2, 4, 16, 256, 65536, \dots$, và chúng tăng nhanh hơn nhiều so với mọi lũy thừa $r^n$. Đặt $b_n = \log_2 a_n$. Khi đó $b_{n+1} = 2 b_n$ và $b_0 = 1$, nên $b_n = 2^n$ và $a_n = 2^{2^n}$.
:::

::: example ex:rec-reciprocal (Một nghịch đảo)
Cho $a_0 = 1$ và $a_{n+1} = \frac{a_n}{1 + a_n}$. Các số hạng là $1, \frac12, \frac13, \frac14, \dots$, điều này gợi ý một công thức. Phép thế $b_n = 1/a_n$ chứng minh nó: $b_{n+1} = \frac{1 + a_n}{a_n} = b_n + 1$, nên $b_n = n + 1$ và $a_n = \frac{1}{n+1}$. Các số hạng không bao giờ bằng không, vì theo quy nạp mỗi $a_n$ đều dương, nên $b_n$ được xác định.
:::

Trong cả hai ví dụ, một hàm của các số hạng tuân theo một quy tắc tuyến tính. Tìm ra một hàm như vậy là chuyện kinh nghiệm. @exr:rec-squaring-lucas cho một ví dụ thứ ba, trong đó phép đổi thích hợp dùng tỉ số vàng.

## Đổi chỉ số

Một số thuật toán giải một bài toán cỡ $n$ bằng cách giải hai bài toán cỡ $n/2$ rồi kết hợp các đáp số. Sắp xếp trộn là một ví dụ: sắp xếp mỗi nửa của một danh sách, rồi trộn hai nửa đã sắp xếp trong không quá $n$ bước. Nếu $M(n)$ là số bước cho một danh sách $n$ phần tử, thì
$$ M(n) = 2 M(n/2) + n , \qquad M(1) = 0 , $$
với $n$ là một lũy thừa của 2. Đây không phải là một hệ thức truy hồi theo nghĩa của chương này, vì $M(n)$ phụ thuộc vào $M(n/2)$ chứ không phụ thuộc vào $M(n - 1)$.

::: example ex:rec-merge (Chia để trị)
Đặt $n = 2^j$ và $m_j = M(2^j)$. Khi đó $m_j = 2 m_{j-1} + 2^j$ và $m_0 = 0$, một quy tắc tuyến tính theo $j$. Số hạng thêm $2^j$ có $s = 2$, một nghiệm bội 1 của $x - 2$, nên @prop:rec-particular bảo ta thử $c j 2^j$. Quy tắc đòi hỏi $c j 2^j = 2c(j - 1) 2^{j-1} + 2^j$, nên $c = 1$. Khi đó $m_j = (b + j) 2^j$, và $m_0 = 0$ cho $b = 0$. Vậy
$$ M(n) = n \log_2 n \qquad \text{với } n = 1, 2, 4, 8, \dots $$
:::

Quy tắc tổng quát $T(n) = a T(n/b) + f(n)$ của các thuật toán như vậy, và nghiệm của nó với mọi $n$ chứ không chỉ với các lũy thừa của $b$, là chủ đề của Chương 16.

## Quy tắc có nhiều số hạng

Các quy tắc cho đến giờ lùi lại một số bước cố định. Một số quy tắc dùng mọi số hạng trước đó. Các số Catalan của Chương 7 tuân theo
$$ C_0 = 1 , \qquad C_{n+1} = C_0 C_n + C_1 C_{n-1} + \dots + C_n C_0 , $$
một tổng các tích. Các số hạng đầu là $1, 1, 2, 5, 14, 42$. Không phép đổi dãy nào làm quy tắc này tuyến tính, nhưng một hàm sinh giải được nó, và Chương 7 tìm ra $C_n = \frac{1}{n+1} \binom{2n}{n}$. Các hệ thức truy hồi có hệ số phụ thuộc vào $n$, chẳng hạn $D_n = (n - 1)(D_{n-1} + D_{n-2})$ cho các hoán vị không điểm bất động của Chương 5, cũng cần những công cụ khác, và Chương 7 xử lý hệ thức này bằng một hàm sinh mũ.

## Phỏng đoán

Để giải một hệ thức truy hồi bằng phỏng đoán, ta tính các số hạng đầu, đoán một công thức, rồi chứng minh nó bằng quy nạp. Bước chứng minh không thể bỏ qua, như ví dụ tiếp theo cho thấy.

::: pitfall pit:rec-guess
Đặt $n$ điểm trên một đường tròn, nối mỗi hai điểm bằng một dây cung, và chọn các điểm sao cho không có ba dây cung nào đi qua cùng một điểm ở bên trong. Các dây cung cắt hình tròn thành bao nhiêu miền? Với $n = 1, 2, 3, 4, 5$, các số đếm là $1, 2, 4, 8, 16$, và phỏng đoán $2^{n-1}$ rất hấp dẫn. Nhưng với $n = 6$ có 31 miền. Số đếm đúng là $1 + \binom{n}{2} + \binom{n}{4}$, chỉ trùng với $2^{n-1}$ khi $n \le 5$. Một vài số hạng không bao giờ chứng minh được một công thức. Một hệ thức truy hồi, hoặc một cách đếm giải thích được mỗi số hạng, thì chứng minh được.
:::

::: check chk:rec-nonlinear
1. Giải $a_{n+1} = a_n^3$ với $a_0 = 2$.
2. Dùng phép thế $b_n = 1/a_n$ để giải $a_{n+1} = \frac{a_n}{1 + 2a_n}$ với $a_0 = 1$.
3. Giải $M(n) = 2M(n/2) + 1$ với $M(1) = 0$, với $n$ là một lũy thừa của 2.
:::
