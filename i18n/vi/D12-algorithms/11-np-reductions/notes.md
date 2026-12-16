---
title: "Ghi chú"
source: content/D12-algorithms/11-np-reductions/notes.md
source_hash: "093d648a"
translator: agent
reviewed_by: ""
---

## Lịch sử

A. M. Turing định nghĩa các máy của ông năm 1936, để làm chính xác khái niệm số tính được, và chứng minh rằng không máy nào quyết định được liệu một máy cho trước có bao giờ in ra một ký hiệu cho trước hay không [@turing1937]. Thời gian như một thước đo đến sau. Năm 1965, J. Hartmanis và R. E. Stearns định nghĩa các lớp bài toán theo số bước của các máy nhiều băng, và chứng minh rằng nhiều thời gian hơn thì quyết định được nhiều bài toán hơn [@hartmanis1965]. Cùng năm đó, F. C. Hennie chứng minh rằng các máy một băng cần một số bước bậc hai để nhận biết các xâu đối xứng [@hennie1965].

Cũng năm 1965, A. Cobham lập luận rằng các bài toán giải được trong thời gian đa thức tạo thành một lớp tự nhiên không phụ thuộc vào mô hình [@cobham1965]. J. Edmonds gọi một thuật toán là tốt khi độ khó của nó chỉ tăng theo kiểu đại số với kích thước của đầu vào, và nhận xét rằng các câu trả lời có của nhiều bài toán có chứng minh ngắn [@edmonds1965]. S. A. Cook chứng minh năm 1971 rằng tính thỏa được của các công thức Boole khó như mọi bài toán trong NP [@cook1971]. L. A. Levin tìm ra cùng ý tưởng, cho các bài toán tìm kiếm, một cách độc lập [@levin1973]. Năm 1972, R. M. Karp đưa ra các phép quy dẫn cho thấy 21 bài toán tổ hợp là NP-đầy đủ, trong đó có CLIQUE, VERTEX-COVER và HAM-CYCLE [@karp1972]. Các phép quy dẫn này đưa khái niệm đó vào trung tâm của thuật toán.

R. E. Ladner chứng minh năm 1975 rằng nếu $\mathrm{P} \ne \mathrm{NP}$, thì NP chứa các bài toán không thuộc P cũng không NP-đầy đủ [@ladner1975]. Cùng năm đó, T. Baker, J. Gill và R. Solovay tìm ra các oracle mà tương đối với chúng $\mathrm{P} = \mathrm{NP}$, và các oracle khác mà tương đối với chúng $\mathrm{P} \ne \mathrm{NP}$ [@baker1975]. V. R. Pratt chứng minh rằng mọi số nguyên tố có một chứng chỉ ngắn, nên PRIMES thuộc $\mathrm{NP} \cap \mathrm{coNP}$ [@pratt1975]. M. Agrawal, N. Kayal và N. Saxena đặt PRIMES vào P năm 2004 [@agrawal2004]. L. Fortnow khảo sát hiện trạng của bài toán P và NP năm 2009 [@fortnow2009].

## Đi tiếp từ đây

Chương 12 chứng minh định lý Cook-Levin, rằng bài toán thỏa được là NP-đầy đủ, và quy dẫn nó về CLIQUE, VERTEX-COVER, HAM-CYCLE, SUBSET-SUM và các bài toán khác. D14 Độ phức tạp tính toán xét không gian, phân cấp đa thức, các lớp ngẫu nhiên và mạch. F5 Tính toán được nghiên cứu máy Turing và các bài toán mà không máy nào quyết định được. D25 Chứng minh kiểm tra được theo xác suất cho thấy các chứng chỉ của NP có thể được kiểm tra bằng cách đọc một vài bit ngẫu nhiên, và điều này giới hạn các thuật toán xấp xỉ.

## Sách khác

J. Kleinberg và É. Tardos [@kleinberg2006, Chapter 8] bắt đầu từ các phép quy dẫn giữa tập độc lập, phủ đỉnh và phủ tập, rồi định nghĩa NP qua các chứng chỉ, và xét coNP cùng tính bất đối xứng của NP. T. H. Cormen, C. E. Leiserson, R. L. Rivest và C. Stein [@cormen2022, Chapter 34] định nghĩa P và NP qua các ngôn ngữ hình thức và các thuật toán kiểm chứng, và chứng minh tính NP-đầy đủ của bài toán thỏa được của mạch, của bài toán thỏa được và của một vài bài toán đồ thị.
