---
title: "Điểm z và bách phân vị"
source: content/S22-statistics/05-z-scores/index.md
source_hash: "e42f4842"
translator: agent
reviewed_by: ""
---

Lan được 70 điểm trong một bài kiểm tra toán và 80 điểm trong một bài kiểm tra tiếng Anh. Kết quả nào tốt hơn? Các con số thô không cho ta biết. Hai bài kiểm tra có thang điểm khác nhau, và cả lớp làm bài này tốt hơn bài kia. @fig:zsc-opening cho thấy điểm của cả lớp, một dãy số liệu mà ta giả định cho chương này.

::: figure fig:zsc-opening {fig=s22-zsc-opening width=0.95}
Điểm giả định của một lớp 20 học sinh trong hai bài kiểm tra. (a) Toán: trung bình là 60 và độ lệch chuẩn là 10. (b) Tiếng Anh: trung bình là 72 và độ lệch chuẩn là 4. Điểm của Lan là chấm có màu trong mỗi bài kiểm tra.
:::

Ở môn toán, Lan cao hơn trung bình 10 điểm, tức là cao hơn một độ lệch chuẩn. Ở môn tiếng Anh, Lan cao hơn trung bình 8 điểm, tức là cao hơn hai độ lệch chuẩn. Đo bằng độ lệch chuẩn, kết quả tiếng Anh tốt hơn. Chỉ hai học sinh trong lớp được từ 80 điểm tiếng Anh trở lên, nhưng bốn học sinh được từ 70 điểm toán trở lên. Chương này biến mỗi giá trị thành một số đếm các độ lệch chuẩn, gọi là điểm z. Cùng với đường cong chuẩn của Chương 4, một điểm z còn cho ta biết bao nhiêu phần trăm của một dãy nằm dưới một giá trị.

::: note {for=teachers}
Mục 1 định nghĩa điểm z và chứng minh rằng các điểm z của một dãy có trung bình 0 và độ lệch chuẩn 1. Mục 2 chứng minh một phép đổi đơn vị tác động thế nào lên điểm z, và so sánh các giá trị từ hai dãy. Mục 3 tìm các phần trăm của một dãy chuẩn bằng $\Phi$. Mục 4 định nghĩa hạng bách phân vị và bách phân vị cho dữ liệu và cho một đường cong chuẩn, và đọc ngược bảng của Chương 4. Mục này gắn các tứ phân vị của đường cong chuẩn với các biểu đồ hộp của S13. Mục 5 dùng các tứ phân vị và biểu đồ bách phân vị chuẩn để đánh giá một dãy có gần chuẩn hay không. Học sinh thường nhầm hạng bách phân vị 80 với điểm số 80%. Mỗi lần như vậy, hãy hỏi: “80 phần trăm của cái gì?”
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tìm điểm z của một giá trị và đổi một điểm z ngược lại thành một giá trị;
2. chứng minh rằng các điểm z của một dãy có trung bình 0 và độ lệch chuẩn 1, và nói một phép đổi đơn vị tác động thế nào lên chúng;
3. so sánh các giá trị từ hai dãy bằng điểm z của chúng, và nói khi nào phép so sánh này công bằng;
4. tìm phần trăm của một dãy chuẩn nằm dưới, trên hoặc giữa các giá trị cho trước;
5. tìm hạng bách phân vị và bách phân vị của dữ liệu và của một đường cong chuẩn, và dùng các tứ phân vị $\mu \pm 0.674\sigma$;
6. đánh giá một dãy có gần chuẩn hay không bằng các tứ phân vị của nó và bằng một biểu đồ bách phân vị chuẩn.

## Bạn cần gì

Từ Chương 3 bạn cần trung bình $\bar{x}$ và độ lệch chuẩn $\sigma$ của một dãy, với số chia $n$. Từ Chương 4 bạn cần hàm $\Phi$, bảng của nó và các quy tắc của nó (@def:nor-cdf, @prop:nor-rules), và các diện tích dưới một đường cong chuẩn bất kỳ (@thm:nor-any). Từ S13 bạn cần các [[quartile|tứ phân vị]], [[interquartile-range|khoảng tứ phân vị]] và [[box-plot|biểu đồ hộp]]. Từ S20 bạn cần các quy tắc cho tổng (@prop:sig-constant, @prop:sig-factor, @prop:sig-add).
