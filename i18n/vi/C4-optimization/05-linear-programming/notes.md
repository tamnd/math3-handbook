---
title: "Ghi chú"
source: content/C4-optimization/05-linear-programming/notes.md
source_hash: "8eedae6b"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. Fourier mô tả phép khử từng biến một khỏi một hệ bất đẳng thức tuyến tính vào năm 1826 [@fourier1826], và ông thấy rằng một chi phí tuyến tính nhỏ nhất tại một góc. H. Minkowski nghiên cứu các nón và các đa diện lồi của một lưới [@minkowski1896], và H. Weyl chứng minh vào năm 1935 rằng một nón cho bởi hữu hạn phần tử sinh thì cho được bởi hữu hạn bất đẳng thức, và ngược lại [@weyl1935]. L. Kantorovich phát biểu bài toán sử dụng tốt nhất máy móc, vật liệu và vận chuyển dưới dạng các bài toán quy hoạch tuyến tính vào năm 1939, và ông giải chúng bằng các nhân tử giải, tức là các giá đối ngẫu [@kantorovich1939]. F. Hitchcock phát biểu bài toán vận tải vào năm 1941 [@hitchcock1941]. A. Schrijver kể lại lịch sử ban đầu của bài toán vận tải và các luồng [@schrijver2002].

G. Dantzig đề xuất phương pháp đơn hình vào năm 1947, cho các bài toán lập kế hoạch của Không quân Hoa Kỳ, và cuốn sách của ông tập hợp phương pháp này cùng các biến thể của nó [@dantzig1963]. Cùng năm đó J. von Neumann kể cho ông về đối ngẫu, từ lý thuyết trò chơi bắt đầu với định lý minimax năm 1928 [@vonneumann1928a]. D. Gale, H. Kuhn và A. Tucker công bố định lý đối ngẫu vào năm 1951 [@gale1951]. E. Beale tìm ra ví dụ xoay vòng vào năm 1955 [@beale1955], và R. Bland đưa ra quy tắc chỉ số nhỏ nhất vào năm 1977 [@bland1977].

V. Klee và G. Minty chỉ ra vào năm 1972 rằng quy tắc Dantzig có thể cần $2^n - 1$ phép xoay [@klee1972]. L. Khachiyan chứng minh vào năm 1979 rằng phương pháp ellipsoid giải các bài toán quy hoạch tuyến tính trong thời gian đa thức [@khachiyan1979], và N. Karmarkar đưa ra một phương pháp điểm trong có thời gian đa thức vào năm 1984 [@karmarkar1984], phương pháp này cũng nhanh trong thực tế. D. Spielman và S.-H. Teng giải thích vào năm 2004 vì sao phương pháp đơn hình nhanh trên hầu hết các bài toán: một thay đổi ngẫu nhiên nhỏ của dữ liệu làm cho số phép xoay kỳ vọng là đa thức [@spielman2004].

## Đi tiếp từ đây

Chương 9 xây dựng các phương pháp điểm trong cho quy hoạch tuyến tính, chúng đi theo một đường trung tâm bên trong tập đa diện và cần một số bước bị chặn bởi một đa thức theo kích thước của dữ liệu. Chương đó cũng mở rộng đối ngẫu của chương này sang quy hoạch nửa xác định, trong đó biến là một ma trận nửa xác định dương. Tập C7 xét luồng cực đại và lát cắt cực tiểu như một cặp bài toán quy hoạch tuyến tính đối ngẫu, và tập C3 đưa ra các phân tích thưa mà phương pháp đơn hình hiệu chỉnh cần đến.

## Sách khác

V. Chvátal [@chvatal1983] trình bày rõ ràng phương pháp đơn hình, hiện tượng suy biến và bài toán đối ngẫu, với nhiều ứng dụng. D. Bertsimas và J. Tsitsiklis [@bertsimas1997] xét hình học của tập đa diện, phương pháp đơn hình hiệu chỉnh và độ phức tạp của quy hoạch tuyến tính. G. Dantzig [@dantzig1963] là nguồn gốc của phương pháp và lịch sử của nó. S. Boyd và L. Vandenberghe [@boyd2004, Chapter 4] đặt các bài toán quy hoạch tuyến tính vào giữa các bài toán lồi.
