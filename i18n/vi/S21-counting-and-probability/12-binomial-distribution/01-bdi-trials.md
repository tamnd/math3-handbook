---
title: "Các phép thử có hai kết quả"
source: content/S21-counting-and-probability/12-binomial-distribution/01-bdi-trials.md
source_hash: "447f18db"
translator: agent
reviewed_by: ""
---

Tung một đồng xu, và hỏi có ra mặt ngửa không. Gieo một con xúc xắc, và hỏi có ra mặt 6 không. Kiểm tra một bóng đèn của một nhà máy, và hỏi nó có sáng không. Mỗi phép thử này có nhiều chi tiết, nhưng ta chỉ để ý một câu hỏi với câu trả lời có hoặc không. Trong mục này, ta đặt tên cho một phép thử như vậy, lặp lại nó, và tìm xác suất của mỗi dãy câu trả lời.

## Phép thử Bernoulli

::: definition def:bdi-trial (Phép thử Bernoulli) {lean="none: the school name for one draw from PMF.bernoulli; Mathlib has the distribution, not a separate notion of a trial"}
Một **phép thử Bernoulli** là một phép thử có hai kết quả, gọi là thành công và thất bại. Xác suất thành công là một số $p$ với $0 \le p \le 1$, và xác suất thất bại là $q = 1 - p$.
:::

Các từ thành công và thất bại chỉ là tên gọi. Trong việc kiểm tra bóng đèn, một bóng đèn hỏng có thể là thành công, vì đó là kết quả mà ta đếm. Với một đồng xu và kết quả mặt ngửa, $p = \frac{1}{2}$. Với một con xúc xắc và kết quả mặt 6, $p = \frac{1}{6}$ và $q = \frac{5}{6}$. Với cầu thủ của câu hỏi mở đầu, $p = 0.7$ và $q = 0.3$.

Ta lặp lại một phép thử Bernoulli $n$ lần, và ta yêu cầu ba điều ở các lần lặp lại:

1. số phép thử $n$ được cố định trước khi bắt đầu;
2. mỗi phép thử có cùng xác suất thành công $p$;
3. các phép thử là độc lập: kết quả của một phép thử không thay đổi các xác suất của các kết quả của các phép thử khác.

Ở Chương 9, các [[independent-trials|phép thử độc lập]] là các phép thử trong đó xác suất của mỗi dãy kết quả là tích các xác suất của từng kết quả. Các phép thử có ba tính chất trên được gọi là các phép thử Bernoulli, theo tên Jacob Bernoulli, người đã nghiên cứu chúng trong cuốn sách năm 1713 của ông [@bernoulli1713]. Một kết quả của $n$ phép thử là một dãy như $SFFS$, với một chữ $S$ cho mỗi lần thành công và một chữ $F$ cho mỗi lần thất bại. Theo quy tắc nhân, có $2^n$ dãy như vậy.

::: example ex:bdi-which (Có phải các phép thử Bernoulli không)
(a) Tung mười đồng xu, và mặt ngửa là thành công. Đây là 10 phép thử Bernoulli với $p = \frac{1}{2}$.

(b) Rút ba lá bài từ một cỗ bài, mỗi lá được trả lại và cỗ bài được xáo trước lần rút tiếp theo. Một lá cơ là thành công. Đây là 3 phép thử Bernoulli với $p = \frac{1}{4}$.

(c) Rút ba lá bài mà không trả lại. Bây giờ các phép thử không độc lập. Nếu lá bài thứ nhất là một lá cơ, thì lá bài thứ hai là một lá cơ với xác suất $\frac{12}{51}$, không phải $\frac{13}{51}$.

(d) Gieo một con xúc xắc cho đến khi ra mặt 6 lần đầu tiên. Ở đây số phép thử không cố định, nên đây không phải là $n$ phép thử Bernoulli với một $n$ cố định.
:::

## Xác suất của một dãy

::: theorem thm:bdi-sequence (Một dãy kết quả)
Trong $n$ phép thử Bernoulli với xác suất thành công $p$, mỗi dãy kết quả có $k$ lần thành công và $n - k$ lần thất bại có xác suất
$$ p^k q^{n-k}, \qquad q = 1 - p. $$
:::

::: proof
Các phép thử là độc lập, nên xác suất của dãy là tích các xác suất của $n$ kết quả của nó. Tích này có một thừa số $p$ cho mỗi $S$ và một thừa số $q$ cho mỗi $F$. Vậy nó bằng $p^k q^{n-k}$, với thứ tự bất kỳ của các thừa số.
:::

Xác suất chỉ phụ thuộc vào số lần thành công, không phụ thuộc vào vị trí của chúng. Mỗi dãy có $k$ lần thành công có cùng một xác suất.

::: example ex:bdi-sequence (Hai mặt 6 trong bốn lần gieo)
Gieo một con xúc xắc 4 lần, với mặt 6 là thành công. Dãy $SFFS$ là kết quả “mặt 6, không phải mặt 6, không phải mặt 6, mặt 6”. Xác suất của nó là
$$ \frac{1}{6} \cdot \frac{5}{6} \cdot \frac{5}{6} \cdot \frac{1}{6} = \left(\frac{1}{6}\right)^2 \left(\frac{5}{6}\right)^2 = \frac{25}{1296}. $$
Các dãy $SSFF$ và $FSFS$ có cùng xác suất $\frac{25}{1296}$.
:::

::: example ex:bdi-all (Tất cả và không lần nào)
Cầu thủ của câu hỏi mở đầu ném trúng cả 10 lần ném phạt với xác suất $0.7^{10} \approx 0.028$. Cô ném trượt cả 10 lần với xác suất $0.3^{10} \approx 0.000006$. Theo quy tắc của phần bù, cô ném trúng ít nhất một lần với xác suất $1 - 0.3^{10} \approx 0.999994$.
:::

::: pitfall pit:bdi-not-back (Các lần rút làm thay đổi cái túi)
Các lần rút từ một cái túi là các phép thử Bernoulli chỉ khi mỗi quả bóng được trả lại trước lần rút tiếp theo. Nếu không trả lại quả bóng, xác suất thành công thay đổi từ lần rút này sang lần rút khác, như trong phần (c) của @ex:bdi-which. Với một tập hợp lớn và một mẫu nhỏ, sự thay đổi là nhỏ. Các cuộc thăm dò ý kiến 1000 người của một quốc gia dùng điều này. Nhưng với một cái túi nhỏ, sự thay đổi là đáng kể.
:::

::: check chk:bdi-trials
1. Trường hợp nào là các phép thử Bernoulli? (a) Hỏi 20 người xem họ có thuận tay trái không, mỗi người được chọn ngẫu nhiên từ một thị trấn lớn. (b) Gieo hai con xúc xắc 5 lần, và hai số giống nhau là thành công. (c) Lấy lần lượt từng lá trong 4 lá át ra khỏi một cỗ bài, và lá át cơ là thành công.
2. Tung một đồng xu 6 lần. Tìm xác suất của dãy $HHTHTT$, và của dãy $HHHHHH$.
3. Gieo một con xúc xắc 3 lần. Tìm xác suất để hai lần gieo đầu tiên ra mặt 6 và lần gieo thứ ba không ra mặt 6.
4. Trong 5 phép thử Bernoulli với $p = 0.2$, tìm xác suất của dãy $SFSFF$. Có bao nhiêu dãy có cùng xác suất đó?
:::
