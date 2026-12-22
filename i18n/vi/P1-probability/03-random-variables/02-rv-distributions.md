---
title: Phân phối
source: content/P1-probability/03-random-variables/02-rv-distributions.md
source_hash: "251313f2"
translator: agent
reviewed_by: ""
---

Trở lại với tổng $S$ của hai con xúc xắc. Với mỗi tập số $B$, ta có thể hỏi $\mathbb{P}(S \in B)$ bằng bao nhiêu. Câu trả lời chỉ phụ thuộc vào mười một số $\mathbb{P}(S = k)$ với $k = 2, \ldots, 12$. @fig:rv-pushforward cho thấy các số đó xuất hiện như thế nào: mỗi kết cục trong 36 kết cục mang khối lượng $\frac{1}{36}$, và $S$ chuyển khối lượng này đến điểm $S(\omega)$ trên trục số. Sáu kết cục có tổng bằng 7 đặt khối lượng $\frac{6}{36}$ lên điểm 7.

::: figure fig:rv-pushforward {fig=p1-distribution-pushforward width=1.0}
Phân phối của tổng $S$ của hai con xúc xắc. (a) 36 kết cục, mỗi kết cục có xác suất $\frac{1}{36}$; sáu kết cục có tổng bằng 7 được tô màu nhấn. (b) Tổng chuyển khối lượng của mỗi kết cục đến điểm $S(\omega)$, nên điểm $k$ nhận khối lượng $\frac{6 - \lvert k - 7 \rvert}{36}$.
:::

Sau phép chuyển này, ta không cần đến các kết cục nữa. Để tìm $\mathbb{P}(4.5 < S \le 7)$, ta cộng khối lượng của các điểm 5, 6 và 7 và được $\frac{4 + 5 + 6}{36} = \frac{15}{36}$. Ta không bao giờ phải nhìn lại lưới. Xác suất mới này trên trục số là phân phối của $S$.

## Phân phối của một biến ngẫu nhiên

::: definition def:distribution (Phân phối)
Cho $X$ là một biến ngẫu nhiên trên $(\Omega, \mathcal{F}, \mathbb{P})$. **Phân phối** của $X$, còn gọi là luật của nó, là hàm $\mu_X$ trên các tập Borel cho bởi
$$ \mu_X(B) = \mathbb{P}(X \in B) = \mathbb{P}\big(X^{-1}(B)\big), \qquad B \in \mathcal{B}(\mathbb{R}) . $$
Khi $\mu_X = \mu$, ta nói $X$ có phân phối $\mu$ và viết $X \sim \mu$.
:::

::: lean def:distribution
:::

Các giá trị $\mu_X(B)$ tồn tại vì $X$ đo được: mỗi $X^{-1}(B)$ là một biến cố. Đây là lý do thứ hai cho định nghĩa ở @sec:rv-random-variables.

::: proposition prop:rv-distribution-is-probability (Phân phối là một xác suất trên trục số)
Phân phối $\mu_X$ của một biến ngẫu nhiên $X$ là một độ đo xác suất trên $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$.
:::

::: proof
Mỗi giá trị $\mu_X(B)$ là một xác suất, nên nó nằm trong $[0, 1]$. Tiếp theo, $\mu_X(\mathbb{R}) = \mathbb{P}(X^{-1}(\mathbb{R})) = \mathbb{P}(\Omega) = 1$. Cho $B_1, B_2, \ldots$ là các tập Borel đôi một rời nhau. Các nghịch ảnh của chúng cũng đôi một rời nhau: một kết cục $\omega$ thuộc $X^{-1}(B_j) \cap X^{-1}(B_k)$ sẽ có $X(\omega)$ thuộc $B_j \cap B_k = \varnothing$. Nghịch ảnh của một hợp là hợp của các nghịch ảnh. Vậy tính cộng tính đếm được của $\mathbb{P}$ cho
$$ \mu_X\Big(\bigcup_n B_n\Big) = \mathbb{P}\Big(\bigcup_n X^{-1}(B_n)\Big) = \sum_n \mathbb{P}\big(X^{-1}(B_n)\big) = \sum_n \mu_X(B_n) . $$
Đó là hai tiên đề của @def:probability-space.
:::

::: lean prop:rv-distribution-is-probability
:::

Như vậy một biến ngẫu nhiên chuyển không gian xác suất $(\Omega, \mathcal{F}, \mathbb{P})$ thành một không gian xác suất mới $(\mathbb{R}, \mathcal{B}(\mathbb{R}), \mu_X)$. Mọi câu hỏi chỉ về riêng $X$ đều là một câu hỏi về $\mu_X$. Các câu hỏi về hai biến ngẫu nhiên cùng lúc, chẳng hạn “có phải $X < Y$ không?”, cần nhiều hơn thế: Chương 7 nghiên cứu chúng.

::: example ex:rv-distributions (Các phân phối)
1. Cho $X$ là số lần ra mặt ngửa trong ba lần tung một đồng xu cân đối. Phân phối của nó đặt các khối lượng $\frac18$, $\frac38$, $\frac38$ và $\frac18$ lên các điểm 0, 1, 2 và 3, và $\mu_X(B)$ là tổng khối lượng của các điểm thuộc $B$. Chẳng hạn $\mu_X([1.5, 10]) = \frac38 + \frac18 = \frac12$.
2. Cho $\omega$ đều trên $[0, 1]$ và $X(\omega) = \omega$. Khi đó $\mu_X([c, d]) = d - c$ với $0 \le c \le d \le 1$, nên $\mu_X$ là xác suất đều trên $[0, 1]$, nay được xem như một xác suất trên $\mathbb{R}$ gán cho $\mathbb{R} \setminus [0, 1]$ xác suất 0.
3. Với cùng $\omega$ đó, đặt $Y(\omega) = 1 - \omega$. Với $0 \le c \le d \le 1$, biến cố $\{c \le Y \le d\}$ là $\{1 - d \le \omega \le 1 - c\}$, có độ dài $d - c$. Vậy $Y$ có cùng phân phối với $X$, mặc dù $Y(\omega) \ne X(\omega)$ với mọi $\omega \ne \frac12$.
:::

Ví dụ 3 cho thấy một điểm quan trọng. Khi hai biến ngẫu nhiên có cùng một phân phối, ta nói chúng cùng phân phối. Chúng không nhất thiết bằng nhau, và thậm chí có thể không bao giờ bằng nhau. Số lần ra mặt ngửa $X$ và số lần ra mặt sấp $Y$ trong ba lần tung có cùng phân phối, nhưng $X + Y = 3$ là số lẻ, nên $\mathbb{P}(X = Y) = 0$.

## Mọi phân phối đều đến từ một biến ngẫu nhiên

Ngược lại, xuất phát từ một độ đo xác suất $\mu$ trên $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$. Có biến ngẫu nhiên nào có phân phối $\mu$ không? Có, và cách xây dựng rất ngắn.

::: proposition prop:rv-canonical (Biến ngẫu nhiên chính tắc)
Cho $\mu$ là một độ đo xác suất trên $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$. Trên không gian xác suất $(\mathbb{R}, \mathcal{B}(\mathbb{R}), \mu)$, hàm đồng nhất $X(\omega) = \omega$ là một biến ngẫu nhiên với $X \sim \mu$.
:::

::: proof
Với mọi tập Borel $B$, nghịch ảnh $X^{-1}(B) = B$ thuộc $\mathcal{B}(\mathbb{R})$, nên $X$ đo được, và $\mu_X(B) = \mu(X^{-1}(B)) = \mu(B)$.
:::

::: lean prop:rv-canonical
:::

Đó là lý do một cuốn sách xác suất có thể nói “cho $X$ là một biến ngẫu nhiên có phân phối $\mu$” mà không cần nêu tên một không gian xác suất: luôn có một không gian như vậy. Ở @sec:rv-quantiles, ta xây dựng một không gian khác, trên không gian đều $[0, 1]$, mà máy tính có thể dùng.

::: example ex:rv-first-head (Ví dụ mẫu: mặt ngửa đầu tiên)
Ở mỗi lần tung, một đồng xu ra mặt ngửa với xác suất $p \in (0, 1)$, và các lần tung độc lập, trong mô hình tung đồng xu vô hạn lần của @thm:cp-coin-tossing. Gọi $T$ là thứ tự của lần tung ra mặt ngửa đầu tiên. Mặt ngửa đầu tiên xuất hiện ở lần tung thứ $n$ khi $n - 1$ lần tung đầu ra mặt sấp và lần tung thứ $n$ ra mặt ngửa, nên $\mathbb{P}(T = n) = (1 - p)^{n-1} p$ với $n = 1, 2, \ldots$. Biến cố “không bao giờ ra mặt ngửa” có xác suất 0, như ở Chương 1. Trên biến cố đó ta đặt $T = 0$, để $T$ có giá trị thực ở mọi nơi. Mỗi tập $\{T = n\}$ là một biến cố, và $\{T \le x\}$ là hợp đếm được của các tập như vậy, nên $T$ là một biến ngẫu nhiên. Với mọi tập Borel $B$, tính cộng tính đếm được cho
$$ \mu_T(B) = \sum_{n \in B, \, n \ge 1} (1 - p)^{n-1} p . $$
Chẳng hạn, với $B = [5, \infty)$, ta được $\mu_T(B) = \sum_{n \ge 5} (1 - p)^{n-1} p = (1 - p)^4$, xác suất để bốn lần tung đầu đều ra mặt sấp. Với một đồng xu cân đối, số này bằng $\frac{1}{16}$.
:::

Hai phân phối $\mu_X$ và $\mu_Y$ không cho ta biết $X$ và $Y$ phụ thuộc vào nhau như thế nào. Trường hợp đơn giản nhất là không phụ thuộc gì cả. Ta nói các biến ngẫu nhiên $X_1, \ldots, X_n$ trên cùng một không gian xác suất là độc lập nếu các biến cố $\{X_1 \le x_1\}, \ldots, \{X_n \le x_n\}$ độc lập toàn phần với mọi số thực $x_1, \ldots, x_n$. Các số trên $n$ con xúc xắc, hay kết quả của $n$ lần tung trong mô hình của @thm:cp-coin-tossing, độc lập theo nghĩa này. Chương 7 nghiên cứu định nghĩa này, và chứng minh rằng khi đó các biến cố $\{X_i \in B_i\}$ với các tập Borel $B_i$ cũng độc lập toàn phần. Trong chương này, ta chỉ dùng định nghĩa, trong một số ví dụ và bài tập.

::: pitfall pit:rv-distribution-not-variable (Phân phối không xác định biến)
Phân phối của $X$ cho biết mỗi tập giá trị có khả năng xảy ra đến mức nào. Nó không nói gì về việc kết cục nào cho giá trị nào. Vì vậy từ “$X$ và $Y$ có cùng phân phối”, bạn không thể kết luận $X = Y$, hay $X + Y = 2X$, hay $X$ và $Y$ có liên hệ gì với nhau. Với số lần ra mặt ngửa và mặt sấp trong ba lần tung, $X + Y = 3$, còn $2X$ nhận các giá trị 0, 2, 4 và 6.
:::

::: check chk:rv-distributions
1. Cho $S$ là tổng của hai con xúc xắc. Tìm $\mu_S(\{2, 3, 12\})$ và $\mu_S([0, 4.5])$.
2. Cho $\omega$ đều trên $[0, 1]$ và $X(\omega) = 2\omega$. Tìm $\mu_X([0.5, 1])$ và $\mu_X([1, 5])$. $\mu_X$ có phải là xác suất đều trên $[0, 2]$ không?
3. Cho hai biến ngẫu nhiên trên không gian mẫu của một lần gieo xúc xắc có cùng phân phối nhưng là hai hàm khác nhau.
:::
