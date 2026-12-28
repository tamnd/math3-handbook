---
title: "Đã đủ tốt chưa?"
source: content/D14-computational-complexity/12-hardness-of-approximation/01-inap-opening.md
source_hash: "6428d198"
translator: agent
reviewed_by: ""
---

Ba người, mỗi người có một bài toán quá khó đối với mình.

- Người thứ nhất xếp đồ vào túi. Mỗi đồ vật có một trọng lượng và một giá trị, và túi chỉ chứa được một trọng lượng cố định. Đây là [[knapsack-problem|bài toán cái túi]].
- Người thứ hai chia các đỉnh của một đồ thị thành hai phía. Càng nhiều cạnh nối hai phía càng tốt. Đây là [[max-cut|MAX-CUT]].
- Người thứ ba lập một lộ trình qua $n$ thành phố với các khoảng cách cho trước. Đây là [[travelling-salesman-problem|bài toán người du lịch]].

Mỗi bài toán có cùng một dạng quyết định: có một nghiệm với giá trị ít nhất là $k$, hoặc một lộ trình có độ dài nhiều nhất là $k$, hay không? Cả ba câu hỏi đều là $\mathrm{NP}$-đầy đủ (@cor:ckl-knapsack-partition và @cor:ckl-tsp cho cái túi và lộ trình, chứng minh của @thm:inap-apx-hard cho lát cắt). Vậy nếu $\mathrm{P} \neq \mathrm{NP}$, thì không ai trong ba người tìm được nghiệm tốt nhất bằng một phương pháp nhanh cho mọi đầu vào. Nếu chỉ xét các bài toán quyết định, thì ba bài toán trông như nhau.

Bây giờ ba người đòi hỏi ít hơn. Nghiệm không cần phải là tốt nhất, nhưng phải đi kèm một lời bảo đảm về giá trị của nghiệm.

*Cái túi.* Bạn nêu ra một sai số, chẳng hạn một phần trăm. Khi đó một thuật toán nhanh tìm được một cách xếp có giá trị ít nhất là $99$ phần trăm giá trị lớn nhất. Với một sai số nhỏ hơn, thuật toán cần nhiều thời gian hơn, nhưng mọi sai số $\varepsilon > 0$ đều có thể đạt được (@prop:inap-knapsack).

*Lát cắt.* Đạt một nửa số cạnh thì dễ: lần lượt đặt từng đỉnh vào phía cắt được nhiều hơn trong số các cạnh nối đỉnh ấy với những đỉnh đã đặt trước. Không lát cắt nào có nhiều cạnh hơn cả đồ thị, nên lát cắt này có ít nhất một nửa số cạnh của lát cắt tốt nhất. Mục 12.8 đạt tới $87.8$ phần trăm bằng các vectơ trên một mặt cầu. Nhưng có một con số nhỏ hơn $100$ phần trăm mà không thuật toán nhanh nào bảo đảm được nếu $\mathrm{P} \neq \mathrm{NP}$.

*Lộ trình.* Ở đây không thể bảo đảm được gì. Nếu các khoảng cách là tùy ý và $\mathrm{P} \neq \mathrm{NP}$, thì không thuật toán nhanh nào tìm được những lộ trình dài nhiều nhất gấp một trăm lần, hay gấp một triệu lần, độ dài ngắn nhất (@prop:inap-tsp).

@fig:inap-scale đặt các bài toán này và một số bài toán khác trên một đường thẳng. Con số cho biết đạt được bao nhiêu phần của giá trị tốt nhất. Với một bài toán mà giá trị nhỏ là tốt, ta chia theo chiều ngược lại: một lộ trình dài gấp hai lần độ dài ngắn nhất đạt được phần $\frac12$.

Điều gì tạo ra sự khác biệt? Tính $\mathrm{NP}$-đầy đủ chỉ nói về một bước: giá trị $k$ hay giá trị $k - 1$. Các phép quy dẫn thông thường chỉ giữ lại bước này. Một thuật toán sai lệch một phần trăm không nhìn thấy bước đó. Để loại trừ một thuật toán như vậy, ta cần một phép quy dẫn dẫn tới hai nhóm thể hiện với một khoảng cách rộng giữa các giá trị của chúng. [[pcp-theorem|Định lý PCP]] của Chương 11 cho một khoảng cách đầu tiên, với các công thức $3$-CNF (@cor:pcpg-max-three-sat). Trong chương này, ta chuyển khoảng cách từ bài toán này sang bài toán khác và làm cho khoảng cách rộng thêm trong quá trình đó.

::: check chk:inap-opening
1. Một thuật toán cho MAX-CUT luôn trả về một lát cắt có số cạnh ít nhất là $\frac{9}{10}$ số cạnh lớn nhất. Gọi $k$ là số cạnh lớn nhất này. Với những $k$ nào thì thuật toán chắc chắn tìm được một lát cắt tốt nhất?
2. Một thuật toán tìm được những lộ trình có độ dài nhiều nhất là hai lần độ dài ngắn nhất. Đó là phần nào của giá trị tối ưu trên đường thẳng của @fig:inap-scale?
3. Vì sao các câu trả lời cho câu hỏi “có một lộ trình có độ dài nhiều nhất là $k$ hay không?” với mọi $k$ cho ta độ dài của lộ trình tốt nhất?
:::
