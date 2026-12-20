---
title: Ghi chú
source: content/D4-probabilistic-method/01-first-moment/notes.md
source_hash: "293fe98e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1943, T. Szele dùng một giải đấu ngẫu nhiên để chỉ ra rằng có một giải đấu có ít nhất $n!/2^{n-1}$ đường đi Hamilton [@szele1943]. Chứng minh này thường được gọi là chứng minh đầu tiên bằng phương pháp xác suất, dù Szele trình bày nó như một phép đếm. P. Erdős làm cho phương pháp này nổi tiếng với cận dưới của ông cho các số Ramsey năm 1947 [@erdos1947]. Bài báo đó đếm các cách tô màu và không hề nói “xác suất”, và về sau Erdős mới đưa ra dạng xác suất.

Bài toán về giải đấu đến từ K. Schütte, người đã hỏi Erdős liệu có tồn tại một giải đấu có tính chất $S_k$ với mọi $k$ hay không. Erdős trả lời bằng @thm:fmm-erdos-tournament năm 1963 [@erdos1963]. Năm 1971, R. L. Graham và J. H. Spencer chỉ ra rằng các giải đấu thặng dư bậc hai là những ví dụ tường minh [@grahamspencer1971]. E. Szekeres và G. Szekeres chứng minh rằng $S_k$ cần ít nhất $c k 2^k$ đấu thủ, nên số mũ $2^k$ là đúng.

E. W. Miller đặt tên tính chất B năm 1937 theo tên F. Bernstein. Erdős chứng minh $m(k) \ge 2^{k-1}$ năm 1963 [@erdos1963b] và $m(k) = O(k^2 2^k)$ năm 1964 [@erdos1964]. Năm 1975, Erdős và L. Lovász nghiên cứu các siêu đồ thị có sắc số 3 [@erdoslovasz1975]. Cũng bài báo đó đưa ra bổ đề địa phương của Chương 5. B. Bollobás chứng minh định lý của ông về các cặp tập năm 1965 [@bollobas1965]. Erdős, A. L. Rubin và H. Taylor chứng minh @thm:fmm-list-knn trong bài báo của họ về tính chọn được [@erdos1979]. Erdős chứng minh @thm:fmm-sum-free năm 1965 [@erdos1965], và câu hỏi liệu có thể nâng $1/3$ lên hay không vẫn còn mở cho tới công trình của S. Eberhard, B. Green và F. Manners [@eberhard2014].

## Đi tiếp từ đây

Chương 2 xóa các đặc điểm xấu và cải thiện @prop:fmm-ramsey-sharper thêm một thừa số $\sqrt 2$. Chương 3 thêm phương sai. Chương 5 đem lại tính chất B cho các siêu đồ thị mà mỗi cạnh chỉ gặp ít cạnh khác. Chương 11 loại bỏ tính ngẫu nhiên bằng kỳ vọng có điều kiện.

## Sách khác

[@alon2016, Chapter 1] là nguồn chuẩn cho chương này, với các giải đấu, tính chất B, các tập không chứa tổng và định lý Bollobás. [@aigner2018] có một chương về xác suất trong phép đếm, với cận dưới cho các số Ramsey và tính chất B. Mathlib có cận hợp và bất đẳng thức Markov nhưng không có giải đấu [@mathlib2026].
