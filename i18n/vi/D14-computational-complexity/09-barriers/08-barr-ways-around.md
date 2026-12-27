---
title: "Những con đường vòng"
source: content/D14-computational-complexity/09-barriers/08-barr-ways-around.md
source_hash: "5b616914"
translator: agent
reviewed_by: ""
---

Ba rào cản đứng trên con đường tới $\mathrm{P} \neq \mathrm{NP}$. Nhưng một số cận dưới đã được chứng minh, và chứng minh của ít nhất một trong số đó không tương đối hóa được và cũng không đại số hóa được.

## Một thuật toán chứng minh một cận dưới

Gọi $\mathrm{ACC}^0$ là lớp mọi tập được quyết định bởi một họ mạch có cỡ đa thức và độ sâu hằng số, với các cổng $\neg$, $\wedge$, $\vee$ và $\mathrm{MOD}_m$, với một hằng số $m \geq 2$. Các cổng $\wedge$, $\vee$ và $\mathrm{MOD}_m$ có thể có một số đầu vào bất kỳ. Một cổng $\mathrm{MOD}_m$ cho $1$ khi và chỉ khi $m$ chia hết số đầu vào có giá trị $1$ của nó. Họ mạch không cần phải đều.

::: theorem thm:barr-williams (Williams) {lean="none: chỉ phát biểu; Mathlib chưa có mạch Boole"}
Có một tập trong $\mathrm{NEXP}$ không thuộc $\mathrm{ACC}^0$.
:::

R. Williams công bố kết quả này vào năm 2014 [@williams2014]. Chứng minh bắt đầu bằng một thuật toán. Thuật toán quyết định một mạch $\mathrm{ACC}^0$ có $n$ đầu vào có nhận giá trị $1$ ở đâu đó hay không, và nó nhanh hơn việc thử cả $2^n$ đầu vào. Bây giờ giả sử $\mathrm{NEXP} \subseteq \mathrm{ACC}^0$. Khi đó, với một tập trong $\mathrm{NTIME}(2^n)$, có thể chỉ ra rằng mỗi đầu vào được chấp nhận có một chứng chỉ là bảng của một hàm có mạch nhỏ. Một máy đoán mạch này và dùng thuật toán nhanh để kiểm tra nó. Vì vậy máy quyết định tập đó trong thời gian không tất định $o(2^n)$, trái với định lý phân cấp cho thời gian không tất định.

Ta đã gặp một trường hợp nhỏ của ý tưởng này. Nếu $\mathrm{P} = \mathrm{NP}$, thì $\mathrm{EXP}$ có một tập không có mạch nhỏ (@cor:ckts-meyer). Ở đó cũng vậy, một thuật toán nhanh cho một cận dưới.

Còn các rào cản thì sao? Williams bàn về chúng trong bài báo. Có những lời sấm với $\mathrm{NEXP}^A \subseteq \mathrm{ACC}^A$, trong đó các mạch cũng có các cổng cho $A$, và thậm chí với $\mathrm{NEXP}^{\tilde A} \subseteq \mathrm{ACC}^A$, điều mà ông ghi công cho S. Aaronson. Vậy định lý không đúng với mọi lời sấm, cũng không đúng theo nghĩa của @def:barr-algebrize. Với các chứng minh tự nhiên, khẳng định của ông yếu hơn. Chứng minh dùng một lập luận đường chéo và không dùng tính chất hiển nhiên nào của các bảng chân trị, nhưng ông nói rằng khó loại trừ một cách hình thức khả năng nó có thể được làm cho tự nhiên.

@fig:barr-table tập hợp các kết quả. Với $\mathrm{PSPACE} \subseteq \mathrm{IP}$, Chương 10 có các chứng minh: định lý không đúng với một lời sấm nào đó, và nó đại số hóa được.

::: figure fig:barr-table {fig=d14-barr-table width=0.95}
Năm phát biểu và ba phép thử. Chữ “có” trong hai cột đầu nghĩa là phát biểu vẫn đúng với mọi lời sấm, hoặc nó đại số hóa được. Cột thứ ba cho biết chứng minh có tự nhiên hay không. Một gạch ngang nghĩa là phép thử không dành cho phát biểu này, hoặc cuốn sách này không áp dụng nó. Dòng cuối cùng cũng đúng cho $\mathrm{P} = \mathrm{NP}$, trừ cột thứ ba. Cột đó cần giả thiết của @thm:barr-razborov-rudich.
:::

## Ba phép thử cho một chứng minh

Có người đưa cho bạn một chứng minh của $\mathrm{P} \neq \mathrm{NP}$. Các phép thử sau không đòi hỏi phải hiểu ý tưởng chính của nó (@fig:barr-tests).

1. *Phép thử lời sấm.* Cho mọi máy lời sấm $\mathrm{TQBF}$. Bây giờ kết quả sai, nên một dòng nào đó phải không còn đúng. Hãy tìm dòng đó. Nó dùng nhiều điều về một bước hơn là câu hỏi và câu trả lời của bước đó, giống như bảng cấu hình của Cook và Levin.
2. *Phép thử đa thức.* Cho các máy không tất định hỏi mở rộng đa tuyến tính $\tilde A$ của $A = \mathrm{TQBF}$, và các máy tất định chỉ hỏi $A$. Theo @thm:barr-algebrization, kết quả lại sai. Vậy phải có một dòng không còn đúng, và dòng đó không phải là việc thay một công thức bằng một đa thức.
3. *Phép thử bảng.* Nếu chứng minh chặn cỡ của mạch, hãy viết ra tính chất của các bảng chân trị mà nó dùng. Điều kiện nào của @def:barr-natural không thỏa mãn? Nếu cả ba điều kiện đều thỏa mãn, thì chứng minh sai, hoặc nó cũng chỉ ra rằng không có họ giả ngẫu nhiên nào như trong @thm:barr-razborov-rudich.

::: figure fig:barr-tests {fig=d14-barr-tests width=0.95}
Ba phép thử như một con đường. Một chứng minh rời con đường ở một trong hai phép thử đầu thì có một chỗ sai. Ở phép thử thứ ba, nó có một chỗ sai, hoặc nó bác bỏ giả thiết về các hàm giả ngẫu nhiên.
:::

Một chứng minh của $\mathrm{P} = \mathrm{NP}$ cũng có các phép thử. Với tập $B$ của @thm:phie-baker-gill-solovay, hoặc với cặp của Phần 1 của @thm:barr-algebrization, kết quả của nó sai. Phép thử thứ ba không áp dụng được, vì một chứng minh như vậy cho một thuật toán chứ không cho một cận dưới.

::: example ex:barr-test (Một phép thử cho một chứng minh ngắn)
“Một tập trong $\mathrm{NP}$ cần một phép đoán. Một máy tất định chạy trong thời gian đa thức chỉ ghé qua số cấu hình đa thức, nhưng có $2^{p(n)}$ phép đoán. Vì vậy với một đầu vào nào đó, máy bỏ lỡ phép đoán đúng, và $\mathrm{P} \neq \mathrm{NP}$.” Với lời sấm $\mathrm{TQBF}$, mỗi câu nghe vẫn đúng như trước, nhưng kết quả sai. Dòng không còn đúng là “máy bỏ lỡ phép đoán đúng”. Nó giả định rằng một máy phải ghé qua một phép đoán thì mới biết về phép đoán đó. Một câu hỏi tới $\mathrm{TQBF}$ nói về mọi phép đoán cùng một lúc, và có lẽ một thuật toán khéo léo cũng làm được như vậy.
:::

Một chứng minh vượt qua mọi phép thử vẫn có thể sai. Các phép thử chỉ tìm ra một số chỗ sai, nhưng chúng tìm ra nhanh.

::: check chk:barr-ways-around
1. Chứng minh của @cor:ckts-meyer chỉ ra: nếu $\mathrm{P} = \mathrm{NP}$, thì $\mathrm{EXP} \not\subseteq \mathrm{P/poly}$. Phát biểu này có đúng với mọi lời sấm không?
2. Có người chứng minh $\mathrm{P} \neq \mathrm{NP}$ bằng một tính chất mà chỉ một hàm trong $2^{2^{n/2}}$ hàm có. Chứng minh đó tránh được rào cản nào?
3. Vì sao phép thử thứ hai dùng $\mathrm{TQBF}$ chứ không dùng một lời sấm ngẫu nhiên?
:::
