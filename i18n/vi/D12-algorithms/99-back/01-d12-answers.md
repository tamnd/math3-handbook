---
title: "Đáp án bài kiểm tra"
source: content/D12-algorithms/99-back/01-d12-answers.md
source_hash: "04371379"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:d12-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Thứ tự là $\log_2 n$, $\sqrt{n}$, $n \log_2 n$, $n^2$, $n^3/1000$ và $2^n$. Hằng số $1/1000$ không làm thay đổi cấp của $n^3$. Với $n \ge 1$, $3n^2 \le 3n^2 + 10n + 5$, và $3n^2 + 10n + 5 \le 3n^2 + 10n^2 + 5n^2 = 18n^2$. Vậy $3n^2 + 10n + 5 = \Theta(n^2)$, với các hằng số 3 và 18. (D1, Mục 16.2 và 16.3.)
2. Với $x = 19$, phép tìm kiếm so sánh $x$ với 13 (vị trí 5), 23 (vị trí 8) và 19 (vị trí 7), và trả về 7. Với $x = 4$, nó so sánh $x$ với 13, 5 và 3, rồi $\mathit{lo} = \mathit{hi} = 2$, nên nó trả về “không tìm thấy”. Trước mỗi vòng, $0 \le \mathit{lo} \le \mathit{hi} \le n$, và nếu $x$ có trong danh sách thì nó ở một vị trí $i$ với $\mathit{lo} \le i < \mathit{hi}$. (D1, Mục 16.1.)
3. Phép trộn so sánh 2 với 1, 2 với 3, 5 với 3, 5 với 9 và 8 với 9. Khi đó danh sách thứ nhất đã hết, và 9 và 10 được chép sang mà không cần so sánh. Kết quả là $1, 2, 3, 5, 8, 9, 10$, sau 5 phép so sánh. Một phép trộn hai danh sách có tổng cộng $n$ phần tử thực hiện nhiều nhất $n - 1$ phép so sánh. Vậy trường hợp xấu nhất $C(n)$ của sắp xếp trộn thỏa $C(1) = 0$ và $C(n) = C(\lceil n/2 \rceil) + C(\lfloor n/2 \rfloor) + n - 1$. (D1, Mục 16.4.)
4. $T(n) = 4T(n/2) + n$ có $a = 4$, $b = 2$ và $n^{\log_2 4} = n^2$, tăng nhanh hơn $n$, nên $T(n) = \Theta(n^2)$. $T(n) = 2T(n/2) + n$ có $n^{\log_2 2} = n$, cùng cấp với số hạng cộng thêm, nên $T(n) = \Theta(n \log n)$. $T(n) = T(n/2) + 1$ có $n^{\log_2 1} = 1$, lại cùng cấp, nên $T(n) = \Theta(\log n)$. (D1, Mục 16.5.)
5. Ba số có thể ở $3! = 6$ thứ tự, và một phương pháp đúng phải kết thúc tại một lá khác nhau của cây quyết định của nó cho mỗi thứ tự. Một cây nhị phân có độ sâu 2 có nhiều nhất 4 lá, và $4 < 6$. Vậy cây có độ sâu ít nhất 3, và một đầu vào nào đó cần 3 phép so sánh. (D1, Mục 16.7.)
6. Với $k = 0$, $T(1) = 1 = 2^0 \cdot 1$. Nếu $T(2^k) = 2^k (k + 1)$ thì $T(2^{k+1}) = 2T(2^k) + 2^{k+1} = 2^{k+1}(k + 1) + 2^{k+1} = 2^{k+1}(k + 2)$. Đây là khẳng định với $k + 1$. (F1, Mục 7.2.)
7. Các khoảng cách là 0 với $a$, 1 với $b$ và $c$, 2 với $d$ và $e$, và 3 với $f$. (D1, Mục 10.3.)
8. Phép tìm kiếm đến $a$, $b$, $d$, $c$, $e$ và $f$ theo thứ tự này. Từ $a$ nó đi đến $b$, từ $b$ đến $d$, và từ $d$ đến $c$. Mọi đỉnh kề của $c$ đều đã được đến, nên nó quay về $d$ rồi về $b$, và từ $b$ nó đi đến $e$ rồi đến $f$. Các cạnh cây là $ab$, $bd$, $dc$, $be$ và $ef$, và cạnh $ac$ không nằm trong cây. Cạnh này nối $c$ với tổ tiên $a$ của nó. (D1, Mục 10.4.)
9. Thuật toán cố định $s$ với khoảng cách 0, rồi $b$ với 1, rồi $a$ với 3 (qua $s, b, a$), rồi $c$ với 4 (qua $s, b, a, c$) và cuối cùng $t$ với 7. Khoảng cách từ $s$ đến $t$ là 7, dọc theo đường đi $s, b, a, c, t$. (D1, Mục 16.6.)
10. Theo thứ tự trọng số, các cạnh là $sb$ và $ac$ (trọng số 1), $ab$ (2), $ct$ (3), $sa$ (4) và $bc$ (5). Thuật toán Kruskal lấy $sb$, $ac$, $ab$ và $ct$, và bỏ $sa$ và $bc$, vì hai đầu của chúng đã ở trong cùng một tập. Cây có trọng số $1 + 1 + 2 + 3 = 7$. Các phép hợp là $\{s\} \cup \{b\}$, $\{a\} \cup \{c\}$, $\{s, b\} \cup \{a, c\}$ và $\{s, a, b, c\} \cup \{t\}$. (D1, Mục 11.4.)
11. Các công nhân 1, 2 và 3 chỉ làm được các việc $p$ và $q$. Ba công nhân chỉ có hai việc, nên điều kiện Hall không thỏa, và không có cặp ghép nào cho mỗi công nhân một việc. Ba công nhân nhận các việc khác nhau khi công nhân 2 làm $p$, công nhân 1 làm $q$ và công nhân 4 làm $r$. (D1, Mục 12.2.)
12. Gọi $I_i$ là biến chỉ thị của biến cố $\pi(i) = i$. Kỳ vọng của nó là $P(\pi(i) = i) = 1/n$, nên số điểm bất động kỳ vọng là $n \cdot (1/n) = 1$. Với mỗi $i < n$, các biến cố $\pi(i) > \pi(i + 1)$ và $\pi(i) < \pi(i + 1)$ có cùng xác suất, vì việc đổi chỗ các giá trị tại $i$ và $i + 1$ là một song ánh giữa chúng. Vậy mỗi biến cố có xác suất $1/2$, và số kỳ vọng các vị trí như vậy là $(n - 1)/2$. (P1, Mục 4.4; D1, Mục 15.4.)
13. Cần nhiều hơn $k$ lần gieo đúng khi $k$ lần gieo đầu không ra mặt sáu nào, điều này có xác suất $(5/6)^k$. Số lần gieo có phân phối hình học với $p = 1/6$, nên kỳ vọng của nó là $1/p = 6$. (P1, Mục 5.2.)
14. Với $k \ge 1$, $1/k \ge 1/x$ khi $k \le x \le k + 1$, nên $1/k \ge \int_k^{k+1} dx/x$. Lấy tổng theo $k = 1, \dots, n$ ta được $H_n \ge \int_1^{n+1} dx/x = \ln(n + 1)$. Với $k \ge 2$, $1/k \le 1/x$ khi $k - 1 \le x \le k$, nên $1/k \le \int_{k-1}^{k} dx/x$. Lấy tổng theo $k = 2, \dots, n$ ta được $H_n - 1 \le \ln n$. Với $n = 4$, $H_4 = 25/12 \approx 2.083$, $\ln 5 \approx 1.609$ và $1 + \ln 4 \approx 2.386$. (N1, Mục 12.5.)
15. Với $r = \sqrt{2}/2$, các số là $1$, $r + ir$, $i$, $-r + ir$, $-1$, $-r - ir$, $-i$ và $r - ir$. Theo công thức De Moivre, $(\omega^k)^2 = \omega^{2k} = i^k$, và với $k = 0, 1, \dots, 7$ giá trị này là $1, i, -1, -i, 1, i, -1, -i$. Cuối cùng, $\omega^{k+4} = -\omega^k$, nên tám số triệt tiêu nhau theo bốn cặp, và tổng của chúng bằng 0. (S23, Mục 10.1 và 10.3.)
