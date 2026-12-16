---
title: "Tô màu các số"
source: content/D11-olympiad-combinatorics/05-pigeonhole-arguments/05-php-schur.md
source_hash: "376aedd6"
translator: agent
reviewed_by: ""
---

Một cách tô màu các số là một cách xếp vào hộp, mỗi màu một hộp. Định lý Schur ở D1 Chương 14 nói rằng một cách tô màu $1, 2, \dots, N$ bằng $r$ màu có $x$, $y$ và $x + y$ cùng một màu, một khi $N \ge R_r(3) - 1$ (@thm:schur). Ở đây $R_r(3)$ là số $n$ nhỏ nhất sao cho mọi cách tô màu các cạnh của $K_n$ bằng $r$ màu đều có một tam giác với ba cạnh cùng một màu. Chứng minh đã tô cạnh $\{i, j\}$ của một đồ thị đầy đủ bằng màu của $\lvert i - j \rvert$. Mục này chạy chứng minh đó trên một bài toán năm 1978, với nguyên lý chuồng bồ câu làm mọi bước.

## Mẹo hiệu số

@fig:php-schur cho thấy mẹo này trên một trường hợp nhỏ. Các số từ 1 đến 5 được tô hai màu, và các cạnh của $K_6$ trên các đỉnh $0, \dots, 5$ được tô màu của hiệu số của chúng. Cách tô màu 1 đến 5 có tổng $2 + 3 = 5$ cùng một màu, và đồ thị cho thấy nó là một tam giác.

::: figure fig:php-schur {fig=d11-php-schur}
Trái: các số từ 1 đến 5 tô hai màu, với 1 và 4 màu cam, còn 2, 3 và 5 màu xanh lam. Phải: đồ thị đầy đủ trên các đỉnh 0 đến 5, trong đó cạnh $\{i, j\}$ có màu của $\lvert i - j \rvert$, các cạnh màu cam vẽ nét đứt. Tam giác đậm $0, 2, 5$ có các hiệu số màu xanh lam 2, 3 và 5, và $2 + 3 = 5$.
:::

Một tam giác $i < j < k$ với ba cạnh cùng một màu cho các số $x = j - i$, $y = k - j$ và $z = k - i$ cùng một màu, và luôn có $x + y = z$. Nếu $x = y$, tam giác cho $2x = z$. Đồ thị quên mọi thứ trừ các hiệu số, và các hiệu số của ba số luôn tạo thành một tổng.

## Hội năm 1978

::: proposition prop:php-society (IMO 1978, Bài 6)
Một hội quốc tế có các hội viên đến từ sáu nước khác nhau. Danh sách hội viên có 1978 tên, đánh số $1, 2, \dots, 1978$. Khi đó có một hội viên mà số của người đó bằng tổng các số của hai hội viên cùng nước với mình, hoặc bằng hai lần số của một hội viên cùng nước với mình [@imo1978].
:::

Tô mỗi số từ 1 đến 1978 bằng nước của hội viên mang số đó. Ta muốn có $x$, $y$ và $x + y$ cùng một màu, cho phép $x = y$. Lập một đồ thị đầy đủ trên 1979 đỉnh $0, 1, \dots, 1978$, và tô cạnh $\{i, j\}$ bằng nước của hội viên $\lvert i - j \rvert$. Theo mẹo hiệu số, một tam giác với ba cạnh cùng một màu giải được bài toán. Vậy chỉ cần tìm một tam giác như vậy trong 1979 đỉnh với các cạnh tô 6 màu.

::: proof
Ta tìm một dãy các tập đỉnh, mỗi tập nằm trong tập trước, trong đó các cạnh tránh ngày càng nhiều màu.

Chọn một đỉnh $v_1$. 1978 cạnh của nó có 6 màu, nên ít nhất $\lceil 1978/6 \rceil = 330$ cạnh trong số đó có cùng một màu, chẳng hạn màu 1. Gọi $S_1$ là 330 đầu mút bên kia của các cạnh này. Nếu một cạnh bên trong $S_1$ có màu 1, nó tạo với $v_1$ một tam giác màu 1, và ta xong. Vậy giả sử các cạnh bên trong $S_1$ tránh màu 1.

Chọn một đỉnh $v_2$ của $S_1$. 329 cạnh của nó bên trong $S_1$ có 5 màu, nên ít nhất $\lceil 329/5 \rceil = 66$ cạnh trong số đó có cùng một màu, chẳng hạn màu 2. Gọi $S_2$ là 66 đầu mút bên kia của chúng. Một cạnh màu 2 bên trong $S_2$ tạo một tam giác với $v_2$, nên giả sử các cạnh bên trong $S_2$ tránh các màu 1 và 2.

Tiếp tục theo cùng cách đó. Từ $S_2$, một đỉnh có 65 cạnh với 4 màu, và $\lceil 65/4 \rceil = 17$ cạnh trong số đó cùng màu 3; chúng cho $S_3$ với 17 đỉnh. Từ $S_3$, một đỉnh có 16 cạnh với 3 màu, và $\lceil 16/3 \rceil = 6$ cạnh cùng màu 4; chúng cho $S_4$ với 6 đỉnh. Từ $S_4$, một đỉnh có 5 cạnh với 2 màu, và $\lceil 5/2 \rceil = 3$ cạnh cùng màu 5; chúng cho $S_5$ với 3 đỉnh. Các cạnh bên trong $S_5$ tránh các màu 1 đến 5, nên cả ba đều có màu 6, và $S_5$ là một tam giác cùng một màu. Ở mỗi giai đoạn, hoặc một tam giác cùng một màu xuất hiện, hoặc ta đi tiếp, và giai đoạn cuối cho một tam giác như vậy.
:::

Chứng minh này chính là chứng minh của cận Ramsey
$$ R_r(3) \le r \bigl(R_{r-1}(3) - 1\bigr) + 2 $$
từ D1 (@eq:ram-triangle-colors), viết ra cho sáu màu. Từ $R_1(3) = 3$, cận cho các giá trị 6, 17, 66, 327 và 1958 với $r = 2, \dots, 6$. Vậy 1958 đỉnh là đủ, tức là các hội viên $1, \dots, 1957$. Hội năm 1978 còn dư 21 hội viên.

Đọc ngược lại, chuỗi cho thấy mỗi giai đoạn cần bao nhiêu đỉnh. Giai đoạn cuối cần 3 đỉnh. Khi đó giai đoạn trước đó cần một đỉnh với $2 \cdot 2 + 1 = 5$ cạnh tô 2 màu, nên cần 6 đỉnh. Giai đoạn trước nữa cần $3 \cdot 5 + 1 = 16$ cạnh tô 3 màu, nên cần 17 đỉnh, và cứ thế. Mỗi giai đoạn nhân với số màu, nên số đỉnh tăng như $r!$, và @exr:php-schur-factorial làm điều này chính xác.

## Các màu đi được bao xa

D1 đã định nghĩa $S(r)$, số $N$ lớn nhất sao cho $1, \dots, N$ có thể tô bằng $r$ màu mà không có $x$, $y$, $x + y$ nào cùng một màu. Vậy $S(r) \le R_r(3) - 2$. Với hai màu, $S(2) = 4$: cách tô màu của @fig:php-schur thất bại ở 5, còn cách tô màu $\{1, 4\}$, $\{2, 3\}$ của 1 đến 4 thì được. Các giá trị đã biết là $S(3) = 13$, $S(4) = 44$ và $S(5) = 160$ [@heule2018]. Giá trị $S(6)$ chưa được biết, nên bài toán năm 1978 không biết dạng sắc của chính nó.

Hai ý tưởng của chứng minh thường quay trở lại. Thứ nhất, một cách tô màu các số cho một cách tô màu cạnh theo hiệu số. Thứ hai, một tập lớn cùng một màu cho phép ta bỏ màu đó và đi tiếp với ít màu hơn, như trong các chứng minh của định lý Ramsey. Trong các bài toán loại này, hãy đếm trước: cận $R_6(3) \le 1958$ đã cho ta biết chứng minh sẽ chạy được trước khi ta viết nó ra.

::: check chk:php-schur
1. Tô $1, \dots, 8$ bằng hai màu, theo việc số dư của số đó theo môđun 3 có bằng 1 hay không. Tìm $x$, $y$ và $x + y$ cùng một màu.
2. Trong chứng minh của @prop:php-society, vì sao 329 cạnh tại $v_2$ bên trong $S_1$ có nhiều nhất 5 màu?
3. Với ba nước và các hội viên $1, \dots, N$, chuỗi của chứng minh cần $N$ bằng bao nhiêu?
:::
