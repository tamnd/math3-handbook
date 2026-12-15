---
title: Ghi chú
source: content/F1-proofs/02-quantifiers/notes.md
source_hash: "2a9a091d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Logic từ Aristotle đến giữa thế kỷ mười chín đã biết những câu như “mọi người đều phải chết” và “một số người là người Hy Lạp”. Nhưng nó không có ký hiệu cho một lượng từ đặt trước một vị từ có chữ. Gottlob Frege đưa ra hệ thống đầy đủ đầu tiên vào năm 1879 [@frege1879]. Cách viết của ông có thể nói “với mọi $x$” trước bất kỳ công thức nào, kể cả bên trong một lượng từ khác, và ông viết ra các quy tắc để suy luận với nó. Cách viết hai chiều của ông khó in, và vào thời đó ít người đọc nó.

Charles S. Peirce đi đến cùng ý tưởng đó bằng một cách viết khác vào năm 1885 [@peirce1885]. Ông dùng từ “quantifier” (lượng từ), và ông viết “với mọi” như một tích $\Pi$ và “tồn tại” như một tổng $\Sigma$ trên mọi đối tượng. Đó chính là chữ “và” dài và chữ “hoặc” dài ở @sec:for-all-there-exists. Trong đại số của Boole, một tích đúng khi mỗi thừa số đều đúng, và một tổng đúng khi ít nhất một số hạng đúng. Chữ E quay ngược cho “tồn tại” được dùng dần trong những thập kỷ sau đó. Gerhard Gentzen đưa thêm chữ A lộn ngược cho “với mọi” vào năm 1935, trong một bài báo nêu các quy tắc chứng minh cho mỗi lượng từ [@gentzen1935]. Các quy tắc ở @sec:for-all-there-exists là lấy một đối tượng tùy ý cho $\forall$ và đưa ra một phần tử chứng cho $\exists$. Đó là các quy tắc suy diễn tự nhiên của ông, và cũng là các quy tắc mà Lean dùng.

Định nghĩa giới hạn bằng $\varepsilon$ và $N$ hình thành từ công trình của các nhà giải tích thế kỷ mười chín. Họ nhận ra rằng các mệnh đề có “với mỗi” và “có một” đặt sai thứ tự dẫn đến các định lý sai. N1 kể câu chuyện này cùng các nguồn của nó.

## Đi tiếp từ đây

Chương 3 chứng minh các mệnh đề có lượng từ bằng các phương pháp của chương này: một đối tượng tùy ý cho “với mọi”, một phần tử chứng cho “tồn tại”, và một phản ví dụ để bác bỏ “với mọi”. Chương 4 biến các tập chân lý thành tập hợp, và các luật của nó cho hợp và giao của các họ đến từ quy tắc đổi lượng từ. Các Chương 5 và 6 định nghĩa hàm đơn ánh và hàm toàn ánh, và các quan hệ, mỗi định nghĩa dùng hai lượng từ. Chương 2 của N1 định nghĩa giới hạn bằng ba lượng từ, và các chứng minh ở đó là các quy tắc thắng trong trò chơi ở @sec:nested-quantifiers. Một giáo trình logic nghiên cứu các công thức có lượng từ như những đối tượng riêng, như trong [@enderton2001, Chapter 2].

## Sách khác

[@velleman2019, Chapter 2] trình bày các lượng từ với nhiều bài tập về việc dịch các câu tiếng Anh, và Chương 3 của sách đó cho thấy một chứng minh đi theo các lượng từ của mệnh đề cần chứng minh như thế nào. [@hammack2018, Chapter 2] trình bày ngắn gọn bằng các tập chân lý. [@macbeth2023] viết các chứng minh có lượng từ bằng Lean ngay từ những chương đầu.
