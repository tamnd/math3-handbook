---
title: "Điều phép chéo hóa không làm được"
source: content/F5-computability/14-time/06-pnp-relativize.md
source_hash: "3dd5f780"
translator: agent
reviewed_by: ""
---

Lập luận đường chéo đã tách các tập quyết định được khỏi các tập c.e., và tách P khỏi $\mathrm{BH}_2$, nhưng nó không thể tách P khỏi NP.

Một *máy có lời sấm* là một máy Turing có thêm một băng thứ hai, gọi là băng truy vấn, và ba trạng thái nữa $q_?$, $q_{\mathrm{yes}}$ và $q_{\mathrm{no}}$. Mỗi lần chạy có một lời sấm $A \subseteq \{ 0, 1 \}^*$. Từ $q_?$, máy chuyển trong một bước sang $q_{\mathrm{yes}}$ nếu từ trên băng truy vấn thuộc $A$, và sang $q_{\mathrm{no}}$ nếu không. Đây chính là máy có lời sấm của @def:ahier-oracle, với một băng truy vấn thay cho $\mathrm{ask}$. $\mathrm{P}^A$ và $\mathrm{NP}^A$ là P và NP cho các máy có lời sấm với lời sấm $A$.

::: theorem thm:pnp-baker-gill-solovay (Baker, Gill và Solovay; chỉ phát biểu) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Tồn tại các tập $A$ và $B$ với $\mathrm{P}^A = \mathrm{NP}^A$ và $\mathrm{P}^B \ne \mathrm{NP}^B$ [@baker1975].
:::

Ta phác thảo các lời sấm (@fig:pnp-oracles). Với $A$, ta lấy $\mathrm{BH}_2$. Một máy quyết định một tập có thể dừng thay cho việc trả lời $1$ và lặp mãi thay cho việc trả lời $0$. Vì $\mathrm{bin}(2^{n^k})$ có $n^k + 1$ chữ số, một truy vấn giải quyết được một lần chạy $2^{n^k}$ bước, nên $\mathrm{P}^A$ chứa mọi tập được quyết định trong thời gian $2^{n^k}$. Một bộ kiểm chứng có lời sấm $A$ thực hiện số truy vấn đa thức, mỗi truy vấn được trả lời trong thời gian mũ, và việc thử mọi chứng chỉ cũng mất thời gian mũ. Vậy $\mathrm{NP}^A \subseteq \mathrm{P}^A$.

Với $B$, đặt $L_B = \{ 1^n : B \text{ has a word of length } n \}$, tập này thuộc $\mathrm{NP}^B$ với một truy vấn. Tập $B$ được dựng theo từng giai đoạn, chống lại các máy có lời sấm $M_i$ với đồng hồ $n^i$. Ở giai đoạn $i$, ta chọn $n$ lớn hơn mọi từ đã được truy vấn trước đó, với $n^i < 2^n$, rồi chạy $M_i$ trên $1^n$. Nếu nó trả lời $1$, ta không đưa từ nào có độ dài $n$ vào $B$. Nếu nó trả lời $0$, ta đưa vào một từ có độ dài $n$ mà nó chưa truy vấn. Trong cả hai trường hợp $M_i$ đều sai trên $1^n$, nên $L_B \notin \mathrm{P}^B$ (@exr:pnp-baker1975).

::: figure fig:pnp-oracles {fig=f5-pnp-oracles width=1.0}
Một máy có lời sấm với hai lời sấm của @thm:pnp-baker-gill-solovay. Với $A = \mathrm{BH}_2$, một truy vấn giải quyết được một lần chạy mũ, và $\mathrm{P}^A = \mathrm{NP}^A$. Với $B$, nhân chứng cho $1^n \in L_B$ ẩn giữa $2^n$ từ, và $\mathrm{P}^B \ne \mathrm{NP}^B$.
:::

Một chứng minh được gọi là *tương đối hóa được* nếu nó vẫn đúng khi mọi máy trong đó được cho cùng một lời sấm. Phép mô phỏng và phép chéo hóa tương đối hóa được, vì máy phổ dụng chuyển tiếp các truy vấn. Một chứng minh tương đối hóa được của $\mathrm{P} \ne \mathrm{NP}$ sẽ chứng minh $\mathrm{P}^A \ne \mathrm{NP}^A$, và một chứng minh như thế của $\mathrm{P} = \mathrm{NP}$ sẽ chứng minh $\mathrm{P}^B = \mathrm{NP}^B$. Vậy phép mô phỏng và phép chéo hóa không thể phân xử giữa P và NP.

::: check chk:pnp-relativize
1. Vì sao $\mathrm{P}^{\mathrm{BH}_2}$ chứa $\mathrm{BH}_2$, trong khi P thì không?
2. Trong cách dựng $B$, vì sao $n$ phải lớn hơn mọi từ đã được truy vấn ở các giai đoạn trước?
:::
