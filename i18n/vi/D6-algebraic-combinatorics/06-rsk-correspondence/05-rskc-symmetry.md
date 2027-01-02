---
title: "Tính đối xứng"
source: content/D6-algebraic-combinatorics/06-rsk-correspondence/05-rskc-symmetry.md
source_hash: "fef21fda"
translator: agent
reviewed_by: ""
---

Ma trận hoán vị của $w^{-1}$ là chuyển vị của ma trận hoán vị của $w$. Vậy việc chuyển sang hoán vị nghịch đảo hoán đổi các chỗ với các giá trị. Phép chèn xử lý hai thứ này theo những cách khác nhau, nhưng hai bảng Young vẫn đổi vai trò cho nhau. Với $w = 2\,4\,1\,3$, ta có $P(w) = 1\,3 \mid 2\,4$ và $Q(w) = 1\,2 \mid 3\,4$. Hoán vị nghịch đảo $w^{-1} = 3\,1\,4\,2$ có $P(w^{-1}) = 1\,2 \mid 3\,4$ và $Q(w^{-1}) = 1\,3 \mid 2\,4$. Mục này chứng minh tính đối xứng đó bằng một hình vẽ làm nó hiện rõ, gọi là sơ đồ tăng trưởng. Ta theo cách trình bày của van Leeuwen [@vanleeuwen1996, Section 3.2].

## Các chữ nhỏ

Cho $T$ là một bảng Young nửa chuẩn và $j \ge 0$. Các ô của $T$ chứa số không quá $j$ tạo thành biểu đồ của một phân hoạch, vì các số tăng dọc theo hàng và xuống theo cột. Cùng với các số của chúng, các ô này tạo thành một bảng Young nửa chuẩn $T|_{\le j}$, gọi là phần của $T$ gồm các số không quá $j$. Với một từ $u$, gọi $u|_{\le j}$ là từ con gồm các chữ không quá $j$ của $u$.

::: lemma lem:rskc-restrict (Phép chèn và các chữ nhỏ) {lean="none: Mathlib không có phép chèn theo hàng"}
Cho $T$ là một bảng Young nửa chuẩn, cho $z$ là một số nguyên dương và cho $j \ge 0$.

1. Nếu $z > j$, thì $(T \leftarrow z)|_{\le j} = T|_{\le j}$.
2. Nếu $z \le j$, thì $(T \leftarrow z)|_{\le j} = T|_{\le j} \leftarrow z$.

Do đó $P(u)|_{\le j} = P(u|_{\le j})$ với mọi từ $u$.
:::

::: proof
Đặt $x_1 = z$, và gọi $x_r$ là chữ mà phép chèn đặt vào hàng $r$, với $r = 1, \dots, m$. Với $r < m$, chữ $x_r$ đẩy ra $x_{r+1}$, số ngoài cùng bên trái trong các số của hàng $r$ lớn hơn $x_r$. Vậy $x_1 < x_2 < \dots < x_m$. Phép chèn chỉ thay đổi các ô mà một $x_r$ nào đó đi vào, và mỗi ô như vậy hoặc trước đó chứa số $x_{r+1}$, hoặc là ô mới.

Phần 1. Mọi $x_r$ đều lớn hơn $j$. Vậy mỗi ô bị thay đổi chứa một số lớn hơn $j$ cả trước và sau phép chèn, và các ô khác không thay đổi.

Phần 2. Gọi $s$ là chỉ số lớn nhất sao cho $x_s \le j$. Với $r < s$, chữ bị đẩy ra $x_{r+1}$ không quá $j$, nên nó nằm trong $T|_{\le j}$. Hàng $r$ của $T|_{\le j}$ là một đoạn đầu của hàng $r$ của $T$. Vậy $x_{r+1}$ cũng là số ngoài cùng bên trái trong các số lớn hơn $x_r$ ở hàng $r$ của $T|_{\le j}$, và hai phép chèn thay đổi hàng $r$ như nhau. Ở hàng $s$, chữ $x_s$ đi vào một ô $(s, c)$. Các số của hàng $s$ ở bên trái cột $c$ không quá $x_s \le j$. Ô $(s, c)$ là ô mới, hoặc số $x_{s+1}$ của nó lớn hơn $j$. Vậy hàng $s$ của $T|_{\le j}$ gồm các cột $1, \dots, c - 1$. Ở đó $x_s$ không gặp số nào lớn hơn nó và đi vào ô mới $(s, c)$, và phép chèn vào $T|_{\le j}$ dừng. Trong $T$, phép chèn tiếp tục với các chữ lớn hơn $j$. Như ở phần 1, các bước này không thay đổi ô nào chứa số không quá $j$. Vậy hai vế bằng nhau.

Khẳng định cuối cùng suy ra bằng quy nạp theo độ dài của $u$. Với $u = u' z$, các phần 1 và 2 cho $P(u)|_{\le j} = P(u')|_{\le j}$ nếu $z > j$, và $P(u)|_{\le j} = P(u')|_{\le j} \leftarrow z$ nếu $z \le j$.
:::

## Sơ đồ tăng trưởng

::: definition def:rskc-growth-diagram (Sơ đồ tăng trưởng) {lean="none: Mathlib không có phép chèn theo hàng"}
Cho $w \in S_n$. Lấy một lưới $n \times n$ ô vuông. Ô vuông $(i, j)$ nằm ở hàng thứ $i$ tính từ trên xuống và ở cột thứ $j$ tính từ trái sang, và nó chứa một dấu X nếu $w_i = j$. Các góc của lưới là các điểm $(i, j)$ với $0 \le i, j \le n$, và ô vuông $(i, j)$ có các góc $(i - 1, j - 1)$, $(i - 1, j)$, $(i, j - 1)$ và $(i, j)$. **Sơ đồ tăng trưởng** của $w$ đặt ở mỗi góc $(i, j)$ phân hoạch

$$ g(i, j) = \text{hình dạng của } P\bigl( (w_1 \cdots w_i)|_{\le j} \bigr) . $$
:::

Từ $(w_1 \cdots w_i)|_{\le j}$ liệt kê, theo từng hàng, các cột của các dấu X trong hình chữ nhật gồm các ô vuông nằm phía trên và bên trái góc $(i, j)$. Vậy $g(i, j)$ chỉ phụ thuộc vào các dấu X trong hình chữ nhật này. @fig:rskc-growth cho sơ đồ tăng trưởng của $w = 2\,4\,1\,3$.

::: figure fig:rskc-growth {fig=d6-rskc-growth width=0.97}
Sơ đồ tăng trưởng của $w = 2\,4\,1\,3$. Các ô vuông được tô chứa dấu X ở hàng $i$ và cột $w_i$. Mỗi góc mang một phân hoạch, được viết bằng các phần của nó, nên $21$ nghĩa là $(2, 1)$. Cạnh trên và cạnh trái mang $\varnothing$. Dọc theo cạnh dưới được vẽ đậm, các phân hoạch lớn dần đến $22$ bằng các ô ở các hàng $1, 2, 1, 2$, và điều này cho $P(w) = 1\,3 \mid 2\,4$. Dọc theo cạnh phải được vẽ đậm, chúng lớn dần bằng các ô ở các hàng $1, 1, 2, 2$, và điều này cho $Q(w) = 1\,2 \mid 3\,4$.
:::

Sơ đồ có ba tính chất.

1. Cạnh trên và cạnh trái mang $\varnothing$.
2. Dọc theo mỗi hàng và mỗi cột các góc, mỗi phân hoạch chứa phân hoạch đứng trước nó và có nhiều hơn phân hoạch đó không quá một ô.
3. Cạnh dưới cho $P(w)$, và cạnh phải cho $Q(w)$. Chính xác hơn, $P(w)$ có số $j$ ở ô của $g(n, j)$ không thuộc $g(n, j - 1)$. $Q(w)$ có số $i$ ở ô của $g(i, n)$ không thuộc $g(i - 1, n)$.

Với tính chất 2, đi xuống từ $(i - 1, j)$ đến $(i, j)$. Từ nhận thêm chữ $w_i$ ở cuối nếu $w_i \le j$, và phép chèn $w_i$ thêm một ô. Nếu không, từ không thay đổi. Bây giờ đi sang phải từ $(i, j - 1)$ đến $(i, j)$. Theo @lem:rskc-restrict, $g(i, j)$ là hình dạng của $P(w_1 \cdots w_i)|_{\le j}$. Bảng Young này có các ô của $P(w_1 \cdots w_i)|_{\le j - 1}$, cùng với ô chứa số $j$ nếu $j$ là một trong các chữ $w_1, \dots, w_i$. Với tính chất 3, hàng góc dưới cùng cho các hình dạng của $P(w)|_{\le j}$. Ô được thêm ở bước $j$ là ô chứa $j$ trong $P(w)$. Cột bên phải cho các hình dạng của $P(w_1 \cdots w_i)$, và ô được thêm ở bước $i$ mang số $i$ trong $Q(w)$ theo @def:rskc-pq.

## Quy tắc địa phương

Có thể điền sơ đồ tăng trưởng mà không cần phép chèn nào, lần lượt từng ô vuông.

::: proposition prop:rskc-local-rules (Quy tắc địa phương) {lean="none: Mathlib không có phép chèn theo hàng"}
Trong sơ đồ tăng trưởng của $w \in S_n$, lấy một ô vuông $(i, j)$. Gọi $\nu = g(i - 1, j - 1)$, $\mu = g(i - 1, j)$, $\kappa = g(i, j - 1)$ và $\lambda = g(i, j)$ là các phân hoạch ở các góc trên bên trái, trên bên phải, dưới bên trái và dưới bên phải của nó.

1. Nếu ô vuông chứa một dấu X, thì $\nu = \mu = \kappa$, và $\lambda$ là $\nu$ thêm một ô ở hàng $1$.
2. Nếu ô vuông không chứa dấu X và $\kappa = \nu$, thì $\lambda = \mu$. Nếu ô vuông không chứa dấu X và $\mu = \nu$, thì $\lambda = \kappa$.
3. Nếu $\mu$, $\kappa$ và $\nu$ đôi một khác nhau, thì $\lambda = \mu \cup \kappa$.
4. Cho $\mu = \kappa \ne \nu$, và giả sử ô của $\mu$ không thuộc $\nu$ nằm ở hàng $r$. Khi đó $\lambda$ là $\mu$ thêm một ô ở hàng $r + 1$.

Các quy tắc này xác định $\lambda$ từ $\nu$, $\mu$, $\kappa$ và dấu X. Chúng không thay đổi khi đổi chỗ $\mu$ và $\kappa$.
:::

::: proof
Đặt $T = P(w_1 \cdots w_{i-1})$ và $z = w_i$. Theo @lem:rskc-restrict, $\nu$, $\mu$, $\kappa$ và $\lambda$ là các hình dạng của $T|_{\le j-1}$, $T|_{\le j}$, $(T \leftarrow z)|_{\le j-1}$ và $(T \leftarrow z)|_{\le j}$. Chữ $j$ nằm trong $T$ khi và chỉ khi $\mu \ne \nu$. Theo bổ đề, $\kappa \ne \nu$ khi và chỉ khi $z \le j - 1$.

Phần 1. Ở đây $z = j$, nên $j$ không nằm trong $T$, và $\mu = \nu$. Vì $z > j - 1$, cũng có $\kappa = \nu$. Tiếp theo, $(T \leftarrow j)|_{\le j} = T|_{\le j} \leftarrow j = T|_{\le j - 1} \leftarrow j$. Chữ $j$ lớn hơn mọi số của $T|_{\le j - 1}$, nên nó được đặt vào cuối hàng $1$.

Phần 2. Cho $\kappa = \nu$. Khi đó $z \ge j$, và $z \ne j$ vì không có dấu X. Vậy $z > j$, và $\lambda$ là hình dạng của $T|_{\le j}$, tức là $\mu$. Bây giờ cho $\mu = \nu$, khi đó $j$ không nằm trong $T$ và $T|_{\le j} = T|_{\le j - 1}$. Nếu $z > j$, thì $\lambda = \mu = \nu = \kappa$. Nếu $z < j$, thì $\lambda$ là hình dạng của $T|_{\le j} \leftarrow z = T|_{\le j - 1} \leftarrow z$, tức là $\kappa$.

Các phần 3 và 4. Bây giờ $\mu \ne \nu$ và $\kappa \ne \nu$. Vậy $j$ nằm trong $T$, ở một ô $c$, và $z < j$. Đặt $U = T|_{\le j - 1}$. Khi đó $\mu = \nu + c$, trong đó $\nu + c$ là $\nu$ thêm ô $c$, và $c$ nằm ở cuối hàng của nó trong $T|_{\le j}$. Phép chèn $U \leftarrow z$ thêm một ô $d$, và $\kappa = \nu + d$. So sánh nó với phép chèn $T|_{\le j} \leftarrow z$. Hai bảng Young chỉ khác nhau ở số $j$ trong ô $c$, số lớn nhất, nằm ở cuối hàng của nó. Giả sử một hàng của $U$ có một số lớn hơn chữ đang di chuyển. Khi đó số ngoài cùng bên trái trong các số như vậy là như nhau trong cả hai bảng, và cả hai phép chèn đều đẩy nó ra. Vậy hai phép chèn đẩy ra cùng các chữ, cho đến khi một chữ $x$ đến hàng của $d$ và không gặp số nào của $U$ lớn hơn nó. Nếu $d \ne c$, thì $c$ không nằm ở hàng của $d$, vì cả hai ô đều nằm ngay sau cuối một hàng của $U$. Vậy trong cả hai trường hợp, $x$ đi vào $d$, và $\lambda = \nu + c + d = \mu \cup \kappa$. Ở đây $\mu \ne \kappa$. Nếu $d = c$, thì $\mu = \kappa$, và trong $T|_{\le j}$, chữ $x$ đẩy $j$ ra. Chữ $j$ được đặt vào cuối hàng tiếp theo, vì nó lớn hơn mọi số khác. Vậy $\lambda$ là $\mu$ thêm một ô ở hàng $r + 1$, trong đó $r$ là hàng của $c$.

Bốn phần này phủ mọi trường hợp. Khi không có dấu X, hoặc $\kappa = \nu$, hoặc $\mu = \nu$, hoặc cả hai đều khác $\nu$, và khi đó $\mu \ne \kappa$ hoặc $\mu = \kappa$. Mỗi quy tắc xử lý $\mu$ và $\kappa$ như nhau.
:::

Trong @fig:rskc-growth, xét ô vuông $(3, 4)$. Ở đó $\nu = 1$, $\mu = 2$ và $\kappa = 11$ đôi một khác nhau, và $\lambda = 21 = 2 \cup 11$ theo quy tắc 3. Ở ô vuông $(4, 4)$, $\mu = \kappa = 21$ và $\nu = 11$. Ô của $\mu$ không thuộc $\nu$ nằm ở hàng $1$, nên quy tắc 4 cho $\lambda = 22$. Chương trình của chúng tôi điền sơ đồ từ góc trên bên trái bằng lệnh switch sau. Nó đếm các hàng từ $0$, nên `addCell(0)` thêm một ô ở hàng $1$.

```go file=examples/D6/rsk/growth.go region=local-rules
switch {
case x: // then nu = mu = kappa
    return nu.addCell(0)
case mu.Equal(nu) && kappa.Equal(nu):
    return nu
case kappa.Equal(nu):
    return mu
case mu.Equal(nu):
    return kappa
case !mu.Equal(kappa):
    return union(mu, kappa)
default: // mu = kappa = nu plus one cell in row r
    return mu.addCell(addedRow(nu, mu) + 1)
}
```

Cũng có thể đọc các quy tắc theo chiều ngược lại. Nếu $\mu \ne \kappa$, ô vuông không chứa dấu X và $\nu = \mu \cap \kappa$. Nếu $\mu = \kappa = \lambda$, ô vuông không chứa dấu X và $\nu = \mu$. Nếu $\mu = \kappa$ và ô của $\lambda$ không thuộc $\mu$ nằm ở hàng $1$, ô vuông chứa một dấu X và $\nu = \mu$. Nếu ô này nằm ở một hàng $s \ge 2$, ô vuông không chứa dấu X và $\nu$ là $\mu$ bỏ đi ô cuối cùng của nó ở hàng $s - 1$. Vậy cạnh dưới và cạnh phải xác định mọi góc, từ dưới bên phải lên trên bên trái, và cùng với chúng là các dấu X. Đây là cách thứ hai để tìm ánh xạ ngược của tương ứng Robinson-Schensted.

## Phép đưa về bảng chuẩn

Các ma trận quy về các hoán vị. [[standardization|Phép đưa về bảng chuẩn]] của một từ $u$ có độ dài $N$ cho hoán vị $\operatorname{std}(u)$ trong $S_N$, được lập như với các bảng Young trong @def:qsym-standardization. Đánh số các chỗ của chữ nhỏ nhất từ trái sang phải bằng $1, 2, \dots$. Sau đó đánh số các chỗ của chữ tiếp theo, và cứ tiếp tục như vậy. Chẳng hạn, $\operatorname{std}(2\,1\,1\,2\,1) = 4\,1\,2\,5\,3$. Vậy $\operatorname{std}(u)_k < \operatorname{std}(u)_l$ khi và chỉ khi $u_k < u_l$, hoặc $u_k = u_l$ và $k < l$.

::: lemma lem:rskc-standardize (Phép đưa về bảng chuẩn giao hoán với phép chèn) {lean="none: Mathlib không có phép chèn theo hàng"}
Cho $u$ là một từ có độ dài $N$ và đặt $\sigma = \operatorname{std}(u)$. Khi đó phép chèn $u$ và phép chèn $\sigma$ tạo ra cùng các ô theo cùng thứ tự. Vậy $Q(u) = Q(\sigma)$, và $P(u)$ nhận được từ $P(\sigma)$ khi thay mỗi số $\sigma_k$ bằng $u_k$. Hơn nữa, $P(\sigma) = \operatorname{std}(P(u))$.
:::

::: proof
Gắn cho mỗi chữ $u_k$ nhãn $k$. Phép chèn di chuyển các chữ cùng với nhãn của chúng. Trước hết là một sự kiện về một bảng Young nửa chuẩn $T$. Nếu $T(r, c) = T(r', c') = v$ với $r < r'$, thì $c' < c$. Thật vậy, nếu $c' \ge c$ thì $v = T(r, c) \le T(r, c') < T(r', c') = v$. Vậy các bản sao của $v$ ở một hàng thấp hơn nằm xa hơn về bên trái.

Đặt $T_t = P(u_1 \cdots u_t)$ cùng với các nhãn. Ta chứng minh hai khẳng định sau bằng quy nạp theo $t$.

(a) Nếu hai số của $T_t$ bằng nhau, số ở bên trái có nhãn nhỏ hơn.

(b) Phép chèn $\sigma_1 \cdots \sigma_t$ tạo ra cùng các ô như phép chèn $u_1 \cdots u_t$. Nó cho bảng Young có số $\sigma_k$ ở ô mang nhãn $k$.

Với $t = 0$, không có gì để chứng minh. Chèn $u_{t+1}$. Mỗi bước so sánh một chữ đang di chuyển $x$, mang nhãn $p$, với một số $y$, mang nhãn $q$, trong hàng mà $x$ đi vào. Quy tắc cho $u$ hỏi liệu $y > x$ hay không. Theo (b), quy tắc cho $\sigma$ hỏi liệu $\sigma_q > \sigma_p$ hay không. Nếu $x \ne y$, hai câu hỏi có cùng câu trả lời. Nếu $x = y$, câu trả lời cho $u$ là không, và ta chỉ ra rằng $q < p$, để câu trả lời cho $\sigma$ cũng là không. Nếu $x$ đi vào hàng $1$, thì $p = t + 1 > q$. Nếu $x$ bị đẩy ra từ ô $(r, c)$ xuống hàng $r + 1$, thì mọi số của hàng $r + 1$ từ cột $c$ trở đi đều lớn hơn $T_t(r, c) = x$. Vậy $y$ nằm ở một cột bên trái cột $c$, và $q < p$ theo (a) và sự kiện trên. Do đó hai phép chèn đẩy ra ở cùng các ô, và (b) đúng với $t + 1$.

Với (a), các chữ đang di chuyển tăng ngặt, nên mỗi giá trị $v$ có nhiều nhất một bản sao di chuyển. Theo sự kiện trên, các bản sao của $v$ từ trái sang phải là các bản sao ở hàng thấp nhất, rồi các bản sao ở hàng ngay trên đó, và cứ thế. Nếu $u_{t+1} = v$ đi vào hàng $1$, nó được đặt ở bên phải mọi bản sao của $v$, với nhãn lớn nhất $t + 1$. Nếu một bản sao của $v$ bị đẩy ra từ $(r, c)$, thì nó là bản sao ngoài cùng bên trái của $v$ ở hàng $r$. Nó đi đến bên phải mọi bản sao của $v$ ở hàng $r + 1$, và đến một cột không quá $c$, vì $T_t(r + 1, c) > v$ nếu ô này tồn tại. Vậy các bản sao của $v$ giữ nguyên thứ tự từ trái sang phải của chúng, và (a) đúng với $t + 1$.

Với $t = N$, (b) cho hai khẳng định đầu tiên. Theo (a), các bản sao của một chữ $v$ trong $P(u)$ mang các nhãn tăng dần từ trái sang phải. Khi đó các số $\sigma_k$ của chúng tăng từ trái sang phải, và chúng đứng sau các số của các chữ nhỏ hơn. Đây là cách đánh số của @def:qsym-standardization, nên $P(\sigma) = \operatorname{std}(P(u))$.
:::

Với $u = 2\,1\,1\,2\,1$, phép chèn cho $P(u) = 1\,1\,1 \mid 2\,2$ và $Q(u) = 1\,3\,4 \mid 2\,5$. Với $\sigma = 4\,1\,2\,5\,3$, nó cho $P(\sigma) = 1\,2\,3 \mid 4\,5$ và cùng bảng $Q$. Thay $1, 2, 3$ bằng chữ $1$ và $4, 5$ bằng chữ $2$ biến $P(\sigma)$ thành $P(u)$.

## Định lý đối xứng

::: theorem thm:rskc-symmetry (Tính đối xứng của tương ứng RSK) {lean="none: Mathlib không có phép chèn theo hàng"}

1. Với mọi $w \in S_n$, $P(w^{-1}) = Q(w)$ và $Q(w^{-1}) = P(w)$.
2. Nếu cặp của một ma trận $A$ có các phần tử trong $\mathbb{N}$ là $(P, Q)$, thì cặp của ma trận chuyển vị $A^{\mathsf{T}}$ là $(Q, P)$.
3. Một hoán vị $w$ là một phép đối hợp khi và chỉ khi $P(w) = Q(w)$. Một ma trận $A$ là đối xứng khi và chỉ khi $P = Q$.
:::

Kế hoạch của chứng minh có bốn bước:

1. Sơ đồ tăng trưởng của $w$ mang $P(w)$ trên cạnh dưới và $Q(w)$ trên cạnh phải.
2. Theo các quy tắc địa phương, sơ đồ tăng trưởng của $w^{-1}$ là ảnh đối xứng của sơ đồ tăng trưởng của $w$ qua đường chéo chính. Điều này cho phần 1.
3. Phép đưa về bảng chuẩn biến bảng hai dòng của $A$ thành một hoán vị $\sigma$, và biến bảng hai dòng của $A^{\mathsf{T}}$ thành $\sigma^{-1}$. Điều này cho phần 2.
4. Phần 3 suy ra từ các phần 1 và 2, vì các tương ứng là song ánh.

::: proof
Bước 1 là tính chất 3 của sơ đồ tăng trưởng.

Bước 2. Gọi $g$ và $g'$ là các sơ đồ tăng trưởng của $w$ và $w^{-1}$. Ô vuông $(j, i)$ của $g'$ chứa một dấu X khi và chỉ khi $w^{-1}_j = i$, tức là khi và chỉ khi $w_i = j$. Vậy các dấu X của $g'$ là ảnh đối xứng của các dấu X của $g$. Ta chứng minh $g'(j, i) = g(i, j)$ bằng quy nạp theo $i + j$. Cả hai đều là $\varnothing$ nếu $i = 0$ hoặc $j = 0$. Cho $i, j \ge 1$. Ô vuông $(j, i)$ của $g'$ có góc trên bên trái $g'(j - 1, i - 1) = g(i - 1, j - 1)$. Góc trên bên phải của nó là $g'(j - 1, i) = g(i, j - 1)$, và góc dưới bên trái của nó là $g'(j, i - 1) = g(i - 1, j)$. Vậy phép lấy đối xứng đổi vai trò của $\mu$ và $\kappa$, và giữ nguyên $\nu$ và dấu X. Các quy tắc địa phương (@prop:rskc-local-rules) không nhận ra phép đổi chỗ này. Vậy $g'(j, i) = g(i, j)$. Nói riêng, cạnh dưới của $g'$ là cạnh phải của $g$, và cạnh phải của $g'$ là cạnh dưới của $g$. Theo bước 1, $P(w^{-1}) = Q(w)$ và $Q(w^{-1}) = P(w)$.

Bước 3. Giả sử bảng hai dòng của $A$ có các cột $(i_k, j_k)$ với $k = 1, \dots, N$, và đặt $\sigma = \operatorname{std}(j_1 \cdots j_N)$ và $\tau = \sigma^{-1}$. Theo @lem:rskc-standardize, phép chèn dòng dưới tạo ra cùng các ô như phép chèn $\sigma$. Vậy $Q(A)$ là $Q(\sigma)$ với mỗi số $k$ được thay bằng $i_k$. Ngoài ra $P(A)$ là $P(\sigma)$ với mỗi số $m$ được thay bằng $j_{\tau(m)}$.

Bảng hai dòng của $A^{\mathsf{T}}$ có các cột $(j_k, i_k)$. Đặt cột $(j_k, i_k)$ ở chỗ $\sigma_k$. Thứ tự này là thứ tự từ điển. Thật vậy, cho $\sigma_k < \sigma_l$. Khi đó $j_k \le j_l$, và nếu $j_k = j_l$ thì $k < l$, nên $i_k \le i_l$. Do đó bảng hai dòng của $A^{\mathsf{T}}$ có ở chỗ $m$ số ở trên $j_{\tau(m)}$ và số ở dưới $i_{\tau(m)}$. Tiếp theo, ta áp dụng phép đưa về bảng chuẩn cho dòng dưới của nó. Cho $i_k = i_l$ với $k < l$. Khi đó $j_k \le j_l$, vì bảng hai dòng của $A$ theo thứ tự từ điển, nên $\sigma_k < \sigma_l$. Vậy giữa các chữ $i_k$ bằng nhau, thứ tự của các chỗ $\sigma_k$ là thứ tự của các chỉ số $k$. Phép đưa về bảng chuẩn đánh số các chỗ của các chữ nhỏ hơn trước, và đánh số các chỗ của cùng một chữ theo thứ tự của chúng. Vì các $i_k$ không giảm theo $k$, nó gán cho chỗ $\sigma_k$ số $k$. Vậy kết quả của phép đưa về bảng chuẩn cho dòng dưới là $\tau$.

Bây giờ áp dụng @lem:rskc-standardize và phần 1 cho $A^{\mathsf{T}}$. $P(A^{\mathsf{T}})$ là $P(\tau) = Q(\sigma)$ với mỗi số $k$ được thay bằng chữ ở dưới $i_k$ tại chỗ $\sigma_k$. Đây là $Q(A)$. $Q(A^{\mathsf{T}})$ là $Q(\tau) = P(\sigma)$ với mỗi số $m$ được thay bằng số ở trên $j_{\tau(m)}$ tại chỗ $m$. Đây là $P(A)$.

Bước 4. Nếu $w^{-1} = w$, thì $P(w) = P(w^{-1}) = Q(w)$ theo phần 1. Ngược lại, cho $P(w) = Q(w)$. Khi đó $w^{-1}$ có cặp $(Q(w), P(w)) = (P(w), Q(w))$. Theo @thm:rskc-robinson-schensted, $w^{-1} = w$. Cùng lập luận đó với phần 2 và @thm:rskc-rsk áp dụng được cho các ma trận.
:::

Với $w = 2\,4\,1\,3$, sơ đồ chuyển vị là sơ đồ tăng trưởng của $3\,1\,4\,2$. Chương trình kiểm thử của chúng tôi đã so sánh sơ đồ tính bằng phép chèn với sơ đồ tính bằng các quy tắc địa phương, với mọi hoán vị có $n \le 7$. Với các hoán vị này, nó cũng đọc $P$ và $Q$ từ các cạnh, khôi phục sơ đồ từ các cạnh của nó và kiểm tra phần 1. Nó kiểm tra phần 2 với $1500$ ma trận ngẫu nhiên cỡ không quá $4 \times 4$. Nó kiểm tra @lem:rskc-standardize với $2000$ từ ngẫu nhiên có độ dài không quá $9$ trên các chữ $1, 2, 3, 4$.

## Hệ quả

Theo @prop:rskc-descents áp dụng cho $w^{-1}$, $\operatorname{Des}(w^{-1}) = \operatorname{Des}(Q(w^{-1})) = \operatorname{Des}(P(w))$.

Theo phần 3, ánh xạ $w \mapsto P(w)$ là một song ánh từ tập các phép đối hợp trong $S_n$ lên tập các bảng Young chuẩn có $n$ ô. Điều này cho một chứng minh bằng song ánh của @thm:ptab-involutions, định lý mà Chương 1 đã chứng minh bằng các toán tử $U$ và $D$. Song ánh này cũng nhìn thấy các điểm bất động. Hình dạng ứng với một phép đối hợp có $k$ điểm bất động có đúng $k$ cột có độ dài lẻ (@exr:rskc-odd-columns). Tương tự, các ma trận đối xứng tương ứng với các bảng Young nửa chuẩn đơn lẻ thuộc mọi hình dạng.

::: corollary cor:rskc-schur-sum (Tổng của mọi hàm Schur) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Trong $\mathbb{Z}[\![x]\!]$,

$$ \sum_{\lambda} s_\lambda(x) = \prod_{i \ge 1} \frac{1}{1 - x_i} \prod_{i < j} \frac{1}{1 - x_i x_j} , $$

trong đó $\lambda$ chạy qua mọi phân hoạch.
:::

::: proof
Xét các ma trận đối xứng có các phần tử trong $\mathbb{N}$ và chỉ có hữu hạn phần tử khác 0. Theo phần 3 của @thm:rskc-symmetry và @thm:rskc-rsk, ánh xạ $A \mapsto P$ là một song ánh từ tập các ma trận này lên tập các bảng Young nửa chuẩn thuộc mọi hình dạng. Trọng số của $P$ là danh sách các tổng theo cột $c_j = \sum_i a_{ij}$. Một ma trận đối xứng được xác định bởi các phần tử $a_{ii} \ge 0$ và $a_{ij} \ge 0$ với $i < j$, và

$$ x^{c(A)} = \prod_{i} x_i^{a_{ii}} \prod_{i < j} (x_i x_j)^{a_{ij}} . $$

Một đơn thức chỉ đến từ hữu hạn ma trận. Vậy tổng các $x^{c(A)}$ theo mọi ma trận đối xứng $A$ là tích ở vế phải. Tổng các $x^P$ theo mọi bảng Young nửa chuẩn là $\sum_\lambda s_\lambda(x)$ theo @def:schf-schur.
:::

Với hai biến, hệ quả nói rằng $\sum_\lambda s_\lambda(x_1, x_2) = 1 / \bigl( (1 - x_1)(1 - x_2)(1 - x_1 x_2) \bigr)$. Hệ số của $x_1 x_2$ bằng $2$ ở cả hai vế. Ở vế trái, nó đến từ $s_{2}$ và $s_{11}$. Ở vế phải, nó đến từ $x_1 \cdot x_2$ và từ $x_1 x_2$.

::: check chk:rskc-symmetry
1. Tính sơ đồ tăng trưởng của $w = 3\,1\,2$, và đọc $P(w)$ và $Q(w)$ từ các cạnh của nó.
2. Một ô vuông không chứa dấu X, và $\nu = (1)$. Tìm $\lambda$ bằng các quy tắc địa phương trong trường hợp $\mu = (2)$ và $\kappa = (1, 1)$, và trong trường hợp $\mu = \kappa = (1, 1)$.
3. Liệt kê bốn phép đối hợp trong $S_3$ cùng với các bảng chèn của chúng. Kiểm tra rằng mỗi bảng Young chuẩn có $3$ ô xuất hiện đúng một lần.
:::
