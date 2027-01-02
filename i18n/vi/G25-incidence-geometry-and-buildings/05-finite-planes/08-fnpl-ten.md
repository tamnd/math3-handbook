---
title: "Cuộc tìm kiếm mặt phẳng cấp 10"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/08-fnpl-ten.md
source_hash: "946524ea"
translator: agent
reviewed_by: ""
---

Số $10$ không phải là một lũy thừa của số nguyên tố, và @thm:fnpl-bruck-ryser không loại trừ cấp $10$, vì $10 = 3^2 + 1^2$. Vậy $10$ từng là cấp đầu tiên mà chưa ai biết câu trả lời. Năm 1989, Lam, Thiel và Swiercz báo cáo một cuộc tìm kiếm bằng máy tính. Cùng với các kết quả trước đó, cuộc tìm kiếm này cho thấy không tồn tại mặt phẳng nào cấp $10$. Bài báo của họ nói rằng đây là ví dụ đầu tiên trong đó điều kiện của Bruck và Ryser không phải là điều kiện đủ [@lam1989].

Mục này có ba loại câu, và mỗi câu nói rõ nó thuộc loại nào. Một *định lý* có chứng minh ở đây. Một kết quả *chỉ phát biểu* là kết quả đến từ một nguồn mà ta nêu tên, và ta không chứng minh kết quả đó. Một *tìm kiếm* là một kết quả của một chương trình máy tính, được báo cáo bởi một nguồn mà ta nêu tên. Chương trình của chương này không chạy cuộc tìm kiếm nào trong số đó.

## Mã của một mặt phẳng cấp 10

Cho $\Pi$ là một mặt phẳng xạ ảnh cấp $10$. Khi đó $v = 111$. Cho $C = C_2(\Pi) \subseteq \mathbb{F}_2^{111}$ là mã nhị phân của $\Pi$ và $\hat C \subseteq \mathbb{F}_2^{112}$ là mã mở rộng của @sec:fnpl-code. Trên $\mathbb{F}_2$, ta có $-1 = 1$, nên dạng @eq:fnpl-form là tích vô hướng thông thường $x \cdot y + x_\infty y_\infty$ của $\mathbb{F}_2^{112}$. Ta viết $w_k$ cho số từ có trọng số $k$ trong $C$.

::: corollary cor:fnpl-ten-code (Mã của một mặt phẳng cấp 10) {lean="none: this library has not stated it yet"}
Cho $\Pi$ là một mặt phẳng xạ ảnh cấp $10$, $C = C_2(\Pi)$ và $\hat C$ là mã mở rộng của $C$.

1. Mã $C$ có số chiều $56$. Mã mở rộng $\hat C$ có độ dài $112$, và mã này bằng mã đối ngẫu của nó đối với tích vô hướng thông thường.
2. Trọng số của mỗi từ của $\hat C$ chia hết cho $4$. Trọng số của mỗi từ của $C$ bằng $0$ hoặc $3$ modulo $4$.
3. Từ $\mathbf{1}$ có mọi phần tử bằng $1$ thuộc $C$. Vậy $w_k = w_{111 - k}$ với mỗi $k$.
4. Mỗi từ khác $0$ của $C$ có trọng số ít nhất $11$, và $w_{11} = 111$: các từ có trọng số $11$ là các từ $\chi_L$ của các đường thẳng.
5. Các từ có trọng số $12$ là các từ $\chi_H$ của các siêu oval $H$ của $\Pi$. Vậy $w_{12}$ là số siêu oval của $\Pi$.
:::

::: proof
*Phần 1.* Số nguyên tố $2$ chia hết $10$ đúng một lần. Vậy @thm:fnpl-code áp dụng được với $p = 2$. Định lý đó cho $\dim C = (100 + 10 + 2)/2 = 56$, và $\hat C^\perp = \hat C$ đối với @eq:fnpl-form, mà ở đây là tích vô hướng.

*Phần 2.* Với các từ $x$ và $y$ của $\mathbb{F}_2^{112}$ có giá $X$ và $Y$, giá của $x + y$ là tập các điểm thuộc đúng một trong hai tập $X$ và $Y$. Vậy
$$ \mathrm{wt}(x + y) = \mathrm{wt}(x) + \mathrm{wt}(y) - 2 |X \cap Y| , $$
và $x \cdot y$ bằng $|X \cap Y|$ modulo $2$. Trên $\mathbb{F}_2$, mỗi từ của $\hat C$ là một tổng của các từ $\hat\chi_L$ đôi một khác nhau. Ta dùng quy nạp theo số số hạng. Tổng rỗng $0$ có trọng số $0$. Giả sử $x \in \hat C$ có trọng số chia hết cho $4$, và cho $y = \hat\chi_L$, có trọng số $11 + 1 = 12$. Theo phần 1, $x \cdot y = 0$, nên $|X \cap Y|$ chẵn và $4$ chia hết $2 |X \cap Y|$. Vậy $4$ chia hết $\mathrm{wt}(x + y)$.

Bây giờ cho $c = \sum_L a_L \chi_L$ thuộc $C$. Từ $\sum_L a_L \hat\chi_L = (c, \sigma(c))$ thuộc $\hat C$, và $\sigma(c)$ chỉ phụ thuộc vào $c$ vì $2$ chia hết $10$. Theo nhận xét sau @thm:fnpl-weight, $\sigma(c)$ là trọng số của $c$ modulo $2$. Vậy $4$ chia hết $\mathrm{wt}(c) + \sigma(c)$. Nếu $\mathrm{wt}(c)$ chẵn, thì $\sigma(c) = 0$ và $\mathrm{wt}(c) \equiv 0 \pmod 4$. Nếu $\mathrm{wt}(c)$ lẻ, thì $\sigma(c) = 1$ và $\mathrm{wt}(c) \equiv 3 \pmod 4$.

*Phần 3.* Cho $X$ là một điểm. $11$ đường thẳng đi qua $X$ đều chứa $X$, và mỗi điểm khác nằm trên đúng một trong các đường thẳng đó. Vì $11$ lẻ, tổng các từ của các đường thẳng đó là $\mathbf{1}$. Ánh xạ $c \mapsto c + \mathbf{1}$ là một song ánh từ $C$ lên chính nó, và ánh xạ này biến các từ có trọng số $k$ thành các từ có trọng số $111 - k$.

*Phần 4.* Theo phần 2 của @thm:fnpl-weight, mỗi từ khác $0$ có trọng số ít nhất $11$, và dấu bằng chỉ xảy ra với một bội khác $0$ của từ của một đường thẳng. Trên $\mathbb{F}_2$, bội khác $0$ duy nhất của $\chi_L$ là $\chi_L$, và các đường thẳng khác nhau cho các từ khác nhau. Vậy $w_{11} = 111$.

*Phần 5.* Cho $c$ có trọng số $12$. Trọng số này chẵn, nên $\sigma(c) = 0$, và theo phần 3 của @thm:fnpl-weight, giá của $c$ là một siêu oval. Ngược lại, cho $H$ là một siêu oval. Theo @prop:fnpl-arc-bound, mỗi đường thẳng cắt $H$ tại $0$ hoặc $2$ điểm, nên $\chi_H \cdot \chi_M = 0$ với mỗi đường thẳng $M$, và $\chi_H \in C^\perp$. Theo phần 3 của @thm:fnpl-code, $C^\perp \subseteq C$. Vậy $\chi_H$ là một từ có trọng số $12$ trong $C$. Một từ được xác định bởi giá của nó, nên các siêu oval và các từ có trọng số $12$ tương ứng một đối một.
:::

Theo phần 2 và phần 4, các trọng số có thể có của các từ khác $0$ là
$$ 11, \ 12, \ 15, \ 16, \ 19, \ 20, \ 23, \ 24, \ \dots , $$
và theo phần 3, danh sách này kết thúc ở $111$. Các nguồn gọi một tập gồm $12$ điểm không có ba điểm nào cùng nằm trên một đường thẳng là một *oval* của mặt phẳng cấp $10$ [@bright2020]. Trong chương này, một tập như vậy là một siêu oval, vì $12 = n + 2$.

## Bốn trường hợp

Các sự kiện sau chỉ được phát biểu ở đây, không chứng minh. Chứng minh của chúng dùng lý thuyết về các đa thức trọng số của các mã tự trực giao, một lý thuyết mà sách này không trình bày.

- Chỉ phát biểu. Assmus và Mattson chứng minh rằng mọi số $w_k$, với $0 \le k \le 111$, được suy ra từ $w_{12}$, $w_{15}$ và $w_{16}$. Kết quả này nằm trong một báo cáo năm 1970, được trích dẫn trong [@lam1989] và trong [@bright2020b].
- Chỉ phát biểu. Nếu $w_{12} = w_{15} = w_{16} = 0$, thì $w_{19} = 24{,}675$ [@bright2020b; @lam1989].
- Chỉ phát biểu. MacWilliams, Sloane và Thompson đưa cuộc tìm kiếm về bốn trường hợp, các trọng số $12$, $15$, $16$ và $19$ [@bright2020b].

Vậy một mặt phẳng cấp $10$ có một từ có trọng số $12$, $15$, $16$ hoặc $19$. Nếu không trọng số nào trong bốn trọng số này xuất hiện, thì không có mặt phẳng nào. Mỗi cuộc tìm kiếm trong bốn cuộc tìm kiếm dưới đây bắt đầu với một tập điểm có một trong các trọng số này, và cố gắng hoàn thành ma trận liên thuộc quanh tập đó.

Với trọng số $19$, có thêm cấu trúc. Cho $S$ là giá của một từ có trọng số $19$. Trọng số của từ đó lẻ, nên $\sigma = 1$, và theo @eq:fnpl-code-dot, mỗi đường thẳng cắt $S$ tại một số lẻ điểm. Hall chứng minh rằng $6$ đường thẳng cắt $S$ tại $5$ điểm, $37$ đường thẳng cắt $S$ tại $3$ điểm, và $68$ đường thẳng cắt $S$ tại $1$ điểm. Điều này chỉ được phát biểu ở đây, theo bản tóm tắt trong [@lam1989]. Lam, Thiel và Swiercz gọi $6$ đường thẳng đó là các *đường thẳng nặng* và $37$ đường thẳng đó là các *đường thẳng bộ ba* [@lam1989].

## Các cuộc tìm kiếm

@fig:fnpl-timeline sắp xếp các cuộc tìm kiếm theo thứ tự. Các thời gian chạy là những thời gian do các nguồn báo cáo.

*Trọng số 15.* Tìm kiếm, được báo cáo trong [@lam1989] và [@bright2020b]. Năm 1973, MacWilliams, Sloane và Thompson chứng minh bằng máy tính rằng $w_{15} = 0$. Cuộc tìm kiếm của họ dùng $3$ giờ trên một máy tính General Electric 635. Bruen và Fisher chỉ ra rằng $w_{15} = 0$ cũng được suy ra từ một kết quả máy tính trước đó của Denniston, kết quả này dùng $90$ phút trên một máy tính Elliott 4130.

*Trọng số 12.* Tìm kiếm, được báo cáo trong [@lam1989] và [@bright2020]. Năm 1983, Lam, Thiel, Swiercz và McKay chứng minh rằng một từ có trọng số $12$ không thể mở rộng thành một mặt phẳng. Vậy $w_{12} = 0$, và theo phần 5 của @cor:fnpl-ten-code, một mặt phẳng cấp $10$ không có siêu oval nào. Cuộc tìm kiếm dùng khoảng $4{,}400$ giờ trên một máy tính VAX-11/780.

*Trọng số 16.* Tìm kiếm, được báo cáo trong [@lam1989] và [@bright2020c]. Trong luận án năm 1974 của mình, Carter chứng minh rằng có sáu cấu hình xuất phát gồm $16$ điểm, và ông hoàn thành cuộc tìm kiếm cho bốn cấu hình trong số đó và một phần của cấu hình thứ năm. Năm 1985, Lam, Thiel và Swiercz hoàn thành các trường hợp còn lại, nên $w_{16} = 0$. Đây là các số đếm của [@lam1989]. Bài báo [@bright2020c] đếm mười trường hợp cho tám hàng đầu tiên của ma trận, năm trường hợp do Carter làm và năm trường hợp do Lam, Thiel và Swiercz làm. Hai bài báo chia các trường hợp theo những cách khác nhau. Các cuộc tìm kiếm này dùng khoảng $2{,}000$ giờ [@bright2020c].

*Trọng số 19.* Tìm kiếm, được báo cáo trong [@lam1989]. Với $w_{12} = w_{15} = w_{16} = 0$, một mặt phẳng phải có $24{,}675$ từ có trọng số $19$. Có $66$ cách để $6$ đường thẳng nặng cắt $19$ điểm. Lý thuyết loại bỏ $21$ trường hợp xuất phát trong số đó, và cuộc tìm kiếm loại bỏ $45$ trường hợp còn lại. Cuộc tìm kiếm dùng thời gian tương đương $800$ ngày trên một máy tính VAX-11/780 và ước tính $2{,}000$ giờ trên một máy tính CRAY-1A.

::: theorem thm:fnpl-ten (Lam, Thiel và Swiercz) {lean="none: the proof is a computer search; this library has not stated it"}
Không có mặt phẳng xạ ảnh nào cấp $10$.
:::

Định lý này chỉ được phát biểu ở đây, không chứng minh. Chứng minh của định lý là @cor:fnpl-ten-code, các sự kiện chỉ phát biểu về $w_{19}$ và bốn cuộc tìm kiếm [@lam1989]. Không chứng minh nào trong sách này dùng định lý này. Văn bản chỉ dùng định lý này để điền ô của số $10$ trong @fig:fnpl-orders.

::: figure fig:fnpl-timeline {fig=g25-fnpl-timeline width=0.97}
Cuộc tìm kiếm mặt phẳng cấp $10$. Phía trên trục là định lý của Bruck và Ryser, các cuộc tìm kiếm đầu tiên và cuộc tìm kiếm thứ hai của Roy, và phía dưới trục là các cuộc tìm kiếm mà một máy tính có thể kiểm tra kết quả. Các năm và các trường hợp lấy từ [@lam1989], [@bright2020], [@bright2020b], [@bright2020c] và [@bright2021].
:::

## Điều người đọc phải tin

Một người đọc kiểm tra chứng minh của @thm:fnpl-ten bằng tay có thể kiểm tra @cor:fnpl-ten-code, như trong mục này. Các sự kiện chỉ phát biểu về các đa thức trọng số đến từ các bài báo về lý thuyết mã mà [@lam1989] trích dẫn, và các sự kiện đó có chứng minh ở đó. Các cuộc tìm kiếm là một vấn đề khác. Người đọc không thể lặp lại các cuộc tìm kiếm đó bằng tay.

*Cuộc tìm kiếm năm 1989.* Lam, Thiel và Swiercz bàn về hai loại sai sót, lỗi trong các chương trình và lỗi trong phần cứng [@lam1989]. Để chống lỗi trong các chương trình, họ dùng hai chương trình khác nhau khi có thể, và họ so sánh các số đếm. Họ cũng kiểm tra các số đếm bên trong chương trình trong lúc chương trình loại bỏ các bản sao của cùng một cấu hình. Họ viết rằng khẳng định chắc chắn duy nhất là không có dấu hiệu nào của lỗi trong các chương trình. Họ hy vọng rằng một người khác sẽ lặp lại cuộc tìm kiếm, và họ giữ một nhật ký của mọi cuộc tìm kiếm cho mục đích này.

Để chống lỗi trong phần cứng, họ đưa ra lập luận sau [@lam1989]. Theo báo cáo, máy CRAY-1A có một lỗi phần cứng không bị phát hiện khoảng một lần trong một nghìn giờ, và họ tìm được một lỗi như vậy. Một mặt phẳng cấp $10$ sẽ có $24{,}675$ từ có trọng số $19$. Vậy cuộc tìm kiếm sẽ gặp mặt phẳng đó một lần với mỗi từ trong số đó, và có khoảng nửa triệu trường hợp bộ phận cùng loại trong cuộc tìm kiếm. Nếu mặt phẳng có hai trường hợp bộ phận khác nhau trong số $24{,}675$ trường hợp, thì một lỗi ngẫu nhiên phải tác động lên cả hai. Các kết quả trước đó cho thấy một mặt phẳng như vậy không có phép cộng tuyến nào ngoài phép đồng nhất. Vì điều này, họ cho rằng nhiều khả năng có hai trường hợp bộ phận khác nhau xuất hiện.

*Cuộc tìm kiếm năm 2011.* Roy lặp lại cuộc tìm kiếm trong luận án năm 2011 của mình, với $3.2$ tháng thời gian máy tính trên $15$ lõi bộ xử lý [@bright2020; @bright2020b]. Ông không tìm được mặt phẳng nào. Ông không tìm kiếm lại các siêu oval, vì cuộc tìm kiếm của ông không cần điều này [@bright2020]. Đây là một cuộc tìm kiếm thứ hai với các chương trình khác, nên bây giờ một sai sót phải nằm trong cả hai chương trình.

*Các chứng chỉ năm 2020 và 2021.* Bright, Cheung, Stevens, Kotsireas, Ganesh và, với trọng số $15$, Roy viết mỗi trường hợp thành một bài toán logic Boole. Một chương trình cho các bài toán như vậy, một bộ giải SAT, sau đó tìm kiếm trong mỗi trường hợp. Bộ giải cũng viết ra một *chứng chỉ*, một danh sách các bước mà một chương trình khác có thể kiểm tra từng bước một. Các trường hợp là các siêu oval [@bright2020], trọng số $15$ [@bright2020b], trọng số $16$ [@bright2020c] và trọng số $19$ [@bright2021]. Với trọng số $16$, cuộc tìm kiếm dùng khoảng $30$ giờ trên một máy tính để bàn, và các chứng chỉ có dung lượng khoảng $1$ terabyte [@bright2020c]. Với trọng số $19$, cuộc tìm kiếm dùng khoảng $24$ tháng trên các bộ xử lý của máy tính để bàn, và các chứng chỉ có dung lượng khoảng $110$ tebibyte [@bright2021].

Công trình này tìm được các lỗi trong các cuộc tìm kiếm cũ. Trước cuộc tìm kiếm chính cho trọng số $19$, mỗi cuộc tìm kiếm lập một danh sách các trường hợp bộ phận. Các số đếm của [@bright2021] cho danh sách này không khớp với các số đếm năm 1989 hay với các số đếm năm 2011, và hai số đếm cũ cũng không khớp với nhau [@bright2021]. Với trọng số $15$, [@bright2020b] tìm được một lỗi trong một chương trình năm 2010, và thấy rằng cuộc tìm kiếm năm 2011 cho trường hợp này nhiều khả năng chưa đầy đủ. Với các chứng chỉ, kết quả không còn phụ thuộc vào các chương trình này.

Các tác giả của [@bright2021] nói rõ điều mà người đọc vẫn phải tin. Công trình của họ không phải là một chứng minh hoàn toàn hình thức. Công trình này dùng một kết quả của Carter năm 1974: một mặt phẳng cấp $10$ phải có một từ có trọng số $15$, có trọng số $16$, hoặc thuộc một loại có trọng số $19$ mà họ gọi là nguyên thủy. Kết quả này không có chứng minh nào mà một máy tính có thể kiểm tra. Công trình này cũng dùng các chương trình viết ra các bài toán logic Boole, và các chương trình này không được kiểm tra [@bright2021]. Trong dạng này, trường hợp các siêu oval là một lần kiểm tra thứ hai của cuộc tìm kiếm năm 1983, và lập luận cuối cùng không cần trường hợp đó.

::: check chk:fnpl-ten
1. Một từ khác $0$ của mã của một mặt phẳng cấp $10$ có thể có những trọng số nào từ $1$ đến $30$?
2. Cho $a_i$ là số đường thẳng cắt một tập $S$ gồm $19$ điểm tại đúng $i$ điểm. Chứng minh rằng $\sum_i a_i = 111$, $\sum_i i a_i = 209$ và $\sum_i i (i - 1) a_i = 342$. Các số đếm của Hall $a_5 = 6$, $a_3 = 37$ và $a_1 = 68$ có thỏa các phương trình này không?
3. Cho $L \ne M$ là hai đường thẳng của một mặt phẳng cấp $10$. Trọng số của $\chi_L + \chi_M$ bằng bao nhiêu, và kết quả này có phù hợp với phần 2 của @cor:fnpl-ten-code không?
:::
