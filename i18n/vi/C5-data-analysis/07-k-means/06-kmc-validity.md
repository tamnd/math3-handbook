---
title: "Bao nhiêu cụm, và tốt đến đâu"
source: content/C5-data-analysis/07-k-means/06-kmc-validity.md
source_hash: "d43aaa19"
translator: agent
reviewed_by: ""
---

Mọi phương pháp của chương này đều trả về các cụm với bất kỳ $k$ nào, kể cả với dữ liệu hoàn toàn không có nhóm. Mục này hỏi dữ liệu ủng hộ bao nhiêu cụm, và các cụm khớp với các lớp đã biết tốt đến đâu.

## Khuỷu

Tổng bình phương trong cụm nhỏ nhất $W_k$ giảm khi $k$ tăng, xuống tới $W_n = 0$. Vậy $W_k$ nhỏ nhất không thể chọn $k$. Phương pháp khuỷu vẽ $W_k$ theo $k$ và tìm chỗ gãy, giá trị của $k$ mà sau đó một cụm mới đem lại ít lợi ích. Với dữ liệu chim cánh cụt đã chuẩn hóa, các lần chạy của thống kê khoảng cách dưới đây, mỗi lần là lần tốt nhất trong 20 lần chạy k-means++, cho các giá trị trong bảng. Các silhouette đến từ những lần chạy khác, có $W_k$ hơi khác với $k \ge 6$, với $W_6 = 203.96$.

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $W_k$ | 1364 | 564.05 | 378.28 | 299.52 | 231.92 | 203.80 | 186.49 | 170.98 |

Cụm thứ hai bớt đi 800 trên 1364, cụm thứ ba 186 và cụm thứ tư 79. Khung bên trái của @fig:kmc-elbow cho thấy một chỗ gãy tại $k = 2$ hoặc $k = 3$. Hai người đọc có thể thấy chỗ gãy ở hai nơi khác nhau, và thường không có chỗ gãy rõ ràng nào cả.

## Silhouette

Rousseeuw đề xuất hỏi mỗi điểm xem nó nằm trong cụm của mình tốt đến đâu [@rousseeuw1987]. Cho $e_{il}$ là khoảng cách giữa $x_i$ và $x_l$, như trong @def:kmc-linkage.

::: definition def:kmc-silhouette (Silhouette)
Cho $\mathcal{C}$ là một phân hoạch có ít nhất hai cụm khác rỗng, và cho $x_i$ nằm trong cụm $C$. Nếu $|C| = 1$, thì $s(i) = 0$. Nếu không, đặt
$$ a(i) = \frac{1}{|C| - 1} \sum_{l \in C, \, l \ne i} e_{il} , \qquad b(i) = \min_{C' \ne C} \frac{1}{|C'|} \sum_{l \in C'} e_{il} , $$
với giá trị nhỏ nhất lấy trên các cụm khác rỗng khác, và
$$ s(i) = \frac{b(i) - a(i)}{\max(a(i), b(i))} . $$
Số $s(i)$ là silhouette của $x_i$. Trung bình các silhouette của mọi điểm là **hệ số silhouette** của $\mathcal{C}$.
:::

Vậy $a(i)$ là khoảng cách trung bình từ $x_i$ tới phần còn lại của cụm của nó, và $b(i)$ là khoảng cách trung bình tới cụm khác gần nhất. Luôn có $-1 \le s(i) \le 1$. Một silhouette gần 1 nghĩa là điểm nằm sâu trong cụm của nó. Một giá trị gần 0 nghĩa là nó nằm giữa hai cụm, và một giá trị âm nghĩa là, tính trung bình, nó nằm gần một cụm khác hơn cụm của chính nó. Silhouette cần mọi khoảng cách, nên nó tốn $O(n^2 p)$ phép toán.

::: algorithm alg:kmc-silhouette (Các silhouette)
1. với $i = 1, \dots, n$:
2. | với mỗi cụm $C$: $\sigma_C \leftarrow \sum_{l \in C} e_{il}$
3. | cho $C$ là cụm của $x_i$; nếu $|C| = 1$: $s(i) \leftarrow 0$, và chuyển sang $i$ tiếp theo
4. | $a \leftarrow \sigma_C / (|C| - 1)$ và $b \leftarrow \min \{ \sigma_{C'} / |C'| : C' \ne C \text{ nonempty} \}$
5. | $s(i) \leftarrow (b - a) / \max(a, b)$
6. trả về $s(1), \dots, s(n)$
:::

Hàm `Silhouette` của gói `cluster` theo đúng các dòng này. Ở dòng 2, tổng $\sigma_C$ chứa cả $e_{ii} = 0$, nên dòng 4 chia cho $|C| - 1$.

Một quy tắc chọn $k$ có hệ số silhouette lớn nhất. Với chim cánh cụt, các hệ số của các phân hoạch k-means với $k = 2, \dots, 8$ là 0.5315, 0.4472, 0.3996, 0.3789, 0.3693, 0.3309 và 0.2855. Vậy quy tắc chọn $k = 2$, với các con Gentoo ở một cụm và phần còn lại ở cụm kia. Với $k = 3$, năm con có silhouette âm.

## Thống kê khoảng cách

Tibshirani, Walther và Hastie so sánh $\log W_k$ với giá trị của nó trên dữ liệu không có cụm [@tibshirani2001]. Họ rút $B$ tập tham chiếu, mỗi tập $n$ điểm, phân bố đều trong hộp được căng bởi giá trị nhỏ nhất và lớn nhất của mỗi biến. Cho $W^{*b}_k$ là tổng bình phương trong cụm nhỏ nhất của tập tham chiếu $b$. **Thống kê khoảng cách** là
$$ \operatorname{Gap}(k) = \frac{1}{B} \sum_{b=1}^{B} \log W^{*b}_k - \log W_k . $$ {#eq:kmc-gap}
Cho $\mathrm{sd}_k$ là độ lệch chuẩn của $B$ giá trị $\log W^{*b}_k$, với số chia $B$, và cho $s_k = \mathrm{sd}_k \sqrt{1 + 1/B}$. Quy tắc chọn $k$ nhỏ nhất với $\operatorname{Gap}(k) \ge \operatorname{Gap}(k + 1) - s_{k+1}$.

Thống kê khoảng cách đo xem $W_k$ giảm trên dữ liệu nhanh hơn bao nhiêu so với trên các điểm đều. Với chim cánh cụt, với $B = 20$, thống kê khoảng cách tăng từ 0.52 tại $k = 1$ lên 1.36 tại $k = 3$ và 1.58 tại $k = 5$, rồi đi ngang. Quy tắc chọn $k = 5$. Lựa chọn này mong manh. Các giá trị với $k = 5, \dots, 8$ cách nhau không quá 0.02, cỡ một sai số chuẩn. Với 10 lần chạy k-means cho mỗi lần khớp thay vì 20, quy tắc chọn 6.

::: figure fig:kmc-elbow {fig=c5-kmc-elbow width=0.95}
Ba cách chọn $k$ cho 342 con chim cánh cụt đã chuẩn hóa. Trái: tổng bình phương trong cụm nhỏ nhất $W_k$. Giữa: hệ số silhouette, lớn nhất tại $k = 2$ (khoanh tròn). Phải: thống kê khoảng cách với các thanh dài một sai số chuẩn $s_k$, với $B = 20$ tập tham chiếu đều. Quy tắc của Tibshirani, Walther và Hastie chọn $k = 5$ (khoanh tròn).
:::

Vậy với chim cánh cụt, ba quy tắc nói 2 hoặc 3, 2 và 5, còn các loài nói 3. Mỗi quy tắc đo một tính chất khác nhau của các cụm.

## So sánh hai phân hoạch

Khi các điểm có các lớp đã biết, ta có thể so sánh một phân hoạch với chúng. Nhãn chỉ được xác định sai khác một hoán vị, nên ta so sánh các cặp điểm. Hai phân hoạch đồng ý trên một cặp nếu cả hai đặt nó vào cùng một cụm, hoặc cả hai đặt nó vào hai cụm khác nhau. Chỉ số Rand là tỉ lệ của $\binom{n}{2}$ cặp mà trên đó chúng đồng ý. Nó gần 1 ngay cả với các phân hoạch ngẫu nhiên thành nhiều cụm, vì phần lớn các cặp đều tách nhau trong cả hai. Hubert và Arabie hiệu chỉnh nó theo sự ngẫu nhiên [@hubert1985].

::: definition def:kmc-ari (Chỉ số Rand hiệu chỉnh)
Cho $\mathcal{U} = \{U_1, \dots, U_r\}$ và $\mathcal{V} = \{V_1, \dots, V_s\}$ là hai phân hoạch của cùng $n$ điểm, và cho $n_{ab} = |U_a \cap V_b|$, $u_a = |U_a|$ và $v_b = |V_b|$. Đặt
$$ I = \sum_{a, b} \binom{n_{ab}}{2} , \qquad R = \sum_{a} \binom{u_a}{2} , \qquad K = \sum_{b} \binom{v_b}{2} , \qquad E = \frac{R K}{\binom{n}{2}} . $$
**Chỉ số Rand hiệu chỉnh** là
$$ \operatorname{ARI}(\mathcal{U}, \mathcal{V}) = \frac{I - E}{\frac12 (R + K) - E} , $$ {#eq:kmc-ari}
với $\operatorname{ARI} = 1$ khi mẫu số bằng 0.
:::

Ở đây $I$ đếm các cặp cùng nhau trong cả hai phân hoạch, còn $R$ và $K$ đếm các cặp cùng nhau trong mỗi phân hoạch. Cho các điểm của $\mathcal{V}$ được hoán vị đều ngẫu nhiên, với các kích thước cụm được giữ nguyên. Khi đó một cặp cùng nhau trong $\mathcal{U}$ sẽ cùng nhau trong $\mathcal{V}$ với xác suất $K / \binom{n}{2}$. Vậy $E$ là giá trị kỳ vọng của $I$, và [[expected-value|giá trị kỳ vọng]] của chỉ số Rand hiệu chỉnh bằng 0. Vì $I \le \min(R, K) \le \frac12 (R + K)$, chỉ số không vượt quá 1. Nó bằng 1 với hai phân hoạch bằng nhau (@exr:kmc-ari-self), và nó có thể âm.

::: algorithm alg:kmc-ari (Chỉ số Rand hiệu chỉnh)
1. $n_{ab} \leftarrow |U_a \cap V_b|$ với mọi $a$ và $b$, bằng một lượt duyệt qua các điểm
2. $I \leftarrow \sum_{a, b} \binom{n_{ab}}{2}$, $R \leftarrow \sum_a \binom{u_a}{2}$ và $K \leftarrow \sum_b \binom{v_b}{2}$, với $u_a = \sum_b n_{ab}$ và $v_b = \sum_a n_{ab}$
3. $E \leftarrow R K / \binom{n}{2}$
4. nếu $\frac12 (R + K) = E$: trả về 1
5. trả về $(I - E) / \bigl( \frac12 (R + K) - E \bigr)$
:::

Hàm `ARI` của gói `cluster` theo đúng các dòng này trong $O(n + rs)$ phép toán, với bảng các $n_{ab}$ ở dòng 1. Phép kiểm thử `TestARISelf` kiểm tra rằng chỉ số của một phân hoạch với chính nó bằng 1, kể cả khi các nhãn được đổi tên.

## Tìm lại các loài

Với $k = 3$, k-means tìm ra ba loài chim cánh cụt, chỉ xếp sai 29 con, với $\operatorname{ARI} = 0.7928$. Với $k = 2$, chỉ số là 0.6551, vì các con Adelie và Chinstrap chung một cụm. Với hoa diên vĩ, các phép cắt ở ba cụm có chỉ số 0.5638 với liên kết đơn và 0.6423 với liên kết đầy đủ. Liên kết trung bình có 0.7592, liên kết Ward 0.7312 và k-means 0.7302. Phép kiểm thử `TestPenguins` kiểm tra các số về chim cánh cụt trong mục này và trong @sec:kmc-opening.

Chỉ số đo sự đồng ý với một tập lớp. Một phép phân cụm có chỉ số thấp vẫn có thể tìm ra một cấu trúc thật mà các lớp không ghi lại, chẳng hạn giới tính của chim.

::: check chk:kmc-validity
1. Một điểm có khoảng cách trung bình 2 tới các điểm khác của cụm của nó và 3 tới cụm khác gần nhất. Hãy tìm silhouette của nó.
2. Hai phân hoạch của bốn điểm là $\{1, 2\}, \{3, 4\}$ và $\{1, 3\}, \{2, 4\}$. Hãy tìm $I$, $R$, $K$, $E$ và chỉ số Rand hiệu chỉnh.
3. Vì sao thống kê khoảng cách rút các tập tham chiếu, thay vì so sánh $W_k$ với một công thức cố định?
:::
