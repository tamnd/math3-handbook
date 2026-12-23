---
title: Bài toán tương ứng Post
source: content/F5-computability/07-reductions/04-rice-pcp.md
source_hash: "60e27a45"
translator: agent
reviewed_by: ""
---

Các bài toán cho đến giờ đều nói về chương trình. Năm 1946, Post tìm ra một bài toán không quyết định được mà không nhắc đến máy nào cả, một câu đố với các quân domino. Nó trở thành điểm xuất phát quen thuộc cho các chứng minh rằng những bài toán về từ và văn phạm là không quyết định được.

::: definition def:rice-pcp (Bài toán tương ứng Post)
Cho $\Sigma$ là một bảng chữ cái hữu hạn.

1. Một *thể hiện* là một danh sách hữu hạn các quân domino $\frac{t_1}{b_1}, \dots, \frac{t_k}{b_k}$, mỗi quân là một cặp từ trên $\Sigma$, gồm một từ trên $t_i$ và một từ dưới $b_i$.
2. Một *lời giải* là một dãy khác rỗng $i_1, \dots, i_n$ các số trong $\{ 1, \dots, k \}$, được phép lặp lại, sao cho $t_{i_1} t_{i_2} \cdots t_{i_n} = b_{i_1} b_{i_2} \cdots b_{i_n}$.
3. **Bài toán tương ứng Post** hỏi, với một thể hiện, nó có lời giải hay không. *Bài toán cải biên* hỏi nó có lời giải với $i_1 = 1$ hay không.
:::

::: lean def:rice-pcp
:::

@fig:rice-pcp cho thấy một thể hiện với bốn quân domino và lời giải $1, 2, 3, 1, 4$ của nó. Nếu bỏ quân domino thứ tư thì không có lời giải. Giả sử một lời giải dùng quân domino $i$ đúng $n_i$ lần. Đếm các chữ $b$ ở trên và ở dưới cho $n_2 = n_1$, đếm $c$ cho $n_3 = n_2$, và đếm $a$ cho $n_1 + n_3 = n_1 + n_2 + n_3$. Vậy $n_2 = 0$, rồi $n_1 = n_3 = 0$, và lời giải là rỗng, điều mà một lời giải không được phép.

::: figure fig:rice-pcp {fig=f5-rice-pcp width=1.0}
Ở trên, một thể hiện với bốn quân domino. Ở dưới, lời giải $1, 2, 3, 1, 4$ của nó: các từ trên và các từ dưới đều ghép thành $abcaaabc$. Các đường chấm nối những chữ ở cùng một vị trí trong hai từ.
:::

Việc tìm một lời giải chỉ giữ một trạng thái: phần của từ dài hơn mà từ ngắn hơn chưa với tới. Ta có thể thêm một quân domino khi các từ của nó khớp với phần đó.

::: algorithm alg:rice-pcp-search (Tìm một lời giải)
1. đầu vào: các quân domino $\frac{t_1}{b_1}, \dots, \frac{t_k}{b_k}$ và các cận $N$ cho số quân domino và $L$ cho độ dài của một trạng thái
2. một trạng thái là một từ $r$ cùng một phía, trên hoặc dưới, đang đi trước một đoạn $r$; bắt đầu từ trạng thái rỗng
3. với $n = 1, \dots, N$: với mỗi trạng thái của vòng trước và mỗi quân domino $i$, thêm $t_i$ và $b_i$, so sánh hai từ, và bỏ kết quả nếu chúng khác nhau ở chỗ cả hai đều có chữ
4. nếu kết quả là trạng thái rỗng thì trả về lời giải dẫn tới nó; nếu không thì giữ nó lại nếu độ dài của nó không quá $L$ và nó là mới
5. trả về “không tìm thấy lời giải trong phạm vi các cận”
:::

Hàm Go `Search` thực hiện @alg:rice-pcp-search. Khi không có các cận, nó trả về một lời giải đúng khi có lời giải, và nếu không thì có thể chạy mãi mãi. Vậy tập các thể hiện có lời giải là liệt kê được, theo nghĩa của Chương 8, và định lý dưới đây cho thấy rằng không cận nào tính được từ thể hiện có thể thay thế việc tìm kiếm. Trong một trường hợp đặc biệt, bài toán là dễ.

::: proposition prop:rice-pcp-unary (Một chữ cái)
Giả sử mọi quân domino đều có các từ trên $\{ a \}$, dạng $\frac{a^{p_i}}{a^{q_i}}$. Thể hiện có lời giải đúng khi $p_i = q_i$ với một $i$ nào đó, hoặc $p_i > q_i$ và $p_j < q_j$ với các $i$ và $j$ nào đó. Vậy bài toán trên một chữ cái là quyết định được.
:::

::: proof
Một quân domino với $p_i = q_i$ tự nó là một lời giải. Nếu $p_i > q_i$ và $p_j < q_j$, lấy quân domino $i$ đúng $q_j - p_j$ lần và quân domino $j$ đúng $p_i - q_i$ lần, theo thứ tự bất kỳ. Từ trên dài hơn từ dưới $(q_j - p_j)(p_i - q_i) + (p_i - q_i)(p_j - q_j) = 0$ chữ, và hai từ trên một chữ cái có cùng độ dài thì bằng nhau. Nếu không điều nào đúng, thì $p_i > q_i$ với mọi $i$ hoặc $p_i < q_i$ với mọi $i$, nên từ trên của mọi dãy đều dài hơn từ dưới của nó, hoặc ngắn hơn.
:::

::: lean prop:rice-pcp-unary
:::

## Thể hiện của một máy

Cho $M$ là một máy Turing có một trạng thái $h$ không có hàng nào, và cho $w$ là một đầu vào. Các trạng thái của $M$, các ký hiệu băng của nó và chữ $\#$ phải là các chữ phân biệt. Một cấu hình $u\,q\,v$ là một từ, và lần chạy của $M$ trên $w$ là từ $\# C_0 \# C_1 \# C_2 \# \cdots$ gồm các cấu hình của nó. Thể hiện $D_{M, w}$ làm cho hai từ của một lời giải ghép thành lần chạy này, với từ trên đi sau từ dưới một cấu hình. Các quân domino của nó là:

1. quân domino đầu tiên $\frac{\#}{\# q_0 w \#}$, với $w = \sqcup$ nếu $w$ rỗng;
2. $\frac{a}{a}$ với mọi ký hiệu băng $a$, cùng $\frac{\#}{\#}$ và $\frac{\#}{\sqcup \#}$, chúng chép lại một cấu hình và có thể thêm một ký hiệu trống ở đầu bên phải của nó;
3. với mọi hàng $q, a \mapsto b, \mathrm{R}, p$, quân domino $\frac{q a}{b p}$;
4. với mọi hàng $q, a \mapsto b, \mathrm{L}, p$, các quân domino $\frac{c q a}{p c b}$ với mọi ký hiệu băng $c$, và $\frac{\# q a}{\# p \sqcup b}$;
5. $\frac{a h}{h}$ và $\frac{h a}{h}$ với mọi ký hiệu băng $a$, và quân domino cuối cùng $\frac{h \# \#}{\#}$.

Các quân domino của mục 3 và 4 thực hiện một bước tại đầu đọc, và các quân domino của mục 2 chép lại phần còn lại. Khi từ dưới đạt tới $h$, các quân domino của mục 5 cho phép từ trên đuổi kịp: chúng ăn dần băng từng chữ một, và quân domino cuối cùng khép lại lời giải. Hàm Go `FromTM` dựng thể hiện này; phần của nó cho các mục 3 đến 5 như sau.

```go file=examples/F5/reduce/pcp.go region=fromtm
for _, k := range keys {
    q, a, act := letter(k.State), k.Sym, m.Delta[k]
    p, b := letter(act.Next), act.Write
    if act.Move == tm.R {
        inst = append(inst, Domino{s(q, a), s(b, p)})
        continue
    }
    for _, c := range g {
        inst = append(inst, Domino{s(c, q, a), s(p, c, b)})
    }
    inst = append(inst, Domino{s('#', q, a), s('#', p, tm.Blank, b)})
}
for _, a := range g {
    inst = append(inst, Domino{s(a, h), s(h)}, Domino{s(h, a), s(h)})
}
inst = append(inst, Domino{s(h, '#', '#'), "#"})
```

::: lemma lem:rice-pcp-run (Các lời giải ghép thành lần chạy) {lean="none: chứng minh cần phép mã hóa các lần chạy của máy bằng domino, và chứng minh này dài"}
$D_{M, w}$ có một lời giải bắt đầu bằng quân domino đầu tiên của nó đúng khi lần chạy của $M$ trên $w$ đi vào $h$.
:::

::: proof
Giả sử lần chạy đi vào $h$ sau $t$ bước, qua các cấu hình $C_0, \dots, C_t$. Bắt đầu bằng quân domino đầu tiên. Với mỗi $k < t$, thêm các quân domino có từ trên chép lại $C_k$ và dấu $\#$ sau nó. Đó là $\frac{a}{a}$ cho mỗi chữ ở xa đầu đọc và quân domino của hàng được dùng tại đầu đọc. Ở cuối là $\frac{\#}{\#}$, hoặc $\frac{\#}{\sqcup \#}$ khi đầu đọc đi qua cuối từ. Một quân domino $\frac{\# q a}{\# p \sqcup b}$ cũng lấy luôn dấu $\#$ trước $C_k$, thay cho bản chép $\frac{\#}{\#}$ của vòng trước. Các từ dưới ghép thành $C_{k + 1} \#$. Bây giờ từ dưới đi trước từ trên một đoạn $C_t \#$. Chép lại $C_t \#$ một lần nữa, với một quân domino của mục 5 thay cho một bản chép. Việc này bỏ đi một chữ cạnh $h$, và từ dưới đi trước một đoạn là $C_t \#$ đã rút ngắn. Lặp lại cho đến khi từ dưới đi trước một đoạn $h \#$, rồi thêm $\frac{h \# \#}{\#}$.

Ngược lại, lấy một lời giải bắt đầu bằng quân domino đầu tiên, và gọi $x$ là từ mà từ trên và từ dưới của nó cùng ghép thành. Mọi quân domino của các mục 1 đến 4 đều có từ dưới dài ít nhất bằng từ trên, và từ dưới của quân domino đầu tiên thì dài hơn. Vậy lời giải dùng một quân domino của mục 5, quân này có $h$ ở trên, và $x$ chứa $h$. Cắt $x$ tại các chữ $\#$ thành các khối; từ trên chạy sau từ dưới một khối. Xét một khối không có $h$ và có một trạng thái $q$. Không quân domino nào chép lại $q$. Vậy các quân domino có từ trên ghép thành khối đó là các bản chép, một quân domino của mục 3 hoặc 4 tại $q$, được xác định bởi các chữ cạnh $q$, và ở cuối là $\frac{\#}{\#}$, $\frac{\#}{\sqcup \#}$ hoặc quân domino đầu tiên. Các từ dưới của chúng ghép thành cấu hình sau khối đó, có thể có thêm một ký hiệu trống ở đầu bên phải, rồi đến khối $q_0 w$ nếu quân domino đầu tiên được dùng. Bằng quy nạp, mọi khối của $x$ cho tới khối đầu tiên có $h$ đều là một cấu hình của lần chạy của $M$ trên $w$. Vậy lần chạy đi vào $h$.
:::

@fig:rice-pcp-from-tm vẽ thể hiện cho hải ly bận rộn $\mathrm{BB}_2$, với các hàng $A, \sqcup \mapsto 1, \mathrm{R}, B$, $A, 1 \mapsto 1, \mathrm{L}, B$, $B, \sqcup \mapsto 1, \mathrm{L}, A$ và $B, 1 \mapsto 1, \mathrm{R}, H$. Nó có $18$ quân domino. `Search` tìm ra lời giải ngắn nhất của nó, với $35$ quân domino và một từ gồm $50$ chữ.

::: figure fig:rice-pcp-from-tm {fig=f5-rice-pcp-from-tm width=1.0}
Thể hiện $D_{M, w}$ cho hải ly bận rộn có hai trạng thái, $A$ và $B$, cùng trạng thái dừng $H$, trên băng trống. Ở trên, $18$ quân domino của nó. Ở dưới, từ của lời giải của nó, được cắt thành các khối tại các chữ $\#$: các cấu hình của lần chạy, $A \sqcup$, $1 B \sqcup$, $A 1 1$ và cứ thế, rồi băng $11H11$ bị ăn dần từng chữ một.
:::

## Tính không quyết định được

Để rời khỏi bài toán cải biên, ta thêm một chữ $\star$ xen giữa các chữ. Với một từ $x = x_1 \cdots x_n$, viết ${\star}x = \star x_1 \star x_2 \cdots \star x_n$ và $x{\star} = x_1 \star x_2 \star \cdots x_n \star$.

::: algorithm alg:rice-tm-to-pcp (Từ bài toán cải biên đến bài toán gốc)
1. đầu vào: một thể hiện $\frac{t_1}{b_1}, \dots, \frac{t_k}{b_k}$ của bài toán cải biên với các từ khác rỗng, trên một bảng chữ cái không chứa $\star$ và $\$$
2. đầu ra: các quân domino $\frac{{\star}t_1}{\star b_1{\star}}$, rồi $\frac{{\star}t_i}{b_i{\star}}$ với $i = 1, \dots, k$, rồi $\frac{\star \$}{\$}$
:::

Vì không từ nào rỗng, quân domino mới đầu tiên là quân duy nhất có hai từ bắt đầu bằng cùng một chữ, nên mọi lời giải đều bắt đầu bằng nó. Quân cuối cùng là quân duy nhất có hai từ kết thúc bằng cùng một chữ. Một lời giải của thể hiện cũ bắt đầu từ quân domino $1$ cho một lời giải của thể hiện mới, bắt đầu bằng quân domino mới đầu tiên và kết thúc bằng quân cuối cùng. Ngược lại, cắt một lời giải của thể hiện mới sau chữ $\$$ đầu tiên của nó và xóa các chữ $\star$ và $\$$. Phần còn lại là một lời giải của thể hiện cũ bắt đầu bằng quân domino $1$. Hàm Go `ToPCP` dựng thể hiện mới. Các từ của $D_{M, w}$ đều khác rỗng. Với $\mathrm{BB}_2$, thể hiện mới có $20$ quân domino, và `Search` tìm ra một lời giải gồm $36$ quân domino và $102$ chữ sau $14\,133$ trạng thái.

::: theorem thm:rice-pcp (Post) {lean="none: chứng minh cần phép mã hóa các lần chạy của máy bằng domino, mà thư viện này chưa phát biểu"}
$K \le_m \mathrm{PCP}$, trong đó $\mathrm{PCP}$ là tập các mã của những thể hiện có lời giải. Vậy bài toán tương ứng Post là không quyết định được, và bài toán cải biên cũng vậy.
:::

::: proof
Hàm $\psi(e) \simeq \Phi(e, e)$ là hàm bộ phận tính được, với miền xác định $K$. Theo @thm:turm-simulates-regm, có một máy Turing $M_K$ tính nó, nên $M_K$ dừng trên $1^e$ đúng khi $e \in K$. Sửa $M_K$ sao cho nó chỉ dừng ở một trạng thái $h$ không có hàng nào, một dạng đơn giản hơn của phép sửa trong chứng minh của @thm:halt-busy-beaver: mỗi hàng $q, a$ còn thiếu trở thành $q, a \mapsto a, \mathrm{R}, h$. Ánh xạ $e \mapsto D_{M_K, 1^e}$ là tính được, vì nó viết ra một danh sách cố định các quân domino và từ $1^e$. Theo @lem:rice-pcp-run, nó quy dẫn $K$ về bài toán cải biên. Hợp với @alg:rice-tm-to-pcp, nó quy dẫn $K$ về $\mathrm{PCP}$.
:::

::: check chk:rice-pcp
1. Tìm một lời giải của $\frac{ab}{a}, \frac{b}{bb}$, hoặc chứng tỏ rằng không có. Làm tương tự với $\frac{a}{ab}, \frac{bb}{b}$.
2. Lời giải dùng những quân domino nào của thể hiện hải ly bận rộn cho bước $A 1 1 \to B \sqcup 1 1$?
3. Vì sao quân domino $\frac{\#}{\sqcup \#}$ không làm thay đổi lần chạy mà một lời giải ghép thành?
:::
