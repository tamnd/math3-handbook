---
title: "Ghi chú"
source: content/C9-cryptography/01-security-definitions/notes.md
source_hash: "dbd18e3d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kerckhoffs, một giáo viên ngoại ngữ ở Paris, đăng hai bài báo của mình trên một tạp chí quân sự Pháp năm 1883 [@kerckhoffs1883]. Chỉ số trùng hợp là của Friedman, người dùng nó từ khoảng năm 1920. Vernam dựng cái máy của mình ở công ty điện thoại AT&T và mô tả nó năm 1926 [@vernam1926]. Shannon định nghĩa độ mật hoàn hảo, chứng minh @thm:secd-shannon và đưa ra khoảng cách duy nhất [@shannon1949c]. Kẻ tấn công của ông không bị giới hạn thời gian. Goldwasser và Micali định nghĩa độ an toàn ngữ nghĩa trước các kẻ tấn công hiệu quả. Với phép mã hóa có lựa chọn ngẫu nhiên, họ chứng minh độ an toàn này khi không kẻ tấn công nào như vậy phân biệt được hai thông điệp [@goldwassermicali1984].

## Đi tiếp từ đây

Chương 2 dựng các dãy đệm dài từ các khóa ngắn, và nhiều chứng minh của nó dùng @thm:secd-hybrid. Chương 3 cho kẻ tấn công nhiều bản mã, và Chương 4 để nó sửa chúng. Chương 5 đưa cho kẻ tấn công khóa mã hóa. Bộ mô phỏng của @def:secd-semantic trở lại ở Chương 9, nơi một chứng minh không được để lộ gì ngoài khẳng định của nó.

## Sách khác

[@katzlindell2020, Chapters 1-3] trình bày cùng nội dung với nhịp chậm hơn. [@bonehshoup2023, Chapters 2 and 3] phát biểu mỗi kết quả với các lợi thế chính xác và có nhiều bài tập. [@goldreich2001, Chapters 1 and 3] trình bày các thuật toán hiệu quả, tính không phân biệt được về mặt tính toán và lập luận lai.
