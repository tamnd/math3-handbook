---
title: "Các bài toán còn mở và đã giải"
source: content/A15-finite-group-theory/11-cfsg-classification/08-cfsg-research.md
source_hash: "a5085f3f"
translator: agent
reviewed_by: ""
---

Một số câu hỏi về nhóm hữu hạn dễ phát biểu và đã để ngỏ trong nhiều thập niên. Với vài câu hỏi trong số đó, câu trả lời đến cùng với định lý phân loại, và ta xem sáu chủ đề với các ví dụ nhỏ. *Không định lý nào của mục này được chứng minh ở đây.* Các mốc thời gian đúng vào ngày 28 tháng 12 năm 2026.

## Hoán tử

Cho $G$ là một nhóm đơn không abel. Các hoán tử $xyx^{-1}y^{-1}$ sinh ra $G' = G$. Nhưng có phải mỗi phần tử của $G$ đều chính là một hoán tử không? Năm 1951, Ore chứng minh điều này cho $A_n$ với $n \ge 5$ và đưa ra giả thuyết rằng nó cũng đúng cho các nhóm khác [@ore1951].

::: theorem thm:cfsg-ore (Giả thuyết Ore) {lean="none: được phát biểu mà không chứng minh, và cần định lý phân loại"}
Theo định lý phân loại, mỗi phần tử của một nhóm đơn hữu hạn không abel là một hoán tử.
:::

Liebeck, O'Brien, Shalev và Tiep hoàn tất chứng minh vào năm 2010 [@liebeck2010]. Các trường hợp lớn nhất còn lại là các nhóm ma trận trên các trường nhỏ. Công cụ chính là một công thức của Frobenius: số các cặp $(x, y)$ trong $G \times G$ với $xyx^{-1}y^{-1} = g$ là
$$
|G| \sum_\chi \frac{\chi(g)}{\chi(1)} .
$$ {#eq:cfsg-commutators}
Tổng lấy trên các đặc trưng bất khả quy của $G$. Vậy ta phải chứng minh rằng tổng này khác 0.

::: example ex:cfsg-commutators (Các hoán tử trong $A_5$)
Các đặc trưng của $A_5$ có các bậc 1, 3, 3, 4 và 5. Với một phần tử cấp 2, các giá trị là $1, -1, -1, 0, 1$. Tổng là $1 - \frac13 - \frac13 + 0 + \frac15 = \frac{8}{15}$, và có 32 cặp. Theo cách ấy, mỗi phần tử cấp 3 đến từ 63 cặp, mỗi phần tử cấp 5 đến từ 65 cặp, và phần tử 1 đến từ 300 cặp. Mọi cặp đều đã được đếm: $300 + 15 \cdot 32 + 20 \cdot 63 + 24 \cdot 65 = 3600 = 60^2$.
:::

Thompson đòi hỏi nhiều hơn: có phải $G$ có một lớp liên hợp $C$ sao cho mỗi phần tử là tích của hai phần tử của $C$? Điều này sẽ cho ngay giả thuyết Ore. Nếu $1 = ab$ với $a, b \in C$, thì $C$ chứa nghịch đảo của $a$. Vậy mỗi phần tử có dạng $c\,yc^{-1}y^{-1}$ với $c \in C$. Một bản thảo tháng 8 năm 2026 tuyên bố đã xong các trường hợp cuối cùng của phát biểu này [@liao2026]. Chúng tôi không tìm thấy bài điểm nào về nó.

## Đặc trưng có bậc lẻ

::: theorem thm:cfsg-mckay (Giả thuyết McKay) {lean="none: được phát biểu mà không chứng minh, và cần định lý phân loại"}
Cho $G$ là một nhóm hữu hạn, $p$ là một số nguyên tố và $P$ là một $p$-nhóm con Sylow của $G$. Khi đó, theo định lý phân loại, $G$ và $N_G(P)$ có cùng số đặc trưng bất khả quy có bậc không chia hết cho $p$.
:::

Năm 1972, McKay cho in quan sát của ông với $p = 2$ và một số nhóm đơn [@mckay1972]. Năm 2007, Isaacs, Malle và Navarro quy phát biểu này về một tính chất của các nhóm đơn hữu hạn [@isaacsmallenavarro2007]. Sau đó phải chứng minh tính chất ấy cho từng họ và từng số nguyên tố. Cabanes và Späth hoàn tất trường hợp cuối cùng. Bài báo của họ được đưa lên arXiv năm 2024 và được công bố trên tạp chí năm 2026 [@cabanes2026].

::: example ex:cfsg-mckay (Trở lại nhóm $A_5$)
Lấy $p = 2$. Bốn trong các bậc 1, 3, 3, 4 và 5 là số lẻ. Ở đây $P = V_4$ và $N_G(P) = A_4$, với các đặc trưng bất khả quy có các bậc 1, 1, 1 và 3. Cả bốn đều lẻ. Với $p = 5$, các bậc không chia hết cho 5 là 1, 3, 3 và 4. Chuẩn hóa tử là nhóm nhị diện $D_5$, với các bậc 1, 1, 2 và 2. Lại có bốn đặc trưng ở cả hai bên.
:::

Để đến định lý thứ hai, hãy nhớ lại từ A8 (@def:modr-block) rằng một số nguyên tố $p$ chia các đặc trưng bất khả quy của $G$ thành các *khối (block)*. Ứng với mỗi khối là một $p$-nhóm con $D$ của $G$, sai khác một phép liên hợp, được gọi là một *nhóm khuyết (defect group)*. Với khối của đặc trưng tầm thường, nó là một $p$-nhóm con Sylow. Ta viết $n_p$ cho lũy thừa lớn nhất của $p$ chia hết $n$.

::: theorem thm:cfsg-height-zero (Giả thuyết chiều cao không của Brauer) {lean="none: được phát biểu mà không chứng minh, và cần định lý phân loại"}
Cho $B$ là một khối của một nhóm hữu hạn $G$ với số nguyên tố $p$, có nhóm khuyết $D$. Khi đó, theo định lý phân loại, $D$ là nhóm abel khi và chỉ khi $\chi(1)_p = |G : D|_p$ với mọi đặc trưng bất khả quy $\chi$ trong $B$.
:::

Kessar và Malle hoàn thành một chiều vào năm 2013 [@kessarmalle2013]. Chiều kia được Ruhstorfer chứng minh với $p = 2$ [@ruhstorfer2025], và được Malle, Navarro, Schaeffer Fry và Tiep chứng minh với $p$ lẻ [@malle2024]. Trong $A_5$ với $p = 2$, các đặc trưng có bậc 1, 3, 3 và 5 tạo thành một khối. Nhóm khuyết của nó là nhóm abel $V_4$, và cả bốn bậc đều lẻ. Đặc trưng bậc 4 tự nó là một khối với $D = 1$, và $4 = 60_2$.

## Nghiệm của một phương trình

Cho $n$ là một ước của $|G|$. Năm 1895, Frobenius chứng minh rằng số nghiệm của $x^n = 1$ trong $G$ là một bội của $n$. Ông cũng đưa ra một giả thuyết về trường hợp số ấy đúng bằng $n$ [@iiyoriyamaki1991].

::: theorem thm:cfsg-frobenius (Giả thuyết Frobenius) {lean="none: được phát biểu mà không chứng minh, và cần định lý phân loại"}
Cho $n$ là một ước của cấp của nhóm hữu hạn $G$. Nếu $x^n = 1$ có đúng $n$ nghiệm trong $G$, thì theo định lý phân loại, các nghiệm tạo thành một nhóm con.
:::

Tập nghiệm bất biến dưới phép liên hợp, nên nhóm con ấy là chuẩn tắc. Trong $A_4$, phương trình $x^4 = 1$ có bốn nghiệm, chúng tạo thành $V_4$. Phương trình $x^3 = 1$ có chín nghiệm, là một bội của 3, và chúng không tạo thành nhóm con. Năm 1954, Zemlin chứng minh rằng một phản ví dụ nhỏ nhất là một nhóm đơn không abel. Sau đó phải xét từng họ một. Năm 1991, Iiyori và Yamaki thông báo rằng công việc này đã kết thúc [@iiyoriyamaki1991].

## Đẳng cấu đồ thị

Cho hai đồ thị với $n$ đỉnh. Có một song ánh giữa các đỉnh bảo toàn các cạnh không? Đây là một bài toán về nhóm hoán vị trong một bộ áo khác. Năm 1980, Luks giải nó cho các đồ thị có bậc bị chặn, bằng cách đi xuống qua các khối và các nhóm nguyên thủy [@luks1980]. Với mọi đồ thị, ông có cận $\exp(c\sqrt{n\log n})$ vào năm 1983, và cận ấy đứng vững trong ba thập niên [@babai2016].

Tháng 12 năm 2015, Babai đăng một bài báo với một thuật toán có cận $\exp((\log n)^c)$, trong đó $c$ là một hằng số [@babai2016]. Ngày 4 tháng 1 năm 2017, ông rút lại cận này, vì Helfgott đã tìm thấy một lỗi trong phần phân tích. Năm ngày sau, ông thông báo một bước đã được sửa, và cận được khôi phục [@babai2017]. Helfgott viết một bản trình bày đầy đủ cho seminar Bourbaki [@helfgott2019]. Trong phiên bản đầu, định lý phân loại được dùng ở hai chỗ. Một chỗ là danh sách các nhóm nguyên thủy có cấp lớn, và chỗ kia là giả thuyết Schreier. Babai nhận xét rằng có thể tránh được chỗ dùng thứ nhất. Một bản thảo của Pyber tháng 5 năm 2016 tuyên bố một cận yếu hơn cùng loại mà không dùng định lý phân loại [@pyber2016].

Chúng tôi không biết một thuật toán nào chỉ cần một số bước đa thức, và cũng không biết một chứng minh nào rằng không có thuật toán như thế.

## Một ít điểm nhìn thấy tất cả

Một *cơ sở (base)* của một nhóm hoán vị $G$ là một tập điểm sao cho chỉ có $1$ giữ cố định mọi điểm của tập ấy. Trong một chuỗi ổn định hóa, ta giữ cố định các điểm của một cơ sở, lần lượt từng điểm một. Với $S_n$, một cơ sở cần $n - 1$ điểm. Cameron đưa ra giả thuyết rằng phần lớn các nhóm nguyên thủy khác có những cơ sở gồm một ít điểm.

::: theorem thm:cfsg-base (Cỡ của cơ sở) {lean="none: được phát biểu mà không chứng minh, và cần định lý phân loại"}
Cho $G$ là một nhóm nguyên thủy hầu đơn với đế $T$. Loại trừ các tác động *tiêu chuẩn (standard)*: các tác động của $T = A_m$ trên các tập chữ cái hoặc trên các phân hoạch $m$ chữ cái thành các phần bằng nhau, và các tác động của các nhóm cổ điển trên các không gian con cùng với một ít tác động họ hàng gần. Khi đó, theo định lý phân loại, $G$ có một cơ sở gồm nhiều nhất bảy điểm. Chỉ với $M_{24}$ trên 24 điểm mới cần đến số 7.
:::

Chứng minh nằm rải trong bốn bài báo từ năm 2007 đến năm 2011 [@burness2007; @burness2009; @burness2010; @burnessguralnicksaxl2011]. Bài đầu tiên có danh sách chính xác các tác động tiêu chuẩn.

## Điều gì còn mở

Chính định lý phân loại cũng để lại những câu hỏi. Có một chứng minh nào mà một người có thể đọc được một mình không? Có một lý do nào để có 26 nhóm ngoại lệ, ngoài việc cuộc tìm kiếm đã dừng lại, không? Không ai có một câu trả lời mà chúng tôi có thể phát biểu thành một định lý. Cũng có công việc theo hướng ngược lại: tìm cho các hệ quả những chứng minh tránh được danh sách, như trong trường hợp của Flavell.

::: check chk:cfsg-research
1. Có bao nhiêu cặp $(x, y)$ trong $S_3$ có hoán tử bằng $1$? Hãy dùng @eq:cfsg-commutators.
2. Hãy kiểm tra đẳng thức McKay với $G = S_4$ và $p = 3$. Các bậc của $S_4$ là 1, 1, 2, 3 và 3.
3. Những số $n$ nào có tính chất là $x^n = 1$ có đúng $n$ nghiệm trong $S_3$, trong đó $n$ chia hết 6?
:::
