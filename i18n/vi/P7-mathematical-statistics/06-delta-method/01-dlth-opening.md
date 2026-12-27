---
title: "Một bảng và ba kiểm định"
source: content/P7-mathematical-statistics/06-delta-method/01-dlth-opening.md
source_hash: "408c8602"
translator: agent
reviewed_by: ""
---

Một cách điều trị có tác dụng với $12$ trong $20$ bệnh nhân, còn phương án đối chứng có tác dụng với $5$ trong $20$:

| | Thành công | Thất bại |
| --- | --- | --- |
| Điều trị | 12 | 8 |
| Đối chứng | 5 | 15 |

Hai xác suất thành công $p_1$ và $p_2$ có bằng nhau không? Kiểm định chính xác Fisher có giá trị p là $0.054$ (@ex:umpt-table). P2 có thêm hai thống kê: thống kê $X^2$ của Pearson, và hai lần lôgarit của [[likelihood-ratio-test|tỉ số hợp lý]], ký hiệu là $G$. Dưới giả thuyết, ước lượng của xác suất chung là $\frac{17}{40}$, nên các số đếm kỳ vọng là $8.5$ và $11.5$ trong mỗi hàng. Với các số đếm quan sát $O$ và các số đếm kỳ vọng $E$,
$$ \begin{aligned} X^2 &= \sum \frac{(O - E)^2}{E} = 3.5^2 \Big( \frac{2}{8.5} + \frac{2}{11.5} \Big) = 5.013 , \\ G &= 2 \sum O \ln \frac OE = 5.134 . \end{aligned} $$
Kiểm định thứ ba xuất phát từ ước lượng của lôgarit của tỉ số chênh, $\hat\beta = \ln \frac{12 \cdot 15}{8 \cdot 5} = 1.504$. Ước lượng thông thường của phương sai của nó là tổng các nghịch đảo của các số đếm, bằng $0.475$. Từ đó ta có thống kê $W = 1.504^2/0.475 = 4.763$.

Mỗi giá trị được so sánh với cùng một phân phối, $\chi^2_1$. Các giá trị p là $0.025$, $0.023$ và $0.029$. Vì sao các thống kê khác nhau lại có cùng một phân phối giới hạn, và số $1$ từ đâu ra? Phương sai của một hàm của một ước lượng, chẳng hạn của $\hat\beta$, bằng bao nhiêu?

## Một đường cong, ba khoảng cách

Viết $\beta = \ln \frac{p_1 (1 - p_2)}{(1 - p_1) p_2}$ cho lôgarit của tỉ số chênh. Với mỗi $\beta$, lấy giá trị lớn nhất của hàm log hợp lý trên mọi cặp $(p_1, p_2)$ có giá trị $\beta$ này (@fig:dlth-three-tests). Điểm cao nhất của đường cong thu được nằm tại $\hat\beta$, còn giả thuyết là điểm $\beta = 0$. Giữa hai điểm này có ba khoảng cách:

- hiệu của các độ cao, bằng $\frac12 G$;
- khoảng cách ngang $\hat\beta$ tính theo đơn vị là sai số chuẩn của nó, với bình phương là $W$;
- hệ số góc của đường cong tại $0$, tính theo đơn vị là độ lệch chuẩn của nó dưới giả thuyết. Hệ số góc là $12 - 8.5 = 3.5$, phương sai của nó là $2.44375$, và $3.5^2/2.44375 = 5.013$ là thống kê Pearson.

Với một parabol có độ cong đúng, ba câu trả lời sẽ trùng nhau. Gần điểm cao nhất của nó, một đường cong trơn gần như là một parabol, và với một mẫu lớn thì chỉ một đoạn ngắn là quan trọng. Mục 6.6 làm cho ý này chính xác. Số bậc tự do là số điều kiện mà giả thuyết đặt ra, ở đây là một điều kiện $\beta = 0$.

## Những điều ta đã biết

P2 có phương pháp delta cho một biến (@prop:sdist-delta-method). P2 cũng phát biểu ba kết quả mà không có chứng minh đầy đủ: định lý Wilks cho nhiều tham số (@thm:hyt-wilks), số bậc tự do của thống kê Pearson (@prop:hyt-pearson-df) và kiểm định $F$ với mẫu lớn (@prop:nlm-large-sample). Ta sẽ chứng minh cả ba ở chương này.

Một ý tưởng nối các mục với nhau. Một thống kê phức tạp là một trung bình của các số hạng độc lập, hoặc là một hàm trơn của các trung bình như vậy, cộng với một sai số tiến tới $0$ trong giới hạn. Ta tìm các trung bình đó, chặn sai số, rồi áp dụng định lý giới hạn trung tâm.

::: check chk:dlth-opening
1. Tính $G$ cho một bảng có các hàng $(10, 10)$ và $(5, 15)$.
2. Đổi chỗ hai cột của một bảng. Những thống kê nào trong $X^2$, $G$ và $W$ thay đổi?
3. Một ô của một bảng có số đếm $0$. Thống kê nào trong ba thống kê không xác định?
:::
