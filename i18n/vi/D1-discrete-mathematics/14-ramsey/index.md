---
title: Một chút lý thuyết Ramsey
source: content/D1-discrete-mathematics/14-ramsey/index.md
source_hash: "b22896b9"
translator: agent
reviewed_by: ""
---

Sáu người gặp nhau trong một bữa tiệc. Hai người bất kỳ hoặc đã gặp nhau trước đó, hoặc chưa. Khi đó có ba người trong số họ đôi một quen nhau, hoặc có ba người đôi một không quen nhau. Với năm người, điều này có thể không đúng. Phát biểu đúng với mọi bữa tiệc sáu người, bất kể đó là những ai và ai quen ai. @fig:k6-coloring cho thấy lý do bằng một hình vẽ: những người là các đỉnh của một đồ thị đầy đủ, và mỗi cạnh nhận một trong hai màu.

::: figure fig:k6-coloring {fig=d1-k6-coloring width=0.9}
Bài toán bữa tiệc. (a) Một cách tô màu các cạnh của $K_6$ bằng đỏ và xanh. Trong mọi hình vẽ của chương này, cạnh đỏ là nét liền và cạnh xanh là nét đứt. (b) Chứng minh tại đỉnh $v$: ba trong năm cạnh của nó cùng một màu, ở đây là đỏ, đi tới $a$, $b$ và $c$. Tam giác $abc$ không có cạnh đỏ nào, nên nó là một tam giác xanh. Một cạnh đỏ trong đó sẽ cho một tam giác đỏ cùng với $v$.
:::

Đây là trường hợp đầu tiên của một định lý của F. P. Ramsey năm 1930. Trong một cấu trúc đủ lớn, sự hỗn loạn hoàn toàn là không thể: có một phần của nó là có quy luật. Các chứng minh trong chương này dùng đi dùng lại một công cụ, nguyên lý chuồng bồ câu của Chương 4. Một đỉnh có nhiều cạnh, nên nhiều cạnh trong số đó cùng màu, và ta nhìn vào bên trong tập các đầu mút của chúng.

Mục 1 giải bài toán bữa tiệc. Mục 2 định nghĩa số Ramsey $R(s, t)$, số người nhỏ nhất của một bữa tiệc mà trong đó có $s$ người đôi một quen nhau hoặc $t$ người đôi một không quen nhau. Mục này chứng minh rằng các số đó tồn tại và $R(s, t) \le \binom{s + t - 2}{s - 1}$. Mục 3 cho phép nhiều hơn hai màu. Mục 4 chứng minh một cận dưới của P. Erdős: $R(k, k) > 2^{k/2}$. Chứng minh của nó đếm các cách tô màu và chỉ ra rằng phần lớn chúng là tốt, mà không mô tả một cách tô màu tốt nào. Mục 5 áp dụng lý thuyết vào các con số: nếu bạn tô màu các số nguyên $1, \dots, N$ bằng một vài màu và $N$ lớn, thì có $x$, $y$ và $x + y$ cùng màu. Mục 6 tô màu các cặp của một tập vô hạn và tìm ra một tập vô hạn có mọi cặp cùng một màu.

Các số Ramsey chính xác rất khó tính. Không ai biết $R(5, 5)$: nó nằm giữa 43 và 46. Các cận của chương này đơn giản, và khoảng cách giữa chúng rất rộng. Việc nghiên cứu khoảng cách này là một phần lớn của tổ hợp hiện đại.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng mọi cách tô màu các cạnh của $K_6$ bằng hai màu đều có một tam giác cùng một màu, và đưa ra một cách tô màu của $K_5$ không có tam giác như vậy;
- phát biểu định nghĩa số Ramsey $R(s, t)$, chứng minh rằng chúng tồn tại, và chặn trên chúng bằng $R(s, t) \le R(s - 1, t) + R(s, t - 1)$ và bằng các hệ số nhị thức;
- mở rộng lập luận cho nhiều màu hơn và chặn trên $R(3, 3, 3)$;
- chứng minh cận dưới của Erdős $R(k, k) > 2^{k/2}$ bằng cách đếm các cách tô màu;
- chứng minh định lý Schur về phương trình $x + y = z$ từ định lý Ramsey;
- chứng minh định lý Ramsey vô hạn cho các cặp, và liên hệ nó với các dãy con đơn điệu;
- tìm các cách tô màu tốt bằng một chương trình quay lui.

## Kiến thức cần có

Bạn cần nguyên lý chuồng bồ câu ở dạng tổng quát (@thm:pigeonhole-general) và dạng vô hạn (@thm:pigeonhole-infinite) của Chương 4, và [[binomial-coefficient|hệ số nhị thức]] với quy tắc Pascal (@def:binomial-coefficient, @thm:choose-counts-subsets). Từ Chương 9, bạn cần [[simple-graph|đồ thị]], [[complete-graph|đồ thị đầy đủ]] (@def:graph-complete-path-cycle) và đồ thị bù (@def:complement-graph). Từ Chương 13, bạn cần [[clique|clique]] và [[independent-set|tập độc lập]] (@def:col-clique-independent). Mục 4 dùng quy tắc nhân (@thm:product-rule) và cận $\binom{n}{k} \le n^k / k!$. Mục 6 dùng các dãy con đơn điệu của @prop:pig-infinite-monotone làm ví dụ.
