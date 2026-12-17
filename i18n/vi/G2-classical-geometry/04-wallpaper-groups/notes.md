---
title: Ghi chú
source: content/G2-classical-geometry/04-wallpaper-groups/notes.md
source_hash: "b3374c91"
translator: agent
reviewed_by: ""
---

## Lịch sử

Evgraf Fedorov đưa ra danh sách đầy đủ đầu tiên của mười bảy nhóm phẳng vào năm 1891 [@fedorov1891], cũng trong những năm ông và Arthur Schoenflies tìm ra 230 nhóm của tinh thể trong không gian. Danh sách phẳng được tìm lại vào năm 1924 bởi George Pólya và Paul Niggli. Bài báo của Pólya vẽ một hoa văn cho mỗi nhóm [@polya1924], và các bản hình của nó về sau được họa sĩ M. C. Escher nghiên cứu [@schattschneider1987]. Việc rút gọn một cơ sở của một lưới phẳng bắt nguồn từ việc rút gọn các dạng toàn phương hai biến của Lagrange và Gauss [@gauss1801]. Doris Schattschneider giải thích các tên quốc tế và đưa ra một sơ đồ để nhận dạng các nhóm [@schattschneider1978]. John Conway đưa vào ký hiệu orbifold, và cuốn sách [@conway2008] dùng nó để đếm các nhóm của mặt phẳng, mặt cầu và mặt phẳng hyperbolic bằng một quy tắc duy nhất.

## Đi tiếp từ đây

Chương 5 nghiên cứu mọi ánh xạ afin, thứ ta đã dùng để so sánh các nhóm hình nền. Chương 7 nghiên cứu mặt cầu, nơi các nhóm hữu hạn của $O(3)$ đóng vai trò của các nhóm điểm. Chương 11 dựng mặt phẳng hyperbolic, nơi các nhóm rời rạc có các cách lát bằng các tam giác với các góc $\pi/p$, $\pi/q$ và $\pi/r$ khi $1/p + 1/q + 1/r < 1$. Các ký hiệu orbifold của các nhóm đó có giá lớn hơn $2$. Trong không gian, cùng phương pháp dùng một lưới và một nhóm điểm cho 230 nhóm tinh thể học. Một định lý của Bieberbach nói rằng trong mỗi số chiều chỉ có hữu hạn các nhóm như vậy, sai khác một phép tương đương afin.

## Sách khác

[@armstrong1988] chứng minh giới hạn tinh thể học và phân loại các nhóm hình nền bằng lý thuyết nhóm, gần với @sec:wpg-seventeen. [@conway2008] phát triển các ký hiệu orbifold và chứng minh @thm:wpg-cost với nhiều hình vẽ. [@schattschneider1978] là một hướng dẫn ngắn về việc nhận dạng các hoa văn. Trong Mathlib [@mathlib2026], một lưới rời rạc trong một không gian vectơ thực là `IsZLattice`, và một miền cơ bản của một tác động nhóm là `MeasureTheory.IsFundamentalDomain`.
