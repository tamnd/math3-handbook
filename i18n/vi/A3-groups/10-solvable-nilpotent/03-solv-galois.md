---
title: Vì sao có chữ giải được
source: content/A3-groups/10-solvable-nilpotent/03-solv-galois.md
source_hash: "5bb32f45"
translator: agent
reviewed_by: ""
---

Công thức nghiệm của phương trình bậc hai viết các nghiệm của $x^2 + bx + c$ bằng các phép toán $+$, $-$, $\times$, $\div$ và một căn bậc hai. Các công thức cùng loại, với căn bậc ba và căn bậc bốn, có cho các phương trình bậc 3 và bậc 4. Một nghiệm của một đa thức có hệ số hữu tỉ biểu diễn được bằng căn thức khi bạn có thể nhận được nó từ các số hữu tỉ bằng các phép toán này và bằng phép khai căn bậc $k$. Đa thức giải được bằng căn thức khi mọi nghiệm của nó đều biểu diễn được bằng căn thức. Tên của các nhóm trong chương này đến từ câu hỏi đó. Mục này phát biểu câu trả lời và chỉ ra một phương trình bậc năm không có công thức nghiệm. Tập A5 đưa ra các chứng minh.

## Nhóm Galois

Cho $f$ là một đa thức có hệ số hữu tỉ và có các nghiệm phân biệt $\alpha_1, \dots, \alpha_n$ trong $\mathbb{C}$. Nhóm Galois của $f$ là nhóm các hoán vị $\sigma$ của các nghiệm mà giữ nguyên mọi hệ thức đa thức có hệ số hữu tỉ: nếu $h(\alpha_1, \dots, \alpha_n) = 0$, thì $h(\alpha_{\sigma(1)}, \dots, \alpha_{\sigma(n)}) = 0$. Nó là một nhóm con của $S_n$. Với $x^2 - 2$ nó là toàn bộ $S_2$, vì phép đổi chỗ $\sqrt 2 \leftrightarrow -\sqrt 2$ giữ nguyên mọi hệ thức hữu tỉ. Với $x^2 - 4$ nó là tầm thường, vì hệ thức $\alpha_1 - 2 = 0$ đúng với nghiệm $\alpha_1 = 2$ và sai với $-2$.

Galois đã nối căn thức với nhóm. Một phép khai căn $\sqrt[k]{a}$ ứng với một bước có nhóm thương abel, và một công thức bằng căn thức là một chuỗi các bước như vậy. Tập A5 làm cho điều này chính xác và chứng minh định lý sau.

*Định lý Galois.* Một đa thức có hệ số hữu tỉ giải được bằng căn thức khi và chỉ khi nhóm Galois của nó giải được.

Theo @thm:solv-sn, các nhóm $S_2$, $S_3$ và $S_4$ giải được, và mọi nhóm con của chúng cũng vậy (@thm:solv-closure). Vậy mọi phương trình bậc không quá 4 đều giải được bằng căn thức, phù hợp với các công thức cổ điển. Với bậc 5, nhóm Galois có thể là $S_5$, một nhóm không giải được.

## Một phương trình bậc năm không có công thức nghiệm

Cho $f(x) = x^5 - 4x + 2$. Ta trình bày phần lập luận thuộc lý thuyết nhóm và phát biểu hai sự kiện của lý thuyết trường mà lập luận dùng đến.

*Đa thức này bất khả quy.* Ta dùng tiêu chuẩn Eisenstein. Cho $h$ là một đa thức có hệ số nguyên, và cho $p$ là một số nguyên tố chia hết mọi hệ số của $h$ trừ hệ số cao nhất. Nếu $p$ không chia hết hệ số cao nhất và $p^2$ không chia hết hạng tử tự do, thì $h$ không phân tích được trên $\mathbb{Q}$ thành các đa thức bậc thấp hơn. Với $f$ hãy lấy $p = 2$: nó chia hết $-4$ và $2$, và $4$ không chia hết $2$.

*Nó có đúng ba nghiệm thực.* Đạo hàm $f'(x) = 5x^4 - 4$ triệt tiêu tại $x = \pm (4/5)^{1/4} \approx \pm 0.9457$. Tại các điểm này $f(-0.9457) \approx 5.03 > 0$ và $f(0.9457) \approx -1.03 < 0$. Vì $f(x) \to -\infty$ khi $x \to -\infty$ và $f(x) \to \infty$ khi $x \to \infty$, đồ thị cắt trục một lần trước điểm cực đại, một lần giữa hai điểm tới hạn và một lần sau điểm cực tiểu, như @fig:solv-quintic-roots cho thấy. Hai nghiệm còn lại không thực, và chúng là liên hợp phức của nhau.

::: figure fig:solv-quintic-roots {fig=a3-solv-quintic-roots width=0.95}
Đa thức $x^5 - 4x + 2$. Bên trái: đồ thị của nó, với trục đứng được nén lại, cắt trục thực ba lần, gần $-1.5185$, $0.5085$ và $1.2436$. Bên phải: năm nghiệm trong mặt phẳng phức. Hai nghiệm không thực là $z \approx -0.1168 + 1.4384\,i$ và liên hợp $\bar z$ của nó, và phép liên hợp phức đổi chỗ chúng.
:::

*Nhóm Galois của nó là $S_5$.* Ta lấy hai sự kiện từ Tập A5. Thứ nhất, vì $f$ bất khả quy bậc 5, cấp của nhóm Galois $G$ của nó chia hết cho 5. Thứ hai, phép liên hợp phức biến nghiệm thành nghiệm và giữ nguyên mọi hệ thức hữu tỉ, nên nó cho một phần tử của $G$. Theo định lý Cauchy (@thm:act-cauchy), $G$ có một phần tử cấp 5, mà trong $S_5$ là một chu trình độ dài 5. Phép liên hợp phức giữ cố định ba nghiệm thực và đổi chỗ hai nghiệm còn lại, nên nó là một chuyển vị. Một chu trình độ dài 5 và một chuyển vị sinh ra $S_5$ (@exr:solv-generate-s5), nên $G = S_5$.

Theo @thm:solv-sn, $S_5$ không giải được. Theo định lý Galois, các nghiệm của $x^5 - 4x + 2$ không thể viết được bằng $+$, $-$, $\times$, $\div$ và căn thức, xuất phát từ các số hữu tỉ. Vật cản là nhóm đơn $A_5 = S_5'$, mà dãy dẫn xuất không thể vượt qua.

::: check chk:solv-galois
1. Hãy dùng tiêu chuẩn Eisenstein để chỉ ra rằng $x^5 - 6x + 3$ bất khả quy trên $\mathbb{Q}$.
2. $x^5 - 6x + 3$ có bao nhiêu nghiệm thực? Hãy dùng giá trị của đa thức tại các không điểm của đạo hàm của nó.
3. Vì sao nhóm Galois của một đa thức bậc 4 không bao giờ có thể là không giải được?
:::
