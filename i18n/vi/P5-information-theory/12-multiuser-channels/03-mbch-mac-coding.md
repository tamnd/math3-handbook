---
title: "Mã hóa cho hai bên gửi"
source: content/P5-information-theory/12-multiuser-channels/03-mbch-mac-coding.md
source_hash: "c5f02bdc"
translator: agent
reviewed_by: ""
---

Một mã ngẫu nhiên cho một bên gửi hoạt động tốt, vì một từ mã sai không liên quan gì đến đầu ra. Với hai bên gửi, có ba cách để sai. Bên nhận có thể giải mã sai thông điệp của Anna, thông điệp của Ben, hoặc cả hai. Trong mỗi trường hợp, một phần khác nhau của đầu vào không liên quan gì đến đầu ra. Từ đó ta có ba cạnh của ngũ giác.

## Một từ không liên quan nhưng biết một phần sự thật

Ta cần các từ điển hình cho ba chữ cái. Cho $(U, X, Y)$ có phân phối đồng thời $p(u, x, y)$ trên các bảng chữ cái hữu hạn, và cho $\varepsilon > 0$. Như trong @rem:ccth-many, một bộ ba từ $(u^n, x^n, y^n)$ là *điển hình* nếu $p(u^n, x^n, y^n) > 0$ và
$$ \Big| \frac1n \log \frac1{p(\cdot)} - H(\cdot) \Big| \le \varepsilon $$ {#eq:mbch-typical}
cho mỗi nhóm trong bảy nhóm $U$, $X$, $Y$, $(U, X)$, $(U, Y)$, $(X, Y)$ và $(U, X, Y)$. Với $n$ bộ ba độc lập có phân phối $p$, mỗi điều kiện trong bảy điều kiện này đúng với một xác suất dần tới 1, theo bất đẳng thức Chebyshev như trong @thm:ccth-joint-aep. Theo cận hợp (@thm:union-bound), cả bảy điều kiện cùng đúng với một xác suất dần tới 1.

Phần thứ ba của @thm:ccth-joint-aep nói về hai từ độc lập. Ở đây từ sai $x^n$ được tạo ra từ từ đúng $u^n$, và chỉ khi đã biết từ đúng này thì từ sai mới độc lập với $y^n$.

::: lemma lem:mbch-conditional-typical (Một từ sai bên cạnh một từ đúng) {lean="none: chưa có trong Mathlib"}
Cho $u^n$ và $y^n$ là các từ cố định với $p(u^n) > 0$. Cho $X'^n$ có các chữ cái độc lập, và cho $X'_i$ có phân phối $p(x \mid u_i)$. Khi đó
$$ \mathbb{P}\big( (u^n, X'^n, y^n) \text{ là điển hình} \big) \le 2^{-n (I(X; Y \mid U) - 4 \varepsilon)} . $$ {#eq:mbch-conditional-typical}
Cận này cũng đúng cho các từ ngẫu nhiên $U^n$, $Y^n$ và $X'^n$, nếu với mọi giá trị của $U^n$ và $Y^n$, từ $X'^n$ có phân phối này khi biết các giá trị đó.
:::

::: proof
Gọi $T$ là tập các từ $x^n$ sao cho $(u^n, x^n, y^n)$ là điển hình. Nếu $T$ rỗng thì xác suất bằng 0. Nếu tập này khác rỗng, lấy $x^n \in T$. Theo các điều kiện cho $(U, X)$ và $U$,
$$ p(x^n \mid u^n) = \frac{p(u^n, x^n)}{p(u^n)} \le \frac{2^{-n (H(U, X) - \varepsilon)}}{2^{-n (H(U) + \varepsilon)}} = 2^{-n (H(X \mid U) - 2 \varepsilon)} . $$
Và theo các điều kiện cho $(U, X, Y)$ và $(U, Y)$,
$$ p(x^n \mid u^n, y^n) \ge \frac{2^{-n (H(U, X, Y) + \varepsilon)}}{2^{-n (H(U, Y) - \varepsilon)}} = 2^{-n (H(X \mid U, Y) + 2 \varepsilon)} . $$
Các số này có tổng trên $T$ không vượt quá 1, nên $T$ có nhiều nhất $2^{n (H(X \mid U, Y) + 2 \varepsilon)}$ từ. Xác suất cần tìm không vượt quá số các từ nhân với giá trị lớn nhất của $p(x^n \mid u^n)$. Số mũ của tích này là $-n$ nhân với $H(X \mid U) - H(X \mid U, Y) - 4 \varepsilon = I(X; Y \mid U) - 4 \varepsilon$, theo @eq:mutu-conditional-forms. Với các từ ngẫu nhiên, lấy trung bình trên các giá trị của $(U^n, Y^n)$.
:::

Nếu $U$ là hằng số thì từ $X'^n$ độc lập với $Y^n$, và số mũ là $I(X; Y) - 4 \varepsilon$. Đây là cận cho các từ không liên quan trong @thm:ccth-joint-aep, với 4 thay cho 3.

## Định lý

::: theorem thm:mbch-mac-coding (Mã hóa cho hai bên gửi) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh rời rạc không nhớ với hai bên gửi. Mỗi điểm của $\mathcal{R}$ thuộc miền dung lượng, đối với sai số trung bình trên mọi cặp thông điệp.
:::

Kế hoạch gồm bốn ý. Lấy ngẫu nhiên hai bảng mã, mỗi bên gửi một bảng. Bên nhận tìm cặp từ duy nhất điển hình với đầu ra. Một cặp sai thuộc một trong ba loại, và mỗi loại cho một cạnh của ngũ giác. Sau đó, chia sẻ thời gian lấp đầy bao lồi.

::: proof
*Phần 1: bên dưới một ngũ giác.* Cho $X_1$ và $X_2$ độc lập với các phân phối $p_1$ và $p_2$, và cho $a, b, c$ là các số trong @eq:mbch-three-bounds. Ta chỉ ra rằng $(R_1, R_2)$ đạt được trong mỗi trường hợp sau:
$$ \begin{cases} 0 < R_1 < a , \; 0 < R_2 < b , \; R_1 + R_2 < c , \\ 0 < R_1 < a , \; R_2 = 0 , \\ R_1 = 0 , \; 0 < R_2 < b . \end{cases} $$ {#eq:mbch-strict}
Đặt $M_j = \lceil 2^{n R_j} \rceil$. Khi đó $M_j - 1 \le 2^{n R_j}$, và $M_j = 1$ khi $R_j = 0$. Lấy ngẫu nhiên $M_1$ từ $X_1^n(m_1)$ với các chữ cái độc lập có phân phối $p_1$, và $M_2$ từ $X_2^n(m_2)$ với các chữ cái độc lập có phân phối $p_2$. Tất cả các chữ cái này độc lập với nhau. Nếu $\big( X_1^n(m_1), X_2^n(m_2), y^n \big)$ là điển hình với đúng một cặp $(m_1, m_2)$, thì bộ giải mã lấy cặp này. Trong trường hợp ngược lại, bộ giải mã bỏ cuộc.

Do tính đối xứng, trung bình của sai số trên mọi bảng là như nhau đối với mỗi cặp thông điệp. Vậy giả sử $(1, 1)$ là cặp đúng, và gọi $Y^n$ là đầu ra. Có bốn nguyên nhân có thể gây ra sai số.

*Cặp đúng không điển hình.* Ba từ này gồm $n$ bộ ba độc lập có phân phối của $(X_1, X_2, Y)$. Xác suất của biến cố này dần tới 0.

*Chỉ $m_1$ sai.* Với $m_1 \ne 1$, từ $X_1^n(m_1)$ độc lập với $\big( X_2^n(1), Y^n \big)$. Ta dùng @lem:mbch-conditional-typical với $U$ là hằng số, với $X = X_1$, và với cặp $(X_2, Y)$ làm đầu ra. Tập điển hình của bổ đề có ít điều kiện hơn tập của ta. Xác suất không vượt quá $2^{-n (a - 4 \varepsilon)}$, vì $I(X_1; X_2, Y) = I(X_1; Y \mid X_2) = a$ theo @eq:mutu-independent-condition. Tổng cộng, $M_1 - 1$ từ sai đóng góp không quá $2^{-n (a - R_1 - 4 \varepsilon)}$.

*Chỉ $m_2$ sai.* Tương tự, trường hợp này đóng góp không quá $2^{-n (b - R_2 - 4 \varepsilon)}$.

*Cả hai sai.* Với $m_1 \ne 1$ và $m_2 \ne 1$, cặp từ này độc lập với $Y^n$. Bổ đề với $X = (X_1, X_2)$ cho cận $2^{-n (c - 4 \varepsilon)}$ đối với mỗi cặp, và có nhiều nhất $2^{n (R_1 + R_2)}$ cặp.

Nếu $R_1 = 0$ thì không có $m_1$ sai nào, và chỉ có nguyên nhân thứ nhất và thứ ba. Vậy điều kiện $R_2 < b$ là đủ. Trường hợp $R_2 = 0$ cũng như vậy, với vai trò đổi cho nhau. Trong mọi trường hợp, chọn $\varepsilon$ nhỏ đến mức các số mũ xuất hiện đều âm. Khi đó sai số trung bình trên mọi bảng dần tới 0, và với mỗi $n$ có ít nhất một cặp bảng mã không tệ hơn trung bình này.

*Phần 2: chia sẻ thời gian.* Cho $r = \sum_{i=1}^k \lambda_i q_i$ là một điểm của $\mathcal{R}$, trong đó các điểm $q_i$ thuộc các ngũ giác, $\lambda_i > 0$ và $\sum_i \lambda_i = 1$. Cho $0 < t < 1$. Cặp $(0, 0)$ đạt được với một thông điệp cho mỗi bên gửi. Mỗi điểm $t q_i$ khác thỏa mãn một trong các điều kiện @eq:mbch-strict: nếu cả hai tọa độ của $q_i$ đều dương thì $a$, $b$ và $c$ dương, và thừa số $t$ làm cho mọi bất đẳng thức trở thành ngặt. Vậy $t q_i$ đạt được. Đặt $n_i = \lfloor \lambda_i n \rfloor$. Trong một từ có độ dài $n$, dùng một mã cho $t q_i$ trên $n_i$ vị trí, với $i = 1, \ldots, k$, lần lượt từng mã một. Tại các vị trí còn lại, có nhiều nhất $k$ vị trí như vậy, cả hai bên gửi đều gửi một chữ cái cố định. Bây giờ một thông điệp là một danh sách gồm $k$ thông điệp. Sai số tổng cộng không vượt quá tổng của $k$ sai số trung bình, và tổng này dần tới 0, vì $n_i \to \infty$.

Gọi $r_j$ và $q_{ij}$ là các tọa độ ứng với bên gửi $j$. Khi đó
$$ \log M_j \ge \sum_{i=1}^k n_i \, t \, q_{ij} \ge n t \, r_j - t \sum_{i=1}^k q_{ij} . $$ {#eq:mbch-rounding}
Tổng cuối cùng không phụ thuộc vào $n$. Vậy với mỗi $t' < t$, các tốc độ $t' r_1$ và $t' r_2$ được đạt tới với mọi $n$ đủ lớn, và $t' r$ đạt được. Ta có thể lấy $t'$ gần 1 tùy ý, nên $r$ thuộc bao đóng.
:::

@fig:mbch-errors cho thấy ba loại cặp sai trong một hình vuông gồm mọi cặp. Hai dải thì mỏng, có $M_1 - 1$ ô và $M_2 - 1$ ô. Phần còn lại thì lớn.

::: figure fig:mbch-errors {fig=p5-mbch-errors width=0.8}
Mọi cặp thông điệp khi $M_1 = M_2 = 8$. Ô đen là cặp đúng. Trong hàng của ô này chỉ $m_1$ sai, trong cột của ô này chỉ $m_2$ sai. Trong 49 ô còn lại, cả hai đều sai.
:::

::: example ex:mbch-adder-exponents (Hai tốc độ bằng nhau cho kênh cộng)
Lấy kênh cộng với các bit cân đối và $R_1 = R_2 = 0.7$. Các cận là $1$, $1$ và $1.5$. Hai loại sai số đầu có số mũ $1 - 0.7 = 0.3$, sai khác không quá $4 \varepsilon$. Loại thứ ba có số mũ $1.5 - 1.4 = 0.1$. Vậy với các từ dài, phần quyết định cận là các cặp mà cả hai thông điệp đều sai. Với $R_1 = 0.95$ và $R_2 = 0.4$, các số mũ là 0.05, 0.6 và 0.15, và bây giờ các cặp có $m_1$ sai là quan trọng nhất.
:::

::: remark rem:mbch-maximal (Sai số trung bình và sai số lớn nhất)
Với một bên gửi, ta có thể bỏ đi nửa xấu của các thông điệp và chuyển sang một sai số lớn nhất nhỏ. Ở đây cách này không dùng được. Ta không thể bỏ đi một *cặp* thông điệp xấu, vì mỗi bên gửi chỉ biết thông điệp của mình. Năm 1978 Gunter Dueck chỉ ra rằng với một số kênh, miền ứng với sai số lớn nhất nhỏ hơn [@dueck1978; @elgamalkim2010]. Vậy cụm từ “sai số trung bình” trong định lý là quan trọng.
:::

::: check chk:mbch-mac-coding
1. Chứng minh dùng ở đâu việc $X_1^n$ và $X_2^n$ được lấy độc lập với nhau?
2. Với kênh cộng và các bit cân đối, những số mũ nào trong ba số mũ bằng 0 tại điểm $(1, \frac12)$?
3. Hai bên gửi chia sẻ thời gian với $\lambda = \frac13$ và $n = 100$. Mỗi mã được bao nhiêu vị trí, và còn lại bao nhiêu vị trí?
4. Trong bổ đề, cho $X = Y$ và cho $U$ là hằng số. Cận nói gì?
:::
