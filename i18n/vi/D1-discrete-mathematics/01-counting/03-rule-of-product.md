---
title: Quy tắc nhân
source: content/D1-discrete-mathematics/01-counting/03-rule-of-product.md
source_hash: "3d280e7f"
translator: agent
reviewed_by: ""
---

Trong cây của @fig:product-tree, các bộ đồ chia thành ba nhóm, mỗi nhóm ứng với một chiếc áo, và mỗi nhóm có hai bộ đồ. Quy tắc cộng gộp các nhóm lại: $2 + 2 + 2 = 3 \cdot 2$. Một bộ đồ là một cặp (áo, quần), nên cây này đếm tích Descartes của một tập 3 chiếc áo và một tập 2 chiếc quần. Cách nhóm như vậy dùng được cho hai tập hữu hạn bất kỳ.

Cây còn cho thấy một quá trình tổng quát hơn. Ta thực hiện lựa chọn thứ nhất, rồi lựa chọn thứ hai, rồi lựa chọn thứ ba, và tập mà từ đó ta lấy lựa chọn thứ hai có thể phụ thuộc vào lựa chọn thứ nhất. Cái không được phụ thuộc vào lựa chọn thứ nhất là số khả năng cho lựa chọn thứ hai. Quy tắc dưới đây phát biểu điều này bằng ngôn ngữ danh sách.

::: theorem thm:product-rule (Quy tắc nhân)
1. Cho $A$ và $B$ là các tập hữu hạn. Khi đó $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$.
2. Cho $S$ là một tập hữu hạn khác rỗng các danh sách $(x_1, \dots, x_k)$ có độ dài $k \ge 1$, và cho $n_1, \dots, n_k$ là các số nguyên không âm. Giả sử với mỗi $i$ từ 1 đến $k$, và với mỗi danh sách $(x_1, \dots, x_{i-1})$ là phần đầu của một danh sách nào đó của $S$, có đúng $n_i$ phần tử $x_i$ làm cho $(x_1, \dots, x_i)$ là phần đầu của một danh sách nào đó của $S$. Khi đó $\lvert S \rvert = n_1 n_2 \cdots n_k$.
:::

::: proof
Ta chứng minh phần 2 bằng quy nạp theo $k$. Với $i = 1$, phần đầu $(x_1, \dots, x_{i-1})$ là danh sách rỗng, và nó là phần đầu của mọi danh sách của $S$, mà $S$ có ít nhất một danh sách.

Với $k = 1$, các danh sách của $S$ là $(x_1)$ với đúng $n_1$ phần tử $x_1$, nên $\lvert S \rvert = n_1$.

Cho $k \ge 2$, và gọi $S'$ là tập các phần đầu $(x_1, \dots, x_{k-1})$ của các danh sách của $S$. Tập $S'$ khác rỗng vì $S$ khác rỗng. Một danh sách là phần đầu của một danh sách của $S'$ thì cũng là phần đầu của một danh sách của $S$, nên $S'$ thỏa mãn giả thiết với $n_1, \dots, n_{k-1}$. Theo giả thiết quy nạp, $\lvert S' \rvert = n_1 \cdots n_{k-1}$.

Với mỗi $p \in S'$, gọi $S_p$ là tập các danh sách của $S$ bắt đầu bằng $p$. Ánh xạ $(p, x_k) \mapsto x_k$ là một song ánh từ $S_p$ tới tập các phần tử cuối hoàn thiện $p$. Theo giả thiết với $i = k$, tập đó có $n_k$ phần tử, nên $\lvert S_p \rvert = n_k$. Mỗi danh sách của $S$ thuộc đúng một tập $S_p$, cụ thể là tập ứng với phần đầu của chính nó. Vậy các tập $S_p$ rời nhau và hợp của chúng là $S$. Quy tắc cộng (@thm:sum-rule) cho
$$ \lvert S \rvert = \sum_{p \in S'} \lvert S_p \rvert = \lvert S' \rvert \cdot n_k = n_1 \cdots n_{k-1} n_k . $$
Phần 1 là trường hợp $k = 2$ với $S = A \times B$, $n_1 = \lvert A \rvert$ và $n_2 = \lvert B \rvert$: mỗi $a \in A$ là phần đầu của các cặp $(a, b)$ với $\lvert B \rvert$ phần tử $b \in B$.
:::

::: lean thm:product-rule
:::

Định lý trên là **quy tắc nhân**. Hãy đọc phần 2 như một quy trình. Mô tả mỗi đối tượng như kết quả của $k$ bước. Kiểm tra rằng bước $i$ có cùng một số khả năng $n_i$ tại mọi nút của cây. Rồi nhân lại.

::: example ex:cnt-plates (Biển số xe)
Một biển số xe gồm ba chữ cái lấy từ 26 chữ cái A đến Z, tiếp theo là ba chữ số từ 0 đến 9. Mỗi bước có cùng một số khả năng, bất kể các bước trước ra sao: 26 cho mỗi chữ cái và 10 cho mỗi chữ số. Vậy có $26^3 \cdot 10^3 = 17\,576\,000$ biển số, như @fig:licence-plates (a). Nếu không chữ cái nào được lặp lại, chữ cái thứ nhất có 26 khả năng, chữ cái thứ hai có 25 và chữ cái thứ ba có 24. Tập các khả năng cho chữ cái thứ hai phụ thuộc vào chữ cái thứ nhất, nhưng số các khả năng thì không. Số biển là $26 \cdot 25 \cdot 24 \cdot 10^3 = 15\,600\,000$, như @fig:licence-plates (b).
:::

::: figure fig:licence-plates {fig=d1-licence-plates width=0.9}
Các biển số gồm ba chữ cái và ba chữ số, với số khả năng cho mỗi vị trí. (a) Chữ cái được lặp lại: $26^3 \cdot 10^3$ biển số. (b) Ba chữ cái khác nhau: vị trí thứ hai có 25 khả năng và vị trí thứ ba có 24, bất kể các chữ cái trước là gì.
:::

::: example ex:cnt-distinct-digits (Bốn chữ số khác nhau)
Có bao nhiêu số nguyên từ 1000 đến 9999 có bốn chữ số khác nhau? Chọn các chữ số từ trái sang phải. Chữ số đầu tiên khác 0, nên có 9 khả năng. Chữ số thứ hai có thể là 0 nhưng phải khác chữ số đầu tiên, nên có 9 khả năng. Chữ số thứ ba có 8 và chữ số thứ tư có 7. Số các số cần đếm là $9 \cdot 9 \cdot 8 \cdot 7 = 4536$.
:::

Thứ tự các bước có ảnh hưởng đến giả thiết. Hãy chọn các chữ số của @ex:cnt-distinct-digits từ phải sang trái. Chữ số cuối có 10 khả năng, chữ số thứ ba có 9 khả năng và chữ số thứ hai có 8 khả năng. Chữ số đầu tiên được chọn sau cùng. Nó phải khác ba chữ số đã chọn và không được là 0, nên nó có 7 khả năng nếu một trong ba chữ số đó là 0, và 6 khả năng nếu không. Quy tắc nhân không áp dụng nguyên dạng được cho thứ tự này. Khi số khả năng phụ thuộc vào một lựa chọn trước đó, hãy chia trường hợp trước.

::: example ex:cnt-even-distinct (Số chẵn, các chữ số khác nhau)
Có bao nhiêu số nguyên từ 100 đến 999 là số chẵn và có ba chữ số khác nhau? Chữ số cuối phải là 0, 2, 4, 6 hoặc 8, và nó làm thay đổi số khả năng cho chữ số đầu tiên. Vì vậy ta chia theo chữ số cuối và dùng quy tắc cộng. Nếu chữ số cuối là 0, chữ số đầu tiên có 9 khả năng và chữ số giữa có 8, nên có 72 số. Nếu chữ số cuối là 2, 4, 6 hoặc 8, chữ số đầu tiên có 8 khả năng (khác 0 và khác chữ số cuối) và chữ số giữa có 8, nên có $4 \cdot 8 \cdot 8 = 256$ số. Tổng cộng là $72 + 256 = 328$.
:::

Quy tắc nhân và phần bù kết hợp với nhau rất tốt. Có bao nhiêu số nguyên từ 100 đến 999 chứa ít nhất một chữ số 7? Trong phạm vi đó có $900$ số nguyên. Các số không chứa chữ số 7 có chữ số đầu tiên lấy từ 8 khả năng $1, \dots, 9$ trừ 7, và hai chữ số còn lại lấy từ 9 khả năng trừ 7, nên có $8 \cdot 9 \cdot 9 = 648$ số. Theo @cor:cnt-complement, có $900 - 648 = 252$ số nguyên chứa chữ số 7. Ta cũng có thể đếm trực tiếp theo vị trí của chữ số 7 đầu tiên, nhưng dài hơn.

::: pitfall pit:cnt-order-matters (Có thứ tự hay không có thứ tự)
Từ 5 người, một câu lạc bộ chọn một chủ tịch và một thư ký. Quy tắc nhân cho $5 \cdot 4 = 20$ cách chọn, vì danh sách (Ana, Ben) và danh sách (Ben, Ana) ứng với những cách phân công khác nhau. Nếu câu lạc bộ chỉ chọn hai người cho một nhiệm vụ, thì Ana và Ben là một cách chọn, và số cách là $20/2 = 10$. Quy tắc nhân đếm các danh sách. Chương 2 đếm các tập, bằng cách đếm các danh sách rồi chia.
:::

::: pitfall pit:cnt-varying-options (Số khả năng thay đổi)
Lập luận “mỗi chữ số trong ba chữ số có 10 lựa chọn, trừ đi các số bắt đầu bằng 0” dẫn đến $10^3 - 10^2 = 900$ số có ba chữ số, và kết quả này đúng. Một cách vá tương tự cho @ex:cnt-even-distinct thì rất dễ sai. Khi số khả năng ở một bước phụ thuộc vào một bước trước đó, hãy chọn các bước theo một thứ tự khác, hoặc chia trường hợp cho đến khi mỗi trường hợp có các số khả năng cố định.
:::

::: check chk:cnt-product
1. Một mật khẩu gồm hai chữ cái từ A đến Z, tiếp theo là bốn chữ số. Có bao nhiêu mật khẩu?
2. Có bao nhiêu số nguyên từ 100 đến 999 có cả ba chữ số đều lẻ?
3. Vì sao $10 \cdot 9 \cdot 8 = 720$ không phải là số các số nguyên từ 100 đến 999 có ba chữ số khác nhau? Hãy tìm số đúng.
:::
