---
title: Ghi chú
source: content/N1-calculus/08-mean-value/notes.md
source_hash: "321d8819"
translator: agent
reviewed_by: ""
---

## Lịch sử

Pierre de Fermat tìm giá trị lớn nhất và giá trị nhỏ nhất bằng một phương pháp so sánh $f(x)$ với $f(x + e)$, chia hiệu cho $e$ rồi đặt $e = 0$. Ông thực hiện công trình này ở Bordeaux vào cuối những năm 1620, trước phép tính vi tích phân của Newton và Leibniz. Descartes công kích phương pháp này, cho đến khi người ta chỉ ra rằng Fermat đúng [@oconnor2002f]. Vì lý do đó mà @thm:fermat-extremum mang tên ông.

Michel Rolle phát biểu định lý của mình năm 1691 cho đa thức, trong một công trình về nghiệm của phương trình. Ông không dùng đạo hàm theo nghĩa hiện đại, và ông là một người phê phán phép tính vi tích phân. Tên gọi “định lý Rolle” mãi đến năm 1846 mới xuất hiện, do Giusto Bellavitis đặt [@oconnor2008r]. Lagrange phát biểu định lý giá trị trung bình năm 1797, với mục đích là số hạng sai số của các đa thức Taylor ở Chương 9. Cauchy chứng minh định lý trong các bài giảng năm 1823 của ông, và về sau đưa ra dạng của @thm:cauchy-mean-value. Hairer và Wanner [@hairer2008] đi theo các bước này, với các lập luận gốc.

Cuốn giáo trình đầu tiên về phép tính vi tích phân, cuốn *Analyse des infiniment petits* của Hầu tước de L'Hôpital, ra đời năm 1696. Sách có quy tắc cho thương dạng $0/0$, nhưng quy tắc này và phần lớn cuốn sách đến từ các bài học mà Johann Bernoulli dạy L'Hôpital để lấy thù lao [@oconnor2008h]. Năm 1875, Gaston Darboux chứng minh rằng một đạo hàm nhận mọi giá trị nằm giữa hai giá trị của nó, kể cả khi nó không liên tục [@darboux1875]. Johan Jensen nghiên cứu hàm lồi năm 1906 và rút ra nhiều bất đẳng thức giữa các giá trị trung bình từ bất đẳng thức nay mang tên ông [@jensen1906]. Edmund Landau chứng minh bất đẳng thức của @exr:mvt-landau năm 1913, và chỉ ra rằng hằng số trong đó là tốt nhất [@landau1913].

## Đi tiếp từ đây

Chương 9 mở rộng định lý giá trị trung bình thành định lý Taylor, định lý chặn sai số của một xấp xỉ đa thức bằng một đạo hàm cấp cao, và đưa ra dấu hiệu đạo hàm cấp hai cho cực trị địa phương. Chương 11 dùng @cor:mvt-same-derivative để chứng minh rằng hai nguyên hàm của một hàm sai khác nhau một hằng số, và đây là một bước hướng tới định lý cơ bản của giải tích. Chương 13 dùng chặn của @prop:mvt-lipschitz để chứng minh rằng phép lặp và phương pháp Newton hội tụ, như trong @exr:mvt-contraction. Chương 16 dùng @exr:mvt-exp-unique để đặc trưng hàm mũ, và dùng @thm:lhopital cho các giới hạn với $\exp$, $\ln$, $\sin$ và $\cos$. Với hàm nhiều biến, định lý giá trị trung bình đúng dọc theo mỗi đoạn thẳng, và hàm lồi trở thành đối tượng của tối ưu lồi.

## Sách khác

Spivak [@spivak2008, Chương 11] trình bày các định lý của chương này, cùng với quy tắc L'Hôpital, tính lồi và việc phác họa đồ thị, và nhiều bài tập. Abbott [@abbott2015, Chương 5] chứng minh các định lý giá trị trung bình, định lý Darboux và quy tắc L'Hôpital cho cả hai dạng $0/0$ và $\infty/\infty$. Rudin [@rudin1976, Chương 5] chứng minh các định lý trong vài trang, với quy tắc L'Hôpital cho giới hạn một phía và chặn của Landau dưới dạng một bài tập.
