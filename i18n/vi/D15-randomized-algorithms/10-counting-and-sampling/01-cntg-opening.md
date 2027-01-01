---
title: "Đếm mà không cần danh sách"
source: content/D15-randomized-algorithms/10-counting-and-sampling/01-cntg-opening.md
source_hash: "b6a06388"
translator: agent
reviewed_by: ""
---

Một [[matching|cặp ghép]] của một đồ thị $G$ là một tập cạnh trong đó không có hai cạnh nào có chung một đầu mút. Tập rỗng là một cặp ghép. Chúng ta viết $\mathcal{M}(G)$ cho tập tất cả các cặp ghép của $G$, với mọi kích thước, và $|\mathcal{M}(G)|$ cho số lượng của chúng. Số này lớn đến đâu, và làm thế nào để tìm nó?

::: example ex:cntg-k4 (Các cặp ghép của $K_4$)
Cho các đỉnh của $K_4$ là $1, 2, 3, 4$. Có $1$ cặp ghép rỗng, và mỗi cạnh trong $6$ cạnh là một cặp ghép có một cạnh. Một cặp ghép có hai cạnh phủ cả bốn đỉnh. Đỉnh $1$ được ghép với $2$, $3$ hoặc $4$, và hai đỉnh còn lại tạo thành cạnh thứ hai. Vậy có $3$ cặp ghép như vậy, $\{12, 34\}$, $\{13, 24\}$ và $\{14, 23\}$. Ba cạnh sẽ cần sáu đỉnh. Vậy $|\mathcal{M}(K_4)| = 1 + 6 + 3 = 10$ (@fig:cntg-k4).
:::

Với đồ thị đầy đủ $K_n$, số đếm $a_n = |\mathcal{M}(K_n)|$ thỏa mãn $a_0 = a_1 = 1$ và
$$
a_n = a_{n-1} + (n - 1) \, a_{n-2} \qquad (n \ge 2).
$$
Thật vậy, trong một cặp ghép của $K_n$, đỉnh $n$ hoặc đứng một mình hoặc được ghép. Nếu nó đứng một mình thì phần còn lại là một cặp ghép của $K_{n-1}$. Nếu nó được ghép với một trong $n - 1$ đỉnh kia thì phần còn lại là một cặp ghép của $K_{n-2}$. Điều này cho $a_2 = 2$, $a_3 = 4$, $a_4 = 10$ và $a_{10} = 9496$. Chương trình `TestNumbersGrid` chạy phép đệ quy này bằng các số nguyên chính xác. Nó tìm được rằng $a_{100}$ có $83$ chữ số, nên $a_{100} \approx 2.405 \cdot 10^{82}$. Lưới $10 \times 10$, với $100$ đỉnh và chỉ $180$ cạnh, có
$$
2172138783673094193937750015 \approx 2.17 \cdot 10^{27}
$$
cặp ghép, theo cùng chương trình đó với một phép đệ quy theo các hàng. Không máy tính nào có thể liệt kê các tập có kích thước như vậy.

Với $K_n$ và với các lưới, một phép đệ quy cho số đếm chính xác. Với một đồ thị tổng quát, chưa ai biết một phương pháp nhanh, và có lẽ không có phương pháp nào như vậy. Một bài toán đếm thuộc lớp $\#\mathrm{P}$ nếu nó đếm các nghiệm của một bài toán mà các nghiệm của nó có thể được kiểm tra trong thời gian đa thức. Valiant đã chứng minh rằng số cặp ghép hoàn hảo của một đồ thị hai phía, tức là vĩnh thức của một ma trận có các phần tử $0$ và $1$, là $\#\mathrm{P}$-đầy đủ [@valiant1979; @jerrum2003, Theorem 2.2]. Số tất cả các cặp ghép của một đồ thị cũng là $\#\mathrm{P}$-đầy đủ [@jerrum2003, Section 5.1]. Vậy một thuật toán thời gian đa thức cho một trong hai số đếm này sẽ cho một thuật toán như vậy cho mọi bài toán trong $\#\mathrm{P}$, và do đó cho mọi bài toán trong $\mathrm{NP}$. D14 Chương 7 trình bày các lớp này.

Vì vậy chúng ta đặt mục tiêu thấp hơn. Chúng ta muốn một số $Z$ với $(1 - \varepsilon)|\mathcal{M}(G)| \le Z \le (1 + \varepsilon)|\mathcal{M}(G)|$, với một xác suất cao, trong thời gian đa thức theo kích thước của $G$ và theo $1/\varepsilon$. Một sai số tương đối là mục tiêu đúng: nó nói rằng $Z$ có số chữ số gần đúng và các chữ số đầu tiên là đúng.

Đây là ý tưởng của cả chương. Cho $e$ là một cạnh của $G$, và cho $G - e$ là $G$ bỏ đi $e$. Các cặp ghép của $G$ không chứa $e$ chính là các cặp ghép của $G - e$. Nhiều nhất một nửa số cặp ghép của $G$ chứa $e$ (@prop:cntg-matching-ratios chứng minh điều này), nên
$$
\frac12 \le \frac{|\mathcal{M}(G - e)|}{|\mathcal{M}(G)|} \le 1 .
$$
Một tỉ lệ ít nhất là $\frac12$ thì dễ ước lượng: hãy rút các cặp ghép đều của $G$ và đếm tỉ lệ các cặp ghép không chứa $e$. Bây giờ hãy bỏ các cạnh lần lượt từng cạnh một, cho đến đồ thị không có cạnh nào, là đồ thị có đúng một cặp ghép. Số đếm của $G$ là nghịch đảo của tích của tất cả các tỉ lệ. Với $K_4$ và các cạnh theo thứ tự $12, 13, 14, 23, 24, 34$, số đếm của các đồ thị gồm $i$ cạnh đầu tiên là $1, 2, 3, 4, 6, 8, 10$, và
$$
\frac{1}{10} = \frac12 \cdot \frac23 \cdot \frac34 \cdot \frac46 \cdot
    \frac68 \cdot \frac{8}{10} .
$$

Kế hoạch này đặt ra ba câu hỏi, và các mục tiếp theo trả lời chúng. Mỗi tỉ lệ cần bao nhiêu mẫu, để tích của các ước lượng có sai số tương đối nhỏ (@sec:cntg-product)? Điều gì xảy ra nếu các mẫu chỉ gần đều, như các mẫu của một xích Markov (@sec:cntg-jvv-counting)? Và chúng ta có thể đi ngược lại không: một bộ đếm tốt có cho các mẫu tốt không (@sec:cntg-jvv-sampling)?

::: check chk:cntg-opening

1. Chu trình $C_4$ có bao nhiêu cặp ghép?
2. Trong dãy của $K_4$ ở trên, tỉ lệ thứ tư là $\frac46$. Hai cặp ghép nào của đồ thị có các cạnh $12, 13, 14, 23$ chứa cạnh $23$?
:::
