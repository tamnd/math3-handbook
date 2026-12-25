---
title: "Các tập thưa"
source: content/D14-computational-complexity/02-np-revisited/06-npcr-sparse.md
source_hash: "8396f3e3"
translator: agent
reviewed_by: ""
---

Giả sử $\mathrm{SAT} \le_p S$ với một tập thưa $S$ (@def:npcr-tally). Khi đó phép quy dẫn đưa các công thức thỏa được có độ dài $n$, với số lượng tăng theo hàm mũ, tới một số lượng đa thức các từ. Vậy nó phải thường xuyên cho cùng một từ với các công thức khác nhau, và hai công thức có cùng giá trị thì hoặc cả hai đều thỏa được, hoặc cả hai đều không thỏa được.

::: theorem thm:npcr-mahaney (Mahaney) {lean="none: chưa có trong Mathlib"}
Nếu $\mathrm{P} \neq \mathrm{NP}$, thì không tập thưa nào là NP-khó. Nói cách khác, nếu $\mathrm{SAT} \le_p S$ với một tập thưa $S$, thì $\mathrm{P} = \mathrm{NP}$.
:::

Đây là [[mahaney-theorem|**định lý Mahaney**]] [@mahaney1982]. Ta đi theo chứng minh ngắn hơn của M. Ogiwara và O. Watanabe [@ogiwarawatanabe1991]. Tập $S$ không nhất thiết thuộc $\mathrm{NP}$. Chỉ cần đa thức của nó tồn tại là đủ.

## Các câu hỏi về phía bên trái

Các phép gán cho một công thức $\varphi$ có $m$ biến là các từ trong $\{0, 1\}^m$, và ta xếp chúng từ trái sang phải như các số. Nếu chỉ đặt một câu hỏi về $\varphi$, ta chỉ được một từ nằm trong $S$ hoặc nằm ngoài $S$, và ta không có gì để so sánh. Vì vậy ta đặt một câu hỏi cho mỗi phép gán.

::: definition def:npcr-left-set (Tập trái) {lean="none: chưa có trong Mathlib"}
[[left-set|**Tập trái**]] $\mathrm{Left}$ của $\mathrm{SAT}$ gồm các cặp $\langle \varphi, a \rangle$ mà $\varphi$ có một phép gán thỏa mãn $b \leq a$. Ở đây $\varphi$ là một công thức có $m$ biến, và $a, b \in \{0, 1\}^m$ được so sánh như các cách viết nhị phân.
:::

Tập $\mathrm{Left}$ thuộc $\mathrm{NP}$, vì $b$ là một chứng chỉ. Cho $\varphi$ là một công thức thỏa được, và gọi $a^*$ là phép gán thỏa mãn ngoài cùng bên trái của nó. Khi đó $\langle \varphi, a \rangle \in \mathrm{Left}$ khi và chỉ khi $a \geq a^*$. Vậy mọi câu trả lời ở bên trái $a^*$ đều là “không”, và mọi câu trả lời từ $a^*$ trở đi đều là “có”, như trong @fig:npcr-left-set. Ta muốn tìm ranh giới này.

::: figure fig:npcr-left-set {fig=d14-npcr-left-set width=0.95}
Trong hình là $32$ phép gán của công thức trong @ex:npcr-pruning. Các phép gán thỏa mãn có một vòng tròn bao quanh. Tập trái gồm các chấm tô đặc, ứng với câu trả lời “có”: mọi phép gán kể từ phép gán thỏa mãn ngoài cùng bên trái $a^* = 01101$ trở đi.
:::

Bây giờ cho $S$ là một tập thưa với đa thức $p$, và giả sử $\mathrm{SAT} \le_p S$. Khi đó $\mathrm{Left} \le_p S$ nhờ một hàm $f$ với $|f(w)| \leq q(|w|)$, trong đó $q$ là một đa thức mà ta chọn là không giảm. Với một $\varphi$ cố định, gọi $f(\langle \varphi, a \rangle)$ là *nhãn* của $a$. Mọi nhãn cho $\varphi$ có độ dài không vượt quá $q(N)$, trong đó $N$ là độ dài của $\langle \varphi, a \rangle$. Vậy các nhãn của các $a \geq a^*$ là không quá $B = p(q(N))$ từ khác nhau, tất cả đều thuộc $S$. Các nhãn của các $a < a^*$ không thuộc $S$. Ta không kiểm tra được một nhãn có thuộc $S$ hay không, nhưng ta so sánh được các nhãn với nhau.

## Tìm kiếm có tỉa

Ta lập một danh sách các ứng viên cho $l$ chữ cái đầu tiên của $a^*$, lần lượt với $l = 0, 1, \dots, m$. Ứng với một từ $u$ có $l$ chữ cái là khoảng gồm mọi phép gán bắt đầu bằng $u$. Đầu phải của khoảng này là $u1^{m-l}$, và ta gán cho $u$ nhãn của đầu phải ấy.

::: algorithm alg:npcr-pruning (Tìm phép gán thỏa mãn ngoài cùng bên trái)
Bắt đầu với danh sách chỉ chứa từ rỗng. Với $l = 1, \dots, m$, làm như sau.

1. *Tách.* Thay mỗi $u$ trong danh sách bằng $u0$ và $u1$.
2. *Trùng nhãn.* Nếu nhiều từ trong danh sách có cùng một nhãn, chỉ giữ từ ngoài cùng bên trái trong số đó.
3. *Quá nhiều.* Nếu còn lại nhiều hơn $B$ từ, chỉ giữ $B$ từ ngoài cùng bên phải.

Cuối cùng, kiểm tra từng phép gán trong danh sách. Nếu có một phép gán thỏa mãn $\varphi$, trả lời “có”. Nếu không, trả lời “không”.
:::

::: lemma lem:npcr-pruning (Việc tỉa không bao giờ làm mất phép gán ngoài cùng bên trái) {lean="none: đã được kiểm thử trong chương trình"}
Cho $\varphi$ là một công thức thỏa được. Sau mỗi vòng $l$, danh sách chứa từ $u^*$ gồm $l$ chữ cái đầu tiên của $a^*$.
:::

::: proof
Ta dùng quy nạp theo $l$. Sau khi tách, $u^*$ ở trong danh sách. Đầu phải của $u^*$ lớn hơn hoặc bằng $a^*$, nên nhãn của $u^*$ thuộc $S$.

*Trùng nhãn.* Giả sử Bước 2 bỏ $u^*$. Khi đó có một từ $u' < u^*$ trong danh sách có cùng nhãn, nên nhãn của $u'$ thuộc $S$. Theo phép quy dẫn, đầu phải của $u'$ lớn hơn hoặc bằng $a^*$. Nhưng khoảng của $u'$ nằm bên trái khoảng của $u^*$, và khoảng của $u^*$ chứa $a^*$. Vậy đầu phải của $u'$ nhỏ hơn $a^*$, mâu thuẫn.

*Quá nhiều.* Sau Bước 2, mọi nhãn trong danh sách đôi một khác nhau. Các từ $u \geq u^*$ trong danh sách có đầu phải lớn hơn hoặc bằng $a^*$, nên nhãn của chúng thuộc $S$. Có không quá $B$ nhãn như vậy, nên có không quá $B$ từ như vậy. Đó là các từ ngoài cùng bên phải của danh sách, và $u^*$ là một trong các từ đó. Vậy Bước 3 giữ lại $u^*$.
:::

::: proof (của @thm:npcr-mahaney)
Chạy @alg:npcr-pruning. Thuật toán này tính không quá $2B$ nhãn trong mỗi vòng, và cuối cùng kiểm tra không quá $B$ phép gán. Số $B$ là đa thức theo độ dài của $\varphi$, và thời gian tính một nhãn cũng vậy. Nếu $\varphi$ thỏa được, thì theo bổ đề, danh sách cuối cùng chứa $a^*$, và câu trả lời là “có”. Nếu $\varphi$ không thỏa được, thì không phép kiểm tra nào thành công, và câu trả lời là “không”. (Nếu $\varphi$ không có biến nào, hãy kiểm tra trực tiếp.) Vậy $\mathrm{SAT} \in \mathrm{P}$, và $\mathrm{P} = \mathrm{NP}$.
:::

::: example ex:npcr-pruning (Năm biến và ba nhãn)
Cho $\varphi = (x_1 \vee x_2) \wedge (x_1 \vee x_3) \wedge (x_1 \vee x_4 \vee x_5) \wedge (\neg x_1 \vee \neg x_3) \wedge (\neg x_4 \vee \neg x_5)$. Công thức này có tám phép gán thỏa mãn, và phép gán ngoài cùng bên trái là $a^* = 01101$. Ta tự đặt ra các nhãn, và đọc $a$ như một số. Nếu $a \geq a^*$, nhãn của $a$ là $s_j$ với $j = a \bmod 3$, và ba từ này thuộc $S$. Nếu $a < a^*$, nhãn của $a$ là $t_j$ với $j = a \bmod 5$, và các từ này không thuộc $S$. Vậy $B = 3$.

| Vòng | Danh sách sau khi tách, kèm nhãn | Bị bỏ vì trùng nhãn | Bị bỏ vì quá nhiều |
| --- | --- | --- | --- |
| $1$ | $0 : s_0$, $1 : s_1$ | | |
| $2$ | $00 : t_2$, $01 : s_0$, $10 : s_2$, $11 : s_1$ | | $00$ |
| $3$ | $010 : t_1$, $011 : s_0$, $100 : s_1$, $101 : s_2$, $110 : s_0$, $111 : s_1$ | $110$, $111$ | $010$ |
| $4$ | $0110 : s_1$, $0111 : s_0$, $1000 : s_2$, $1001 : s_1$, $1010 : s_0$, $1011 : s_2$ | $1001$, $1010$, $1011$ | |
| $5$ | $01100 : t_2$, $01101 : s_1$, $01110 : s_2$, $01111 : s_0$, $10000 : s_1$, $10001 : s_2$ | $10000$, $10001$ | $01100$ |

Từ đầu tiên của danh sách cuối cùng thỏa mãn $\varphi$. Phép tìm kiếm đã tính $24$ nhãn, còn cây có $62$ nút bên dưới gốc. @fig:npcr-pruning cho thấy các danh sách.
:::

::: figure fig:npcr-pruning {fig=d14-npcr-pruning width=1.0}
Phép tìm kiếm của @ex:npcr-pruning. Mỗi hàng là một vòng, và mỗi hộp là khoảng của một từ trong danh sách sau khi tách. Các hộp tô màu được giữ lại. Một hộp có sọc có cùng nhãn với một hộp ở bên trái nó, và một hộp rỗng là một từ bị bỏ vì quá nhiều. Đường nét đứt ở chỗ phép gán thỏa mãn ngoài cùng bên trái.
:::

Trong chương trình, các từ là các số có $m$ chữ số nhị phân, và `label` là hàm $f$.

```go file=examples/D14/npsets/prune.go region=prune
// Pruned looks for the least word a of m letters with ok(a). The words are numbers with m binary
// digits. The label of a word is label(a), and the search knows only this: if a0 is the least word
// with ok(a0), then the words from a0 on have at most bound different labels, and no word below a0
// has one of these.
func Pruned(m, bound int, label func(uint) string, ok func(uint) bool) (a uint, found bool, levels []Level) {
    list := []uint{0} // the prefixes of the present level, in increasing order
    for l := 1; l <= m; l++ {
        var next, kept []uint
        for _, u := range list {
            next = append(next, 2*u, 2*u+1)
        }
        seen := map[string]bool{}
        for _, u := range next {
            end := (u+1)<<(m-l) - 1 // the last word with the prefix u
            if s := label(end); !seen[s] {
                seen[s] = true
                kept = append(kept, u)
            }
        }
        list = kept[max(0, len(kept)-bound):]
        levels = append(levels, Level{next, list})
    }
    for _, a := range list {
        if ok(a) {
            return a, true, levels
        }
    }
    return 0, false, levels
}
```

@exr:npcr-compute-pruning chạy hàm này trên các công thức ngẫu nhiên. Chứng minh của định lý tương đối hóa được, nếu ta thay $\mathrm{SAT}$ bằng một tập NP-đầy đủ cho các máy dùng lời sấm đang xét.

::: check chk:npcr-sparse
1. Trong @ex:npcr-pruning, giữ nguyên $a^*$ và $B = 3$, nhưng cho mọi $a < a^*$ có cùng nhãn $t_0$. Thuật toán có còn tìm ra $a^*$ không?
2. Điều gì hỏng trong chứng minh nếu ta gán cho $u$ nhãn của đầu *trái* $u0^{m-l}$ của khoảng của nó?
3. Tập $S$ có không quá $2^{\sqrt n}$ từ có độ dài không vượt quá $n$, và $\mathrm{SAT} \le_p S$. Chứng minh cho ta điều gì?
:::
