---
title: "Tóm tắt"
source: content/F13-proof-theory/04-gentzen/summary.md
source_hash: "1bec71d0"
translator: agent
reviewed_by: ""
---

- Quy tắc quy nạp chặn đứng phép khử cắt, vì kết luận của nó nói về một biến còn các tiền đề thì không. Nếu biến ấy là một số thì phép quy nạp trở thành hữu hạn phép cắt (@sec:gent-opening).
- Lý thuyết $\mathsf{PA}(X)$ có một ký hiệu $X$ cho một tập số tùy ý. Nó không chứng minh thêm công thức nào không có $X$ (@prop:gent-substitution). Câu $\mathrm{TI}_\sqsubset(X)$ nói rằng $\sqsubset$ bị chặn dưới tốt (@prop:gent-ti-truth).
- Trong phép tính vô hạn, quy tắc ω thay thế quy nạp (@def:gent-omega-rule). Các chiều cao là các số thứ tự. Đối với các câu không có $X$, chiều cao không cho biết gì, vì mỗi câu đúng trong số đó có một chiều cao hữu hạn (@thm:gent-omega-complete).
- Mỗi định lý của $\mathsf{PA}(X)$ có một phép suy dẫn vô hạn với một chiều cao $\omega + m$ và với một hạng cắt hữu hạn (@thm:gent-embedding).
- Một bước khử cắt hạ hạng cắt xuống một đơn vị và nâng chiều cao từ $\alpha$ lên $2^\alpha$ (@thm:gent-cut-elimination). Vậy mỗi định lý có một phép suy dẫn không có cắt với một chiều cao nhỏ hơn $\varepsilon_0$ (@cor:gent-below-epsilon).
- Một phép suy dẫn không có cắt với chiều cao $\alpha$ chỉ đạt tới các vị trí dưới $2^\alpha$ trong một thứ tự (@thm:gent-boundedness). Vậy các thứ tự tốt mà $\mathsf{PA}(X)$ chứng minh được đều ngắn hơn $\varepsilon_0$ (@thm:gent-ordinal).
- Nhờ bước nhảy, quy nạp đến $\alpha$ cho một công thức phức tạp hơn cho ta quy nạp đến $\omega^\alpha$ cho một công thức đơn giản (@lem:gent-jump). Vậy với mỗi mã, $\mathsf{PA}$ chứng minh quy nạp siêu hạn đến mã đó (@thm:gent-lower), và số thứ tự của $\mathsf{PA}$ là $\varepsilon_0$ (@cor:gent-ordinal-of-pa).
- Các phép suy dẫn vô hạn có các tên hữu hạn. Một hàm đệ quy nguyên thủy tính quy tắc cuối và các phần của một tên, và số thứ tự của các phần nhỏ hơn (@thm:gent-names).
- Lý thuyết $\mathsf{PRA}$ chứng minh rằng một chứng minh của $0 = 1$ trong $\mathsf{PA}$ sẽ cho ta một dãy các mã giảm mãi mãi. Vậy một nguyên lý giảm kéo theo $\mathrm{Con}_{\mathsf{PA}}$ (@thm:gent-consistency), và $\mathsf{PA}$ không chứng minh nguyên lý này nếu $\mathsf{PA}$ phi mâu thuẫn (@cor:gent-not-provable).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{L}_A(X)$, $\mathsf{PA}(X)$ | số học với biến tập hợp $X$ | @sec:gent-pax |
| $(\mathbb{N}, M)$ | các số tự nhiên, với $X(n)$ khi và chỉ khi $n \in M$ | @sec:gent-pax |
| $\mathrm{Prog}_\sqsubset(X)$, $\mathrm{TI}_\sqsubset(X)$ | $X$ lũy tiến đối với $\sqsubset$, và quy nạp siêu hạn dọc theo $\sqsubset$ | @sec:gent-pax |
| $\prec_\alpha$ | thứ tự của các mã nhỏ hơn $\alpha$ | @sec:gent-pax |
| $\vdash^{\alpha}_{\rho} \Gamma$ | $\Gamma$ có một phép suy dẫn với chiều cao nhiều nhất là $\alpha$ và hạng cắt nhiều nhất là $\rho$ | @sec:gent-omega-rule |
| $2_k$ | tháp gồm $k$ số hai; $2_k(\alpha)$ có $\alpha$ ở trên đỉnh | @sec:gent-elimination |
| $\lvert n \rvert$ | vị trí của $n$ trong một thứ tự | @sec:gent-boundedness |
| $M_\gamma$ | tập các số có vị trí nhỏ hơn $\gamma$ | @sec:gent-boundedness |
| $A'(\xi)$ | bước nhảy Gentzen của $A$ | @sec:gent-jump |
| $h[n]$ | phần số $n$ của tên $h$ | @sec:gent-names |
| $\operatorname{End}(h)$ | dãy suy diễn cuối của tên $h$ | @sec:gent-names |
| $o(h)$ | số thứ tự của tên $h$ | @sec:gent-names |
| $c(h)$ | một cận cho hạng cắt của tên $h$ | @sec:gent-names |
| $\mathsf{I}_C^k(h)$ | tên sau phép nghịch đảo cho phần $k$ của $C$ | @sec:gent-names |
| $\mathsf{R}_C(h_0, h_1)$ | tên sau phép rút gọn một phép cắt trên $C$ | @sec:gent-names |
| $\mathsf{E} h$ | tên sau một lần khử các phép cắt | @sec:gent-names |
