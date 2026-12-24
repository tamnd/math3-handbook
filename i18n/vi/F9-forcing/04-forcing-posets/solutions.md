---
title: "Lời giải"
source: content/F9-forcing/04-forcing-posets/solutions.md
source_hash: "3f6c31a8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fpos-opening
1. Không. Mẩu $p_3$ nói rằng 0 thuộc $b$, còn 1 và 2 không thuộc $b$. Tất cả những điều này cũng đúng với $a_5$. Mở rộng $p_3 \cup \{(3, 1)\}$ đáp ứng yêu cầu, vì $3 \notin a_5$. Một mở rộng khác là $p_3 \cup \{(5, 0)\}$.
2. Mong muốn thứ nhất không phải là yêu cầu: một mẩu với $5 \in b$ không có mở rộng nào đáp ứng nó. Mong muốn thứ hai là một yêu cầu, vì mỗi mẩu còn để tự do một bội nào đó của 5. Mong muốn thứ ba cũng là một yêu cầu. Cho trước một mẩu, lấy một số $m$ lớn và quyết định về mọi số còn tự do nhỏ hơn $m$: cho các số chẵn vào $b$ và để các số lẻ ở ngoài $b$. Nếu $m$ đủ lớn thì các số chẵn thắng.
3. Cho $n \in \omega$, và đặt $D$ là tập các mẩu $p$ với $p(q) = 1$ với một số nguyên tố $q \ge n$ nào đó. Mỗi mẩu chỉ quyết định về hữu hạn số, nên có một số nguyên tố $q \ge n$ còn tự do, và $D$ là một yêu cầu. Yêu cầu này thuộc $M$, vì $M$ định nghĩa được nó. Vậy $b$ chứa một số nguyên tố $q \ge n$. Điều này đúng với mỗi $n$.
:::

::: answer chk:fpos-posets
1. Hai điều kiện $p$ và $q$ tương thích, với mở rộng chung lớn nhất $\{(0, 1), (3, 0), (5, 1)\}$. Hai điều kiện $p$ và $r$ tương thích, với mở rộng chung lớn nhất $\{(0, 1), (3, 0), (5, 0)\}$. Hai điều kiện $q$ và $r$ không tương thích, vì vị trí 5.
2. Tập này không trù mật, vì một điều kiện có bốn phần tử không có mở rộng nào thuộc tập này. Tập này tiền trù mật: một điều kiện có không quá ba phần tử có một mở rộng với đúng ba phần tử, và một điều kiện lớn hơn thì mở rộng một điều kiện có ba phần tử. Bao đóng xuống dưới là $\{p : |p| \ge 3\}$.
3. Cho $m < n$. Các dãy $0^m 1$ và $0^n 1$ khác nhau ở vị trí $m$, nên chúng không tương thích. Cho $s$ là một dãy bất kỳ. Nếu $s = 0^n$ thì $s$ là một đoạn đầu của $0^n 1$. Trong trường hợp còn lại, đặt $k$ là số các số 0 đứng trước số 1 đầu tiên trong $s$. Khi đó $0^k 1$ là một đoạn đầu của $s$. Vậy $s$ tương thích với một phần tử của tập này.
4. Cho $b$ là một tập vô hạn. Nếu $b \cap X$ vô hạn thì tập này là một mở rộng của $b$ thuộc tập đang xét. Trong trường hợp còn lại, $b \setminus X$ vô hạn, và nó thuộc tập đang xét. Vậy tập đang xét trù mật. Tập này mở, vì một tập con của $a$ giữ tính chất của $a$.
:::

::: answer chk:fpos-generic
1. Có 9 bộ lọc. Ở đây một bộ lọc $G$ là hữu hạn, nên nó chứa một mở rộng chung $p$ của mọi phần tử của nó, và $G = \{q : p \le q\}$. Mỗi điều kiện trong chín điều kiện cho một bộ lọc khác nhau. Bốn điều kiện có hai giá trị tạo thành một tập trù mật. Vậy một bộ lọc generic chứa một trong bốn điều kiện này, và bốn bộ lọc tương ứng gặp mọi tập trù mật. Có 4 bộ lọc generic.
2. Câu trả lời là có cho cả hai câu hỏi. Tập $\{p : |p| \ge 1000\}$ trù mật và thuộc $M$, nên có một $q \in G$ với ít nhất 1000 phần tử. Một tập con của $q$ có đúng 1000 phần tử yếu hơn $q$, nên nó thuộc $G$. Các điều kiện có 1000 vị trí liên tiếp với giá trị 1 cũng tạo thành một tập trù mật thuộc $M$.
3. Giả sử $G \cap D$ hữu hạn. Khi đó có một $r \in G$ sao cho $r \le d$ với mọi $d \in G \cap D$. Đặt $D' = \{d \in D : r \not\le d\}$. Tập này thuộc $M$ và $G \cap D' = \emptyset$. Ta chỉ ra rằng $D'$ trù mật, và đây là một mâu thuẫn. Cho $p \in \mathbb{P}$, cho $q_1, q_2$ là hai mở rộng không tương thích của $p$, và lấy $d_1, d_2 \in D$ với $d_1 \le q_1$ và $d_2 \le q_2$. Nếu $r \le d_1$ và $r \le d_2$ thì $r$ là một mở rộng chung của $q_1$ và $q_2$. Điều này không thể xảy ra, nên $d_1$ hoặc $d_2$ thuộc $D'$.
:::

::: answer chk:fpos-what-it-does
1. Với mỗi $N$, mô hình $M$ chứa tập các điều kiện $p$ sao cho $p(n) = p(n + 1) = p(n + 2)$ với một $n \ge N$ nào đó. Tập này trù mật: lấy $n \ge N$ lớn hơn mọi phần tử của $\operatorname{dom}(p)$, và thêm ba giá trị bằng nhau. Vậy với mỗi $N$ có một $n \ge N$ như vậy.
2. Cho $\alpha < \lambda$. Khi đó $\alpha + 1 < \lambda$. Mô hình $M$ chứa tập các $p$ sao cho $p(n) = \alpha$ và $p(n + 1) = \alpha + 1$ với một $n$ nào đó, và tập này trù mật, vì ta có thể chọn $n$ lớn hơn mọi phần tử của $\operatorname{dom}(p)$.
3. Cho $N \in \omega$. Mô hình $M$ chứa tập các $p$ sao cho $p(\alpha, n) = p(\beta, n)$ với một $n \ge N$ nào đó. Tập này trù mật: lấy một cột $n \ge N$ mà $p$ không quyết định gì, và thêm hai giá trị bằng nhau.
4. Không. Theo phần 3 của @prop:fpos-equivalent, $G$ gặp mỗi tập tiền trù mật thuộc $M$.
:::

::: answer chk:fpos-baire
1. Tập $U_D$ là tập mọi $x$ có ít nhất một giá trị 1. Đây là $2^\omega$ bỏ đi dãy hằng 0. Tập này trù mật, vì $D$ tiền trù mật. (Tập $D$ cũng trù mật: ta có thể thêm giá trị 1 ở một vị trí còn tự do.)
2. Đó là tập $D = \{p : p(k) \ne a(k) \text{ với một } k \in \operatorname{dom}(p)\}$. Nếu $x \ne a$ thì có một phần ngắn của $x$ thuộc $D$. Và $a$ không thuộc $N_p$ nào với $p \in D$.
3. Có. Hàm $p = \{(0, 1), (1, 5), (2, 6)\}$ tăng nghiêm ngặt, nên phần 3 của @thm:fpos-back-and-forth với $A = B = \mathbb{Q}$ cho phép đẳng cấu này. Ánh xạ thứ hai không tồn tại: ta có $0 < 1$, nhưng các giá trị là 1 và 0.
:::

::: answer chk:fpos-completion
1. Tập thứ nhất là mở chính quy, vì bao đóng của nó là $[0, 1] \cup [2, 3]$. Bao đóng của $\mathbb{R} \setminus \{0\}$ là $\mathbb{R}$, nên $\neg \neg U = \mathbb{R}$. Với tập thứ ba, $\neg \neg U = (0, 2) \cup (3, 4)$.
2. Các tập mở chính quy là $\emptyset$, $\{a\}$, $\{b\}$ và $\mathbb{P}$. Đại số này có 4 phần tử, với các nguyên tử $e(a) = \{a\}$ và $e(b) = \{b\}$.
3. Đặt $b = \bigvee \{e(d) : d \in D\}$. Khi đó $b \ne 1$ khi và chỉ khi $\neg b \ne 0$, tức là khi và chỉ khi $e(p) \le \neg b$ với một $p$ nào đó. Điều kiện này nói rằng $e(p) \wedge b = 0$. Theo luật cho cận trên nhỏ nhất của các tập vô hạn, nó tương đương với $e(p) \wedge e(d) = 0$ với mọi $d \in D$, tức là $p \perp d$ với mọi $d \in D$. Có một $p$ như vậy khi và chỉ khi $D$ không tiền trù mật.
4. Theo phần 2 của @thm:fpos-completion, $e(a) \le e(b)$ nói rằng $c \cap b$ vô hạn với mỗi tập vô hạn $c \subseteq a$. Nếu $a \setminus b$ hữu hạn thì điều này đúng. Nếu $a \setminus b$ vô hạn thì điều này sai với $c = a \setminus b$.
:::

::: answer chk:fpos-embeddings
1. Một thu gọn là $q \restriction E = \{(0, 1), (4, 0)\}$, và một thu gọn khác là $\{(0, 1), (2, 0), (4, 0)\}$. Mỗi mở rộng của một thu gọn là một thu gọn.
2. Ta có $j(0, 0, 2) = 11001$. Từ $0101 = 0^1\, 1\, 0^1\, 1$, ta được $s = (1, 1)$. Một hàm $\omega \to \omega$ cho một dãy có vô hạn số 1. Vậy những dãy còn thiếu là các dãy chỉ có hữu hạn số 1.
3. Cho $q \in \mathbb{Q}$, và lấy $p \in \mathbb{P}$ với $i(p) \le q$. Cho $r$ và $r'$ là hai mở rộng không tương thích của $p$. Khi đó $i(r)$ và $i(r')$ không tương thích, và cả hai đều nằm dưới $i(p) \le q$.
:::

::: answer chk:fpos-homogeneous
1. Các vị trí chung là 1 và 4. Tại vị trí 1, tự đẳng cấu đổi chỗ hai giá trị 1 và 0. Tại vị trí 4, cả hai giá trị là 0, nên không có gì thay đổi. Ta được $i(p) = \{(0, 1), (1, 0), (4, 0)\}$ và $i(q) = \{(1, 1), (4, 0), (5, 1)\}$. Bây giờ $i(p) \cup q$ là một điều kiện.
2. Có. Cặp không tương thích duy nhất là $a, b$. Ánh xạ đổi chỗ $a$ và $b$ là một tự đẳng cấu, và nó gửi $a$ đến $b$.
3. Tập thứ nhất là bất biến. Có đúng $2^{|p|}$ điều kiện yếu hơn $p$ hoặc bằng $p$, và một tự đẳng cấu giữ nguyên số này. Tập thứ hai không bất biến: phép đổi chỗ hai vị trí 0 và 1 là một tự đẳng cấu, và nó gửi $\{(0, 0)\}$ đến $\{(1, 0)\}$.
:::

::: answer chk:fpos-computing
1. Ta có $19 = 2 \cdot 9 + 0 \cdot 3 + 1$. Vậy giá trị tại 0 là 0, vị trí 1 còn tự do, và giá trị tại 2 là 1. Điều kiện cần tìm là $\{(0, 0), (2, 1)\}$. Điều kiện $\{(0, 1), (2, 0)\}$ có số $2 \cdot 1 + 1 \cdot 9 = 11$.
2. Ta có $n(\mathbb{1}) = \emptyset$, $n(a) = \{b\}$ và $n(b) = \{a\}$. Các giao là $\mathbb{P}$ (giao của họ rỗng), $\emptyset$, $\{b\}$ và $\{a\}$. Đây là bốn tập mở chính quy.
3. Nếu không có mở rộng nào của $p_{k - 1}$ thuộc $D_k$, thì việc tìm kiếm ở bước 2 đi qua vô hạn điều kiện mà không tìm thấy gì.
:::

## Bài tập

::: solution exr:fpos-fn32-size
Với mỗi vị trí trong 3 vị trí có ba trường hợp: không có giá trị, giá trị 0 hoặc giá trị 1. Vậy có $3^3 = 27$ điều kiện. Trong $\operatorname{Fn}(n, k)$ có $k + 1$ trường hợp cho mỗi vị trí trong $n$ vị trí, nên có $(k + 1)^n$ điều kiện.
:::

::: solution exr:fpos-no-meet
Đặt $\mathbb{P} = \{\mathbb{1}, a, b, c, d\}$, trong đó $c$ và $d$ đều nằm dưới $a$ và nằm dưới $b$, và ngoài ra không có hai phần tử khác nhau nào so sánh được, trừ khi một trong hai là $\mathbb{1}$. Các mở rộng chung của $a$ và $b$ là $c$ và $d$. Không phần tử nào trong hai phần tử này nằm dưới phần tử kia, nên không có mở rộng chung lớn nhất.
:::

::: solution exr:fpos-even-size
Cho $p$ là một điều kiện. Nếu $|p|$ chẵn thì $p$ thuộc tập này. Nếu $|p|$ lẻ thì ta thêm một giá trị ở một vị trí còn tự do và được một mở rộng có số phần tử chẵn. Vậy tập này trù mật. Tập này không mở: $\emptyset$ thuộc tập này, còn mở rộng $\{(0, 0)\}$ của nó thì không.
:::

::: solution exr:fpos-minimal-conditions
Cho $D$ là một tập trù mật và $m$ là một điều kiện tối tiểu. Có một $d \in D$ mở rộng $m$, nên $d = m$ và $m \in D$.

Cho $p \in \mathbb{P}$. Nếu $p$ không tối tiểu, ta lấy một mở rộng $p_1 \ne p$. Nếu $p_1$ không tối tiểu, ta lấy một mở rộng $p_2 \ne p_1$, và cứ thế tiếp tục. Không có điều kiện nào xuất hiện hai lần: nếu $p_i = p_j$ với $i < j$ thì $p_j \le p_{i + 1} \le p_i = p_j$, nên $p_{i + 1} = p_i$, trái với cách chọn. Vì $\mathbb{P}$ hữu hạn, ta đi đến một điều kiện tối tiểu nằm dưới $p$.
:::

::: solution exr:fpos-minimal
*Phần 1.* Tập $G = \{q : p \le q\}$ chứa $\mathbb{1}$, và nó đóng lên trên. Hai phần tử bất kỳ của $G$ có mở rộng chung $p \in G$. Nếu $D$ trù mật thì có một $d \in D$ mở rộng $p$. Vậy $d = p$, và $p \in G \cap D$.

*Phần 2.* Đặt $G$ là tập mọi $q$ tương thích với $p$. Tập này chứa $\mathbb{1}$, và nó đóng lên trên. Cho $q, q' \in G$. Lấy một mở rộng chung $r$ của $p$ và $q$, và một mở rộng chung $r'$ của $p$ và $q'$. Cả $r$ và $r'$ đều mở rộng $p$, nên theo giả thiết chúng có một mở rộng chung $s$. Khi đó $s \le p$, nên $s \in G$, và $s$ mở rộng $q$ và $q'$. Nếu $D$ trù mật thì có một $d \in D$ mở rộng $p$, và $d \in G$.
:::

::: solution exr:fpos-no-full-generic
Cho $G$ là một bộ lọc. Các phần tử của $G$ đôi một tương thích, nên $g = \bigcup G$ là một hàm. Nếu $g$ không có giá trị tại một $n$ nào đó thì $G$ không gặp tập trù mật $\{p : n \in \operatorname{dom}(p)\}$. Nếu $g$ có giá trị tại mỗi $n$, đặt $D$ là tập các điều kiện khác $g$ ở một vị trí nào đó. Tập này trù mật theo @ex:fpos-dense, và $G$ không gặp tập này, vì mỗi phần tử của $G$ là một phần của $g$.
:::

::: solution exr:fpos-values-on-set
Tập này là $J$. Với $j \in J$, đặt $D_j = \{p : p(n) = j \text{ với một } n \in A \cap \operatorname{dom}(p)\}$. Tập này thuộc $M$, vì $A \in M$. Tập này trù mật: $A$ vô hạn và $p$ hữu hạn, nên có một $n \in A$ còn tự do. Vậy $G$ gặp $D_j$, và $g$ nhận giá trị $j$ trên $A$.

Với $A \notin M$, khẳng định này có thể sai. Cố định $j_0 \in J$ và đặt $A = \{n : g(n) = j_0\}$. Tập này vô hạn: với mỗi $N$, phần đầu của lời giải, áp dụng cho tập $\omega \setminus N \in M$, cho một $n \ge N$ với $g(n) = j_0$. Nhưng $\{g(n) : n \in A\} = \{j_0\} \ne J$. Theo phần đầu, tập $A$ này không thuộc $M$.
:::

::: solution exr:fpos-infinitely-often
Cho $k, N \in \omega$. Mô hình $M$ chứa tập các điều kiện $p$ sao cho $p(n) = k$ với một $n \ge N$ nào đó. Tập này trù mật, vì có một $n \ge N$ còn tự do. Vậy $g(n) = k$ với một $n \ge N$ nào đó. Vì $N$ là một số bất kỳ, hàm $g$ nhận giá trị $k$ vô hạn lần.

Cho $f \in M$. Vì $f \in M$, mô hình $M$ chứa tập các $p$ sao cho $p(n) > f(n)$ với một $n \ge N$ nào đó. Tập này trù mật: lấy một $n \ge N$ còn tự do và thêm giá trị $f(n) + 1$. Vậy với mỗi $N$ có một $n \ge N$ với $g(n) > f(n)$.
:::

::: solution exr:fpos-regular-union
Các tập $(0, 1)$ và $(1, 2)$ là mở chính quy. Hợp của chúng không phải là mở chính quy, như ví dụ với @fig:fpos-regular-open cho thấy. Cận trên nhỏ nhất là $\neg \neg \bigl( (0, 1) \cup (1, 2) \bigr) = (0, 2)$.

Nếu $U$ trù mật và mở thì $\operatorname{int} \overline{U} = \operatorname{int} \mathbb{R} = \mathbb{R}$. Vậy trong các tập mở trù mật, chỉ có $\mathbb{R}$ là mở chính quy.
:::

::: solution exr:fpos-separative-quotient
*Phần 1.* Mỗi mở rộng của $p$ tương thích với $p$, nên $p \preceq p$. Cho $p \preceq q \preceq q'$ và $r \le p$. Khi đó $r$ và $q$ có một mở rộng chung $t$. Vì $t \le q$, các điều kiện $t$ và $q'$ có một mở rộng chung $u$. Ta có $u \le t \le r$, nên $r$ tương thích với $q'$. Nếu $p \le q$ thì mỗi mở rộng của $p$ là một mở rộng của $q$, nên nó tương thích với $q$.

*Phần 2.* Theo phần 1, $\approx$ là một quan hệ tương đương. Ta viết $[p]$ cho lớp của $p$. Quan hệ $[p] \le [q] \iff p \preceq q$ không phụ thuộc vào cách chọn $p$ và $q$ trong các lớp của chúng, vì $\preceq$ bắc cầu. Quan hệ này phản xạ và bắc cầu, và $[\mathbb{1}]$ là lớp lớn nhất.

Ta khẳng định rằng $[p] \perp [q]$ khi và chỉ khi $p \perp q$. Nếu $r$ là một mở rộng chung của $p$ và $q$ thì $[r]$ là một mở rộng chung của $[p]$ và $[q]$. Bây giờ cho $s \preceq p$ và $s \preceq q$. Vì $s$ mở rộng chính nó, $s$ và $p$ có một mở rộng chung $t$. Vì $t \le s$, các điều kiện $t$ và $q$ có một mở rộng chung $u$. Vậy $u \le p$ và $u \le q$.

Cho $[p] \not\le [q]$. Khi đó có một $r \le p$ không tương thích với $q$. Vậy $[r] \le [p]$, và $[r] \perp [q]$ theo khẳng định trên. Điều này chỉ ra rằng thương là phân tách.

*Phần 3.* Ánh xạ này giữ thứ tự theo phần 1 và giữ tính không tương thích theo khẳng định trên. Mỗi lớp là một giá trị của ánh xạ, nên với mỗi $[q]$ có một $r$ với $[r] \le [q]$, chẳng hạn $r = q$.
:::

::: solution exr:fpos-same-completion
Cho $\mathbb{P}$ là một trong hai poset này. Poset $\mathbb{P}$ đếm được và không có nguyên tử. Theo @thm:fpos-countable-atomless, có một phép nhúng trù mật $j: \omega^{<\omega} \to \mathbb{P}$. Cho $e: \mathbb{P} \to \operatorname{RO}(\mathbb{P})^+$ là ánh xạ của @thm:fpos-completion. Ta kiểm tra ba tính chất cho $f = e \circ j$.

- Nếu $s \le t$ thì $j(s) \le j(t)$ và $f(s) \le f(t)$.
- Nếu $s \perp t$ thì $j(s) \perp j(t)$ và $f(s) \wedge f(t) = 0$.
- Với $b \ne 0$ có một $p$ với $e(p) \le b$, và có một $s$ với $j(s) \le p$. Vậy $f(s) \le b$.

Theo phần 3 của @thm:fpos-completion, $\operatorname{RO}(\omega^{<\omega})$ đẳng cấu với $\operatorname{RO}(\mathbb{P})$. Vậy cả hai poset có bổ sung đầy đủ đẳng cấu với $\operatorname{RO}(\omega^{<\omega})$. Chứng minh này dùng được cho mỗi poset đếm được không có nguyên tử.
:::

::: solution exr:fpos-tree-branch
Hai phần tử của $G$ là tương thích, nên một phần tử là đoạn đầu của phần tử kia. Vậy $x = \bigcup G$ là một dãy.

*Dãy này vô hạn.* Cho $s \in T$. Trong hai mở rộng không tương thích của $s$, có ít nhất một mở rộng khác $s$, nên nó dài hơn $s$. Lặp lại việc này, ta được các mở rộng có độ dài lớn tùy ý. Vậy tập $\{s \in T : s \text{ có độ dài ít nhất là } n\}$ trù mật. Tập này thuộc $M$, và $G$ gặp nó với mỗi $n$. Điều này cũng cho thấy $x \restriction n$ là một đoạn đầu của một phần tử của $T$, nên $x \restriction n \in T$.

*Dãy này mới.* Giả sử $x \in M$. Khi đó $M$ chứa tập $D$ gồm mọi $s \in T$ không phải là đoạn đầu của $x$. Tập này trù mật, vì hai mở rộng không tương thích của một dãy không thể cùng là đoạn đầu của $x$. Vậy $G$ có một phần tử thuộc $D$. Nhưng mỗi phần tử của $G$ là một đoạn đầu của $x$.
:::

::: solution exr:fpos-almost-disjoint
Một song ánh từ $\omega$ đến $2^{<\omega}$ chuyển các tập vô hạn thành các tập vô hạn, nên ta có thể làm việc với các tập con vô hạn của $2^{<\omega}$. Với $x \in 2^\omega$, đặt $A_x = \{x \restriction n : n \in \omega\}$. Đây là tập các đỉnh trên nhánh $x$, và tập này vô hạn. Cho $x \ne y$, và đặt $m$ là vị trí đầu tiên với $x(m) \ne y(m)$. Một dãy thuộc $A_x \cap A_y$ có độ dài không vượt quá $m$. Vậy $A_x \cap A_y$ hữu hạn, và $A_x \perp A_y$. Tập $\{A_x : x \in 2^\omega\}$ là một phản xích có $2^{\aleph_0} = \mathfrak{c}$ phần tử.
:::

::: solution exr:fpos-countable-dense-subset
Đặt $B = \operatorname{RO}(\mathbb{P})$. Với $b \in B^+$ có một $r \in \mathbb{P}$ với $e(r) \le b$, và có một $d \in D$ với $d \le r$. Vậy $e(d) \le b$.

*Các nguyên tử.* Đặt $S$ là tập các nguyên tử của $B$. Với một nguyên tử $b$, ta được $b = e(d)$ với một $d \in D$ nào đó. Vậy $S$ đếm được. Đặt $c = \bigvee S$. Với $u \in B^+$, đặt $B_u = \{b \in B : b \le u\}$. Đây là một đại số Boole đầy đủ với phần tử lớn nhất $u$ và phần bù $u \wedge \neg b$. Nếu $c \ne 0$ và $\neg c \ne 0$ thì ánh xạ $b \mapsto (b \wedge c, b \wedge \neg c)$ là một phép đẳng cấu từ $B$ đến $B_c \times B_{\neg c}$, với nghịch đảo $(x, y) \mapsto x \vee y$. Nếu $\neg c = 0$ thì $B = B_c$. Nếu $c = 0$ thì $B = B_{\neg c}$.

*Phần nằm dưới $c$.* Cho $c \ne 0$. Ta gửi $b \le c$ đến $\{s \in S : s \le b\}$, và gửi $T \subseteq S$ đến $\bigvee T$. Cả hai ánh xạ giữ thứ tự. Theo luật cho cận trên nhỏ nhất của các tập vô hạn, $b = b \wedge c = \bigvee \{b \wedge s : s \in S\}$, và $b \wedge s$ là $s$ hoặc $0$ vì $s$ là một nguyên tử. Vậy $b = \bigvee \{s \in S : s \le b\}$. Nếu $s \in S$ không thuộc $T$ thì $s \wedge t = 0$ với mọi $t \in T$, nên $s \wedge \bigvee T = 0$ và $s \not\le \bigvee T$. Vậy hai ánh xạ là nghịch đảo của nhau, và $B_c \cong \mathcal{P}(S)$.

*Phần nằm dưới $\neg c$.* Cho $\neg c \ne 0$. Đặt $\mathbb{Q}$ là tập các $d \in D$ với $e(d) \le \neg c$, với thứ tự của $\mathbb{P}$ và thêm một phần tử lớn nhất mới $\mathbb{1}$. Tập này đếm được. Đặt $f(d) = e(d)$ và $f(\mathbb{1}) = \neg c$. Ánh xạ $f: \mathbb{Q} \to B_{\neg c}^+$ này có ba tính chất của @thm:fpos-completion:

- Ánh xạ này giữ thứ tự.
- Giả sử $d$ và $d'$ có một mở rộng chung $r$ trong $\mathbb{P}$, và lấy $d'' \in D$ với $d'' \le r$. Khi đó $e(d'') \le e(d) \le \neg c$, nên $d'' \in \mathbb{Q}$. Vậy các điều kiện không tương thích trong $\mathbb{Q}$ cũng không tương thích trong $\mathbb{P}$, và các giá trị của chúng có cận dưới lớn nhất là 0.
- Dưới mỗi $b \ne 0$ thỏa mãn $b \le \neg c$ có một $e(d)$ với $d \in D$, và $d$ này thuộc $\mathbb{Q}$.

Vậy $B_{\neg c} \cong \operatorname{RO}(\mathbb{Q})$. Ta chỉ ra rằng $\mathbb{Q}$ không có nguyên tử. Cho $q \in \mathbb{Q}$. Không có nguyên tử nào nằm dưới $\neg c$, nên có một $x$ với $0 < x < f(q)$. Lấy $d_1, d_2 \in \mathbb{Q}$ với $e(d_1) \le x$ và $e(d_2) \le f(q) \wedge \neg x$. Hai điều kiện này không tương thích. Chúng nằm dưới $q$, vì $\mathbb{P}$ phân tách và do đó từ $e(d_i) \le e(q)$ suy ra $d_i \le q$. Theo lời giải của @exr:fpos-same-completion, $\operatorname{RO}(\mathbb{Q}) \cong \operatorname{RO}(\operatorname{Fn}(\omega, 2))$.

*Các ví dụ.* Poset $\{\mathbb{1}, a, b\}$ với $a \perp b$ cho $\mathcal{P}(S)$ với hai nguyên tử. Poset $\operatorname{Fn}(\omega, 2)$ cho trường hợp thứ hai. Với trường hợp thứ ba, lấy một phần tử lớn nhất $\mathbb{1}$, một điều kiện $a$, và một bản sao của $\operatorname{Fn}(\omega, 2)$ mà mỗi điều kiện trong đó không tương thích với $a$. Ở đây $S = \{e(a)\}$.
:::

::: solution exr:fpos-two-colors
Đặt $\mathbb{P}$ là tập mọi hàm hữu hạn tăng nghiêm ngặt $p$ từ một phần của $A$ đến $B$ sao cho $a$ và $p(a)$ có cùng màu với mỗi $a \in \operatorname{dom}(p)$. Thứ tự là $\supseteq$.

Các tập $D_a = \{p : a \in \operatorname{dom}(p)\}$ trù mật. Cho $p = \{(a_1, b_1), \dots, (a_n, b_n)\}$ với $a_1 < \dots < a_n$, và cho $a \notin \operatorname{dom}(p)$. Nếu $a_i < a < a_{i + 1}$ thì giữa $b_i$ và $b_{i + 1}$ có một phần tử $b$ có cùng màu với $a$. Nếu $a < a_1$, ta lấy $b' < b_1$; phần tử này tồn tại vì $B$ không có đầu mút. Giữa $b'$ và $b_1$ có một phần tử $b$ có cùng màu với $a$. Trường hợp $a > a_n$ cũng tương tự. Nếu $n = 0$, ta lấy một $b \in B$ bất kỳ có cùng màu với $a$. Trong mọi trường hợp, $p \cup \{(a, b)\} \in D_a$. Đổi vai trò của $A$ và $B$ cho nhau, ta thấy các tập $E_b = \{p : b \in \operatorname{ran}(p)\}$ trù mật.

Có đếm được tập trù mật như vậy. Vậy có một bộ lọc $G$ gặp tất cả các tập này, và như trong chứng minh của @thm:fpos-back-and-forth, hàm $\bigcup G$ là một phép đẳng cấu từ $A$ đến $B$. Phép đẳng cấu này giữ nguyên các màu, vì mỗi cặp của nó thuộc một $p \in G$ nào đó.
:::

::: solution exr:fpos-stone
1. Cho $a \ne 0$. Tập $\{b : a \le b\}$ là một bộ lọc thực sự chứa $a$. Hợp của một xích khác rỗng gồm các bộ lọc thực sự là một bộ lọc thực sự, vì $0$ không thuộc bộ lọc nào trong đó. Theo bổ đề Zorn, có một bộ lọc thực sự tối đại chứa $a$, và đây là một siêu lọc. Theo cùng cách đó, mỗi bộ lọc thực sự nằm trong một siêu lọc. Vậy @thm:bool-stone áp dụng được: $s$ là đơn ánh, $s(a \wedge b) = s(a) \cap s(b)$, $s(a \vee b) = s(a) \cup s(b)$ và $s(\neg a) = X \setminus s(a)$.
2. Ta có $s(1) = X$, và $s(a) \cap s(b) = s(a \wedge b)$. Vậy các tập $s(a)$ tạo thành một cơ sở của một tôpô. Tập $s(a)$ là mở. Phần bù $s(\neg a)$ của nó cũng mở, nên $s(a)$ là đóng.
3. Một tập $s(a)$ vừa mở vừa đóng, nên $\operatorname{int} \overline{s(a)} = s(a)$, và tập này là mở chính quy. Với $a \ne 0$, tập này khác rỗng theo phần 1. Nếu $a \le b$ thì $s(a) \subseteq s(b)$. Nếu $a$ và $b$ không tương thích trong $B^+$ thì $a \wedge b = 0$ và $s(a) \cap s(b) = \emptyset$. Mỗi tập mở chính quy khác rỗng nhận một tập khác rỗng của cơ sở làm tập con, tức là nhận một tập $s(a)$ nào đó với $a \ne 0$ làm tập con.
4. Lấy poset $\mathbb{P} = B^+$ với ánh xạ $e$ của nó vào $\operatorname{RO}(\mathbb{P})$. Ánh xạ đồng nhất $f: B^+ \to B^+$ có ba tính chất của @thm:fpos-completion, và $B$ đầy đủ. Vậy có một phép đẳng cấu $h: \operatorname{RO}(\mathbb{P}) \to B$ với $h(e(a)) = a$. Theo phần 3, ánh xạ $s: B^+ \to \operatorname{RO}(X)^+$ cũng có các tính chất này. Vậy có một phép đẳng cấu $h': \operatorname{RO}(\mathbb{P}) \to \operatorname{RO}(X)$ với $h'(e(a)) = s(a)$. Khi đó $h' \circ h^{-1}$ là một phép đẳng cấu từ $B$ đến $\operatorname{RO}(X)$, và nó gửi mỗi $a$ đến $s(a)$. Ta đã dùng tính đầy đủ của $B$ khi lấy $C = B$ trong định lý. Nếu $B$ không đầy đủ thì không có phép đẳng cấu nào như vậy, vì $\operatorname{RO}(X)$ luôn đầy đủ.
5. Đặt $W = \bigcup \{s(a) : a \in S\}$. Theo phần 4, $s$ là một phép đẳng cấu từ $B$ đến $\operatorname{RO}(X)$, nên nó bảo toàn các cận trên nhỏ nhất, và $s(\bigvee S) = \neg \neg W = \operatorname{int} \overline{W}$. Vậy $s(\bigvee S) \subseteq \overline{W}$. Tập $s(\bigvee S)$ nhận $W$ làm tập con và là đóng, nên nó cũng nhận $\overline{W}$ làm tập con.
:::

::: solution exr:fpos-maximal-antichains
Chương trình của Mục 4.9 liệt kê mọi phản xích và cho biết những phản xích nào là tối đại. Lấy $\mathbb{P} = \operatorname{Fn}(3, 2)$ và đếm theo số phần tử.

```go file=examples/F9/posets/posets.go region=sizes
_, sizes := P.CountAntichains()
count := map[int]int{}
for _, n := range sizes {
    count[n]++
}
```

Có 154 phản xích tối đại:

| Số phần tử | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Số lượng | 1 | 3 | 12 | 33 | 50 | 42 | 12 | 1 |

Phản xích lớn nhất có 8 phần tử. Nó gồm các hàm từ 3 đến 2 có giá trị tại cả ba vị trí. Không có phản xích nào lớn hơn: mỗi điều kiện là một phần của ít nhất một trong 8 hàm này, và hai điều kiện không tương thích không bao giờ là các phần của cùng một hàm.
:::

::: solution exr:fpos-lean
```lean
import Mathlib.Order.Ideal

open Order OrderDual

example {P : Type*} [Preorder P] (p : P) (D : ℕ → Set P)
    (dense : ∀ n q, ∃ d ∈ D n, d ≤ q) :
    ∃ G : Set P, p ∈ G ∧ (∀ q ∈ G, ∀ r, q ≤ r → r ∈ G) ∧
      (∀ q ∈ G, ∀ r ∈ G, ∃ s ∈ G, s ≤ q ∧ s ≤ r) ∧ ∀ n, ∃ d ∈ D n, d ∈ G := by
  let C (n : ℕ) : Cofinal Pᵒᵈ :=
    ⟨ofDual ⁻¹' D n, fun q => dense n (ofDual q)⟩
  let I := idealOfCofinals (toDual p) C
  refine ⟨toDual ⁻¹' I, mem_idealOfCofinals _ C, ?_, ?_, ?_⟩
  · exact fun q hq r hqr => I.lower (toDual_le_toDual.2 hqr) hq
  · exact fun q hq r hr => I.directed (toDual q) hq (toDual r) hr
  · exact fun n => cofinal_meets_idealOfCofinals _ C n
```

Kiểu `Pᵒᵈ` là `P` với thứ tự ngược lại. Một tập trù mật của `P` là một tập đồng cuối trong `Pᵒᵈ`, và một ideal trong `Pᵒᵈ` là một bộ lọc trên `P`. Tập `C n` là tập trù mật `D n`, nhìn trong `Pᵒᵈ`, và `I` là ideal mà Mathlib dựng từ `p` và các tập này. Bốn phần của mục tiêu là các sự kiện về ideal này: nó chứa `p`, nó đóng theo một chiều, hai phần tử bất kỳ của nó có một cận trong nó, và nó gặp mỗi `C n`. Không cần đến phần tử lớn nhất của poset: vì `G` đóng lên trên và chứa `p`, nó chứa mỗi điều kiện nằm trên `p`.
:::
