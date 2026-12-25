---
title: "Máy có lời sấm"
source: content/F5-computability/10-arithmetical-hierarchy/03-ahier-oracles.md
source_hash: "b4361b37"
translator: agent
reviewed_by: ""
---

Một phép quy dẫn nhiều-một hỏi một câu hỏi và trả về câu trả lời của nó. Turing cho phép một máy hỏi nhiều câu hỏi [@turing1939].

::: definition def:ahier-oracle (Máy có lời sấm)
Một **máy có lời sấm** là một máy thanh ghi với các lệnh của @def:rgm-program và thêm một lệnh nữa, $\mathrm{ask}(r, k)$. Các chương trình của nó là các chương trình có lời sấm. Mỗi lần chạy có một lời sấm, là một tập $A \subseteq \mathbb{N}$: $\mathrm{ask}(r, k)$ đi tới lệnh tiếp theo nếu $R_r \in A$, và nhảy tới lệnh $k$ nếu $R_r \notin A$.
:::

::: lean def:ahier-oracle
:::

Các chương trình có lời sấm được đánh số theo cách của @prop:rgm-numbering, với các số lệnh mới là $0$ cho halt, $3r + 1$ cho $\mathrm{inc}(r)$, $3 \pi(r, k) + 2$ cho $\mathrm{dec}(r, k)$ và $3 \pi(r, k) + 3$ cho $\mathrm{ask}(r, k)$. Chương trình có lời sấm $e$ với lời sấm $A$ tính một hàm bộ phận $\varphi^A_e$, có miền xác định $W^A_e$. Một tập là tính được trong $A$ nếu hàm chỉ thị của nó là một $\varphi^A_e$ nào đó, và c.e. trong $A$ nếu nó là một $W^A_e$ nào đó.

::: definition def:ahier-turing-reducible (Phép quy Turing)
Một tập $B$ là **khả quy Turing** về $A$, viết $B \le_T A$, nếu $B$ tính được trong $A$. Một chương trình có lời sấm tính $\chi_B$ với lời sấm $A$ là một **phép quy Turing**. Ta viết $A \equiv_T B$ nếu $A \le_T B$ và $B \le_T A$, và $A <_T B$ nếu $A \le_T B$ nhưng không có $B \le_T A$.
:::

::: lean def:ahier-turing-reducible
:::

Chương trình `NextIn` là $\mathrm{ask}(1, 5), \mathrm{dec}(1, 7), \mathrm{inc}(0), \mathrm{dec}(2, 2), \mathrm{inc}(1), \mathrm{dec}(2, 1)$. Thanh ghi $2$ luôn bằng $0$, nên $\mathrm{dec}(2, k)$ là một lệnh nhảy tới $k$. Các lệnh $1$, $5$ và $6$ tăng $x$ lên cho tới khi lời sấm trả lời có, và các lệnh $2$ tới $4$ chuyển $R_1$ vào $R_0$. Vậy `NextIn` cho đầu ra là số $y \ge x$ nhỏ nhất thuộc tập lời sấm (@fig:ahier-oracle).

::: figure fig:ahier-oracle {fig=f5-ahier-oracle width=1.0}
Chương trình `NextIn` trên đầu vào $8$, với lời sấm là tập các số nguyên tố; các ô tô đậm là các số nguyên tố nhỏ hơn $16$. Nó nhận “không” tại $8$, $9$ và $10$ và “có” tại $11$, rồi dừng sau $44$ bước với đầu ra $11$.
:::

::: algorithm alg:ahier-oracle (Chạy với một lời sấm)
Đầu vào: một chương trình có lời sấm $P$, một thủ tục trả lời “$x \in A$?”, một đầu vào và một giới hạn số bước.

1. Chạy $P$ như trong Chương 1.
2. Tại $\mathrm{ask}(r, k)$, hỏi xem $x = R_r$ có thuộc $A$ không, và ghi lại $x$ cùng câu trả lời. Đi tiếp nếu có, và tới $k$ nếu không.
:::

```go file=examples/F5/hier/oracle.go region=ask
if ins := p[c.L-1]; ins.Op == Ask {
    x := c.Reg(ins.R)
    ans := in(x)
    qs = append(qs, Query{Step: t, X: x, In: ans})
    if ans {
        c.L++
    } else {
        c.L = ins.K
    }
    continue
}
p.Step(&c) // inc, dec and halt as in regm
```

Một lần chạy dừng chỉ hỏi hữu hạn câu hỏi, và mọi lời sấm có cùng các câu trả lời cho cùng một lần chạy. Đây là **nguyên lý sử dụng**. Một xâu hữu hạn $\sigma = \sigma(0) \cdots \sigma(m - 1)$ gồm các chữ số $0$ và $1$ là một phần của $A$, viết $\sigma \subseteq A$, nếu $\sigma(i) = 1 \iff i \in A$ với mọi $i < m$.

::: proposition prop:ahier-use (Nguyên lý sử dụng) {lean="none: thư viện này có máy có lời sấm, nhưng không có mối liên hệ giữa các lần chạy của chúng và RecursiveIn của Mathlib"}
Nếu $\varphi^A_e(x) = y$ thì có một $\sigma \subseteq A$ sao cho: $\varphi^B_e(x) = y$ với mọi $B$ thỏa $\sigma \subseteq B$. Hơn nữa, điều kiện “lần chạy của $e$ trên $x$ dừng trong vòng $t$ bước với đầu ra $y$, chỉ hỏi về các số nhỏ hơn độ dài của $\sigma$, và được trả lời bởi $\sigma$” là quyết định được theo $e, x, y, t, \sigma$.
:::

::: proof
Lấy $\sigma$ dài hơn mọi số được hỏi trong lần chạy. Với phần thứ hai, chạy $t$ bước và đọc các câu trả lời từ $\sigma$.
:::

::: proposition prop:ahier-preorder (Quan hệ khả quy Turing là một tiền thứ tự)
1. $A \le_T A$, và $A \le_T B$ cùng $B \le_T C$ kéo theo $A \le_T C$.
2. $A \le_m B$ kéo theo $A \le_T B$. Mọi tập quyết định được đều $\le_T$ mọi tập, và $A \equiv_T \overline{A}$.
3. Nếu $A$ là c.e. trong $B$ và $B \le_T C$ thì $A$ là c.e. trong $C$.
:::

::: proof
1. Chương trình $\mathrm{ask}(1, 3)$, $\mathrm{inc}(0)$, halt tính $\chi_A$ với lời sấm $A$. Với tính bắc cầu, cho $P$ tính $\chi_A$ với lời sấm $B$, và $Q$ tính $\chi_B$ với lời sấm $C$. Trong $P$, thay mỗi $\mathrm{ask}(r, k)$ bằng một lời gọi $Q$ trên $R_r$: với đầu ra $1$ thì đi tiếp, với $0$ thì nhảy tới $k$. Các macro (@prop:rgm-macro) được khai triển như trước.
2. Tính $f(x)$ rồi hỏi về nó; một tập quyết định được không cần câu hỏi nào; với $\overline{A}$, đổi chỗ các câu trả lời.
3. Như ở phần 1, với $P$ dừng đúng trên $A$.
:::

::: lean prop:ahier-preorder
:::

## Tương đối hóa

Các chứng minh của các Chương 6 tới 8 chỉ chạy và biến đổi chương trình, nên chúng vẫn đúng khi mọi chương trình còn được phép hỏi về một lời sấm cố định $A$. Đây là phép tương đối hóa. Đặc biệt:

- có một chương trình có lời sấm phổ dụng (@alg:halt-universal);
- định lý s-m-n (@thm:halt-smn) và bổ đề độn (@prop:halt-padding) đúng cho các chương trình có lời sấm;
- $B$ tính được trong $A$ khi và chỉ khi $B$ và $\overline{B}$ là c.e. trong $A$ (@thm:cenum-complement).

::: check chk:ahier-oracles
1. `NextIn` cho đầu ra gì trên đầu vào $14$ với lời sấm là tập các số nguyên tố, và nó hỏi bao nhiêu câu hỏi?
2. Vì sao một chương trình có lời sấm không thể hỏi xem $\varphi_e(e)$ có dừng không khi lời sấm của nó là $\emptyset$?
3. Có phải mọi tập đều $\le_T$ phần bù của nó? Nó có $\le_m$ phần bù của nó không?
:::
