---
title: Nhóm đối xứng và nhóm thay phiên
source: content/A3-groups/06-symmetric-alternating/index.md
source_hash: "0932ffaa"
translator: agent
reviewed_by: ""
---

Trò chơi mười lăm ô có mười lăm quân đánh số trong một hộp 4 x 4 và một ô trống. Một nước đi trượt một quân vào ô trống. Bàn bên trái của @fig:alt-opening có thể đạt được từ bàn theo thứ tự. Bàn bên phải khác bàn theo thứ tự chỉ ở chỗ đổi chỗ 14 và 15, và không dãy nước đi nào đạt được nó. Lý do là dấu của một hoán vị: mọi dãy nước đi đưa ô trống về ô gốc đều tạo ra một hoán vị chẵn của các quân, còn việc đổi chỗ hai quân là lẻ.

::: figure fig:alt-opening {fig=a3-alt-opening width=0.8}
Hai bàn của trò chơi mười lăm ô với ô trống ở ô gốc. Bàn bên trái có thể đạt được từ bàn theo thứ tự. Bàn bên phải, với các quân 14 và 15 bị đổi chỗ, thì không.
:::

Các hoán vị chẵn của $n$ điểm tạo thành nhóm thay phiên $A_n$, một nhóm con chỉ số 2 trong $S_n$. Chương này nghiên cứu $S_n$ và $A_n$ qua các chu trình của các phần tử của chúng. Các chu trình quyết định các lớp liên hợp, dấu và cấp, và chúng cho một chứng minh rằng $A_n$ không có nhóm con chuẩn tắc nào ngoài $\{e\}$ và chính nó khi $n \geq 5$. Các nhóm đơn này là họ vô hạn đầu tiên trong các viên gạch xây nên các nhóm hữu hạn. Chương kết thúc với thuật toán Schreier-Sims, thuật toán tính cấp của một nhóm hoán vị từ các phần tử sinh của nó. Một chương trình ngắn tìm ra cấp của nhóm khối Rubik, khoảng $4.3 \cdot 10^{19}$, trong một giây.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một hoán vị thành tích các chu trình rời nhau và đọc ra cấp và dấu của nó;
- quyết định hai hoán vị có liên hợp với nhau hay không, và đếm số phần tử của một lớp của $S_n$;
- viết một hoán vị thành tích các chuyển vị hoặc các chuyển vị kề;
- tìm các lớp của $A_n$, và quyết định những lớp nào của $S_n$ tách đôi;
- dùng dấu để chứng tỏ rằng một vị trí của một trò chơi đố không thể đạt được;
- chứng minh rằng $A_5$ và $A_n$ với $n \geq 5$ là đơn, và tìm các nhóm con chuẩn tắc của $S_n$;
- xây dựng một chuỗi ổn định hóa bằng thuật toán Schreier-Sims, và dùng nó để tìm cấp của một nhóm và kiểm tra tính thuộc.

## Kiến thức cần có

Từ A1, bạn cần [[permutation-sign|dấu của một hoán vị]] và các nghịch thế của nó (Chương 7). Từ Chương 1 tới Chương 4, bạn cần [[symmetric-group|nhóm đối xứng]], [[order-of-element|cấp của một phần tử]], [[normal-subgroup|nhóm con chuẩn tắc]], [[group-kernel|hạt nhân]], định lý đẳng cấu thứ nhất, [[conjugate-element|phép liên hợp]] và [[centralizer|tâm hóa tử]], [[orbit|quỹ đạo]] và [[stabilizer|nhóm con ổn định]], và định lý quỹ đạo-nhóm con ổn định.
