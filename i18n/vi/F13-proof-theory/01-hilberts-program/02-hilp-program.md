---
title: "Chương trình của Hilbert"
source: content/F13-proof-theory/01-hilberts-program/02-hilp-program.md
source_hash: "c1098fc4"
translator: agent
reviewed_by: ""
---

Khoảng năm 1900, toán học dùng các tập vô hạn với thành công lớn, và nó cũng gặp những mâu thuẫn, chẳng hạn nghịch lý Russell (@thm:russell). Một số nhà toán học, trước hết là Brouwer, muốn từ bỏ một phần các phương pháp vô hạn. Hilbert không muốn mất phương pháp nào trong số đó. Câu trả lời của ông là một kế hoạch: biện minh cho các phương pháp vô hạn bằng một chứng minh mà bản thân nó hữu hạn.

## Mệnh đề thực và mệnh đề lý tưởng

Hilbert so sánh cái vô hạn với các điểm lý tưởng của hình học. Đường thẳng ở vô cực không phải là một đường thẳng mà ta vẽ được. Ta thêm nó vào vì với nó, các luật về điểm và đường thẳng trở nên đơn giản hơn, và việc này không gây hại gì, vì các định lý về các điểm thông thường vẫn đúng. Ông đòi hỏi điều tương tự cho các mệnh đề.

Một số mệnh đề có một nội dung mà ta kiểm tra được. Mệnh đề “$2 + 3 = 3 + 2$” là một ví dụ, và “$1009$ là một số nguyên tố” là một ví dụ khác. Ta cũng hiểu “$x + y = y + x$ với mỗi $x$ và $y$” theo cách này: ai đưa ra hai số thì có thể kiểm tra trường hợp đó. Hilbert gọi các mệnh đề thuộc loại này là *thực*. Những mệnh đề khác không có sự kiểm tra như thế. Mệnh đề “Mọi dãy số thực tăng và bị chặn đều có giới hạn” nói cùng một lúc về vô hạn đối tượng vô hạn. Đối với Hilbert, đó là một mệnh đề *lý tưởng*. Nó thuộc về một hệ thống mà ta dùng để đi tới các kết quả thực nhanh hơn, và nó không cần có ý nghĩa riêng.

Trong ngôn ngữ của số học $\mathcal{L}_A$ (@def:pa-language) có một lớp câu phù hợp với ý này. Nhắc lại rằng một câu $\Pi_1$ có dạng $\forall x_1 \cdots \forall x_k \, \theta$, trong đó mọi lượng từ trong $\theta$ đều bị chặn (@def:ginc-sigma-one). Với các số $n_1, \dots, n_k$ cho trước, một chương trình máy tính quyết định $\theta(\bar{n}_1, \dots, \bar{n}_k)$ có đúng hay không (@alg:pa-delta-zero). Trong cuốn sách này, “mệnh đề thực” sẽ có nghĩa là một câu $\Pi_1$. Nếu câu ấy sai thì một phép kiểm tra hữu hạn với một phản ví dụ sẽ cho thấy điều đó.

::: example ex:hilp-goldbach (Giả thuyết Goldbach)
“Mỗi số chẵn $x \ge 4$ là tổng của hai số nguyên tố.” Trong $\mathcal{L}_A$ ta có thể viết
$$ \forall x \, \bigl( \mathrm{Even}(x) \wedge \bar{4} \le x \rightarrow \exists p < x \, \exists q < x \; ( \mathrm{Prime}(p) \wedge \mathrm{Prime}(q) \wedge p + q = x ) \bigr) . $$ {#eq:hilp-goldbach}
Ở đây $\mathrm{Prime}(p)$ nói rằng $\bar{2} \le p$ và không có $y < p$ và $z < p$ nào có tích bằng $p$, còn $\mathrm{Even}(x)$ nói rằng $x = y + y$ với một $y < S(x)$ nào đó. Mọi lượng từ đứng sau $\forall x$ đều bị chặn, nên @eq:hilp-goldbach là một câu $\Pi_1$. Đó là một mệnh đề thực. Với mỗi $x$ riêng lẻ, ta tìm được câu trả lời sau hữu hạn bước, và một trường hợp sai sẽ là một đối tượng hữu hạn mà ta có thể đưa cho mọi người xem. Oliveira e Silva, Herzog và Pardi đã kiểm tra mọi số chẵn đến $4 \cdot 10^{18}$ [@oliveiraesilva2014]. Giả thuyết này vẫn còn mở.
:::

Mệnh đề “Có vô hạn số nguyên tố” trông khác hẳn. Dạng thường gặp của nó là $\forall x \, \exists y \, (x < y \wedge \mathrm{Prime}(y))$, và lượng từ cho $y$ không có cận. Một định lý sửa được trường hợp này: theo Bertrand và Chebyshev, với mỗi $x \ge 1$ có một số nguyên tố $y$ sao cho $x < y \le 2x$. Vì vậy cận $y < S(S(S(x + x)))$ dùng được với mọi $x$, và với cận này, mệnh đề trở thành mệnh đề thực. Đối với giả thuyết về các số nguyên tố sinh đôi, chưa ai biết một cận nào (@exr:hilp-twin-primes).

## Hilbert đòi hỏi điều gì

Theo cách Hilbert trình bày trong những năm 1920 [@hilbert1926], **chương trình Hilbert** có hai bước.

1. Viết toàn bộ toán học thành một hệ hình thức: một ngôn ngữ, các tiên đề và các quy tắc, tất cả đều được cho một cách chính xác. Khi đó một chứng minh trở thành một danh sách hữu hạn các xâu, và máy có thể kiểm tra nó. Các quy tắc của @sec:hilp-opening là một ví dụ nhỏ.
2. Chứng minh rằng hệ này không có mâu thuẫn, tức là không chứng minh nào kết thúc bằng $0 = 1$. Chứng minh thứ hai này không được dùng các phương pháp lý tưởng, vì nhiệm vụ của nó là biện minh cho chính các phương pháp ấy. Nó chỉ được nói về các xâu hữu hạn, như chứng minh của @prop:hilp-toy-consistent đã làm. Một chứng minh thuộc loại này là một **chứng minh hữu hạn luận** (finitary).

Bước thứ nhất không nói rằng toán học là một trò chơi không có ý nghĩa. Bước này biến các chứng minh thành những đối tượng hữu hạn, để một mệnh đề thực có thể nói về chúng. Bản thân mệnh đề “Không chứng minh nào trong hệ $T$ kết thúc bằng $0 = 1$” có dạng “với mỗi đối tượng hữu hạn, một phép kiểm tra hữu hạn cho câu trả lời là không”.

Vì sao Hilbert đòi hỏi tính phi mâu thuẫn mà không đòi hỏi tính đúng? Một lý do là tính đúng không có nghĩa gì đối với các mệnh đề lý tưởng. Lý do kia là tính phi mâu thuẫn đã đủ cho điều ông cần. Giả sử một lý thuyết chứng minh một mệnh đề thực với sự trợ giúp của các tập vô hạn. Nếu lý thuyết ấy không có mâu thuẫn thì mệnh đề đúng trong mỗi trường hợp mà ta kiểm tra được. Mệnh đề sau đây nói chính điều này. Nó dùng lý thuyết $\mathsf{Q}$ của Robinson (@def:pa-robinson), một danh sách hữu hạn gồm tám khẳng định đơn giản về các số.

::: proposition prop:hilp-real-statements (Các lý thuyết phi mâu thuẫn đúng về các mệnh đề thực) {lean="none: Mathlib không có lý thuyết Q và không có phép suy dẫn cho số học bậc nhất"}
Cho $T$ là một lý thuyết phi mâu thuẫn có ngôn ngữ chứa $\mathcal{L}_A$ và chứng minh mỗi tiên đề của $\mathsf{Q}$. Nếu $T$ chứng minh một câu $A$ dạng $\Pi_1$ của $\mathcal{L}_A$ thì $A$ đúng trong các số tự nhiên.
:::

::: proof
Gọi $A$ là $\forall x_1 \cdots \forall x_k \, \theta(x_1, \dots, x_k)$ với một công thức bị chặn $\theta$, và giả sử $A$ sai. Khi đó có các số $n_1, \dots, n_k$ sao cho $\theta(\bar{n}_1, \dots, \bar{n}_k)$ sai. Câu này chỉ có lượng từ bị chặn, nên $\mathsf{Q}$ quyết định nó (@prop:pa-delta-zero-absolute), và $\mathsf{Q} \vdash \neg \theta(\bar{n}_1, \dots, \bar{n}_k)$. Lý thuyết $T$ chứng minh các tiên đề của $\mathsf{Q}$, nên nó cũng chứng minh phủ định này. Nhưng $T$ cũng chứng minh $A$, và do đó chứng minh $\theta(\bar{n}_1, \dots, \bar{n}_k)$. Vậy $T$ mâu thuẫn.
:::

Giả sử có người chứng minh giả thuyết Goldbach trong lý thuyết tập hợp với các ký hiệu của số học, và trang nào cũng có những tập vô hạn lớn. Ở đây các lượng từ của câu chạy trên các số thứ tự hữu hạn, và chứng minh của mệnh đề trên vẫn dùng được. Vì vậy, tính phi mâu thuẫn của lý thuyết tập hợp bảo đảm rằng không một số chẵn $x \ge 4$ nào vi phạm giả thuyết này. Khi đó chứng minh đi qua cái vô hạn cũng có giá trị như một phép kiểm tra hữu hạn cho mỗi trường hợp. Mệnh đề trên không nói gì về các câu $\Sigma_1$. Một lý thuyết phi mâu thuẫn có thể chứng minh rằng có một số với một tính chất nào đó, dù không có số nào như vậy, và @exr:hilp-finite-extension có một ví dụ.

@fig:hilp-program là bản đồ của chương trình này. Mũi tên từ phía dưới là chứng minh của tính phi mâu thuẫn. Nếu chứng minh ấy là hữu hạn luận thì ngay cả một nhà toán học chỉ chấp nhận các đối tượng hữu hạn cũng có thể chấp nhận các kết quả thực của thế giới phía trên. Bản thân chứng minh của mệnh đề trên là một phương pháp biến một chứng minh như vậy của tính phi mâu thuẫn thành một chứng minh hữu hạn luận của mệnh đề thực, và @exr:hilp-pi-one-reflection phát biểu chính xác điều này.

::: figure fig:hilp-program {fig=f13-hilp-program width=0.95}
Chương trình dưới dạng bản đồ. Toán học lý tưởng ở phía trên, và các mệnh đề thực ở phía dưới, cùng với các đối tượng hữu hạn mà ta kiểm tra được. Một chứng minh có thể bắt đầu từ các mệnh đề thực, đi lên, dùng các tập vô hạn, rồi trở xuống một mệnh đề thực. Khung bên phải là một chứng minh hữu hạn luận rằng hệ phía trên phi mâu thuẫn. Chứng minh đó sẽ làm cho mỗi đường vòng như vậy trở nên an toàn.
:::

Ban đầu Hilbert tin rằng tính phi mâu thuẫn của số học và giải tích sắp được chứng minh. Năm 1930, Gödel tìm ra trở ngại. Để thấy chính xác ông đã tìm ra điều gì, ta cần một dạng chính xác của từ “hữu hạn luận”. Đó là nhiệm vụ của mục tiếp theo.

::: check chk:hilp-program

1. Mệnh đề “$2^{61} - 1$ là một số nguyên tố” có phải là một mệnh đề thực không? Ta phải kiểm tra bao nhiêu trường hợp?
2. Phủ định của một câu $\Pi_1$ có phải là một mệnh đề thực không?
3. Chứng minh của @prop:hilp-real-statements dùng giả thiết $T$ phi mâu thuẫn ở chỗ nào?
:::
