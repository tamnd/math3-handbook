---
title: "Topos Cohen"
source: content/F10-topos-theory/09-cohen-topos/03-cotp-topos.md
source_hash: "f6f27fee"
translator: agent
reviewed_by: ""
---

Mục này dựng topos của các điều kiện Cohen và đưa ra các công cụ để tính toán trong topos đó. Chân lý tại một điều kiện tuân theo các mục của quan hệ cưỡng bức. Các bó hằng là các tập cũ của $\mathsf{Set}$ bên trong topos, và các mệnh đề bậc nhất về chúng giữ nguyên chân lý của mình.

## Các điều kiện và các bó

::: definition def:cotp-cohen-topos (Topos Cohen) {lean="none: chương này không có liên kết với Lean"}
Cho $P$ là một tập sắp thứ tự bộ phận mà các phần tử của nó tạo thành một tập. Ta viết $\mathsf{Sh}_{\neg\neg}(P)$ cho topos các bó trên $P$ đối với tôpô trù mật (@def:gtop-dense). Cho $B$ là một tập khác rỗng. *Tập sắp thứ tự bộ phận Cohen* $\operatorname{Fn}(B \times \mathbb{N}, 2)$ là tập các hàm bộ phận hữu hạn $p$ từ $B \times \mathbb{N}$ vào $2 = \{0, 1\}$, với $q \le p$ khi $q \supseteq p$. Các phần tử của nó là các *điều kiện*. Topos $\mathsf{Sh}_{\neg\neg}(\operatorname{Fn}(B \times \mathbb{N}, 2))$ là **topos Cohen** của $B$.
:::

Theo @ex:lawt-poset-not-not, tôpô trù mật trên $P$ là tôpô $\neg\neg$ của $\mathsf{PSh}(P)$. Vậy $\mathsf{Sh}_{\neg\neg}(P)$ là một topos Boole theo @thm:lawt-double-negation. Các vật dưới cuối của nó là các tập dưới chính quy của $P$. Tập sắp thứ tự bộ phận Cohen có điều kiện rỗng $\varnothing$ là phần tử lớn nhất. Hai điều kiện $p$ và $q$ là *tương thích* nếu chúng có một mở rộng chung. Với tập sắp thứ tự bộ phận Cohen, điều này có nghĩa là $p$ và $q$ trùng nhau tại các vị trí mà cả hai đều xác định. Khi đó $p \cup q$ là mở rộng chung lớn nhất của chúng. Trong trường hợp ngược lại, chúng là *không tương thích*. Gói `examples/F10/conditions` lưu một điều kiện trên hữu hạn vị trí dưới dạng hai mặt nạ bit, và nó kiểm tra thứ tự và tính tương thích bằng các phép toán bit.

```go file=examples/F10/conditions/cond.go region=order
// Extends reports whether q ≤ p, that is, whether q contains p.
func (q Cond) Extends(p Cond) bool {
    return p.Dom&^q.Dom == 0 && q.Val&p.Dom == p.Val
}

// Compatible reports whether p and q agree on their common places.
func Compatible(p, q Cond) bool {
    return (p.Val^q.Val)&p.Dom&q.Dom == 0
}

// Meet returns the union of two compatible conditions, the largest
// condition below both. The second result is false if they are not
// compatible.
func Meet(p, q Cond) (Cond, bool) {
    if !Compatible(p, q) {
        return Cond{}, false
    }
    return Cond{Dom: p.Dom | q.Dom, Val: p.Val | q.Val}, true
}
```

Một tập $D$ các điều kiện là trù mật dưới $p$ nếu mỗi $q \le p$ có một mở rộng thuộc $D$. Chẳng hạn, các điều kiện xác định tại một vị trí cố định $(b, n)$ là trù mật dưới mỗi $p$. Nếu $q$ không xác định tại $(b, n)$, ta mở rộng $q$ bằng một giá trị tại đó. @fig:cotp-dense cho thấy điều này với một hàng vị trí.

::: figure fig:cotp-dense {fig=f10-cotp-dense width=0.85}
Tập $D$ các điều kiện xác định tại vị trí 5 là trù mật dưới $p = \{0 \mapsto 1, 2 \mapsto 0\}$. Trái: $p$. Giữa: ba điều kiện $q \le p$. Phải: với mỗi $q$, một mở rộng $r \in D$, có đóng khung. Chương trình kiểm tra các quan hệ thứ tự. Một phép tìm kiếm đầy đủ trong các điều kiện trên các vị trí từ 0 đến 5 kiểm tra rằng $D$ trù mật dưới $p$. Nó cũng kiểm tra rằng “giá trị 1 tại vị trí 5” không trù mật dưới $p$.
:::

## Chân lý tại một điều kiện

Cho $X$ là một bó trên $P$, cho $x \in X(p)$, và cho $\phi$ là một công thức trong một ngữ cảnh có $[\![ \vec{x} ]\!] = X$. Như trong @cor:intl-site-forcing, $p \Vdash \phi(x)$ có nghĩa là $x \in [\![ \phi ]\!](p)$. Với $q \le p$, ta viết $x|_q$ cho hạn chế của $x$ về $q$. Một câu có ngữ cảnh $1$, và khi đó ta viết $p \Vdash \phi$.

::: proposition prop:cotp-truth (Cưỡng bức trong các bó đối với “không không”) {lean="none: chương này không có liên kết với Lean"}
Cho $X$ là một bó trên $P$ đối với tôpô trù mật, $x \in X(p)$, và $\phi$, $\psi$ là các công thức trong ngữ cảnh.

1. Nếu $p \Vdash \phi(x)$ và $q \le p$, thì $q \Vdash \phi(x|_q)$.
2. $p \Vdash \phi(x)$ khi và chỉ khi các $q \le p$ mà $q \Vdash \phi(x|_q)$ là trù mật dưới $p$.
3. Không điều kiện nào cưỡng bức $\bot$. Tiếp theo, $p \Vdash (\phi \vee \psi)(x)$ khi và chỉ khi các $q \le p$ cưỡng bức $\phi(x|_q)$ hoặc $\psi(x|_q)$ là trù mật dưới $p$. Và $p \Vdash (\exists y \colon Y \, \phi)(x)$ khi và chỉ khi các $q \le p$ mà $q \Vdash \phi(x|_q, y)$ với một $y \in Y(q)$ nào đó là trù mật dưới $p$.
4. $p \Vdash (\phi \Rightarrow \psi)(x)$ khi và chỉ khi mỗi $q \le p$ mà cưỡng bức $\phi(x|_q)$ thì cũng cưỡng bức $\psi(x|_q)$. Vậy $p \Vdash \neg\phi(x)$ khi và chỉ khi không có $q \le p$ nào cưỡng bức $\phi(x|_q)$. Và $p \Vdash (\forall y \colon Y \, \phi)(x)$ khi và chỉ khi $q \Vdash \phi(x|_q, y)$ với mọi $q \le p$ và mọi $y \in Y(q)$.
5. $p \Vdash \phi(x)$ khi và chỉ khi $p \Vdash \neg\neg\phi(x)$. Các $q \le p$ cưỡng bức $\phi(x|_q)$ hoặc $\neg\phi(x|_q)$ là trù mật dưới $p$.
6. Một câu $\phi$ là hằng đúng khi và chỉ khi mỗi điều kiện cưỡng bức nó, và $\neg\phi$ là hằng đúng khi và chỉ khi không điều kiện nào cưỡng bức $\phi$.
:::

::: proof
*1.* Vật con $[\![ \phi ]\!]$ là một tiền bó con của $X$, nên nó đóng với phép hạn chế.

*2.* Nếu $p \Vdash \phi(x)$, thì theo phần 1 tập đó gồm mọi $q \le p$. Ngược lại, gọi $D$ là tập đó, một sàng trù mật trên $p$. Các phần tử $x|_q$ với $q \in D$ tạo thành một họ tương thích của bó $[\![ \phi ]\!]$, nên chúng có một phần tử dán $z \in [\![ \phi ]\!](p)$. Cả $z$ và $x$ đều là phần tử dán trong $X$, nên $z = x$, và $x \in [\![ \phi ]\!](p)$.

*3 và 4.* Đây là các mục của @cor:intl-site-forcing, trong đó một sàng trên $p$ phủ khi nó trù mật dưới $p$. Sàng rỗng không trù mật dưới $p$, vì $p \le p$ không có mở rộng nào thuộc sàng đó. Mục cho $\neg\phi$ là mục cho $\phi \Rightarrow \bot$.

*5.* Áp dụng phần 4 hai lần, $p \Vdash \neg\neg\phi(x)$ nói rằng không có $q \le p$ nào cưỡng bức $\neg\phi$, tức là mỗi $q \le p$ có một $r \le q$ nào đó cưỡng bức $\phi$. Điều này nói rằng các điều kiện cưỡng bức $\phi$ là trù mật dưới $p$, và đó là phần 2. Với khẳng định thứ hai, lấy $q \le p$. Nếu không có $r \le q$ nào cưỡng bức $\phi(x|_r)$, thì $q \Vdash \neg\phi(x|_q)$ theo phần 4.

*6.* Nghĩa của câu là một bó con $[\![ \phi ]\!]$ của $1$. Câu là hằng đúng khi bó con này là toàn bộ $1$, tức là khi mỗi điều kiện cưỡng bức $\phi$. Theo phần 4, $p \Vdash \neg \phi$ khi và chỉ khi không có $q \le p$ nào cưỡng bức $\phi$. Vậy mỗi điều kiện cưỡng bức $\neg\phi$ khi và chỉ khi không điều kiện nào cưỡng bức $\phi$.
:::

Vậy giá trị chân lý của $\phi$ tại $p$ là tập các $q \le p$ cưỡng bức $\phi$. Theo phần 2, nó là một tập dưới chính quy. Các mục này là các mục của quan hệ cưỡng bức của F9. Sự khác biệt nằm ở cách đọc: ở đây chúng là các định lý về một topos, được suy ra từ logic nội tại của topos đó.

## Các bó hằng

Cho $\Delta S$ là tiền bó hằng của một tập $S$ và $L = \mathbf{a} \Delta$, như trong @prop:etop-nno-grothendieck. Ta viết $\hat{S} = L S$. Bó $\hat{S}$ là **bó hằng trên site** với giá trị $S$, ở đây là site $P$ với tôpô trù mật. Với $s \in S$, gọi $\hat{s} \colon 1 \to \hat{S}$ là ảnh qua $L$ của ánh xạ $s \colon 1 \to S$, và ta dùng cùng ký hiệu đó cho phần tử của nó tại mỗi giai đoạn. Như vậy $\hat{s} = \eta(s)$ tại mỗi giai đoạn, trong đó $\eta \colon \Delta S \to \mathbf{a} \Delta S$ là đơn vị của phép bó hóa.

::: proposition prop:cotp-constant (Các bó hằng trên một tập sắp thứ tự bộ phận) {lean="none: chương này không có liên kết với Lean"}
Cho $P$ là một tập sắp thứ tự bộ phận khác rỗng mà các phần tử của nó tạo thành một tập, với tôpô trù mật, và cho $S$ là một tập.

1. $\Delta S$ là tiền bó tách, nên $\hat{S} = (\Delta S)^+$. Một phần tử của $\hat{S}(p)$ là một lớp $[D, f]$ của một sàng trù mật $D$ trên $p$ và một hàm $f \colon D \to S$ với $f(r) = f(q)$ khi $r \le q$ trong $D$. Hai lớp bằng nhau khi và chỉ khi các hàm trùng nhau trên một sàng trù mật nào đó trên $p$.
2. Với mỗi $x \in \hat{S}(p)$, các $q \le p$ mà $x|_q = \hat{s}$ với một $s \in S$ nào đó là trù mật dưới $p$. Nếu $s \neq s'$, thì $\hat{s} \neq \hat{s}'$ tại mỗi giai đoạn.
3. $L$ là một liên hợp trái của hàm tử $\Gamma(F) = \mathsf{Sh}_{\neg\neg}(P)(1, F)$. Nó bảo toàn các giới hạn hữu hạn và mọi đối giới hạn, và $\hat{\mathbb{N}}$ cùng với $\hat{0}$ và $L(s)$ là một vật số tự nhiên.
4. Với tập sắp thứ tự bộ phận Cohen, $\Delta S$ là một bó khi và chỉ khi $S$ có nhiều nhất một phần tử.
:::

::: proof
*1.* Trong $\Delta S$ mỗi phép hạn chế là ánh xạ đồng nhất. Một sàng trù mật $D$ trên $p$ chứa một $q \le p$ nào đó, nên hai phần tử của $S$ trùng nhau trên $D$ thì bằng nhau. Vậy $\Delta S$ là tiền bó tách, và $\hat{S} = (\Delta S)^+$ theo phần 2 của @thm:shfs-plus. Vì các phép hạn chế là các ánh xạ đồng nhất, một họ tương thích của $\Delta S$ trên $D$ là một hàm $f$ trên $D$ với $f(r) = f(q)$ khi $r \le q$. Phần còn lại là định nghĩa của $(\Delta S)^+$.

*2.* Lấy $x = [D, f]$ và $q \in D$. Sàng $D$ chứa mỗi $r \le q$, và $f$ là hằng trên các phần tử đó với giá trị $s = f(q)$. Vậy $x|_q = [{\downarrow} q, f|_{{\downarrow} q}] = \eta(s) = \hat{s}$. Ở đây $D$ trù mật dưới $p$. Theo phần 2 của @thm:shfs-plus, $\eta$ là đơn ánh tại mỗi giai đoạn, và điều này cho khẳng định thứ hai.

*3.* Chứng minh của @prop:etop-nno-grothendieck chỉ ra rằng $L \dashv \Gamma$, rằng $L$ bảo toàn các giới hạn hữu hạn, và rằng $\hat{\mathbb{N}}$ là một vật số tự nhiên. Một liên hợp trái bảo toàn các đối giới hạn.

*4.* Với $S$ rỗng hoặc có một phần tử, vì một sàng trù mật không rỗng, mỗi họ tương thích có đúng một phần tử dán. Lấy $s \neq s'$ trong $S$ và $b \in B$. Gọi $D$ là sàng các điều kiện xác định tại $(b, 0)$, một sàng trù mật trên $\varnothing$. Đặt $f(q) = s$ nếu $q(b, 0) = 1$ và $f(q) = s'$ nếu $q(b, 0) = 0$. Đây là một họ tương thích, và một phần tử dán $z \in \Delta S(\varnothing) = S$ sẽ thỏa mãn $z = s$ và $z = s'$.
:::

Kết quả tiếp theo là công cụ chính của chương. Nó nói rằng topos tính toán với các tập cũ như $\mathsf{Set}$ tính toán. Một công thức có *kiểu hằng* nếu mỗi biến của nó có một kiểu $\hat{S}$. Ngoài logic, các ký hiệu duy nhất của nó là $=$, các vật con $L(R)$ với các quan hệ $R \subseteq S_1 \times \dots \times S_k$, và các ánh xạ $L(f)$. Theo phần 3, $L(R)$ là một vật con của $L(S_1 \times \dots \times S_k) \cong \hat{S}_1 \times \dots \times \hat{S}_k$.

::: corollary cor:cotp-constants (Các tập cũ giữ nguyên chân lý bậc nhất của chúng) {lean="none: chương này không có liên kết với Lean"}
Cho $P$ như trong @prop:cotp-constant, cho $S$, $T$ là các tập, và cho $p \in P$.

1. $p \Vdash \hat{s} = \hat{s}'$ khi và chỉ khi $s = s'$. Với $R \subseteq S \times T$, $p \Vdash \langle \hat{s}, \hat{t} \rangle \in L(R)$ khi và chỉ khi $(s, t) \in R$. Với $f \colon S \to T$, $L(f) \, \hat{s} = \widehat{f(s)}$.
2. $p \Vdash \forall x \colon \hat{S} \; \phi(x)$ khi và chỉ khi $p \Vdash \phi(\hat{s})$ với mọi $s \in S$. Ở đây $\phi$ có thể chứa các phần tử của các bó tại giai đoạn $p$.
3. $p \Vdash \exists x \colon \hat{S} \; \phi(x)$ khi và chỉ khi các $q \le p$ mà $q \Vdash \phi(\hat{s})$ với một $s \in S$ nào đó là trù mật dưới $p$.
4. Cho $\phi(x_1, \dots, x_k)$ có kiểu hằng, và cho $s_1, \dots, s_k$ là các phần tử của các tập ứng với các kiểu đó. Hoặc mỗi điều kiện cưỡng bức $\phi(\hat{s}_1, \dots, \hat{s}_k)$, hoặc không điều kiện nào cưỡng bức nó, và trường hợp thứ nhất xảy ra khi và chỉ khi $\phi(s_1, \dots, s_k)$ đúng trong $\mathsf{Set}$.
5. Một ánh xạ $g \colon \hat{S} \to Y$ là một đơn cấu khi và chỉ khi với mọi $s \neq s'$, không điều kiện nào cưỡng bức $g(\hat{s}) = g(\hat{s}')$.
6. Cho $j \colon \widehat{\mathcal{P}(\mathbb{N})} \to P\hat{\mathbb{N}}$ là tên của vật con $L(\ni)$ của $\widehat{\mathcal{P}(\mathbb{N})} \times \hat{\mathbb{N}}$, trong đó $\ni$ là tập các cặp $(A, n)$ với $n \in A$. Khi đó $p \Vdash \hat{n} \in j(\hat{A})$ khi và chỉ khi $n \in A$, và $j$ là một đơn cấu.
:::

::: proof
*1.* Theo phần 2 của @thm:intl-kripke-joyal, với $x, y \in X(p)$ ta có $p \Vdash x = y$ khi và chỉ khi $x = y$. Vậy khẳng định thứ nhất là phần 2 của @prop:cotp-constant. Hàm tử $L$ bảo toàn các đơn cấu, và phần tử $\langle \hat{s}, \hat{t} \rangle$ là $\widehat{(s, t)}$ trong $L(S \times T)$. Nếu $(s, t) \in R$, thì $\widehat{(s, t)}$ nằm trong $L(R)$. Nếu $\widehat{(s, t)} \in L(R)(p)$, thì theo phần 2 của @prop:cotp-constant áp dụng cho $L(R)$, có một $q \le p$ mà $\widehat{(s, t)} = \hat{r}$ với $r \in R$. Khẳng định thứ nhất, áp dụng cho $S \times T$, cho ta $(s, t) = r \in R$. Khẳng định cuối cùng đúng vì $L$ là một hàm tử.

*2.* Nếu $p$ cưỡng bức công thức, ta lấy $y = \hat{s}$ trong phần 4 của @prop:cotp-truth. Ngược lại, lấy $q \le p$ và $x \in \hat{S}(q)$. Theo phần 2 của @prop:cotp-constant, các $r \le q$ mà $x|_r = \hat{s}$ với một $s$ nào đó là trù mật dưới $q$. Mỗi $r$ như vậy cưỡng bức $\phi(\hat{s})$ theo phần 1 của @prop:cotp-truth, nên nó cưỡng bức $\phi(x|_r)$. Theo phần 2 của @prop:cotp-truth, $q \Vdash \phi(x)$, và phần 4 cho khẳng định.

*3.* Nếu $q \Vdash \phi(y)$ với $y \in \hat{S}(q)$, thì tại các điều kiện của một tập trù mật dưới $q$, phần tử $y$ hạn chế thành một $\hat{s}$ nào đó. Vậy hai yêu cầu trù mật, của phần 3 của @prop:cotp-truth và của khẳng định, là tương đương.

*4.* Ta dùng quy nạp theo $\phi$. Với các công thức nguyên tử, đây là phần 1, vì một hạng thức dựng từ các ánh xạ $L(f)$ được tính trong $\mathsf{Set}$. Với $\wedge$ điều này là rõ. Nếu $\phi$ hoặc $\psi$ đúng, mọi điều kiện cưỡng bức công thức đó, nên mọi điều kiện cưỡng bức $\phi \vee \psi$. Nếu cả hai đều sai, không điều kiện nào cưỡng bức công thức nào trong hai công thức đó, và một tập trù mật dưới $p$ thì không rỗng, nên không điều kiện nào cưỡng bức $\phi \vee \psi$. Nếu $\phi$ sai hoặc $\psi$ đúng, phần 4 của @prop:cotp-truth chỉ ra rằng mọi điều kiện cưỡng bức $\phi \Rightarrow \psi$. Nếu $\phi$ đúng và $\psi$ sai, thì $p$ cưỡng bức $\phi$ và không cưỡng bức $\psi$, nên $p$ không cưỡng bức $\phi \Rightarrow \psi$. Phép phủ định là trường hợp $\psi = \bot$. Các lượng từ suy ra từ phần 2 và phần 3 theo cùng cách.

*5.* Ta dùng phần 1 của @prop:intl-mono-epi, phần 6 của @prop:cotp-truth và phần 2 hai lần. Vậy $g$ là một đơn cấu khi và chỉ khi mỗi $p$ cưỡng bức $g(\hat{s}) = g(\hat{s}') \Rightarrow \hat{s} = \hat{s}'$ với mọi $s, s'$. Với $s = s'$ điều này luôn đúng. Với $s \neq s'$, không điều kiện nào cưỡng bức $\hat{s} = \hat{s}'$, nên theo phần 4 của @prop:cotp-truth điều đó nói rằng không có $q$ nào cưỡng bức $g(\hat{s}) = g(\hat{s}')$.

*6.* Theo định nghĩa của tên, $p \Vdash \hat{n} \in j(\hat{A})$ khi và chỉ khi $p \Vdash \langle \hat{A}, \hat{n} \rangle \in L(\ni)$, và đây là phần 1. Lấy $A \neq A'$, chẳng hạn với $n \in A \setminus A'$. Nếu $q \Vdash j(\hat{A}) = j(\hat{A}')$, thì $q$ cưỡng bức $\hat{n} \in j(\hat{A}')$, vì nó cưỡng bức $\hat{n} \in j(\hat{A})$. Điều này mâu thuẫn với khẳng định thứ nhất. Vậy $j$ là một đơn cấu theo phần 5.
:::

Theo phần 4, $\hat{\mathbb{N}}$ cùng với $L(+)$, $L(\cdot)$ và $L(<)$ thỏa mãn đúng những câu bậc nhất mà $\mathbb{N}$ thỏa mãn. Phần 4 không nói gì về các lượng từ chạy trên $P\hat{\mathbb{N}}$, vốn không phải là một bó hằng. Mục 9.4 chỉ ra rằng $j$ không phải là một toàn cấu, nên topos có các tập con của $\hat{\mathbb{N}}$ không phải là tập cũ. Ta cũng viết $\hat{A}$ cho $j(\hat{A})$.

::: check chk:cotp-topos
Trong tập sắp thứ tự bộ phận Cohen, tìm một mở rộng chung của $\{(b, 1) \mapsto 0\}$ và $\{(b, 2) \mapsto 1\}$, và chỉ ra rằng $\{(b, 1) \mapsto 0\}$ và $\{(b, 1) \mapsto 1, (b, 2) \mapsto 1\}$ không tương thích. Sau đó dùng phần 4 của @cor:cotp-constants để xác định xem mỗi điều kiện có cưỡng bức $\forall m \colon \hat{\mathbb{N}} \; \exists n \colon \hat{\mathbb{N}} \; m < n$ hay không.
:::
