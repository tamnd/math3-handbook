---
title: "Ghi chú"
source: content/F10-topos-theory/02-topologies-sites/notes.md
source_hash: "491b9bc1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Jean Leray đưa ra các bó vào năm 1946, trong các ghi chú về đồng điều của một ánh xạ liên tục [@leray1946]. Trong xêmina của mình năm 1950 và 1951, Henri Cartan định nghĩa một bó trên một không gian bằng các thớ của nó [@cartan1951]. Alexander Grothendieck bắt đầu dùng các tôpô trên các phạm trù vào khoảng năm 1961, cho đối đồng điều étale của các lược đồ. Năm 1964 Jean Giraud công bố một chuyên khảo về phương pháp hạ xuống [@giraud1964]. Xêmina SGA 4 năm 1963 và 1964 trình bày lý thuyết về site, bó trên site và topos Grothendieck, với các sàng, trong tiếng Pháp gọi là *cribles*. Xêmina này được in thành sách năm 1972 [@artingrothendieckverdier1972].

## Đi tiếp từ đây

Chương 3 biến mỗi tiền bó thành một bó và chỉ ra rằng mỗi phạm trù $\mathsf{Sh}(\mathcal{C}, J)$ là một topos Grothendieck. Chương 7 xem các khung như các không gian, và Mục 7.7 trở lại các tập mở chính quy của đường thẳng. Chương 8 mô tả một tôpô bằng một toán tử trên vật các giá trị chân lý. Mục 8.8 chỉ ra rằng tôpô trù mật là tôpô phủ định kép, tức là tôpô của “không không”. Chương 10 dùng site $\mathsf{FinInj}^{\mathrm{op}}$ và phủ của vành không bởi họ rỗng. Các tập G13 và G19 dùng site Zariski và site étale của các lược đồ, và X6 dùng một site các không gian compact.

## Sách khác

[@maclanemoerdijk1992] trình bày các tôpô Grothendieck và các bó trên một site trong một chương riêng, và đó là sách tốt nhất để đọc tiếp. [@johnstone2002] đưa ra lý thuyết tổng quát, với các hệ phủ (coverage), là những thứ đóng vai trò các cơ sở của ta. SGA 4 [@artingrothendieckverdier1972] là nguồn gốc. Sách ấy làm việc với các vũ trụ Grothendieck, để có thể dùng các site không nhỏ. Mathlib có site, bó trên site và tôpô chính tắc trong thư mục `CategoryTheory/Sites` của nó [@mathlib2026].
