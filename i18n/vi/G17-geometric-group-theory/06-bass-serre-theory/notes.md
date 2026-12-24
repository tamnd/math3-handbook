---
title: "Ghi chú"
source: content/G17-geometric-group-theory/06-bass-serre-theory/notes.md
source_hash: "365f9554"
translator: agent
reviewed_by: ""
---

## Lịch sử

Schreier chứng minh rằng các nhóm con của các nhóm tự do là tự do [@schreier1927], và Kurosh tìm ra các nhóm con của các tích tự do [@kurosh1934]. Higman, Neumann và Neumann đưa ra các mở rộng mang các chữ cái đầu của tên họ, để nhúng các nhóm vào những nhóm có một tính chất cho trước [@higmanneumann1949]. Bổ đề Britton bắt nguồn từ công trình của ông về bài toán từ [@britton1963]. Stallings chứng minh định lý của ông về các đầu trước hết cho các nhóm không xoắn [@stallings1968] và sau đó cho trường hợp tổng quát [@stallings1971].

Serre giảng một khóa học về cây và các tích hỗn hợp tại Collège de France trong năm học 1968/69, và cuốn sách *Trees* hình thành từ khóa học đó [@serre1980]. Các Mục 6.4 và 6.5 xét trường hợp tổng quát. Trong lời giới thiệu của bản tiếng Pháp năm 1977, Serre viết rằng các định nghĩa và định lý của trường hợp này ở dạng cuối cùng, cùng các chứng minh, là của Bass. Cuốn sách cũng nghiên cứu tính chất FA. Một bài báo sau này của Bass trình bày lý thuyết với các phủ của đồ thị các nhóm [@bass1993].

## Đi tiếp từ đây

Chương 7 nghiên cứu các nhóm amenable, và các nhóm này không chứa nhóm tự do nào có hạng $2$. Chương 8 có một tính chất cho các biểu diễn unita kéo theo tính chất FA. G25 xét các tòa nhà, trong đó các cây là trường hợp số chiều $1$. N5 có tác động của $SL(2, \mathbb{Z})$ lên nửa mặt phẳng trên, và cây của Mục 6.6 nằm trong đó. G18 cắt các đa tạp $3$ chiều dọc theo các mặt và được các phép tách của các nhóm của chúng.

## Sách khác

Cuốn sách của Serre trình bày phần lớn chương này. Bridson và Haefliger xét các tích hỗn hợp và các cây trong [@bridsonhaefliger1999, Chapters II.12 and III.Γ], còn Druţu và Kapovich chứng minh định lý Stallings trong [@drutukapovich2018, Chapters 20 and 21].

Mathlib có các dạng chuẩn tắc cho các tích hỗn hợp với tên `Monoid.PushoutI.NormalWord` và cho các mở rộng HNN với tên `HNNExtension.NormalWord` [@mathlib2026]. Bổ đề Britton là `HNNExtension.ReducedWord.toList_eq_nil_of_mem_of_range`. Ta không tìm thấy tác động nào của các nhóm lên cây ở đó.
