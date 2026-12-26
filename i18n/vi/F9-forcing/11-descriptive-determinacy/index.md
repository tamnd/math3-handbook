---
title: "Bước đầu về lý thuyết tập hợp mô tả và tính xác định"
source: content/F9-forcing/11-descriptive-determinacy/index.md
source_hash: "a05df804"
translator: agent
reviewed_by: ""
---

Hai người chơi lần lượt viết năm bit: trước hết là người chơi I, rồi đến người chơi II, rồi lại đến I, và cứ thế tiếp tục. Người chơi I thắng nếu số các bit bằng $1$ chia hết cho $3$. I có cách chơi nào để chắc chắn thắng không? Và điều gì thay đổi nếu trò chơi không bao giờ kết thúc?

::: figure fig:dsdt-opening {fig=f9-dsdt-opening width=0.98}
Trò chơi với năm bit, với các nước đi tốt của người chơi I. Cạnh đi sang trái viết $0$, và cạnh đi sang phải viết $1$. Các cạnh nét đứt là những nước đi tự do của II. Ở mỗi điểm cuối, số các bit bằng $1$ là $3$, nên I thắng.
:::

Phương pháp của Cohen thay đổi các tập số thực. Nhưng phương pháp này không thay đổi mọi tập theo cùng một cách. Một số tập số thực có một định nghĩa với ít lượng từ, và những tập này có tính chất tốt. Chương này sắp xếp các tập số thực theo độ phức tạp của định nghĩa của chúng. Sau đó ta hỏi các tính chất tốt còn đúng đến đâu. Câu trả lời nối hai mạch của cuốn sách này với nhau: vũ trụ xây dựng được, là trường hợp xấu, và các bản số lớn, là trường hợp tốt. Các trò chơi vô hạn là cầu nối giữa hai mạch đó.

Mục 11.1 chơi trò chơi hữu hạn và đặt câu hỏi cho các trò chơi vô hạn. Mục 11.2 định nghĩa các lớp: các tập Borel, các tập giải tích và các tập xạ ảnh. Mục 11.3 mô tả các tập giải tích bằng các cây, và chứng minh các định lý của Lusin và Suslin cùng định lý về tập hoàn hảo. Mục 11.4 dùng cùng một chứng minh để chỉ ra rằng các tập giải tích đều đo được và có tính chất Baire. Mục 11.5 chỉ ra những phát biểu nào có cùng giá trị chân lý trong mọi mô hình của cuốn sách này. Mục 11.6 tìm một tập số thực đơn giản trong $\mathbf{L}$ mà không đo được. Mục 11.7 định nghĩa các chiến lược, và chứng minh rằng các trò chơi mở là trò chơi xác định. Mục 11.8 dùng các trò chơi để chứng minh các định lý về các tập số thực. Mục 11.9 dùng một bản số đo được để chứng minh rằng các trò chơi giải tích là trò chơi xác định, và vẽ bản đồ của chủ đề này.

## Mục tiêu

Sau chương này bạn có thể:

- tìm vị trí của một tập số thực trong các phân cấp từ định nghĩa của tập đó;
- viết một tập giải tích thành hình chiếu của tập các nhánh của một cây, và dùng cây đó trong các chứng minh;
- chứng minh rằng các tập giải tích đều đo được, có tính chất Baire và có tính chất tập hoàn hảo;
- nói những phát biểu nào không thể thay đổi bằng forcing, và nêu một phát biểu mà forcing thay đổi được;
- tìm trong $\mathbf{L}$ một tập số thực đơn giản mà không đo được;
- giải các trò chơi mở bằng hạng, và tính người thắng của một trò chơi hữu hạn bằng một chương trình;
- giải thích tiên đề xác định cho ta điều gì, và đòi ta trả giá thế nào;
- dùng một bản số đo được để chứng minh rằng các trò chơi giải tích là trò chơi xác định.

## Kiến thức cần có

Từ G1, bạn cần các không gian Ba Lan (@def:cplt-polish) và không gian $\mathcal{N}$ (@def:cplt-baire-sequence-space). Từ N3, bạn cần các tập gầy (@def:baire-meagre) và các tập có độ đo không (@def:leb-measure-zero). Từ F3, bạn cần các quan hệ bị chặn dưới tốt và phép co Mostowski (@thm:tfr-mostowski). Từ cuốn sách này, bạn cần tính tuyệt đối (@prop:absm-well-founded), các tầng $L_\alpha$ (@thm:cstr-recognition) và thứ tự của $\mathbf{L}$ (@prop:gchl-order-absolute). Từ Chương 10, chỉ Mục 11.9 cần một phần: các Mục 10.1 đến 10.3, và trước hết là định lý Rowbottom (@thm:msbl-rowbottom).
