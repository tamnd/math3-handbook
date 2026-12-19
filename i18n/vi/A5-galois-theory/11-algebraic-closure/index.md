---
title: Bao đóng đại số và cơ sở siêu việt
source: content/A5-galois-theory/11-algebraic-closure/index.md
source_hash: "000efbd7"
translator: agent
reviewed_by: ""
---

Mọi đa thức trên $\mathbb{C}$ đều có một nghiệm trong $\mathbb{C}$. Chương này đòi hỏi cùng tính chất đó trên một trường $K$ bất kỳ. Nó dựng một trường $\overline{K}$ đại số trên $K$ mà trong đó mọi đa thức đều có nghiệm. Sau đó nó chỉ ra rằng $\overline{K}$ là duy nhất sai khác một đẳng cấu trên $K$. Với $\mathbb{Q}$, câu trả lời là trường $\overline{\mathbb{Q}}$ các số đại số, và với $\mathbb{F}_p$, nó là hợp của các trường hữu hạn $\mathbb{F}_{p^{n!}}$.

Trường $\overline{\mathbb{Q}}$ đếm được, còn $\mathbb{R}$ thì không. Vậy phần lớn các số thực không phải là số đại số. @fig:aclo-opening cho thấy các nghiệm thực của các đa thức nguyên có bậc không quá 3 với các hệ số có giá trị tuyệt đối không quá 2. Có 187 nghiệm như vậy. Số $\sum_k 10^{-k!} = 0.110001000\dots$ gần các phân số có mẫu nhỏ, gần hơn mức mà một số đại số bất kỳ có thể đạt. Năm 1844, Liouville dùng điều này để đưa ra những số đầu tiên được chứng minh là siêu việt.

::: figure fig:aclo-opening {fig=a5-aclo-opening width=0.95}
187 nghiệm thực của các đa thức nguyên có bậc không quá 3 với mọi hệ số trong $\{-2, \dots, 2\}$. Tất cả nằm giữa $-3$ và $3$. Chiều cao của mỗi vạch là bậc của nghiệm trên $\mathbb{Q}$. Số của Liouville $\sum_k 10^{-k!}$, $e$ và $\pi$ được đánh dấu; cả ba số đều siêu việt.
:::

Nửa sau của chương đo xem một mở rộng cách xa tính đại số đến mức nào. Các phần tử $t_1, \dots, t_n$ độc lập đại số khi chúng không thỏa mãn phương trình đa thức nào, như các biến của $K(x_1, \dots, x_n)$. Một tập tối đại các phần tử như vậy là một cơ sở siêu việt, và mọi cơ sở siêu việt có cùng lực lượng, đó là bậc siêu việt. Các chứng minh đi theo đại số tuyến tính của A1, với “đại số trên” thay cho “nằm trong bao tuyến tính của”. Chương kết thúc bằng định lý Lüroth: mọi trường nằm thực sự giữa $K$ và $K(t)$ lại có dạng $K(u)$. Đường tròn $x^2 + y^2 = 1$ cho một ví dụ, với tham số $t = y/(1 + x)$.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một trường có đóng đại số hay không, và chứng minh $\overline{\mathbb{Q}}$ đóng đại số;
- dựng một bao đóng đại số của một trường bất kỳ bằng phép dựng của Artin, và mở rộng một phép nhúng lên nó bằng bổ đề Zorn;
- mô tả bao đóng đại số của $\mathbb{F}_p$ như một hợp của các trường hữu hạn;
- chứng minh các số đại số đếm được, và suy ra có tồn tại các số siêu việt;
- chứng minh định lý Liouville, và chỉ ra rằng $\sum_k 10^{-k!}$ siêu việt;
- kiểm tra tính độc lập đại số của các phần tử, và tìm một cơ sở siêu việt và bậc siêu việt của một trường như $\mathbb{Q}(x, y, \sqrt{x^2 + y^2})$;
- tính một bậc siêu việt từ hạng của một ma trận Jacobi;
- tìm một phần tử sinh của một trường con của $K(t)$, và tham số hóa đường tròn bằng các hàm hữu tỉ.

## Kiến thức cần có

Từ Chương 1, bạn cần [[algebraic-element|các phần tử đại số]] và [[transcendental-element|các phần tử siêu việt]] (@def:fext-algebraic), trường $K(t)$ các hàm hữu tỉ (@prop:fext-transcendental), [[algebraic-number|các số đại số]] (@ex:fext-algebraic-numbers) và hai định lý về các phần tử đại số (@thm:fext-algebraic-subfield, @thm:fext-algebraic-tower). Từ Chương 2, bạn cần [[splitting-field|các trường phân rã]] và việc mở rộng một đẳng cấu lên $K(\alpha)$ (@thm:splf-extension). Từ Chương 5, bạn cần các trường con của một [[finite-field|trường hữu hạn]] (@thm:ffld-subfields). Từ Chương 6, bạn cần định lý cơ bản của đại số (@thm:ftgt-fta). Từ A4, bạn cần [[maximal-ideal|các iđêan tối đại]] (@prop:rquo-maximal-exists), [[multivariate-polynomial-ring|các vành đa thức nhiều biến]] và [[gauss-lemma|bổ đề Gauss]] (@thm:pring-gauss-lemma). Từ A2, bạn cần [[zorns-lemma|bổ đề Zorn]] (@thm:fld-zorn), và từ A1, bạn cần [[linear-independence|độc lập tuyến tính]] và bổ đề trao đổi (@thm:exchange). Từ F1, bạn cần [[countable-set|các tập đếm được]] và [[uncountable-set|các tập không đếm được]] (@prop:card-countable-union, @thm:cantor-diagonal).
