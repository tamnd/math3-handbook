---
title: "Tóm tắt"
source: content/A18-noncommutative-rings/05-primitive-rings-density/summary.md
source_hash: "58634d53"
translator: agent
reviewed_by: ""
---

- Một vành nguyên thủy trái là một vành $R$ có một môđun trái đơn trung thành $V$. Vành chia $D = \operatorname{End}_R(V)^{\mathrm{op}}$ tác động lên $V$ từ bên phải, và $R$ nhúng được vào $\operatorname{End}(V_D)$ (@def:prmt-primitive, @eq:prmt-right-action). Vành $0$ không phải là vành nguyên thủy trái.
- Mọi vành đơn là vành nguyên thủy trái, mọi vành nguyên thủy trái là vành nguyên tố, và các vành nguyên thủy trái giao hoán là các trường (@prop:prmt-basic). Một iđêan nguyên thủy là linh hóa tử của một môđun đơn.
- Định lý trù mật Jacobson: với $v_1, \dots, v_n$ độc lập trên $D$ và $w_1, \dots, w_n$ bất kỳ trong $V$, có một $r \in R$ với $r v_i = w_i$ với mọi $i$ (@thm:prmt-density). Chứng minh dựa trên @lem:prmt-annihilator.
- Nếu $\dim V_D = n$ hữu hạn, thì $R \cong M_n(D)$. Nếu không, mọi $M_m(D)$ đều là một vành thương của vành con $R_W$ với một không gian con $W$ có số chiều $m$ (@thm:prmt-structure). Các vành nguyên thủy trái và Artin trái là các vành $M_n(D)$ (@prop:prmt-artinian).
- Vành của Bergman là một vành nguyên thủy phải mà không phải là vành nguyên thủy trái (@thm:prmt-bergman). Ta không chứng minh điều này.
- $J(R)$ là giao của các iđêan nguyên thủy. Một vành là nửa nguyên thủy, tức là $J(R) = 0$, khi và chỉ khi nó là một tích trực tiếp con của các vành nguyên thủy trái (@prop:prmt-radical).
- Jacobson: nếu mọi $x$ thỏa $x^{n(x)} = x$ với một $n(x) \geq 2$ nào đó, thì $R$ giao hoán (@thm:prmt-commutativity). Chứng minh đưa về các vành chia và dùng định lý nhỏ Wedderburn.
- Amitsur: nếu $R$ là một $k$-đại số với $\dim_k R < \lvert k \rvert$, thì mọi phần tử của $J(R)$ đều đại số trên $k$, và $J(R)$ là nil (@thm:prmt-amitsur-nil). Nếu hơn nữa $k$ đóng đại số, thì các tự đồng cấu của một $R$-môđun đơn là các vô hướng (@prop:prmt-schur-dixmier).
- Các đại số Weyl trong đặc số $0$, đại số tự do $k\langle x, y \rangle$ trên mọi trường, $\operatorname{End}_k(V)$ với một không gian có số chiều đếm được, và đại số của phép dịch chuyển hai phía là các vành nguyên thủy trái (@sec:prmt-examples, @prop:prmt-free-algebra).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Ann}(X)$ | linh hóa tử của một tập con $X$ của một môđun, tập các phần tử $r$ của vành sao cho $rx = 0$ với mọi $x \in X$ | @sec:prmt-primitive |
| $R_W$ | vành con gồm các phần tử $r$ của $R$ với $rW \subseteq W$, cho một không gian con $W$ của $V$ | @sec:prmt-structure |
| $J(R)$ | căn Jacobson của một vành $R$, giao của các iđêan nguyên thủy của nó | @sec:prmt-semiprimitive |
