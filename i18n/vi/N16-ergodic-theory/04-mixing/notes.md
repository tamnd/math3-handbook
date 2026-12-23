---
title: "Ghi chú và lịch sử"
source: content/N16-ergodic-theory/04-mixing/notes.md
source_hash: "8893cf12"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1932, Koopman và von Neumann nghiên cứu các hệ mà mọi hàm riêng đều là hằng số. Họ thấy rằng khi đó các tương quan hội tụ bên ngoài một tập thưa các thời điểm [@koopmanvonneumann1932]. Năm 1943, Halmos xét các tự đẳng cấu của các nhóm compact, một lớp chứa các ánh xạ khả nghịch của xuyến [@halmos1943]. Năm 1944 ông chứng minh rằng một ánh xạ điển hình là trộn yếu [@halmos1944]. Tiêu đề bài báo của ông viết “trộn”, nhưng ông muốn nói trộn yếu. Năm 1948, Rokhlin chứng minh rằng một ánh xạ điển hình không trộn [@rokhlin1948]. Vậy những ánh xạ trộn yếu mà không trộn phải tồn tại từ lâu trước khi Chacon xây dựng một số ánh xạ như thế từ các chồng khoảng vào năm 1969 [@chacon1969].

@prop:wmx-renyi nằm trong bài báo năm 1958 của Rényi về các dãy tập trộn [@renyi1958]. Ý tưởng của @lem:wmx-van-der-corput đến từ công trình của van der Corput về các số modulo $1$ [@vandercorput1931]. Furstenberg dùng các trung bình dọc theo nhiều lũy thừa trong chứng minh định lý Szemerédi của ông năm 1977 [@furstenberg1977].

Năm 1970, Sinai chứng minh rằng các bàn bi-a có vật cản là ergodic [@sinai1970], và Bunimovich chứng minh điều đó cho sân vận động trong một bài báo năm 1979 [@bunimovich1979].

## Đi tiếp đến đâu

Dạng tôpô của tính trộn nằm ở Mục 8.4 của N10, và các toán tử compact nằm trong các Chương 9 và 10 của N7. Chương 7 nghiên cứu các hệ ở đầu bên kia, nơi các hàm riêng sinh ra $L^2$. Chương 8 tính entropy của các ví dụ. Chương 11 nối hai đầu lại trong chứng minh định lý Szemerédi và dùng @thm:wmx-multiple.

## Sách khác

Einsiedler và Ward trình bày tính trộn và tính trộn yếu trong Chương 2, và định lý Szemerédi trong Chương 7 [@einsiedler2011]. Walters trình bày các dạng của tính trộn yếu trong Chương 1 [@walters1982]. Petersen có các kiến thức cơ bản trong Chương 2 và nói thêm về tính hồi quy trong Chương 4 [@petersen1983]. Các trung bình dọc theo nhiều lũy thừa nằm trong Chương 4 của cuốn sách của Furstenberg [@furstenberg1981].

Mathlib có các ánh xạ ergodic $x \mapsto nx$ của đường tròn dưới tên `AddCircle.ergodic_nsmul`, tức là @thm:wmx-toral trong trường hợp số chiều $1$ với các số nguyên $n > 1$ [@mathlib2026].
