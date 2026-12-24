---
title: "Đại số Boole đầy đủ của một poset"
source: content/F9-forcing/04-forcing-posets/06-fpos-completion.md
source_hash: "c86d0f74"
translator: agent
reviewed_by: ""
---

Các điều kiện của một poset nói lên điều gì đó về đối tượng generic. Mục này thêm vào tất cả những gì các điều kiện có thể cùng nhau nói lên. Kết quả là một đại số Boole đầy đủ.

## Chín điều kiện có thể nói gì

Cho $g: 2 \to 2$ là hàm mà $\operatorname{Fn}(2, 2)$ mô tả. Có bốn hàm có thể xảy ra: $00$, $01$, $10$ và $11$. Mỗi điều kiện cho phép một số trong các hàm này. Ví dụ, $0{\cdot}$ cho phép $\{00, 01\}$, và $01$ chỉ cho phép $\{01\}$. Chín điều kiện cho chín trong số 15 tập con khác rỗng của $\{00, 01, 10, 11\}$: toàn bộ tập, bốn tập có hai phần tử và bốn tập có một phần tử. Còn thiếu sáu tập. Ví dụ, $\{00, 11\}$ là phát biểu “hai giá trị bằng nhau”. Không có điều kiện nào nói điều này, nhưng “$00$ hoặc $11$” thì nói.

Nếu thêm sáu tập còn thiếu và tập rỗng, ta được đại số gồm tất cả 16 tập con của một tập có bốn phần tử. Chín điều kiện *trù mật* trong đại số này: mỗi tập khác rỗng nhận tập ứng với một điều kiện nào đó làm tập con.

## Đại số Boole đầy đủ

Ta dùng các đại số Boole như trong F2 (@def:bool-algebra), với thứ tự $a \le b \iff a \wedge b = a$. Ta viết $\neg a$ cho phần bù của $a$.

::: definition def:fpos-complete-algebra (Đại số Boole đầy đủ)
Một **đại số Boole đầy đủ** là một đại số Boole $B$ mà trong đó mỗi tập $S \subseteq B$ có cận trên nhỏ nhất $\bigvee S$ và cận dưới lớn nhất $\bigwedge S$. Ta viết $B^+$ cho tập các phần tử khác $0$ của $B$, với thứ tự của $B$.
:::

Tập $B^+$ là một poset forcing với phần tử lớn nhất 1. Hai phần tử $a, b \in B^+$ tương thích khi và chỉ khi $a \wedge b \ne 0$. Ta cần một luật cho cận trên nhỏ nhất của các tập vô hạn:
$$ a \wedge \bigvee S = \bigvee \{a \wedge s : s \in S\} . $$
Vế trái là một cận trên của mọi $a \wedge s$. Cho $u$ là một cận trên bất kỳ của các phần tử này. Với $s \in S$, ta có $s = (a \wedge s) \vee (\neg a \wedge s) \le u \vee \neg a$. Vậy $\bigvee S \le u \vee \neg a$, và $a \wedge \bigvee S \le a \wedge u \le u$.

Trong $B^+$, có thể đọc ra thứ tự từ tính tương thích. Nếu $a \not\le b$ thì $a \wedge \neg b$ là một phần tử khác $0$, nằm dưới $a$ và không tương thích với $b$. Nhiều poset có cùng tính chất này.

::: definition def:fpos-separative (Poset phân tách)
Một poset forcing $\mathbb{P}$ là một **poset phân tách** (separative poset) nếu với mọi $p, q \in \mathbb{P}$ thỏa mãn $p \not\le q$ có một $r \le p$ với $r \perp q$.
:::

::: example ex:fpos-separative (Phân tách hay không)
Poset $\operatorname{Fn}(I, J, \kappa)$ là phân tách nếu $J$ có ít nhất hai phần tử. Cho $p \not\supseteq q$, và lấy $(i, j) \in q \setminus p$. Nếu $i \in \operatorname{dom}(p)$ thì $p \perp q$. Nếu $i \notin \operatorname{dom}(p)$ thì $r = p \cup \{(i, j')\}$ với $j' \ne j$ không tương thích với $q$.

Poset $\{\mathbb{1}, a\}$ với $a < \mathbb{1}$ không phân tách: ta có $\mathbb{1} \not\le a$, nhưng mỗi điều kiện đều tương thích với $a$. Poset gồm các tập con vô hạn của $\omega$ với $\subseteq$ cũng không phân tách. Lấy $p = \omega$ và $q = \omega \setminus \{0\}$. Mỗi tập vô hạn đều tương thích với $q$.
:::

## Các tập mở chính quy

Đại số ứng với một poset cho trước đến từ tôpô. Xét tập mở $U = (0, 1) \cup (1, 2)$ trong $\mathbb{R}$. Tập này thiếu điểm 1 (@fig:fpos-regular-open). Phần trong của bao đóng của $U$ lấp chỗ hổng: $\operatorname{int} \overline{U} = \operatorname{int} [0, 2] = (0, 2)$.

::: figure fig:fpos-regular-open {fig=f9-fpos-regular-open width=0.85}
Trên cùng: tập mở $U = (0, 1) \cup (1, 2)$. Ở giữa: bao đóng $[0, 2]$ của $U$. Dưới cùng: phần trong $(0, 2)$ của bao đóng. Vậy $U$ không phải là một tập mở chính quy.
:::

::: definition def:fpos-regular-open (Tập mở chính quy)
Cho $X$ là một không gian tôpô. Một tập mở $U \subseteq X$ là một **tập mở chính quy** nếu $U = \operatorname{int} \overline{U}$. Ta viết $\operatorname{RO}(X)$ cho tập mọi tập mở chính quy của $X$, với thứ tự là quan hệ bao hàm.
:::

Với một tập mở $U$, đặt $\neg U = \operatorname{int}(X \setminus U)$. Đây là tập mở lớn nhất không có điểm chung với $U$. Vậy với các tập mở $U$ và $V$, ta có $U \cap V = \emptyset$ khi và chỉ khi $V \subseteq \neg U$.

::: lemma lem:fpos-regular-open (Các quy tắc cho tập mở)
Cho $U$ và $V$ là các tập mở trong $X$.

1. Nếu $U \subseteq V$ thì $\neg V \subseteq \neg U$. Hơn nữa, $U \subseteq \neg \neg U$ và $\neg \neg \neg U = \neg U$.
2. Ta có $\operatorname{int} \overline{U} = \neg \neg U$. Vậy $U$ là mở chính quy khi và chỉ khi $U = \neg \neg U$, và mỗi tập $\neg U$ là mở chính quy.
3. Ta có $\neg \neg (U \cap V) = \neg \neg U \cap \neg \neg V$.
:::

::: proof
*Phần 1.* Nếu $U \subseteq V$ thì $\neg V$ không có điểm chung với $U$, nên $\neg V \subseteq \neg U$. Các tập $\neg U$ và $U$ không có điểm chung, nên $U \subseteq \neg \neg U$. Áp dụng điều này cho $\neg U$, ta được $\neg U \subseteq \neg \neg \neg U$. Bao hàm còn lại suy ra từ $U \subseteq \neg \neg U$ theo khẳng định đầu tiên.

*Phần 2.* Phần bù của $\operatorname{int}(X \setminus U)$ là $\overline{U}$. Vậy $\neg \neg U = \operatorname{int}(X \setminus \neg U) = \operatorname{int} \overline{U}$. Tập $\neg U$ là mở chính quy theo phần 1.

*Phần 3.* Bao hàm $\subseteq$ suy ra từ phần 1. Với bao hàm còn lại, đặt $N = \neg (U \cap V)$. Ta chỉ ra rằng $N$ không có điểm chung với $\neg \neg U \cap \neg \neg V$. Ta có $N \cap U \cap V = \emptyset$, nên $N \cap U \subseteq \neg V$. Do đó $N \cap U \cap \neg \neg V = \emptyset$, nên $N \cap \neg \neg V \subseteq \neg U$. Do đó $N \cap \neg \neg V \cap \neg \neg U = \emptyset$.
:::

::: proposition prop:fpos-regular-open-algebra (Đại số các tập mở chính quy)
Cho $X$ là một không gian tôpô khác rỗng. Khi đó $\operatorname{RO}(X)$ là một đại số Boole đầy đủ. Các phép toán của nó là
$$ U \wedge V = U \cap V, \qquad U \vee V = \neg \neg (U \cup V), \qquad \bigvee S = \neg \neg \bigcup S, \qquad \bigwedge S = \operatorname{int} \bigcap S , $$
phần bù của $U$ là $\neg U$, và $0 = \emptyset$, $1 = X$.
:::

::: proof
*Cận trên nhỏ nhất.* Cho $S \subseteq \operatorname{RO}(X)$. Tập $\neg \neg \bigcup S$ là mở chính quy, và mỗi $U \in S$ là tập con của nó. Nếu mỗi $U \in S$ là tập con của một tập mở chính quy $W$, thì $\bigcup S \subseteq W$, nên $\neg \neg \bigcup S \subseteq \neg \neg W = W$. Vậy $\neg \neg \bigcup S$ là cận trên nhỏ nhất.

*Cận dưới lớn nhất.* Đặt $W = \operatorname{int} \bigcap S$. Với $U \in S$, ta có $\neg \neg W \subseteq \neg \neg U = U$. Vậy $\neg \neg W$ là một tập con mở của $\bigcap S$, và $\neg \neg W \subseteq W$. Vậy $W$ là mở chính quy. Mỗi tập mở nằm trong mọi $U \in S$ đều nằm trong $W$. Với hai tập, $U \cap V$ vốn đã là mở.

*Phần bù.* Ta có $U \cap \neg U = \emptyset$. Tập $\neg (U \cup \neg U)$ không có điểm chung với $U$ và cũng không có điểm chung với $\neg U$. Vậy nó là một tập con của $\neg U \cap \neg \neg U = \emptyset$, và $U \vee \neg U = \neg \emptyset = X$.

*Các luật phân phối.* Theo phần 3 của bổ đề,
$$ U \wedge (V \vee W) = \neg \neg U \cap \neg \neg (V \cup W) = \neg \neg \bigl( (U \cap V) \cup (U \cap W) \bigr) = (U \wedge V) \vee (U \wedge W) . $$
Luật còn lại suy ra từ luật này: $(U \vee V) \wedge (U \vee W) = \bigl( (U \vee V) \wedge U \bigr) \vee \bigl( (U \vee V) \wedge W \bigr) = U \vee (U \wedge W) \vee (V \wedge W) = U \vee (V \wedge W)$.
:::

## Định lý

Bây giờ cho $\mathbb{P}$ là một poset forcing. Các tập đóng xuống dưới, mà ta đã gọi là mở trong @def:fpos-dense, là các tập mở của một tôpô trên $\mathbb{P}$: hợp và giao của các tập như vậy vẫn đóng xuống dưới. Từ đây trở đi, $\mathbb{P}$ mang tôpô này, và $\operatorname{RO}(\mathbb{P})$ là đại số các tập mở chính quy của nó. Với $U$ mở, các tập $\neg U$ và $\neg \neg U$ như sau:
$$ \neg U = \{q : q \perp u \text{ với mọi } u \in U\}, \qquad \neg \neg U = \{q : U \text{ trù mật dưới } q\} . $$
Thật vậy, $q \in \neg U$ khi và chỉ khi tập mở nhỏ nhất chứa $q$, tức là $\mathord{\downarrow} q = \{r : r \le q\}$, không có phần tử chung với $U$. Vậy $q \in \neg \neg U$ khi và chỉ khi mỗi $r \le q$ tương thích với một $u \in U$ nào đó. Vì $U$ mở, điều kiện này nói rằng mỗi $r \le q$ có một mở rộng thuộc $U$. Ta định nghĩa
$$ e(p) = \operatorname{int} \overline{\mathord{\downarrow} p} = \neg \neg \mathord{\downarrow} p = \{q : \text{mỗi } r \le q \text{ tương thích với } p\} . $$

::: theorem thm:fpos-completion (Bổ sung đầy đủ của một poset)
Cho $\mathbb{P}$ là một poset forcing, và đặt $B = \operatorname{RO}(\mathbb{P})$.

1. Đại số $B$ là một đại số Boole đầy đủ, và ánh xạ $e: \mathbb{P} \to B^+$ có các tính chất sau với mọi $p, q \in \mathbb{P}$:
   - nếu $p \le q$ thì $e(p) \le e(q)$;
   - nếu $p \perp q$ thì $e(p) \wedge e(q) = 0$;
   - với mỗi $b \in B^+$ có một $r \in \mathbb{P}$ với $e(r) \le b$.
2. Ta có $e(p) \le e(q)$ khi và chỉ khi mỗi mở rộng của $p$ tương thích với $q$. Nếu $\mathbb{P}$ phân tách thì $e(p) \le e(q)$ khi và chỉ khi $p \le q$.
3. Cho $C$ là một đại số Boole đầy đủ, và cho $f: \mathbb{P} \to C^+$ có ba tính chất của phần 1. Khi đó có đúng một phép đẳng cấu $h: B \to C$ thỏa mãn $h(e(p)) = f(p)$ với mọi $p \in \mathbb{P}$.
:::

Cặp $(B, e)$ là **bổ sung đầy đủ Boole** của $\mathbb{P}$. Phần 3 nói rằng cặp này là duy nhất, sai khác một phép đẳng cấu duy nhất. Chứng minh của phần 3 dài. Ở lần đọc đầu bạn có thể dừng lại sau phần 2.

::: proof
*Phần 1.* Đại số $B$ là một đại số Boole đầy đủ theo @prop:fpos-regular-open-algebra. Vì $p \in e(p)$, tập $e(p)$ khác rỗng. Tính chất thứ nhất suy ra từ định nghĩa của $e$ và phần 1 của @lem:fpos-regular-open. Nếu $p \perp q$ thì $\mathord{\downarrow} p \cap \mathord{\downarrow} q = \emptyset$, nên $e(p) \cap e(q) = \neg \neg \emptyset = \emptyset$ theo phần 3 của bổ đề. Với tính chất thứ ba, lấy một $r \in b$ bất kỳ. Khi đó $\mathord{\downarrow} r \subseteq b$, và $e(r) \subseteq \neg \neg b = b$.

*Phần 2.* Nếu $e(p) \subseteq e(q)$ thì $p \in e(q)$. Nếu $p \in e(q)$ thì $\mathord{\downarrow} p \subseteq e(q)$ và $e(p) \subseteq \neg \neg e(q) = e(q)$. Vậy $e(p) \le e(q)$ tương đương với $p \in e(q)$, và đây chính là phát biểu về các mở rộng của $p$. Nếu $\mathbb{P}$ phân tách và $p \not\le q$, thì có một $r \le p$ không tương thích với $q$, nên $e(p) \not\le e(q)$.

*Phần 3.* Ta chỉ dùng ba tính chất, nên mọi khẳng định dưới đây đúng cho $(B, e)$ và cho $(C, f)$. Ta phát biểu chúng cho $f$.

(a) *Ta có $p \perp q$ khi và chỉ khi $f(p) \wedge f(q) = 0$.* Một chiều là tính chất thứ hai. Nếu $r \le p$ và $r \le q$ thì $0 \ne f(r) \le f(p) \wedge f(q)$.

(b) *Ta có $f(p) \le f(q)$ khi và chỉ khi mỗi mở rộng của $p$ tương thích với $q$.* Nếu $r \le p$ và $r \perp q$, thì $f(r) \le f(p)$ và $f(r) \wedge f(q) = 0$, nên $f(p) \not\le f(q)$. Nếu $f(p) \not\le f(q)$ thì $f(r) \le f(p) \wedge \neg f(q)$ với một $r$ nào đó. Theo (a), $r$ và $p$ có một mở rộng chung $s$, và $s \perp q$, vì $f(s) \wedge f(q) = 0$.

(c) *Mỗi $c \in C$ là cận trên nhỏ nhất của mọi $f(p)$ với $f(p) \le c$.* Đặt $d$ là cận trên nhỏ nhất này. Khi đó $d \le c$. Nếu $d \ne c$ thì $c \wedge \neg d \ne 0$, nên $f(p) \le c \wedge \neg d$ với một $p$ nào đó. Khi đó $f(p) \le d$ theo định nghĩa của $d$, và $f(p) \le \neg d$. Vậy $f(p) = 0$, mâu thuẫn.

Bây giờ ta định nghĩa
$$ h(b) = \bigvee \{f(p) : e(p) \le b\} \text{ với } b \in B, \qquad k(c) = \bigvee \{e(p) : f(p) \le c\} \text{ với } c \in C . $$

(d) *Ta có $f(q) \le h(b)$ khi và chỉ khi $e(q) \le b$.* Nếu $e(q) \le b$ thì $f(q)$ là một trong các phần tử mà ta lấy cận trên nhỏ nhất. Bây giờ giả sử $e(q) \not\le b$. Khi đó $e(r) \le e(q) \wedge \neg b$ với một $r$ nào đó, và theo (a) có một mở rộng chung $s$ của $r$ và $q$. Vậy $e(s) \le \neg b$. Nếu $e(p) \le b$ thì $e(s) \wedge e(p) = 0$, nên $s \perp p$ và $f(s) \wedge f(p) = 0$. Theo luật cho cận trên nhỏ nhất của các tập vô hạn, $f(s) \wedge h(b) = 0$. Vì $0 \ne f(s) \le f(q)$, ta được $f(q) \not\le h(b)$.

Theo (d) và (c), ta có $k(h(b)) = \bigvee \{e(q) : e(q) \le b\} = b$. Có thể đổi vai trò của $e$ và $f$ cho nhau, nên $h(k(c)) = c$. Cả hai ánh xạ giữ thứ tự $\le$. Vậy $h$ là một phép đẳng cấu của các thứ tự, và do đó của các đại số Boole, vì thứ tự xác định các phép toán.

*Điều kiện $h(e(p)) = f(p)$.* Theo (d), $f(q) \le h(e(p))$ khi và chỉ khi $e(q) \le e(p)$. Theo (b), điều này đúng khi và chỉ khi $f(q) \le f(p)$, vì cả hai bất đẳng thức nói cùng một điều về $q$ và $p$. Vậy các phần tử $h(e(p))$ và $f(p)$ có cùng các $f(q)$ nằm dưới chúng, và theo (c) hai phần tử này bằng nhau.

*Tính duy nhất.* Một phép đẳng cấu $h'$ với $h' \circ e = f$ giữ mọi cận trên nhỏ nhất. Vậy $h'(b) = h' \bigl( \bigvee \{e(p) : e(p) \le b\} \bigr) = \bigvee \{f(p) : e(p) \le b\} = h(b)$ theo (c).
:::

::: example ex:fpos-completions (Ba bổ sung đầy đủ)
*Chín điều kiện.* Ánh xạ từ $\operatorname{Fn}(2, 2)$ đến các tập con của $\{00, 01, 10, 11\}$ ở đầu mục này có ba tính chất trên. Vậy bổ sung đầy đủ của $\operatorname{Fn}(2, 2)$ là đại số có 4 nguyên tử và 16 phần tử.

*Xích.* Trong $\{\mathbb{1}, a\}$ với $a < \mathbb{1}$, ta được $e(\mathbb{1}) = e(a) = \{\mathbb{1}, a\}$. Bổ sung đầy đủ có hai phần tử 0 và 1. Ánh xạ $e$ không phải là đơn ánh.

*Các điều kiện nhị phân hữu hạn.* Với $\operatorname{Fn}(\omega, 2)$, lấy $C = \operatorname{RO}(2^\omega)$, với tôpô của @def:tych-cantor-cube, và $f(p) = \{x \in 2^\omega : p \subseteq x\}$. Các tập này vừa mở vừa đóng, nên chúng là mở chính quy, và chúng tạo thành một cơ sở của tôpô. Ba tính chất đều đúng, nên $\operatorname{RO}(\operatorname{Fn}(\omega, 2)) \cong \operatorname{RO}(2^\omega)$.
:::

::: pitfall
Nếu $\mathbb{P} \in M$ thì $M$ có thể dựng bổ sung đầy đủ của riêng mình $B = \operatorname{RO}(\mathbb{P})^M$. Trong $M$, mỗi tập con của $B$ có cận trên nhỏ nhất. Nhìn từ $\mathbf{V}$, đại số $B$ là đếm được, và một tập $S \subseteq B$ không thuộc $M$ không nhất thiết có cận trên nhỏ nhất. Khái niệm “trù mật” là tuyệt đối, nhưng “đầy đủ” thì không.
:::

Các phần tử của $\operatorname{RO}(\mathbb{P})$ có thể dùng làm các giá trị chân lý: điều kiện $p$ quyết định rằng $b$ đúng nếu $e(p) \le b$. Scott và Solovay xây dựng phương pháp forcing trên ý tưởng này.

::: check chk:fpos-completion
1. Trong các tập $(0, 1) \cup (2, 3)$, $\mathbb{R} \setminus \{0\}$ và $(0, 1) \cup (1, 2) \cup (3, 4)$, những tập nào là mở chính quy trong $\mathbb{R}$? Với các tập còn lại, hãy cho $\neg \neg U$.
2. Hãy cho bổ sung đầy đủ của poset $\{\mathbb{1}, a, b\}$ với $a \perp b$. Bổ sung đầy đủ này có bao nhiêu phần tử?
3. Chỉ ra rằng $D \subseteq \mathbb{P}$ là tiền trù mật khi và chỉ khi $\bigvee \{e(d) : d \in D\} = 1$ trong $\operatorname{RO}(\mathbb{P})$.
4. Trong poset gồm các tập con vô hạn của $\omega$ với $\subseteq$, chỉ ra rằng $e(a) \le e(b)$ khi và chỉ khi $a \setminus b$ hữu hạn.
:::
