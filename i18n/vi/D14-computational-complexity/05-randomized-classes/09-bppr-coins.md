---
title: "Các đồng xu có giúp được gì không?"
source: content/D14-computational-complexity/05-randomized-classes/09-bppr-coins.md
source_hash: "f15c55c8"
translator: agent
reviewed_by: ""
---

Phép kiểm tra Freivalds tung $n$ đồng xu, còn hành trình của @thm:bppr-walk tung nhiều hơn $n^4$ đồng xu. Cần bao nhiêu trong số đó? [[derandomization|**Khử ngẫu nhiên**]] là việc tìm cách thay các đồng xu của một máy bằng một tính toán tất định mà không mất nhiều thời gian. Khi có ít đồng xu, việc này dễ.

::: proposition prop:bppr-log-coins (Một máy có ít đồng xu) {lean="none: Mathlib chưa có các máy tung đồng xu"}
Cho $c \geq 1$ là một số nguyên. Cho $A$ là một tập thuộc $\mathrm{BPP}$ hoặc thuộc $\mathrm{PP}$, và có một máy như trong @def:bppr-classes tung không quá $c \log n + c$ đồng xu trên mỗi nhánh, với các đầu vào có độ dài $n \geq 1$. Khi đó $A \in \mathrm{P}$.
:::

::: proof
Một bước của máy $M$ tung một đồng xu nếu ở bước đó $\delta_0 \neq \delta_1$. Gọi $L$ là số nguyên lớn nhất không vượt quá $c \log n + c$. Một máy tất định duyệt mọi từ $w \in \{0, 1\}^L$. Với mỗi $w$, máy này chạy $M$ trên $x$ và dùng chữ cái tiếp theo của $w$ ở mỗi bước có tung đồng xu. Máy này đếm các từ $w$ mà với từ đó $M$ chấp nhận.

Một nhánh có $j$ đồng xu có xác suất $2^{-j}$, và là nhánh của đúng $2^{L - j}$ từ $w$. Vậy số từ $w$ đếm được, chia cho $2^L$, là xác suất để $M$ chấp nhận $x$. Máy tất định chấp nhận nếu xác suất này lớn hơn $\frac12$. Có không quá $2^c n^c$ từ, và mỗi lần chạy mất thời gian đa thức.
:::

Vậy chỉ cần dùng ít đồng xu là đủ. Một máy cần một từ dài $r$ có thể lấy từ đó từ một từ ngẫu nhiên ngắn, gọi là *hạt giống*, nếu từ dài vẫn đủ tốt cho máy.

::: example ex:bppr-few-coins (Phép kiểm tra Freivalds với ít đồng xu)
Gọi $2^\tau$ là lũy thừa của hai thỏa mãn $2n \leq 2^\tau < 4n$. Chọn một số $a$ trong $\{0, \dots, 2^\tau - 1\}$ bằng $\tau$ đồng xu, và kiểm tra với $r = (1, a, a^2, \dots, a^{n - 1})$. Nếu $D = AB - C$ có một hàng khác $0$, thì phần tử của $Dr$ ứng với hàng này là một đa thức khác $0$ theo $a$, có bậc không vượt quá $n - 1$. Đa thức này có không quá $n - 1$ nghiệm. Vậy phép kiểm tra bỏ sót lỗi với xác suất nhỏ hơn $\frac12$.

Với $n = 1000$, ta cần $11$ đồng xu thay cho $1000$. Cái giá phải trả là các lũy thừa của $a$ có nhiều chữ số.
:::

Ở đây hạt giống dùng được vì ta biết phép kiểm tra làm gì với $r$. Với toàn bộ $\mathrm{BPP}$, trước hết ta cố định một đa thức $q$ chặn đồng hồ của máy. Ta muốn có một hàm kéo dài các hạt giống có độ dài $O(\log n)$ thành các từ có độ dài $q(n)$ trong thời gian đa thức. Ta đòi hỏi rằng *không* máy nào với đồng hồ $q$ phân biệt được các từ này với các từ ngẫu nhiên. Hàm này có thể cần nhiều thời gian hơn $q$: một máy có đủ thời gian có thể duyệt mọi hạt giống, và máy đó thấy sự khác biệt. Giả sử xác suất chấp nhận thay đổi không quá $\frac{1}{10}$ trên mỗi đầu vào. Khi đó sai số $\frac13$ trở thành sai số không vượt quá $\frac13 + \frac1{10} < \frac12$. Vậy máy dùng các hạt giống ngắn vẫn chấp nhận một từ với xác suất lớn hơn $\frac12$ khi và chỉ khi từ đó thuộc tập, và @prop:bppr-log-coins áp dụng được theo dạng cho $\mathrm{PP}$. Một hàm như vậy được gọi là một *bộ sinh giả ngẫu nhiên*. Chương 6 định nghĩa các mạch mà ta đòi hỏi không phân biệt được hai loại từ này, và cho thấy những hàm khó nào cho một bộ sinh. Kết quả ấy gợi ý rằng $\mathrm{BPP} = \mathrm{P}$.

## Vì sao khó có một chứng minh

Ta có thể hy vọng có một chứng minh rằng $\mathrm{BPP} = \mathrm{P}$ mà không cần các hàm khó. V. Kabanets và R. Impagliazzo chứng minh rằng không thể có một chứng minh như vậy [@kabanetsimpagliazzo2004, Định lý 4.1]. Ngay cả với riêng bài toán $\mathrm{PIT}$, một thuật toán nhanh cho một cận dưới đối với các mạch.

Chúng tôi phát biểu định lý của hai tác giả bằng lời. Một tập *có các mạch với kích thước đa thức* nếu với mỗi $n$, có một mạch gồm các cổng “và”, “hoặc” và “phủ định” quyết định tập đó trên các đầu vào có độ dài $n$. Kích thước của mạch này phải là đa thức theo $n$. Chương 6 gọi lớp các tập này là $\mathrm{P/poly}$. *Vĩnh thức* của một ma trận $n \times n$ là tổng $\sum_\pi x_{1 \pi(1)} \cdots x_{n \pi(n)}$ trên mọi hoán vị $\pi$. Vĩnh thức là định thức không có dấu. Điều kiện thứ ba nói về $\mathrm{PIT}$ như trong @def:bppr-pit, với các mạch trên các số nguyên không có phép chia.

::: theorem thm:bppr-kabanets-impagliazzo (Kabanets và Impagliazzo) {lean="none: chỉ phát biểu; Mathlib chưa có các lớp này và chưa có các mạch"}
Ít nhất một trong ba phát biểu sau là sai.

1. Mỗi tập thuộc $\mathrm{NEXP}$ có các mạch với kích thước đa thức.
2. Với mỗi $n$, vĩnh thức của các ma trận $n \times n$ có một mạch số học trên $\mathbb{Q}$ với kích thước đa thức theo $n$, trong đó cho phép các phép chia.
3. Ta có $\mathrm{PIT} \in \mathrm{NTIME}(2^{n^\varepsilon})$ với mỗi $\varepsilon > 0$.
:::

Chúng tôi không chứng minh định lý này. Nếu $\mathrm{BPP} = \mathrm{P}$, thì $\mathrm{PIT} \in \mathrm{P}$ theo @thm:bppr-pit, nên phát biểu 3 đúng. Khi đó phát biểu 1 hoặc phát biểu 2 sai. Vậy một chứng minh rằng $\mathrm{BPP} = \mathrm{P}$ cũng là một chứng minh rằng một tập nào đó thuộc $\mathrm{NEXP}$ không có các mạch nhỏ, hoặc vĩnh thức không có các mạch nhỏ. Trong nhiều thập kỷ, các cận dưới loại này rất khó tìm.

Trong một bản thảo ngày 24 tháng 11 năm 2026, OpenAI tuyên bố một cận dưới cho các mạch số học của vĩnh thức, lớn hơn mọi đa thức, trên mỗi trường có đặc số khác $2$ [@openai2026ap]. Vào ngày 25 tháng 12 năm 2026, tuyên bố này chưa qua phản biện. Nếu tuyên bố này đúng, thì phát biểu 2 sai, và định lý trên không còn cản đường một chứng minh.

## Những câu hỏi còn mở

Vào ngày 25 tháng 12 năm 2026, các câu hỏi sau còn mở.

- Đẳng thức $\mathrm{BPP} = \mathrm{P}$ có đúng không? Ngay cả việc $\mathrm{BPP} \neq \mathrm{NEXP}$ có đúng hay không cũng chưa ai biết.
- Quan hệ $\mathrm{BPP} \subseteq \mathrm{NP}$ có đúng không? Theo @thm:bppr-sigma-two, câu trả lời là “có” nếu $\mathrm{P} = \mathrm{NP}$.
- Quan hệ $\mathrm{NP} \subseteq \mathrm{BPP}$ có đúng không? Nếu đúng thì $\mathrm{NP} = \mathrm{RP}$ (@exr:bppr-np-in-bpp).
- Lớp $\mathrm{BPP}$ có một tập đầy đủ đối với $\leq_p$ không?

Phần lớn các chuyên gia cho rằng các đồng xu chỉ tiết kiệm được một thừa số đa thức về thời gian: câu trả lời cho hai câu hỏi đầu là “có”, và câu trả lời cho câu hỏi thứ ba là “không”.

::: check chk:bppr-coins
1. Một máy cho $A \in \mathrm{RP}$ tung không quá $3 \log n$ đồng xu. Máy tất định của @prop:bppr-log-coins cần bao nhiêu lần chạy?
2. Một máy tung $(\log n)^2$ đồng xu và cần thời gian $n^2$. Bạn được cận nào cho thời gian của một máy tất định?
3. Giả sử $\mathrm{PIT} \in \mathrm{P}$ được chứng minh. Từ đó có suy ra $\mathrm{BPP} = \mathrm{P}$ không?
:::
