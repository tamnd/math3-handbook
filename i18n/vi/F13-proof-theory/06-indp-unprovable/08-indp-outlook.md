---
title: "Con đường này đi được bao xa?"
source: content/F13-proof-theory/06-indp-unprovable/08-indp-outlook.md
source_hash: "029c7b9c"
translator: agent
reviewed_by: ""
---

Ta đã thấy ba mệnh đề về các đối tượng hữu hạn, đều đúng và đều không được $\mathsf{PA}$ chứng minh. Mục này xem xét khuôn mẫu chung của chúng, các giới hạn của khuôn mẫu ấy, và hai định lý đi xa hơn. Hai định lý này được phát biểu mà không chứng minh.

## Các ví dụ có gì chung

Cả ba đều có dạng “với mỗi $x$ có một $y$ sao cho $R(x, y)$”, trong đó một chương trình có thể kiểm tra $R$. Số $y$ là độ dài của một dãy, độ dài của một trận đấu hoặc điểm cuối của một khoảng. Trong mỗi trường hợp, với các $x$ thích hợp, số $y$ nhỏ nhất tăng nhanh hơn mỗi hàm mà $\mathsf{PA}$ chứng minh là toàn phần. Theo Chương 5, như vậy là đủ.

Khuôn mẫu này cũng cho biết phương pháp *không* dùng được ở đâu. Lấy một câu có dạng “với mọi $x$, $R(x)$”, với một điều kiện $R$ mà một chương trình có thể kiểm tra. Giả thuyết Goldbach có dạng này: mỗi số chẵn từ 4 trở đi là tổng của hai số nguyên tố. Ở đây không có gì để tìm kiếm, và vì thế không có hàm nào có thể tăng. Nếu một câu như vậy đúng mà $\mathsf{PA}$ không chứng minh nó thì lý do phải là một lý do khác, như đối với tính phi mâu thuẫn của $\mathsf{PA}$. Vậy các kết quả của chương này không phải là dấu hiệu cho thấy một bài toán mở có dạng này không có chứng minh trong $\mathsf{PA}$.

Và khuôn mẫu này chỉ cho ta cách vượt ra ngoài $\mathsf{PA}$. Với hai mệnh đề đầu, ta chỉ cần biết rằng không có dãy giảm vô tận nào ở dưới $\varepsilon_0$. Một lý thuyết chứng minh phép quy nạp này đến $\varepsilon_0$ thì chứng minh được hai mệnh đề ấy. Với nguyên lý Paris-Harrington, ta cần định lý Ramsey cho mọi $k$ cùng một lúc. Lý thuyết $\mathsf{ATR}_0$ của Chương 10 có cả hai. @fig:indp-map xếp các mệnh đề vào chỗ của chúng.

::: figure fig:indp-map {fig=f13-indp-map width=0.95}
Ba vùng cho các mệnh đề đúng về các đối tượng hữu hạn. Trong vùng thứ nhất là các mệnh đề mà $\mathsf{PA}$ chứng minh: định lý Ramsey hữu hạn, việc từng dãy Goodstein riêng lẻ kết thúc và việc các trận đấu với từng con hydra riêng lẻ kết thúc. Trong vùng thứ hai là ba câu của chương này, những câu cần nhiều hơn $\mathsf{PA}$ và được $\mathsf{ATR}_0$ chứng minh. Trong vùng thứ ba là định lý về cây, mà $\mathsf{ATR}_0$ không chứng minh.
:::

## Các cây nhúng được vào nhau

Có những mệnh đề cùng loại mà các lý thuyết mạnh hơn nhiều cũng không chứng minh. Mệnh đề nổi tiếng nhất nói về các cây có gốc hữu hạn. Với hai nút $x$ và $y$ của một cây có gốc, gọi $x \wedge y$ là nút chung cuối cùng của đường đi từ gốc đến $x$ và đường đi từ gốc đến $y$. Một cây $S$ *nhúng được* vào một cây $T$ nếu có một đơn ánh $f$ từ các nút của $S$ vào các nút của $T$ sao cho $f(x \wedge y) = f(x) \wedge f(y)$ với mọi $x$ và $y$. Vậy ta tìm thấy sự phân nhánh của $S$ trong $T$, nhưng một cạnh của $S$ có thể trở thành một đường đi dài hơn.

Năm 1960, J. Kruskal chứng minh rằng trong mỗi dãy vô hạn các cây có gốc hữu hạn, có một cây nhúng được vào một cây đứng sau nó [@kruskal1960]. Đây là một mệnh đề về các dãy vô hạn. H. Friedman tìm ra một dạng hữu hạn của mệnh đề này.

::: theorem thm:indp-friedman (Dạng hữu hạn của Friedman cho định lý về cây, phát biểu) {lean="none: Mathlib không có định lý Kruskal"}
Với mỗi số $k$ có một số $n$ với tính chất sau. Nếu $T_1, \dots, T_n$ là các cây có gốc hữu hạn và $T_i$ có nhiều nhất $k + i$ nút với mỗi $i$ thì có $i < j$ sao cho $T_i$ nhúng được vào $T_j$.

Mệnh đề này đúng, và lý thuyết $\mathsf{ATR}_0$ của số học bậc hai không chứng minh nó.
:::

Định lý này là của Friedman. Chứng minh do S. Simpson công bố [@simpson1985]. Lý thuyết $\mathsf{ATR}_0$ chứng minh mọi điều mà $\mathsf{PA}$ chứng minh, và nhiều hơn thế nữa. Vậy $\mathsf{PA}$ cũng không chứng minh mệnh đề này.

Vì sao mệnh đề này đúng? Ta thừa nhận định lý Kruskal và lập luận như trong @thm:indp-paris-harrington-true. Giả sử với một $k$ nào đó không có $n$ nào. Khi đó với mỗi $n$ có một dãy xấu gồm $n$ cây, tức là một dãy trong đó không cây nào nhúng được vào một cây đứng sau nó. Chỉ có hữu hạn cây có nhiều nhất $k + i$ nút. Vậy bổ đề Kőnig cho ta một dãy xấu vô hạn, trái với định lý Kruskal.

Con hydra cho ta hình dung vì sao các số $n$ này lớn. Nếu một cây $S$ nhúng được vào $T$ thì số thứ tự của $S$ nhiều nhất bằng số thứ tự của $T$ (@exr:indp-embedding). Trong một trận đấu, các số thứ tự giảm. Vậy không con hydra nào của một trận đấu nhúng được vào một con hydra đứng sau nó, và một trận đấu là một dãy xấu. Các cây của trận đấu có thể lớn lên nhanh hơn mức mà $k + i$ cho phép. Nhưng con hydra chỉ dùng các số thứ tự dưới $\varepsilon_0$, còn các cây có thể biểu diễn những số thứ tự lớn hơn nhiều. Mục 11.8 chứng minh định lý Kruskal và bàn tiếp về việc này.

## Ranh giới ở đâu?

Câu hỏi thứ hai đi theo hướng ngược lại. Một dãy phải được phép tăng đến mức nào thì $\mathsf{PA}$ không theo kịp nữa? Xét các dãy số thứ tự giảm $\alpha_0 > \alpha_1 > \dots > \alpha_n$ dưới $\varepsilon_0$ với một cận cho chuẩn $N(\alpha_i)$, tức là số các ký hiệu $\omega$. Nếu các chuẩn luôn ở dưới một số cố định $K$ thì chỉ có hữu hạn mã để dùng, và độ dài bị chặn vì một lý do đơn giản. Nếu các chuẩn được phép tăng như $K + i$ thì các dãy có kiểm soát theo nghĩa của @def:ptot-controlled. Khi đó $\mathsf{PA}$ không chứng minh rằng độ dài của chúng bị chặn. Điều này suy ra từ phần 1 của định lý tiếp theo với $h = 1$, vì $|i| \cdot |i| \le i + 9$ với mọi $i$. Ở một chỗ nào đó giữa hai trường hợp này, mệnh đề đổi tính chất.

A. Weiermann đã tìm ra chỗ ấy. Gọi $|i|$ là độ dài của $i$ khi viết trong hệ nhị phân. Gọi $|i|_h$ là kết quả của việc lấy độ dài nhị phân $h$ lần, nên $|i|_1 = |i|$ và $|i|_2 = \bigl| |i| \bigr|$. Và gọi $\operatorname{inv}(i)$ là số $h$ nhỏ nhất với $|i|_h \le 2$. Số này tăng cực kỳ chậm: với $i = 2^{65\,536}$, nó bằng 5.

::: theorem thm:indp-weiermann (Một ngưỡng, phát biểu) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Với một hàm $b(i)$, xét mệnh đề sau: với mỗi $K$ có một $M$ sao cho mỗi dãy $\alpha_0 > \alpha_1 > \dots > \alpha_n$ gồm các số thứ tự dưới $\varepsilon_0$ với
$$ N(\alpha_i) \le K + b(i) \quad \text{với } i = 0, \dots, n $$
có độ dài $n \le M$.

1. Với mỗi $h \ge 1$ cố định và $b(i) = |i| \cdot |i|_h$, lý thuyết $\mathsf{PA}$ không chứng minh mệnh đề này.
2. Với $b(i) = |i| \cdot \operatorname{inv}(i)$, lý thuyết $\mathsf{PRA}$ chứng minh mệnh đề này.
:::

Kết quả này lấy từ [@weiermann2003]. Mệnh đề đúng trong cả hai trường hợp: các số thứ tự được sắp thứ tự tốt, với mỗi cận chỉ có hữu hạn mã, và bổ đề Kőnig lại dùng được một lần nữa. Giữa hai cận có rất ít chỗ. Một cận có $|i|_h$ với một $h$ cố định tùy ý, còn cận kia có $\operatorname{inv}(i)$, một số nhỏ hơn $|i|_h$ khi $i$ lớn. Một thay đổi rất nhỏ của cận dẫn từ một mệnh đề mà lý thuyết yếu $\mathsf{PRA}$ chứng minh đến một mệnh đề mà $\mathsf{PA}$ không chứng minh. Chứng minh của định lý đếm các mã có chuẩn $n$, tức là các cây có gốc với $n + 1$ nút (@prop:onot-trees), và dùng tốc độ tăng của số lượng các cây này.

## Điều mà ta không khẳng định

Từ “không chứng minh được” cần đi kèm một lý thuyết. Mỗi câu của chương này đều có chứng minh, và bạn đã đọc chứng minh của ba câu trong số đó. Điều không có được là một chứng minh trong $\mathsf{PA}$, tức là một chứng minh với phép quy nạp theo các số và với các công thức của số học. Các định lý này không nói rằng một mệnh đề là đáng ngờ, và chúng không nói rằng mệnh đề ấy cần đến các tập vô hạn. Các chứng minh trong @sec:indp-goodstein và @sec:indp-hydra-unprovable dùng một phép quy nạp dọc theo một thứ tự xác định của các mã hữu hạn.

Nhưng các định lý này cho ta một thước đo. Việc các dãy Goodstein kết thúc có giá là một phép quy nạp đến $\varepsilon_0$, và ít hơn thì không đủ. Ở Chương 12, cách đo các lý thuyết và các định lý bằng số thứ tự trở thành một chủ đề riêng.

::: check chk:indp-outlook

1. Lấy một đường đi có ba nút với gốc ở một đầu. Cây này có nhúng được vào một hình sao có gốc ở tâm và ba lá không? Nó có nhúng được vào một đường đi có năm nút với gốc ở một đầu không?
2. Tính $|1000|_h$ với $h = 1, 2, 3$, và tính $\operatorname{inv}(1000)$.
3. Với những câu nào trong các câu sau, một chương trình phải tìm một số $y$ mà không có cận nào biết được trước khi tìm: giả thuyết Goldbach, câu “có vô hạn cặp số nguyên tố sinh đôi”, và @eq:indp-goodstein?
:::
