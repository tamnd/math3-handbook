---
title: Xác suất là một tỉ số
source: content/S13-data-and-chance/07-how-likely/02-prb-ratio.md
source_hash: "b99ad2e0"
translator: agent
reviewed_by: ""
---

Túi của Mai có 6 thẻ, và 3 thẻ trong số đó màu đỏ. Ở S8, bạn đã nói rằng khả năng ra màu đỏ là “3 trên 6”. Vậy các thẻ đỏ chiếm một nửa số thẻ, và trong nhiều lần lấy, màu đỏ sẽ ra khoảng một nửa số lần. Bây giờ ta đặt cho con số này một tên gọi và một ký hiệu.

## Xác suất của một biến cố

Một biến cố là một điều có thể xảy ra trong một phép thử, như “đỏ” với túi của Mai hoặc “một số chẵn” với con xúc xắc. Mỗi biến cố xảy ra ở một số kết quả và không xảy ra ở các kết quả còn lại. Biến cố “một số chẵn” xảy ra ở các kết quả 2, 4 và 6. Ta nói rằng các kết quả này thuộc biến cố đó.

::: definition def:prb-probability (Xác suất) {lean="none: the school definition of the probability of an event as a ratio of counts of equally likely outcomes, the uniform measure on a finite set"}
Xét một phép thử có các kết quả đồng khả năng, và một biến cố A. **Xác suất** của A là số kết quả thuộc A chia cho số tất cả các kết quả. Ta viết nó là $P(A)$:
$$P(A) = \frac{\text{số kết quả thuộc } A}{\text{số tất cả các kết quả}}.$$
:::

Chữ $P$ là chữ đầu của từ “probability”, nghĩa là xác suất. Ta đọc $P(A)$ là “xác suất của A”. Thay cho một chữ cái, ta có thể viết biến cố bằng lời, như $P(\text{đỏ})$ hoặc $P(\text{một số chẵn})$.

Xác suất là một [[part-to-whole-ratio|tỉ số phần với toàn thể]] của S9: phần là các kết quả thuộc biến cố, và toàn thể là tất cả các kết quả. Như mọi tỉ số, nó có thể được viết dưới dạng phân số, số thập phân hoặc [[percent|phần trăm]].

::: example ex:prb-bag (Túi của Mai)
Túi có 6 thẻ đồng khả năng, trong đó 3 thẻ đỏ, 2 thẻ xanh lam và 1 thẻ xanh lá. Vậy
$$P(\text{đỏ}) = \frac{3}{6} = \frac{1}{2} = 0.5 = 50\%,$$
và $P(\text{xanh lam}) = \tfrac{2}{6} = \tfrac{1}{3}$ và $P(\text{xanh lá}) = \tfrac{1}{6}$. Đây là ba điểm trong @fig:prb-opening.
:::

Với một vòng quay, ta dùng các phần bằng nhau của @sec:prb-outcomes. Vòng quay trong @fig:prb-spinners có bốn phần bằng nhau, và màu đỏ chiếm hai phần. Vậy $P(\text{đỏ}) = \tfrac{2}{4} = \tfrac{1}{2}$, đúng bằng phần hình tròn có màu đỏ.

## Chia nhỏ các kết quả cho cùng một xác suất

Ta cũng có thể cắt vòng quay thành 8 phần bằng nhau. Khi đó màu đỏ chiếm 4 phần, và $P(\text{đỏ}) = \tfrac{4}{8}$, vẫn bằng $\tfrac{1}{2}$. Đây không phải là tình cờ. Mệnh đề sau cho thấy xác suất không phụ thuộc vào việc ta chia nhỏ các kết quả đến đâu, miễn là chúng đồng khả năng.

::: proposition prop:prb-finer (Cắt các kết quả thành những phần bằng nhau)
Xét một phép thử có $n$ kết quả đồng khả năng, và một biến cố A chứa $a$ kết quả trong số đó. Cắt mỗi kết quả thành $k$ kết quả nhỏ hơn, sao cho cả $k \times n$ kết quả nhỏ hơn đều đồng khả năng. Khi đó A chứa $k \times a$ kết quả nhỏ hơn, và xác suất của nó không đổi:
$$\frac{k \times a}{k \times n} = \frac{a}{n}.$$
:::

::: proof
Mỗi kết quả trong $a$ kết quả thuộc A trở thành $k$ kết quả nhỏ hơn, nên A chứa $k \times a$ kết quả nhỏ hơn. Tổng cộng có $k \times n$ kết quả nhỏ hơn. Phân số $\dfrac{k \times a}{k \times n}$ có thừa số chung $k$ ở tử số và mẫu số, nên nó bằng $\dfrac{a}{n}$. Đây là [[equivalent-ratios|các tỉ số bằng nhau]] của S9.
:::

Mệnh đề này cũng giải thích túi của Mai. Nếu bạn ấy cho thêm vào túi một bản sao của mỗi thẻ, túi sẽ có 6 thẻ đỏ, 4 thẻ xanh lam và 2 thẻ xanh lá. Xác suất của mỗi màu vẫn giữ nguyên.

::: example ex:prb-letters (Một chữ cái của từ STATISTICS)
Mười chữ cái của từ STATISTICS được viết trên mười tấm thẻ giống nhau, và Leo lấy một tấm thẻ mà không nhìn. Hãy tìm $P(\text{T})$ và $P(\text{một nguyên âm})$.

Bước 1. Các kết quả là 10 tấm thẻ, và chúng đồng khả năng.

Bước 2. Đếm số thẻ của mỗi biến cố. Các chữ cái là S, T, A, T, I, S, T, I, C, S. Chữ T có trên 3 thẻ. Các nguyên âm là A, I và I, trên 3 thẻ.

Bước 3. Chia cho số tất cả các thẻ: $P(\text{T}) = \tfrac{3}{10} = 0.3 = 30\%$ và $P(\text{một nguyên âm}) = \tfrac{3}{10} = 30\%$.

Bước 4. Kiểm tra: S có trên 3 thẻ, T trên 3 thẻ, A trên 1 thẻ, I trên 2 thẻ và C trên 1 thẻ, và $3 + 3 + 1 + 2 + 1 = 10$.
:::

::: example ex:prb-rain (Một phản ví dụ: mưa hay không mưa)
Leo nói: “Ngày mai trời mưa hoặc không mưa. Vậy là có hai kết quả, nên $P(\text{mưa}) = \tfrac{1}{2}$.” Định nghĩa không áp dụng được ở đây. Mưa và không mưa không đồng khả năng: trong một tháng khô, mưa rất hiếm, còn trong một tháng ẩm ướt thì mưa thường xuyên. Xác suất có mưa đến từ dữ liệu của nhiều ngày, như ở Chương 8, chứ không đến từ việc đếm hai kết quả.
:::

::: pitfall pit:prb-part-part (Đỏ so với xanh lam thay cho đỏ so với tất cả)
Một túi có 2 thẻ đỏ và 3 thẻ xanh lam. Leo viết $P(\text{đỏ}) = \tfrac{2}{3}$. Bạn ấy đã chia số thẻ đỏ cho số thẻ xanh lam, một tỉ số phần với phần. Xác suất so sánh phần với toàn thể: $P(\text{đỏ}) = \tfrac{2}{2 + 3} = \tfrac{2}{5}$. Hãy luôn chia cho số tất cả các kết quả.
:::

::: check chk:prb-ratio
1. Gieo một con xúc xắc. Hãy tìm $P(\text{một số lớn hơn 4})$ dưới dạng phân số và dưới dạng phần trăm.
2. Một túi có 4 thẻ đỏ, 5 thẻ trắng và 1 thẻ đen. Hãy tìm $P(\text{trắng})$ và $P(\text{đen})$.
3. Một vòng quay có 8 phần bằng nhau: 3 phần vàng, 4 phần xanh lam và 1 phần đỏ. Hãy tìm $P(\text{xanh lam})$ dưới dạng số thập phân.
4. Một lớp có 12 bạn nữ và 18 bạn nam. Chọn ngẫu nhiên một học sinh. Leo nói rằng $P(\text{nữ}) = \tfrac{12}{18}$. Hãy tìm lỗi của bạn ấy và xác suất đúng.
:::
