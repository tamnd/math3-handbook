---
title: "Không gian đối ngẫu"
source: content/A14-lattices-universal-algebra/04-priestley-duality/03-prd-dual-space.md
source_hash: "9517b132"
translator: agent
reviewed_by: ""
---

Một *dàn phân phối bị chặn* là một dàn phân phối có một phần tử nhỏ nhất $0$ và một phần tử lớn nhất $1$. Dàn có một phần tử, trong đó $0 = 1$, cũng được tính là một dàn như thế. Một *đồng cấu bị chặn* là một đồng cấu dàn $h$ với $h(0) = 0$ và $h(1) = 1$.

Các đồng cấu phải giữ nguyên phần tử nhỏ nhất và phần tử lớn nhất. Ánh xạ hằng $h \colon \mathbf{2} \to \mathbf{2}$ có giá trị $1$ là một đồng cấu dàn. Ảnh ngược của lọc nguyên tố $\{1\}$ qua $h$ là toàn bộ $\mathbf{2}$, và đó không phải là một lọc thực sự. Vậy một đồng cấu làm thay đổi phần tử nhỏ nhất hoặc phần tử lớn nhất không nhất thiết kéo các lọc nguyên tố về các lọc nguyên tố, và nó không có ánh xạ đối ngẫu.

Cho $L$ là một dàn phân phối bị chặn, và gọi $X(L)$ là tập các lọc nguyên tố của nó, sắp thứ tự theo quan hệ bao hàm. Về mặt tập hợp, $X(L)$ là tập $\operatorname{PF}(L)$ của Chương 2. Một lọc nguyên tố chứa $1$, vì nó là một tập trên khác rỗng. Nó không chứa $0$, vì nó là lọc thực sự. Một đồng cấu từ $L$ lên $\mathbf{2}$ bảo toàn thứ tự, nên nó giữ nguyên phần tử nhỏ nhất và phần tử lớn nhất. Một đồng cấu bị chặn vào $\mathbf{2}$ là một toàn ánh. Vậy theo @prop:mdi-two-element, $F \mapsto \chi_F$ là một song ánh từ $X(L)$ lên tập các đồng cấu bị chặn $L \to \mathbf{2}$.

Ta đồng nhất $F$ với $\chi_F$, một phần tử của tích $2^L$. Cho $\{0, 1\}$ tôpô rời rạc, cho $2^L$ tôpô tích (@def:spq-product), và cho $X(L)$ tôpô con. Các tập gồm các $f$ với $f(a) = 1$ và các tập gồm các $f$ với $f(a) = 0$ lập thành một tiền cơ sở của $2^L$. Trên $X(L)$, chúng trở thành các tập
$$ \widehat{a} = \{F \in X(L) : a \in F\} $$ {#eq:prd-hat}
và các phần bù của chúng. Đây là tập $\sigma(a)$ của @eq:mdi-sigma. Với một đại số Boole, đó là tập $\widehat{a}$ của @eq:stn-hat, theo @prop:stn-prime-ultrafilter.

::: theorem thm:prd-dual-space (Không gian đối ngẫu) {lean="none: Mathlib has Order.PFilter.IsPrime and PriestleySpace at commit fc4f59e577f and no dual space of a lattice; the tie waits for Math3/A14/Ch04Priestley.lean"}
Cho $L$ là một dàn phân phối bị chặn.

1. Tập $X(L)$ đóng trong $2^L$, và nó compact.
2. Với mọi $a, b \in L$, $\widehat{a \wedge b} = \widehat{a} \cap \widehat{b}$ và $\widehat{a \vee b} = \widehat{a} \cup \widehat{b}$. Ngoài ra $\widehat{0} = \varnothing$, $\widehat{1} = X(L)$, và mỗi $\widehat{a}$ là một tập trên vừa mở vừa đóng.
3. Không gian $X(L)$ với thứ tự bao hàm là một không gian Priestley.
:::

::: proof
(1) Một ánh xạ $f \colon L \to \mathbf{2}$ là một đồng cấu bị chặn khi và chỉ khi $f(0) = 0$, $f(1) = 1$, và điều sau đúng với mọi $a, b \in L$:
$$ f(a \wedge b) = f(a) \wedge f(b) , \quad f(a \vee b) = f(a) \vee f(b) . $$
Cố định $a$ và $b$. Ánh xạ $f \mapsto (f(a), f(b), f(a \wedge b), f(a \vee b))$ từ $2^L$ vào không gian rời rạc hữu hạn $2^4$ là liên tục. Các đẳng thức đòi hỏi giá trị của nó nằm trong một tập con nhất định của $2^4$, và mỗi tập con như thế đều đóng. Vậy tập các $f$ thỏa mãn các đẳng thức đó là đóng. Hai điều kiện về phần tử nhỏ nhất và phần tử lớn nhất cũng cho các tập đóng. Tập $X(L)$ là giao của mọi tập đóng này, nên nó đóng. Không gian $2^L$ compact theo @thm:tych-tychonoff, nên $X(L)$ compact theo @thm:tcpt-closed-subset.

(2) Hai đẳng thức đúng vì $\sigma$ là một đồng cấu dàn (@thm:mdi-representation). Không lọc nguyên tố nào chứa $0$, và mỗi lọc nguyên tố đều chứa $1$. Tập $\widehat{a}$ và phần bù của nó đều mở, nên $\widehat{a}$ vừa mở vừa đóng. Nếu $a \in F$ và $F \subseteq G$, thì $a \in G$, nên $\widehat{a}$ là một tập trên.

(3) Cho $F \not\subseteq G$ là hai lọc nguyên tố, và chọn $a \in F \setminus G$. Khi đó $\widehat{a}$ là một tập trên vừa mở vừa đóng chứa $F$ và không chứa $G$. Cùng với (1), điều này cho thấy $X(L)$ là một không gian Priestley.
:::

Không gian $X(L)$ là *không gian đối ngẫu* của $L$. @fig:prd-dual-space vẽ ví dụ tiếp theo.

::: example ex:prd-omega-dual (Không gian đối ngẫu của xích ω + 1)
Cho $C$ là xích $0 < 1 < 2 < \dots < \omega$. Mỗi lọc thực sự của một xích đều là nguyên tố, vì $a \vee b$ là phần tử lớn hơn trong hai phần tử $a$ và $b$. Cho $F$ là một lọc thực sự. Nếu $F$ chứa một số, gọi $m$ là số nhỏ nhất trong đó; khi đó $m \ge 1$ và $F = \mathord{\uparrow} m$. Nếu không, $F = \{\omega\} = \mathord{\uparrow} \omega$. Vậy $X(C)$ gồm các lọc $\mathord{\uparrow} 1 \supsetneq \mathord{\uparrow} 2 \supsetneq \mathord{\uparrow} 3 \supsetneq \cdots$ và lọc $\mathord{\uparrow} \omega$, lọc này nằm dưới mọi lọc kia.

Với mỗi số $n$, ta có $\widehat{n} = \{\mathord{\uparrow} 1, \dots, \mathord{\uparrow} n\}$, và $\widehat{\omega} = X(C)$. Vậy $\{\mathord{\uparrow} k\} = \widehat{k} \setminus \widehat{k - 1}$ là mở với $k \ge 1$, và mỗi $\mathord{\uparrow} k$ là một điểm cô lập. Một lân cận cơ sở của $\mathord{\uparrow} \omega$ là tập các $F \in X(C)$ trùng với $\mathord{\uparrow} \omega$ tại hữu hạn phần tử $c_1, \dots, c_r \in C$. Lấy một số $n$ sao cho $n \ge c_i$ với mỗi $c_i$ là số. Với $k > n$, lọc $\mathord{\uparrow} k$ chứa $c_i$ khi và chỉ khi $c_i = \omega$, giống như $\mathord{\uparrow} \omega$. Vậy mỗi lân cận của $\mathord{\uparrow} \omega$ chứa $X(C) \setminus \widehat{n}$, và dãy $\mathord{\uparrow} k$ hội tụ về $\mathord{\uparrow} \omega$. Ánh xạ $\mathord{\uparrow} (n + 1) \mapsto n$, $\mathord{\uparrow} \omega \mapsto \omega$ là một phép đồng phôi lên không gian $\omega + 1$ của @ex:prd-omega, và nó đảo ngược thứ tự.

Một tập trên của $X(C)$ chứa $\mathord{\uparrow} \omega$ thì là toàn bộ $X(C)$. Một tập trên chứa $\mathord{\uparrow} k$ thì chứa $\mathord{\uparrow} 1, \dots, \mathord{\uparrow} k$. Vậy các tập trên còn lại là các tập $\widehat{n}$ và tập $N$ của mọi $\mathord{\uparrow} k$ với $k \ge 1$. Tập $N$ mở, nhưng bao đóng của nó chứa $\mathord{\uparrow} \omega$. Vậy các tập trên vừa mở vừa đóng là các tập $\widehat{c}$ với $c \in C$, và chúng lập thành một bản sao của $C$.
:::

::: figure fig:prd-dual-space {fig=a14-prd-dual-space width=0.8}
Bên trái: xích $C = \omega + 1$. Bên phải: không gian đối ngẫu $X(C)$ của nó, trong đó lọc lớn hơn nằm cao hơn. Các điểm cô lập $\mathord{\uparrow} k$ hội tụ xuống $\mathord{\uparrow} \omega$, và tập trên vừa mở vừa đóng $\widehat{2}$ được đánh dấu.
:::

::: check chk:prd-dual-space

1. Tìm $X(\mathbf{2})$ như một tập con của $2^{\mathbf{2}}$.
2. $X(L)$ là gì với dàn $L$ có một phần tử?
:::
