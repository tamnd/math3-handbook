---
title: "Định lý Deligne trong đặc số p"
source: content/F14-monoidal-categories/12-deligne-theorem/08-dlgn-characteristic-p.md
source_hash: "1b8d77d2"
translator: agent
reviewed_by: ""
---

Trong đặc số $p$, phạm trù $\mathsf{Ver}_p$ không có hàm tử nào đến các siêu không gian nếu $p = 5$. Đó là một ngoại lệ, hay đó là đích mới thay cho các siêu không gian? Mục này là một bài tường thuật. Mọi khẳng định đều được nêu không kèm chứng minh.

## Phạm trù hợp nhất

::: theorem thm:dlgn-ostrik (Ostrik)
Cho $K$ là một trường đóng đại số có đặc số $p > 0$ và $\mathcal{C}$ là một phạm trù hợp nhất đối xứng trên $K$. Khi đó có một hàm tử monoidal mạnh, đối xứng và $K$-tuyến tính $\mathcal{C} \to \mathsf{Ver}_p$.
:::

Đây là [@ostrik2020, Định lý 1.5]. Với $p = 2$, đích là $\mathsf{Vect}_K$, và với $p = 3$, đích là $\mathsf{sVect}_K$ (@prop:dlgn-verlinde-small).

## Điều kiện Frobenius

Đối với các phạm trù không nửa đơn, tăng trưởng vừa phải là chưa đủ. Với một không gian vectơ $V$ trên $K$, lũy thừa bậc $p$, tức là $v \mapsto v^p$, đi đến lũy thừa đối xứng $S^p V$. Trong một phạm trù đối xứng, hoán vị vòng quanh của $X^{\otimes p}$ cho ta một tác động của $\mathbb{Z}/p$, và với cùng ý tưởng như trong @thm:dlgn-semisimplification, người ta được *hàm tử Frobenius* của $\mathcal{C}$. Một phạm trù là *khớp theo Frobenius* (Frobenius exact) nếu hàm tử này là khớp. Định nghĩa có trong [@coulembieretingofostrik2023]. Mỗi phạm trù nửa đơn có tính chất này, vì ở đó mỗi dãy khớp ngắn đều chẻ ra.

::: theorem thm:dlgn-coulembier (Coulembier, Etingof và Ostrik)
Cho $K$ là một trường đóng đại số có đặc số $p > 0$. Cho $\mathcal{C}$ là một phạm trù tensor trên $K$ cùng với một phép đối xứng. Có một hàm tử khớp, $K$-tuyến tính, đối xứng và monoidal mạnh $\mathcal{C} \to \mathsf{Ver}_p$ khi và chỉ khi $\mathcal{C}$ khớp theo Frobenius và mọi vật của nó có tăng trưởng vừa phải. Khi đó hàm tử này là duy nhất, sai khác một đẳng cấu.
:::

Đây là [@coulembieretingofostrik2023, Định lý 1.1]. Đối với các phạm trù nửa đơn, chỉ còn lại điều kiện về sự tăng trưởng. Vậy với $p = 2$, mỗi phạm trù tensor đối xứng nửa đơn có tăng trưởng vừa phải đều có một hàm tử như thế đến các không gian, và với $p = 3$ đến các siêu không gian.

## Câu hỏi còn mở

Ta không thể bỏ điều kiện Frobenius. Benson, Etingof và Ostrik đã dựng các phạm trù tensor đối xứng
$$ \mathsf{Ver}_p \subset \mathsf{Ver}_{p^2} \subset \mathsf{Ver}_{p^3} \subset \cdots $$
có hữu hạn vật đơn, và $\mathsf{Ver}_{p^n}$ khớp theo Frobenius chỉ khi $n = 1$ [@bensonetingofostrik2023]. Họ nêu giả thuyết rằng mỗi phạm trù tensor đối xứng có tăng trưởng vừa phải trong đặc số $p$ đều có một hàm tử đến hợp của dãy lồng nhau này [@bensonetingofostrik2023, Giả thuyết 1.4].

Theo những gì ta biết, trong trường hợp tổng quát giả thuyết này vẫn còn mở vào cuối năm 2026. Một bản thảo ngày 24 tháng 9 năm 2026 [@openai2026verlinde] khẳng định có một chứng minh cho các phạm trù tensor hữu hạn, tức là các phạm trù có hữu hạn vật đơn và đủ vật xạ ảnh. Bản thảo này chưa qua phản biện, và bộ cẩm nang này không dùng nó.
