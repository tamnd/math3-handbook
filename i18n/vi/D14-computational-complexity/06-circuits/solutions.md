---
title: "Lời giải"
source: content/D14-computational-complexity/06-circuits/solutions.md
source_hash: "b067eab2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ckts-opening
1. Hàm chẵn lẻ $a \oplus b \oplus c$ bằng $1$ nếu một hoặc ba trong các bit là $1$. Vậy hàm cần tìm là $(a \oplus b \oplus c) \wedge \neg (a \wedge b)$. Các cổng là hai cổng $\oplus$, cổng $a \wedge b$ và một cổng $u \wedge \neg v$.
2. Các hàm $0, 1, a, b$ không cần cổng nào. Mỗi hàm trong $12$ hàm còn lại là loại của một cổng.
3. Không phụ thuộc vào biến nào: $2$ hàm. Phụ thuộc vào đúng một biến: $3 \cdot 2 = 6$. Phụ thuộc vào đúng hai biến: $3 \cdot 10 = 30$. Vậy $256 - 38 = 218$ hàm phụ thuộc vào cả ba biến.
:::

::: answer chk:ckts-classes
1. Một mạch, hay một từ lời khuyên, phải dùng được cho mọi $x$ có cùng một độ dài. Nếu lời khuyên được phụ thuộc vào $x$, thì một chữ cái cho biết “$x \in A$” là đủ, và mọi tập đều thuộc lớp này.
2. Với $n = 0$ là hằng $1$, với $n = 1$ là hằng $0$, và với $n = 2$ là cổng $x_1 \oplus x_2$.
3. Chữ cái $x_{j+1}$ nằm trong ô $j$. Trong $t$ bước, đầu đọc chỉ thấy các ô $j \leq t$. Vì vậy các chữ cái sau $x_{t+1}$ không có tác dụng gì, và mạch không dùng những đầu vào này.
:::

::: answer chk:ckts-machines
1. Ảnh $K_1$ là ảnh tức thời trước bước $1$. Ảnh này chứa trạng thái đầu, một ký hiệu trống và $x_1$, nên phụ thuộc vào $x_1$. Ảnh tức thời $K_2$ phụ thuộc vào $x_2$, còn $K_3$ phụ thuộc vào $x_1$, $x_2$ và $x_3$.
2. Với xác suất sai $\frac13$ ta chỉ được $\frac23 - \frac16 = \frac12$, và số này không lớn hơn một nửa. Nếu trước hết ta làm cho xác suất sai của $M$ nhỏ hơn $\delta$ (@thm:bppr-amplification), thì mỗi hằng số không vượt quá $\frac12 - \delta$ đều dùng được. Vậy mỗi hằng số nhỏ hơn $\frac12$ là đủ.
3. Cần $2^{3 \cdot 10} = 1024^3 \approx 1.07 \cdot 10^9$ lần chạy.
:::

::: answer chk:ckts-counting
1. Số $N(n, S)$ đếm các danh sách cổng mà không chọn đầu ra. Nếu đầu ra được là một nút bất kỳ, thì sẽ có thêm một thừa số $n + 2 + S$.
2. Từ $5 < 2^k \leq 10$ suy ra $k = 3$. Khi đó $2^{2^k} = 256$, và $2^{n-k} = 2^{17} = 131\,072$. Vậy gần như mọi cổng thuộc về phép chọn.
3. Có một hàm với cỡ lớn hơn $3$ và không vượt quá $6$. Bảng cho thấy có $24$ hàm có cỡ $4$.
:::

::: answer chk:ckts-karp-lipton
1. Cận hợp sẽ cho $2^n \cdot \frac13$, và số này ít nhất là $1$ với $n \geq 2$. Vậy cận này không cho biết gì.
2. Trước hết $u = 1$: “có”, vì $z = 10$ và $z = 11$ là tốt. Sau đó $u = 11$: “có”. Vậy $z = 11$.
3. Khi đó mạch luôn trả lời “có” sẽ qua được phép kiểm tra với mỗi $x$, và công thức sẽ đúng với mọi $x$.
:::

::: answer chk:ckts-kannan
1. Công thức có lượng từ “với mọi $j$”. Với một $j$, phép kiểm tra so sánh một phần tử của bảng, và phần tử này được tính từ $j$ và không quá một chữ cái của $x$.
2. Mạch $C'$ nằm trong khối thứ hai, với $\forall$, còn $D'$ nằm trong khối thứ ba, với $\exists$. Vậy $D'$ được chọn khi đã biết $C'$.
3. Trường hợp thứ hai: $\mathrm{NP} = \mathrm{P} \subseteq \mathrm{P/poly}$.
:::

::: answer chk:ckts-depth
1. Không quá $2d$ bit: với mỗi mức là hướng đi và giá trị của nút thứ nhất.
2. Đó là các phần tử ứng với những đường đi có không quá hai bước và dùng $4 \to 5$: $M_1[4, 5]$, $M_1[3, 5]$ và $M_1[4, 6]$. Các phần tử này trở thành $0$.
3. Một bộ xử lý phải tính lần lượt mọi cổng. Thời gian của bộ xử lý này ít nhất bằng cỡ của mạch, và cỡ đó có thể là một đa thức bậc cao.
:::

::: answer chk:ckts-barrington
1. Ta có $x \vee y = \neg (\neg x \wedge \neg y)$. Vì $\beta \alpha \beta^{-1} \alpha^{-1} = \gamma^{-1}$, danh sách $(x, e, \beta)$, $(y, e, \alpha)$, $(x, e, \beta^{-1})$, $(y, e, \alpha^{-1})$ tính $\neg x \wedge \neg y$ với $\gamma^{-1}$. Để lấy phủ định, đổi lệnh cuối cùng thành $(y, \gamma, \alpha^{-1} \gamma)$. Độ dài là $4$.
2. Đó là nghịch đảo của $\alpha \beta \alpha^{-1} \beta^{-1}$, nên là $\gamma^{-1} = (1\,4\,5\,2\,3)$.
3. Với một cổng, ta cần các danh sách cho hai nút của cổng với các chu trình $p$, $q$, $p^{-1}$ và $q^{-1}$, và với một phép phủ định ta cần danh sách với $\sigma^{-1}$. Đó là những chu trình khác $\sigma$.
:::

::: answer chk:ckts-small-depth
1. Mạch $(x_1 \wedge \neg x_2 \wedge \neg x_3) \vee (\neg x_1 \wedge x_2 \wedge \neg x_3) \vee (\neg x_1 \wedge \neg x_2 \wedge x_3) \vee (x_1 \wedge x_2 \wedge x_3)$, với $2^{3-1} = 4$ hội.
2. Bằng quy nạp theo các cổng: nếu một đầu vào đổi từ $0$ thành $1$, thì không nút nào đổi từ $1$ thành $0$, vì $\wedge$ và $\vee$ có tính chất này đối với mỗi nút của chúng.
3. Quan hệ $\mathrm{NC} \subseteq \mathrm{P}$, vì $\mathrm{CVP} \in \mathrm{P}$.
:::

::: answer chk:ckts-link-solvable
1. Đó là nhóm $V = \{e, (1\,2)(3\,4), (1\,3)(2\,4), (1\,4)(2\,3)\}$. Nhóm này giao hoán, nên mọi hoán tử của các phần tử của nhóm đều là $e$.
2. Có. Với các tích viết từ trái sang phải, $p = (1\,2\,3)$ và $q = (3\,4\,5)$ cho $p \, q \, p^{-1} q^{-1} = (2\,3\,5)$. Đặt cho mỗi điểm một tên mới, ta được mọi 3-chu trình khác. Vậy các 3-chu trình cũng dùng được.
:::

## Bài tập

::: solution exr:ckts-adder
Gọi các chữ số của hai số là $a_0, \dots, a_{n-1}$ và $b_0, \dots, b_{n-1}$, trong đó $a_0$ và $b_0$ là các chữ số thấp nhất. Ở hàng thấp nhất, chữ số của tổng là $a_0 \oplus b_0$ và số nhớ là $c_1 = a_0 \wedge b_0$. Ta cần $2$ cổng cho hai giá trị này. Ở hàng $i \geq 1$ có một số nhớ $c_i$. Tính $d = a_i \oplus b_i$ và chữ số $d \oplus c_i$. Số nhớ tiếp theo là đa số của $a_i, b_i, c_i$. Theo @eq:ckts-majority, số nhớ này là $(d \wedge (b_i \oplus c_i)) \oplus b_i$, và cần thêm $3$ cổng. Vậy hàng $i$ có $5$ cổng. Số nhớ cuối cùng là chữ số cao nhất. Tổng cộng có $2 + 5(n - 1) = 5n - 3$ cổng.
:::

::: solution exr:ckts-all-variables
Lấy một mạch cho $f$ với số cổng $s$ nhỏ nhất. Nếu $s = 0$, thì $f$ là một hằng hoặc một đầu vào, nên $n = 1$ và khẳng định đúng. Cho $s \geq 1$. Đầu ra là một cổng. Mỗi cổng khác đầu ra là nút của một cổng khác, vì ta có thể xóa một cổng không phải là nút của cổng nào. Mỗi đầu vào là nút của một cổng nào đó, vì $f$ phụ thuộc vào đầu vào này. Vậy có ít nhất $n + s - 1$ chỗ dành cho nút đã được dùng. Có tất cả $2s$ chỗ. Do đó $n + s - 1 \leq 2s$ và $s \geq n - 1$.
:::

::: solution exr:ckts-parity
(a) Các cổng $x_1 \oplus x_2$, $(x_1 \oplus x_2) \oplus x_3$ và cứ thế tiếp tục gồm $n - 1$ cổng. Hàm chẵn lẻ phụ thuộc vào mọi biến, nên @exr:ckts-all-variables cho cận dưới.

(b) Hội và tuyển của tất cả các đầu vào cũng phụ thuộc vào mọi biến, và $n - 1$ cổng tính được mỗi hàm này.

(c) Một nút có độ sâu $d$ phụ thuộc vào không quá $2^d$ đầu vào, bằng quy nạp theo $d$. Vậy độ sâu ít nhất là $\lceil \log n \rceil$. Một cây cân bằng đạt được độ sâu này với $n - 1$ cổng.
:::

::: solution exr:ckts-undecidable
(a) Với mỗi tập $M$ các số tự nhiên, tập $\{1^m : m \in M\}$ thuộc $\mathrm{P/poly}$ theo @prop:ckts-tally. Tập hợp tất cả các tập $M$ như vậy là không đếm được. Mỗi máy được cho bằng một từ, nên tập các máy là đếm được.

(b) Với $n \geq 6$, gọi $f_n$ là một hàm của $n$ biến có cỡ lớn hơn $2^n / (2n)$ (@thm:ckts-shannon). Gọi $A$ là tập các từ $x$ có độ dài $n \geq 6$ với $f_n(x) = 1$. Với mỗi $k$, ta có $2^n / (2n) > n^k + k$ với mọi $n$ đủ lớn, nên không họ mạch nào có cỡ đa thức quyết định $A$.
:::

::: solution exr:ckts-exp-hard
Cho $n \geq 6$, và đặt $N = 2^n$, $S = \lfloor 2^n / (2n) \rfloor$. Ta đọc một từ $w$ có độ dài $N$ như bảng của một hàm $f_w$ của $n$ biến. Gọi $w$ là *khó* nếu không mạch nào với không quá $S$ cổng tính $f_w$. Theo @thm:ckts-shannon, có một từ khó. Gọi $w_n$ là từ khó đầu tiên theo thứ tự của các từ.

Gọi $T$ là tập tất cả các $\langle 1^N, j \rangle$ với $N = 2^n$, $n \geq 6$ và $|j| = n$ sao cho chữ cái của $w_n$ ở vị trí $j$ là $1$. Sau đây $C$ và $C'$ là các mạch với không quá $S$ cổng, còn $w, w'$ là các từ có độ dài $N$. Điều kiện là: có một $w$ có chữ cái này ở vị trí $j$ sao cho với mọi $C$ và $w'$ có một $C'$ với hai tính chất. Thứ nhất, mạch $C$ không tính $f_w$. Thứ hai, ta có $w' \geq w$ hoặc $C'$ tính $f_{w'}$. Các mã có độ dài $O(S \log N) = O(N)$. Để kiểm tra xem một mạch có tính một bảng cho trước không, một máy xét $N$ điểm, trong thời gian đa thức theo $N$. Vậy $T \in \Sigma_3^p$.

Theo @exr:phie-p-np, từ $\mathrm{P} = \mathrm{NP}$ suy ra $\mathrm{PH} = \mathrm{P}$. Vậy một máy quyết định $T$ trong thời gian đa thức theo $N$. Gọi $A$ là tập tất cả các $x$ với $|x| = n \geq 6$ và $\langle 1^{2^n}, x \rangle \in T$. Một máy viết $1^{2^n}$ rồi quyết định điều kiện này trong thời gian $2^{O(n)}$, nên $A \in \mathrm{E}$. Với độ dài $n$, tập $A$ là hàm $f_{w_n}$, nên mỗi mạch có nhiều hơn $S$ cổng. Số cổng là một số nguyên lớn hơn $S$, nên lớn hơn $2^n / (2n)$.
:::

::: solution exr:ckts-formula-depth
*Lá.* Xóa các cổng không dẫn tới đầu ra. Các cổng còn lại có $2s$ chỗ dành cho nút, và $s - 1$ chỗ trong số đó chứa các cổng. Vậy công thức là một cây có không quá $s + 1$ lá, và các lá là các đầu vào hoặc các hằng. Nếu một cổng có một nút là hằng, ta thay cổng đó bằng một hằng, bằng nút kia của cổng hoặc bằng phủ định của nút kia. Một phép phủ định được đưa vào loại của cổng tiếp theo. Vậy sau bước này, công thức không có hằng, mọi cổng của công thức phụ thuộc vào cả hai nút, và có thể đầu ra được lấy phủ định ở cuối. Nếu hàm là hằng, thì độ sâu $0$ là đủ.

*Khẳng định.* Một công thức loại này với $L \leq (3/2)^j$ lá có một mạch với độ sâu không vượt quá $2j$, sai khác một phép phủ định của đầu ra. Với $L = 1$, công thức là một biến, và độ sâu $0$ là đủ. Cho $L \geq 2$, nên $j \geq 1$. Đi xuống từ đầu ra, luôn tới nút có nhiều lá hơn, cho đến khi gặp một nút $G$ có không quá $\frac23 L$ lá. Nút trước đó có nhiều hơn $\frac23 L$ lá, nên $G$ có ít nhất một nửa số đó, tức là nhiều hơn $\frac13 L$ lá. Gọi $F_1$ và $F_0$ là các công thức thu được khi lần lượt thay $G$ bằng $1$ và bằng $0$, rồi loại bỏ các hằng. Mỗi công thức này có ít hơn $\frac23 L$ lá. Hàm đã cho là
$$ (G \wedge F_1) \vee (\neg G \wedge F_0) . $$
Theo quy nạp, $G$, $F_1$ và $F_0$ có các mạch với độ sâu không vượt quá $2(j - 1)$, sai khác các phép phủ định, và các cổng tiếp theo chứa các phép phủ định này. Vậy độ sâu không vượt quá $2(j-1) + 2 = 2j$.

Với $L \leq s + 1$ ta lấy $j = \lceil \log_{3/2} (s + 1) \rceil$, và một phép phủ định cuối cùng làm độ sâu tăng thêm không quá $1$.
:::

::: solution exr:ckts-monotone-cvp
Ta có $\mathrm{MCVP} \in \mathrm{P}$, vì một máy Turing tính được giá trị của mạch. Để chứng minh tính khó, ta quy dẫn $\mathrm{CVP}$ về tập này (@thm:ckts-cvp, @prop:spcx-log-composition). Cho $\langle C, x \rangle$. Với mỗi nút $u$ của $C$, mạch mới có hai nút $u^+$ và $u^-$ mang các giá trị của $u$ và $\neg u$. Với đầu vào $x_i$, đó là hai đầu vào, và từ đầu vào mới là $x$ rồi đến từ gồm tất cả các chữ cái đã lấy phủ định. Với một hằng, đó là hai hằng.

Với một cổng $u = o(v, w)$, viết $v^1 = v^+$ và $v^0 = v^-$. Khi đó $u^+$ là tuyển của các hạng tử $v^a \wedge w^b$ trên tất cả các cặp $(a, b)$ với $o(a, b) = 1$, và $u^-$ cũng như vậy với $o(a, b) = 0$. Ta dùng bốn cổng $\wedge$ và ba cổng $\vee$ cho mỗi nút, và điền hằng $0$ vào những chỗ không cần đến. Vậy mỗi cổng trở thành một khối gồm $14$ cổng, và số thứ tự của các nút mới được cho tường minh. Máy chỉ cần vài bộ đếm, nên phép quy dẫn chạy trong không gian lôgarit. Đầu ra là $u^+$ với $u$ là đầu ra của $C$. Mọi từ không có dạng $\langle C, x \rangle$ được đưa tới một từ cố định nằm ngoài $\mathrm{MCVP}$.
:::

::: solution exr:ckts-bpp-advice
Cố định $n$ và đặt $a = a_n$. Với các đầu vào $\langle x, a \rangle$ có $|x| = n$, chạy $M$ tổng cộng $k = 18(n + 1)$ lần với các đồng xu mới và lấy câu trả lời của đa số. Như trong chứng minh của @thm:bppr-amplification, với độ lợi $\frac16$, xác suất để đa số sai trên một $x$ cố định không vượt quá $e^{-2k/36} = e^{-(n + 1)} < 2^{-n}$. Theo cận hợp, có một từ $r_n$, gồm các đồng xu của cả $k$ lần chạy, cho câu trả lời đúng trên cả $2^n$ từ $x$ có độ dài $n$. Lấy cặp $\langle a_n, r_n \rangle$ làm lời khuyên. Độ dài của cặp này là đa thức, và một máy tất định thực hiện $k$ lần chạy với các đồng xu $r_n$. Vậy $A \in \mathrm{P/poly}$ theo @thm:ckts-advice. Xác suất sai trên các cặp $\langle x, a \rangle$ với một từ $a$ khác không đóng vai trò gì.
:::

::: solution exr:ckts-conp-advice
Cho $A \in \Pi_3^p$, nên $x \in A \iff \forall u \, \exists v \; \langle x, uv \rangle \in K$ với một tập $K \in \mathrm{coNP}$, trong đó các từ $u, v$ có độ dài đa thức. Theo giả thiết có $D \in \mathrm{P}$, một đa thức $q$ và các từ $a_m$ sao cho $s \in K \iff \exists t \; \langle s, \langle a_{|s|}, t \rangle \rangle \in D$. Ở đây $t$ có một độ dài cố định, là đa thức theo $|s|$, và ta có thể giả sử $|a_m| = q(m)$. Gọi $m$ là độ dài của các từ $\langle x, uv \rangle$ với $x$ đã cho.

Gọi một từ $a$ có độ dài $q(m)$ là *đúng* nếu với mọi $s$ có độ dài $m$: $s \in K$ khi và chỉ khi $\exists t \; \langle s, \langle a, t \rangle \rangle \in D$. Điều này nói rằng: với mọi $s$, ($s \notin K$ hoặc $\exists t \dots$) và ($s \in K$ hoặc $\neg \exists t \dots$). Ngoặc thứ nhất có dạng $\exists$, ngoặc thứ hai có dạng $\forall$. Vậy “$a$ là đúng” có dạng $\forall \exists$. Do đó
$$ x \in A \iff \exists a \, \bigl[ a \text{ là đúng, và } \forall u \, \exists v \, \exists t \; \langle \langle x, uv \rangle, \langle a, t \rangle \rangle \in D \bigr] . $$
Cả hai phần trong ngoặc có dạng $\forall \exists$, nên $A \in \Sigma_3^p$. Vậy $\Pi_3^p \subseteq \Sigma_3^p$, và $\mathrm{PH} = \Sigma_3^p$ theo @thm:phie-collapse.
:::

::: solution exr:ckts-pspace
Cho $A \in \mathrm{PSPACE}$. Một máy có một băng quyết định $A$ trong không gian đa thức: mỗi ô chứa các ký hiệu của mọi băng và các dấu cho các đầu đọc. Vậy có một đa thức $r$ sao cho máy ở trong các ô $|j| \leq r(n)$ và dừng trong vòng $t = 2^{r(n)}$ bước. Dùng chứng minh của @thm:ckts-meyer chỉ với các ô này. Bây giờ tập $B$ các bit của mọi $R(i, j)$ thuộc $\mathrm{PSPACE}$, vì một máy chạy $i$ bước với một bộ đếm có $r(n) + 1$ chữ số. Theo giả thiết, các mạch cỡ đa thức quyết định $B$. Công thức trong chứng minh của @thm:ckts-meyer có dạng $\exists \forall$, nên $A \in \Sigma_2^p$. Quan hệ bao hàm $\Sigma_2^p \subseteq \mathrm{PSPACE}$ là @exr:phie-ph-pspace.
:::

::: solution exr:ckts-nc-closed
Gọi $f$ là phép quy dẫn, và cho $|f(x)| \leq r = n^k + k$ với $|x| = n$. Xét hai tập sau đây gồm các từ $x \, 1^h \, 0^{r - h} \, 1$ với $h \leq r$. Tập thứ nhất gồm các từ mà chữ cái thứ $h$ của $f(x)$ tồn tại và là $1$, tập thứ hai gồm các từ mà $|f(x)| = h$. Một máy tìm $n$ từ độ dài, tính $f(x)$ và đếm, nên cả hai tập thuộc $\mathrm{L} \subseteq \mathrm{NC}^2$ (@thm:ckts-nl-nc). Nếu cố định mọi chữ cái trừ các chữ cái của $x$, thì với mỗi $h \leq r$ ta được các mạch có độ sâu $O((\log n)^2)$ cho chữ cái thứ $h$ của $f(x)$ và cho phép kiểm tra $|f(x)| = h$.

Gọi $C_h$ là mạch cho $B$ và độ dài $h$. Mạch này có độ sâu $O((\log r)^i) = O((\log n)^i)$. Mạch cho $A$ là
$$ \bigvee_{h = 0}^{r} \bigl( |f(x)| = h \, \wedge \, C_h(\text{các chữ cái } 1, \dots, h \text{ của } f(x)) \bigr) , $$
với một cây cân bằng cho phép tuyển. Độ sâu là $O((\log n)^2 + (\log n)^i + \log n)$. Mọi phần của mạch là đều theo không gian lôgarit, nên $A \in \mathrm{NC}^{\max(i, 2)}$.
:::

::: solution exr:ckts-matrix-product
Mỗi phần tử của tích hai ma trận là $\bigoplus_{k=1}^n a_{ik} b_{kj}$. Để tính phần tử này, ta dùng một tầng gồm $n$ cổng $\wedge$ và một cây cân bằng gồm $n - 1$ cổng $\oplus$. Vậy độ sâu là $1 + \lceil \log n \rceil$ và cỡ của một tích là $n^2 (2n - 1)$. Phép nhân ma trận có tính kết hợp. Vậy một cây cân bằng với $n - 1$ tích và $\lceil \log n \rceil$ tầng tính tích của cả $n$ ma trận. Độ sâu là $\lceil \log n \rceil (1 + \lceil \log n \rceil)$, và cỡ là $(n - 1) n^2 (2n - 1)$.
:::

::: solution exr:ckts-a-four
(a) Có ba cách chia $\{1, 2, 3, 4\}$ thành hai cặp: $12|34$, $13|24$ và $14|23$. Mỗi $p \in A_4$ hoán vị ba đối tượng này. Gọi hoán vị đó là $h(p)$. Khi đó $h(pq) = h(p) h(q)$. Nhóm $A_4$ gồm $e$, ba tích của hai phép đổi chỗ rời nhau, và tám 3-chu trình. Bốn phần tử đầu giữ nguyên mỗi cách chia, nên $h(p) = e$. Một 3-chu trình hoán vị ba cách chia theo một chu trình. Vậy mọi giá trị của $h$ là hoán vị đồng nhất hoặc một trong hai phép quay vòng của ba đối tượng, và các hoán vị này giao hoán với nhau. Do đó $h(p \, q \, p^{-1} q^{-1}) = e$, và $p \, q \, p^{-1} q^{-1}$ là một trong bốn phần tử đầu.

(b) Cho $X$ là một tập như vậy. Mỗi phần tử của $X$ là một hoán tử, nên theo (a) là một tích của hai phép đổi chỗ rời nhau. Các tích này giao hoán với nhau. Vậy mỗi hoán tử của các phần tử của $X$ là $e$, nhưng $e \notin X$. Do đó $X$ là rỗng.
:::

::: solution exr:ckts-log-advice
Cho $\varphi$ là một công thức với $m$ biến. Với mọi $u$ có $|u| \leq m$, từ $w_u = \langle \varphi, u \, 1 \, 0^{m - |u|} \rangle$ có cùng độ dài $N = 2 |\varphi| + m + 3$. Vậy một từ lời khuyên $a_N$ là đúng cho mọi câu hỏi này.

Một máy thử mọi từ $a$ với $|a| \leq c \log N + c$. Có ít hơn $2^{c+1} N^c$ từ như vậy. Với mỗi $a$, máy thực hiện việc tìm kiếm của @thm:ckts-karp-lipton: bắt đầu với từ rỗng $u$, rồi $m$ lần thêm một chữ cái: chữ cái $1$ nếu $\langle w_{u1}, a \rangle \in D$, và chữ cái $0$ trong trường hợp còn lại. Sau đó máy kiểm tra xem từ $u$ có độ dài $m$ có thỏa mãn $\varphi$ không. Máy chấp nhận nếu điều này đúng với ít nhất một $a$.

Nếu máy chấp nhận, thì máy đã thấy một phép gán thỏa mãn. Nếu $\varphi$ thỏa được, thì việc tìm kiếm với $a = a_N$ tìm ra một phép gán như vậy. Thời gian là đa thức. Vậy $\mathrm{SAT} \in \mathrm{P}$ và $\mathrm{P} = \mathrm{NP}$. Máy không biết từ $a$ nào là đúng, nhưng một từ $a$ sai không thể đánh lừa máy.
:::

::: solution exr:ckts-kannan-both
(a) Trong trường hợp thứ nhất của chứng minh, $A = \mathrm{SAT} \in \mathrm{NP}$, và $\mathrm{NP} = \Sigma_1^p \subseteq \Sigma_2^p \cap \Pi_2^p$ theo Phần 2 của @prop:phie-rules. Trong trường hợp thứ hai, $\mathrm{PH} = \Sigma_2^p$. Lớp $\mathrm{PH}$ đóng với phép lấy phần bù, nên cũng có $\Pi_2^p = \Sigma_2^p$, và $L_k$ thuộc cả hai lớp.

(b) Giả sử $\mathrm{P} = \mathrm{NP}$. Khi đó $\Sigma_2^p = \mathrm{PH} = \mathrm{P}$ theo @exr:phie-p-np. Vậy tập $A$ của @thm:ckts-kannan cho số $k$ này thuộc $\mathrm{P}$. Nhưng các mạch với không quá $c \, n^k + c$ cổng không quyết định được $A$, dù $c$ là số nào. Điều này mâu thuẫn với giả thiết.
:::

::: solution exr:ckts-two-ones
Với $n = 2$, hàm là $x_1 \wedge x_2$ và cần $1$ cổng. Cho $n \geq 3$, và giả sử khẳng định đúng với $n - 1$. Lấy một mạch cho $T_n$ với số cổng nhỏ nhất. Mỗi cổng phụ thuộc vào cả hai nút của mình, dẫn tới đầu ra, và không có nút nào là hằng, vì trong trường hợp ngược lại ta có thể bỏ đi một cổng. Ở cổng đầu tiên $g$, cả hai nút là các đầu vào, $x_i$ và $x_j$ với $i \neq j$.

*Một trong hai đầu vào được dùng thêm lần nữa.* Giả sử $x_i$ và $x_j$ chỉ là nút của $g$. Khi đó mạch chỉ phụ thuộc vào $(x_i, x_j)$ qua một bit $g(x_i, x_j)$. Vậy bốn cách chọn $(x_i, x_j)$ để lại không quá hai hàm khác nhau của $n - 2 \geq 1$ biến còn lại. Nhưng với $T_n$, các cách chọn này để lại ba hàm: với $00$ ta được “ít nhất hai chữ số $1$”, với $01$ là “ít nhất một chữ số $1$”, và với $11$ là hằng $1$. Đây là một mâu thuẫn. Vậy ta có thể cho $x_i$ là nút của $g$ và của một cổng khác $h$.

*Hai cổng biến mất.* Đặt $x_i = 0$. Bây giờ mạch tính $T_{n-1}$ của các biến còn lại. Các cổng $g$ và $h$ có một nút là hằng, nên mỗi cổng này là một hằng, hoặc là nút kia của cổng, hoặc là phủ định của nút kia. Ta bỏ cả hai cổng. Một bản sao được thay bằng chính nút đó, và một phép phủ định được đưa vào loại của các cổng dùng nó. Khó khăn duy nhất là một phép phủ định ở đầu ra, nếu $h$ là cổng cho đầu ra. Khi đó đầu ra là $\neg u$ với một nút $u$. Nút $u$ là một cổng, vì $T_{n-1}$ không phải là phủ định của một biến. Không có cổng nào khác dẫn tới đầu ra mà dùng $u$, nên ta có thể đổi loại của $u$ thành phủ định của loại đó.

Vậy $T_{n-1}$ có một mạch với số cổng ít hơn mạch ban đầu đúng hai cổng. Theo giả thiết quy nạp, mạch cho $T_n$ có ít nhất $2 + 2(n - 1) - 3 = 2n - 3$ cổng.
:::

::: solution exr:ckts-compute
(a) Không. Với cả $16$ loại, `Formulas` cho cùng một số như `Least` với mỗi hàm trong $256$ hàm.

(b) Với $14$ loại còn lại, kết quả đếm là:

| Số cổng | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số hàm | $5$ | $27$ | $64$ | $30$ | $80$ | $32$ | $0$ | $16$ | $0$ | $2$ |

Hàm chẵn lẻ và phủ định của hàm này là hai hàm cần $9$ cổng. Nếu được dùng các giá trị nhiều hơn một lần, thì $6$ cổng thuộc các loại này là đủ, ba cổng cho mỗi $\oplus$.
:::

::: solution exr:ckts-lean
Các hàm có mô tả là ảnh của `eval`, nên có không quá $|D|$ hàm như vậy. Cùng với các hàm còn lại, chúng là toàn bộ $2^{2^n}$ hàm.

```lean
import Mathlib.Data.Fintype.BigOperators

open Finset Classical in
theorem half_hard {n : ℕ} {D : Type*} [Fintype D]
    (eval : D → (Fin n → Bool) → Bool) (h : 2 * Fintype.card D < 2 ^ 2 ^ n) :
    2 ^ 2 ^ n < 2 * #{f : (Fin n → Bool) → Bool | ∀ d, eval d ≠ f} := by
  have hall : Fintype.card ((Fin n → Bool) → Bool) = 2 ^ 2 ^ n := by simp
  have hsplit := card_filter_add_card_filter_not
    (s := (univ : Finset ((Fin n → Bool) → Bool))) (fun f => ∃ d, eval d = f)
  have hle : #{f : (Fin n → Bool) → Bool | ∃ d, eval d = f} ≤ Fintype.card D := by
    have : ({f : (Fin n → Bool) → Bool | ∃ d, eval d = f} : Finset _) = univ.image eval := by
      ext f; simp
    rw [this]
    exact card_image_le
  rw [card_univ, hall] at hsplit
  simp only [not_exists] at hsplit
  simp only [ne_eq]
  omega
```

Với @thm:ckts-shannon, lấy $D$ là tập các danh sách gồm $S$ cổng mà @eq:ckts-count đếm.
:::
