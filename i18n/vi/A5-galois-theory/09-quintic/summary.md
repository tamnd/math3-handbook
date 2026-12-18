---
title: Tóm tắt
source: content/A5-galois-theory/09-quintic/summary.md
source_hash: "e097e8d7"
translator: agent
reviewed_by: ""
---

- Đa thức tổng quát $\prod_i (x - t_i)$ có các hệ số $\pm e_i$ trong $E = K(e_1, \dots, e_n)$. Trường phân rã của nó là $F = K(t_1, \dots, t_n)$, và $\operatorname{Gal}(F/E) = S_n$ theo định lý Artin (@thm:quin-general-group). Các $e_i$ hành xử như những chữ cái độc lập, nên đa thức có các hệ số là những chữ cái có cùng nhóm (@def:quin-general-polynomial).
- Với $n \ge 5$, nhóm $S_n$ không giải được, nên đa thức tổng quát bậc $n$ không giải được bằng căn thức: đó là định lý Abel-Ruffini (@thm:quin-abel-ruffini). Định lý không nói gì về một đa thức cụ thể có hệ số bằng số, và nhiều đa thức bậc năm giải được (@pit:quin-one-polynomial).
- Đa thức bậc năm $x^5 - 4x + 2$ là đa thức Eisenstein tại 2 và có ba nghiệm thực (@prop:quin-real-roots). Phép liên hợp phức cho một chuyển vị (@prop:quin-conjugation), và 5 chia hết cấp của nhóm. Một $p$-chu trình và một chuyển vị sinh ra $S_p$ (@prop:quin-cycle-transposition). Vậy nhóm là $S_5$ (@thm:quin-example). Dãy Sturm đếm chính xác các nghiệm thực (@alg:quin-sturm).
- Một đa thức bất khả quy bậc nguyên tố $p$ với đúng hai nghiệm không thực có nhóm $S_p$ (@thm:quin-prime-two-nonreal). Các đa thức $N g - 2$ với $g = (x^2 + 2)\,x \prod (x^2 - (2n)^2)$ cho một đa thức như vậy ở mỗi bậc nguyên tố (@prop:quin-build-prime).
- Các nhóm con bắc cầu của $S_5$ sai khác liên hợp là $C_5$, $D_5$, $F_{20}$, $A_5$ và $S_5$ (@thm:quin-transitive-s5). Một đa thức bậc năm bất khả quy giải được bằng căn thức đúng khi nhóm của nó nằm trong $F_{20}$ (@prop:quin-f20-solvable), và khi đó mọi nghiệm là một hàm hữu tỉ của hai nghiệm bất kỳ (@thm:quin-galois-prime). Các đa thức bậc năm $x^5 - 2$, $x^5 - 5x + 12$ và đa thức tối tiểu của $2\cos(2\pi/11)$ có các nhóm $F_{20}$, $D_5$ và $C_5$.
- Một phép thế $y = g(x)$ giữ nguyên trường phân rã (@prop:quin-bring), và đưa mọi đa thức bậc năm về dạng Bring $x^5 + x + a$ bằng căn bậc hai, căn bậc ba và căn bậc bốn (@def:quin-bring-form). Hermite giải dạng đó bằng các hàm modular, và Klein giải thích lời giải bằng khối hai mươi mặt, có nhóm quay là $A_5$.
