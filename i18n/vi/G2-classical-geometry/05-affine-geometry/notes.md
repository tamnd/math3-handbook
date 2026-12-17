---
title: Ghi chú
source: content/G2-classical-geometry/05-affine-geometry/notes.md
source_hash: "8f3ecd9c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Menelaus thành Alexandria chứng minh định lý của ông vào khoảng năm $100$, trong cuốn sách của ông về tam giác trên mặt cầu, nơi ông dùng trường hợp phẳng làm một bổ đề [@heath1921]. Giovanni Ceva chứng minh định lý của ông năm 1678 bằng tĩnh học, với các quả cân đặt ở các đỉnh [@ceva1678]. Định lý của Pierre Varignon xuất hiện năm 1731 [@varignon1731].

Năm 1827, August Ferdinand Möbius biến phương pháp quả cân thành một phép tính [@mobius1827]. Ông phân loại các ánh xạ theo những gì chúng giữ nguyên, và ông gọi các ánh xạ giữ nguyên đường thẳng và tỉ số của các đoạn thẳng song song là afin.

Constantin Carathéodory chứng minh định lý của ông năm 1907 [@caratheodory1907]. Eduard Helly tìm ra định lý của ông năm 1913 và công bố nó năm 1923 [@helly1923]. Johann Radon là người đầu tiên in chứng minh của nó, năm 1921 [@radon1921].

## Đi tiếp từ đây

Chương 6 phân loại các đường conic và các mặt bậc hai sai khác một ánh xạ afin, bằng chữ ký của một dạng toàn phương. Chương 8 thêm các điểm ở vô tận vào một không gian afin và nhờ đó được một không gian xạ ảnh, trong đó hai đường thẳng của một mặt phẳng luôn gặp nhau. Tập G26 phát triển tiếp các tập lồi, và Tập N2 nghiên cứu các hàm lồi. Đồ họa máy tính trải một giá trị cho tại các đỉnh của một tam giác ra khắp tam giác bằng tọa độ trọng tâm.

## Sách khác

[@berger1987, Chapters 2, 3 and 11] trình bày không gian afin, tọa độ trọng tâm và tập lồi, và chứng minh định lý cơ bản trên mỗi trường có ít nhất ba phần tử. [@coxeter1967] chứng minh các định lý Ceva và Menelaus với cùng các tỉ số có dấu. Trong Mathlib, một không gian afin là một torsor `AddTorsor V P` của một nhóm cộng $V$, và hiệu của hai điểm là `-ᵥ` [@mathlib2026]. Các ánh xạ afin là `AffineMap` và `AffineEquiv`, và các không gian con afin là `AffineSubspace`. Tính độc lập afin và cơ sở afin là `AffineIndependent` và `AffineBasis`. Bao lồi là `convexHull`, với định lý Carathéodory là `convexHull_eq_union`, định lý Radon là `radon_partition` và định lý Helly là `helly_theorem`. Chúng tôi không tìm thấy phát biểu nào của định lý cơ bản của hình học afin trong Mathlib.
