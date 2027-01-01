---
title: "Monte Carlo xích Markov: quy tắc Metropolis và động lực học Glauber"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/index.md
source_hash: "d492af14"
translator: agent
reviewed_by: ""
---

Làm thế nào để rút một cách tô màu đúng của một đồ thị lớn, sao cho mọi cách tô màu có cùng một xác suất? Chúng ta không thể liệt kê các cách tô màu, vì chúng quá nhiều. Thay vào đó, chúng ta chạy một xích Markov có phân phối dừng là phân phối đều trên các cách tô màu, và dừng nó sau một số bước. Có hai câu hỏi. Phân phối dừng có đúng là phân phối cần tìm không? Và cần bao nhiêu bước để phân phối của trạng thái gần với nó?

::: figure fig:mcmc-c5 {fig=d15-mcmc-c5 width=0.9}
$30$ cách tô màu đúng của $C_5$ bằng $3$ màu, dưới dạng các điểm của hai vòng: (a) lớp của $ababc$, với số vòng quấn $1$; (b) lớp của $acbac$, với số vòng quấn $-1$. Hai điểm được nối với nhau nếu một bước của quy tắc địa phương của @sec:mcmc-opening đi từ điểm này sang điểm kia. Mỗi cách tô màu có hai láng giềng như vậy, nên mỗi lớp gồm $15$ cách tô màu là một chu trình. Cạnh được đánh dấu là bước từ $ababc$ sang $abcbc$ của @ex:mcmc-c5.
:::

Chương này đưa ra hai quy tắc tổng quát trả lời câu hỏi thứ nhất: quy tắc Metropolis và động lực học Glauber. Với câu hỏi thứ hai, chương này đưa ra ba công cụ. Ghép cặp theo đường chứng minh rằng một xích nhanh, và nó chỉ cần một phép ghép cặp cho các trạng thái khác nhau một chút. Một chỗ thắt cổ chai chứng minh rằng một xích chậm. Ghép cặp từ quá khứ loại bỏ câu hỏi này, vì nó cho các mẫu có đúng phân phối dừng. Các ví dụ là các cách tô màu, mô hình hạt cứng của các tập độc lập và mô hình Ising của các nam châm.

## Mục tiêu

Học xong chương này, bạn có thể:

- dựng xích Metropolis và động lực học Glauber cho một phân phối cho trước, và chứng minh rằng phân phối đó là dừng;
- tìm các lớp đóng của động lực học Glauber cho các cách tô màu, và chứng minh tính tối giản với $\Delta + 2$ màu;
- chứng minh định lý ghép cặp theo đường, và dùng nó cho các cách tô màu với nhiều hơn $2\Delta$ màu và cho mô hình hạt cứng với hoạt độ nhỏ;
- chứng minh rằng một xích chậm bằng một chỗ thắt cổ chai, như với mô hình hạt cứng trên $K_{n, n}$;
- chạy ghép cặp từ quá khứ, chứng minh rằng đầu ra của nó có phân phối dừng, và dùng các xích đơn điệu như mô hình Ising;
- phát biểu ngưỡng tính duy nhất của mô hình hạt cứng và các kết quả đã biết gần ngưỡng đó, tính đến ngày 2026-12-31.

## Kiến thức cần có

Từ P4 Chương 4, bạn cần [[total-variation-distance|khoảng cách biến phân toàn phần]], [[mixing-time|thời gian trộn]] (@def:mixt-mixing-time, @prop:mixt-submultiplicative), cận ghép cặp (@thm:mixt-coupling-bound), bước đi trên siêu lập phương (@prop:mixt-hypercube), [[chain-conductance|độ dẫn]] cùng với cận theo chỗ thắt cổ chai (@def:mixt-conductance, @prop:mixt-bottleneck), và [[strong-stationary-time|các thời điểm đạt phân phối dừng mạnh]] (@def:mixt-sst, @thm:mixt-sst-bound). Từ P1 Chương 12, bạn cần [[stationary-distribution|các phân phối dừng]], [[closed-class|các lớp đóng]], các xích [[irreducible-chain|tối giản]] và [[aperiodic-chain|không tuần hoàn]] (@thm:markov-convergence), [[detailed-balance|cân bằng chi tiết]] (@prop:detailed-balance-stationary) và bất đẳng thức [[coupling|ghép cặp]] (@lem:coupling-inequality). P1 Chương 13 cho thuật toán Metropolis (@thm:metropolis-stationary). Từ D1 Chương 13, bạn cần [[coloring|các cách tô màu đúng]] và [[independent-set|các tập độc lập]]. D12 cho các bài toán [[np-hard|NP-khó]]. Từ Chương 1, bạn cần các thuật toán [[las-vegas-algorithm|Las Vegas]] và [[monte-carlo-algorithm|Monte Carlo]], và Chương 8 đã cho một cách đầu tiên để rút các mẫu chính xác.
