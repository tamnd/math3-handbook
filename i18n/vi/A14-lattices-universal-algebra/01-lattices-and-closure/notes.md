---
title: "Ghi chú"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/notes.md
source_hash: "eaa1533e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Burris và Sankappanavar truy nguồn gốc ý tưởng dàn về tận thế kỷ mười chín. Theo trình bày của họ, chủ đề này phát triển mạnh trong thập niên 1930, và cuốn sách Lattice Theory của Birkhoff thúc đẩy nó trong thập niên 1940 [@burrissankappanavar1981, p. 3]. Họ nói rằng Birkhoff đưa ra dàn đầy đủ trong thập niên 1930 để nghiên cứu các tổ hợp của các đại số con. Trong cùng thập niên đó, Tarski áp dụng toán tử bao đóng cho các hệ quả của các tập câu [@burrissankappanavar1981, Sections I.4 and I.5]. Họ ghi công dàn đại số cho Komatu và Nachbin trong thập niên 1940 và cho Büchi vào đầu thập niên 1950, với một định nghĩa ban đầu khác [@burrissankappanavar1981, p. 17].

Tarski công bố định lý điểm bất động ở dạng tổng quát năm 1955 [@tarski1955, Theorem 1]. Trong một chú thích, ông nói rằng ông tìm ra nó năm 1939, và rằng Knaster và ông đã chứng minh trường hợp tập lũy thừa năm 1927 [@tarski1955, p. 286, footnote 2]. Knaster công bố trường hợp đó năm 1928, với một ứng dụng vào một tổng quát hóa của định lý Cantor-Bernstein [@tarski1955, pp. 286 and 309]. Trong cùng số đó của cùng tạp chí, Anne C. Davis chứng minh chiều ngược lại: một dàn mà trong đó mỗi ánh xạ bảo toàn thứ tự có một điểm bất động là dàn đầy đủ [@davis1955, Theorem 2]. @exr:ltc-davis đi theo kế hoạch của bà.

H. M. MacNeille công bố một bài báo có tên "Partially ordered sets" năm 1937 [@macneille1937]. Phép bổ sung đầy đủ của @sec:ltc-polarities mang tên ông và tên Dedekind. Với các số hữu tỉ, nó cho các lát cắt mà Dedekind dùng để xây dựng các số thực (@ex:ltc-rationals-completion). Dana Scott công bố "Continuous lattices" năm 1972 [@scott1972].

## Đi tiếp từ đây

Chương 2 hỏi luật nào đúng trong một dàn, và nó chứng minh các tiêu chuẩn của Dedekind và Birkhoff cho luật môđula và luật phân phối. Các dàn tương đẳng và dàn đại số con của các chương sau là dàn đại số, theo @thm:ltc-algebraic-lattice. Chương 7 dùng phép đối cực giữa các đồng nhất thức và các đại số để định nghĩa đa tạp và lý thuyết đẳng thức. Chương 11 dùng phép đối cực giữa các phép toán và các quan hệ trên một tập hữu hạn để nghiên cứu các clone.

Ngoài cuốn sách này, cuốn sách về tập sắp thứ tự, dàn và matroid (D13) nghiên cứu các tập sắp thứ tự hữu hạn và các dàn hữu hạn bằng các công cụ của tổ hợp. Cuốn sách về lý thuyết phạm trù (F6) định nghĩa liên thông Galois giữa các tập sắp thứ tự bộ phận như một trường hợp của hàm tử liên hợp.

## Sách khác

Burris và Sankappanavar trình bày một khóa học ngắn về dàn trong chương đầu của họ [@burrissankappanavar1981, Chapter I]. Mathlib có dàn đầy đủ, điểm bất động nhỏ nhất, toán tử bao đóng, phần tử compact và bổ sung đầy đủ Dedekind-MacNeille [@mathlib2026]. @exr:ltc-lean-lfp dùng `OrderHom.lfp`.
