---
title: "Đếm các kết quả"
source: content/S21-counting-and-probability/07-equally-likely/03-eql-counting.md
source_hash: "39e7db8f"
translator: agent
reviewed_by: ""
---

Với các kết quả đồng khả năng, mọi xác suất đều là một phân số $\frac{|A|}{|\Omega|}$. Vậy mỗi bài toán trở thành hai bài toán đếm: đếm không gian mẫu, và đếm biến cố. Các công cụ của Chương 1 đến Chương 3 làm được cả hai. Quy tắc chính là đếm tử số và mẫu số của phân số theo cùng một cách. Nếu không gian mẫu đếm các danh sách có thứ tự, thì biến cố cũng phải đếm các danh sách có thứ tự.

## Các bộ bài trên tay

Một bộ 5 lá bài từ 52 lá là một cách chọn: thứ tự các lá bài đến không làm thay đổi bộ bài. Vậy không gian mẫu là tập tất cả các tập con 5 phần tử của cỗ bài, và
$$ |\Omega| = \binom{52}{5} = 2\,598\,960. $$
Khi các lá bài được xáo kỹ, mỗi bộ bài trên tay là đồng khả năng.

::: example ex:eql-two-aces (Đúng hai lá át)
Để có một bộ có đúng hai lá át, chọn 2 trong 4 lá át, rồi chọn 3 trong 48 lá không phải át. Theo quy tắc nhân, có
$$ \binom{4}{2}\binom{48}{3} = 6 \cdot 17\,296 = 103\,776 $$
bộ như vậy. Vậy $P(\text{đúng hai lá át}) = \frac{103\,776}{2\,598\,960} \approx 0.040$. Khoảng một bộ trong 25 bộ có đúng hai lá át.
:::

::: example ex:eql-flush (Một bộ thùng)
Một bộ thùng là một bộ 5 lá bài cùng chất. Chọn chất theo 4 cách, rồi chọn 5 trong 13 lá của chất đó theo $\binom{13}{5} = 1287$ cách. Vậy có $4 \cdot 1287 = 5148$ bộ thùng, và xác suất là $\frac{5148}{2\,598\,960} \approx 0.002$, khoảng một bộ trong 500 bộ.
:::

::: example ex:eql-at-least-ace (Ít nhất một lá át)
Phần bù của “ít nhất một lá át” là “không có lá át nào”, một bộ 5 lá từ 48 lá không phải át. Vậy
$$ P(\text{ít nhất một lá át}) = 1 - \frac{\binom{48}{5}}{\binom{52}{5}} = 1 - \frac{1\,712\,304}{2\,598\,960} \approx 0.341. $$
:::

::: pitfall pit:eql-ace-twice (Chọn một lá át, rồi bốn lá bất kỳ)
Leo đếm các bộ có ít nhất một lá át là “chọn một lá át theo 4 cách, rồi chọn thêm 4 lá từ 51 lá còn lại theo $\binom{51}{4}$ cách”. Cách này cho $4 \cdot 249\,900 = 999\,600$ bộ, và một xác suất khoảng 0.385, quá lớn. Một bộ có át bích và át cơ được đếm hai lần: một lần khi bích được chọn trước, và một lần khi cơ được chọn trước. Một bộ có nhiều lá át hơn còn được đếm nhiều lần hơn nữa. Phần bù trong @ex:eql-at-least-ace tránh được vấn đề này.
:::

## Các ban và xổ số

::: example ex:eql-committee (Một ban được bốc thăm)
Một lớp có 12 nữ và 8 nam. Một ban gồm 4 người được chọn bằng cách bốc thăm, nên mỗi tập 4 học sinh là đồng khả năng. Xác suất để ban có 2 nữ và 2 nam là bao nhiêu?

Có $\binom{20}{4} = 4845$ ban. Số ban có 2 nữ và 2 nam là $\binom{12}{2}\binom{8}{2} = 66 \cdot 28 = 1848$. Vậy xác suất là $\frac{1848}{4845} \approx 0.381$.
:::

::: example ex:eql-lottery (Xổ số 6 trên 49)
Một vé xổ số là một tập 6 số từ 1 đến 49, và kết quả quay số cũng là một tập 6 số. Có $\binom{49}{6} = 13\,983\,816$ kết quả quay số có thể, nên một vé trúng giải cao nhất với xác suất $\frac{1}{13\,983\,816}$, khoảng 1 trên 14 triệu. Để trùng đúng 3 số, kết quả quay số phải chứa 3 trong 6 số của bạn và 3 trong 43 số còn lại. Xác suất là
$$ \frac{\binom{6}{3}\binom{43}{3}}{\binom{49}{6}} = \frac{20 \cdot 12\,341}{13\,983\,816} \approx 0.018. $$
:::

## Các kết quả có thứ tự

Trong một số phép thử, thứ tự là một phần của kết quả. Khi đó không gian mẫu đếm các danh sách, và ta dùng hoán vị, chỉnh hợp và lũy thừa.

::: example ex:eql-seats (Hai người bạn trong một hàng)
Sáu người, trong đó có Ana và Ben, ngồi vào một hàng 6 ghế theo một thứ tự ngẫu nhiên. Xác suất để Ana và Ben ngồi cạnh nhau là bao nhiêu?

Không gian mẫu là tập $6! = 720$ thứ tự. Gộp Ana và Ben thành một khối. Khối đó và 4 người còn lại là 5 thứ trong một hàng, có $5! = 120$ thứ tự, và bản thân khối có 2 thứ tự. Vậy $|A| = 2 \cdot 120 = 240$, và $P(A) = \frac{240}{720} = \frac{1}{3}$.

Một cách đếm ngắn hơn cho cùng đáp số. Chỉ có hai ghế của Ana và Ben là quan trọng. Có $\binom{6}{2} = 15$ cặp ghế, đồng khả năng, và 5 cặp trong đó cạnh nhau. Vậy xác suất là $\frac{5}{15} = \frac{1}{3}$.
:::

Hai cách đếm trong @ex:eql-seats dùng các không gian mẫu khác nhau, một với 720 kết quả và một với 15 kết quả. Cả hai đều đúng, vì trong mỗi không gian mẫu, các kết quả là đồng khả năng. Hãy chọn không gian mẫu nhỏ nhất mà vẫn trả lời được câu hỏi.

## Bài toán ngày sinh nhật

Bây giờ ta có thể trả lời câu hỏi ở đầu chương. Giả sử mỗi người sinh vào một trong 365 ngày, mỗi ngày đồng khả năng, và ngày sinh nhật của những người khác nhau không phụ thuộc vào nhau. Ta bỏ qua ngày 29 tháng 2.

::: theorem thm:eql-birthday (Trùng ngày sinh nhật)
Trong một nhóm $n$ người, với $n \le 365$, xác suất để ít nhất hai người có cùng ngày sinh nhật là
$$ p_n = 1 - \frac{365 \cdot 364 \cdots (365 - n + 1)}{365^n}. $$
:::

::: proof
Một kết quả là danh sách $n$ ngày sinh nhật, theo thứ tự của những người đó. Mỗi ngày sinh nhật có 365 lựa chọn, nên $|\Omega| = 365^n$. Phần bù của biến cố là “tất cả $n$ ngày sinh nhật đều khác nhau”. Với một danh sách như vậy, người thứ nhất có 365 lựa chọn, người thứ hai có 364, và cứ thế, và người thứ $n$ có $365 - n + 1$ lựa chọn. Theo quy tắc nhân, phần bù có $365 \cdot 364 \cdots (365 - n + 1)$ kết quả. Quy tắc của phần bù cho $p_n$.
:::

Với $n = 23$, phân số đó khoảng 0.493, nên $p_{23} \approx 0.507$. Với $n = 30$, $p_{30} \approx 0.706$. Đây là các giá trị trong @fig:eql-opening.

Tại sao xác suất lại lớn như vậy? Một nhóm 23 người có $\binom{23}{2} = 253$ cặp người, và mỗi cặp đều có thể trùng ngày sinh nhật. Câu hỏi “có ai trùng ngày sinh nhật với tôi không?” là một câu hỏi khác. Nó chỉ xét 22 cặp, là các cặp có tôi, và xác suất của nó trong một nhóm 23 người là $1 - \left(\frac{364}{365}\right)^{22} \approx 0.06$.

::: check chk:eql-counting
1. Tìm xác suất để một bộ 5 lá bài có 5 lá cơ.
2. Chọn ngẫu nhiên ba chữ cái từ 26 chữ cái của bảng chữ cái, không chữ nào hai lần, và viết chúng thành một hàng. Tìm xác suất để hàng đó là từ CAT.
3. Một hộp có 5 bóng đèn tốt và 3 bóng đèn hỏng. Lấy ngẫu nhiên hai bóng đèn. Tìm xác suất để cả hai đều tốt.
4. Tìm xác suất để 4 người có 4 ngày sinh nhật khác nhau.
:::
