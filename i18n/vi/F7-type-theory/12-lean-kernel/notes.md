---
title: Ghi chú
source: content/F7-type-theory/12-lean-kernel/notes.md
source_hash: "a12ea426"
translator: agent
reviewed_by: ""
---

## Lịch sử

De Bruijn thiết kế Automath để một bộ kiểm tra nhỏ đọc mọi chứng minh, và bản mô tả ngôn ngữ của ông phát biểu ý tưởng mà F4 gọi là tiêu chuẩn de Bruijn [@debruijn1970]. Năm 1975 Diaconescu chứng minh rằng một topos trong đó tiên đề chọn đúng là một topos Boole [@diaconescu1975], và Goodman cùng Myhill đưa ra lập luận đó cho lý thuyết tập hợp kiến thiết [@goodman1978]. De Moura, Kong, Avigad, van Doorn và von Raumer mô tả Lean đầu tiên vào năm 2015, với một nhân kiểm tra nhỏ được tách riêng khỏi bộ tinh chế [@demoura2015]. De Moura và Ullrich mô tả Lean 4, một bản cài đặt mới trong đó phần lớn hệ thống được viết bằng chính Lean [@demoura2021]. Carneiro viết ra đầy đủ lý thuyết kiểu của Lean 3 và dựng mô hình của nó trong lý thuyết tập hợp [@carneiro2019], và sau đó viết lại nhân kiểm tra của Lean 4 bằng Lean dưới tên `lean4lean` [@carneiro2024].

## Đi tiếp từ đây

Chương 13 đo sức mạnh của lý thuyết kiểu mà chương này đã đọc nhân kiểm tra của nó: chủ đề của chương đó là tính phi mâu thuẫn của Lean tương đối với lý thuyết tập hợp có các bản số không đạt tới được, được phát biểu ở đây trong @thm:lkern-carneiro.

## Sách khác

[@leanreference2026] đưa ra các tiên đề của Lean, định dạng xuất và các nhân kiểm tra bên ngoài, cùng với lời khuyên về cách xác nhận một chứng minh. [@avigad2024tpil] giới thiệu các tiên đề và các kiểu thương của Lean từ phía người dùng. [@carneiro2019] đưa ra đầy đủ các quy tắc của nhân kiểm tra của Lean 3 và chứng minh của các sự kiện trong @thm:lkern-carneiro.
