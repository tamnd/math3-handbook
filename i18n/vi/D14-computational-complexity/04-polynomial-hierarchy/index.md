---
title: "Hệ phân cấp đa thức và lời sấm"
source: content/D14-computational-complexity/04-polynomial-hierarchy/index.md
source_hash: "055c80de"
translator: agent
reviewed_by: ""
---

Chu trình 5 đỉnh có một tập độc lập gồm $2$ đỉnh, và tập $\{1, 3\}$ chứng minh điều đó. Chu trình này không có tập độc lập nào gồm $3$ đỉnh, và một chứng minh cho việc này phải nói về mọi tập gồm $3$ đỉnh. Vậy câu “tập độc lập lớn nhất của chu trình 5 đỉnh có đúng $2$ đỉnh” ghép một phát biểu “có một” với một phát biểu “với mọi” (@fig:phie-exact). Chương này sắp xếp các bài toán theo những lượng từ mà chúng cần.

::: figure fig:phie-exact {fig=d14-phie-exact width=0.8}
Chu trình 5 đỉnh với tập độc lập $\{1, 3\}$, và với tập $\{1, 3, 4\}$, trong đó có hai đỉnh kề nhau.
:::

## Mục tiêu

Sau chương này bạn có thể:

- đọc ra mức của một bài toán trong hệ phân cấp đa thức từ các lượng từ của bài toán đó;
- chứng minh rằng bài toán thỏa được với $k$ khối lượng từ là đầy đủ cho mức của nó;
- mô tả các mức bằng những máy hỏi một lời sấm;
- quyết định các bài toán hỏi một số có đúng bằng $k$ hay không, nhờ một ít câu hỏi gửi tới $\mathrm{NP}$;
- so sánh các máy luân phiên với các máy tất định;
- chứng minh rằng không máy nào quyết định bài toán thỏa được đồng thời trong thời gian $n^{1.2}$ và trong không gian $n^{0.2}$;
- dựng các lời sấm $A$ và $B$ với $\mathrm{P}^A = \mathrm{NP}^A$ và $\mathrm{P}^B \neq \mathrm{NP}^B$.

## Kiến thức cần có

Bạn cần các máy (@sec:tihi-machines), các đồng hồ (@sec:tihi-clocks), thời gian không tất định (@sec:tihi-ntime) và công thức ngắn (@sec:npcr-short). Từ Chương 3 bạn cần không gian, định lý Savitch và tập $\mathrm{TQBF}$ (@sec:spcx-classes, @sec:spcx-savitch, @sec:spcx-tqbf). Bạn cũng cần Mục 10.1 đến 10.5 và Mục 14.6 của F5, và Chương 11 và 12 của D12.
