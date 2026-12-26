---
title: "Lời giải"
source: content/D14-computational-complexity/04-polynomial-hierarchy/solutions.md
source_hash: "e34d8ad9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:phie-opening
1. Câu hỏi 1 thuộc $\mathrm{NP}$, với “có một tập gồm $k$ đỉnh”. Câu hỏi 2 thuộc $\mathrm{coNP}$, với “với mọi tập gồm $k + 1$ đỉnh”. Câu hỏi 3 dùng cả hai lượng từ. Nếu câu hỏi này thuộc $\mathrm{NP}$ hoặc $\mathrm{coNP}$, thì $\mathrm{NP} = \mathrm{coNP}$, vì câu hỏi này là đầy đủ cho $\mathrm{DP}$ (@prop:phie-exact-independence, @pit:phie-dp).
2. Cần một chứng minh rằng không có tập nào gồm $4$ đỉnh là độc lập: mỗi tập trong $\binom{6}{4} = 15$ tập gồm $4$ đỉnh chứa một cạnh.
3. Phát biểu này nói: có một đầu vào $a$ sao cho $D(a) \neq C(a)$ với mỗi mạch $D$ có ít cổng hơn. Nếu $C$ có ít nhất $3$ cổng, thì $x_1 \wedge \neg x_1$ và $x_1 \vee \neg x_1$ có ít cổng hơn, và một trong hai mạch này cho cùng giá trị với $C$ tại $a$. Vậy phát biểu sai với những mạch $C$ này.
:::

::: answer chk:phie-levels
1. Gọi $n$ là số đỉnh, và cho $y_1$ và $y_2$ là các tập đỉnh, được viết thành các từ gồm $n$ chữ cái. Khi đó $\alpha(G) = k$ khi và chỉ khi $\exists y_1 \, \forall y_2$: $y_1$ là một tập độc lập có $k$ đỉnh, và $y_2$ không phải là một tập độc lập có $k + 1$ đỉnh. Theo Phần 1 của @prop:phie-rules với $\ell_i(x) = n$, tập này thuộc $\Sigma_2^p$.
2. Phần lõi phải tìm được $\ell_i(x)$ để cắt các từ. Đặt $\ell(x) = 1$ nếu $|x| \geq 1$ và máy có mã $\operatorname{bin}(|x|)$ dừng trên từ rỗng, và đặt $\ell(x) = 0$ trong trường hợp ngược lại. Gọi $D$ là tập các cặp $\langle x, 1 \rangle$. Khi đó $\exists y \in \{0, 1\}^{\ell(x)} \, \langle x, y \rangle \in D$ đúng khi và chỉ khi $\ell(x) = 1$. Tập các $x$ này không quyết định được, nên không thuộc $\Sigma_1^p$.
3. Theo @thm:phie-collapse, $\Sigma_j^p = \Pi_j^p = \Sigma_3^p = \mathrm{PH}$ với mọi $j \geq 3$, và do đó $\Delta_j^p = \mathrm{PH}$ với $j \geq 4$.
:::

::: answer chk:phie-complete
1. Có. Lượng từ cuối cùng là $\exists$, nên công thức phải ở dạng chuẩn hội. Công thức này quả thật ở dạng đó, với hai mệnh đề tuyển. Với mỗi $x$, giá trị $y = \neg x$ làm cho cả hai mệnh đề tuyển đúng, nên công thức có giá trị đúng.
2. Các biến này được đưa vào khối cuối cùng, cùng với $Y_3$, vì $k = 3$ là số lẻ và lượng từ cuối cùng là $\exists$.
3. Mỗi tập của $\mathrm{PH}$ nằm trong một lớp $\Sigma_k^p$ nào đó, và chứng minh cần số $k$ này cho $C$: khi đó Phần 4 của @prop:phie-rules đưa toàn bộ $\mathrm{PH}$ vào $\Sigma_k^p$. Một tập chỉ là khó cho $\mathrm{PH}$, chẳng hạn $\mathrm{TQBF}$, có thể nằm ngoài $\mathrm{PH}$ và không cho kết luận gì.
:::

::: answer chk:phie-oracles
1. Máy cần $7$ bước: $2$ bước để viết $01$, $1$ bước cho câu hỏi, $3$ bước để viết $110$ và $1$ bước cho câu hỏi.
2. Với $k = 2$, các lượng từ của một câu trả lời “không” ở các vị trí $2$ và $3$. Vậy $w_1^j$ nằm trong $Z_2$, và khối này có $\forall$.
3. Theo Phần 1 của @prop:phie-oracle-rules, $\mathrm{P}^A = \mathrm{P}^{\overline{A}}$, và $A \in \mathrm{NP}$ khi và chỉ khi $\overline{A} \in \mathrm{coNP}$. Vậy cả hai hợp được lấy trên cùng những lớp $\mathrm{P}^A$.
:::

::: answer chk:phie-few-questions
1. Hỏi song song “có phải $\alpha(G) \geq k$?” và “có phải $\alpha(G) \geq k + 1$?”, và chấp nhận trừ khi hai câu trả lời lần lượt là “có” và “không”. Tập này là phần bù của một tập đầy đủ cho $\mathrm{DP}$. Vậy tập này thuộc $\mathrm{DP}$ khi và chỉ khi $\mathrm{DP}$ đóng với phép lấy phần bù. Vào ngày 25 tháng 12 năm 2026, chưa ai biết $\mathrm{DP}$ có tính chất này hay không.
2. Số $\alpha(H) = 2a + b$ với $a \in \{3, 2\}$ và $b \in \{2, 1\}$ có thể là $8$, $7$, $6$ và $5$. Ở đây $k = 7$, ứng với trường hợp “$\varphi$ thỏa được, $\psi$ không thỏa được”.
3. Với $s < t$, một chứng chỉ cho $B_2$ có thể chỉ chọn một phần các câu trả lời “có”, và khi đó từ $a$ có một chữ số $0$ sai. Với $s > t$, không có các chỉ số như vậy.
:::

::: answer chk:phie-alternation
1. Với $h = 3$, máy kiểm tra $(1, 3, 2)$ và $(3, 5, 1)$. Cả hai đều đúng, vì $11$ có hai chữ số một và $01$ có một chữ số một. Vậy khẳng định $(1, 5, 0)$ được chấp nhận: từ $1101$ có ba chữ số một.
2. Một lựa chọn ở một trạng thái với mọi đưa mỗi nhánh vào một trong hai nửa, và nhánh đó không bao giờ quay lại. Thủ tục Savitch chạy cả hai lần gọi, lần này sau lần kia, trên một máy. Thủ tục này phải giữ $C$, $D$, $E$ và $i$ của mỗi mức để tiếp tục sau lần gọi thứ nhất.
3. Dùng Phần 2 với $T(n) = n^k + 1$, là một hàm dựng được theo thời gian: $\mathrm{SPACE}(n^k + 1) \subseteq \mathrm{ATIME}((n^k + 1)^2) \subseteq \mathrm{AP}$.
:::

::: answer chk:phie-fortnow
1. Đầu đọc trên băng đầu vào của $\mathrm{Sol}$ dịch mỗi lần một ô. Khi các mệnh đề tuyển cho $x$ đứng đầu, mệnh đề tuyển số $j < n$ cần chữ cái $x_{j+1}$, và $D$ giữ đầu đọc trên băng đầu vào của chính mình ở ô đó.
2. Khi đó $ks \approx n^{0.9}$, nhưng mỗi phần có $t/k \approx n^{1.9}$ bước. Điều kiện $t \leq k^2 s$ của @lem:phie-cut không được thỏa mãn. Tập $Q$ cần thời gian khoảng $n^{1.9}$ trên các đầu vào có độ dài $m \approx 2n$, và @lem:phie-solver cho thời gian khoảng $n^{2.28}$, nhiều hơn $n^2$: không có mâu thuẫn.
3. Thời gian của máy cuối cùng là $n^{1.68}$ nhân với một lũy thừa của $\log n$, và tích này không phải là $O(n^{1.68})$. Hàm $f$ còn phải dựng được theo thời gian với các giá trị nguyên và thỏa mãn $f(n + 1) = o(g(n))$. Mọi số mũ nằm thực sự giữa $1.68$ và $2$ đều dùng được.
:::

::: answer chk:phie-two-oracles
1. Ta cần $n_2 > 6$ và $4n^2 < 2^n$. Với $n = 7$, ta có $196 > 128$, và với $n = 8$, ta có $256 = 256$. Vậy $n_2 = 9$, với $324 < 512$.
2. Theo điều kiện của giai đoạn $j + 1$, ta có $n_{j+1} > p_j(n_j)$. Các độ dài tăng dần, nên $n_i \geq n_{j+1} > p_j(n_j)$. Lần chạy của $P_j$ chỉ hỏi các từ có độ dài không quá $p_j(n_j)$. Vì vậy một từ có độ dài $n_i$, được thêm vào ở một giai đoạn sau, không làm thay đổi câu trả lời nào của lần chạy ấy.
3. Đó là từ nhỏ nhất có độ dài $3$ không được hỏi, tức là $010$.
:::

## Bài tập

::: solution exr:phie-three-problems
(a) Viết $\exists y$: $y$ là một danh sách mọi đỉnh, trong đó hai đỉnh liên tiếp luôn được nối với nhau, và đỉnh cuối được nối với đỉnh đầu. Mức là $1$, lớp là $\Sigma_1^p$. (b) Viết $\forall y$: phép gán $y$ làm cho một số hạng nào đó đúng. Mức là $1$, lớp là $\Pi_1^p$. (c) Viết $\forall \psi \, \exists a$: nếu $\psi$ là một công thức có ít ký hiệu hơn $\varphi$, thì $\psi(a) \neq \varphi(a)$. Ở đây $\psi$ được chèn thêm ký hiệu cho đủ độ dài của mã của $\varphi$, và $a$ là một phép gán cho các biến của $\varphi$ và $\psi$. Mức là $2$, lớp là $\Pi_2^p$. Trong mỗi trường hợp, Phần 1 của @prop:phie-rules xử lý các độ dài.
:::

::: solution exr:phie-sigma-one
Cho $A \in \Sigma_1^p$ với $q$ và $D$. Bộ kiểm chứng $V(x, y)$ kiểm tra $|y| = q(|x|)$ và $\langle x, y \rangle \in D$. Thời gian của bộ kiểm chứng là đa thức theo $|\langle x, y \rangle| = 2|x| + 2 + q(|x|)$, nên cũng là đa thức theo $|x|$. Ngược lại, cho $V$ và $p$ là một bộ kiểm chứng cho $A$. Mã một từ $y$ với $|y| \leq p(|x|)$ bằng $y 1 0^{p(|x|) - |y|}$, có độ dài $q(|x|) = p(|x|) + 1$. Gọi $D$ là tập các cặp $\langle x, z \rangle$ sao cho $z$ chứa một chữ số $1$, và $V(x, y) = 1$ với từ $y$ đứng trước chữ số $1$ cuối cùng của $z$. Khi đó $D \in \mathrm{P}$, và $x \in A$ khi và chỉ khi $\exists z \in \{0, 1\}^{q(|x|)} \, \langle x, z \rangle \in D$.
:::

::: solution exr:phie-ph-pspace
Cho $A \in \Sigma_k^p$ với $q$ và $D$. Một máy giữ $y_1, \dots, y_k$ trên một băng và tính giá trị của các lượng từ một cách đệ quy. Với $\exists y_i$, máy đi qua mọi giá trị của $y_i$ theo thứ tự của một bộ đếm và dừng với câu trả lời “có” ở giá trị đầu tiên cho “có”. Với $\forall y_i$, máy dừng với câu trả lời “không” ở lần đầu tiên nhận “không”. Với mỗi bộ giá trị của tất cả các từ, máy quyết định $\langle x, y_1 \cdots y_k \rangle \in D$ có đúng hay không. Việc này cần thời gian $r(2n + 2 + k \, q(n))$, và do đó cần không gian không quá $r(2n + 2 + k \, q(n))$. Các băng chứa $k$ từ và một bit cho mỗi mức. Không gian là $O(k \, q(n) + n) + r(2n + 2 + k \, q(n))$, một đa thức. Vậy $\Sigma_k^p \subseteq \mathrm{PSPACE}$, và $\mathrm{PH} \subseteq \mathrm{PSPACE}$. Thời gian là khoảng $2^{k q(n)}$ lần chạy của $D$.
:::

::: solution exr:phie-p-p
Giả sử $M$ quyết định $L$ với lời sấm $A \in \mathrm{P}$ trong thời gian $p(n)$, và một máy $M_A$ quyết định $A$ trong thời gian $r(n)$, với $r$ không giảm. Một máy không có lời sấm chạy $M$. Ở mỗi câu hỏi $u$, máy này chép $u$ sang một băng làm việc, chạy $M_A$ trên $u$ với băng này làm đầu vào, rồi tiếp tục với câu trả lời. Vì $|u| \leq p(n)$ và có không quá $p(n)$ câu hỏi, thời gian là $O(p(n) (p(n) + r(p(n))))$. Vậy $\mathrm{P}^{\mathrm{P}} \subseteq \mathrm{P}$, và chứng minh này, áp dụng cho một máy không tất định $M$, cho thấy $\mathrm{NP}^{\mathrm{P}} \subseteq \mathrm{NP}$. Các quan hệ bao hàm còn lại đúng vì một máy không bắt buộc phải hỏi.
:::

::: solution exr:phie-p-np
Ta chỉ ra bằng quy nạp rằng $\Sigma_k^p = \mathrm{P}$. Với $k = 0$, đây là định nghĩa. Nếu $\Sigma_k^p = \mathrm{P}$, thì @thm:phie-oracle và @exr:phie-p-p cho $\Sigma_{k+1}^p = \mathrm{NP}^{\Sigma_k^p} = \mathrm{NP}^{\mathrm{P}} = \mathrm{NP} = \mathrm{P}$. Cách không dùng lời sấm: một tập của $\Sigma_{k+1}^p$ có dạng $\exists y \, \langle x, y \rangle \in B$ với $B \in \Pi_k^p$, và $\Pi_k^p = \mathrm{P}$ vì $\mathrm{P}$ đóng với phép lấy phần bù. Vậy tập này thuộc $\mathrm{NP} = \mathrm{P}$.
:::

::: solution exr:phie-ph-pspace-collapse
Ta có $\mathrm{TQBF} \in \mathrm{PSPACE} = \mathrm{PH}$, nên $\mathrm{TQBF} \in \Sigma_k^p$ với một $k$ nào đó. Mỗi tập của $\mathrm{PSPACE}$ quy dẫn được về $\mathrm{TQBF}$ (@thm:spcx-tqbf), nên thuộc $\Sigma_k^p$ theo Phần 4 của @prop:phie-rules. Do đó $\mathrm{PH} \subseteq \mathrm{PSPACE} \subseteq \Sigma_k^p \subseteq \mathrm{PH}$. Đây là @cor:phie-complete-collapse với $C = \mathrm{TQBF}$.
:::

::: solution exr:phie-critical
Cho $\varphi$ có các mệnh đề tuyển $C_1, \dots, C_m$, và gọi $\varphi_i$ là $\varphi$ bỏ đi $C_i$. Gọi $L_1$ là tập các mã $\varphi$ sao cho mọi $\varphi_i$ thỏa được; một chứng chỉ là một danh sách gồm $m$ phép gán, mỗi phép gán cho một $\varphi_i$, nên $L_1 \in \mathrm{NP}$. Gọi $L_2$ là tập các từ không phải là mã của công thức thỏa được; tập này thuộc $\mathrm{coNP}$. Các công thức không thỏa được tối tiểu lập thành tập $L_1 \cap L_2$.
:::

::: solution exr:phie-last-assignment
(a) Ta tìm lần lượt $a_1, a_2, \dots$. Khi $a_1, \dots, a_{i-1}$ đã cố định, hỏi $\mathrm{SAT}$ xem $\varphi$ với $x_1 = a_1, \dots, x_{i-1} = a_{i-1}, x_i = 1$ có thỏa được không, và đặt $a_i = 1$ sau câu trả lời “có” và $a_i = 0$ sau câu trả lời “không”. Câu hỏi đầu tiên kiểm tra rằng $\varphi$ thỏa được. Tổng cộng có $n + 1$ câu hỏi. Vậy $\mathrm{LASTBIT} \in \mathrm{P}^{\mathrm{NP}}$.

(b) Cho $A \in \mathrm{P}^{\mathrm{NP}}$. Theo Phần 3 của @prop:phie-oracle-rules, một máy $M$ quyết định $A$ với lời sấm $\mathrm{SAT}$ trong thời gian $p(n)$, với không quá $p(n)$ câu hỏi. Gọi $V$ là máy tất định nhận $x$, một từ $a$ gồm $p(n)$ câu trả lời được đoán, một bit $r$ và các từ $w_1, \dots, w_{p(n)}$. Máy $V$ chạy $M$ trên $x$ với các câu trả lời $a_j$, ngắt lần chạy sau $p(n)$ bước, và khi phải ngắt thì lấy câu trả lời là $0$. Máy chấp nhận nếu $r$ là câu trả lời của lần chạy này và $w_j$ thỏa $u_j$ với mỗi câu hỏi $u_j$ được hỏi mà có $a_j = 1$. Như trong chứng minh của @thm:phie-sigma-sat, @thm:npcr-short-cook-levin cho một công thức $\psi_x$ ở dạng chuẩn hội, với các biến của $a$ đứng đầu, sau đó là $r$, rồi đến mọi biến khác. Với các giá trị cho trước của $a$, $r$ và các $w_j$, công thức $\psi_x$ thỏa được khi và chỉ khi $V$ chấp nhận. Công thức này được tính trong thời gian đa thức.

Phép gán lớn nhất thỏa công thức có các câu trả lời đúng trong $a$. Giả sử $a_1, \dots, a_{j-1}$ đều đúng. Khi đó $u_j$ đã cố định. Nếu $u_j \in \mathrm{SAT}$, thì có thể có $a_j = 1$ với một $w_j$ thỏa $u_j$, nên phép gán lớn nhất có $a_j = 1$. Nếu $u_j \notin \mathrm{SAT}$, thì không thể có $a_j = 1$. Vậy $a$ đúng, và khi đó $r$ là câu trả lời của $M$ trên $x$. Công thức thỏa được, với $a = 0 \cdots 0$ và $r$ tương ứng. Vậy $x \mapsto \langle \psi_x, p(n) + 1 \rangle$ quy dẫn $A$ về $\mathrm{LASTBIT}$.
:::

::: solution exr:phie-np-cap-conp
Giả sử $N$ quyết định $L$ với một lời sấm $A \in \mathrm{NP} \cap \mathrm{coNP}$ trong thời gian $p(n)$. Cho $V_1$ và $V_0$ là các bộ kiểm chứng cho $A$ và $\overline{A}$. Một máy không tất định không có lời sấm chạy $N$. Ở mỗi câu hỏi $u$, máy đoán một câu trả lời và một chứng chỉ có độ dài đa thức theo $|u| \leq p(n)$, kiểm tra chứng chỉ này bằng $V_1$ sau câu trả lời “có” và bằng $V_0$ sau câu trả lời “không”, và bác bỏ nếu phép kiểm tra thất bại. Mọi nhánh vượt qua các phép kiểm tra đều có các câu trả lời đúng. Vậy máy chấp nhận $x$ khi và chỉ khi $N$ với lời sấm $A$ chấp nhận $x$, và máy chạy trong thời gian đa thức.
:::

::: solution exr:phie-oracle-in-p
Theo @exr:phie-p-p, $\mathrm{P}^A = \mathrm{P}$, nên các phần lõi của $\Sigma_k^{p, A}$ là các tập của $\mathrm{P}$, và $\Sigma_k^{p, A} = \Sigma_k^p$. Tương tự, $\mathrm{NP}^A = \mathrm{NP}$, nên $\mathrm{NP}^{\mathrm{NP}^A} = \mathrm{NP}^{\mathrm{NP}} = \Sigma_2^p$ theo @thm:phie-oracle.
:::

::: solution exr:phie-alternating-path
Đặt $R_0 = \{t\}$, và gọi $R_{i+1}$ là $R_i$ cùng với các đỉnh mà các quy tắc đưa vào từ $R_i$. Các tập này lớn dần, nên $R_n = R_{n+1}$ nếu có $n$ đỉnh, và $R_n$ thỏa mãn các quy tắc và nằm trong mọi tập thỏa mãn các quy tắc. Vậy $R = R_n$.

Máy luân phiên giữ một đỉnh $v$ và một bộ đếm $c$, cả hai trong $O(\log n)$ ô, và bắt đầu với $v = s$ và $c = n$. Nếu $v = t$, máy chấp nhận. Nếu $v \neq t$, và $c = 0$ hoặc $v$ là một đỉnh với mọi không có đỉnh kế tiếp, máy bác bỏ. Ở một đỉnh tồn tại $v$, máy đoán một số $w$ từng bit một trong các trạng thái tồn tại, và bác bỏ nếu $(v, w)$ không phải là một cạnh. Ở một đỉnh với mọi $v$, máy chọn $w$ trong các trạng thái với mọi, và chấp nhận nếu $(v, w)$ không phải là một cạnh. Sau đó máy tiếp tục với $w$ và $c - 1$. Bằng quy nạp theo $c$, máy chấp nhận từ $(v, c)$ khi và chỉ khi $v \in R_c$. Vậy máy quyết định tập này trong không gian $O(\log n)$.

Cách trực tiếp: đánh dấu $t$, rồi lặp lại $n$ lần việc sau: đánh dấu mỗi đỉnh tồn tại có một đỉnh kế tiếp đã được đánh dấu, và mỗi đỉnh với mọi $v$ sao cho $v$ có đỉnh kế tiếp và mọi đỉnh kế tiếp của $v$ đều đã được đánh dấu. Cách này mất thời gian $O(n^3)$. Kết quả này cũng suy ra từ $\mathrm{AL} = \mathrm{P}$ (@cor:phie-ap).
:::

::: solution exr:phie-turing-complete
Ta có $A \in \mathrm{NP}$, nên $\mathrm{NP}^A \subseteq \mathrm{NP}^{\mathrm{NP}} = \Sigma_2^p$. Ngược lại, $\Sigma_2^p = \mathrm{NP}^{\mathrm{SAT}}$. Giả sử $N$ quyết định $L$ với lời sấm $\mathrm{SAT}$ trong thời gian $p(n)$, và $M$ quyết định $\mathrm{SAT}$ với lời sấm $A$ trong thời gian $r(n)$. Chạy $N$, và ở mỗi câu hỏi $u$, chạy $M$ trên $u$ với lời sấm $A$ trên cùng băng câu hỏi đó. Mỗi lần chạy như vậy mất thời gian $r(p(n))$ cộng với thời gian chép $u$, nên $L \in \mathrm{NP}^A$.
:::

::: solution exr:phie-all-words
Giả sử $w$ là một từ có độ dài $n$ mà $M$ không hỏi trên $1^n$ với lời sấm $\emptyset$. Với lời sấm $\{w\}$, lần chạy nhận cùng những câu trả lời, nên đó là cùng một lần chạy với cùng một kết quả. Nhưng các câu trả lời đúng thì khác nhau: “không” cho $\emptyset$ và “có” cho $\{w\}$. Vậy mọi từ có độ dài $n$ đều được hỏi, và lần chạy có ít nhất $2^n$ câu hỏi. Một máy không tất định cần một câu hỏi trên mỗi nhánh: máy đoán $w$ rồi hỏi từ này. Đây là lý do vì sao giai đoạn $i$ trong chứng minh của @thm:phie-baker-gill-solovay cần $p_i(n_i) < 2^{n_i}$.
:::

::: solution exr:phie-simulation
(a) Mỗi tập của $\mathrm{PSPACE} = \mathrm{P}^{\mathrm{TQBF}}$ thuộc $\Sigma_k^{p, \mathrm{TQBF}}$ với một phần lõi bỏ qua các từ đứng sau lượng từ. Ngược lại, cho $A \in \Sigma_k^{p, \mathrm{TQBF}}$ với một phần lõi thuộc $\mathrm{P}^{\mathrm{TQBF}} = \mathrm{PSPACE}$ (@thm:phie-baker-gill-solovay). Máy của @exr:phie-ph-pspace đi qua mọi giá trị của các từ đứng sau lượng từ và quyết định phần lõi trong không gian đa thức. Vậy $A \in \mathrm{PSPACE}$.

(b) Một chứng minh tương đối hóa được sẽ cho thấy $\Sigma_2^{p, X} \neq \Sigma_1^{p, X}$ với mọi lời sấm $X$. Với $X = \mathrm{TQBF}$, cả hai lớp đều là $\mathrm{PSPACE}$ theo (a). Vậy không có chứng minh nào như thế. Một phép mô phỏng chạy một máy từng bước một và coi mỗi câu hỏi là một bước, nên dùng được với mọi lời sấm, và phép chéo hóa trên một danh sách các máy cũng vậy.
:::

::: solution exr:phie-root-two
Ta làm theo chứng minh của @thm:phie-fortnow với $g(n) = n^2 + 2$ và $f(n) = \lfloor n^e \rfloor + 2$, trong đó $e$ là một số hữu tỉ với $c (c + \varepsilon) < e < 2$. Cho $L \in \mathrm{NTIME}(g) \setminus \mathrm{NTIME}(f)$. @lem:phie-solver, với các số mũ $c$ và $\varepsilon$ thay cho $1.2$ và $0.2$, cho một máy quyết định $L$ với thời gian $t \approx n^{2c}$ và không gian $s \approx n^{2\varepsilon}$, sai khác các lũy thừa của $\log n$. Lấy $k \approx n^{c - \varepsilon}$, để $k^2 s \approx t$. Vì $c \geq 1$ và $c (c + \varepsilon) < 2$, ta có $\varepsilon < 1 \leq c$, nên $k$ tăng. @lem:phie-cut cho $Q \in \mathrm{NTIME}(m + 1)$ với $m \approx ks \approx n^{c + \varepsilon} \geq n$. Áp dụng @lem:phie-solver vào $Q$, ta được thời gian khoảng $m^c \approx n^{c (c + \varepsilon)}$. Khi đoán $C$, ta được $L \in \mathrm{NTIME}(f)$, một mâu thuẫn. Khi $\varepsilon \to 0$, điều kiện trở thành $c^2 < 2$, nên mọi $c < \sqrt{2}$ đều được phép với một $\varepsilon$ đủ nhỏ.
:::

::: solution exr:phie-sparse
Cho $|S \cap \{0, 1\}^{\leq r}| \leq d(r)$ với một đa thức $d$, và gọi số này là $c(r)$, tức là *số từ của $S$ có độ dài không quá $r$*. Tập các cặp $\langle 1^r, s \rangle$ với $c(r) \geq s$ thuộc $\mathrm{NP}$: một chứng chỉ liệt kê $s$ từ khác nhau của $S$ có độ dài không quá $r$, mỗi từ kèm chứng chỉ của nó. Vậy một máy với một lời sấm trong $\mathrm{NP}$ tìm được $c(r)$ bằng phép tìm kiếm nhị phân với khoảng $\log d(r)$ câu hỏi.

Cho $A \in \Sigma_2^p$, với $x \in A$ khi và chỉ khi $\exists y \, \langle x, y \rangle \in B$, trong đó $|y| = q(|x|)$ và $B \in \mathrm{coNP}$. Phần bù của $B$ quy dẫn được về $\mathrm{SAT}$, nên $B \leq_T^p \mathrm{SAT} \leq_T^p S$, và một máy $M$ quyết định $B$ với lời sấm $S$ trong thời gian $r(m)$ trên các đầu vào có độ dài $m$. Một máy tất định cho $A$ tính $m = 2|x| + 2 + q(|x|)$ và số $c(r(m))$. Sau đó máy đặt một câu hỏi gửi tới $\mathrm{NP}$, về một từ $y$ và một danh sách gồm $c(r(m))$ từ khác nhau của $S$ có độ dài không quá $r(m)$, mỗi từ kèm một chứng chỉ. Có một từ $y$ và một danh sách như vậy để $M$ chấp nhận $\langle x, y \rangle$ trong vòng $r(m)$ bước, khi $M$ nhận câu trả lời “có” cho đúng các từ trong danh sách, hay không? Danh sách này gồm toàn bộ các từ của $S$ có độ dài đến $r(m)$, nên các câu trả lời đó là đúng. Do đó $A \in \mathrm{P}^{\mathrm{NP}} = \Delta_2^p$. Vậy $\Sigma_2^p \subseteq \Delta_2^p \subseteq \Pi_2^p$, và @thm:phie-collapse cho $\mathrm{PH} = \Sigma_2^p = \Delta_2^p$.
:::

::: solution exr:phie-compute
Các phép kiểm thử của gói tạo các đồ thị bằng bộ sinh PCG của Go, với các hạt giống $(n, 7)$. Trên $100$ đồ thị, các tổng như sau. Với $n = 16$, tổng của $\alpha$ là $495$, `Search` hỏi $400$ câu hỏi và `Doubling` hỏi $600$ câu hỏi; với $n = 32$, các số tương ứng là $639$, $500$ và $602$; với $n = 64$, các số tương ứng là $816$, $600$ và $798$. Hàm `Search` hỏi $\lceil \log (n + 1) \rceil$ câu hỏi hoặc kém số đó đúng một câu. Hàm `Doubling` hỏi khoảng $2 \log \alpha + 1$ câu hỏi. Vì $\alpha(G)$ vào khoảng $2 \log n$ với phần lớn các đồ thị như vậy, `Doubling` hỏi khoảng $2 \log \log n$ câu hỏi và tốt hơn khi $n$ lớn, nhưng với $n = 64$ thì chưa.
:::

::: solution exr:phie-lean
Dùng quy nạp theo $j$, bắt đầu từ $k$. Giả sử $\sigma_j \subseteq \sigma_k$. Nếu $A \in \pi_j$, thì $A^c \in \sigma_j \subseteq \sigma_k \subseteq \pi_k$, nên $(A^c)^c = A \in \sigma_k$. Vậy $\pi_j \subseteq \sigma_k$, và $\sigma_{j+1} = E(\pi_j) \subseteq E(\sigma_k) \subseteq \sigma_k$.

```lean
import Mathlib.Order.Monotone.Basic
import Mathlib.Order.BooleanAlgebra.Set

theorem collapse {β : Type*} (E : Set (Set β) → Set (Set β)) (hE : Monotone E)
    (σ π : ℕ → Set (Set β)) (hπ : ∀ k, π k = {A | Aᶜ ∈ σ k})
    (hσ : ∀ k, σ (k + 1) = E (π k)) (hmerge : ∀ k, E (σ k) ⊆ σ k)
    (k : ℕ) (h : σ k ⊆ π k) : ∀ j, k ≤ j → σ j ⊆ σ k := by
  intro j hj
  induction j, hj using Nat.le_induction with
  | base => exact fun _ hA => hA
  | succ j _ ih =>
    rw [hσ j]
    have hj : π j ⊆ σ k := by
      intro A hA
      rw [hπ] at hA
      have hc : Aᶜ ∈ π k := h (ih hA)
      rw [hπ] at hc
      simpa using hc
    exact (hE hj).trans (hmerge k)
```

Trong hệ phân cấp, $\sigma_k$ ứng với $\Sigma_{k+1}^p$, vì $E(\mathrm{P}) = \mathrm{NP}$. Khi đó $E$ là lượng từ tồn tại trên các từ có độ dài đa thức, và $E(\sigma_k) \subseteq \sigma_k$ là Phần 3 của @prop:phie-rules.
:::
