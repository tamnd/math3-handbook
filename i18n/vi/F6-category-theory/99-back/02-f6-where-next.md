---
title: Đi tiếp từ đây
source: content/F6-category-theory/99-back/02-f6-where-next.md
source_hash: "2f391f59"
translator: agent
reviewed_by: ""
---

Giờ bạn có thể nhìn thấy một phạm trù, một hàm tử và một phép biến đổi tự nhiên trong đại số, tôpô và thứ tự, và bạn có thể kiểm tra các tiên đề trên một ví dụ nhỏ. Bạn có thể chứng minh rằng một hàm tử là một tương đương, và bạn có thể dùng bổ đề Yoneda để chứng minh rằng một tính chất phổ dụng xác định một vật sai khác một đẳng cấu duy nhất. Bạn có thể tính giới hạn, đối giới hạn và hàm tử liên hợp, và bạn biết các định lý hàm tử liên hợp của Freyd, các định lý cho nhóm tự do và compact hóa Stone-Čech mà không cần một cách dựng. Bạn đã gặp đơn tử và các đại số trên đơn tử, phạm trù abel với bổ đề năm và bổ đề con rắn, phạm trù monoidal và phạm trù đóng Descartes, mở rộng Kan, và các bó trên một không gian tôpô. Bạn có thể đọc các định nghĩa của lý thuyết phạm trù trong Mathlib. Các kỹ năng này mở ra nhiều con đường.

## A10 Đại số đồng điều

Chương 9 đã chứng minh bổ đề năm và bổ đề con rắn trong một phạm trù abel, và đã kiểm tra các hàm tử có khớp trái và khớp phải hay không. A10 đo xem một dãy khớp mất tính khớp đến mức nào khi ta áp dụng một hàm tử. Nó dựng các giải thức xạ ảnh và nội xạ, các hàm tử dẫn xuất Ext và Tor, đối đồng điều của nhóm, các dãy phổ và phạm trù dẫn xuất. Cột mốc của nó là dãy phổ Grothendieck cho hợp thành của các hàm tử dẫn xuất. Nó cần A6 Môđun cùng với cuốn sách này.

## G13 Lược đồ

Chương 12 đã định nghĩa các bó trên một không gian tôpô, các thớ của chúng và phép bó hóa một tiền bó. G13 bắt đầu từ các bó vành. Nó dựng phổ của một vành như một không gian vành địa phương và dán các phổ thành lược đồ. Tính đối ngẫu giữa các vành giao hoán và các lược đồ affine là một tương đương phạm trù theo nghĩa của Chương 3. Tích thớ của các lược đồ là các giới hạn của Chương 5, và hàm tử điểm của một lược đồ là một ứng dụng của bổ đề Yoneda của Chương 4. Nó cần G7 cùng với cuốn sách này.

## F10 Lý thuyết topos

Các tiền bó trên một phạm trù nhỏ và các bó trên một không gian tạo thành các phạm trù đóng Descartes, như Chương 10 đã chỉ ra cho các tiền bó. F10 nghiên cứu các phạm trù bó trên một site, gọi là topos, những phạm trù hành xử như một vũ trụ các tập hợp biến thiên. Mỗi topos có một logic nội tại, và lý thuyết bó trong hình học và phương pháp forcing trong lý thuyết tập hợp hóa ra là cùng một cách dựng. Cột mốc của nó là topos phân loại của một lý thuyết hình học. Nó cần F2 Logic cùng với cuốn sách này.

## F14 Phạm trù monoidal

Chương 10 đã đưa ra các định nghĩa của phạm trù monoidal và định lý nhất quán. F14 phát triển chúng: phạm trù monoidal bện và phạm trù monoidal đối xứng, vật đối ngẫu và phạm trù cứng, và các biểu đồ dây dùng để tính toán với chúng bằng hình vẽ. Cột mốc của nó là phép tái dựng Tannaka: một nhóm hữu hạn được khôi phục từ phạm trù các biểu diễn của nó cùng với hàm tử quên. Nó cần A8 Biểu diễn nhóm hữu hạn cùng với cuốn sách này.

## F15 Lịch sử toán học hiện đại

Phần ghi chú của mỗi chương đã kể lịch sử các ý tưởng của chương, từ Eilenberg và Mac Lane năm 1945, qua Kan, Grothendieck và Freyd, đến các thư viện của Lean. F15 nghiên cứu cách các cấu trúc, các phạm trù và máy tính đi vào trung tâm của toán học trong thế kỷ hai mươi, bằng các phương pháp nghiên cứu lịch sử: tư liệu lưu trữ, thư từ, phỏng vấn và dữ liệu xuất bản. Nó cần F12 Lịch sử toán học và F5 Tính toán được cùng với cuốn sách này.

## Bên cạnh cuốn sách này

A6 Môđun là một cuốn sách khác của năm thứ ba. Tích tensor của các môđun trong cuốn đó là liên hợp trái của Hom, tức là phép liên hợp của mục “Liên kết” trong Chương 6, và các môđun xạ ảnh và nội xạ của nó là các vật xạ ảnh và nội xạ của Chương 9. F7 Lý thuyết kiểu cũng là một cuốn sách của năm thứ ba. Các phạm trù đóng Descartes của Chương 10 là các mô hình của phép tính lambda có kiểu trong cuốn đó, và Chương 13 cho thấy Lean, một hệ thống có logic được F7 giải thích, viết các định nghĩa của cuốn sách này thế nào. Để đọc thêm về lý thuyết phạm trù ở mức của cuốn sách này, phần ghi chú của mỗi chương nêu tên các sách khác, trong đó có sách của Mac Lane, Riehl và Leinster.
