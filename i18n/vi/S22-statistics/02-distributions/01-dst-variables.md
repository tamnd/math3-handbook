---
title: "Các biến và phân phối của chúng"
source: content/S22-statistics/02-distributions/01-dst-variables.md
source_hash: "5109c5df"
translator: agent
reviewed_by: ""
---

Một lớp 25 học sinh điền vào một tờ phiếu ngắn. Mỗi học sinh cho biết cách đi đến trường, số anh chị em ruột, và chiều cao tính bằng xentimét. Mỗi thông tin này là một biến: một tính chất mà ta ghi lại cho mỗi phần tử, và có thể thay đổi từ phần tử này sang phần tử khác. Ở S13 ta đã gặp hai loại dữ liệu. Cách đi đến trường là dữ liệu [[categorical-data|định tính]]: các giá trị của nó là những cái tên, chẳng hạn “xe buýt” hoặc “đi bộ”. Số anh chị em và chiều cao là dữ liệu [[numerical-data|định lượng]]: các giá trị của chúng là số, và làm tính với chúng là có nghĩa.

Biến định lượng cũng có hai loại. Số anh chị em là một số đếm, chỉ nhận giá trị nguyên. Chiều cao là một số đo: nó có thể nhận bất kỳ giá trị nào trong một khoảng, và ta làm tròn nó chỉ vì thước của ta có vạch chia. Sự khác nhau này quyết định cách ta nhóm các giá trị để lập bảng hoặc vẽ hình.

## Phân phối

::: definition def:dst-distribution (Phân phối)
**Phân phối** của một biến trong một dãy số liệu cho biết những giá trị nào xuất hiện và xuất hiện thường xuyên đến mức nào. Với một biến định tính, hoặc một số đếm có ít giá trị, nó được cho bởi tần số tương đối của mỗi giá trị. Với một số đo, nó được cho bởi tần số tương đối của mỗi lớp trong một cách ghép nhóm.
:::

Nhắc lại rằng tần số tương đối của một giá trị là tần số của nó chia cho số phần tử $n$. Tính theo phần trăm, nó bằng 100 lần số này.

::: example ex:dst-geyser-table (Thời gian chờ của mạch nước phun)
299 thời gian chờ của Old Faithful [@azzalini1990] là các số đo, nên ta nhóm chúng thành các lớp 10 phút. Mỗi lớp chứa đầu mút bên trái và không chứa đầu mút bên phải.

| Phút | 40 đến 50 | 50 đến 60 | 60 đến 70 | 70 đến 80 | 80 đến 90 | 90 đến 100 | 100 đến 110 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Tần số | 16 | 60 | 32 | 81 | 90 | 19 | 1 |
| Phần trăm | 5.4 | 20.1 | 10.7 | 27.1 | 30.1 | 6.4 | 0.3 |

Các tần số có tổng là 299. Mỗi phần trăm được làm tròn đến một chữ số thập phân, nên tổng các phần trăm là 100.1 chứ không phải 100.
:::

::: proposition prop:dst-relative-sum (Các tần số tương đối có tổng bằng 1)
Giả sử một dãy $n$ phần tử được chia thành các lớp $1, \ldots, k$ không giao nhau và cùng nhau chứa mọi phần tử, với các tần số $f_1, \ldots, f_k$. Khi đó các tần số tương đối thỏa mãn
$$ \sum_{j=1}^{k} \frac{f_j}{n} = 1 . $$
:::

::: proof
Mỗi phần tử nằm trong đúng một lớp, nên nó được đếm trong đúng một tần số. Vậy $f_1 + \cdots + f_k = n$. Theo quy tắc đưa thừa số chung ra ngoài (@prop:sig-factor), $\sum_j \frac{f_j}{n} = \frac{1}{n} \sum_j f_j = \frac{n}{n} = 1$.
:::

Tính theo phần trăm, tổng là 100. Một bảng có tổng 99.9 hoặc 100.1, như trong ví dụ, không sai. Các số trong bảng đã được làm tròn. Nhưng một bảng có tổng các phần trăm là 130 thì có các lớp giao nhau, hoặc nó đếm một số phần tử hai lần.

::: pitfall pit:dst-overlap (Các lớp không được giao nhau)
Các lớp như “40 đến 50” và “50 đến 60” có chung đầu mút 50. Hãy nói rõ một lần chờ đúng 50 phút thuộc lớp nào, và dùng cùng một quy tắc cho mọi lớp. Nếu không, một số giá trị sẽ bị đếm hai lần, hoặc không được đếm lần nào.
:::

Một biến định tính không có thứ tự các giá trị trên trục số. Ta biểu diễn phân phối của nó bằng một biểu đồ cột, trong đó thứ tự và độ rộng của các cột không mang ý nghĩa gì. Một biến định lượng được biểu diễn bằng một biểu đồ tần số ghép nhóm, có các cột đứng trên một trục số và sát nhau. Mục sau làm cho diện tích của mỗi cột có ý nghĩa.

::: check chk:dst-variables
1. Mỗi biến sau là định tính, một số đếm, hay một số đo: màu của một chiếc ô tô, số bàn thắng trong một trận đấu, khối lượng của một quả táo?
2. Một cuộc khảo sát 40 hộ gia đình thấy 6 hộ không có ô tô, 22 hộ có một ô tô và 12 hộ có từ hai ô tô trở lên. Hãy cho biết các tần số tương đối, và kiểm tra rằng tổng của chúng bằng 1.
3. Một bảng phần trăm có tổng là 112. Hãy nêu một lỗi có thể gây ra điều này.
:::
