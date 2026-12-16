---
title: "Đi tiếp từ đây"
source: content/D3-graph-theory/99-back/04-d3-where-next.md
source_hash: "466ae259"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có thể chứng minh rằng một đồ thị có tính liên thông cao hoặc có một cặp ghép hoàn hảo, và bạn có thể tô màu các đỉnh, các cạnh và các danh sách của nó. Bạn có thể đếm các cây khung của nó bằng một định thức, đọc cấu trúc của nó từ các trị riêng, và quyết định nó có phẳng hay không. Bạn đã chứng minh định lý Kuratowski, và bạn đã thấy một máy tính và một trợ lý chứng minh giải quyết định lý bốn màu như thế nào. Các kỹ năng này mở ra nhiều con đường.

## D4 Phương pháp xác suất

Phép dựng Erdős của @sec:vcol-erdos-girth dùng đồ thị ngẫu nhiên để chứng minh rằng một đồ thị có thể có chu vi vòng lớn và sắc số lớn. D4 biến phương pháp này thành một công cụ: moment bậc nhất và bậc hai, bổ đề địa phương Lovász, sự tập trung và đồ thị ngẫu nhiên. Nó cần P3 cùng với cuốn sách này.

## D7 Tổ hợp cực trị

Định lý Turán và định lý Erdős và Stone ở Chương 8 là các kết quả đầu tiên của lý thuyết đồ thị cực trị. D7 tiếp tục với bổ đề chính quy, các bài toán Zarankiewicz và các bài toán cực trị cho siêu đồ thị, và nó cần D4 trước. Sau D7, D17 Lý thuyết Ramsey và D18 Đồ thị ngẫu nhiên đi xa hơn. D10 Lý thuyết đồ thị cấu trúc đưa các minor của Chương 12 tới định lý minor đồ thị của Robertson và Seymour, và nó cũng cần G5.

## D12 Thuật toán

Cuốn sách đã tìm một cặp ghép lớn nhất bằng các bông hoa và kiểm tra tính phẳng trong thời gian đa thức, nhưng không tìm ra phương pháp nhanh nào để tô màu một đồ thị bằng ba màu. D12 giải thích vì sao: nó đưa ra các phương pháp chung của thuật toán, các cấu trúc dữ liệu, luồng trong mạng, và lý thuyết NP-đầy đủ, trong đó bài toán tô 3 màu là một bài toán khó.

## D13 Tập sắp thứ tự, dàn và matroid

Các rừng của một đồ thị, và các tập cạnh không có chu trình, là ví dụ đầu tiên về một matroid. D13 nghiên cứu matroid, thuật toán tham lam và định lý Rado và Edmonds, và các tập sắp thứ tự và dàn của D2 sâu hơn.

## C7 Tối ưu tổ hợp

Các định lý Kőnig, Menger và Tutte là các phát biểu trá hình của tính đối ngẫu trong quy hoạch tuyến tính. C7 làm điều này chính xác với các đa diện, tính unimodular hoàn toàn và đa diện cặp ghép của Edmonds. Nó cũng cần C4 và D12.

## Về sau

Các phương pháp phổ của Chương 10 và Chương 11 tiếp tục trong D22 Lý thuyết đồ thị phổ và đồ thị giãn nở. Bước đi ngẫu nhiên trên đồ thị dẫn tới P14 Thời gian trộn. Các mặt của @sec:kur-heawood là chủ đề của G5 Tô pô đại số.
