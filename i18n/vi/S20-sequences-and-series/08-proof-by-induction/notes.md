---
title: Ghi chú
source: content/S20-sequences-and-series/08-proof-by-induction/notes.md
source_hash: "4802443b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Florian Cajori đã truy nguyên phương pháp của chương này về Francesco Maurolico, Blaise Pascal, Pierre de Fermat và Jakob Bernoulli, và ông nhận xét rằng không ai trong số họ đặt cho nó một cái tên riêng [@cajori1918, pages 197 to 198]. Maurolico, một thầy giáo ở Sicily, viết cuốn sách về số học của mình vào năm 1557, và cuốn sách được in vào năm 1575. Trong đó có một chứng minh quy nạp từng được gọi là chứng minh quy nạp thực sự đầu tiên. Mệnh đề XV của sách là sự kiện của @prop:dmn-odd: tổng của $n$ số lẻ đầu tiên là số chính phương thứ $n$ [@oconnor2010ma].

John Wallis, trong cuốn *Arithmetica Infinitorum* năm 1656, đã tìm ra một quy tắc cho tổng các bình phương từ một vài trường hợp và gọi cách làm này là “per modum inductionis”, theo lối quy nạp [@cajori1918, page 198; @wallis1656]. Đó là quy nạp theo nghĩa một phỏng đoán từ các ví dụ, chính là phương pháp mà @sec:dmn-patterns cảnh báo. Năm 1686, Jakob Bernoulli đã cải tiến nó bằng lập luận rằng một quy tắc đúng với $n$ thì đúng với $n + 1$ [@cajori1918, page 199].

Cái tên ra đời muộn hơn. Năm 1838, Augustus De Morgan viết bài “Induction (Mathematics)” cho bộ *Penny Cyclopaedia* ở London. Ông đề xuất tên gọi “successive induction” (quy nạp liên tiếp), và ở cuối bài ông dùng cụm từ “mathematical induction” (quy nạp toán học). Cajori không tìm thấy lần dùng nào sớm hơn của tên gọi này. Isaac Todhunter làm cho nó trở nên phổ biến trong các sách giáo khoa của ông, và Richard Dedekind viết “vollständige Induktion”, quy nạp hoàn toàn, vào năm 1887 [@cajori1918, pages 200 to 201].

Leonhard Euler nhận xét trong một bức thư, được in vào năm 1774, rằng $41 - x + x^2$ là số nguyên tố với mỗi $x$ từ 0 đến 40 [@euler1772]. Với $x = n + 1$, biểu thức này là $n^2 + n + 41$. Pierre de Fermat đoán rằng mọi số $2^{2^k} + 1$ đều là số nguyên tố, và Euler đã chứng minh trong một bài báo viết năm 1732 rằng $2^{32} + 1$ chia hết cho 641 [@euler1738; @oconnor2018p].

## Đọc thêm

Cuốn sách ngắn của Sominskii là cả một giáo trình về chứng minh quy nạp, với các tổng, tính chia hết và các bất đẳng thức giống như trong chương này [@sominskii1961]. Hammack dành một chương cho quy nạp và quy nạp mạnh ở trình độ của một học phần đại học đầu tiên [@hammack2018, Chapter 10]. Graham, Knuth và Patashnik giải câu đố tòa tháp bằng một phỏng đoán và một chứng minh quy nạp [@graham1994, section 1.1]. Trong trợ lý chứng minh Lean, một chứng minh quy nạp trên các số tự nhiên dùng quy tắc `Nat.rec`, và quy nạp từ một giá trị bắt đầu $m$ là bổ đề `Nat.le_induction` của thư viện Mathlib [@mathlib2026].

## Kiến thức này dẫn tới đâu

Chương 9 tìm các tổng $1^2 + 2^2 + \dots + n^2$ và $1^3 + 2^3 + \dots + n^3$, và quy nạp là một cách để chứng minh chúng. Chương 10 và Chương 11 nghiên cứu các tổng không có điểm kết thúc, và dùng các bất đẳng thức giữa các lũy thừa như những bất đẳng thức của @sec:dmn-divisibility. S21 Đếm và xác suất chứng minh các sự kiện về số cách sắp xếp bằng quy nạp. F1 Chứng minh nghiên cứu quy nạp, quy nạp mạnh và phần tử nhỏ nhất của một tập các số tự nhiên một cách đầy đủ và cẩn thận, và chứng minh rằng phân tích ra thừa số nguyên tố là duy nhất. D1 Toán rời rạc giải tổng quát các quy tắc như $M_{n + 1} = 2M_n + 1$, và F3 Lý thuyết tập hợp chứng minh nguyên lý quy nạp từ các tiên đề về tập hợp.
