---
title: Ghi chú
source: content/F7-type-theory/13-strength/notes.md
source_hash: "eb444d5a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1931 Gödel chứng minh rằng một hệ hình thức phi mâu thuẫn chứa số học thì không chứng minh được tính phi mâu thuẫn của chính nó [@godel1931]. Aczel diễn giải lý thuyết tập hợp kiến thiết trong lý thuyết kiểu Martin-Löf có một vũ trụ và các kiểu W, với các tập hợp là các cây bị chặn dưới tốt [@aczel1978]. Martin-Löf trình bày lý thuyết kiểu của ông trong các bài giảng ở Padua năm 1980, được xuất bản năm 1984 [@martinlof1984]. Griffor và Rathjen đo độ mạnh của các lý thuyết kiểu Martin-Löf có một vũ trụ và các kiểu W so với các hệ con của số học bậc hai [@griffor1994]. Werner so sánh phép tính các cấu trúc quy nạp với ZFC và các bản số không đạt tới được theo cả hai chiều, và kiểm tra cách mã hóa lý thuyết tập hợp trong Coq [@werner1997]. Carneiro viết ra đầy đủ lý thuyết kiểu của Lean 3 và dựng mô hình tập hợp của nó, mô hình này cho thấy Lean phi mâu thuẫn nếu ZFC với $n$ bản số không đạt tới được phi mâu thuẫn với mọi $n$ [@carneiro2019].

## Đi tiếp từ đây

F13 đo độ mạnh của các lý thuyết bằng các số thứ tự, và đưa ra phép phân tích các lý thuyết kiểu vị từ của @sec:tstr-weak. Mô hình grupoit của Chương 11 là một mô hình của lý thuyết kiểu trong đó một kiểu không phải là một tập hợp. F11 tiếp nối nó với các mô hình của lý thuyết kiểu đồng luân, trong đó một kiểu là một không gian.

## Sách khác

[@girard1989] chứng minh tính chuẩn hóa của Hệ T và của Hệ F, điều cho ra các chứng minh tính phi mâu thuẫn của @sec:tstr-ways. [@sorensen2006] đưa ra các chứng minh chuẩn hóa với cách đọc chứng minh là hạng thức mà @sec:tstr-canonicity dùng. [@kunen2011] dựng phân cấp tích lũy đứng sau các mô hình tập hợp của @sec:tstr-set-model và @sec:tstr-strength. [@carneiro2019] đưa ra các quy tắc của Lean 3 và các chứng minh của @thm:tstr-carneiro.
