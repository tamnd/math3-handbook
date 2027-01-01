---
title: Ghi chú
source: content/C23-mathematical-biology/04-sir-model/notes.md
source_hash: "7d4ae824"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1760 Daniel Bernoulli trình bày trước Viện Hàn lâm Paris một bản luận văn về những ca chết vì bệnh đậu mùa và về lợi ích của việc chủng đậu [@bacaer2008, Chapter 5, page 25]. Vì các sự chậm trễ, bản này chỉ được in vào năm 1766 [@bacaer2008, Chapter 6, page 38]. Năm 1911 Ross viết mô hình bệnh sốt rét có muỗi của ông, và ông tìm ra ngưỡng của @ex:sirm-ross [@bacaer2008, Chapter 14, pages 85 to 88].

Năm 1927 Kermack và McKendrick công bố mô hình của @sec:sirm-kermack-mckendrick, với các tốc độ phụ thuộc vào tuổi lây nhiễm [@kermack1927; @bacaer2008, Chapter 18, pages 117 to 119]. Họ kết luận rằng một dịch bệnh lan tới nhiều hơn một phần không đáng kể của quần thể chỉ khi $R_0 > 1$, theo ký hiệu của chúng ta [@bacaer2008, Chapter 18, page 118]. Miller rút ra hệ thức quy mô cuối cùng cho một lớp rộng các mô hình từ xác suất truyền bệnh, không cần biết thời điểm truyền bệnh [@miller2012].

Năm 1990 Diekmann, Heesterbeek và Metz định nghĩa $R_0$ cho một quần thể không thuần nhất là trị riêng trội của một toán tử tuyến tính dương, toán tử thế hệ kế tiếp [@diekmannheesterbeekmetz1990]. Năm 2002 van den Driessche và Watmough đưa ra dạng $\rho(F V^{-1})$ của @sec:sirm-next-generation cho các mô hình có ngăn [@vandendriessche2002]. Wallinga và Lipsitch liên hệ tốc độ tăng trưởng với $R_0$ qua khoảng thế hệ [@wallingalipsitch2007]. Hethcote khảo sát các mô hình cổ điển và các ngưỡng của chúng, trong đó có các mô hình có sự sinh của @sec:sirm-endemic [@hethcote2000].

Năm 2020 Britton, Ball và Trapman chỉ ra bằng một mô hình với các nhóm tuổi và các nhóm mức hoạt động rằng miễn dịch mà một dịch bệnh để lại có thể làm dừng sự tăng trưởng ở dưới $1 - 1/R_0$ [@brittonballtrapman2020]. Gomes và các cộng sự khớp các mô hình có độ dễ nhiễm hoặc mức phơi nhiễm không đều với các chuỗi số ca tử vong ở Anh và Scotland. Họ nhắc lại một lời cảnh báo của McKendrick năm 1939 về giả thiết độ dễ nhiễm như nhau, và công trình của Gart năm 1968 về độ dễ nhiễm không đều [@gomes2022].

## Mô hình bỏ qua điều gì

Mọi mô hình của chương này đều tất định. Chúng mô tả một quần thể lớn, và chúng không nói gì về vài ca đầu tiên, nơi sự ngẫu nhiên quyết định một dịch bệnh có bắt đầu hay không. Mỗi người của một nhóm gặp mỗi người khác với cùng một xác suất. Các tốc độ không thay đổi theo mùa hay theo hành vi của người ta trong một dịch bệnh. Miễn dịch kéo dài mãi mãi, và bệnh không thay đổi. Các số của @ex:sirm-measles và của @ex:sirm-ross kiểm tra cỡ của các kết quả; chúng không phải là các ước lượng cho một bệnh thật.

## Đi tiếp đến đâu

Chương 5 để sự ngẫu nhiên quyết định từng ca lây nhiễm. Khi một người đang nhiễm đến một thị trấn lớn, một dịch bệnh SIR với $R_0 = 2$ khi đó kết thúc sau vài ca với xác suất khoảng $1/2$, và trong trường hợp còn lại nó kết thúc gần quy mô cuối cùng của @prop:sirm-final-equation. Chương 6 đặt sự lây nhiễm trên một mạng, nơi số tiếp xúc thay đổi từ người này sang người khác, như với mức hoạt động của @exr:sirm-activity. Trong P4, Mục 8.6 bàn về các quá trình phân nhánh với nhiều loại, và Mục 8.7 bàn về $R_0$ và dịch bệnh của Reed và Frost, tức là mặt ngẫu nhiên của chương này.

## Đọc thêm

Theo tiêu đề, cuốn sách của Diekmann, Heesterbeek và Britton [@diekmannheesterbeekbritton2013] bàn về các công cụ toán học cho động lực học của các bệnh truyền nhiễm; chúng tôi chưa mở cuốn sách này. Bài khảo sát của Hethcote [@hethcote2000] bao quát các mô hình cổ điển cùng các ngưỡng của chúng. Bacaër [@bacaer2008] kể lịch sử của Bernoulli, Ross, và Kermack và McKendrick trong các chương ngắn, bằng tiếng Pháp.

## Lean

@exr:sirm-lean chứng minh rằng phương trình quy mô cuối cùng có nhiều nhất một nghiệm dương, trong Mathlib [@mathlib2026]. Chứng minh dùng `strictConvexOn_exp`, tính lồi ngặt của hàm mũ. Sự tồn tại của nghiệm suy ra từ `intermediate_value_Icc`, và bất đẳng thức Jensen của @thm:sirm-heterogeneity là `ConvexOn.map_integral_le`. Chúng tôi không biết phát biểu nào của phương trình quy mô cuối cùng và không biết mô hình dịch bệnh nào trong Mathlib.
