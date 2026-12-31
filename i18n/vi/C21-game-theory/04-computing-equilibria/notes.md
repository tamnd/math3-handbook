---
title: "Ghi chú"
source: content/C21-game-theory/04-computing-equilibria/notes.md
source_hash: "5ba7b3d4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lemke và Howson công bố thuật toán của họ năm 1964 [@lemke1964]. Chúng tôi biết bài báo này qua bản tóm tắt của nó. Bài báo đưa ra một chứng minh đại số kiến thiết rằng một trò chơi hai ma trận có một điểm cân bằng, và chứng minh dẫn đến một lược đồ tính toán. Trong trường hợp không suy biến, số điểm cân bằng là hữu hạn và lẻ. Bài tổng quan năm 2002 của von Stengel theo cách trình bày hình học năm 1974 của Shapley [@shapley1974; @vonstengel2002, Section 2], và chúng tôi cũng theo cách đó ở @sec:lmkh-polytopes và @sec:lmkh-algorithm. Bài tổng quan cũng thuật lại rằng Lemke và Howson dùng các lợi ích âm và các tập đa diện không bị chặn. Bài tổng quan còn đưa ra một ví dụ của Wilson, lấy từ Shapley, trong đó các đường đi với mọi nhãn bị bỏ gộp lại không đến được mọi cân bằng. Năm 1971, Wilson mở rộng phương pháp cho các trò chơi $N$ người chơi; bản tóm tắt của ông nói rằng phương pháp lần lượt tìm một cân bằng của các trò chơi liên quan có $k$ người chơi với $k = 1, \dots, N$ [@wilson1971]. Shapley đưa ra chỉ số của một cân bằng và chứng tỏ rằng hai đầu mút của một đường đi Lemke-Howson có chỉ số ngược nhau [@veghvonstengel2015, Section 1]. Chúng tôi không mở các bài báo của Lemke và Howson, của Wilson và của Shapley.

Savani và von Stengel tìm ra các trò chơi của @thm:lmkh-savani-von-stengel năm 2006 [@savanivonstengel2006]. Họ nêu công trình năm 1994 của Morris là gần nhất với công trình của họ: Morris dùng các đa diện lồi xyclic đối ngẫu để tạo các đường đi Lemke dài cho dạng đối xứng của thuật toán. Papadimitriou định nghĩa PPAD năm 1994 [@papadimitriou1994a]. Daskalakis, Goldberg và Papadimitriou chứng minh tính PPAD-đầy đủ cho ba người chơi, và Chen, Deng và Teng chứng minh cho hai người chơi [@daskalakis2009; @chendengteng2009]. Chúng tôi biết bài báo của Papadimitriou qua dữ liệu thư mục của nó và hai bài báo kia qua các bản tóm tắt của chúng, và chúng tôi không đọc các chứng minh của chúng. Lịch sử của các cận cho các cân bằng xấp xỉ ở @sec:lmkh-approximate lấy từ Mục 1 của [@deligkasfasoulakismarkakis2023].

## Đi tiếp từ đây

Chương 5 tính các cân bằng của các trò chơi dạng mở rộng, và dạng dãy làm cho cỡ của bài toán bằng cỡ của cây trò chơi. Chương 8 tính các cân bằng tương quan bằng một quy hoạch tuyến tính và nghiên cứu việc học trong trò chơi lặp lại. Tập D14 nghiên cứu TFNP và các lớp con của nó, trong đó có PPAD và PLS, và tập C34 nghiên cứu việc tính toán các cơ chế và các cuộc đấu giá. Đường đi Lemke-Howson là một trường hợp của phép xoay bù, và phương pháp của Lemke cho các bài toán bù tuyến tính mở rộng nó [@veghvonstengel2015, Section 1].

## Sách khác

Cuốn sách năm 2021 của von Stengel nghiên cứu các cân bằng hỗn hợp của các trò chơi hai ma trận và điều kiện phản ứng tốt nhất ở Chương 6 [@vonstengel2021]. Chúng tôi chỉ biết hai cuốn sách nữa qua các bản tóm tắt của nhà xuất bản. Cuốn sách do Nisan, Roughgarden, Tardos và Vazirani biên tập có các chương của hơn 40 nhà nghiên cứu, từ các phương pháp thuật toán cho các cân bằng đến thiết kế cơ chế [@nisan2007]. Hai mươi bài giảng của Roughgarden ra đời từ một khóa học ở Stanford và là một nhập môn ngắn về lý thuyết trò chơi thuật toán [@roughgarden2016a]. Bài tổng quan của von Stengel [@vonstengel2002] trình bày thuật toán Lemke-Howson, các trò chơi suy biến và phép liệt kê mọi cân bằng chi tiết hơn chương này.
