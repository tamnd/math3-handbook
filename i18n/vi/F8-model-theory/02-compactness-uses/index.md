---
title: "Tính compact và các ứng dụng đầu tiên"
source: content/F8-model-theory/02-compactness-uses/index.md
source_hash: "e909ad7a"
translator: agent
reviewed_by: ""
---

Một bản đồ có vô hạn nước, và ta muốn tô nó bằng bốn màu sao cho hai nước láng giềng luôn có màu khác nhau. Ta thay mỗi nước bằng một điểm và nối các nước láng giềng bằng một đường. Kết quả là một đồ thị vô hạn, và @fig:cpct-opening cho thấy một phần của nó. Mỗi mảnh hữu hạn của đồ thị đều tô màu được, và ba mảnh cùng với các cách tô màu của chúng nằm ở bên phải.

::: figure fig:cpct-opening {fig=f8-cpct-opening width=0.95}
Bên trái: một phần của một đồ thị vô hạn trên mặt phẳng, với ba mảnh hữu hạn. Bên phải: ba mảnh ấy, mỗi mảnh với một cách tô màu. Các số là các màu. Điểm $v$ thuộc cả hai mảnh đầu tiên, và nó có màu 1 trong cách tô này, màu 3 trong cách tô kia. Hình vẽ bỏ qua phần còn lại của đồ thị và mọi cách tô màu khác của các mảnh.
:::

Các cách tô màu này không khớp với nhau. Tại điểm $v$, mảnh thứ nhất cho màu 1, còn mảnh thứ hai cho màu 3. Một mảnh lớn hơn có những cách tô màu riêng của nó, và không cách nào trong số đó nhất thiết phải nối tiếp các cách tô mà ta đã có. Vì thế, lấy hợp của những gì ta biết về các mảnh là chưa đủ. Liệu có còn một cách tô màu chung cho cả đồ thị không?

Câu trả lời là “có”, và đồ thị không cần có một quy luật nào. Ta viết các điều kiện của một cách tô màu thành các câu bậc nhất, mỗi điều kiện là một câu ngắn. Một tập hữu hạn các câu này nói về một mảnh hữu hạn, nên nó có một mô hình. Theo định lý compact, tất cả các câu ấy cùng nhau có một mô hình, và ta đọc ra cách tô màu từ mô hình đó.

Chương này dùng lập luận ấy trong mọi mục. Ba mục đầu tìm các đối tượng: một cách tô màu, một thứ tự tuyến tính, một thứ tự trên một nhóm. Mục 2.4 và 2.5 hỏi dạng của các tiên đề của một lý thuyết thể hiện thế nào ở lớp các mô hình của lý thuyết ấy. Mục 2.6 và 2.7 ghép hai lý thuyết với nhau, và chỉ ra rằng một định nghĩa ẩn có thể được viết thành định nghĩa tường minh. Mục 2.8 và 2.9 tìm trật tự trong các tập vô hạn và trong các dãy vô hạn. Chương 11 dựng các mô hình từ các dãy của mục cuối cùng.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh một khẳng định về một đối tượng vô hạn từ chính khẳng định ấy về các phần hữu hạn của đối tượng;
- nhận ra khi nào một chứng minh như vậy không dùng được, và nói rõ những gì nó không cho ta;
- quyết định trong các ví dụ xem một nhóm có một thứ tự mà phép nhân giữ nguyên hay không;
- quyết định xem một lý thuyết có các tiên đề phổ dụng, hoặc có các tiên đề dạng “với mọi, tồn tại”, hay không;
- hợp nhất hai mở rộng sơ cấp của một cấu trúc, và tìm một mô hình chung của hai lý thuyết;
- tìm một câu nội suy trong một ví dụ, và chỉ ra rằng một vị từ không có định nghĩa;
- chứng minh định lý Ramsey, và suy ra dạng hữu hạn của định lý bằng tính compact;
- tìm một dãy không phân biệt được có kiểu thứ tự cho trước bất kỳ trong một mở rộng sơ cấp.

## Kiến thức cần có

Từ F2, bạn cần [[compactness-theorem|định lý compact]] (@thm:lsk-compactness) và dạng của nó cho các hệ quả logic (@cor:lsk-compactness-consequence). Từ Chương 1, bạn cần các hằng mới (@lem:mstr-new-constants), sơ đồ (@prop:mstr-diagram), việc mở rộng các ánh xạ sơ cấp bộ phận (@thm:mstr-extend-map) và hợp của các xích sơ cấp (@thm:mstr-elementary-chain). Mục 2.3 dùng cấu trúc của các nhóm abel hữu hạn sinh (@cor:fab-torsion-free) và các phép trình bày nhóm (@def:pres-presentation). Mục 2.4 dùng [[field-of-fractions|trường các thương]] (@def:idom-field-of-fractions). Mục 2.8 bắt đầu từ định lý Ramsey cho các cặp ở F3 (@thm:club-ramsey).
