---
title: "Những gì đã biết về độ sâu nhỏ"
source: content/D14-computational-complexity/06-circuits/09-ckts-small-depth.md
source_hash: "85e50975"
translator: agent
reviewed_by: ""
---

Cuốn sách này không chứng minh cận dưới nào cho các mạch của $\mathrm{SAT}$ lớn hơn một hằng số nhân với $n$. Với những mạch yếu hơn thì có các cận dưới mạnh. Mục này phát biểu hai trong số đó. Cuốn sách về mạch và chứng minh (D24) chứng minh hai cận dưới này, và cuốn sách về hàm Boole (D9) có các công cụ từ giải tích Fourier.

## Hàm chẵn lẻ cần nhiều hơn độ sâu hằng số

Trong mục này, $\mathrm{AC}^0$ và $\mathrm{NC}^1$ cũng ký hiệu các lớp không có điều kiện về tính đều. Vậy các cận dưới đúng cho mọi họ mạch.

Trước hết, xét một tuyển của các hội, mỗi hội gồm các đầu vào và các phủ định của đầu vào. Một hội không chứa $x_i$ giữ nguyên giá trị nếu $x_i$ thay đổi, nhưng tính chẵn lẻ thì thay đổi. Vậy mỗi hội đúng với ít nhất một $x$ đều chứa cả $n$ biến, và chỉ đúng với một $x$. Vì thế hàm chẵn lẻ của $n \geq 1$ bit cần $2^{n-1}$ hội. Có thêm nhiều tầng thì tiết kiệm được nhiều, nhưng không đủ.

::: theorem thm:ckts-parity (Hàm chẵn lẻ không thuộc AC⁰) {lean="none: chỉ phát biểu; Mathlib chưa có mạch Boole"}
Cho $d \geq 2$, và cho phép các cổng $\neg$ và các cổng $\wedge$ và $\vee$ với số nút tùy ý. Có một hằng số $\varepsilon > 0$ sao cho với mọi $n$ đủ lớn, mỗi mạch có độ sâu $d$ cho hàm chẵn lẻ của $n$ bit có nhiều hơn $2^{\varepsilon n^{1/(d-1)}}$ cổng. Vậy hàm chẵn lẻ không thuộc $\mathrm{AC}^0$.
:::

M. Ajtai, cũng như M. Furst, J. Saxe và M. Sipser, chỉ ra rằng cỡ đa thức là không thể được [@ajtai1983; @furstsaxesipser1984]. Cận trong định lý là của J. Håstad [@hastad1986]. Ý tưởng là cố định ngẫu nhiên phần lớn các đầu vào. Khi đó, với xác suất cao, hai tầng dưới cùng trở nên đơn giản đến mức ta có thể đổi chỗ $\wedge$ và $\vee$ và gộp hai tầng. Sau $d - 2$ vòng, mạch gần như không còn lại gì, nhưng tính chẵn lẻ của các đầu vào còn lại vẫn là một hàm chẵn lẻ.

Vì hàm chẵn lẻ thuộc $\mathrm{NC}^1$, ta có $\mathrm{AC}^0 \neq \mathrm{NC}^1$. Với độ sâu $3$, cận trong định lý là $2^{\varepsilon \sqrt n}$. Trong một bản thảo ngày 23 tháng 9 năm 2026, OpenAI tuyên bố một tập trong $\mathrm{P}$ với một cận lớn hơn [@openai2026ao]. Vào ngày 25 tháng 12 năm 2026, tuyên bố này chưa qua phản biện. Theo tuyên bố, một tuyển của các hội của các tuyển cho tập này cần nhiều hơn $2^{c \sqrt n}$ cổng, với mỗi hằng số $c$ và mọi $n$ đủ lớn.

## Mạch không có phép phủ định

Một hàm là *đơn điệu* nếu việc đổi một đầu vào từ $0$ thành $1$ không bao giờ đổi giá trị của hàm từ $1$ thành $0$. Các hàm được tính bởi những mạch chỉ có cổng $\wedge$ và $\vee$ chính là các hàm đơn điệu. Câu hỏi “đồ thị này có một clique gồm $k$ đỉnh không” là đơn điệu theo các cạnh.

::: theorem thm:ckts-clique (Razborov) {lean="none: chỉ phát biểu; Mathlib chưa có mạch Boole"}
Có các số $k(n)$ và một hằng số $c > 0$ với tính chất sau. Cho $n$ đủ lớn, và cho một mạch chỉ có các cổng $\wedge$ và $\vee$ quyết định xem một đồ thị có $n$ đỉnh có một clique gồm $k(n)$ đỉnh hay không. Khi đó mạch này có nhiều hơn $n^{c \log n}$ cổng.
:::

A. A. Razborov chứng minh định lý này vào năm 1985 [@razborov1985]. Nếu điều tương tự cũng đúng cho các mạch có phép phủ định, thì sẽ suy ra $\mathrm{P} \neq \mathrm{NP}$. Nhưng các phép phủ định có giúp ích. Phương pháp của Razborov còn cho một cận dưới lớn hơn mọi đa thức cho bài toán về các cặp ghép hoàn hảo trong đồ thị hai phía, mặc dù bài toán này có một thuật toán chạy trong thời gian đa thức [@razborov1985a]. Vậy không thể chuyển định lý này sang trường hợp các mạch bất kỳ.

## Bức tranh toàn cảnh

@fig:ckts-classes cho thấy các lớp của chương này:
$$ \mathrm{AC}^0 \subseteq \mathrm{NC}^1 \subseteq \mathrm{L} \subseteq \mathrm{NL} \subseteq \mathrm{AC}^1 \subseteq \mathrm{NC}^2 \subseteq \mathrm{NC} \subseteq \mathrm{P} \subseteq \mathrm{BPP} \subseteq \mathrm{P/poly} . $$ {#eq:ckts-chain}
Ở đây mọi lớp, trừ lớp cuối cùng, là các lớp đều. Quan hệ bao hàm đầu tiên là thực sự theo @thm:ckts-parity. Quan hệ cuối cùng là thực sự vì có các tập không quyết định được trong $\mathrm{P/poly}$ (@prop:ckts-tally). Với mỗi quan hệ bao hàm từ $\mathrm{NC}^1$ đến $\mathrm{BPP}$, cuốn sách này không quyết định quan hệ đó có là thực sự hay không.

::: figure fig:ckts-classes {fig=d14-ckts-classes width=0.95}
Dãy bao hàm @eq:ckts-chain. Hai dấu $\neq$ đánh dấu các quan hệ bao hàm là thực sự theo @thm:ckts-parity và @prop:ckts-tally.
:::

::: check chk:ckts-small-depth
1. Đưa ra một mạch có độ sâu $2$ cho hàm chẵn lẻ của $3$ bit, trong đó các phủ định của đầu vào là miễn phí. Mạch này có bao nhiêu hội?
2. Chỉ ra rằng một mạch chỉ có các cổng $\wedge$ và $\vee$ tính một hàm đơn điệu.
3. Quan hệ bao hàm nào của @eq:ckts-chain sẽ là thực sự nếu $\mathrm{CVP} \notin \mathrm{NC}$?
:::
