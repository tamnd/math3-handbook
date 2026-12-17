---
title: Các kết quả đồng khả năng
source: content/S13-data-and-chance/07-how-likely/01-prb-outcomes.md
source_hash: "9e0bdd4d"
translator: agent
reviewed_by: ""
---

Leo gieo một con xúc xắc. Nó có thể ra 1, 2, 3, 4, 5 hoặc 6, và không ra số nào khác. Trước khi gieo, không ai biết số nào sẽ ra. Leo thậm chí không thể nói số nào có khả năng hơn, vì sáu mặt của con xúc xắc giống hệt nhau, chỉ khác số chấm. Mỗi mặt có cùng khả năng ngửa lên trên.

## Các kết quả

Một phép thử ngẫu nhiên là một hành động mà ta không đoán trước được kết quả, như gieo một con xúc xắc, tung một đồng xu hay lấy một thẻ trong túi. Mỗi kết quả có thể xảy ra là một kết quả của phép thử. Để mô tả một phép thử, trước hết ta liệt kê mọi kết quả của nó.

- Tung một đồng xu có hai kết quả: mặt ngửa (H) và mặt sấp (T).
- Gieo một con xúc xắc có sáu kết quả: 1, 2, 3, 4, 5 và 6.
- Lấy một thẻ từ túi của Mai có sáu kết quả, mỗi thẻ là một kết quả. Nếu ta đánh số các thẻ, các kết quả là đỏ 1, đỏ 2, đỏ 3, xanh lam 1, xanh lam 2 và xanh lá.

Danh sách phải chứa mọi kết quả có thể xảy ra, và mỗi kết quả xuất hiện một lần. Danh sách “1, 2, 3, 4, 5” cho con xúc xắc thì thiếu. Danh sách “chẵn, 6, lẻ” đếm số 6 hai lần, vì 6 là số chẵn.

::: definition def:prb-equally-likely (Các kết quả đồng khả năng) {lean="none: the school word for outcomes of an experiment of chance that all have the same chance, decided by symmetry and not by a formula"}
Các kết quả của một phép thử là **các kết quả đồng khả năng** khi không kết quả nào có khả năng xảy ra cao hơn kết quả khác.
:::

Ta quyết định rằng các kết quả đồng khả năng dựa vào cách phép thử được tạo ra. Con xúc xắc là một hình lập phương, và một phép xoay hình lập phương đưa mặt bất kỳ đến mặt bất kỳ khác, nên không mặt nào đặc biệt. Đồng xu có hai mặt cùng hình dạng và cùng khối lượng. Các thẻ trong túi có cùng kích thước và cảm giác khi sờ, và ta lắc túi trước khi lấy. Những lý do này không phải là chứng minh. Chúng là một mô hình của con xúc xắc, đồng xu hay cái túi thật. Chương 8 kiểm tra mô hình bằng thực nghiệm.

::: example ex:prb-cards (Một tấm thẻ từ 1 đến 10)
Mười tấm thẻ mang các số từ 1 đến 10. Chúng có cùng kích thước, và được úp xuống sau khi xáo kỹ. Mai lấy một tấm thẻ. Các kết quả là mười số 1, 2, 3, ..., 10. Không tấm thẻ nào có khả năng cao hơn tấm khác, nên mười kết quả này đồng khả năng.
:::

::: example ex:prb-pin (Một phản ví dụ: chiếc đinh ghim)
Leo thả một chiếc đinh ghim xuống bàn. Nó rơi với mũi nhọn chĩa lên trên, hoặc nằm nghiêng với mũi chạm bàn. Hai kết quả này không đồng khả năng, vì chiếc đinh ghim không giống nhau ở hai phía: cái mũ tròn của nó nặng, còn mũi của nó thì mảnh. Không ai biết được khả năng “mũi chĩa lên” chỉ từ hình dạng của chiếc đinh ghim. Chương 8 tìm khả năng đó bằng một thực nghiệm.
:::

## Vòng quay có các phần khác cỡ

Một vòng quay là một hình tròn có một mũi tên quay quanh tâm. Khi mũi tên dừng lại, nó chỉ vào một phần của hình tròn. Các phần cùng cỡ có cùng khả năng. Phần lớn hơn có khả năng lớn hơn. @fig:prb-spinners cho thấy một vòng quay có phần đỏ là một nửa hình tròn, còn phần xanh lam và phần xanh lá mỗi phần là một phần tư.

::: figure fig:prb-spinners {fig=s13-prb-spinners width=0.9}
(a) Một vòng quay có ba phần. Màu đỏ (R) là một nửa hình tròn, màu xanh lam (B) và màu xanh lá (G) mỗi màu là một phần tư. Ba màu không đồng khả năng. (b) Cùng vòng quay đó, với nửa màu đỏ được cắt thành hai phần tư. Bây giờ hình tròn có bốn phần bằng nhau, và bốn phần này là các kết quả đồng khả năng.
:::

Ba màu của vòng quay ở (a) không đồng khả năng: khả năng ra màu đỏ gấp đôi màu xanh lam. Nhưng ta có thể cắt nửa màu đỏ thành hai phần tư, như ở (b). Khi đó bốn phần tư là bốn kết quả đồng khả năng, và màu đỏ chiếm hai trong số đó. Mẹo này dùng được cho mọi vòng quay có các phần là những phân số đơn giản của hình tròn.

::: example ex:prb-spinner-cut (Cắt một vòng quay thành các phần bằng nhau)
Một vòng quay có ba phần: màu vàng chiếm $\tfrac{1}{2}$ hình tròn, màu trắng chiếm $\tfrac{1}{3}$ và màu đen chiếm $\tfrac{1}{6}$. Hãy tìm các kết quả đồng khả năng cho vòng quay này.

Bước 1. Viết ba phân số với cùng một mẫu số: $\tfrac{1}{2} = \tfrac{3}{6}$, $\tfrac{1}{3} = \tfrac{2}{6}$ và $\tfrac{1}{6} = \tfrac{1}{6}$.

Bước 2. Cắt hình tròn thành 6 phần bằng nhau, mỗi phần $60^\circ$.

Bước 3. Màu vàng chiếm 3 phần, màu trắng chiếm 2 phần và màu đen chiếm 1 phần. Kiểm tra: $3 + 2 + 1 = 6$.

6 phần này là các kết quả đồng khả năng. Màu vàng xảy ra ở 3 phần, màu trắng ở 2 phần và màu đen ở 1 phần.
:::

Ý tưởng này cũng dùng được cho cái túi ở đầu chương. Ba màu không đồng khả năng, nhưng sáu thẻ thì đồng khả năng. Vì vậy ta liệt kê các thẻ, chứ không liệt kê các màu.

::: pitfall pit:prb-colours (Các màu thay cho các thẻ)
Leo nói: “Túi có thẻ đỏ, thẻ xanh lam và thẻ xanh lá. Vậy là có ba kết quả, nên mỗi màu có khả năng $\tfrac{1}{3}$.” Nhưng túi có 3 thẻ đỏ và chỉ 1 thẻ xanh lá, nên màu đỏ có khả năng cao hơn màu xanh lá. Các màu không phải là các kết quả đồng khả năng. Trước khi đếm, hãy hỏi: “Mỗi kết quả trong danh sách của mình có cùng khả năng không?”. Nếu không, hãy chia danh sách thành những kết quả nhỏ hơn có cùng khả năng, như từng thẻ một hoặc các phần bằng nhau của một vòng quay.
:::

::: check chk:prb-outcomes
1. Hãy liệt kê các kết quả khi bạn lấy một chữ cái của từ MATHS, sau khi năm chữ cái được viết trên năm tấm thẻ giống nhau.
2. Các kết quả “tổng bằng 2” và “tổng bằng 7” khi gieo hai con xúc xắc có đồng khả năng không? Hãy dùng 36 cách của S8.
3. Một vòng quay có $\tfrac{3}{4}$ màu trắng và $\tfrac{1}{4}$ màu đen. Bạn nên cắt nó thành bao nhiêu phần bằng nhau, và bao nhiêu phần trong số đó màu trắng?
4. Leo liệt kê các kết quả của một con xúc xắc là “nhỏ (1, 2, 3)”, “lớn (4, 5, 6)” và “sáu”. Danh sách của bạn ấy sai ở đâu?
:::
