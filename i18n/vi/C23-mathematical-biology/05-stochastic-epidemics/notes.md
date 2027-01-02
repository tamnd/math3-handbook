---
title: Ghi chú
source: content/C23-mathematical-biology/05-stochastic-epidemics/notes.md
source_hash: "9d7ca48f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1926 McKendrick công bố một mô hình dịch bệnh trong thời gian liên tục có tính đến yếu tố ngẫu nhiên trong mỗi ca lây nhiễm và mỗi ca hồi phục [@bacaer2008, Chapter 18, page 111]. Trong một quần thể gồm $N$ người với $s$ người dễ nhiễm và $i$ người đang nhiễm, một ca lây nhiễm mới xảy ra trong một khoảng thời gian ngắn $dt$ với xác suất $a s i \, dt$, và một ca hồi phục mới với xác suất $b i \, dt$ [@bacaer2008, Chapter 18, page 112]. Đây là xích của @sec:epst-sellke với phân phối mũ. Để tìm quy mô cuối cùng, ông không cần giải các phương trình cho xác suất của các trạng thái. Ông chỉ dùng xác suất của bước nhảy tiếp theo, vốn phụ thuộc vào trạng thái hiện tại [@bacaer2008, Chapter 18, pages 113 and 114]. Với một gia đình gồm $N = 5$ người và $b/a = 2$, ông tìm được các xác suất 0.33, 0.11, 0.09, 0.13 và 0.34 để dịch bệnh lan tới 1 đến 5 người. Các giá trị lớn nhất là giá trị ứng với chỉ ca đầu tiên và giá trị ứng với cả gia đình [@bacaer2008, Chapter 18, page 115]. Theo ký hiệu của ta, đây là $n = 4$, $m = 1$ và $R_0 = 2$. Hệ @eq:epst-final-law cho các giá trị chính xác $1/3$, $8/75$, $9/100$, $269/2025$ và $2731/8100$ của $P_0$ đến $P_4$, và chúng khớp với bảng của ông.

Mô hình thời gian rời rạc, trong đó mỗi người đã nhiễm lây cho mỗi người khác một cách độc lập với xác suất $p$, mang tên của những người đã nghĩ ra nó, Reed và Frost [@brittonpardoux2018, page 7]. @exr:epst-reed-frost tìm thấy mô hình này bên trong dịch bệnh chuẩn với thời gian lây nhiễm hằng số.

Bartlett nghiên cứu bệnh sởi ở các thị trấn nước Anh, và ông đặt câu hỏi về cỡ của một thị trấn mà trong đó bệnh không biến mất. @sec:epst-sis nêu lời và các con số của ông [@bartlett1956, Section 7, pages 97 and 99].

Britton và Pardoux nêu tên Kurtz như một trong những tài liệu tham khảo sớm nhất cho luật số lớn, định lý giới hạn trung tâm và xấp xỉ khuếch tán của các mô hình Markov [@brittonpardoux2018, page 21]. Họ ghi công cách dựng của @sec:epst-sellke cho Sellke, và họ lưu ý rằng nhiều mô hình mới hơn dùng nó [@brittonpardoux2018, page 47]. Chúng tôi chưa mở các bài báo của Kurtz và của Sellke, cũng như các công trình của Whittle, Ball, Martin-Löf và Nåsell về ngưỡng, quy mô cuối cùng và thời gian đến khi sự lây nhiễm biến mất. Vì vậy chương này không nói gì về nội dung của chúng.

## Mô hình bỏ qua điều gì

Mỗi người gặp mỗi người khác với cùng một khả năng. Các thị trấn thật có hộ gia đình, trường học và nơi làm việc, và tiếp xúc bên trong một hộ gia đình thường xuyên hơn nhiều so với tiếp xúc giữa các hộ. Thị trấn của chương này là khép kín: không ai được sinh ra, không ai chết vì nguyên nhân khác và không ai đi lại, trừ trong @sec:epst-sis, nơi một người hồi phục lại trở thành dễ nhiễm. Tốc độ lây nhiễm không thay đổi theo mùa hay theo hành vi của con người. Mọi người có cùng phân phối của thời gian lây nhiễm, và thời gian lây nhiễm không phụ thuộc vào người đã lây bệnh. Thị trấn của @sec:epst-opening là một thị trấn giả định, và các con số của nó dùng để thử độ lớn của các kết quả; chúng không phải là ước lượng cho một bệnh thật.

## Đi tiếp đến đâu

Chương 6 đặt sự lây nhiễm lên một mạng lưới, nơi số tiếp xúc thay đổi từ người này sang người khác. Mục 6.6 chứng minh một luật số lớn trên mạng lưới bằng định lý Kurtz của @sec:epst-kurtz, với các tốc độ phụ thuộc vào $n$. Trong P4, @sec:brp-epidemics xét dịch bệnh của Reed và Frost bằng các quá trình phân nhánh, và @sec:brp-progeny xét tổng số con cháu, điều mà @exr:epst-critical-mean dùng tới.

## Đọc thêm

Bài giảng của Britton và Pardoux [@brittonpardoux2018] được công bố mở trên arXiv. Chúng xét các mô hình Markov cùng với luật số lớn và định lý giới hạn trung tâm của chúng, cách dựng của Sellke cùng với phân phối chính xác và các phân phối giới hạn của quy mô cuối cùng, và cỡ cộng đồng tới hạn. Darling và Norris [@darlingnorris2008] đưa ra các điều kiện để một xích Markov ở gần nghiệm của một phương trình vi phân, với các cận cho xác suất sai lệch. Dịch bệnh ngẫu nhiên cổ điển là một trong ba ví dụ của họ. Bacaër [@bacaer2008] kể lịch sử của McKendrick và của các mô hình dịch bệnh đầu tiên trong những chương ngắn, bằng tiếng Pháp.

## Lean

@exr:epst-lean-choose chứng minh đẳng thức của các hệ số nhị thức mà phân phối chính xác của @sec:epst-exact-law dùng tới. Trong Mathlib, đó là `Nat.choose_mul`, với hai vế theo thứ tự ngược lại [@mathlib2026]. Chúng tôi không biết mô hình dịch bệnh ngẫu nhiên nào trong Mathlib.
