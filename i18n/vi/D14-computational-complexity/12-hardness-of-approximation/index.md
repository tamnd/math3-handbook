---
title: "Tính khó xấp xỉ"
source: content/D14-computational-complexity/12-hardness-of-approximation/index.md
source_hash: "138d8456"
translator: agent
reviewed_by: ""
---

Một công ty phải chọn $30$ trong $1000$ địa điểm để đặt các cửa hàng của mình. Việc tìm cách chọn tốt nhất là $\mathrm{NP}$-khó. Công ty không cần cách chọn tốt nhất: một cách chọn đạt $99$ phần trăm giá trị tốt nhất là đủ, nếu có ai bảo đảm được điều đó. Với một số bài toán $\mathrm{NP}$-khó, một thuật toán nhanh có thể đưa ra mọi lời bảo đảm như vậy. Với những bài toán khác, thuật toán chỉ có thể bảo đảm tới một con số nhất định, và với một số bài toán thì không thể bảo đảm được gì, nếu $\mathrm{P} \neq \mathrm{NP}$. @fig:inap-scale cho thấy ví dụ của cả ba loại.

::: figure fig:inap-scale {fig=d14-inap-scale width=1}
Tám bài toán và phần của giá trị tối ưu. Các thanh đậm cho thấy phần mà một thuật toán của chương này hoặc của một cuốn sách trước đạt được. Các thanh gạch chéo cho thấy phần mà các kết quả của chương này loại trừ, nếu $\mathrm{P} \neq \mathrm{NP}$. Với ba bài toán cuối, mỗi phần cố định đều bị loại trừ. MAX-3SAT ở đây là cho các công thức có đúng ba literal trong mỗi mệnh đề tuyển, và giới hạn cho MAX-CUT là cho các đồ thị có cạnh song song. Một khoảng trống nghĩa là chương này không loại trừ gì ở chỗ đó.
:::

Trong Chương 11, định lý PCP cho một khoảng cách đối với các công thức $3$-CNF: có thể thỏa mãn mọi mệnh đề tuyển, hoặc luôn có một tỉ lệ cố định bị vi phạm. Chương này biến khoảng cách đó thành các giới hạn cho các thuật toán xấp xỉ, và chuyển khoảng cách sang các đồ thị, các trò chơi, các hệ tập hợp và các lát cắt. Với mỗi giới hạn, ta cũng tìm một thuật toán từ phía bên kia.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa tỉ số xấp xỉ và sơ đồ xấp xỉ, và đưa ra một sơ đồ cho bài toán cái túi;
- biến một khoảng cách thành một chứng minh rằng một tỉ số là không thể đạt được, và chuyển các khoảng cách bằng các phép quy dẫn;
- chứng minh rằng tập độc lập, phủ đỉnh và MAX-CUT không có sơ đồ nếu $\mathrm{P} \neq \mathrm{NP}$;
- mở rộng khoảng cách cho clique thành một lũy thừa của số đỉnh, bằng các hành trình trên một đồ thị giãn nở;
- dùng bài toán phủ nhãn để loại trừ mỗi tỉ số hằng số cho phủ tập hợp;
- suy ra các tỉ số $\frac78$, $\frac76$ và $\frac{16}{17}$ từ định lý Håstad;
- làm tròn các vectơ của một bài toán quy hoạch nửa xác định bằng một mặt phẳng ngẫu nhiên, và tính tỉ số $0.878$;
- phát biểu giả thuyết trò chơi duy nhất và nói được điều gì suy ra từ giả thuyết đó.

## Kiến thức cần có

Bạn cần khoảng cách của @cor:pcpg-max-three-sat, và để có khoảng cách này cần các kết quả của Chương 11, nhưng không cần các chứng minh của chúng. Từ Chương 5 bạn cần các đồ thị giãn nở: @cor:bppr-expander-every-size, @cor:bppr-edge-expansion và các trị riêng trong @sec:bppr-walks. Từ D12 Thuật toán bạn cần các phép quy dẫn (@def:npc-reduction), bảng của bài toán cái túi (@thm:dyp-knapsack) và quy tắc tham lam cho phủ tập hợp (@sec:grd-failures). Từ đại số tuyến tính bạn cần thương Rayleigh (@thm:rayleigh), và từ xác suất bạn cần bất đẳng thức Markov (@thm:markov-inequality) và phân phối chuẩn (@thm:normal-density-integrates).
