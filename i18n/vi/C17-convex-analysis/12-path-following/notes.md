---
title: "Ghi chú"
source: content/C17-convex-analysis/12-path-following/notes.md
source_hash: "bbd2eef1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1955 Frisch đề xuất hàm chắn lôgarit cho các bài toán quy hoạch lồi [@frisch1955], và Fiacco và McCormick trình bày các phương pháp hàm chắn trong cuốn sách năm 1968 của họ [@fiacco1968]. Phương pháp năm 1984 của Karmarkar là một phương pháp điểm trong cho quy hoạch tuyến tính có cận đa thức [@karmarkar1984]. Năm 1988 Renegar đưa ra phương pháp bám đường đầu tiên có cận đa thức [@renegar1988], và năm 1989 Gonzaga đưa ra một phương pháp khác [@gonzaga1989]. Nesterov và Nemirovski tìm ra lớp các hàm chắn tự tương hợp, và cùng với nó là các phương pháp bám đường cho mọi tập lồi có một hàm chắn như vậy [@nesterov1994]. Các hằng số $\beta = 1/9$ và $\gamma = 5/36$ của @sec:pfol-short-step là các hằng số trong các bài giảng của Nesterov [@nesterov2018, Section 5.3]. Phương pháp dự báo-hiệu chỉnh năm 1992 của Mehrotra trở thành nền tảng của nhiều bộ giải [@mehrotra1992].

Năm 1997 và 1998 Nesterov và Todd nghiên cứu các hàm chắn tự co giãn và hướng mang tên hai ông [@nesterovtodd1997; @nesterovtodd1998]. Năm 1994 Ye, Todd và Mizuno loại bỏ nhu cầu về một điểm trong đã biết bằng phép nhúng tự đối ngẫu [@yetoddmizuno1994]. Năm 2018 Allamigeon, Benchimol, Gaubert và Joswig đưa hình học nhiệt đới vào câu hỏi về đường trung tâm [@allamigeonbenchimolgaubertjoswig2018], và năm 2022 Allamigeon, Gaubert và Vandame mở rộng cận của họ cho mọi hàm chắn tự tương hợp [@allamigeongaubertvandame2022].

## Đi tiếp từ đây

Các phương pháp của chương này giải các quy hoạch nón của các Chương 8 đến 10, và các hàm chắn của Chương 11 cho tham số $\nu$ của chúng. Các bộ giải thực tế dùng bước dài, bước dự báo và bước hiệu chỉnh, và phép nhúng tự đối ngẫu. Câu hỏi về một thuật toán đa thức mạnh cho quy hoạch tuyến tính thuộc về lý thuyết độ phức tạp, và @sec:pfol-limits cho thấy rằng các phương pháp bám theo đường trung tâm không thể trả lời nó.

## Sách khác

Cuốn sách của Renegar, *A Mathematical View of Interior-Point Methods in Convex Optimization*, trình bày các bài toán quy hoạch lồi tổng quát [@renegar2001]. Bài tổng quan của Nemirovski và Todd bao quát lý thuyết của chương này và của Chương 11, với các hàm chắn tự co giãn và các điểm co giãn của chúng [@nemirovskitodd2008]. Cuốn sách của Wright viết về các phương pháp điểm trong gốc-đối ngẫu cho quy hoạch tuyến tính [@wright1997].
