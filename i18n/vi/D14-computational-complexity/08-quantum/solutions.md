---
title: "Lời giải"
source: content/D14-computational-complexity/08-quantum/solutions.md
source_hash: "53766781"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bqpc-opening
1. Điểm cuối $0$ có $\frac12 - \frac12 = 0$, và điểm cuối $1$ có $\frac12 + \frac12 = 1$. Trong tổng thứ hai, đường đi $1 \to 1 \to 1$ có hai dấu âm.
2. Có $8$ đường đi. Sau hai bước, biên độ tại $0$ là $1$. Vậy bước thứ ba cho $\frac{1}{\sqrt2}$ ở cả hai điểm cuối, và các xác suất là $\frac12$.
3. Cả hai điểm cuối nhận biên độ $1$. Các bình phương có tổng là $2$, và đây không phải là một phân phối xác suất.
:::

::: answer chk:bqpc-qubits
1. Kết quả $0$ có xác suất $\frac{4 + 1}{10} = \frac12$, và kết quả $1$ cũng vậy. Sau kết quả $1$, trạng thái là $\frac{1}{\sqrt5} (\lvert 01 \rangle + 2 \lvert 11 \rangle)$.
2. Không. Nó là $\lvert 0 \rangle \cdot \frac{1}{\sqrt2} (\lvert 0 \rangle - \lvert 1 \rangle)$.
3. Không có gì. Ở đây $s = 0$, và phương trình $s = s^2 t$ đúng với mỗi $t$. Với các trạng thái cơ sở, một phép sao chép là có thể, với $\lvert g \rangle$ và $\lvert h \rangle$ bất kỳ.
:::

::: answer chk:bqpc-circuits
1. Các cổng Hadamard cho $\frac12 (\lvert 00 \rangle + \lvert 01 \rangle + \lvert 10 \rangle + \lvert 11 \rangle)$. Cổng NOT có điều khiển đổi chỗ $10$ và $11$, và hai từ này có biên độ bằng nhau, nên trạng thái không đổi. Nó là tích của $\frac{1}{\sqrt2} (\lvert 0 \rangle + \lvert 1 \rangle)$ với chính nó, nên nó không vướng víu.
2. Ta có $a \vee b = a \oplus b \oplus ab$. Vậy cần ba cổng, với các qubit đầu $(a, e)$, $(b, e)$ và $(a, b)$.
3. Với $y = 0$, ta có $\frac{1}{\sqrt2} (\lvert 00 \rangle \lvert 0 \rangle \lvert 0 \rangle + \lvert 11 \rangle \lvert 1 \rangle \lvert 1 \rangle) \lvert 11 \rangle$, trong đó thừa số thứ ba là qubit làm việc. Với phần cuối, qubit làm việc là $\lvert 0 \rangle$ trong cả hai số hạng, và ta có thể viết nó thành một thừa số riêng.
:::

::: answer chk:bqpc-class
1. Từ trạng thái $\lvert 0^w \rangle \lvert 11 \rangle$, mạch phải cho $1$ với xác suất ít nhất là $\frac23$. Ví dụ, $Q_0$ không có cổng nào, và qubit đầu ra là một trong hai qubit bắt đầu bằng $1$.
2. Các trạng thái sai khác nhau không quá $1000 \cdot 10^{-6} = 10^{-3}$. Vậy xác suất thay đổi không quá $2 \cdot 10^{-3}$.
3. Với $n \geq 1$, đặt $w = 0$, và cho qubit đầu ra là qubit thứ nhất của $x$. Với $n = 0$, từ rỗng không thuộc tập. Lấy $w = 1$, và cho qubit làm việc là qubit đầu ra.
:::

::: answer chk:bqpc-simulation
1. Các điểm cuối có chữ cái thứ ba là $1$ là $011$ và $111$, mỗi điểm có một đường đi. Vậy $E = 2$, $O = 0$, và xác suất là $\frac28 = \frac14$.
2. Trước đó, $h = 0$, $E = 1$ và $O = 0$. Sau đó, $h = 1$. Hai đường đi có các điểm cuối khác nhau, vì chúng khác nhau tại qubit mới, nên $E = 2$ và $O = 0$. Xác suất là $\frac22 = 1$ trong cả hai trường hợp.
3. Chỉ ở cuối: số thứ nhất lớn hơn $\frac12$, và số thứ hai thì không.
:::

::: answer chk:bqpc-simon
1. Các từ có $y_1 + y_2 + y_3$ chẵn: $000$, $011$, $101$ và $110$.
2. Hàm không thay đổi, nên thuật toán đã biết câu trả lời. Nó có thể giữ câu trả lời trong một bảng và hỏi một từ mới thay vào đó.
3. Các mạch phải quyết định mỗi $1^n$ với sai số không quá $\frac13$. Với một hàm không có lời hứa, xác suất của câu trả lời có thể nằm giữa $\frac13$ và $\frac23$. Khi đó các mạch này sẽ không cho thấy $L \in \mathrm{BQP}^A$.
:::

::: answer chk:bqpc-search
1. Câu hỏi đổi $0, 0, 0, 1$ thành $0, 0, 0, -1$, với giá trị trung bình $-\frac14$. Phép phản xạ cho $-\frac12, -\frac12, -\frac12, \frac12$. Vậy xác suất là $\frac14$.
2. Ở bước từ tổng đến một $x$. Các trọng số $w_i(x)$ thuộc về lần chạy không có dấu, nên chúng được cố định trước khi ta chọn $x$. Ta lấy một $x$ có số hạng không vượt quá giá trị trung bình.
3. $T \geq \frac{1}{12} \cdot 2^{20} = 87\,381.3\ldots$, nên cần ít nhất $87\,382$ câu hỏi.
:::

::: answer chk:bqpc-beyond
1. Các số hạng với $x = 0$ là $1$ và $-1$. Các số hạng với $x = 1$ là $1$ và $(-1) \cdot (-1) = 1$. Vậy $\Phi(f, g) = 2 / 2^{3/2} = \frac{1}{\sqrt2}$, và xác suất là $\frac12 (1 + \frac{1}{\sqrt2}) = 0.853\ldots$
2. Máy đoán hai từ khác nhau $x$ và $x'$, hỏi $f(x)$ và $f(x')$, và chấp nhận nếu chúng bằng nhau.
3. $\mathrm{P}^A = \mathrm{PSPACE}$, và mỗi tập trong $\mathrm{PSPACE}$ có một phép quy dẫn $h$ về $\mathrm{TQBF}$. Một mạch gồm các cổng Toffoli tính các chữ cái của $h(x)$ và độ dài của nó. Độ dài phụ thuộc vào $x$, nhưng một cổng có một số qubit cố định. Vậy với mỗi độ dài có thể có $k$, mạch hỏi $k$ chữ cái đầu, và nó lấy câu trả lời ứng với $k$ đúng.
:::

::: answer chk:bqpc-link-unitary
1. Ở đây $A = 0$ và $B = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Vậy
$$ \widetilde Y = \begin{pmatrix} 0 & 0 & 0 & 1 \\ 0 & 0 & -1 & 0 \\ 0 & -1 & 0 & 0 \\ 1 & 0 & 0 & 0 \end{pmatrix} . $$
2. Từ $\mathrm{i} (\lvert a \rangle + \mathrm{i} \lvert b \rangle) = - \lvert b \rangle + \mathrm{i} \lvert a \rangle$, ta có $\lvert \widetilde \varphi \rangle = - \lvert 0 \rangle \lvert b \rangle + \lvert 1 \rangle \lvert a \rangle$. Xác suất của $x$ là $b_x^2 + a_x^2$ như trước, nên một phép đo không cho thấy thừa số đó.
:::

## Bài tập

::: solution exr:bqpc-hadamard
Tích $\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}^2$ là $2 I$, nên $H H = I$. Cổng $X$ đổi chỗ các hàng của $H$: $X H = \frac{1}{\sqrt2} \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$. Khi đó
$$ H X H = \tfrac12 \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} = Z . $$
Nếu ta nhân hai vế của phương trình này với $H$ ở cả hai phía, ta có $X = H Z H$.
:::

::: solution exr:bqpc-measure
(a) Kết quả $0$ có xác suất $\frac{1 + 4}{6} = \frac56$ và để lại $\frac{1}{\sqrt5} (\lvert 00 \rangle + 2 \lvert 01 \rangle)$. Kết quả $1$ có xác suất $\frac16$ và để lại $- \lvert 10 \rangle$.

(b) Kết quả $0$ có xác suất $\frac{1 + 1}{6} = \frac13$ và để lại $\frac{1}{\sqrt2} (\lvert 00 \rangle - \lvert 10 \rangle)$. Kết quả $1$ có xác suất $\frac46 = \frac23$ và để lại $\lvert 01 \rangle$.
:::

::: solution exr:bqpc-product
(a) $\frac{1}{\sqrt2} (\lvert 0 \rangle + \lvert 1 \rangle) \cdot \frac{1}{\sqrt2} (\lvert 0 \rangle - \lvert 1 \rangle)$.

(b) Nếu $a_{xy} = b_x c_y$, thì cả hai vế đều là $b_0 b_1 c_0 c_1$. Bây giờ cho $a_{00} a_{11} = a_{01} a_{10}$. Ma trận có các hàng $(a_{00}, a_{01})$ và $(a_{10}, a_{11})$ có định thức $0$, và nó khác $0$. Vậy cả hai hàng là bội của một vectơ $(c_0, c_1)$ có độ dài $1$, với các thừa số $b_0$ và $b_1$. Khi đó $a_{xy} = b_x c_y$, và $1 = \sum a_{xy}^2 = b_0^2 + b_1^2$. Vậy $(b_0, b_1)$ cũng là một trạng thái.
:::

::: solution exr:bqpc-cnot
Áp dụng $H$ cho qubit thứ hai, rồi cổng đổi dấu có điều khiển, rồi $H$ cho qubit thứ hai. Nếu chữ cái thứ nhất là $0$, qubit thứ hai nhận $H H = I$. Nếu nó là $1$, qubit thứ hai nhận $H Z H = X$ (@exr:bqpc-hadamard). Đây là cổng NOT có điều khiển.
:::

::: solution exr:bqpc-and
Gọi $w_1, \dots, w_{n-2}$ là các qubit làm việc, và viết $(a, b \to c)$ cho một cổng Toffoli lật $c$.

(a) Áp dụng $(x_1, x_2 \to w_1)$ rồi $(x_{i+1}, w_{i-1} \to w_i)$ với $i = 2, \dots, n - 2$. Bây giờ $w_i = x_1 \cdots x_{i+1}$. Áp dụng $(x_n, w_{n-2} \to y)$, rồi $n - 2$ cổng đầu theo thứ tự ngược lại. Đó là $2 (n-2) + 1 = 2n - 3$ cổng.

(b) Gọi $D$ là mạch sau gồm $2 (n - 2) - 1$ cổng: $(x_{i+1}, w_{i-1} \to w_i)$ với $i = n - 2, \dots, 2$, rồi $(x_1, x_2 \to w_1)$, rồi $(x_{i+1}, w_{i-1} \to w_i)$ với $i = 2, \dots, n - 2$. Ta khẳng định rằng $D$ cộng $x_1 \cdots x_{i+1}$ vào $w_i$ với mỗi $i$. Với $i = 1$, đây là cổng ở giữa. Với $i \geq 2$, qubit $w_i$ nhận $x_{i+1}$ nhân với giá trị cũ và $x_{i+1}$ nhân với giá trị mới của $w_{i-1}$. Tổng của chúng môđun $2$ là $x_{i+1}$ nhân với $x_1 \cdots x_i$, theo quy nạp.

Mạch áp dụng $(x_n, w_{n-2} \to y)$, $D$, lại cổng đó, và lại $D$. Qubit $y$ nhận $x_n$ nhân với tổng của giá trị cũ và giá trị mới của $w_{n-2}$, và đó là $x_1 \cdots x_n$. Lần $D$ thứ hai cộng lại cùng các từ và khôi phục các qubit làm việc. Số cổng là $2 + 2 (2n - 5) = 4 (n - 2)$. Phép kiểm thử `TestBorrowed` của gói Go của ta chạy các mạch này trên mọi từ với $3 \leq n \leq 6$.

(c) Gọi $g$ là qubit làm việc và $m = \lceil \frac n2 \rceil$. Cho $C_1$ cộng $x_1 \cdots x_m$ vào $g$, và cho $C_2$ cộng $x_{m+1} \cdots x_n \, g$ vào $y$. Mạch là $C_2, C_1, C_2, C_1$. Qubit $y$ nhận $x_{m+1} \cdots x_n$ nhân với tổng của giá trị cũ và giá trị mới của $g$, và đó là $x_1 \cdots x_n$. Lần $C_1$ thứ hai khôi phục $g$.

Ta dựng $C_1$ và $C_2$ như trong (b). $C_1$ có $m \geq 3$ thừa số và cần $m - 2$ qubit làm việc. $n - m + 1$ qubit $x_{m+1}, \dots, x_n, y$ đang rảnh và là đủ. $C_2$ có $n - m + 1 \geq 3$ thừa số và cần $n - m - 1$ qubit làm việc. $m$ qubit $x_1, \dots, x_m$ là đủ. Số cổng là $2 \cdot 4 (m - 2) + 2 \cdot 4 (n - m - 1) = 8 (n - 3)$.
:::

::: solution exr:bqpc-closure
(a) Gọi $Q_n$ là mạch cho $A$. Lấy thêm hai qubit làm việc. Trước hết dùng hai cổng Toffoli để làm chúng thành $1$, từ hai số một của trạng thái bắt đầu. Không cổng nào của $Q_n$ chạm tới chúng. Sau đó chạy $Q_n$. Một cổng Toffoli cuối cùng với hai qubit này lật qubit đầu ra. Vậy xác suất của kết quả $1$ đổi từ $p$ thành $1 - p$.

(b) Theo @prop:bqpc-amplify, lấy các mạch cho $A$ và $B$ có sai số không quá $2^{-3}$. Như trong chứng minh của mệnh đề đó, chạy cả hai trên các qubit riêng biệt, mỗi mạch với bản sao $x$ của riêng nó. Một cổng Toffoli ghi tích của hai đầu ra vào một qubit mới, là đầu ra. Nếu câu trả lời sai, một trong hai đầu ra sai. Điều này có xác suất không quá $\frac18 + \frac18 < \frac13$.
:::

::: solution exr:bqpc-subroutine
Một mạch không có câu hỏi cho thấy $\mathrm{BQP} \subseteq \mathrm{BQP}^B$. Với bao hàm kia, cho $A \in \mathrm{BQP}^B$. Chứng minh của @prop:bqpc-amplify cũng đúng khi có câu hỏi, nên cho $Q_n$ là các mạch cho $A$ có sai số không quá $\frac18$. Gọi $T \geq 1$ là một cận cho số câu hỏi trong $Q_n$, là đa thức theo $n$.

*Phép thay thế.* Gọi $R_k$ là mạch cho $B$ và các từ có độ dài $k$, có sai số không quá $\varepsilon = 4^{-q}$, trong đó $q$ được chọn dưới đây. Theo chứng minh của @prop:bqpc-amplify, một máy viết ra nó từ $1^k$ và $1^q$ trong thời gian đa thức: nó lấy $36 q$ bản sao. Thay một câu hỏi $\lvert u \rangle \lvert b \rangle$ đến $B$ với $|u| = k$ như sau. Sao chép $u$ vào $k$ số không. Chạy $R_k$ trên bản sao và trên các qubit mới $\lvert 0^w \rangle \lvert 11 \rangle$. Cộng qubit đầu ra vào $b$ bằng một cổng NOT có điều khiển. Chạy $R_k^{-1}$, và xóa bản sao. Toàn bộ việc này là một mạch $V$ có cỡ đa thức.

*Sai số cho một câu hỏi.* Cho các qubit thêm ở trạng thái bắt đầu của chúng. Với một từ $u$, lần chạy của $R_k$ cho một trạng thái $\lvert r_u \rangle + \lvert s_u \rangle$, trong đó $\lvert r_u \rangle$ có các từ có chữ cái đầu ra đúng, và $\lvert s_u \rangle$ có các từ khác. Bình phương độ dài của $\lvert s_u \rangle$ không quá $\varepsilon$. Nếu chữ cái đầu ra luôn đúng, thì $R_k^{-1}$ và việc xóa bản sao sẽ cho đúng trạng thái sau một câu hỏi. Vậy gọi $U$ là ánh xạ cộng $B(u)$ vào $b$ giữa $R_k$ và $R_k^{-1}$. Với một trạng thái $\sum c_{u,b,z} \lvert u \rangle \lvert b \rangle \lvert z \rangle$, trong đó $z$ là từ của các qubit khác, hiệu giữa hai cách là tổng của các vectơ
$$ \lvert u \rangle \, \lvert z \rangle \, \lvert s_u \rangle \sum_b c_{u,b,z} \bigl( \lvert b \oplus B(u) \oplus 1 \rangle - \lvert b \oplus B(u) \rangle \bigr) . $$
Với các cặp $(u, z)$ khác nhau, các vectơ này trực giao. Ở đây ta cần $u$ vẫn ở chỗ của nó, và đó là lý do của bản sao. Tổng cuối cùng có độ dài không quá $2 \sqrt{c_{u,0,z}^2 + c_{u,1,z}^2}$. Vậy toàn bộ hiệu có độ dài không quá $2 \sqrt \varepsilon = 2^{1-q}$.

*Mọi câu hỏi.* Như trong chứng minh của @lem:bqpc-errors, ta thay lần lượt từng câu hỏi. Trước mỗi lần thay, trạng thái đến từ các câu hỏi thật, nên các qubit thêm ở trạng thái bắt đầu của chúng. Hai trạng thái cuối cùng có hiệu với độ dài không quá $T \, 2^{1 - q}$, và xác suất chấp nhận thay đổi không quá $T \, 2^{2 - q}$. Với $2^q \geq 32 T$, số này không quá $\frac18$. Sai số bây giờ không quá $\frac14$, nên $A \in \mathrm{BQP}$.
:::

::: solution exr:bqpc-deutsch-jozsa
(a) Bắt đầu với $\lvert 0^n \rangle$, áp dụng $H$ cho mỗi qubit, hỏi, áp dụng $H$ cho mỗi qubit, và đo. Theo @eq:bqpc-hadamard-all, từ $0^n$ có biên độ $2^{-n} \sum_x (-1)^{f(x)}$. Biên độ này là $\pm 1$ nếu $f$ là hàm hằng, và là $0$ trong trường hợp kia. Vậy trả lời "hằng" khi và chỉ khi kết quả là $0^n$.

(b) Sau $2^{n-1} + 1$ câu hỏi khác nhau, hai câu trả lời khác nhau cho thấy trường hợp thứ hai, và các câu trả lời bằng nhau cho thấy trường hợp thứ nhất. Sau $2^{n-1}$ câu trả lời bằng nhau, cả hai trường hợp đều có thể. Vậy một thuật toán tất định không thể dừng sớm hơn với một hàm hằng.

(c) Hỏi ba từ ngẫu nhiên độc lập, và trả lời "hằng" khi và chỉ khi ba câu trả lời bằng nhau. Với một $f$ hằng, câu trả lời này đúng. Trong trường hợp kia, mỗi câu trả lời là một đồng xu cân đối, và ba câu trả lời bằng nhau với xác suất $2 \cdot \frac18 = \frac14$.
:::

::: solution exr:bqpc-bernstein-vazirani
(a) Dùng mạch của @exr:bqpc-deutsch-jozsa. Biên độ của $y$ là $2^{-n} \sum_x (-1)^{s \cdot x + x \cdot y} = 2^{-n} \sum_x (-1)^{x \cdot (s \oplus y)}$. Biên độ này là $1$ với $y = s$, nên kết quả là $s$.

(b) Cố định các đồng xu. Bây giờ thuật toán là tất định, và nó nhận một trong không quá $2^q$ dãy câu trả lời. Vậy nó cho không quá $2^q$ kết quả khác nhau, và nó đúng với không quá $2^q$ trong $2^n$ từ $s$. Với một $s$ có phân phối đều, nó đúng với xác suất không quá $2^{q-n}$. Điều này cũng đúng với các đồng xu ngẫu nhiên. Vậy có một $s$ mà xác suất không quá $2^{q-n}$.
:::

::: solution exr:bqpc-no-message
Gọi $a_{uv}$ là các biên độ, với $u$ cho Alice và $v$ cho Bob. Kết quả $v$ của Bob có xác suất $\sum_u a_{uv}^2$. Đó là bình phương độ dài của vectơ $(a_{uv})_u$.

(a) Ma trận $U$ của Alice thay vectơ này bằng $U (a_{uv})_u$, với mỗi $v$. Độ dài không đổi.

(b) Alice nhận $u$ với xác suất $p(u)$. Sau đó Bob nhận $v$ với xác suất $a_{uv}^2 / p(u)$. Tổng các tích theo mọi $u$ có $p(u) > 0$ là $\sum_u a_{uv}^2$, vì $a_{uv} = 0$ nếu $p(u) = 0$.
:::

::: solution exr:bqpc-grover
(a) Gọi $\lvert w \rangle$ là vectơ cơ sở của vị trí được đánh dấu, và gọi $\lvert r \rangle$ là trạng thái có các biên độ dương bằng nhau tại $N - 1$ vị trí kia. Khi đó $\lvert u \rangle = \cos \theta \lvert r \rangle + \sin \theta \lvert w \rangle$. Ta chỉ ra rằng sau $t$ bước, trạng thái là $\cos \alpha \lvert r \rangle + \sin \alpha \lvert w \rangle$ với $\alpha = (2t+1) \theta$. Với $t = 0$, điều này đúng. Câu hỏi đổi dấu của biên độ được đánh dấu, nên nó thay $\alpha$ bằng $- \alpha$. Cổng thứ hai giữ nguyên $\lvert u \rangle$ và đổi dấu các vectơ trực giao với nó. Trong mặt phẳng của ta, đây là phép phản xạ qua đường thẳng có góc $\theta$, và nó thay $- \alpha$ bằng $2 \theta + \alpha$. Vậy góc tăng thêm $2 \theta$. Xác suất của vị trí được đánh dấu là $\sin^2 \alpha$.

(b) Vì $\frac{\pi}{4 \theta} - 1 < t \leq \frac{\pi}{4 \theta}$, góc $(2t+1) \theta$ nằm giữa $\frac{\pi}{2} - \theta$ và $\frac{\pi}{2} + \theta$. Vậy xác suất ít nhất là $\cos^2 \theta = 1 - \frac1N$. Từ $\theta \geq \sin \theta = \frac{1}{\sqrt N}$, ta có $t \leq \frac{\pi}{4} \sqrt N$.
:::

::: solution exr:bqpc-unknown
(a) Bây giờ gọi $\lvert w \rangle$ là trạng thái có các biên độ bằng nhau tại $M$ vị trí được đánh dấu. Lời giải của @exr:bqpc-grover vẫn dùng được, và sau $t$ bước, một vị trí được đánh dấu có xác suất $\sin^2 ((2t+1) \theta) = \frac12 - \frac12 \cos ((2t+1) \, 2 \theta)$. Từ $2 \sin \beta \cos ((2t+1) \beta) = \sin ((2t+2) \beta) - \sin (2t \beta)$, ta có $\sum_{t=0}^{m-1} \cos ((2t+1) \beta) = \frac{\sin (2 m \beta)}{2 \sin \beta}$. Với $\beta = 2 \theta$, giá trị trung bình theo $t$ là số đã nêu.

(b) Nếu $m \geq \frac{1}{\sin 2 \theta}$, xác suất trong (a) ít nhất là $\frac12 - \frac14 = \frac14$. Với $M \leq \frac34 N$, ta có $\sin 2 \theta = 2 \sqrt{M/N} \sqrt{1 - M/N} \geq \sqrt{M/N} \geq \frac{1}{\sqrt N}$. Vậy $m = \lceil \sqrt N \rceil$ là đủ. Thuật toán trước hết hỏi một vị trí ngẫu nhiên. Nếu vị trí này không được đánh dấu, nó làm (a) với $m$ này, và hỏi vị trí mà nó đã đo được. Nếu $M > \frac34 N$, câu hỏi đầu tiên tìm ra một vị trí được đánh dấu với xác suất lớn hơn $\frac34$. Số câu hỏi không quá $1 + (m - 1) + 1 \leq \sqrt N + 2$.
:::

::: solution exr:bqpc-garbage
(a) Cho $f(x) = f(x')$ với $x \neq x'$. Vectơ $\lvert x \rangle - \lvert x' \rangle$ có độ dài $\sqrt2$, và ánh xạ gửi nó tới $0$. Một ma trận trực giao giữ nguyên độ dài.

(b) Ở cuối, các từ là $\lvert y \rangle \lvert f(x) \rangle \lvert x \rangle$. Với mỗi $y$ và mỗi $x$, có một đường đi, với biên độ $\pm 2^{-n}$. Không có gì triệt tiêu, vì các $x$ khác nhau cho các điểm cuối khác nhau. Vậy mỗi $y$ có xác suất $2^n \cdot 4^{-n} = 2^{-n}$, với mỗi $s$. Các kết quả không nói gì về $s$.
:::

::: solution exr:bqpc-parity
(a) Lúc bắt đầu, các biên độ không phụ thuộc vào $X$. Một cổng thay chúng bằng các tổ hợp tuyến tính có hệ số hằng, nên bậc không tăng. Sau một câu hỏi, biên độ của một từ có các phần $i$ và $b$ là
$$ (1 - X_i) \, a_{i, b} + X_i \, a_{i, b \oplus 1} , $$
trong đó $a$ là các biên độ trước câu hỏi. Vậy bậc tăng không quá $1$. Ở cuối, bậc không quá $T$. Xác suất chấp nhận là một tổng các bình phương của các biên độ, có bậc không quá $2T$.

(b) Chỉ cần lấy một đơn thức. Nó có ít hơn $N$ biến, nên có một $X_i$ không xuất hiện trong nó. Các từ $X$ tạo thành các cặp chỉ khác nhau ở chữ cái $i$. Trong mỗi cặp, đơn thức có các giá trị bằng nhau và dấu khác nhau. Vậy tổng là $0$.

(c) Gọi $P(X)$ là xác suất của câu trả lời "lẻ". Nó ít nhất là $\frac23$ với $2^{N-1}$ từ lẻ $X$, và không quá $\frac13$ với các từ chẵn. Vậy tổng trong (b) không quá $2^{N-1} (\frac13 - \frac23) < 0$. Do đó bậc của $P$ ít nhất là $N$, và $2T \geq N$.

(d) Một câu hỏi cho $X_i \oplus X_j$: từ $\frac{1}{\sqrt2} (\lvert i \rangle + \lvert j \rangle)$, một câu hỏi đổi dấu tạo ra $\frac{1}{\sqrt2} ((-1)^{X_i} \lvert i \rangle + (-1)^{X_j} \lvert j \rangle)$. Sai khác một dấu chung, đây là $\frac{1}{\sqrt2} (\lvert i \rangle + \lvert j \rangle)$ hoặc $\frac{1}{\sqrt2} (\lvert i \rangle - \lvert j \rangle)$. Hai trạng thái này trực giao, và một cổng gửi chúng tới hai trạng thái cơ sở. Làm việc này cho $\lfloor \frac N2 \rfloor$ cặp. Nếu $N$ lẻ, thêm một câu hỏi cho chữ cái cuối cùng.
:::

::: solution exr:bqpc-threshold
(a) Đặt $g(x) = 4^h + E - O$, với $h \geq 1$ như trong chứng minh của @thm:bqpc-pp. Theo trường hợp thứ nhất của chứng minh đó, $g(x)$ là số các từ $(y, y', c)$ mà một máy chấp nhận trong thời gian đa thức, nên $g \in \mathrm{\#P}$. Máy tất định viết ra $Q_n$, tính $h$ và hỏi $g(x)$. Theo @eq:bqpc-pairs, xác suất của kết quả $1$ là $2^{-h} (g(x) - 4^h)$. Máy chấp nhận nếu số này lớn hơn $\frac12$.

(b) Cho $A$ thuộc lớp mới. Chứng minh của @thm:bqpc-pp chỉ dùng việc $x \in A$ khi và chỉ khi xác suất lớn hơn $\frac12$. Vậy $A \in \mathrm{PP}$. Với chiều kia, cho $M$ là một máy như trong @def:bppr-classes cho $A \in \mathrm{PP}$. Mạch trong chứng minh của @thm:bqpc-bpp cho kết quả $1$ với xác suất $\Pr[M(x) \text{ chấp nhận}]$. Xác suất này lớn hơn $\frac12$ khi và chỉ khi $x \in A$.
:::

::: solution exr:bqpc-space
Thêm các tầng rỗng cho đến khi số tầng là $2^K$ với $K = \lceil \log d \rceil$. Với một đoạn gồm $2^k$ tầng bắt đầu tại một bội của $2^k$, gọi $G$ là ma trận của nó, với các phần tử $G_{zx}$. Ta tính các phần tử xấp xỉ $G'_{zx}$ với $b$ chữ số nhị phân sau dấu chấm.

*Đệ quy.* Với $k = 0$, phần tử là một tích của các phần tử của các cổng trong một tầng. Nó là $0$ hoặc $\pm 2^{-j/2}$ với một $j \leq n$ nào đó, và ta làm tròn nó với sai số không quá $2^{-b}$. Với $k \geq 1$, cho $G = L F$, với nửa đầu $F$ và nửa sau $L$. Máy đi qua mọi từ $w \in \{0, 1\}^n$, tính lần lượt $L'_{zw}$ và $F'_{wx}$, và cộng tích của chúng, đã làm tròn với sai số không quá $2^{-b}$, vào một tổng.

*Các sai số.* Một ma trận có $2^n$ hàng và $2^n$ cột với các phần tử có giá trị tuyệt đối không quá $\eta$ có chuẩn không quá $2^n \eta$. Đặt $\varrho = 4^n 2^{-b}$, và gọi $e_k$ là chuẩn lớn nhất của $G' - G$ với các đoạn gồm $2^k$ tầng. Khi đó $e_0 \leq 2^n 2^{-b} \leq \varrho$. Với $k \geq 1$, việc làm tròn thêm một ma trận sai số có các phần tử không quá $2^n 2^{-b}$, nên có chuẩn không quá $\varrho$. Ta có $L' F' - L F = (L' - L) F' + L (F' - F)$ và $\lVert F' \rVert \leq 1 + e_{k-1}$. Vậy chừng nào $e_{k-1} \leq 1$,
$$ e_k \leq e_{k-1} (1 + e_{k-1}) + e_{k-1} + \varrho \leq 3 e_{k-1} + \varrho . $$
Theo quy nạp, $e_k \leq \bigl( \frac32 \cdot 3^k - \frac12 \bigr) \varrho$. Vì $3^K < 3 \cdot 3^{\log d} \leq 3 d^2$, cách chọn $b = 2n + 2 \lceil \log d \rceil + 9$ cho $e_K \leq \frac{9}{2} \, d^2 \, 4^n \, 2^{-b} < \frac{1}{100}$.

*Quyết định.* Với từ bắt đầu $x$, vectơ cuối cùng xấp xỉ sai khác vectơ thật không quá $\frac{1}{100}$. Máy cộng các bình phương của các phần tử của nó với mọi $z$ có chữ cái đầu ra $1$. Như trong @lem:bqpc-errors, sai số không quá $\frac{1}{100} (2 + \frac{1}{100})$. Việc làm tròn $2^n$ bình phương đến $b$ chữ số thêm không quá $2^{n-b} < \frac{1}{100}$. Vậy máy có thể so sánh tổng với $\frac12$.

*Không gian.* Mỗi mức của đệ quy giữ $z$, $x$, $w$, số thứ tự của đoạn, một tổng và một thừa số, trong $O(n + b + \log d) = O(n + \log d)$ ô. Có $K + 1$ mức. Một tầng được đọc từ đầu vào bằng các bộ đếm gồm $O(\log (nd))$ ô. Với $\log d \leq n$, không gian là $O(n \log d)$.

*Thời gian.* Một phép tính ở mức $k$ gọi $2^{n+1}$ phép tính ở mức $k - 1$. Vậy có không quá $2^{(n+1) K}$ lời gọi ở mức $0$, và vì $K \leq 2 \log d$, số này không quá $d^{2 (n+1)}$. Mỗi lời gọi tốn thời gian đa thức theo $n$ và $d$. Với tổng cuối cùng, ta cần $2^n \leq d^n$ phần tử. Gộp lại, đó là $d^{O(n)}$, vì $d \geq 2$.
:::

::: solution exr:bqpc-random-circuit
(a) Độ dài là $1$, sai khác do làm tròn. $p_x$ lớn nhất là $0.012032$, khoảng mười hai lần giá trị trung bình $\frac{1}{1024}$, và $\sum_x p_x^2 = 0.003043$. Phép kiểm thử `TestRandomCircuit` kiểm tra các số này.

(b) Từ $g_i = |g| \, a_i$ và tính độc lập, ta có $\mathbb{E}[g_i^4] = \mathbb{E}[|g|^4] \, \mathbb{E}[a_i^4]$. Vế trái là $3$. Hơn nữa, $\mathbb{E}[|g|^4] = \sum_{i, j} \mathbb{E}[g_i^2 g_j^2] = 3 N + N (N-1) = N (N + 2)$. Vậy kỳ vọng của $\sum a_i^4$ là $\frac{3}{N+2}$. Với $N = 1024$, số này là $0.002924$. Mạch ngẫu nhiên cho một số gần với nó, còn một phân phối đều sẽ cho $\frac{1}{1024} = 0.000977$.
:::

::: solution exr:bqpc-lean
Bước `dot` là @eq:bqpc-product-dot, và `keep` nói rằng một ma trận unita giữ nguyên tích vô hướng. Khi đó `h` là phương trình $s = s^2$, trong đó $s$ là tích vô hướng `star ψ ⬝ᵥ φ`.

```lean
import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.UnitaryGroup

open Matrix

variable {m : Type*} [Fintype m] [DecidableEq m]

/-- The product of two vectors, as a vector on pairs. -/
def tens (u v : m → ℂ) : m × m → ℂ := fun p => u p.1 * v p.2

theorem mul_unitary {U V : Matrix m m ℂ} (hU : U ∈ unitaryGroup m ℂ)
    (hV : V ∈ unitaryGroup m ℂ) : U * V ∈ unitaryGroup m ℂ := by
  rw [mem_unitaryGroup_iff'] at *
  rw [star_mul, mul_assoc, ← mul_assoc (star U), hU, one_mul, hV]

theorem no_cloning {U : Matrix (m × m) (m × m) ℂ} (hU : U ∈ unitaryGroup (m × m) ℂ)
    {e ψ φ : m → ℂ} (he : star e ⬝ᵥ e = 1)
    (hψ : U *ᵥ tens ψ e = tens ψ ψ) (hφ : U *ᵥ tens φ e = tens φ φ) :
    star ψ ⬝ᵥ φ = 0 ∨ star ψ ⬝ᵥ φ = 1 := by
  have dot (a b c d : m → ℂ) :
      star (tens a b) ⬝ᵥ tens c d = (star a ⬝ᵥ c) * (star b ⬝ᵥ d) := by
    simp only [tens, dotProduct, Fintype.sum_prod_type, Finset.sum_mul_sum, Pi.star_apply,
      star_mul']
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  have keep (x y : m × m → ℂ) : star (U *ᵥ x) ⬝ᵥ (U *ᵥ y) = star x ⬝ᵥ y := by
    rw [star_mulVec, dotProduct_mulVec, vecMul_vecMul, ← star_eq_conjTranspose,
      mem_unitaryGroup_iff'.1 hU, vecMul_one]
  have h := keep (tens ψ e) (tens φ e)
  rw [hψ, hφ, dot, dot, he, mul_one] at h
  exact IsIdempotentElem.iff_eq_zero_or_one.1 h
```
:::
