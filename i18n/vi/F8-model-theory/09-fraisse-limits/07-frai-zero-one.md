---
title: "Luật 0-1"
source: content/F8-model-theory/09-fraisse-limits/07-frai-zero-one.md
source_hash: "e455cfee"
translator: agent
reviewed_by: ""
---

Mục 9.1 đã đếm các đồ thị có $n$ đỉnh trong đó một cặp $(U, V)$ không có nhân chứng. Ở đây ta đếm cho mọi cặp, và kết hợp phép đếm ấy với tính đầy đủ của lý thuyết của $\mathfrak{R}$. Kết quả là một luật về tất cả các đồ thị hữu hạn: mỗi tính chất bậc nhất đúng trong hầu hết mọi đồ thị hữu hạn hoặc sai trong hầu hết mọi đồ thị hữu hạn.

## Đếm các đồ thị

Một *đồ thị trên $\{1, \dots, n\}$* là một đồ thị có tập đỉnh này. Cho một đồ thị như thế là chọn một tập cạnh trong số $\binom{n}{2}$ cặp đỉnh, nên có $2^{\binom{n}{2}}$ đồ thị. Với một câu $\sigma$ trong ngôn ngữ của đồ thị, cho $\mu_n(\sigma)$ là tỉ lệ các đồ thị trên $\{1, \dots, n\}$ trong đó $\sigma$ đúng. Ta đếm các đồ thị có đánh nhãn: hai đồ thị đẳng cấu có hai tập cạnh khác nhau được đếm hai lần.

Tỉ lệ này là xác suất để $\sigma$ đúng khi ta tung một đồng xu cân đối cho mỗi cặp. Ta dùng ngôn ngữ của phép đếm, và ta cần một kết quả. Chia các cặp thành các nhóm rời nhau, và với mỗi nhóm $i$ cho $S_i$ là một tập các cách chọn cạnh bên trong nhóm ấy. Khi đó tỉ lệ các đồ thị mà trong mỗi nhóm $i$ đều theo một cách chọn thuộc $S_i$ bằng tích các tỉ lệ của các $S_i$.

::: lemma lem:frai-count (Hầu hết mọi đồ thị thỏa mãn một tiên đề mở rộng)
Cho $m \geq 1$ và $n \geq m$. Tỉ lệ các đồ thị trên $\{1, \dots, n\}$ không thỏa mãn một tiên đề mở rộng nào đó cho $k$ và $l$ với $k + l = m$ nhiều nhất là
$$ f(n, m) = \binom{n}{m} \, 2^m \, \big(1 - 2^{-m}\big)^{n - m} , $$
và $f(n, m) \to 0$ khi $n \to \infty$.
:::

::: proof
Một đồ thị không thỏa mãn một tiên đề như thế khi nó có hai tập rời nhau $U$ và $V$ với $|U \cup V| = m$ và không có nhân chứng nào ngoài $U \cup V$. Cố định hai tập $U$ và $V$ như vậy. Với mỗi đỉnh $z \notin U \cup V$, có $m$ cặp nối $z$ với $U \cup V$, và chúng tạo thành một nhóm; các nhóm ứng với những $z$ khác nhau thì rời nhau. Trong mỗi nhóm, một trong $2^m$ cách chọn làm cho $z$ là một nhân chứng. Theo kết quả trên, tỉ lệ các đồ thị không có nhân chứng là $(1 - 2^{-m})^{n - m}$. Có $\binom{n}{m}$ cách chọn $U \cup V$ và $2^m$ cách tách tập này thành $U$ và $V$. Tỉ lệ của hợp của các tập đồ thị nhiều nhất bằng tổng các tỉ lệ, và điều này cho cận cần tìm.

Về giới hạn, đặt $c = 1 - 2^{-m}$, khi đó $0 < c < 1$. Vì $\binom{n}{m} 2^m \leq (2n)^m$, ta có $f(n, m) \leq (2n)^m c^{n - m}$. Tỉ số của các giá trị của $n^m c^n$ tại $n + 1$ và tại $n$ là $(1 + 1/n)^m c$, và tỉ số này dần tới $c$. Vậy kể từ một $n_0$ nào đó, tỉ số này nhiều nhất là $(1 + c)/2 < 1$, và $n^m c^n$ dần tới $0$ ít nhất cũng nhanh như một cấp số nhân.
:::

Cận này chỉ hữu ích với $m$ nhỏ. Cận nhỏ hơn $1$ kể từ $n = 5, 28, 111, 363$ ứng với $m = 1, 2, 3, 4$, và nhỏ hơn $0.01$ kể từ $n = 13, 48, 153, 448$. @fig:frai-bound cho thấy cận này. Một chương trình trong Mục 9.9 kiểm tra các tiên đề trong những đồ thị cụ thể.

::: figure fig:frai-bound {fig=f8-frai-bound width=0.85}
Cận $f(n, m)$ của @lem:frai-count với $m = 1, 2, 3, 4$ và $n$ đến $500$, trên thang logarit; mỗi đường cong mang giá trị $m$ của nó. Với $m \geq 2$, lúc đầu đường cong đi lên, do nhân tử $\binom{n}{m}$. Cuối cùng mỗi đường cong đều giảm về $0$, do nhân tử $(1 - 2^{-m})^{n - m}$. Đường chấm chấm ứng với giá trị $1$.
:::

## Luật

::: theorem thm:frai-zero-one (Luật 0-1 cho đồ thị)
Cho $\sigma$ là một câu trong ngôn ngữ của đồ thị. Khi đó $\mu_n(\sigma)$ dần tới $1$ hoặc tới $0$ khi $n \to \infty$. Nó dần tới $1$ khi và chỉ khi $\mathfrak{R} \models \sigma$.
:::

::: proof
Cho $\mathcal{K}$ là lớp các đồ thị hữu hạn, và trước hết giả sử $\mathfrak{R} \models \sigma$. Lý thuyết $T_{\mathcal{K}}$ đầy đủ, và nó là lý thuyết của $\mathfrak{R}$, theo @thm:frai-random-graph và @thm:frai-theory. Do đó $T_{\mathcal{K}} \models \sigma$. Theo @cor:lsk-compactness-consequence, một tập hữu hạn $T_0$ các tiên đề của $T_{\mathcal{K}}$ cũng kéo theo $\sigma$. Các tiên đề loại thứ nhất đúng trong mỗi đồ thị. Đối với các đồ thị, mỗi tiên đề mở rộng trong $T_0$ suy ra từ các tiên đề mở rộng của @def:frai-extension-property, vì ta có thể thêm lần lượt từng đỉnh mới. Vậy có một số $M$ sao cho $T_0$ đúng trong mỗi đồ thị thỏa mãn các tiên đề ấy cho mọi $k$ và $l$ với $k + l \leq M$. Tiên đề cho $k = l = 0$ đúng trong mỗi đồ thị có ít nhất một đỉnh. Theo @lem:frai-count, với $n \geq M$, tỉ lệ các đồ thị không thỏa mãn một trong các tiên đề này nhiều nhất là $f(n, 1) + \cdots + f(n, M)$, và tổng này dần tới $0$. Mỗi đồ thị còn lại thỏa mãn $T_0$, và do đó thỏa mãn $\sigma$. Vậy $\mu_n(\sigma) \to 1$.

Nếu $\mathfrak{R} \not\models \sigma$, thì $\mathfrak{R} \models \neg \sigma$, nên $\mu_n(\neg \sigma) \to 1$ và $\mu_n(\sigma) = 1 - \mu_n(\neg \sigma) \to 0$.
:::

Phát biểu tương tự cho một ngôn ngữ chỉ gồm các ký hiệu quan hệ là **luật 0-1 của logic bậc nhất**. Luật này nói rằng với mỗi câu $\sigma$, tỉ lệ các cấu trúc có miền $\{1, \dots, n\}$ trong đó $\sigma$ đúng dần tới $0$ hoặc tới $1$. Chứng minh ở trên dùng được cho mỗi ngôn ngữ hữu hạn chỉ gồm các ký hiệu quan hệ. Lớp tất cả các cấu trúc hữu hạn là một lớp Fraïssé nhờ phép hợp nhất tự do, và giới hạn của nó có các tiên đề mở rộng đúng trong hầu hết mọi cấu trúc hữu hạn, theo cùng cách đếm ấy.

Luật này cho một thủ tục quyết định đối với giới hạn của các tỉ lệ. Để tìm giới hạn của $\mu_n(\sigma)$, ta hỏi xem $\mathfrak{R} \models \sigma$ hay không. Vì $T_{\mathcal{K}}$ là một lý thuyết đầy đủ với một danh sách tiên đề mà một chương trình có thể viết ra, việc tìm một chứng minh của $\sigma$ hoặc của $\neg \sigma$ từ $T_{\mathcal{K}}$ sẽ kết thúc. Chẳng hạn, câu nói rằng có một đỉnh được nối với mọi đỉnh khác là sai trong $\mathfrak{R}$, theo tiên đề mở rộng cho $k = 0$ và $l = 1$. Vậy hầu như không đồ thị hữu hạn nào có một đỉnh như vậy.

## Những gì logic bậc nhất không nói được

::: example ex:frai-even (Số đỉnh chẵn)
Không có câu $\sigma$ nào trong ngôn ngữ của đồ thị đúng trong các đồ thị hữu hạn có số đỉnh chẵn và chỉ trong các đồ thị hữu hạn ấy. Giả sử có một câu $\sigma$ như vậy. Khi đó $\mu_n(\sigma) = 1$ với $n$ chẵn và $\mu_n(\sigma) = 0$ với $n$ lẻ, nên $\mu_n(\sigma)$ không có giới hạn. Điều này mâu thuẫn với @thm:frai-zero-one. Một lập luận tương tự dùng được cho số cạnh. Với $n \geq 2$, đúng một nửa số đồ thị trên $\{1, \dots, n\}$ có số cạnh chẵn, vì thay đổi ở một cặp cố định sẽ đổi hai loại đồ thị cho nhau. Vậy không có câu nào đúng trong các đồ thị hữu hạn có số cạnh chẵn và chỉ trong các đồ thị hữu hạn ấy, vì tỉ lệ của câu đó sẽ dần tới $1/2$.
:::

## Các cấu trúc giả hữu hạn

Nhắc lại từ @def:ulpr-pseudofinite rằng một cấu trúc vô hạn là giả hữu hạn nếu mỗi câu đúng trong nó có một mô hình hữu hạn.

::: corollary cor:frai-pseudofinite (Đồ thị ngẫu nhiên là giả hữu hạn)
Đồ thị ngẫu nhiên $\mathfrak{R}$ là giả hữu hạn.
:::

::: proof
Đồ thị $\mathfrak{R}$ vô hạn. Giả sử $\mathfrak{R} \models \sigma$. Theo @thm:frai-zero-one, $\mu_n(\sigma) > 0$ với mọi $n$ đủ lớn, nên có một đồ thị trên $\{1, \dots, n\}$ thỏa mãn $\sigma$.
:::

Đối với đồ thị Henson $\mathfrak{H}_3$, phép đếm không giúp được gì. Tuổi của nó là lớp các đồ thị hữu hạn không có tam giác, và hầu như không đồ thị hữu hạn nào thuộc lớp ấy. Thật vậy, chia $\{1, \dots, n\}$ thành $\lfloor n/3 \rfloor$ bộ ba rời nhau và có thể còn dư một phần. Mỗi bộ ba là một tam giác trong $1/8$ số đồ thị. Các cặp bên trong những bộ ba khác nhau tạo thành các nhóm rời nhau, nên tỉ lệ các đồ thị không có tam giác nhiều nhất là $(7/8)^{\lfloor n/3 \rfloor}$, và số này dần tới $0$.

Câu hỏi cho $\mathfrak{H}_3$ như sau. Cho $\mathcal{K}$ là lớp các đồ thị hữu hạn không có tam giác. Khi đó $\mathfrak{H}_3$ là giả hữu hạn khi và chỉ khi với mỗi $k$ có một đồ thị hữu hạn không có tam giác thỏa mãn mỗi tiên đề mở rộng của $T_{\mathcal{K}}$ cho các cấu trúc có nhiều nhất $k$ phần tử. Một chiều đúng vì các tiên đề này, cùng với các tiên đề loại thứ nhất cho $n \leq 3$, là hữu hạn câu đúng trong $\mathfrak{H}_3$. Về chiều kia, một câu đúng trong $\mathfrak{H}_3$ suy ra từ hữu hạn tiên đề của $T_{\mathcal{K}}$, theo @thm:frai-theory và tính compact. Các tiên đề loại thứ nhất cho $n \leq 3$ kéo theo mọi tiên đề khác thuộc loại này, vì một đồ thị con của một đồ thị không có tam giác thì không có tam giác. Các ghi chú ở cuối chương cho biết những gì đã biết về các đồ thị hữu hạn này.

::: check chk:frai-zero-one

1. Tìm $\mu_3(\sigma)$ đối với câu $\sigma$ nói rằng có một tam giác.
2. Số $\mu_n(\sigma)$ dần tới $0$ hay tới $1$ đối với câu $\sigma$ nói rằng có năm đỉnh sao cho giữa hai đỉnh bất kỳ trong đó không có cạnh?
3. Đồ thị vô hạn đếm được không có cạnh có phải là giả hữu hạn không?

:::
