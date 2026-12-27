---
title: "Mười lăm giá trị p"
source: content/P7-mathematical-statistics/09-multiple-testing/01-mltp-opening.md
source_hash: "42e4defd"
translator: agent
reviewed_by: ""
---

Một thử nghiệm với $421$ bệnh nhân sau cơn nhồi máu cơ tim so sánh một cách dùng thuốc rt-PA mới với một phương pháp điều trị tiêu chuẩn là APSAC. Một phần của phân tích gồm mười lăm phép so sánh về các biến cố y khoa xảy ra sau khi bắt đầu điều trị. Mười lăm giá trị p, xếp theo thứ tự tăng dần, là [@benjaminihochberg1995]
$$ \begin{aligned} &0.0001, \ 0.0004, \ 0.0019, \ 0.0095, \ 0.0201, \\ &0.0278, \ 0.0298, \ 0.0344, \ 0.0459, \ 0.3240, \\ &0.4262, \ 0.5719, \ 0.6528, \ 0.7590, \ 1.0000 . \end{aligned} $$ {#eq:mltp-fifteen}
Chín giá trị trong số đó nhỏ hơn $0.05$. Giá trị $0.0095$ thuộc về biến cố nghiêm trọng nhất, đó là bệnh nhân tử vong. Bản báo cáo được phép công bố những khác biệt nào trong chín khác biệt này?

## Nhiều kiểm định gây ra nhiều sai lầm

Hai mươi kiểm định độc lập của các giả thuyết đúng, mỗi kiểm định sai với xác suất $0.05$, cho ít nhất một kết quả sai với xác suất $1 - 0.95^{20} = 0.6415$. Hiệu chỉnh Bonferroni bảo vệ ta khỏi điều này: hãy so sánh mỗi giá trị p với $\frac{0.05}{15} = 0.0033$. Khi đó xác suất có dù chỉ một kết quả sai cũng không vượt quá $0.05$. Trong mười lăm kết quả chỉ còn lại ba kết quả đầu tiên, và khác biệt về tỉ lệ tử vong không nằm trong số đó.

::: example ex:mltp-ten-thousand (Mười nghìn kiểm định)
Một nghiên cứu có $10000$ kiểm định một phía ở mức $0.05$. Giả sử $9500$ giả thuyết là đúng. Trong $500$ trường hợp còn lại, giả sử thống kê có phân phối $N(3, 1)$ thay vì $N(0, 1)$. Ngưỡng là $z_{0.05} = 1.645$, và một kiểm định tìm ra một hiệu ứng với xác suất $1 - \Phi(1.645 - 3) = 0.912$. Vậy trung bình có $475$ kết quả sai và $456$ kết quả đúng: hơn một nửa là sai. Quy tắc Bonferroni dùng ngưỡng $4.417$. Quy tắc này gần như không cho kết quả sai nào, nhưng trung bình nó chỉ tìm ra $39$ trong $500$ hiệu ứng.
:::

## Hai loại sai lầm

Nếu chỉ một kết quả sai cũng gây hại lớn thì xác suất của nó phải nhỏ. Nhưng nếu một nghiên cứu thứ hai sẽ kiểm tra lại mọi kết quả thì ta chấp nhận được một vài kết quả sai trong nhiều kết quả đúng. Khi đó ta muốn *tỉ phần* các kết quả sai nhỏ.

Năm 1995, Yoav Benjamini và Yosef Hochberg đề xuất kiểm soát kỳ vọng của tỉ phần này [@benjaminihochberg1995]. Quy tắc của họ so sánh giá trị nhỏ thứ $k$ trong $m$ giá trị p với $0.05 k / m$. Với thử nghiệm trên, quy tắc này giữ lại bốn kết quả, và kết quả thứ tư là khác biệt về tỉ lệ tử vong (@fig:mltp-fifteen). Khi nào một quy tắc như vậy là hợp lệ, và nó không bảo đảm điều gì?

::: check chk:mltp-opening
1. Cần bao nhiêu kiểm định độc lập của các giả thuyết đúng, mỗi kiểm định sai với xác suất $0.05$, để xác suất có ít nhất một kết quả sai lớn hơn xác suất không có kết quả sai nào?
2. Trong @ex:mltp-ten-thousand, giả sử mọi giả thuyết đều đúng. Tỉ phần các kết quả sai là bao nhiêu?
3. Quy tắc Bonferroni giữ lại những giá trị p nào khi có $1000$ kiểm định và mức là $0.05$?
:::
