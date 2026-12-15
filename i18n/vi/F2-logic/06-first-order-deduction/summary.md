---
title: Tóm tắt
source: content/F2-logic/06-first-order-deduction/summary.md
source_hash: "a18f400f"
translator: agent
reviewed_by: ""
---

- Quy tắc ${\forall}\mathrm{E}$ suy ra $\varphi[t/x]$ từ $\forall x \, \varphi$, và ${\forall}\mathrm{I}$ suy ra $\forall x \, \varphi$ từ $\varphi$ (@def:fnd-forall-rules). Các hạng thức phải thế được.
- Điều kiện biến riêng của ${\forall}\mathrm{I}$ nói rằng $x$ không tự do trong một giả thiết mở của tiền đề (@def:fnd-eigenvariable). Nó là dạng hình thức của “cho $x$ tùy ý”, và không có nó các quy tắc suy dẫn ra những câu sai (@fig:fnd-faulty-forall).
- Quy tắc ${\exists}\mathrm{I}$ suy ra $\exists x \, \varphi$ từ một thể hiện $\varphi[t/x]$. Quy tắc ${\exists}\mathrm{E}$ suy dẫn $\psi$ từ $\exists x \, \varphi$ và một phép suy dẫn của $\psi$ từ $\varphi$, với $x$ không tự do trong $\psi$ hay trong một giả thiết mở khác (@def:fnd-exists-rules). Nó là dạng của “gọi $x$ sao cho”.
- Các quy tắc cho đẳng thức là $t = t$ và việc thay $t$ bằng $u$ từ $t = u$ (@def:fnd-equality-rules). Tính đối xứng, tính bắc cầu và tính tương đẳng được suy ra (@prop:fnd-equality-derived).
- Các suy diễn bậc nhất dùng các quy tắc này và các quy tắc của Chương 3 (@def:fnd-derivable). Chúng suy dẫn ra các luật phủ định của các lượng từ (@prop:fnd-quantifier-negation), phép đổi chỗ $\exists x \, \forall y \, \varphi \vdash \forall y \, \exists x \, \varphi$ (@prop:fnd-exchange), công thức người uống rượu (@prop:fnd-drinker) và các sự kiện về nhóm từ các tiên đề của chúng (@prop:fnd-group-identity).
- Tính đúng đắn: nếu $\Gamma \vdash \varphi$, thì $\Gamma \models \varphi$ (@thm:fnd-soundness). Các trường hợp ${\forall}\mathrm{I}$ và ${\exists}\mathrm{E}$ dùng bổ đề trùng khớp, và đó là chỗ cần điều kiện biến riêng. Một phản mô hình chứng minh rằng không có phép suy dẫn nào (@cor:fnd-countermodel).
- Một lý thuyết là một tập các câu, và nó phi mâu thuẫn khi nó không suy dẫn ra $\bot$ (@def:fnd-consistent-theory). Một lý thuyết có mô hình thì phi mâu thuẫn (@cor:fnd-consistent-if-model). Định lý suy diễn đúng cho các câu (@thm:fnd-deduction).
- Một bộ kiểm tra thử các điều kiện biến riêng trong cùng lượt duyệt với các quy tắc, với một ngăn xếp các điều kiện đang có hiệu lực (@alg:fnd-eigenvariable). Chi phí của nó tăng theo số bước lượng từ trên một đường đi (@prop:fnd-check).
