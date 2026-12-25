---
title: "Ghi chú"
source: content/G13-schemes/03-schemes-and-gluing/notes.md
source_hash: "8e29e7d2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Weil cần những đa tạp không nằm trong một không gian xạ ảnh cố định nào. Năm 1946, ông ghép các đa tạp trừu tượng từ các mảnh afin, cùng với các quy tắc đổi tọa độ [@weil1946]. Năm 1955, Serre cho các mảnh một bó các hàm, và đối đồng điều trở thành một công cụ cho các đa tạp trên các trường đóng đại số có đặc số bất kỳ [@serre1955]. Cùng năm đó, Chevalley dùng từ *schéma* cho một tập hợp các vành địa phương trong một trường hàm [@chevalley1955b].

Grothendieck lấy mọi vành giao hoán làm các mảnh [@grothendieck1960]. Trong ấn bản đầu tiên của ông, một *préschéma* là cái mà ta gọi là một lược đồ, còn một *schéma* là một lược đồ tách. Về sau, từ ngắn hơn đã thắng. Một lược đồ tựa compact khác rỗng luôn có một điểm đóng. Bằng phép dán, Schwede dựng một lược đồ không có điểm đóng [@schwede2005], và @exr:schm-no-closed-point tìm được một lược đồ như vậy trong phổ của một vành định giá.

## Đi tiếp từ đây

Chương 4 làm việc với các lược đồ trên một cơ sở và dựng các tích. Chương 6 loại trừ đường thẳng có hai gốc. Chương 7 dựng $\mathbb{P}^n_A$ từ một vành phân bậc và chứng tỏ rằng nó là riêng. Chương 9 mô tả các cấu xạ đến $\mathbb{P}^n$ bằng các phân thớ đường, và điều này sửa chữa chỗ mà @thm:schm-local-points không còn đúng trên các vành tổng quát. Chương 12 mô tả một lược đồ bằng các điểm của nó với giá trị trong mọi vành. Các đa tạp của @thm:schm-varieties nằm trong Chương 12 của G7, và tôpô của chúng nằm trong Chương 1 của A7.

Trong Mathlib [@mathlib2026], dữ liệu dán là `AlgebraicGeometry.Scheme.GlueData`. Các tính chất trong @sec:schm-local-properties là các lớp `AlgebraicGeometry.IsReduced`, `AlgebraicGeometry.IsIntegral` và `AlgebraicGeometry.IsLocallyNoetherian`, và trường hàm là `AlgebraicGeometry.Scheme.functionField`. Khẳng định cuối của @lem:schm-qcqs là `AlgebraicGeometry.isLocalization_basicOpen_of_qcqs`.

## Sách khác

Hartshorne trình bày các lược đồ và những tính chất đầu tiên của chúng trong Chương II, Mục 2 và 3 [@hartshorne1977]. Vakil có bổ đề liên lạc afin dưới tên này, với nhiều bài tập [@vakil2025]. Görtz và Wedhorn nghiên cứu sớm hàm tử điểm, và trình bày các đa tạp như những lược đồ trong Chương 3 của họ [@gortzwedhorn2010]. Eisenbud và Harris vẽ các lược đồ trên $\mathbb{Z}$ [@eisenbudharris2000].
