---
title: "Ghi chú"
source: content/C21-game-theory/03-nash-fixed-points/notes.md
source_hash: "8b6e0de9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Định lý điểm bất động mang tên Brouwer, người có bài báo năm 1911 với tên "Über Abbildung von Mannigfaltigkeiten" [@brouwer1911]. Với bổ đề, Kuhn dẫn bài báo năm 1928 của Sperner về tính bất biến của số chiều và của miền [@sperner1928a; @kuhn1968]. Knaster, Kuratowski và Mazurkiewicz đưa ra một chứng minh của định lý điểm bất động cho các đơn hình năm 1929, như tên bài báo của họ nói [@knaster1929]. Chúng tôi không mở ba bài báo này. Định lý Kakutani cho các ánh xạ đa trị xuất hiện năm 1941 với tên "A generalization of Brouwer's fixed point theorem" [@kakutani1941a]. Chúng tôi không mở được bài báo đó. Chứng minh của @thm:nfix-kakutani bằng xấp xỉ liên tục ở đây là cách viết riêng của chúng tôi cho một phương pháp đã biết. Bài báo của Cellina có tên "Approximation of set valued functions and fixed point theorems" [@cellina1969].

Ghi chú năm 1950 của Nash, do Lefschetz giới thiệu, chứng minh bằng định lý Kakutani rằng mọi trò chơi hữu hạn có một điểm cân bằng trong các chiến lược hỗn hợp, và Nash cảm ơn Gale đã gợi ý dùng định lý này [@nash1950]. Chúng tôi chỉ biết bài báo "Non-cooperative games" năm 1951 của ông [@nash1951] qua dữ liệu thư mục, nên chúng tôi không nói bài báo đó đưa ra chứng minh nào. Ánh xạ Nash của @def:nfix-nash-map và chứng minh của @thm:nfix-nash bằng định lý Brouwer được viết ở đây theo cách riêng của chúng tôi.

Năm 1952, ba bài báo đã mở rộng định lý. Debreu chứng minh sự tồn tại của một cân bằng của một hệ thống xã hội, trong đó các hành động mà mỗi tác nhân có thể chọn phụ thuộc vào các hành động của những tác nhân khác. Kết quả của ông chứa định lý Nash và trường hợp tổng bằng không [@debreu1952]. Chứng minh của ông dùng định lý điểm bất động của Eilenberg và Montgomery, và một nhận xét trong đó chứng minh tính liên tục của giá trị tốt nhất bằng dãy, như trong @prop:nfix-maximum. Ghi chú lịch sử của bài báo nói rằng Kakutani đã phát biểu lại một bổ đề của von Neumann trong kinh tế học dưới dạng tiện hơn là định lý điểm bất động của ông. Fan chứng minh một định lý điểm bất động kiểu Kakutani trong các không gian lồi địa phương và áp dụng nó cho các định lý minimax [@fan1952]. Bài báo của Glicksberg có tên "A further generalization of the Kakutani fixed point theorem, with application to Nash equilibrium points" [@glicksberg1952]. Chúng tôi không mở được bài báo này, và chúng tôi không nói nó chứng minh dạng nào của @prop:nfix-glicksberg. @thm:nfix-concave-games gần với định lý của Debreu, và chứng minh của chúng tôi là chứng minh ngắn bằng @thm:nfix-kakutani.

Kuhn gọi một bài báo của Scarf là có tính mở đường: nó đưa ra một thuật toán tính các điểm bất động xấp xỉ của các ánh xạ liên tục từ một đơn hình vào chính nó [@kuhn1968]. Chúng tôi chỉ biết bài báo năm 1967 của Scarf [@scarf1967] qua dữ liệu thư mục. Năm 1968, Kuhn nối thuật toán với bổ đề Sperner. Ghi chú của ông lập đồ thị của các đơn hình và các cửa, và chứng minh phép đếm chẵn lẻ của @thm:nfix-sperner trên các giả đa tạp. Ghi chú dùng phép chia nhỏ theo một đỉnh và một hoán vị, mà ta gọi là các ô Kuhn, và nó thêm một lớp đỉnh có các nhãn cố định để có một điểm xuất phát duy nhất. Các nhãn của Kuhn trên lớp này dùng tọa độ lớn nhất; các nhãn của ta ở @sec:nfix-complexity dùng chỉ số lớn nhất trong giá, điều này hợp với các tọa độ của ta. Tên bài báo của Hirsch, Papadimitriou và Vavasis báo trước các cận dưới mũ [@hirschpapadimitriouvavasis1989], và các cận của @prop:nfix-hpv lấy từ bản tóm tắt của Chen và Teng [@chenteng2007]. Chúng tôi không mở bài báo của Gale về trò chơi Hex [@gale1979], nên các chứng minh của chúng tôi ở @exr:nfix-hex-no-draw và @exr:nfix-hex-brouwer là của riêng chúng tôi.

## Đi tiếp từ đây

Chương 4 tính các cân bằng của các trò chơi hai ma trận bằng thuật toán của Lemke và Howson, thuật toán này đi theo một đường đi cùng loại với phép đi qua các cửa, và chương đó mô tả lớp PPAD của những phép tìm kiếm như vậy. Chương 12 áp dụng @thm:nfix-kakutani cho một nền kinh tế trao đổi và chứng minh định lý của Arrow và Debreu. Các tập tôpô G4, G5 và G27 xét định lý Brouwer, đơn hình, bổ đề Sperner và bổ đề KKM. Tập D11 nghiên cứu trò chơi Hex như một trò chơi tổ hợp.

## Sách khác

Với chương này, chúng tôi đã mở các bài báo và không mở cuốn sách nào. Các ghi chú của Kuhn [@kuhn1968], Debreu [@debreu1952] và Fan [@fan1952] ngắn, và cả ba đều đọc được miễn phí.
