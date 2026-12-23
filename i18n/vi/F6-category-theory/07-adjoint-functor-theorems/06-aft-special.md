---
title: Định lý hàm tử liên hợp đặc biệt
source: content/F6-category-theory/07-adjoint-functor-theorems/06-aft-special.md
source_hash: "ef04ba03"
translator: agent
reviewed_by: ""
---

Điều kiện tập nghiệm phụ thuộc vào hàm tử $G$, và mỗi hàm tử mới cần một cận mới về cỡ. Định lý hàm tử liên hợp đặc biệt thay điều kiện đó bằng hai điều kiện chỉ trên phạm trù $\mathcal{D}$. Điều kiện thứ nhất chặn các vật con của mỗi vật, và điều kiện thứ hai đòi một tập các vật phân biệt được các cấu xạ.

## Vật con

::: definition def:aft-subobject (Vật con)
Cho $X$ là một vật của một phạm trù $\mathcal{C}$. Hai [[monomorphism|đơn cấu]] $m \colon A \to X$ và $m' \colon A' \to X$ là tương đương khi $m = m' \circ u$ với một đẳng cấu $u \colon A \to A'$. Một **vật con** của $X$ là một lớp tương đương của các đơn cấu vào $X$. Ta viết $\operatorname{Sub}(X)$ cho các vật con của $X$, và $[m] \le [m']$ khi $m = m' \circ u$ với một cấu xạ $u$ nào đó.
:::

::: lean def:aft-subobject
:::

Cấu xạ $u$ trong $m = m' \circ u$ là duy nhất, vì $m'$ là một đơn cấu, và nó là một đơn cấu, vì $m$ là đơn cấu. Nếu $[m] \le [m']$ và $[m'] \le [m]$, thì $m = m' \circ u$ và $m' = m \circ u'$, nên $m \circ u' \circ u = m$ và $u' \circ u = 1$, và tương tự $u \circ u' = 1$. Vậy $\le$ là một thứ tự bộ phận trên $\operatorname{Sub}(X)$. Sau đây là bốn ví dụ.

1. Trong $\mathsf{Set}$, các đơn cấu là các ánh xạ đơn ánh (@thm:cat-mono-concrete). Hai đơn cấu tương đương khi và chỉ khi chúng có cùng ảnh. Vậy $\operatorname{Sub}(X)$ là tập các tập con của $X$, sắp thứ tự theo quan hệ bao hàm. @fig:aft-subobjects cho thấy trường hợp $|X| = 3$.
2. Trong $\mathsf{Grp}$, các đơn cấu là các đồng cấu đơn ánh, và $\operatorname{Sub}(G)$ là tập các nhóm con của $G$.
3. Trong $\mathsf{Top}$, các đơn cấu là các ánh xạ liên tục đơn ánh. Một vật con của $X$ là một tập con $A$ với một tôpô chứa tôpô con. Tôpô đó không nhất thiết là tôpô con: ánh xạ đồng nhất từ một không gian rời rạc đến một không gian thô là một đơn cấu.
4. Trong $\mathsf{CHaus}$, một đơn cấu $m \colon A \to K$ là đơn ánh, như các ánh xạ từ không gian một điểm cho thấy. Ảnh của một tập con đóng của $A$ là compact, nên đóng trong $K$ theo @thm:tcpt-compact-closed. Vậy $m$ là một phép đồng phôi lên một tập con đóng, và $\operatorname{Sub}(K)$ là tập các tập con đóng của $K$.

::: figure fig:aft-subobjects {fig=f6-aft-subobjects width=0.9}
Các vật con của một tập có $3$ phần tử là $8$ tập con của nó. Một đơn cấu vào $X = \{1, 2, 3\}$ trong $\mathsf{Set}$ là một ánh xạ đơn ánh $m \colon \{1, \dots, k\} \to X$, và hai đơn cấu cho cùng một vật con khi chúng sai khác một song ánh của $\{1, \dots, k\}$. Trái: hai đơn cấu từ một tập có $2$ phần tử lên tập con $\{1, 3\}$, sai khác nhau bởi phép đổi chỗ $1$ và $2$. Phải: $8$ tập con của $X$ theo biểu đồ Hasse của chúng, mỗi tập con kèm số $k!$ các đơn cấu $\{1, \dots, k\} \to X$ có nó làm ảnh. Chương trình liệt kê $16$ ánh xạ đơn ánh $\{1, \dots, k\} \to X$ với $k \le 3$, và phân loại chúng theo quan hệ $m' = m \circ \sigma$ với một song ánh $\sigma$. Nó kiểm tra rằng có $8$ lớp, rằng ảnh của các lớp là $8$ tập con, và rằng lớp của một tập con có $k$ phần tử gồm $k!$ phần tử.
:::

Một lớp tương đương có thể là một lớp thực sự, vì $A$ có thể được thay bằng bất kỳ vật nào đẳng cấu với nó. Vậy thoạt nhìn $\operatorname{Sub}(X)$ là một lớp các lớp. Trong bốn ví dụ trên, nó song ánh với một tập.

::: definition def:aft-well-powered (Phạm trù lũy thừa tốt)
Một phạm trù $\mathcal{C}$ là **lũy thừa tốt** khi, với mỗi vật $X$, có một tập các đơn cấu vào $X$ chứa một phần tử của mỗi vật con của $X$.
:::

::: lean def:aft-well-powered
:::

Bốn phạm trù trên là lũy thừa tốt: các tập con của $X$, các nhóm con của $G$, các tập con của $X$ kèm một tôpô, và các tập con đóng của $K$, mỗi loại đều tạo thành một tập. Các phạm trù các vành, các môđun và các không gian vectơ cũng vậy. Phạm trù $\mathsf{Ord}^{\mathrm{op}}$ thì không. Mỗi cấu xạ của một tiền thứ tự là một đơn cấu, và các số thứ tự đẳng cấu thì bằng nhau, nên các vật con của $\alpha$ trong $\mathsf{Ord}^{\mathrm{op}}$ là các số thứ tự $\beta \ge \alpha$. Chúng tạo thành một lớp thực sự.

## Tập đối tách

::: definition def:aft-coseparating (Tập đối tách)
Một tập $Q$ các vật của một phạm trù $\mathcal{C}$ là một **tập đối tách** khi, với mỗi cặp cấu xạ khác nhau $f, g \colon X \to Y$, có $q \in Q$ và $h \colon Y \to q$ với $h \circ f \ne h \circ g$. Một vật $q$ là một **vật đối tách** khi $\{q\}$ là một tập đối tách.
:::

::: lean def:aft-coseparating
:::

Sau đây là ba ví dụ.

1. Trong $\mathsf{Set}$, tập $\{0, 1\}$ là một vật đối tách. Nếu $f(x) \ne g(x)$, cho $h \colon Y \to \{0, 1\}$ gửi $f(x)$ đến $1$ và mọi điểm khác đến $0$. Khi đó $h(f(x)) = 1$ và $h(g(x)) = 0$.
2. Trong phạm trù $\mathsf{Vect}_K$ các [[vector-space|không gian vectơ]] trên một trường $K$, không gian $K$ là một vật đối tách. Nếu $f(v) \ne g(v)$, đặt $w = f(v) - g(v) \ne 0$. Mở rộng $\{w\}$ thành một cơ sở của $Y$, và cho $h$ là [[linear-functional|phiếm hàm tuyến tính]] với $h(w) = 1$ và $h = 0$ trên các vectơ cơ sở khác. Khi đó $h(f(v)) - h(g(v)) = 1$.
3. Trong $\mathsf{CHaus}$, đoạn $[0, 1]$ là một vật đối tách. Nếu $f(x) \ne g(x)$ trong $Y$, các tập đóng $\{f(x)\}$ và $\{g(x)\}$ rời nhau, và $Y$ chuẩn tắc theo @thm:sax-compact-normal. Bổ đề Urysohn (@thm:ury-urysohn) cho một $h \colon Y \to [0, 1]$ liên tục với $h(f(x)) = 0$ và $h(g(x)) = 1$. @fig:aft-coseparator cho thấy một trường hợp mà ta có thể viết $h$ ra tường minh.

::: figure fig:aft-coseparator {fig=f6-aft-coseparator width=0.9}
Một ánh xạ vào $[0, 1]$ tách hai ánh xạ giữa các không gian Hausdorff compact. Các ánh xạ $f(t) = e^{i \pi t}$ và $g(t) = e^{-i \pi t}$ từ $[0, 1]$ đến đường tròn $S^1$ là khác nhau: $f$ chạy dọc nửa trên của đường tròn và $g$ dọc nửa dưới, từ $1$ đến $-1$. Trái: hai đường đi trên đường tròn. Phải: các hợp thành với $h(z) = (1 + \operatorname{Im} z)/2$ và với $k(z) = (1 + \operatorname{Re} z)/2$, hai ánh xạ liên tục $S^1 \to [0, 1]$. Các hợp thành $h \circ f$ và $h \circ g$ khác nhau, nên $h$ tách $f$ và $g$, nhưng $k \circ f = k \circ g$. Chương trình lấy mẫu $t$ tại $201$ điểm. Nó kiểm tra rằng $h \circ f$ và $h \circ g$ khác nhau tại mỗi $t$ nằm hẳn giữa $0$ và $1$, rằng $k \circ f = k \circ g$ tại mỗi $t$, và rằng mọi giá trị đều nằm trong $[0, 1]$.
:::

Không phải mọi phạm trù đầy đủ đều có một tập đối tách.

::: proposition prop:aft-grp-no-coseparator (Các nhóm không có tập đối tách) {lean="none: chứng minh cần các nhóm đơn có lực lượng lớn tùy ý, và Mathlib chỉ chứng minh nhóm thay phiên là nhóm đơn trên các tập hữu hạn"}
Phạm trù $\mathsf{Grp}$ không có tập đối tách.
:::

::: proof
Cho $Q$ là một tập các nhóm, và cho $\kappa$ là một bản số vô hạn với $\kappa > |q|$ với mọi $q \in Q$. Cho $S$ là một tập với $|S| = \kappa$, và cho $A$ là nhóm các hoán vị chẵn của $S$ chỉ di chuyển hữu hạn điểm. Với mỗi $F \subseteq S$ hữu hạn, cho $A_F \le A$ là các hoán vị chẵn chỉ di chuyển các điểm của $F$, một bản sao của [[alternating-group|nhóm thay phiên]] trên $|F|$ điểm.

Nhóm $A$ là [[simple-group|đơn]]. Cho $N \ne 1$ là một nhóm con chuẩn tắc, và cho $\sigma \in N$, $\sigma \ne 1$, với $\sigma \in A_{F_0}$. Với mỗi $F \supseteq F_0$ hữu hạn với $|F| \ge 5$, nhóm $N \cap A_F$ chuẩn tắc trong $A_F$ và chứa $\sigma$, nên $N \cap A_F = A_F$ theo @thm:alt-an-simple. Mỗi phần tử của $A$ nằm trong một $A_F$ như vậy, nên $N = A$.

Cố định hai điểm $b \ne c$ của $S$. Các $3$-chu trình $(a \ b \ c)$ với $a \notin \{b, c\}$ là $\kappa$ phần tử khác nhau của $A$, nên $|A| \ge \kappa$. Cho $f = 1_A$ và cho $g \colon A \to A$ gửi mỗi phần tử đến $1$, nên $f \ne g$. Cho $h \colon A \to q$ với $q \in Q$. Hạt nhân của nó chuẩn tắc, nên nó là $1$ hoặc $A$. Nó không là $1$, vì $|A| > |q|$. Vậy $h$ gửi mỗi phần tử đến $1$, và $h \circ f = h \circ g$. Do đó $Q$ không đối tách.
:::

Vậy định lý đặc biệt dưới đây không áp dụng được cho $\mathsf{Grp}$, nhưng định lý tổng quát thì áp dụng được, theo @prop:aft-free-group. Hai định lý bao quát những phạm vi khác nhau.

## Định lý

Chứng minh cần thêm một bổ đề: các phạm trù dấu phẩy thừa hưởng các điều kiện. Một hàm tử bảo toàn giới hạn thì bảo toàn đơn cấu, vì $m$ là một đơn cấu khi và chỉ khi hình vuông với $1$, $1$, $m$, $m$ là một hình vuông tích thớ (@exr:lim-mono-kernel-pair).

::: lemma lem:aft-comma-special (Các phạm trù dấu phẩy thừa hưởng các điều kiện)
Cho $\mathcal{D}$ đầy đủ và lũy thừa tốt, với một tập đối tách $Q$, và cho $G \colon \mathcal{D} \to \mathcal{C}$ bảo toàn giới hạn. Cho $X$ là một vật của $\mathcal{C}$. Khi đó $(X \downarrow G)$ đầy đủ và lũy thừa tốt, và tập $Q'$ các cặp $(q, f)$ với $q \in Q$ và $f \colon X \to G(q)$ là một tập đối tách của $(X \downarrow G)$.
:::

::: proof
Phạm trù dấu phẩy đầy đủ theo @lem:aft-comma-complete, và hàm tử quên của nó bảo toàn giới hạn, nên bảo toàn đơn cấu. Tập $Q'$ đúng là một tập, vì mỗi $\mathcal{C}(X, G(q))$ là một tập.

Cho $m \colon (A, a) \to (B, b)$ và $m' \colon (A', a') \to (B, b)$ là các đơn cấu của $(X \downarrow G)$. Khi đó $m$ và $m'$ là các đơn cấu của $\mathcal{D}$. Giả sử chúng tương đương trong $\mathcal{D}$, với $m' = m \circ u$ cho một đẳng cấu $u$. Khi đó $G(m) \circ G(u) \circ a' = G(m') \circ a' = b = G(m) \circ a$. Vì $G$ bảo toàn đơn cấu, $G(u) \circ a' = a$. Vậy $u$ là một cấu xạ $(A', a') \to (A, a)$, và $u^{-1}$ là một cấu xạ $(A, a) \to (A', a')$, vì $G(u^{-1}) \circ a = a'$. Vậy $u$ là một đẳng cấu của $(X \downarrow G)$, và $m$ và $m'$ tương đương trong đó. Bây giờ cho $m_i \colon A_i \to B$ chạy qua một hệ đại diện của $\operatorname{Sub}(B)$ trong $\mathcal{D}$. Với mỗi $i$ có nhiều nhất một $a_i$ với $G(m_i) \circ a_i = b$, vì $G(m_i)$ là một đơn cấu. Nếu $m = m_i \circ u$, thì $a_i = G(u) \circ a$ là một cấu xạ như vậy. Vậy các cặp $(A_i, a_i)$ có tồn tại cho một hệ đại diện của các vật con của $(B, b)$, và $(X \downarrow G)$ lũy thừa tốt.

Cho $h \ne k \colon (A, a) \to (B, b)$. Khi đó $h \ne k$ trong $\mathcal{D}$, nên có $q \in Q$ và $t \colon B \to q$ với $t \circ h \ne t \circ k$. Khi đó $t$ là một cấu xạ $(B, b) \to (q, G(t) \circ b)$, và $(q, G(t) \circ b) \in Q'$.
:::

::: lean lem:aft-comma-special
:::

::: lemma lem:aft-special-initial (Vật đầu từ một tập đối tách)
Cho $\mathcal{A}$ là một phạm trù đầy đủ, lũy thừa tốt với một tập đối tách $Q$. Khi đó $\mathcal{A}$ có một vật đầu.
:::

::: proof
Cho $P = \prod_{q \in Q} q$, với các phép chiếu $\pi_q$. Chọn một tập các đơn cấu $m_i \colon A_i \to P$, $i \in I$, với một phần tử của mỗi vật con của $P$. Cho $M$, với các cạnh $n_i \colon M \to A_i$ và $m \colon M \to P$, là giới hạn của biểu đồ gồm mọi $m_i$. Vậy $m = m_i \circ n_i$ với mỗi $i$. Khi đó $m$ là một đơn cấu: nếu $m \circ a = m \circ b$, thì $m_i \circ n_i \circ a = m_i \circ n_i \circ b$, nên $n_i \circ a = n_i \circ b$ với mọi $i$, và $a = b$ theo tính duy nhất trong giới hạn. Vậy $[m]$ là phần tử nhỏ nhất của $\operatorname{Sub}(P)$.

Về tính duy nhất, cho $f, g \colon M \to Y$, và cho $e \colon E \to M$ là bộ cân bằng của chúng. Khi đó $m \circ e$ là một đơn cấu, nên $m \circ e = m_i \circ v$ với một $i$ nào đó và một đẳng cấu $v$. Khi đó
$$ m \circ e \circ v^{-1} \circ n_i = m_i \circ n_i = m , $$
nên $e \circ v^{-1} \circ n_i = 1_M$, vì $m$ là một đơn cấu. Vậy $f = f \circ e \circ v^{-1} \circ n_i = g \circ e \circ v^{-1} \circ n_i = g$.

Về sự tồn tại, cho $Y$ là một vật. Cho $J$ là tập các cặp $(q, h)$ với $q \in Q$ và $h \colon Y \to q$. Cho $j \colon Y \to \prod_{(q, h) \in J} q$ có các thành phần $h$, và cho $k \colon P \to \prod_{(q, h) \in J} q$ có các thành phần $\pi_q$. Nếu $j \circ a = j \circ b$, thì $h \circ a = h \circ b$ với mọi $(q, h) \in J$, nên $a = b$, vì $Q$ đối tách. Vậy $j$ là một đơn cấu. Cho $(V, v_1, v_2)$ là một tích thớ của $k$ và $j$, với $v_1 \colon V \to P$ và $v_2 \colon V \to Y$. Theo @prop:lim-mono-pullback, $v_1$ là một đơn cấu, nên $[m] \le [v_1]$, và $m = v_1 \circ w$ với một $w$ nào đó. Khi đó $v_2 \circ w$ là một cấu xạ từ $M$ đến $Y$, nên $Y$ nhận một cấu xạ từ $M$.
:::

::: lean lem:aft-special-initial
:::

::: theorem thm:aft-special (Định lý hàm tử liên hợp đặc biệt)
Cho $\mathcal{D}$ là một phạm trù đầy đủ, lũy thừa tốt với một tập đối tách, và cho $G \colon \mathcal{D} \to \mathcal{C}$ là một hàm tử. Khi đó $G$ có một liên hợp trái khi và chỉ khi $G$ bảo toàn giới hạn.
:::

::: proof
Một liên hợp phải bảo toàn giới hạn (@thm:adj-preserves-limits). Ngược lại, cho $G$ bảo toàn giới hạn. Với mỗi vật $X$ của $\mathcal{C}$, phạm trù $(X \downarrow G)$ thỏa mãn các điều kiện của @lem:aft-special-initial, theo @lem:aft-comma-special. Vậy nó có một vật đầu, và $G$ có một liên hợp trái theo @lem:aft-comma-initial.
:::

::: lean thm:aft-special
:::

Định lý này là **định lý hàm tử liên hợp đặc biệt**. Chứng minh của nó dựng $F(X)$ như vật con nhỏ nhất của $(P, p)$, trong đó $P = \prod_{(q, f) \in Q'} q$ và $p \colon X \to G(P)$ có các thành phần $f$. Ba ví dụ sau cho thấy điều này cho ta gì.

1. Cho $I \colon \mathsf{CHaus} \to \mathsf{Top}$ là phép bao hàm. Phạm trù $\mathsf{CHaus}$ đầy đủ (@prop:aft-compact-complete), lũy thừa tốt và có vật đối tách $[0, 1]$. Ở đây $Q'$ là tập $J$ các ánh xạ liên tục $X \to [0, 1]$, nên $P = [0, 1]^J$ và $p = e$ là ánh xạ của @prop:adj-stone-cech. Một vật con của $(P, e)$ là một tập con đóng của $P$ chứa $e(X)$. Vật con nhỏ nhất là bao đóng của $e(X)$, chính là $\beta X$ của Chương 6.
2. Cho $U \colon \mathsf{Vect}_K \to \mathsf{Set}$ là hàm tử quên. Phạm trù $\mathsf{Vect}_K$ đầy đủ, $U$ bảo toàn giới hạn, các vật con là các không gian con, và $K$ là một vật đối tách. Với một tập $S$, $Q'$ là tập $K^S$ các ánh xạ $S \to K$, nên $P = K^{K^S}$ và $p(s) = (u(s))_{u \in K^S}$. Vật con nhỏ nhất của $(P, p)$ là bao tuyến tính của $p(S)$, tức không gian vectơ tự do trên $S$.
3. Trong $\mathsf{Set}$, một phạm trù đầy đủ, lũy thừa tốt và có vật đối tách $\{0, 1\}$, mỗi hàm tử $\mathsf{Set} \to \mathcal{C}$ bảo toàn giới hạn đều có một liên hợp trái. Chẳng hạn, $Z \mapsto Z^Y$ bảo toàn giới hạn, và liên hợp trái của nó là $- \times Y$ (@prop:adj-exponential).

::: check chk:aft-special
1. Một nhóm cyclic cấp $6$ có bao nhiêu vật con trong $\mathsf{Grp}$?
2. Nhóm $\mathbb{Z}$ có là một vật đối tách trong $\mathsf{Ab}$ không? Hãy thử trên ánh xạ đồng nhất và ánh xạ không của $\mathbb{Z}/2$.
3. Trong chứng minh của @lem:aft-special-initial, vì sao biểu đồ gồm mọi $m_i$ là nhỏ?
:::
