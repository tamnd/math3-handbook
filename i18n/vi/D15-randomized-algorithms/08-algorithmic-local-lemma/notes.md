---
title: "Ghi chú"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/notes.md
source_hash: "5a53300f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Theo lời Moser nhắc lại [@moser2009], Beck, rồi Alon, đưa ra các thuật toán nhanh đầu tiên, cho các lân cận khoảng $2^{k/48}$ và $2^{k/8}$ mệnh đề tuyển. Moser đạt tới $2^{k-5}$, tức điều kiện của bổ đề sai khác một thừa số hằng, bằng thủ tục đệ quy Fix. Tại STOC 2009, ông trình bày chứng minh đếm bit, và Fortnow viết lại nó theo ngôn ngữ của độ phức tạp Kolmogorov trong một bài blog ngày 2 tháng 6 năm 2009 [@fortnow2009kolmogorov]. Tao đặt tên cho phương pháp này là nén entropy [@tao2009entropy]. Sau đó Moser và Tardos chứng minh bổ đề tổng quát bằng một thuật toán, với các cây chứng kiến [@mosertardos2010].

Shearer tìm ra điều kiện chính xác cho một đồ thị phụ thuộc cố định vào năm 1985 [@shearer1985]. Kolipaka và Szegedy chỉ ra rằng thuật toán của Moser và Tardos chạy được cho tới điều kiện đó, với cận của @thm:alll-kolipaka-szegedy [@kolipakaszegedy2011]. Guo, Jerrum và Liu tìm ra lấy mẫu loại bỏ từng phần và chi phí chính xác của nó trên các thể hiện cực biên [@guojerrumliu2019]. Họ nhận thấy rằng bóc đỉnh hút, do Cohn, Pemantle và Propp đưa ra, và phép bóc chu trình của Wilson [@wilson1996] là các trường hợp riêng.

Nén entropy sớm vượt ra ngoài bổ đề địa phương. Grytczuk, Kozik và Micek dùng nó cho các từ không chứa bình phương [@grytczukkozikmicek2013], và Esperet và Parreau dùng nó cho các cách tô màu cạnh không chu trình [@esperetparreau2013].

## Các phiên bản chúng tôi đã đọc

- Với [@moser2009], chúng tôi đọc phiên bản arXiv 0810.4812, và với [@mosertardos2010], phiên bản arXiv 0903.0544, với thuật toán song song trong Định lý 1.3 của nó.
- Với [@guojerrumliu2019], chúng tôi đọc phiên bản arXiv 1611.01647. Các Định lý 2, 4, 13, 14, 15 và 16 và các Thuật toán 3 và 7 của nó là những kết quả chúng tôi trích dẫn.
- Với [@moitra2019], chúng tôi đọc phiên bản arXiv 1610.04317, với Định lý 1.3 phát biểu không hình thức.
- Với [@grytczukkozikmicek2013], chúng tôi đọc phiên bản arXiv 1103.3809, và với [@esperetparreau2013], phiên bản arXiv 1206.1535.
- Với [@liuetal2026] và [@achlioptas2026], chúng tôi đọc các trang tóm tắt ngày 29 tháng 12 năm 2026.
- Với [@fortnow2009kolmogorov] và [@tao2009entropy], chúng tôi đọc các bài blog.
- Chúng tôi không có được [@shearer1985] và [@kolipakaszegedy2011], cũng như bài báo của Cohn, Pemantle và Propp. Chúng tôi trích dẫn chúng theo những gì [@guojerrumliu2019] nói về chúng. Dạng của bài nói của Moser lấy từ [@fortnow2009kolmogorov].

## Đi tiếp từ đây

Chương sau lấy mẫu bằng các xích Markov, các xích này chỉ tiến tới phân phối đích ở giới hạn. Lấy mẫu loại bỏ từng phần là chính xác, nhưng nó cần cấu trúc của @def:alll-extremal hoặc các tập lấy mẫu lại lớn hơn của Guo, Jerrum và Liu.

## Sách khác

D4 Chương 5 của sổ tay này trình bày bổ đề địa phương và thuật toán của Moser và Tardos với các chứng minh đầy đủ. Với lấy mẫu loại bỏ từng phần, bài báo [@guojerrumliu2019] vẫn là tài liệu chính; các mục sau của bài báo trình bày thêm nhiều ứng dụng, với các tập lấy mẫu lại tổng quát của @exr:alll-hard-core.

Mathlib có `Fintype.card_fun`, định lý đếm các ánh xạ giữa hai kiểu hữu hạn, và cận hợp cho một họ hữu hạn các tập, `MeasureTheory.measure_biUnion_finset_le`; chúng tôi đã kiểm tra cả hai tên ở phiên bản được ghim [@mathlib2026]. Chúng tôi không tìm thấy bổ đề địa phương trong Mathlib. @exr:alll-lean đếm các xâu $n$ bit bằng `Fintype.card_fun`.
