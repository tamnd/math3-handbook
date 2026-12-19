---
title: Tóm tắt
source: content/A5-galois-theory/11-algebraic-closure/summary.md
source_hash: "13ab9692"
translator: agent
reviewed_by: ""
---

- Một trường là đóng đại số khi mọi đa thức khác hằng có một nghiệm trong nó (@def:aclo-closed). Khi đó mọi đa thức phân rã thành các nhân tử tuyến tính, các đa thức bất khả quy có bậc 1, và trường không có mở rộng đại số thực sự nào (@thm:aclo-closed-equiv). $\mathbb{C}$ đóng đại số, còn $\mathbb{R}$, $\mathbb{Q}$ và $\mathbb{F}_p$ thì không.
- Các phần tử của một trường đóng đại số $L$ đại số trên một trường con $K$ tạo thành một trường đóng đại số (@prop:aclo-qbar-closed). Với $L = \mathbb{C}$ và $K = \mathbb{Q}$, đây là $\overline{\mathbb{Q}}$, trường các số đại số.
- Một bao đóng đại số của $K$ là một mở rộng đại số đóng đại số (@def:aclo-closure). Phép dựng của Artin ghép thêm một nghiệm của mọi đa thức cùng một lúc qua một iđêan tối đại, rồi lặp lại (@thm:aclo-existence). Một phép nhúng $K$ vào một trường đóng đại số mở rộng được lên mọi mở rộng đại số. Vậy bao đóng đại số là duy nhất sai khác một $K$-đẳng cấu, nhưng đẳng cấu đó không duy nhất (@thm:aclo-uniqueness).
- $\overline{\mathbb{F}}_p$ là hợp của các trường $\mathbb{F}_{p^{n!}}$, và nó chứa một trường con cho mỗi cấp $p^n$ (@prop:aclo-fpbar).
- Các số đại số tạo thành một tập đếm được, nên hầu hết các số thực là siêu việt (@prop:aclo-countable). Liệt kê các số đại số thực theo từng giai đoạn cho $-1, 0, 1$ ở giai đoạn 1 và thêm 28 số ở giai đoạn 2 (@alg:aclo-enumerate), và lập luận đường chéo dựng một số nằm ngoài danh sách.
- Định lý Liouville: một số đại số thực $\alpha$ bậc $d \geq 1$ thỏa $|\alpha - p/q| \geq c/q^d$ với một hằng số $c > 0$ (@thm:aclo-liouville). Một số Liouville vi phạm mọi cận như vậy và là siêu việt (@cor:aclo-liouville-transcendental). Hằng số Liouville $\sum 10^{-k!}$ là một số như vậy (@ex:aclo-liouville-constant).
- Hermite và Lindemann chứng minh rằng $e$ và $\pi$ siêu việt, và $e^\alpha$ siêu việt với $\alpha \neq 0$ đại số (@prop:aclo-hermite-lindemann, phát biểu không chứng minh).
- Các phần tử là độc lập đại số khi không có đa thức khác không nào triệt tiêu trên chúng (@def:aclo-independent). Ghép thêm một phần tử siêu việt trên $K(S)$ giữ một tập là độc lập (@lem:aclo-adjoin), và bổ đề trao đổi đúng (@prop:aclo-exchange).
- Một cơ sở siêu việt là một tập độc lập $B$ sao cho $L$ đại số trên $K(B)$ (@def:aclo-basis). Cơ sở tồn tại và mọi cơ sở có cùng lực lượng, đó là bậc siêu việt (@thm:aclo-degree-invariant). $\mathbb{Q}(x, y, \sqrt{x^2 + y^2})$ có bậc 2, còn bậc của $\mathbb{Q}(e, \pi)$ chưa được biết (@ex:aclo-trdeg). Trong đặc số 0, bậc của $K(f_1, \dots, f_m)$ là hạng của ma trận Jacobi (@rem:aclo-jacobian).
- Các trường đóng đại số có cùng đặc số và cùng bậc siêu việt thì đẳng cấu (@prop:aclo-closed-isomorphic). Vậy $\mathbb{C}$ có các tự đẳng cấu với $\sigma(\pi) = e$.
- $L/K$ là siêu việt thuần túy khi $L = K(B)$ với $B$ độc lập (@def:aclo-pure). Với $u = f/g \notin K$ ở dạng tối giản, $[K(t) : K(u)] = \max(\deg f, \deg g)$ (@lem:aclo-rational-degree). Định lý Lüroth: mọi trường $M$ với $K \subsetneq M \subseteq K(t)$ đều là $K(u)$ với một $u$ nào đó (@thm:aclo-luroth). Đường tròn $x^2 + y^2 = 1$ có trường hàm $K(t)$, và $t = q/p$ cho bộ ba $(p^2 - q^2, 2pq, p^2 + q^2)$ (@prop:aclo-circle).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{K}$ | một bao đóng đại số của trường K | @sec:aclo-closure |
| $\operatorname{trdeg}_K L$ | bậc siêu việt của L trên K, lực lượng của một cơ sở siêu việt | @sec:aclo-bases |
