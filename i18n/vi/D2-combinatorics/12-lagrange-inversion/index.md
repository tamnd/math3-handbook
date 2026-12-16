---
title: "Nghịch đảo Lagrange và phép đếm cây"
source: content/D2-combinatorics/12-lagrange-inversion/index.md
source_hash: "1d6eb748"
translator: agent
reviewed_by: ""
---

Có 16 cây trên các đỉnh $1, 2, 3, 4$. Mười hai cây trong số đó là đường đi và bốn cây là hình sao, như @fig:lgi-opening cho thấy. D1 đã đếm các cây trên $n$ đỉnh được gán nhãn bằng mã Prüfer và nhận được $n^{n-2}$. Chương 8 đã tìm ra phương trình $T = x \, e^{T}$ cho chuỗi của các cây có gốc, nhưng lấy số đếm $n^{n-1}$ từ D1. Chương này đọc số đếm từ chính phương trình. Một công thức của Lagrange cho
$$ [x^n] \, T = \frac{1}{n} [w^{n-1}] \, e^{n w} = \frac{n^{n-1}}{n!} , $$
và mỗi cây có $n$ cách chọn gốc, điều này lại cho $n^{n-2}$.

::: figure fig:lgi-opening {fig=d2-lgi-opening width=1.0}
16 cây trên các đỉnh $1, 2, 3, 4$. 12 đường đi được tô màu thứ nhất và 4 hình sao được tô màu thứ hai. Một đường đi là một thứ tự của bốn đỉnh, không phân biệt chiều, nên có $4!/2 = 12$ đường đi, và một hình sao được xác định bởi tâm của nó.
:::

Nhiều lớp cây có phương trình dạng $T = x \, \phi(T)$. Một cây là một gốc cùng với một dãy hoặc một tập các cây con, và $\phi$ ghi lại một nút có thể có bao nhiêu cây con. Các cây phẳng của Chương 7 có $\phi(w) = 1/(1 - w)$, các cây tam phân có $\phi(w) = (1 + w)^3$, và các cây có gốc được gán nhãn có $\phi(w) = e^w$. Công thức của Lagrange giải tất cả các phương trình này cùng một lúc. Nó cũng giải bài toán ngược cho chuỗi: cho $y = f(x)$, tìm $x$ dưới dạng một chuỗi theo $y$.

Ta chứng minh công thức hai lần. Chứng minh thứ nhất là đại số với chuỗi Laurent hình thức. Chứng minh thứ hai là một phép đếm cây bằng bổ đề vòng của Chương 1, và nó cho thấy vì sao thừa số $1/n$ xuất hiện. Một mục Liên kết với P1 đọc cùng công thức đó như một phát biểu về kích thước của một cây phả hệ ngẫu nhiên.

## Mục tiêu

Học xong chương này, bạn có thể:

- giải một phương trình $T = x \, \phi(T)$ cho một chuỗi lũy thừa hình thức, bằng phép lặp và bằng công thức của Lagrange;
- tìm các hệ số của các lũy thừa $T^k$ và của một hàm $H(T)$;
- chứng minh công thức của Lagrange bằng thặng dư hình thức và bằng bổ đề vòng;
- đếm các cây phẳng với số con cho trước, và nhận được các số Catalan và Fuss-Catalan;
- đếm các cây có gốc được gán nhãn, các rừng với các gốc cho trước, và các cây với bậc cho trước, và chứng minh công thức Cayley lần thứ hai;
- dùng công thức Lagrange-Bürmann cho các ánh xạ của $[n]$, đẳng thức Abel và hàm $W$ Lambert;
- lấy mẫu một cây phẳng ngẫu nhiên đều, và đọc kích thước của một cây Galton-Watson từ công thức của Lagrange.

## Kiến thức cần có

Từ D1 bạn cần các [[formal-power-series|chuỗi lũy thừa hình thức]], các [[catalan-number|số Catalan]], các [[multinomial-coefficient|hệ số đa thức]] và [[pruefer-code|mã Prüfer]] của Chương 11. Từ cuốn sách này bạn cần [[cycle-lemma|bổ đề vòng]] và các [[plane-tree|cây phẳng]] của Chương 1, các [[combinatorial-class|lớp tổ hợp]] của Chương 7, và các [[exponential-generating-function|hàm sinh mũ]] cùng các [[functional-graph|đồ thị hàm]] của Chương 8. Mục Liên kết về cây ngẫu nhiên dùng công thức Stirling của Chương 11 và các quá trình phân nhánh của P1.
